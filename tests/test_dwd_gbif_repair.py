"""Christian Köhler – R10/R11 functional matrix; no live HTTP/HA installation."""
import ast
from copy import deepcopy
import hashlib
import importlib.util
import json
import subprocess
import types
import unittest
import voluptuous as vol

from wr_gbif_consent_fixture import C, ROOT, load_probe, runtime_fixture, drain, real_functions, RemoveConsentNodes
from test_dwd_baseline_versions import ast_fingerprint
from wr_real01_build_contract import normalize_build_metadata
from unittest.mock import patch
import tempfile


class GbifConsentTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.module=load_probe();self.env=self.module.environment()

    async def check_source(self, saved, allowed):
        f=runtime_fixture(self.env,saved)
        before=deepcopy(f.entry.options)
        _,state=self.env.ns["_runtime_state"](f.hass)
        eligible=self.env.ns["_candidate_enabled"](state,self.env.provider,self.env.public_id)[0]
        self.assertEqual(eligible,allowed)
        if allowed:
            resource,_,_=await self.env.ns["_resolve_candidate"](f.hass,self.env.candidate,{"type":"global"},{},{})
            self.assertIn("tile_url",resource)
        else:
            # Also attempt direct calls, bypassing consumer eligibility.
            with self.assertRaises(PermissionError):
                await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
            with self.assertRaises(PermissionError):
                await self.env.provider.async_get_taxon_layer(f.hass,"Synthetic taxon")
            with self.assertRaises(PermissionError):
                await self.env.provider._async_taxon_match(f.hass,next(iter(self.env.module._LAYER_BY_CAPABILITY.values())))
            diagnostic=await self.env.provider.async_diagnostics(f.hass)
            self.assertFalse(diagnostic["ok"])
        self.assertEqual(len(self.env.requests),int(allowed))
        self.assertEqual(f.entry.options,before)

    async def test_01_fresh_install_without_consent(self): await self.check_source({},False)
    async def test_02_existing_general_activation_is_not_consent(self):
        await self.check_source({"enabled_providers":["gbif_biodiversity"],"enabled_domains":["biological_hazards"]},False)
    async def test_03_explicit_consent_allows_real_consumer_adapter(self): await self.check_source({"gbif_domain_consent":True},True)
    async def test_04_revocation_blocks_subsequent_requests(self):
        f=runtime_fixture(self.env,{"gbif_domain_consent":True})
        await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
        f.runtime.async_set_routing(gbif_domain_consent=False)
        await drain(f)
        with self.assertRaises(PermissionError):await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
        self.assertEqual(len(self.env.requests),1)
    async def test_05_disabled_provider(self): await self.check_source({"gbif_domain_consent":True,"enabled_providers":["dwd"]},False)
    async def test_06_disabled_domain(self): await self.check_source({"gbif_domain_consent":True,"enabled_domains":["weather"]},False)
    async def test_07_disabled_router(self): await self.check_source({"gbif_domain_consent":True,"router_enabled":False},False)
    async def test_08_empty_provider_list(self): await self.check_source({"gbif_domain_consent":True,"enabled_providers":[]},False)
    async def test_09_empty_domain_list(self): await self.check_source({"gbif_domain_consent":True,"enabled_domains":[]},False)
    async def test_10_restrictive_profiles_and_11_cannot_grant_consent(self):
        result=await self.module.observations()
        for i in (7,8,9,11,12):self.assertEqual(result["cases"][i]["synthetic_http_requests"],0)
        self.assertEqual(result["cases"][10]["synthetic_http_requests"],1)
    async def test_12_invalid_consent_never_grants_access(self):
        for invalid in ("true","false",1,0,[],{},None):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):self.env.options["_options_with_defaults"]({"gbif_domain_consent":invalid})
                f=runtime_fixture(self.env)
                f.entry.options["gbif_domain_consent"]=invalid
                with self.assertRaises(PermissionError):await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
        self.assertEqual(self.env.requests,[])
    async def test_13_restart_and_14_atomic_options_preservation(self):
        saved={"show_sidebar_panel":False,"private_extension_setting":{"synthetic":True},"enabled_domains":[],"enabled_providers":[],"router_enabled":False}
        f=runtime_fixture(self.env,saved)
        f.runtime.async_set_routing(gbif_domain_consent=True)
        await drain(f)
        for k,v in saved.items():self.assertEqual(f.entry.options[k],v)
        persisted=json.loads(json.dumps(f.entry.options))
        restarted=runtime_fixture(self.env,persisted)
        self.assertIs(restarted.runtime.routing_settings()["gbif_domain_consent"],True)
        before=deepcopy(restarted.entry.options)
        with self.assertRaises(ValueError):restarted.runtime.async_set_routing(gbif_domain_consent="yes")
        self.assertEqual(restarted.entry.options,before)
        restarted.runtime.async_set_routing(gbif_domain_consent=False)
        await drain(restarted)
        self.assertIs(restarted.entry.options["gbif_domain_consent"],False)
        self.assertEqual(len(f.notifications),1)
    async def test_15_admin_taxon_layer_requires_same_consent(self):
        env=self.env
        async def catalog(hass):return {env.provider.id:env.provider}
        ns={"_async_provider_catalog":catalog,"_routing_settings":lambda hass:hass.config_entries.async_entries("weather_router")[0].runtime_data.routing_settings(),"API_CONTRACT_VERSION":1,"_redact_text":lambda s:s}
        real_functions(C/"websocket_api.py",{"_provider_policy","websocket_biological_taxon_layer"},ns)
        responses=[];errors=[]
        connection=types.SimpleNamespace(send_result=lambda *args:responses.append(args),send_error=lambda *args:errors.append(args))
        f=runtime_fixture(env)
        await ns["websocket_biological_taxon_layer"](f.hass,connection,{"id":1,"scientific_name":"Synthetic taxon"})
        self.assertEqual(errors[-1][1],"provider_disabled");self.assertFalse(responses);self.assertFalse(env.requests)
        f.runtime.async_set_routing(gbif_domain_consent=True);await drain(f)
        await ns["websocket_biological_taxon_layer"](f.hass,connection,{"id":2,"scientific_name":"Synthetic taxon"})
        self.assertEqual(responses[-1][0],2);self.assertEqual(len(env.requests),1)
    async def test_16_admin_persist_revoke_schema_and_admin_auth(self):
        env=self.env;f=runtime_fixture(env,{"show_sidebar_panel":False})
        async def catalog(hass):return {identifier:env.provider for identifier in f.entry.options["enabled_providers"]}
        ns={"_async_provider_catalog":catalog,"_async_all_provider_catalog":catalog,"_weather_router_entry":lambda hass:f.entry,
            "_routing_settings":lambda hass:f.runtime.routing_settings(),"_routing_settings_payload":lambda settings,providers:settings,"ROUTER_DOMAINS":env.options["ROUTER_DOMAINS"]}
        real_functions(C/"websocket_api.py",{"websocket_routing_settings_update"},ns)
        results=[];errors=[];connection=types.SimpleNamespace(send_result=lambda *a:results.append(a),send_error=lambda *a:errors.append(a))
        tree=ast.parse((C/"websocket_api.py").read_text(encoding="utf-8"))
        node=next(n for n in tree.body if isinstance(n,ast.AsyncFunctionDef) and n.name=="websocket_routing_settings_update")
        self.assertIn("websocket_api.require_admin",[ast.unparse(d) for d in node.decorator_list])
        schema_node=next(d.args[0] for d in node.decorator_list if isinstance(d,ast.Call) and ast.unparse(d.func)=="websocket_api.websocket_command")
        schema=vol.Schema(eval(compile(ast.Expression(schema_node),"<actual admin schema>","eval"),{"vol":vol}))
        for invalid in ("yes",1,None,[]):
            with self.assertRaises(vol.Invalid):schema({"type":"weather_router/routing_settings_update","gbif_domain_consent":invalid})
        for consent in (True,False):
            msg=schema({"type":"weather_router/routing_settings_update","gbif_domain_consent":consent})
            msg["id"]=1
            await ns["websocket_routing_settings_update"](f.hass,connection,msg);await drain(f)
            self.assertIs(f.entry.options["gbif_domain_consent"],consent)
            self.assertIs(results[-1][1]["gbif_domain_consent"],consent)
            self.assertIs(f.entry.options["show_sidebar_panel"],False)
        self.assertFalse(errors)
    async def test_17_other_biological_provider_http_is_independent(self):
        # Execute actual pollen adapter with synthetic outside-coverage HTTP.
        requests=[]
        class Response:
            status=400
            async def __aenter__(self):return self
            async def __aexit__(self,*args):return False
            async def json(self):return {"reason":"Synthetic outside coverage"}
        session=types.SimpleNamespace(get=lambda *a,**k:(requests.append(a) or Response()))
        ns={"async_get_clientsession":lambda hass:session,"_FIELDS":{"grass_pollen":"grass_pollen"},"_API_URL":"https://example.invalid"}
        # Existing diagnostic wrapper is a transport fixture only.
        self.module.sys.modules["_r10_runtime.diagnostic_center"].observed_clientsession=lambda *a,**k:session
        ns["__package__"]="_r10_runtime.providers"
        self.module.audit.functions(C/"providers/open_meteo_pollen.py",{"async_fetch_point"},ns)
        f=runtime_fixture(self.env)
        result=await ns["async_fetch_point"](types.SimpleNamespace(id="open_meteo_pollen",name="Synthetic pollen"),f.hass,0,0,["grass_pollen"])
        self.assertEqual(len(requests),1);self.assertEqual(result["coverage_status"],"outside_coverage");self.assertEqual(self.env.requests,[])
    async def test_18_other_provider_eligibility_independent_of_gbif_toggle(self):
        f=runtime_fixture(self.env)
        for consent in (False,True):
            f.entry.options["gbif_domain_consent"]=consent
            _,state=self.env.ns["_runtime_state"](f.hass)
            for identifier in ("dwd","opera","nasa_gibs","open_meteo_pollen"):
                provider=types.SimpleNamespace(id=identifier,router_domains=("weather",))
                self.assertTrue(self.env.ns["_candidate_enabled"](state,provider,"weather.synthetic.value")[0],identifier)
    async def test_19_http_error_and_timeout_isolation(self):
        for err in (OSError("synthetic HTTP 503"),TimeoutError("synthetic timeout")):
            f=runtime_fixture(self.env,{"gbif_domain_consent":True})
            def failing(*a,**k):raise err
            self.env.session.get=failing
            with self.assertRaises(type(err)):await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
            _,state=self.env.ns["_runtime_state"](f.hass)
            for identifier in ("dwd","opera","nasa_gibs"):
                self.assertTrue(self.env.ns["_candidate_enabled"](state,types.SimpleNamespace(id=identifier,router_domains=("weather",)),"weather.synthetic.value")[0])
    async def test_20_no_session_even_created_without_consent(self):
        f=runtime_fixture(self.env)
        self.env.module.async_get_clientsession=lambda hass:(_ for _ in ()).throw(AssertionError("session created"))
        with self.assertRaises(PermissionError):await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
        self.assertEqual(self.env.requests,[])
    async def test_21_revocation_during_http_suppresses_descriptor(self):
        f=runtime_fixture(self.env,{"gbif_domain_consent":True})
        original=self.env.session.get
        def get(*a,**k):
            response=original(*a,**k)
            old_json=response.json
            async def changed(**kw):
                payload=await old_json(**kw);f.entry.options["gbif_domain_consent"]=False;return payload
            response.json=changed
            return response
        self.env.session.get=get
        with self.assertRaises(PermissionError):await self.env.provider.async_get_map_layer(f.hass,self.env.candidate.capability.id)
        self.assertEqual(len(self.env.requests),1)


