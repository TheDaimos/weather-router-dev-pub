"""Christian Köhler – R10 actual consent eligibility/provider code, fake HTTP/HA.

No live GBIF traffic, HA installation or runtime mutation. The actual websocket
eligibility comprehensions are executed; transport/auth/trace-shell are not HA-tested.
"""
from __future__ import annotations
import argparse
import ast
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys
import types
from urllib.parse import urlsplit, parse_qsl

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "custom_components/weather_router"
spec = importlib.util.spec_from_file_location("_r10_audit", ROOT / "scripts/dwd_baseline/investigate.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def environment():
    options = audit.option_namespace()
    profiles = audit.pure_module("_r10_profiles", C / "consumer_profiles.py")
    mapping = audit.read("custom_components/weather_router/consumer_capability_map.json")
    registry = audit.read("custom_components/weather_router/providers/registry.json")["providers"]
    row = next(r for r in registry if r["class"] == "GbifBiodiversityProvider")
    requests = []
    class Response:
        async def __aenter__(self): return self
        async def __aexit__(self, *args): return False
        def raise_for_status(self): pass
        async def json(self, **kwargs):
            return {"usage":{"key":"12345","name":"Synthetic taxon","canonicalName":"Synthetic taxon","rank":"SPECIES","status":"ACCEPTED"},
                    "diagnostics":{"matchType":"EXACT","confidence":100}}
    def get(url, **kwargs):
        requests.append({"url":url,"timeout":kwargs.get("timeout")})
        return Response()
    session = types.SimpleNamespace(get=get)
    package = types.ModuleType("_r10_runtime")
    package.__path__ = [str(C)]
    provider_package = types.ModuleType("_r10_runtime.providers")
    provider_package.__path__ = [str(C / "providers")]
    diagnostic = types.ModuleType("_r10_runtime.diagnostic_center")
    diagnostic.observed_clientsession = lambda hass, provider, client:client
    sys.modules[package.__name__] = package
    sys.modules[provider_package.__name__] = provider_package
    sys.modules[diagnostic.__name__] = diagnostic
    const_module = types.ModuleType(package.__name__ + ".const")
    const_module.__dict__.update(options)
    sys.modules[const_module.__name__] = const_module
    consent = audit.pure_module(package.__name__ + ".gbif_consent", C / "gbif_consent.py")
    # Execute the entire provider; only external HA/type imports are fixtures.
    path = C / "providers/gbif_biodiversity.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    tree.body = [n for n in tree.body if not (isinstance(n,ast.ImportFrom)
                 and ((n.module or "").startswith("homeassistant") or (n.level == 1 and n.module is None)))]
    module = types.ModuleType("_r10_runtime.providers.gbif_biodiversity")
    module.__file__ = str(path)
    module.__package__ = provider_package.__name__
    module.__dict__.update(HomeAssistant=object, async_get_clientsession=lambda hass:session,
                          CapabilityInfo=lambda **kw:types.SimpleNamespace(**kw),
                          ProviderInfo=lambda **kw:types.SimpleNamespace(**kw),
                          NetworkTargetInfo=lambda **kw:types.SimpleNamespace(**kw))
    sys.modules[module.__name__] = module
    exec(compile(tree,str(path),"exec"), module.__dict__)
    provider = module.GbifBiodiversityProvider()
    provider.router_domains = tuple(row["domains"])
    provider.router_default_enabled = row["default_enabled"]
    capability = provider.capabilities()[0]
    public_id = mapping["providers"][provider.id][capability.id][0]
    candidate = types.SimpleNamespace(provider=provider, capability=capability, public_id=public_id,
        semantics={**mapping["capability_source_semantics"]["providers"][provider.id][capability.id],
                   **mapping["capability_observation_semantics"]["providers"][provider.id][capability.id]})
    ns = {"__package__":package.__name__, "DOMAIN":"weather_router",
          "CONF_ROUTER_ENABLED":"router_enabled", "CONF_ENABLED_DOMAINS":"enabled_domains", "CONF_ENABLED_PROVIDERS":"enabled_providers",
          "urlsplit":urlsplit, "parse_qsl":parse_qsl}
    source = ast.parse((C / "consumer_api.py").read_text(encoding="utf-8"))
    constants = [n for n in source.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
                 and n.targets[0].id in {"_SENSITIVE_QUERY_KEYS","_CIVIL_PROTECTION_PUBLIC_IDS","_SECURITY_PUBLIC_IDS"}]
    exec(compile(ast.Module(body=constants,type_ignores=[]),"<actual consumer constants>","exec"),ns)
    funcs = {"_entries","_runtime_state","_candidate_enabled","_public_metadata","_coverage_contract_allows",
             "_machine_coverage_declared","_spatial_contexts","_context_supported","_requirements_match",
             "_raster_machine_coverage","_resolve_candidate","_candidate_trace_key","_safe_public_url","_normalize_raster"}
    audit.functions(C / "consumer_api.py",funcs,ns)
    for kind in ("lightning","thunder"):
        helper = audit.pure_module(package.__name__ + "." + kind + "_semantics", C / (kind + "_semantics.py"))
        ns["apply_" + kind + "_resource_semantics"] = getattr(helper,"apply_" + kind + "_resource_semantics")
    audit.pure_module(package.__name__ + ".time_normalization", C / "time_normalization.py")
    ns.update(profile_allows_provider=profiles.profile_allows_provider,
              profile_allows_candidate=profiles.profile_allows_candidate)
    resolve_node = next(n for n in source.body if isinstance(n,ast.AsyncFunctionDef) and n.name == "websocket_consumer_resolve")
    names = {"globally_enabled_candidates","profile_candidates","eligible"}
    comprehensions = [n for n in resolve_node.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names]
    assert len(comprehensions) == 3
    eligibility = compile(ast.Module(body=comprehensions,type_ignores=[]),"<actual resolve eligibility>","exec")
    return types.SimpleNamespace(options=options, profiles=profiles, mapping=mapping,
        registry=registry, row=row, requests=requests, session=session, provider=provider,
        module=module, consent=consent, public_id=public_id, candidate=candidate,
        ns=ns, eligibility=eligibility)


