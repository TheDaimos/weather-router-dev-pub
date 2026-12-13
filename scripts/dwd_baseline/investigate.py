"""Christian Köhler – S2-03..06 read-only, reproducible source counterprobes.

Records observations, not approval of contract/default/export semantics.
Does not modify old tests, registry, maps, or provider code.
"""
from __future__ import annotations
import argparse
import ast
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import types

ROOT = Path(__file__).resolve().parents[2]
COMPONENT = ROOT / "custom_components/weather_router"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def differences(left, right, path=()):
    if isinstance(left, dict) and isinstance(right, dict):
        out = []
        for key in sorted(left.keys() | right.keys()):
            if key not in left or key not in right:
                out.append({"path": list(path + (key,)), "runtime": left.get(key),
                            "mirror": right.get(key)})
            else:
                out.extend(differences(left[key], right[key], path + (key,)))
        return out
    return [] if left == right else [{"path": list(path), "runtime": left, "mirror": right}]


def pure_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def functions(path, names, namespace):
    """Compile complete unchanged functions, with synthetic dependencies supplied."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    nodes = [node for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
             and node.name in names]
    if len(nodes) != len(names):
        raise ValueError("missing_or_duplicate_function")
    future = ast.ImportFrom(module="__future__", names=[ast.alias(name="annotations")], level=0)
    selected = ast.fix_missing_locations(ast.Module(body=[future, *nodes], type_ignores=[]))
    exec(compile(selected, str(path), "exec"), namespace)
    return namespace


def option_namespace():
    # Only the HA platform enumeration is supplied; actual constants and both
    # complete option merge/validation functions are executed unchanged.
    tree = ast.parse((COMPONENT / "const.py").read_text(encoding="utf-8"))
    tree.body = [node for node in tree.body if not (isinstance(node, ast.ImportFrom)
                 and node.module == "homeassistant.const")]
    namespace = {"__file__": str(COMPONENT / "const.py"),
                 "Platform": types.SimpleNamespace(SELECT="select")}
    exec(compile(tree, str(COMPONENT / "const.py"), "exec"), namespace)
    profiles = pure_module("_s2_profiles", COMPONENT / "consumer_profiles.py")
    namespace.update(Any=object, valid_entity_id=lambda value: value == "zone.home",
                     validate_consumer_profiles=profiles.validate_consumer_profiles)
    return functions(COMPONENT / "__init__.py", {"_validate_options", "_options_with_defaults"}, namespace)


def observations():
    runtime = read("custom_components/weather_router/consumer_capability_map.json")
    mirror = read("contracts/consumer_v1/capability-map.draft.json")
    registry = read("custom_components/weather_router/providers/registry.json")["providers"]
    defaults = {}
    for row in registry:
        tree = ast.parse((COMPONENT / ("providers/" + row["module"] + ".py")).read_text(encoding="utf-8"))
        cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == row["class"])
        identifier = next(ast.literal_eval(node.value) for node in cls.body if isinstance(node, ast.Assign)
                          and any(isinstance(target, ast.Name) and target.id == "id" for target in node.targets))
        if identifier in defaults:
            raise ValueError("duplicate_provider_identity")
        defaults[identifier] = row["default_enabled"]
    delta = differences(runtime, mirror)
    internal = {p + "/" + c for p, caps in runtime["providers"].items() for c in caps}
    physical = runtime["capability_physical_semantics"]["providers"]
    counts = Counter("numeric" if v["numeric"] else "non_numeric"
                     for caps in physical.values() for v in caps.values())
    findings = []
    for ref, explicit in runtime["candidate_semantics"].items():
        provider, cap = ref.split("/", 1)
        normalized = physical[provider][cap]
        if not normalized["numeric"] or explicit["quantity"] != normalized["quantity"]:
            findings.append({"ref": ref, "explicit": explicit, "normalized": normalized,
                             "old_test_requires_numeric": True})
    inv = read("docs/p6_010_island_inventory.v1.json")
    classification = read("docs/p6_010_island_classification.v1.json")
    utility = read("docs/p6_020_provider_utility.v1.json")
    orphan = read("docs/p6_030_orphan_graph.v1.json")
    public = runtime["public_capabilities"]
    time_module = pure_module("_s2_time_observations", COMPONENT / "time_normalization.py")
    times = []
    for field in ("data_time", "valid_time"):
        for value in ("2026-01-01T10:00:00Z", "2026-01-01T12:00:00+02:00",
                      "2026-01-01T10:00:00", "broken", None):
            result = time_module.normalize_provider_time("noaa_swpc", "aurora_ovation_latest", field, value)
            times.append({"field": field, "input": value, "iso": result.iso,
                          "role": result.role, "status": result.status, "reason": result.reason})
    export = json.loads(subprocess.check_output(["node", str(ROOT / "scripts/dwd_baseline/export_counterprobe.cjs")], text=True, encoding="utf-8"))
    return {"creator": "Christian Köhler", "basis": "4cd553e0140fe61e32a18b1802db6d46ce06f2ce",
        "approval_of_semantics": False, "runtime_repair_performed": False,
        "counts": {"providers": len(runtime["providers"]), "internal": len(internal), "public": len(public), **counts},
        "map_differences": delta,
        "historical_map_differences": read("docs/dwd/baseline/STAGE2B-COUNTERPROBES.json")["map_differences"],
        "removed_public_ids_from_mirror": sorted(mirror["public_capabilities"].keys() - public.keys()),
        "physical_pilot_counterexamples": findings,
        "p6_missing": {
            "inventory_public": sorted(public.keys() - {row["id"] for row in inv["entries"]}),
            "classification_public": sorted(public.keys() - {row["id"] for row in classification["entries"]}),
            "utility_providers": sorted(runtime["providers"].keys() - {row["provider_id"] for row in utility["providers"]}),
            "orphan_internal": sorted(internal - {row["internal_ref"] for row in orphan["internal_nodes"]}),
            "orphan_public": sorted(public.keys() - {row["public_id"] for row in orphan["public_nodes"]})},
        "registry_current_defaults": defaults,
        "provider_time_counterprobes": times, "export_counterprobe": export,
        "source_hashes": {name: hashlib.sha256((ROOT / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
            for name in ("custom_components/weather_router/consumer_capability_map.json",
                         "contracts/consumer_v1/capability-map.draft.json",
                         "custom_components/weather_router/providers/registry.json",
                         "custom_components/weather_router/time_normalization.py")}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(observations(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
