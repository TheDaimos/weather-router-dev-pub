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
ADDITIONS = ("docs/dwd/", "scripts/dwd_baseline/",
             "tests/test_dwd_baseline_preservation.py",
             ".github/workflows/dwd-baseline-stage1.yml")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory_digest(data):
    # Git's text normalization also applies to the newly frozen JSON file.
    # Content changes remain detectable on both Windows and POSIX checkouts.
    return digest(data.replace(b"\r\n", b"\n"))


def canonical(data, item):
    # Only Git text blobs originally in LF; binary artwork is byte-exact.
    return data.replace(b"\r\n", b"\n") if item["lf_text"] else data


def verify(root=ROOT, snapshot=None):
    """Fail closed on changed/deleted old files or unauthorized new source files."""
    root = Path(root)
    errors = []
    if snapshot is None:
        raw = SNAPSHOT.read_bytes()
        if inventory_digest(raw) != SNAPSHOT_SHA256:
            errors.append("frozen_inventory_changed")
        snapshot = json.loads(raw.decode("utf-8"))
    if snapshot.get("source_commit") != BASE or snapshot.get("exceptions") != []:
        errors.append("stage1_baseline_or_exceptions_changed")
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
        if item and "git_blob" in item and (
                oid != item["git_blob"] or stage != "0" or mode != item["git_mode"]):
            errors.append("index_changed:" + name)
    for name, item in snapshot["files"].items():
        if "git_blob" in item and name not in indexed:
            errors.append("index_missing:" + name)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--functional", action="store_true")
    args = parser.parse_args()
    errors = verify()
    print(json.dumps({"stage": 1, "baseline": BASE, "protected_files": len(
        json.loads(SNAPSHOT.read_text(encoding="utf-8"))["files"]),
        "violations": errors, "runtime_repair_authorized": False}, indent=2))
    if errors:
        return 1
    if args.functional:
        # Targeted preservation is distinct from the still-red full regression.
        for pattern in ("test_dwd_baseline_preservation.py", "test_moon*.py",
                        "test_opera_defaults.py", "test_consumer_routing_policy.py",
                        "test_log_git_default_targets.py"):
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover",
                                     "-s", "tests", "-p", pattern, "-v"], cwd=ROOT)
            if result.returncode:
                return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