async def observations():
    env = environment()
    options, profiles, mapping = env.options, env.profiles, env.mapping
    row, requests, provider = env.row, env.requests, env.provider
    public_id, candidate, ns, eligibility = env.public_id, env.candidate, env.ns, env.eligibility
    cases = [
        ("fresh_without_explicit_decision",{},None),
        ("explicit_provider_excluded",{"enabled_providers":["dwd"]},None),
        ("explicit_domain_excluded",{"enabled_domains":["weather"]},None),
        ("explicit_router_off",{"router_enabled":False},None),
        ("explicit_empty_provider_list",{"enabled_providers":[]},None),
        ("explicit_empty_domain_list",{"enabled_domains":[]},None),
        ("explicit_gbif_and_domain_on",{"enabled_providers":["gbif_biodiversity"],"enabled_domains":["biological_hazards"]},None),
        ("profile_excludes_gbif",{}, {"enabled":True,"excluded_providers":["gbif_biodiversity"]}),
        ("profile_weather_only",{}, {"enabled":True,"allowed_domains":["weather"]}),
        ("profile_cannot_enable_globally_disabled_domain",{"enabled_domains":["weather"]},{"enabled":True,"allowed_domains":["biological_hazards"]})]
    cases.extend([
        ("explicit_consent", {"gbif_domain_consent": True}, None),
        ("consented_profile_excludes_gbif", {"gbif_domain_consent": True}, {"enabled": True, "excluded_providers": ["gbif_biodiversity"]}),
        ("profile_cannot_grant_consent", {}, {"enabled": True, "allowed_domains": ["biological_hazards"]}),
    ])
    results = []
    for name,saved,profile in cases:
        original = deepcopy(saved)
        merged = options["_options_with_defaults"](saved)
        assert saved == original
        runtime = types.SimpleNamespace(routing_settings=lambda:merged)
        entry = types.SimpleNamespace(options=merged,runtime_data=runtime)
        hass = types.SimpleNamespace(config_entries=types.SimpleNamespace(async_entries=lambda domain:[entry]))
        ready,state = ns["_runtime_state"](hass)
        global_ok,reason = ns["_candidate_enabled"](state,provider,public_id)
        profile_ok,profile_reason = profiles.profile_allows_capability(profile,mapping,public_id)
        ns.update(state=state,public_id=public_id,profile=profile,mapping=mapping,all_candidates=[candidate],
                  context={"type":"global"},requirements={})
        exec(eligibility,ns)
        eligible = ns["eligible"] if profile_ok else []
        before = len(requests)
        resource = None
        if eligible:
            resource,_,_ = await ns["_resolve_candidate"](hass,candidate,{"type":"global"},{},{})
        results.append({"case":name,"registry_default":row["default_enabled"],"provider_default_or_saved_enabled":provider.id in state["enabled_providers"],
            "domain_default_or_saved_enabled":"biological_hazards" in state["enabled_domains"],
            "explicit_activation_in_saved_options":bool(saved.get("enabled_domains") and "biological_hazards" in saved["enabled_domains"]),
            "explicit_provider_choice_in_saved_options":"enabled_providers" in saved,
            "explicit_domain_choice_in_saved_options":"enabled_domains" in saved,
            "ready":ready,"global_eligible":global_ok,"global_reason":reason,"profile_allows_public":profile_ok,
            "profile_allows_provider":profiles.profile_allows_provider(profile,provider.id),
            "profile_allows_candidate":profiles.profile_allows_candidate(profile,candidate.semantics)[0],
            "profile_reason":profile_reason,"eligible_candidates":len(eligible),"synthetic_http_requests":len(requests)-before,
            "tile_descriptor_produced":bool(resource and resource.get("tile_url")),"tile_pixels_downloaded":False,
            "saved_options_unchanged":saved==original,
            "other_weather_provider_eligible":ns["_candidate_enabled"](state,types.SimpleNamespace(id="dwd",router_domains=("weather",)),"weather.radar.precipitation")[0]})
    assert results[0]["synthetic_http_requests"] == 0 and not results[0]["explicit_activation_in_saved_options"]
    assert results[10]["synthetic_http_requests"] == 1
    assert all(row["synthetic_http_requests"] == 0 for i,row in enumerate(results) if i != 10)
    return {"creator":"Christian Köhler","synthetic":True,"real_network":False,"ha_real_test":False,
        "scope":"Actual current merge, runtime-state, eligibility functions and resolver/provider method with fake HA/HTTP; not full HA websocket transport/auth proof.",
        "verdict":"REPAIRED: explicit GBIF consent required in addition to existing gates; profiles cannot override",
        "runtime_changes_performed":True,"cases":results,"captured_synthetic_requests":requests}


if __name__ == "__main__":
    import asyncio
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    args = p.parse_args()
    args.output.write_text(json.dumps(asyncio.run(observations()),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
