"""Christian Köhler – WR-DWD-BASELINE-01, stage 1. No runtime imports/changes."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

BASE = "4cd553e0140fe61e32a18b1802db6d46ce06f2ce"
ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = ROOT / "docs/dwd/baseline/PRE-CHANGE.json"
SNAPSHOT_SHA256 = "1ee431fd11464fcdcacb84d517b00b69639373a97388a0620574aa4c10580f63"
EXCEPTIONS = ROOT / "docs/dwd/baseline/STAGE2A-EXCEPTIONS.json"
EXCEPTIONS_SHA256 = "5023da8ffd57051a8ed7a042c8f6756cc8502574c5084696a55fb5d9f0e00715"
EXTRA = ROOT / "docs/dwd/baseline/R1-R8-ADDITIONAL-PROTECTED.json"
EXTRA_SHA256 = "fc5130bbe0d39902cbe4ea4e2b2ff6966a67ed56a9551e9dd76b164d0f02eb71"
REPAIRS = ROOT / "docs/dwd/baseline/R1-R8-EXCEPTIONS.json"
REPAIRS_SHA256 = "b1b33896995cfd7a50ddab5b676f2b90bac871fc22f3ab6a1360786dc63fec00"
REPAIR_PATHS = ('contracts/consumer_v1/capability-map.draft.json', 'custom_components/weather_router/providers/smithsonian_volcanoes.py', 'scripts/dwd_baseline/investigate.py', 'tests/test_coverage_semantics.py', 'tests/test_dwd_baseline_investigation.py', 'tests/test_dwd_baseline_versions.py', 'tests/test_git_export_frontend.cjs', 'tests/test_observation_semantics.py', 'tests/test_p4_flood_inventory.py', 'tests/test_p4_quake_inventory.py', 'tests/test_p4_tropical_inventory.py', 'tests/test_p4_volcano_implementation.py', 'tests/test_p4_volcano_static_acceptance.py', 'tests/test_p5_aviation_implementation.py', 'tests/test_p5_aviation_inventory.py', 'tests/test_p5_aviation_static_acceptance.py', 'tests/test_p5_bio_implementation.py', 'tests/test_p5_bio_intent_design.py', 'tests/test_p5_bio_inventory.py', 'tests/test_p5_bio_static_acceptance.py', 'tests/test_p5_civil_implementation.py', 'tests/test_p5_civil_inventory.py', 'tests/test_p5_civil_static_acceptance.py', 'tests/test_p5_pollen_static_acceptance.py', 'tests/test_p5_security_implementation.py', 'tests/test_p5_security_static_acceptance.py', 'tests/test_p5_space_implementation.py', 'tests/test_p5_space_inventory.py', 'tests/test_p5_space_static_acceptance.py', 'tests/test_p6_010_island_classification.py', 'tests/test_p6_010_island_inventory.py', 'tests/test_p6_020_provider_utility.py', 'tests/test_p6_030_orphan_graph.py', 'tests/test_physical_semantics.py', 'tests/test_resource_types.py', 'tests/test_routing_diagnostics_responsive.py', 'tests/test_routing_invariants.py', 'tests/test_source_semantics.py', 'tests/test_time_semantics.py', 'tests/test_topic_taxonomy.py')
ADDITIONS = ("deploy-relay.json", "docs/dwd/", "scripts/dwd_baseline/",
             "tests/test_dwd_baseline_preservation.py",
             "tests/test_dwd_baseline_versions.py",
             "tests/test_dwd_baseline_investigation.py",
             "tests/wr_public_catalog_delta.py",
             "tests/test_dwd_baseline_repairs.py",
             "tests/test_dwd_final_remainder.py",
             "tests/test_dwd_r12_structure.py",
             "tests/test_dwd_dra126_hotfix.py",
             "tests/test_dwd_real01_build.py", "tests/wr_real01_build_contract.py",
             ".github/workflows/dwd-baseline-stage1.yml")


def digest(data):
    return hashlib.sha256(data).hexdigest()


FINAL_EXTRA = ROOT / "docs/dwd/baseline/FINAL-ADDITIONAL-PROTECTED.json"
FINAL_EXTRA_SHA256 = "6d51c9a1720b7a870ddbe2b2ef21f1c22f396e89db9737a8fc2ac996b1ee5b7c"
FINAL_POLICY = ROOT / "docs/dwd/baseline/FINAL-EXCEPTIONS.json"
FINAL_POLICY_SHA256 = "055b9ecab9e10779c43d50aa272d26592c6307ae03a3d7aefe13432fddacb345"
FINAL_PATHS = ('custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js', 'scripts/dwd_baseline/r8b_counterprobe.cjs', 'scripts/verify_m2_structure.py', 'tests/test_dwd_baseline_investigation.py', 'tests/test_dwd_baseline_repairs.py', 'tests/test_dwd_baseline_versions.py')

CONSENT_POLICY = ROOT / "docs/dwd/baseline/R10-R11-EXCEPTIONS.json"
CONSENT_POLICY_SHA256 = "437085611f150be1e3b57fdb13870156a3a333f9e8b07191ecff919dc1c56dbd"
CONSENT_EXTRA = ROOT / "docs/dwd/baseline/R10-R11-ADDITIONAL-PROTECTED.json"
CONSENT_EXTRA_SHA256 = "b2623b6f564ee5ff06474a557a9992e8ec396d6f7d0de0a404127da0c04b2b7e"
CONSENT_PATHS = ('custom_components/weather_router/__init__.py', 'custom_components/weather_router/const.py', 'custom_components/weather_router/consumer_api.py', 'custom_components/weather_router/frontend/weather-router-lab-routing.js', 'custom_components/weather_router/providers/gbif_biodiversity.py', 'custom_components/weather_router/websocket_api.py', 'scripts/dwd_baseline/gbif_activation_probe.py', 'scripts/verify_m2_structure.py', 'tests/test_dwd_baseline_versions.py', 'tests/test_dwd_final_remainder.py', 'tests/test_p5_bio_intent_design.py', 'tests/test_p5_bio_inventory.py', 'tests/test_p5_bio_static_acceptance.py')

R12_POLICY = ROOT / "docs/dwd/baseline/R12-PRESERVATION.json"
R12_POLICY_SHA256 = "594aa812dacf24efee240c72d01f5c650a2de88196ff6b82058b3196063f764d"
R12_PATHS = ("scripts/verify_m2_structure.py", "tests/test_dwd_final_remainder.py")

BUILD_POLICY = ROOT / "docs/dwd/real01-build/BUILD-PRESERVATION.json"
BUILD_POLICY_SHA256 = "f59bbf0dfff5df976a1d91467a60658c74522ffa44a34887a57eb46db8ef5247"
BUILD_PATHS = ('custom_components/weather_router/__init__.py', 'custom_components/weather_router/const.py', 'custom_components/weather_router/frontend/weather-router-lab-dev-loader.js', 'custom_components/weather_router/frontend/weather-router-lab.js', 'custom_components/weather_router/manifest.json', 'tests/test_dwd_baseline_preservation.py', 'tests/test_dwd_baseline_versions.py', 'tests/test_dwd_final_remainder.py', 'tests/test_dwd_gbif_repair.py', 'tests/wr_public_version_contract.py')
HOTFIX_POLICY = ROOT / "docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json"
HOTFIX_SHA256 = "d6bb5ca78afe50f4557dade23d9985b4aa9c8ecaa2dc689d70b325e9b9581f3e"
BUILD_RUNTIME_PATHS = ('custom_components/weather_router/__init__.py', 'custom_components/weather_router/const.py', 'custom_components/weather_router/frontend/weather-router-lab-dev-loader.js', 'custom_components/weather_router/frontend/weather-router-lab.js', 'custom_components/weather_router/manifest.json')


def _build_snapshot():
    raw = BUILD_POLICY.read_bytes()
    if inventory_digest(raw) != BUILD_POLICY_SHA256:
        raise ValueError("build_inventory_changed")
    data = json.loads(raw.decode("utf-8"))
    if data["handoff_commit"] != "9ef2890534e6a7c6f0b4c4941c438c24fdd2c8d5" or set(data["runtime_metadata"]) != set(BUILD_RUNTIME_PATHS):
        raise ValueError("unauthorized_build_metadata_scope")
    raw = HOTFIX_POLICY.read_bytes()
    if inventory_digest(raw) != HOTFIX_SHA256:
        raise ValueError("hotfix_inventory_changed")
    hotfix = json.loads(raw.decode("utf-8"))
    change = hotfix["runtime_override"]
    name = "custom_components/weather_router/__init__.py"
    if (change["path"] != name or change["before_sha256"] != data["runtime_metadata"][name]["approved_sha256"]
            or change["old_literal"] != 'LAB_FRONTEND_REV = "real01-dev1-loader334"'
            or change["new_literal"] != 'LAB_FRONTEND_REV = "2026-12-14-wr-v1.0.4-dev1-loader334"'):
        raise ValueError("unauthorized_hotfix_scope")
    row = data["runtime_metadata"][name].copy()
    row.update(approved_sha256=change["approved_sha256"], approved_git_blob=change["approved_git_blob"])
    row["replacements"] = row["replacements"] + [[change["old_literal"], change["new_literal"]]]
    data["runtime_metadata"][name] = row
    overrides = {r["path"]:r for r in hotfix["exception_overrides"]}
    if set(overrides) != {name, "tests/test_dwd_final_remainder.py"}:
        raise ValueError("unauthorized_hotfix_exceptions")
    data["exceptions"] = [overrides.get(r["path"],r) for r in data["exceptions"]]
    data["new_files"].update(hotfix["frozen_files"])
    return data


def _r12_snapshot():
    raw = R12_POLICY.read_bytes()
    if inventory_digest(raw) != R12_POLICY_SHA256:
        raise ValueError("r12_inventory_changed")
    data = json.loads(raw.decode("utf-8"))
    if data["handoff_commit"] != "ec72ceb781f949eda30c643d89ed0cffc3931345" or len(data["runtime"]) != 184:
        raise ValueError("r12_baseline_changed")
    return data


def _r12_verify(root, data=None):
    """Strict current runtime/contract identities; older approved blobs are forbidden."""
    root = Path(root)
    live = data is None
    data = _r12_snapshot() if live else data
    entries = {**data["runtime"], **data["contracts"], **data["new_tests"], **data.get("historical_documents", {})}
    index = {}
    for row in subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=root).split(b"\0"):
        if row:
            info, name = row.split(b"\t", 1)
            index[name.decode("utf-8")] = info.decode().split()
    errors = []
    for name, item in entries.items():
        path = root / name
        if not path.is_file() or path.is_symlink():
            errors.append("r12_missing:" + name)
            continue
        raw = path.read_bytes()
        approved = _build_snapshot()["runtime_metadata"].get(name) if live else None
        if live and name not in data["runtime"]:
            approved = next((row for row in _build_snapshot()["exceptions"] if row["path"] == name), None)
        expected_sha = approved["approved_sha256"] if approved else item["sha256"]
        expected_blob = approved["approved_git_blob"] if approved else item["git_blob"]
        if digest(canonical(raw, item)) != expected_sha and digest(raw) != item.get("lfs_oid"):
            errors.append("r12_changed:" + name)
        if index.get(name) != [item["git_mode"], expected_blob, "0"]:
            errors.append("r12_index_changed:" + name)
    return errors


def inventory_digest(data):
    # Git's text normalization also applies to the newly frozen JSON file.
    # Content changes remain detectable on both Windows and POSIX checkouts.
    return digest(data.replace(b"\r\n", b"\n"))


def canonical(data, item):
    # Only Git text blobs originally in LF; binary artwork is byte-exact.
    return data.replace(b"\r\n", b"\n") if item["lf_text"] else data


def approved_exceptions(snapshot, raw=None):
    raw = EXCEPTIONS.read_bytes() if raw is None else raw
    if inventory_digest(raw) != EXCEPTIONS_SHA256:
        raise ValueError("approved_exception_inventory_changed")
    policy = json.loads(raw.decode("utf-8"))
    if policy["baseline"] != BASE or policy["runtime_repairs_authorized"] is not False:
        raise ValueError("unauthorized_exception_scope")
    result = {}
    for entry in policy["exceptions"]:
        name = entry["path"]
        if (name in result or name not in snapshot["files"]
                or not name.startswith("tests/") or not name.endswith(".py")
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["replaces_problem_ids"] or not entry["reason"]
                or not entry["authorization"] or not entry["countertests"]):
            raise ValueError("unauthorized_exception:" + name)
        result[name] = entry
    repair_raw = REPAIRS.read_bytes()
    if inventory_digest(repair_raw) != REPAIRS_SHA256:
        raise ValueError("approved_repair_inventory_changed")
    repairs = json.loads(repair_raw.decode("utf-8"))
    seen = set()
    for entry in repairs["exceptions"]:
        name = entry["path"]
        if (name in seen or name not in REPAIR_PATHS or name not in snapshot["files"]
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["authorization"] or not entry["reason"] or not entry["countertests"]):
            raise ValueError("unauthorized_repair:" + name)
        seen.add(name)
        result[name] = entry
    if seen != set(REPAIR_PATHS):
        raise ValueError("incomplete_repair_inventory")
    raw_final = FINAL_POLICY.read_bytes()
    if inventory_digest(raw_final) != FINAL_POLICY_SHA256:
        raise ValueError("final_exception_inventory_changed")
    final = json.loads(raw_final.decode("utf-8"))
    seen = set()
    for entry in final["exceptions"]:
        name = entry["path"]
        if (name in seen or name not in FINAL_PATHS or name not in snapshot["files"]
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["authorization"] or not entry["reason"] or not entry["countertests"]):
            raise ValueError("unauthorized_final_exception:" + name)
        seen.add(name)
        result[name] = entry
    if seen != set(FINAL_PATHS):
        raise ValueError("incomplete_final_inventory")
    raw_consent = CONSENT_POLICY.read_bytes()
    if inventory_digest(raw_consent) != CONSENT_POLICY_SHA256:
        raise ValueError("consent_exception_inventory_changed")
    consent = json.loads(raw_consent.decode("utf-8"))
    seen = set()
    for entry in consent["exceptions"]:
        name = entry["path"]
        if (name in seen or name not in CONSENT_PATHS or name not in snapshot["files"]
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["authorization"] or not entry["reason"] or not entry["countertests"]):
            raise ValueError("unauthorized_consent_exception:" + name)
        seen.add(name)
        result[name] = entry
    if seen != set(CONSENT_PATHS):
        raise ValueError("incomplete_consent_inventory")
    seen = set()
    for entry in _r12_snapshot()["exceptions"]:
        name = entry["path"]
        if (name in seen or name not in R12_PATHS or name not in snapshot["files"]
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["authorization"] or not entry["reason"] or not entry["countertests"]):
            raise ValueError("unauthorized_r12_exception:" + name)
        seen.add(name)
        result[name] = entry
    if seen != set(R12_PATHS):
        raise ValueError("incomplete_r12_inventory")
    seen = set()
    for entry in _build_snapshot()["exceptions"]:
        name = entry["path"]
        if (name in seen or name not in BUILD_PATHS or name not in snapshot["files"]
                or entry["original_git_blob"] != snapshot["files"][name]["git_blob"]
                or entry["git_mode"] != snapshot["files"][name]["git_mode"]
                or not entry["authorization"] or not entry["reason"] or not entry["countertests"]):
            raise ValueError("unauthorized_build_exception:" + name)
        seen.add(name)
        result[name] = entry
    if seen != set(BUILD_PATHS):
        raise ValueError("incomplete_build_inventory")
    return result


def protected_snapshot():
    raw = SNAPSHOT.read_bytes()
    if inventory_digest(raw) != SNAPSHOT_SHA256:
        raise ValueError("frozen_inventory_changed")
    snapshot = json.loads(raw.decode("utf-8"))
    raw = EXTRA.read_bytes()
    if inventory_digest(raw) != EXTRA_SHA256:
        raise ValueError("additional_inventory_changed")
    extra = json.loads(raw.decode("utf-8"))
    if extra["source_commit"] != "1fc00b07519b9a50975f55141d0e159dbd380d7b" or set(extra["files"]) & set(snapshot["files"]):
        raise ValueError("additional_inventory_scope")
    snapshot["files"].update(extra["files"])
    raw = FINAL_EXTRA.read_bytes()
    if inventory_digest(raw) != FINAL_EXTRA_SHA256:
        raise ValueError("final_additional_inventory_changed")
    extra = json.loads(raw.decode("utf-8"))
    if extra["source_commit"] != "ae18b4239c8957efa390a285e79b392bb2d34dde" or set(extra["files"]) & set(snapshot["files"]):
        raise ValueError("final_additional_scope")
    snapshot["files"].update(extra["files"])
    raw = CONSENT_EXTRA.read_bytes()
    if inventory_digest(raw) != CONSENT_EXTRA_SHA256:
        raise ValueError("consent_additional_inventory_changed")
    extra = json.loads(raw.decode("utf-8"))
    if extra["handoff_commit"] != "37ef07a5c99e742703a971ec06468731000eb81d" or set(extra["files"]) & set(snapshot["files"]):
        raise ValueError("consent_additional_scope")
    snapshot["files"].update(extra["files"])
    extra = _build_snapshot()["additional_old_files"]
    if set(extra) & set(snapshot["files"]):
        raise ValueError("build_additional_scope")
    snapshot["files"].update(extra)
    return snapshot


def verify(root=ROOT, snapshot=None, exceptions=None):
    """Fail closed on changed/deleted old files or unauthorized new source files."""
    root = Path(root)
    errors = []
    real_snapshot = snapshot is None
    if real_snapshot:
        try:
            snapshot = protected_snapshot()
        except ValueError as exc:
            return [str(exc)]
    if snapshot.get("source_commit") != BASE or snapshot.get("exceptions") != []:
        errors.append("stage1_baseline_or_exceptions_changed")
    if exceptions is None:
        try:
            exceptions = approved_exceptions(snapshot) if real_snapshot else {}
        except (ValueError, KeyError) as exc:
            errors.append(str(exc))
            exceptions = {}
    for name, item in snapshot["files"].items():
        path = root / name
        if not path.is_file() or path.is_symlink():
            errors.append("missing_or_symlink:" + name)
            continue
        data = path.read_bytes()
        if item.get("lfs_oid"):
            # Either the exact Git pointer or its separately verified LFS content.
            okay = (digest(data) == item["lfs_oid"]
                    or digest(canonical(data, item)) == item["sha256"])
        else:
            okay = digest(canonical(data, item)) == item["sha256"]
        if name in exceptions:
            okay = okay or digest(canonical(data, item)) == exceptions[name]["approved_sha256"]
        if not okay:
            errors.append("changed:" + name)
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root, capture_output=True, check=True)
    for raw in result.stdout.split(b"\0"):
        if not raw:
            continue
        name = raw.decode("utf-8")
        if name not in snapshot["files"] and not any(
                name.startswith(prefix) if prefix.endswith("/") else name == prefix
                for prefix in ADDITIONS):
            errors.append("unapproved_addition:" + name)
    # Also inspect the Git index: a staged change must not hide behind an
    # unchanged working file (and file-mode changes are part of the tree).
    staged = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=root)
    indexed = set()
    for raw in staged.split(b"\0"):
        if not raw:
            continue
        info, raw_name = raw.split(b"\t", 1)
        name = raw_name.decode("utf-8")
        indexed.add(name)
        item = snapshot["files"].get(name)
        mode, oid, stage = info.decode().split()
        allowed_blobs = {item["git_blob"]} if item and "git_blob" in item else set()
        if name in exceptions:
            allowed_blobs.add(exceptions[name]["approved_git_blob"])
        if item and "git_blob" in item and (
                oid not in allowed_blobs or stage != "0" or mode != item["git_mode"]):
            errors.append("index_changed:" + name)
    for name, item in snapshot["files"].items():
        if "git_blob" in item and name not in indexed:
            errors.append("index_missing:" + name)
    if real_snapshot:
        errors.extend(_r12_verify(root))
        for name, item in _build_snapshot()["new_files"].items():
            path = root / name
            if not path.is_file() or inventory_digest(path.read_bytes()) != item["sha256"]:
                errors.append("build_new_file_changed:" + name)
        # REAL-01-PREP: individually authorized deployment metadata, no runtime exception.
        deployment_manifest = root / "deploy-relay.json"
        if not deployment_manifest.is_file() or inventory_digest(deployment_manifest.read_bytes()) != "4c15e016a7141ba6fca92e4f452731b0a3ad8c9c9ff0e750f20b0f3d1b261e39":
            errors.append("real01_deployment_manifest_changed")
        if subprocess.check_output(["git", "ls-files", "--stage", "deploy-relay.json"], cwd=root).decode().split()[:3] != ["100644", "50be61a30eb845df62bf5035319b20d3cdac72e4", "0"]:
            errors.append("real01_deployment_manifest_index_changed")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--functional", action="store_true")
    args = parser.parse_args()
    errors = verify()
    print(json.dumps({"stage": "R12-structure", "baseline": BASE,
        "protected_original_files": 451, "additionally_frozen_gate_files": 11, "new_individually_frozen_files": 4,
        "approved_file_exceptions": len(approved_exceptions(protected_snapshot())),
        "violations": errors, "current_runtime_checked": 184,
        "authorized_version_metadata_paths": BUILD_RUNTIME_PATHS,
        "functional_runtime_repair_authorized": False}, indent=2))
    if errors:
        return 1
    if args.functional:
        # Targeted preservation is distinct from the still-red full regression.
        for pattern in ("test_dwd_baseline_preservation.py", "test_dwd_baseline_versions.py",
                        "test_dwd_baseline_investigation.py", "test_moon*.py",
                        "test_opera_defaults.py", "test_consumer_routing_policy.py",
                        "test_log_git_default_targets.py"):
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover",
                                     "-s", "tests", "-p", pattern, "-v"], cwd=ROOT)
            if result.returncode:
                return result.returncode
        for pattern in ("test_dwd_baseline_repairs.py", "test_dwd_final_remainder.py", "test_dwd_gbif_repair.py", "test_dwd_r12_structure.py", "test_dwd_real01_build.py", "test_dwd_dra126_hotfix.py"):
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests",
                                     "-p", pattern, "-v"], cwd=ROOT)
            if result.returncode:
                return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
