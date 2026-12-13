"""Christian Köhler – R12 exact identity/semantics and current runtime preservation."""
import importlib.util
import json
from copy import deepcopy
from pathlib import Path
import subprocess
import tempfile
import sys
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


class R12CapabilityStructureTests(unittest.TestCase):
    def setUp(self):
        self.module=load("_r12_structure","scripts/verify_m2_structure.py")
        self.mapping=json.loads((ROOT/"custom_components/weather_router/consumer_capability_map.json").read_text(encoding="utf-8"))
    def reject(self,change):
        mapping=deepcopy(self.mapping);change(mapping)
        with self.assertRaises(SystemExit):self.module._verify_capability_delta(mapping)
    def test_exact_historical_and_approved_delta_passes(self):
        self.module._verify_capability_delta(self.mapping)
        self.assertEqual((len(self.mapping["providers"]),sum(map(len,self.mapping["providers"].values())),len(self.mapping["public_capabilities"])),(39,283,230))
    def test_missing_historical_public_capability_rejected(self):
        self.reject(lambda m:m["public_capabilities"].pop("weather.point.temperature"))
    def test_unapproved_public_capability_rejected(self):
        self.reject(lambda m:m["public_capabilities"].update({"weather.unapproved.value":{}}))
    def test_exchanged_public_identity_same_count_rejected(self):
        self.reject(lambda m:m["public_capabilities"].update({"weather.exchanged.value":m["public_capabilities"].pop("weather.point.temperature")}))
    def test_missing_historical_internal_capability_rejected(self):
        self.reject(lambda m:m["providers"]["dwd"].pop(next(iter(m["providers"]["dwd"]))))
    def test_exchanged_internal_identity_same_count_rejected(self):
        def swap(m):
            rows=m["providers"]["dwd"];rows["unapproved_replacement"]=rows.pop(next(iter(rows)))
        self.reject(swap)
    def test_additional_internal_capability_rejected(self):
        self.reject(lambda m:m["providers"]["opera"].update({"unapproved":[]}))
    def test_duplicate_json_keys_rejected_at_every_depth(self):
        for raw in ('{"public_capabilities":{"same":{},"same":{}}}', '{"providers":{"dwd":{"same":[],"same":[]}}}', '{"providers":{},"providers":{}}'):
            with self.subTest(raw=raw),self.assertRaisesRegex(ValueError,"duplicate JSON identity"):
                self.module._unique_json(raw)
    def test_duplicate_consumer_mapping_rejected(self):
        self.reject(lambda m:m["providers"]["opera"]["opera_rate_history"].append("weather.opera.rate_history"))
    def test_altered_resource_semantics_rejected(self):
        self.reject(lambda m:m["capability_resource_types"]["providers"]["opera"].update({"opera_rate_discovery":"raster_tile"}))
    def test_physical_quantity_unit_and_false_zero_equivalence_rejected(self):
        for field,value in (("numeric",True),("numeric",0),("quantity","precipitation_rate"),("unit_source","mm/h")):
            with self.subTest(field=field,value=value):
                self.reject(lambda m:m["capability_physical_semantics"]["providers"]["opera"]["opera_rate_discovery"].update({field:value}))
    def test_coverage_freshness_and_time_authority_rejected(self):
        for section,field,value in (("capability_coverage_semantics","routing_authority","context_filter"),("capability_time_semantics","freshness_policy","observation"),("capability_time_semantics","data_time","measurement_time"),("capability_source_semantics","measurement_method","radar")):
            with self.subTest(section=section,field=field):
                self.reject(lambda m:m[section]["providers"]["opera"]["opera_rate_discovery"].update({field:value}))
    def test_metadata_in_precipitation_raster_intent_rejected(self):
        self.reject(lambda m:m["providers"]["opera"]["opera_rate_discovery"].append("weather.precipitation.layer"))
    def test_historical_consumer_mapping_change_rejected(self):
        def altered(m):
            provider=m["providers"]["dwd"];provider[next(iter(provider))]=["weather.point.temperature"]
        self.reject(altered)
    def test_historical_non_opera_semantics_preserved(self):
        self.reject(lambda m:m["public_capabilities"]["weather.point.temperature"].update({"name":"silently changed"}))
    def test_delta_and_historical_anchors_reject_tampering(self):
        for name in ("R12-APPROVED-OPERA-DELTA.json","R2-HISTORICAL-CATALOG.json"):
            with tempfile.TemporaryDirectory() as directory:
                root=Path(directory);target=root/"docs/dwd/baseline";target.mkdir(parents=True)
                for source in ("R12-APPROVED-OPERA-DELTA.json","R2-HISTORICAL-CATALOG.json"):
                    raw=(ROOT/"docs/dwd/baseline"/source).read_bytes()
                    (target/source).write_bytes(raw+(b" " if source==name else b""))
                with patch.object(self.module,"ROOT",root),self.assertRaises(SystemExit):self.module._verify_capability_delta(self.mapping)
    def test_approved_initial_provider_default_retains_saved_off_and_empty(self):
        row={"module":"gdacs","class":"GdacsProvider","domains":["natural_hazards"],"default_enabled":True}
        self.module._verify_initial_provider_default(row)
        with self.assertRaises(AssertionError):self.module._verify_initial_provider_default(dict(row,default_enabled=False))
    def test_whole_structure_reaches_actual_final_checkpoint(self):
        result=subprocess.run([sys.executable,"-B",str(ROOT/"scripts/verify_m2_structure.py")],capture_output=True,encoding="utf-8",cwd=ROOT)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(result.stdout.strip(),"WeatherRouter provider structure: OK")


