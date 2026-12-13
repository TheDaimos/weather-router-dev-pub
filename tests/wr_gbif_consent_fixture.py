"""Christian Köhler – real GBIF code with synthetic HA/HTTP boundaries only."""
import ast
import asyncio
from copy import deepcopy
import importlib.util
from pathlib import Path
import types

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "custom_components/weather_router"


def load_probe():
    spec = importlib.util.spec_from_file_location("_r10_consent_probe", ROOT / "scripts/dwd_baseline/gbif_activation_probe.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def real_functions(path, names, ns):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    selected = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in names]
    assert len(selected) == len(names)
    for node in selected:
        node.decorator_list = []  # HA dispatch/auth checked separately, bodies intact.
    future = ast.ImportFrom(module="__future__",names=[ast.alias(name="annotations")],level=0)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[future,*selected],type_ignores=[])),str(path),"exec"),ns)
    return ns


def runtime_fixture(env, saved=None):
    entry = types.SimpleNamespace(options=env.options["_options_with_defaults"](deepcopy(saved or {})))
    notifications=[]
    tasks=[]
    def update(entry, *, options): entry.options=deepcopy(options)
    async def notify(*args): notifications.append(deepcopy(args[-1]))
    hass = types.SimpleNamespace(config_entries=types.SimpleNamespace(async_entries=lambda domain:[entry],async_update_entry=update),
                                 async_create_task=lambda coro:tasks.append(coro))
    ns = dict(env.options,callback=lambda f:f,ServiceValidationError=ValueError,async_notify_routing_changed=notify)
    tree=ast.parse((C/"__init__.py").read_text(encoding="utf-8"))
    cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="WeatherRouterRuntimeData")
    cls.decorator_list=[]
    future=ast.ImportFrom(module="__future__",names=[ast.alias(name="annotations")],level=0)
    exec(compile(ast.fix_missing_locations(ast.Module(body=[future,cls],type_ignores=[])),"<actual runtime class>","exec"),ns)
    runtime=ns["WeatherRouterRuntimeData"]();runtime.hass=hass;runtime.entry=entry
    entry.runtime_data=runtime
    return types.SimpleNamespace(hass=hass,entry=entry,runtime=runtime,notifications=notifications,tasks=tasks)


async def drain(fixture):
    for task in fixture.tasks: await task
    fixture.tasks.clear()


def assert_gbif_opt_in(case):
    """Registry activation is not source permission: prove the historical gate."""
    module=load_probe();env=module.environment()
    defaults=env.options["_options_with_defaults"]({})
    case.assertIs(defaults["gbif_domain_consent"],False)
    case.assertFalse(env.consent.gbif_options_allow(defaults))
    granted=dict(defaults,gbif_domain_consent=True)
    case.assertTrue(env.consent.gbif_options_allow(granted))
    for key,value in (("gbif_domain_consent",False),("router_enabled",False),("enabled_providers",[]),("enabled_domains",[])):
        case.assertFalse(env.consent.gbif_options_allow(dict(granted,**{key:value})))
    result=asyncio.run(module.observations())
    case.assertEqual(result["cases"][0]["synthetic_http_requests"],0)
    case.assertEqual(result["cases"][6]["synthetic_http_requests"],0,"General old provider/domain lists never grant consent")
    case.assertEqual(result["cases"][10]["synthetic_http_requests"],1)
    case.assertEqual(result["cases"][12]["synthetic_http_requests"],0,"Profiles never grant consent")


class RemoveConsentNodes(ast.NodeTransformer):
    """Normalize only the additive consent nodes; preserve all other AST fields."""
    def visit_ImportFrom(self,node):
        if node.module == "gbif_consent": return None
        node.names=[a for a in node.names if a.name != "CONF_GBIF_DOMAIN_CONSENT"]
        return node if node.names else None
    def visit_AnnAssign(self,node):
        if isinstance(node.target,ast.Name) and node.target.id=="CONF_GBIF_DOMAIN_CONSENT":return None
        return self.generic_visit(node)
    def visit_If(self,node):
        if "gbif_domain_consent" in ast.unparse(node.test) or "CONF_GBIF_DOMAIN_CONSENT" in ast.unparse(node.test):return None
        return self.generic_visit(node)
    def visit_Expr(self,node):
        if isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=="require_gbif_access":return None
        return self.generic_visit(node)
    def visit_Dict(self,node):
        pairs=[(k,v) for k,v in zip(node.keys,node.values) if not ((isinstance(k,ast.Constant) and k.value=="gbif_domain_consent") or (isinstance(k,ast.Name) and k.id=="CONF_GBIF_DOMAIN_CONSENT") or (isinstance(k,ast.Call) and ast.unparse(k)=="vol.Optional('gbif_domain_consent')"))]
        node.keys=[k for k,v in pairs];node.values=[v for k,v in pairs]
        return self.generic_visit(node)
    def visit_arguments(self,node):
        pairs=[(a,v) for a,v in zip(node.kwonlyargs,node.kw_defaults) if a.arg != "gbif_domain_consent"]
        node.kwonlyargs=[a for a,v in pairs];node.kw_defaults=[v for a,v in pairs]
        return self.generic_visit(node)
    def visit_Call(self,node):
        node.keywords=[k for k in node.keywords if not (k.arg is None and "gbif_domain_consent" in ast.unparse(k.value))]
        return self.generic_visit(node)
