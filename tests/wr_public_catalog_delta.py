"""Christian Köhler – explicit historical catalog + approved OPERA metadata delta.

Historical P5/P6 JSON stays byte-exact. Current views append three approved
diagnostic paths; their checks never imply scientific raster authorization.
"""
from copy import deepcopy
from functools import lru_cache
import hashlib
import importlib.util
import json
from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_IDS = {"weather.opera.rate_discovery", "weather.opera.dbzh_discovery", "weather.opera.rate_history"}
INTERNAL_IDS = {"opera_rate_discovery", "opera_dbzh_discovery", "opera_rate_history"}
HISTORICAL_SHA = "1d4f60d918e937322e624edab08b30449c0d4d5cfb3d248d77895c96f58f1081"


def historical_catalog():
    raw = (ROOT / "docs/dwd/baseline/R2-HISTORICAL-CATALOG.json").read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(raw).hexdigest() == HISTORICAL_SHA
    return json.loads(raw)


def expected_count(historical, kind="public"):
    # Older P3/P4 snapshots predate the already existing Aurora grid (226->227).
    additions = {("public", 226): 1 + 3, ("public", 227): 3,
                 ("internal", 280): 3, ("providers", 38): 1, ("non_numeric", 81): 3}
    return historical + additions[(kind, historical)]


def assert_catalog_delta(case, mapping=None):
    if mapping is None:
        mapping = json.loads((ROOT / "custom_components/weather_router/consumer_capability_map.json").read_text(encoding="utf-8"))
    old = historical_catalog()
    without_opera = deepcopy(mapping)
    case.assertEqual(set(mapping["providers"]["opera"]), INTERNAL_IDS)
    case.assertEqual(set(mapping["public_capabilities"]) - set(old["public_capabilities"]), PUBLIC_IDS)
    for cap, targets in mapping["providers"]["opera"].items():
        case.assertEqual(targets, ["weather.opera." + cap.removeprefix("opera_")])
        case.assertEqual(mapping["capability_resource_types"]["providers"]["opera"][cap], "value")
        physical = mapping["capability_physical_semantics"]["providers"]["opera"][cap]
        case.assertEqual(physical, {"numeric":False,"quantity":None,"unit_source":"not_applicable"})
        source = mapping["capability_source_semantics"]["providers"]["opera"][cap]
        case.assertEqual(source["measurement_method"], "metadata_discovery_only")
        time = mapping["capability_time_semantics"]["providers"]["opera"][cap]
        case.assertEqual(time["freshness_policy"], "not_applicable")
        case.assertEqual(time["data_time"], "not_applicable")
        case.assertEqual(mapping["capability_coverage_semantics"]["providers"]["opera"][cap]["routing_authority"], "none")
        case.assertIsNone(mapping["candidate_semantics"]["opera/" + cap]["quantity"])
        case.assertIsNone(mapping["candidate_semantics"]["opera/" + cap]["unit"])
    without_opera["providers"].pop("opera")
    for key in mapping:
        if key.startswith("capability_") and isinstance(mapping[key], dict) and "providers" in mapping[key]:
            without_opera[key]["providers"].pop("opera")
    for cap in INTERNAL_IDS:
        without_opera["candidate_semantics"].pop("opera/" + cap)
    for public in PUBLIC_IDS:
        case.assertEqual(mapping["public_capabilities"][public]["resource_types"], ["value"])
        without_opera["public_capabilities"].pop(public)
    case.assertEqual(without_opera, old, "All historical contract fields must remain identical")


def with_opera_delta(kind, historical):
    delta = json.loads((ROOT / "docs/dwd/baseline/R2-CATALOG-DELTA.json").read_text(encoding="utf-8"))[kind]
    result = deepcopy(historical)
    result["historical_summary"] = deepcopy(historical["summary"])
    for key, value in delta["summary_increments"].items():
        result["summary"][key] += value
    for key, rows in delta["append"].items():
        result[key].extend(deepcopy(rows))
    result["summary"].update(delta.get("summary_fields", {}))
    return result


@lru_cache(maxsize=1)
def option_namespace():
    spec = importlib.util.spec_from_file_location("_r3_investigation", ROOT / "scripts/dwd_baseline/investigate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.option_namespace()


def assert_fresh_install_default(case, entry, historical_enabled=False):
    # Resolve class identity, including three separate NINA classes in one module.
    path = ROOT / ("custom_components/weather_router/providers/" + entry["module"] + ".py")
    tree = ast.parse(path.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == entry["class"])
    provider = next(ast.literal_eval(node.value) for node in cls.body if isinstance(node, ast.Assign)
                    and any(isinstance(target, ast.Name) and target.id == "id" for target in node.targets))
    case.assertNotEqual(provider, "gbif_biodiversity", "Specific biological domain opt-in remains unresolved")
    case.assertIs(entry["default_enabled"], True)
    merge = option_namespace()["_options_with_defaults"]
    case.assertIn(provider, merge({})["enabled_providers"])
    saved = {"enabled_providers":[],"enabled_domains":[],"router_enabled":False,"show_sidebar_panel":False}
    original = deepcopy(saved)
    merged = merge(saved)
    case.assertEqual(saved, original)
    for key in saved:
        case.assertEqual(merged[key], saved[key])


def assert_aurora_time_boundary(case):
    # Exercise the unchanged functions through the existing executable probes.
    import test_dwd_baseline_investigation as probes
    test = probes.SemanticCounterprobes("test_actual_consumer_time_boundary_uses_registry_and_preserves_missing")
    test.test_actual_consumer_time_boundary_uses_registry_and_preserves_missing()
    test.test_aurora_declared_roles_offsets_missing_and_invalid_time()


def assert_export_header_trace_binding(case):
    import subprocess
    result = json.loads(subprocess.check_output(["node", str(ROOT / "scripts/dwd_baseline/export_counterprobe.cjs")], text=True, encoding="utf-8"))
    current, changed = result["header"]
    case.assertEqual(current, {"trace":"current","label":"✓ Export2Git","highlighted":True})
    case.assertEqual(changed, {"trace":"different","label":"Export2Git","highlighted":False})
