"""Run every test, retain failures, emit portable evidence. Never convert red to green."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import traceback
import unittest


class EvidenceResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.problem_records = []

    def _record(self, test, err, kind):
        exc, value, tb = err
        frames = traceback.extract_tb(tb)
        # No source-code dumps or absolute user paths in public evidence.
        locations = []
        root = Path.cwd().resolve()
        for frame in frames:
            try:
                path = Path(frame.filename).resolve().relative_to(root).as_posix()
            except ValueError:
                continue
            locations.append({"path": path, "line": frame.lineno,
                              "function": frame.name})
        self.problem_records.append({"id": test.id(), "result": kind,
            "exception": exc.__name__, "locations": locations,
            "detail_sha256": hashlib.sha256(str(value).encode("utf-8")).hexdigest()})

    def addFailure(self, test, err):
        self._record(test, err, "failure")
        super().addFailure(test, err)

    def addError(self, test, err):
        self._record(test, err, "error")
        super().addError(test, err)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    os.chdir(args.root)
    suite = unittest.defaultTestLoader.discover("tests", pattern="test_*.py")
    result = unittest.TextTestRunner(verbosity=2, resultclass=EvidenceResult).run(suite)
    revision = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                              text=True).stdout.strip() or None
    evidence = {"source_commit": revision, "python": platform.python_version(),
        "run": result.testsRun, "passed": result.testsRun - len(result.failures)
        - len(result.errors) - len(result.skipped), "failures": len(result.failures),
        "errors": len(result.errors), "skipped": len(result.skipped),
        "problems": sorted(result.problem_records, key=lambda x: x["id"]),
        "full_regression_green": result.wasSuccessful()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
