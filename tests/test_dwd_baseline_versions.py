"""Christian Köhler – S2-02 negative identity and scoped-exception probes."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import hashlib
import importlib.util
import tempfile
import subprocess
from unittest.mock import patch
import unittest

from wr_public_version_contract import assert_current_version_surfaces

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/weather_router"


def ast_fingerprint(node):
    # ast.dump's optional-empty-field output changed in Python 3.13. Serialize
    # every actual field (including []/None) instead of hashing its presentation.
    def fields(value):
        if isinstance(value, ast.AST):
            return {"node": type(value).__name__, "fields": {
                name: fields(child) for name, child in ast.iter_fields(value)}}
        if isinstance(value, list):
            return [fields(child) for child in value]
        if isinstance(value, bytes):
            return {"bytes": value.hex()}
        if value is Ellipsis:
            return {"ellipsis": True}
        if isinstance(value, complex):
            return {"complex": [value.real, value.imag]}
        return value
    data = json.dumps(fields(node), ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("ascii")).hexdigest()


class VersionIdentityTests(unittest.TestCase):
    def setUp(self):
        self.backend = (COMPONENT / "const.py").read_text(encoding="utf-8")
        self.lab = (COMPONENT / "frontend/weather-router-lab.js").read_text(encoding="utf-8")
        self.loader = (COMPONENT / "frontend/weather-router-lab-dev-loader.js").read_text(encoding="utf-8")
        self.manifest = json.loads((COMPONENT / "manifest.json").read_text(encoding="utf-8"))

    def check(self, **changes):
        values = {k: getattr(self, k) for k in ("backend", "lab", "loader", "manifest")}
        values.update(changes)
        return assert_current_version_surfaces(self, **values)

    def test_real_manifest_and_all_surfaces(self):
        self.assertEqual(self.check(), ((1, 0, 4), 334))

    def test_next_patch_does_not_invent_loader_patch_formula(self):
        manifest = dict(self.manifest, version="1.0.5")
        self.assertEqual(self.check(manifest=manifest, lab=self.lab.replace('"1.0.4.dev1"', '"1.0.5"'),
            loader=self.loader.replace('"1.0.4.dev1"', '"1.0.5"')), ((1, 0, 5), 334))

    def test_manifest_and_each_frontend_mismatch_rejected(self):
        for changes in (dict(manifest=dict(self.manifest, version="1.0.5")),
                        dict(lab=self.lab.replace('"1.0.4.dev1"', '"1.0.5"')),
                        dict(loader=self.loader.replace('"1.0.4.dev1"', '"1.0.5"')),
                        dict(loader=self.loader.replace("loader-334", "loader-335"))):
            with self.subTest(changes=list(changes)), self.assertRaises(AssertionError):
                self.check(**changes)

    def test_same_wrong_product_or_contract_is_rejected(self):
        cases = [dict(manifest=dict(self.manifest, domain="other")),
                 dict(manifest=dict(self.manifest, name="Other")),
                 dict(backend=self.backend.replace("API_CONTRACT_VERSION: Final = 1", "API_CONTRACT_VERSION: Final = 2")),
                 dict(backend=self.backend.replace("CONSUMER_CONTRACT_VERSION: Final = 1", "CONSUMER_CONTRACT_VERSION: Final = 2")),
                 dict(backend=self.backend.replace('"weather_router.consumer"', '"other.consumer"'))]
        for changes in cases:
            with self.subTest(changes=list(changes)), self.assertRaises(AssertionError):
                self.check(**changes)

    def test_missing_duplicate_and_literal_backend_rejected(self):
        tree = ast.parse(self.backend)
        node = next(n for n in tree.body if isinstance(n, ast.AnnAssign)
                    and n.target.id == "DEV_BUILD_VERSION")
        expression = ast.get_source_segment(self.backend, node.value)
        for backend in (self.backend.replace(expression, '"1.0.3"'),
                        self.backend + '\nDEV_BUILD_VERSION = "1.0.3"\n',
                        self.backend.replace("DEV_BUILD_VERSION: Final", "MISSING: Final"),
                        self.backend.replace("INTEGRATION_VERSION: Final = DEV_BUILD_VERSION", 'INTEGRATION_VERSION: Final = "1.0.3"')):
            with self.subTest(), self.assertRaises(AssertionError):
                self.check(backend=backend)

    def test_missing_or_duplicate_frontend_declaration_rejected(self):
        for changes in (dict(lab=self.lab.replace("WR_LAB_BUILD_VERSION =", "MISSING =")),
                        dict(lab=self.lab + '\nconst WR_LAB_BUILD_VERSION = "1.0.3";\n'),
                        dict(loader=self.loader + '\nconst LOADER_REV = "1.0-loader-333";\n'),
                        dict(loader=self.loader.replace("LOADER_REV =", "MISSING ="))):
            with self.subTest(), self.assertRaises(AssertionError):
                self.check(**changes)

    def test_older_or_malformed_version_and_loader_rejected(self):
        for version in ("0.10.330", "1.0.2", "1.0.03", "1.0", "V1.0.3", "1.0.3-dev", "1.0.3.dev1", "1.0.4.dev0", "1.0.4.dev01", "1.0.4.rc1"):
            with self.subTest(version=version), self.assertRaises(AssertionError):
                self.check(manifest=dict(self.manifest, version=version),
                    lab=self.lab.replace('"1.0.4.dev1"', json.dumps(version)),
                    loader=self.loader.replace('"1.0.4.dev1"', json.dumps(version)))
        for revision in ("0.10-loader-333", "1.0-loader-332", "1.0-loader-0333", "1.1-loader-333", "333"):
            with self.subTest(revision=revision), self.assertRaises(AssertionError):
                self.check(backend=self.backend.replace('"1.0-loader-334"', json.dumps(revision)),
                           loader=self.loader.replace('"1.0-loader-334"', json.dumps(revision)))

    def test_old_nonversion_test_bodies_and_test_inventory_unchanged(self):
        spec = importlib.util.spec_from_file_location("_r1_version_gate", ROOT / "scripts/dwd_baseline/preservation.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        for item in gate.approved_exceptions(gate.protected_snapshot()).values():
            if "non_authorized_ast_sha256" in item:
                methods = set(item["authorized_methods"])
                expected = item["non_authorized_ast_sha256"]
            elif "non_version_ast_sha256" in item:
                methods = {identifier.split(".")[-1] for identifier in item["replaces_problem_ids"]}
                expected = item["non_version_ast_sha256"]
            else:
                continue
            tree = ast.parse((ROOT / item["path"]).read_text(encoding="utf-8"))
            class Scrub(ast.NodeTransformer):
                def visit_FunctionDef(self, node):
                    if node.name in methods:
                        node.body = [ast.Pass()]
                    return node
                visit_AsyncFunctionDef = visit_FunctionDef
            # Only the single new helper import and approved method bodies differ.
            tree.body = [n for n in tree.body if not (isinstance(n, ast.ImportFrom)
                         and n.module in {"wr_public_version_contract", "wr_public_catalog_delta", "wr_gbif_consent_fixture", "wr_real01_build_contract"})]
            tree = Scrub().visit(tree)
            self.assertEqual(ast_fingerprint(tree),
                             expected, item["path"])
        # Empty lists and None must stay distinct; actual assertion changes fail.
        self.assertNotEqual(ast_fingerprint(ast.parse("x = []")), ast_fingerprint(ast.parse("x = None")))
        self.assertNotEqual(ast_fingerprint(ast.parse("self.assertEqual(x, 1)")),
                            ast_fingerprint(ast.parse("self.assertEqual(x, 2)")))


class ExceptionScopeTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("_s2_gate", ROOT / "scripts/dwd_baseline/preservation.py")
        self.gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.gate)

    def test_exact_21_approved_files_and_anchor_rejects_tampering(self):
        snapshot = self.gate.protected_snapshot()
        raw = self.gate.EXCEPTIONS.read_bytes()
        historical = json.loads(raw.decode("utf-8"))
        self.assertEqual(len(historical["exceptions"]), 21, "Prior approved list remains immutable")
        self.assertEqual(set(self.gate.approved_exceptions(snapshot)),
                         {item["path"] for item in historical["exceptions"]} | set(self.gate.REPAIR_PATHS) | set(self.gate.FINAL_PATHS) | set(self.gate.CONSENT_PATHS) | set(self.gate.BUILD_PATHS))
        with self.assertRaisesRegex(ValueError, "inventory_changed"):
            self.gate.approved_exceptions(snapshot, raw + b" ")
        for field, value in (("path", "custom_components/weather_router/const.py"),
                             ("original_git_blob", "0" * 40), ("git_mode", "100755")):
            policy = json.loads(raw)
            policy["exceptions"][0][field] = value
            altered = json.dumps(policy).encode()
            with patch.object(self.gate, "EXCEPTIONS_SHA256", self.gate.inventory_digest(altered)):
                with self.assertRaisesRegex(ValueError, "unauthorized_exception"):
                    self.gate.approved_exceptions(snapshot, altered)

    def test_file_exception_does_not_allow_arbitrary_content_or_index(self):
        gate = self.gate
        def blob(data):
            return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        old, approved = b"original\n", b"approved\n"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", str(root)], check=True, capture_output=True)
            path = root / "tests/example.py"
            path.parent.mkdir()
            snapshot = {"source_commit": gate.BASE, "exceptions": [], "files": {
                "tests/example.py": {"git_blob": blob(old), "git_mode": "100644",
                                     "sha256": gate.digest(old), "lf_text": True}}}
            exceptions = {"tests/example.py": {"approved_git_blob": blob(approved),
                                                "approved_sha256": gate.digest(approved)}}
            path.write_bytes(approved)
            subprocess.run(["git", "add", "--", "tests/example.py"], cwd=root, check=True, capture_output=True)
            self.assertEqual(gate.verify(root, snapshot, exceptions), [])
            path.write_bytes(b"not approved\n")
            self.assertIn("changed:tests/example.py", gate.verify(root, snapshot, exceptions))
            subprocess.run(["git", "add", "--", "tests/example.py"], cwd=root, check=True, capture_output=True)
            path.write_bytes(approved)
            self.assertIn("index_changed:tests/example.py", gate.verify(root, snapshot, exceptions))

    def test_approved_registry_original_snapshot_stays_frozen(self):
        snapshot = self.gate.protected_snapshot()
        self.assertEqual(snapshot["exceptions"], [])
        approved = self.gate.approved_exceptions(snapshot)
        runtime = {name for name in approved if name.startswith("custom_components/")}
        self.assertEqual(runtime, {"custom_components/weather_router/providers/smithsonian_volcanoes.py",
                                  "custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js"} | {p for p in self.gate.CONSENT_PATHS if p.startswith("custom_components/")} | set(self.gate.BUILD_RUNTIME_PATHS))
        contracts = {name for name in approved if name.startswith("contracts/")}
        self.assertEqual(contracts, {"contracts/consumer_v1/capability-map.draft.json"})


if __name__ == "__main__":
    unittest.main()