class R12PreservationTests(unittest.TestCase):
    def test_all_139_prior_preservation_identities_retained(self):
        frozen=json.loads((ROOT/"docs/dwd/baseline/R12-PRESERVATION.json").read_text(encoding="utf-8"))["prior_139_ids"]
        def ids(suite):
            for child in suite:
                if isinstance(child,unittest.TestSuite):yield from ids(child)
                else:yield child.id()
        actual=[]
        for pattern in ("test_dwd_baseline_preservation.py","test_dwd_baseline_versions.py","test_dwd_baseline_investigation.py","test_moon*.py","test_opera_defaults.py","test_consumer_routing_policy.py","test_log_git_default_targets.py","test_dwd_baseline_repairs.py","test_dwd_final_remainder.py","test_dwd_gbif_repair.py"):
            actual.extend(ids(unittest.defaultTestLoader.discover(str(ROOT/"tests"),pattern=pattern)))
        self.assertEqual(len(actual),139);self.assertEqual(set(actual),set(frozen))
    def test_all_184_current_runtime_blobs_and_contracts_exact(self):
        gate=load("_r12_runtime_guard","scripts/dwd_baseline/preservation.py")
        snapshot=gate._r12_snapshot()
        self.assertEqual(len(snapshot["runtime"]),184)
        self.assertEqual(gate._r12_verify(ROOT),[])
    def test_current_runtime_guard_rejects_worktree_and_index_revert(self):
        gate=load("_r12_strict_negative","scripts/dwd_baseline/preservation.py")
        import hashlib
        data=b"current protected runtime\n"
        blob=lambda b:hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);subprocess.run(["git","init",str(root)],check=True,capture_output=True)
            path=root/"runtime.py";path.write_bytes(data)
            subprocess.run(["git","add","runtime.py"],cwd=root,check=True,capture_output=True)
            snapshot={"runtime":{"runtime.py":{"git_blob":blob(data),"sha256":hashlib.sha256(data).hexdigest(),"lf_text":True,"git_mode":"100644"}},"contracts":{},"new_tests":{}}
            self.assertEqual(gate._r12_verify(root,snapshot),[])
            path.write_bytes(b"old runtime that used to be authorized\n")
            self.assertIn("r12_changed:runtime.py",gate._r12_verify(root,snapshot))
            subprocess.run(["git","add","runtime.py"],cwd=root,check=True,capture_output=True);path.write_bytes(data)
            self.assertIn("r12_index_changed:runtime.py",gate._r12_verify(root,snapshot))
    def test_r12_exception_manifest_rejects_tamper_and_runtime_exception(self):
        gate=load("_r12_policy_negative","scripts/dwd_baseline/preservation.py");snapshot=gate.protected_snapshot()
        data=json.loads(gate.R12_POLICY.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"policy.json";path.write_text(json.dumps(data)+" ",encoding="utf-8")
            with patch.object(gate,"R12_POLICY",path),self.assertRaisesRegex(ValueError,"r12_inventory_changed"):gate.approved_exceptions(snapshot)
            data["exceptions"][0]["path"]="custom_components/weather_router/consumer_api.py";path.write_text(json.dumps(data),encoding="utf-8")
            with patch.object(gate,"R12_POLICY",path),patch.object(gate,"R12_POLICY_SHA256",gate.inventory_digest(path.read_bytes())),self.assertRaisesRegex(ValueError,"unauthorized_r12_exception"):gate.approved_exceptions(snapshot)
