"""Create and verify independent public-source backups; never resets/deletes anything.

Christian Köhler – WR-DWD-RECOVERY-GATE-01. Run only on public repositories.
Bundle contains Git history, source ZIP contains Git blobs, LFS ZIP contains
verified external LFS payloads. Runtime/HA installation is never performed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import zipfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def inventory(repo, rev):
    entries = {}
    for line in git(repo, "ls-tree", "-rz", rev).split(b"\0"):
        if not line:
            continue
        info, raw_name = line.split(b"\t", 1)
        mode, kind, oid = info.decode().split()
        name = raw_name.decode()
        if kind != "blob" or mode == "120000":
            raise ValueError("unsupported entry: " + name)
        entries[name] = {"git_blob": oid}
    return entries


def safe_name(name):
    p = PurePosixPath(name)
    if p.is_absolute() or ".." in p.parts or ":" in name or "\\" in name:
        raise ValueError("unsafe_archive_path")
    return p


def extract(archive, target):
    target.mkdir()  # A nonempty/existing target is never overwritten.
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError("archive_crc")
        for item in z.infolist():
            name = safe_name(item.filename)
            path = target.joinpath(*name.parts)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(z.read(item))


def create(repo, ref, expected, output):
    repo = repo.resolve()
    remote = git(repo, "remote", "get-url", "origin").decode().strip()
    if remote not in ("https://github.com/TheDaimos/weather-router-dev-pub.git",
                      "https://github.com/TheDaimos/weather-router-pub.git"):
        raise ValueError("only_public_source_repositories_allowed")
    if not ref.startswith("refs/") or git(repo, "rev-parse", ref).decode().strip() != expected:
        raise ValueError("unexpected_reference")
    output.mkdir(parents=True, exist_ok=False)
    bundle, source, lfs = (output / name for name in ("source.bundle", "source.zip", "lfs.zip"))
    git(repo, "bundle", "create", str(bundle), ref)
    git(repo, "bundle", "verify", str(bundle))
    entries = inventory(repo, expected)
    common = Path(git(repo, "rev-parse", "--git-common-dir").decode().strip())
    if not common.is_absolute():
        common = (repo / common).resolve()
    with zipfile.ZipFile(source, "w", zipfile.ZIP_DEFLATED) as z, \
            zipfile.ZipFile(lfs, "w", zipfile.ZIP_DEFLATED) as l:
        for name, item in entries.items():
            safe_name(name)
            if set(PurePosixPath(name).parts) & {"exports", ".env", "secrets.yaml", ".weather-router"}:
                raise ValueError("forbidden_source_content")
            data = git(repo, "cat-file", "blob", item["git_blob"])
            item["sha256"] = sha(data)
            item["bytes"] = len(data)
            z.writestr(name, data)
            match = re.fullmatch(rb"version https://git-lfs.github.com/spec/v1\n"
                                 rb"oid sha256:([a-f0-9]{64})\nsize (\d+)\n", data)
            if match:
                oid = match[1].decode()
                content = (common / "lfs/objects" / oid[:2] / oid[2:4] / oid).read_bytes()
                if sha(content) != oid or len(content) != int(match[2]):
                    raise ValueError("missing_or_corrupt_lfs_object")
                item["lfs_oid"], item["lfs_bytes"] = oid, len(content)
                l.writestr(name, content)
    meta = {"source_commit": expected,
            "git_tree": git(repo, "rev-parse", expected + "^{tree}").decode().strip(),
            "source_ref": ref, "repository": remote, "files": entries,
            "artifacts": {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
                          for p in (bundle, source, lfs)}}
    (output / "inventory.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return restore(output)


def restore(backup, suffix=""):
    backup = backup.resolve()
    meta = json.loads((backup / "inventory.json").read_text(encoding="utf-8"))
    for name, item in meta["artifacts"].items():
        if sha((backup / name).read_bytes()) != item["sha256"]:
            raise ValueError("artifact_hash_mismatch")
    if not re.fullmatch(r"[a-zA-Z0-9_-]*", suffix):
        raise ValueError("unsafe_restore_suffix")
    restored, zipped, lfs = (backup / (name + suffix)
                            for name in ("restore-git", "restore-zip", "restore-lfs"))
    if any(p.exists() for p in (restored, zipped, lfs)):
        raise ValueError("restore_targets_must_be_new")
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1")
    subprocess.run(["git", "init", str(restored)], check=True, env=env, capture_output=True)
    subprocess.run(["git", "-C", str(restored), "fetch", str(backup / "source.bundle"),
                    meta["source_ref"]], check=True, env=env, capture_output=True)
    # Restore raw Git pointers without invoking an external filter or contacting
    # an LFS server. Verified payloads are restored from the independent LFS ZIP.
    subprocess.run(["git", "-C", str(restored), "-c", "core.autocrlf=false",
                    "-c", "filter.lfs.process=", "-c", "filter.lfs.smudge=",
                    "-c", "filter.lfs.required=false", "checkout",
                    "--detach", meta["source_commit"]], check=True, env=env, capture_output=True)
    git(restored, "fsck", "--full")
    if git(restored, "rev-parse", "HEAD^{tree}").decode().strip() != meta["git_tree"]:
        raise ValueError("restore_tree_mismatch")
    extract(backup / "source.zip", zipped)
    extract(backup / "lfs.zip", lfs)
    for name, item in meta["files"].items():
        for root in (restored, zipped):
            data = (root / name).read_bytes()
            if sha(data) != item["sha256"]:
                raise ValueError("restore_blob_mismatch:" + name)
            git_object = b"blob " + str(len(data)).encode("ascii") + b"\0" + data
            if hashlib.sha1(git_object).hexdigest() != item["git_blob"]:
                raise ValueError("restore_git_blob_identity_mismatch:" + name)
            if item.get("lfs_oid"):
                data = (lfs / name).read_bytes()
                if sha(data) != item["lfs_oid"] or len(data) != item["lfs_bytes"]:
                    raise ValueError("restore_lfs_mismatch")
                (root / name).write_bytes(data)
    result = {"source_commit": meta["source_commit"], "tree": meta["git_tree"],
              "verified_git_and_zip_files": len(meta["files"]),
              "runtime_components": sum(p.startswith("custom_components/") for p in meta["files"]),
              "lfs_objects_restored": sum("lfs_oid" in p for p in meta["files"].values()),
              "status": "source_restore_passed", "ha_restore_tested": False}
    (backup / "restore-result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path)
    p.add_argument("--ref")
    p.add_argument("--expected")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--restore-only", action="store_true")
    p.add_argument("--suffix", default="")
    args = p.parse_args()
    if args.restore_only:
        restore(args.output, args.suffix)
    elif args.repo and args.ref and args.expected:
        create(args.repo, args.ref, args.expected, args.output)
    else:
        p.error("creation requires --repo, --ref and --expected")
