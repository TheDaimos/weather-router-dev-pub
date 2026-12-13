"""Christian Köhler – authorized R1–R8 counterprobes; no real HTTP/HA/export."""
import ast
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import subprocess
import tempfile
import types
import unittest
from unittest.mock import patch

from wr_public_catalog_delta import assert_catalog_delta, historical_catalog, with_opera_delta, PUBLIC_IDS
from test_dwd_baseline_investigation import audit

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/weather_router"


class RepairPreservationTests(unittest.TestCase):
    def setUp(self):
        self.mapping = json.loads((COMPONENT / "consumer_capability_map.json").read_text(encoding="utf-8"))

    def test_contract_exact_14_paths_and_existing_semantics(self):
        mirror = audit.read("contracts/consumer_v1/capability-map.draft.json")
        self.assertEqual(self.mapping, mirror)
        delta = audit.differences(self.mapping, historical_catalog())
        old_paths = audit.read("docs/dwd/baseline/MAP-DRIFT.json")["differences"]
        self.assertEqual({tuple(row["path"]) for row in delta}, {tuple(row["path"]) for row in old_paths})
        self.assertEqual(len(delta), 14)
        assert_catalog_delta(self, self.mapping)

    def test_bad_metadata_measurement_authority_and_old_field_change_rejected(self):
        cases = []
        for section, key, value in (("capability_physical_semantics","numeric",True),
                ("capability_physical_semantics","quantity","precipitation_rate"),
                ("capability_time_semantics","freshness_policy","consumer_max_age_optional"),
                ("capability_time_semantics","data_time","optional_runtime"),
                ("capability_coverage_semantics","routing_authority","authoritative"),
                ("capability_source_semantics","measurement_method","radar")):
            bad = deepcopy(self.mapping)
            bad[section]["providers"]["opera"]["opera_rate_discovery"][key] = value
            cases.append(bad)
        bad = deepcopy(self.mapping)
        bad["public_capabilities"]["weather.radar.precipitation"]["family"] = "invented"
        cases.append(bad)
        for bad in cases:
            with self.subTest(), self.assertRaises(AssertionError):
                assert_catalog_delta(self, bad)

    def test_metadata_has_no_absolute_time_coverage_or_raster_intent(self):
        for cap, targets in self.mapping["providers"]["opera"].items():
            self.assertEqual(len(targets), 1)
            self.assertIn(targets[0], PUBLIC_IDS)
            self.assertNotIn("weather.precipitation.layer", targets)
            time = self.mapping["capability_time_semantics"]["providers"]["opera"][cap]
            for key, value in time.items():
                self.assertEqual(value, "latest" if key == "request_time_mode" else "not_applicable")
            coverage = self.mapping["capability_coverage_semantics"]["providers"]["opera"][cap]
            self.assertEqual(coverage["coverage_scope"], "unknown")
            self.assertEqual(coverage["coverage_evidence"], "unknown")
            self.assertIs(coverage["endpoint_reachability_is_coverage"], False)

    def test_historical_p6_files_unchanged_and_views_append_only(self):
        baseline = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"]
        for kind, filename, rows, key in (
                ("inventory","p6_010_island_inventory.v1.json","entries","id"),
                ("classification","p6_010_island_classification.v1.json","entries","id"),
                ("utility","p6_020_provider_utility.v1.json","providers","provider_id"),
                ("orphan","p6_030_orphan_graph.v1.json","internal_nodes","internal_ref")):
            path = "docs/" + filename
            data = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(data).hexdigest(), baseline[path]["sha256"])
            old = json.loads(data)
            original = deepcopy(old)
            current = with_opera_delta(kind, old)
            self.assertEqual(old, original)
            self.assertEqual(current["historical_summary"], old["summary"])
            by_id = {row[key]:row for row in current[rows]}
            for row in old[rows]:
                self.assertEqual(by_id[row[key]], row)

    def test_only_one_url_changed_in_entire_gvp_source(self):
        path = "custom_components/weather_router/providers/smithsonian_volcanoes.py"
        data = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
        new = b'"User-Agent": "WeatherRouter/0.10 (+https://github.com/TheDaimos/weather-router-pub)"'
        old = b'"User-Agent": "WeatherRouter/0.10 (+https://github.com/TheDaimos/weather-router-dev)"'
        self.assertEqual(data.count(new), 1)
        reconstructed = data.replace(new, old)
        baseline = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"][path]
        self.assertEqual(hashlib.sha256(reconstructed).hexdigest(), baseline["sha256"])

    def test_all_previous_95_preservation_identities_retained(self):
        patterns = ["test_dwd_baseline_preservation.py","test_dwd_baseline_versions.py",
                    "test_dwd_baseline_investigation.py","test_moon*.py","test_opera_defaults.py",
                    "test_consumer_routing_policy.py","test_log_git_default_targets.py"]
        def ids(suite):
            for child in suite:
                if isinstance(child, unittest.TestSuite):
                    yield from ids(child)
                else:
                    yield child.id()
        actual = []
        for pattern in patterns:
            actual.extend(ids(unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern=pattern)))
        prior = audit.read("docs/dwd/baseline/R1-R8-PRIOR-95.json")
        self.assertEqual(len(actual), 95)
        self.assertEqual(set(actual), set(prior["ids"]))

    def test_gbif_specific_opt_in_conflict_stays_explicit(self):
        semantics = audit.read("docs/p5_bio_semantics.v1.json")
        design = audit.read("docs/p5_bio_intent_design.v1.json")
        self.assertTrue(design["behavior"]["keep_existing_domain_opt_in"])
        self.assertIn('"domain_opt_in_hard_gate": true', json.dumps(semantics))
        self.assertFalse(design["public_contract"]["default_enabled"])
        rows = audit.read("custom_components/weather_router/providers/registry.json")["providers"]
        self.assertIs(next(row for row in rows if row["class"] == "GbifBiodiversityProvider")["default_enabled"], True)
        self.assertEqual(audit.read("docs/dwd/baseline/R1-HISTORISCHE-SEMANTIK.json")["r3_deferred_provider"], "gbif_biodiversity")

    def test_no_r8b_runtime_or_export_schema_change(self):
        original = audit.read("docs/dwd/baseline/PRE-CHANGE.json")["files"]
        for name in ("weather-router-lab-routing-diagnostics.js", "weather-router-lab-log-export.js"):
            path = "custom_components/weather_router/frontend/" + name
            data = (ROOT / path).read_text(encoding="utf-8")
            if name == "weather-router-lab-routing-diagnostics.js":
                # Only the now authorized function differs; every other byte is frozen.
                start = data.index('  proto._rdGitExport = async function() {')
                end = data.index('\n  proto.', start + 5)
                data = data[:start] + audit.read("docs/dwd/baseline/FINAL-SCOPE-BASELINE.json")["rdGitExport_original"] + data[end:]
            self.assertEqual(hashlib.sha256(data.encode("utf-8")).hexdigest(), original[path]["sha256"])
        observations = audit.observations()["export_counterprobe"]["cases"]
        self.assertIsNone(observations[3]["exported"])
        self.assertIsNone(observations[4]["exported"])
        self.assertEqual(observations[5]["calls"], 0)
        extra = json.loads(subprocess.check_output(["node", str(ROOT / "scripts/dwd_baseline/r8b_counterprobe.cjs")], text=True, encoding="utf-8"))
        self.assertEqual(len(extra["cases"]), 8)
        self.assertTrue(extra["runtime_repair_performed"])
        self.assertFalse(extra["cases"][3]["field_present"])
        self.assertTrue(all(row["raw_trace_unchanged"] for row in extra["cases"]))

    def test_repair_manifest_tamper_and_unapproved_runtime_path_rejected(self):
        spec = importlib.util.spec_from_file_location("_r1_gate_probe", ROOT / "scripts/dwd_baseline/preservation.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        snapshot = gate.protected_snapshot()
        policy = json.loads(gate.REPAIRS.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "exceptions.json"
            file.write_text(json.dumps(policy) + " ", encoding="utf-8")
            with patch.object(gate, "REPAIRS", file), self.assertRaisesRegex(ValueError, "repair_inventory_changed"):
                gate.approved_exceptions(snapshot)
            policy["exceptions"][0]["path"] = "custom_components/weather_router/providers/dwd.py"
            file.write_text(json.dumps(policy), encoding="utf-8")
            with patch.object(gate, "REPAIRS", file), patch.object(gate, "REPAIRS_SHA256", gate.inventory_digest(file.read_bytes())):
                with self.assertRaisesRegex(ValueError, "unauthorized_repair"):
                    gate.approved_exceptions(snapshot)


class GvpHttpIdentityTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_request_method_preserves_headers_roles_timeout_and_revision(self):
        requests = []
        fail = False
        class Response:
            async def __aenter__(self): return self
            async def __aexit__(self, *args): return False
            def raise_for_status(self):
                if fail: raise OSError("synthetic HTTP 503")
            async def read(self): return b"synthetic RSS fixture"
        session = types.SimpleNamespace(get=lambda *args, **kwargs:(requests.append((args,kwargs)) or Response()))
        diagnostic = types.ModuleType("_r4_gvp.diagnostic_center")
        diagnostic.observed_clientsession = lambda hass, provider, client:client
        package = types.ModuleType("_r4_gvp")
        package.__path__ = [str(COMPONENT)]
        source = (COMPONENT / "providers/smithsonian_volcanoes.py").read_text(encoding="utf-8")
        literals = {node.targets[0].id:ast.literal_eval(node.value) for node in ast.parse(source).body
                    if isinstance(node, ast.Assign) and isinstance(node.targets[0],ast.Name)
                    and node.targets[0].id in {"_RSS_URL","_PROVIDER_REVISION"}}
        namespace = {**literals, "__package__":"_r4_gvp.providers", "async_get_clientsession":lambda hass:session,
                     "_parse_rss":lambda raw:[{"geometry":None,"parameters":{"report_type":"weekly_volcanic_activity_report_event"}}],
                     "_point_in_bbox":lambda geometry,bbox:True}
        fn = audit.functions(COMPONENT / "providers/smithsonian_volcanoes.py", {"async_get_hazard_feed"}, namespace)["async_get_hazard_feed"]
        with patch.dict(sys.modules, {"_r4_gvp":package,"_r4_gvp.diagnostic_center":diagnostic}):
            provider = types.SimpleNamespace(id="smithsonian_volcanoes",name="GVP")
            result = await fn(provider,None,"weekly_volcanic_activity")
            args, kwargs = requests[0]
            self.assertEqual(args, (literals["_RSS_URL"],))
            self.assertEqual(kwargs["headers"]["User-Agent"], "WeatherRouter/0.10 (+https://github.com/TheDaimos/weather-router-pub)")
            self.assertEqual(kwargs["headers"]["Accept"], "application/rss+xml,application/xml,text/xml,*/*")
            self.assertEqual(kwargs["timeout"], 20)
            self.assertEqual(result["provider_revision"], "wr-0.10.132-gvp-http-identification-1")
            self.assertEqual(result["source_class"], "observation")
            self.assertTrue(result["provider_metadata"]["weekly_report"])
            self.assertFalse(result["provider_metadata"]["real_time_warning_feed"])
            self.assertEqual(result["events"][0]["parameters"]["report_type"], "weekly_volcanic_activity_report_event")
            with self.assertRaises(ValueError):
                await fn(provider,None,"not_supported")
            self.assertEqual(len(requests),1)
            fail = True
            with self.assertRaises(OSError):
                await fn(provider,None,"weekly_volcanic_activity")