class R11StructureTests(unittest.TestCase):
    def test_only_consent_nodes_changed_in_all_six_runtime_files(self):
        scope=json.loads((ROOT/"docs/dwd/baseline/R10-R11-SCOPE.json").read_text(encoding="utf-8"))
        for path,expected in scope["runtime_original_ast"].items():
            tree=ast.parse(normalize_build_metadata(path,(ROOT/path).read_text(encoding="utf-8")))
            self.assertEqual(ast_fingerprint(RemoveConsentNodes().visit(tree)),expected,path)
        frontend=(C/"frontend/weather-router-lab-routing.js").read_text(encoding="utf-8")
        for block in scope["frontend_consent_blocks"]:
            self.assertEqual(frontend.count(block),1);frontend=frontend.replace(block,"")
        self.assertEqual(hashlib.sha256(frontend.encode()).hexdigest(),scope["frontend_original_sha256"])
    def test_all_115_prior_test_identities_preserved(self):
        prior=json.loads((ROOT/"docs/dwd/baseline/R10-R11-SCOPE.json").read_text(encoding="utf-8"))["prior_115_ids"]
        def ids(suite):
            for child in suite:
                if isinstance(child,unittest.TestSuite):yield from ids(child)
                else:yield child.id()
        actual=[]
        for pattern in ("test_dwd_baseline_preservation.py","test_dwd_baseline_versions.py","test_dwd_baseline_investigation.py","test_moon*.py","test_opera_defaults.py","test_consumer_routing_policy.py","test_log_git_default_targets.py","test_dwd_baseline_repairs.py","test_dwd_final_remainder.py"):
            actual.extend(ids(unittest.defaultTestLoader.discover(str(ROOT/"tests"),pattern=pattern)))
        self.assertEqual(len(actual),115);self.assertEqual(set(actual),set(prior))
    def test_new_consent_policy_rejects_tamper_and_unapproved_provider(self):
        env=load_probe();gate=env.audit.pure_module("_r10_policy_negative",ROOT/"scripts/dwd_baseline/preservation.py")
        snapshot=gate.protected_snapshot();data=json.loads(gate.CONSENT_POLICY.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            path=ROOT.__class__(directory)/"policy.json"
            path.write_text(json.dumps(data)+" ",encoding="utf-8")
            with patch.object(gate,"CONSENT_POLICY",path),self.assertRaisesRegex(ValueError,"consent_exception_inventory_changed"):gate.approved_exceptions(snapshot)
            data["exceptions"][0]["path"]="custom_components/weather_router/providers/dwd.py"
            path.write_text(json.dumps(data),encoding="utf-8")
            with patch.object(gate,"CONSENT_POLICY",path),patch.object(gate,"CONSENT_POLICY_SHA256",gate.inventory_digest(path.read_bytes())),self.assertRaisesRegex(ValueError,"unauthorized_consent_exception"):gate.approved_exceptions(snapshot)
    def test_exact_delta_and_missing_extra_replaced_duplicate_rejected(self):
        spec=importlib.util.spec_from_file_location("_r11_structure",ROOT/"scripts/verify_m2_structure.py")
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        tree=ast.parse((ROOT/"scripts/verify_m2_structure.py").read_text(encoding="utf-8"))
        historical=next(ast.literal_eval(n.value) for n in ast.walk(tree) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="historical_providers")
        registry=json.loads((C/"providers/registry.json").read_text(encoding="utf-8"))["providers"]
        self.assertEqual(len(historical),38)
        module._verify_provider_delta(registry,historical)
        for altered in (registry[:-1],registry+[{"module":"unapproved","class":"Other"}],registry[:-1]+[{"module":"swapped","class":"Other"}],registry[:-1]+[registry[0]]):
            with self.assertRaises(SystemExit):module._verify_provider_delta(altered,historical)
    def test_admin_ui_actual_event_and_save_probe(self):
        result=subprocess.run(["node",str(ROOT/"scripts/dwd_baseline/gbif_admin_probe.cjs")],capture_output=True,encoding="utf-8")
        self.assertEqual(result.returncode,0,result.stderr)
