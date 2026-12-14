"""Christian Köhler – R9, authorized R8b and read-only R10 acceptance probes."""
import ast
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from test_dwd_baseline_versions import ast_fingerprint
from test_dwd_baseline_investigation import audit

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "custom_components/weather_router"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FinalRemainderTests(unittest.TestCase):
    def test_r9_actual_manifest_backend_loader_frontend_identity(self):
        script = load("_r9_structural", ROOT / "scripts/verify_m2_structure.py")
        manifest = audit.read("custom_components/weather_router/manifest.json")
        backend = (C / "const.py").read_text(encoding="utf-8")
        lab = (C / "frontend/weather-router-lab.js").read_text(encoding="utf-8")
        loader = (C / "frontend/weather-router-lab-dev-loader.js").read_text(encoding="utf-8")
        self.assertEqual(script._verify_product_versions(backend,manifest,lab,loader), (manifest["version"],"1.0-loader-334"))

    def test_r9_inconsistent_and_wrong_contract_versions_rejected(self):
        script = load("_r9_negative", ROOT / "scripts/verify_m2_structure.py")
        backend = (C / "const.py").read_text(encoding="utf-8")
        manifest = audit.read("custom_components/weather_router/manifest.json")
        lab = (C / "frontend/weather-router-lab.js").read_text(encoding="utf-8")
        loader = (C / "frontend/weather-router-lab-dev-loader.js").read_text(encoding="utf-8")
        cases = [(backend,dict(manifest,version="0.10.0"),lab,loader),
                 (backend,manifest,lab.replace('"1.0.4.dev1"','"1.0.4.dev2"'),loader),
                 (backend,manifest,lab,loader.replace("loader-334","loader-335")),
                 (backend.replace("CONSUMER_CONTRACT_VERSION: Final = 1","CONSUMER_CONTRACT_VERSION: Final = 2"),manifest,lab,loader),
                 (backend,manifest,lab+'\nconst WR_LAB_BUILD_VERSION = "1.0.3";\n',loader)]
        for args in cases:
            with self.subTest(), self.assertRaises(AssertionError):
                script._verify_product_versions(*args)

    def test_r9_all_nonversion_structure_checks_preserved(self):
        raw = (ROOT / "docs/dwd/baseline/FINAL-STRUCTURE-ORIGINAL.txt").read_bytes().replace(b"\r\n",b"\n")
        expected = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"]["scripts/verify_m2_structure.py"]["sha256"]
        self.assertEqual(hashlib.sha256(raw).hexdigest(), expected)
        old = ast.parse(raw)
        new = ast.parse((ROOT / "scripts/verify_m2_structure.py").read_text(encoding="utf-8"))
        new.body = [node for node in new.body if not (isinstance(node,ast.FunctionDef) and node.name in {"_verify_product_versions", "_verify_provider_delta", "_unique_json", "_verify_capability_delta", "_verify_initial_provider_default"})
                    and not (isinstance(node,ast.Import) and all(alias.name in {"sys","unittest","hashlib"} for alias in node.names))]
        old_main = next(n for n in old.body if isinstance(n,ast.FunctionDef) and n.name=="main")
        new_main = next(n for n in new.body if isinstance(n,ast.FunctionDef) and n.name=="main")
        # R12: normalize only approved identity/strict-reader/default deltas.
        # Every other original structural statement must remain identical.
        for node in new_main.body:
            if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in {"runtime_capability_map","draft_capability_map","capability_map"}:
                self.assertEqual(ast.unparse(node.value.func),"_unique_json")
                node.value.func=ast.Attribute(value=ast.Name(id="json",ctx=ast.Load()),attr="loads",ctx=ast.Load())
        cap=next(i for i,n in enumerate(new_main.body) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=="_verify_capability_delta")
        self.assertEqual(ast.unparse(new_main.body[cap]),"_verify_capability_delta(capability_map)")
        original_count=next(n for n in old_main.body if isinstance(n,ast.If) and ast.unparse(n.test)=="len(public_capabilities) != 227")
        new_main.body[cap]=deepcopy(original_count)
        extra=next(i for i,n in enumerate(new_main.body) if isinstance(n,ast.AugAssign) and isinstance(n.target,ast.Name) and n.target.id=="expected_mapped_provider_ids")
        self.assertEqual(ast.unparse(new_main.body[extra]),"expected_mapped_provider_ids |= {'opera'}")
        del new_main.body[extra]
        original_default=next(n for n in ast.walk(old_main) if isinstance(n,ast.If) and "opt_in_modules" in ast.unparse(n.test))
        current_default=next(n for n in ast.walk(new_main) if isinstance(n,ast.If) and "opt_in_modules" in ast.unparse(n.test))
        self.assertEqual(ast.unparse(current_default),"if item.get('module') in opt_in_modules:\n    _verify_initial_provider_default(item)")
        current_default.test=deepcopy(original_default.test);current_default.body=deepcopy(original_default.body)
        # R11 is the previous additional permitted structural change. Normalize its
        # exact historical tuple/loop and delta call back, then compare every AST node.
        position=next(i for i,n in enumerate(new_main.body) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="historical_providers")
        old_loop=next(n for n in old_main.body if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=="expected_provider")
        self.assertEqual(ast.literal_eval(new_main.body[position].value),ast.literal_eval(old_loop.iter))
        expected_loop=deepcopy(old_loop);expected_loop.iter=ast.Name(id="historical_providers",ctx=ast.Load())
        self.assertEqual(ast_fingerprint(new_main.body[position+1]),ast_fingerprint(expected_loop))
        new_main.body[position:position+2]=[deepcopy(old_loop)]
        delta=next(i for i,n in enumerate(new_main.body) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=="_verify_provider_delta")
        self.assertEqual(ast.unparse(new_main.body[delta]),"_verify_provider_delta(provider_entries, historical_providers)")
        old_count=next(n for n in old_main.body if isinstance(n,ast.If) and ast.unparse(n.test)=="len(provider_entries) != 38")
        new_main.body[delta]=deepcopy(old_count)
        start = next(i for i,n in enumerate(old_main.body) if isinstance(n,ast.If)
                     and ast.unparse(n.test)=='manifest.get(\'version\') != \'0.10.0\'')
        end = next(i for i,n in enumerate(old_main.body) if isinstance(n,ast.Assign)
                   and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="expected_dev_loader")
        current = next(i for i,n in enumerate(new_main.body) if isinstance(n,ast.Assign)
                       and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)
                       and n.value.func.id=="_verify_product_versions")
        new_main.body[current:current+1] = deepcopy(old_main.body[start:end+1])
        def expectation(main):
            return next(n.value for n in main.body if isinstance(n,ast.Assign)
                        and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="expected")
        before,after = expectation(old_main),expectation(new_main)
        self.assertEqual(ast_fingerprint(after),ast_fingerprint(ast.Dict(keys=before.keys[:-1],values=before.values[:-1])))
        after.keys.append(before.keys[-1]);after.values.append(before.values[-1])
        self.assertEqual(ast_fingerprint(old),ast_fingerprint(new))

    def test_r8b_only_authorized_function_changes(self):
        path = "custom_components/weather_router/frontend/weather-router-lab-routing-diagnostics.js"
        source = (ROOT / path).read_text(encoding="utf-8")
        old = audit.read("docs/dwd/baseline/FINAL-SCOPE-BASELINE.json")["rdGitExport_original"]
        start = source.index('  proto._rdGitExport = async function() {')
        end = source.index('\n  proto.',start+5)
        reconstructed = source[:start]+old+source[end:]
        self.assertEqual(hashlib.sha256(reconstructed.encode()).hexdigest(),audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"][path]["sha256"])

    def test_all_105_previous_preservation_identities_retained(self):
        patterns = ["test_dwd_baseline_preservation.py","test_dwd_baseline_versions.py","test_dwd_baseline_investigation.py",
                    "test_moon*.py","test_opera_defaults.py","test_consumer_routing_policy.py","test_log_git_default_targets.py",
                    "test_dwd_baseline_repairs.py"]
        def ids(suite):
            for child in suite:
                if isinstance(child,unittest.TestSuite):yield from ids(child)
                else:yield child.id()
        actual=[]
        for pattern in patterns:actual.extend(ids(unittest.defaultTestLoader.discover(str(ROOT / "tests"),pattern=pattern)))
        self.assertEqual(len(actual),105)
        self.assertEqual(set(actual),set(audit.read("docs/dwd/baseline/FINAL-PRIOR-105.json")["ids"]))

    def test_r8b_eight_cases_and_extra_negative_sequence_checks(self):
        result = json.loads(subprocess.check_output(["node",str(ROOT / "scripts/dwd_baseline/r8b_counterprobe.cjs")],encoding="utf-8"))
        self.assertEqual(len(result["cases"]),8)
        self.assertEqual(len(result["extra_cases"]),11)
        self.assertTrue(all(not row["field_present"] for row in result["cases"][1:6]))
        self.assertEqual(result["cases"][7]["calls"],0)
        self.assertEqual([r["trace"] for r in result["trace_sequence"]],["first","second","third"])
        self.assertIsNone(result["trace_sequence"][1]["number"])
        self.assertEqual(result["inflight_snapshot_trace"],"inflight-first")
        self.assertFalse(result["real_export"])

    def test_archive_target_privacy_and_existing_export_schemas_preserved(self):
        result = subprocess.run(["node",str(ROOT / "tests/test_git_export_frontend.cjs")],capture_output=True,encoding="utf-8")
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn("archive isolation",result.stdout)
        pre = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"]
        for path in ("custom_components/weather_router/log_git_export.py",
                     "custom_components/weather_router/frontend/weather-router-lab-log-export.js"):
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes().replace(b"\r\n",b"\n")).hexdigest(),pre[path]["sha256"])

    def test_final_exception_list_rejects_tamper_and_gbif_runtime_path(self):
        gate = load("_final_gate_negative",ROOT / "scripts/dwd_baseline/preservation.py")
        snapshot = gate.protected_snapshot()
        data = json.loads(gate.FINAL_POLICY.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/"exceptions.json"
            path.write_text(json.dumps(data)+" ",encoding="utf-8")
            with patch.object(gate,"FINAL_POLICY",path),self.assertRaisesRegex(ValueError,"final_exception_inventory_changed"):
                gate.approved_exceptions(snapshot)
            data["exceptions"][0]["path"]="custom_components/weather_router/providers/gbif_biodiversity.py"
            path.write_text(json.dumps(data),encoding="utf-8")
            with patch.object(gate,"FINAL_POLICY",path),patch.object(gate,"FINAL_POLICY_SHA256",gate.inventory_digest(path.read_bytes())):
                with self.assertRaisesRegex(ValueError,"unauthorized_final_exception"):
                    gate.approved_exceptions(snapshot)

    def test_gbif_runtime_defaults_and_historical_protection_unchanged(self):
        pre = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"]
        allowed = audit.read("docs/dwd/baseline/R10-R11-EXCEPTIONS.json")["exceptions"]
        allowed = {r["path"]:r for r in allowed}
        allowed.update({r["path"]:r for r in audit.read("docs/dwd/real01-build/BUILD-PRESERVATION.json")["exceptions"]})
        allowed.update({r['path']:r for r in audit.read('docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json')['exception_overrides']})
        for path in ("custom_components/weather_router/providers/gbif_biodiversity.py","custom_components/weather_router/providers/registry.json",
                     "custom_components/weather_router/const.py","custom_components/weather_router/__init__.py",
                     "custom_components/weather_router/consumer_api.py","custom_components/weather_router/consumer_profiles.py",
                     "custom_components/weather_router/websocket_api.py","docs/p5_bio_semantics.v1.json","docs/p5_bio_intent_design.v1.json"):
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes().replace(b"\r\n",b"\n")).hexdigest(),allowed[path]["approved_sha256"] if path in allowed else pre[path]["sha256"])


class GbifActivationEvidenceTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_gate_resolver_provider_chain_demonstrates_case_b(self):
        module = load("_r10_complete_probe",ROOT / "scripts/dwd_baseline/gbif_activation_probe.py")
        result = await module.observations()
        self.assertIn("FALL_B",audit.read("docs/dwd/baseline/FINAL-R10-EVIDENCE.json")["verdict"])
        self.assertIn("REPAIRED",result["verdict"])
        fresh = result["cases"][0]
        self.assertFalse(fresh["explicit_activation_in_saved_options"])
        self.assertFalse(fresh["global_eligible"])
        self.assertFalse(fresh["tile_descriptor_produced"])
        self.assertEqual(fresh["synthetic_http_requests"],0)
        self.assertEqual(result["cases"][10]["synthetic_http_requests"],1)
        self.assertFalse(fresh["tile_pixels_downloaded"])
        self.assertTrue(all(c["saved_options_unchanged"] for c in result["cases"]))
        self.assertTrue(result["cases"][2]["other_weather_provider_eligible"])
        self.assertFalse(result["real_network"])
        self.assertTrue(result["runtime_changes_performed"])
