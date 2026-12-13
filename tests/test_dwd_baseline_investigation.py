"""Christian Köhler – S2B counterprobes. Synthetic I/O, no semantic approval."""
import ast
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("_s2_investigation", ROOT / "scripts/dwd_baseline/investigate.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
COMPONENT = audit.COMPONENT


class SemanticCounterprobes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.findings = audit.observations()

    def test_map_drift_is_exactly_metadata_opera_not_general_contract_rewrite(self):
        delta = self.findings["historical_map_differences"]
        self.assertEqual(len(delta), 14)
        self.assertTrue(all(any("opera" in part for part in d["path"]) for d in delta))
        self.assertTrue(all(d["mirror"] is None for d in delta))
        self.assertEqual(self.findings["removed_public_ids_from_mirror"], [])
        self.assertFalse(self.findings["approval_of_semantics"])
        self.assertEqual(self.findings["map_differences"], [], "R1 repairs only the historical metadata mirror drift")

    def test_metadata_discovery_is_not_numeric_rainfall_or_a_tile(self):
        mapping = audit.read("custom_components/weather_router/consumer_capability_map.json")
        counterexamples = self.findings["physical_pilot_counterexamples"]
        self.assertEqual({row["ref"] for row in counterexamples}, {
            "opera/opera_rate_discovery", "opera/opera_dbzh_discovery", "opera/opera_rate_history"})
        for row in counterexamples:
            self.assertIsNone(row["explicit"]["quantity"])
            self.assertIs(row["normalized"]["numeric"], False)
            self.assertEqual(row["explicit"]["measurement_method"], "metadata_discovery_only")
        for cap in mapping["providers"]["opera"]:
            self.assertEqual(mapping["capability_resource_types"]["providers"]["opera"][cap], "value")
            self.assertEqual(mapping["capability_coverage_semantics"]["providers"]["opera"][cap]["routing_authority"], "none")

    def test_historical_counts_have_exact_delta_not_a_license_to_add_capabilities(self):
        self.assertEqual(self.findings["counts"], {"providers":39,"internal":283,"public":230,
                                                  "numeric":199,"non_numeric":84})
        missing = self.findings["p6_missing"]
        expected = ["weather.opera.dbzh_discovery", "weather.opera.rate_discovery", "weather.opera.rate_history"]
        self.assertEqual(missing["inventory_public"], expected)
        self.assertEqual(missing["classification_public"], expected)
        self.assertEqual(missing["orphan_public"], expected)
        self.assertEqual(missing["utility_providers"], ["opera"])
        self.assertEqual(len(missing["orphan_internal"]), 3)

    def test_domain_catalogs_beyond_first_historical_count_assertion(self):
        public = audit.read("custom_components/weather_router/consumer_capability_map.json")["public_capabilities"]
        self.assertEqual(sorted(p for p in public if p.startswith("aviation.")),
            ["aviation.airmet.us","aviation.gairmet.us","aviation.sigmet.international"])
        self.assertEqual(sum(p.startswith("biological_hazards.") for p in public), 88)
        self.assertEqual(sum(p.startswith("space.") for p in public), 33)
        civil = public["civil_protection.warning.official"]
        self.assertEqual(civil["strategy"], "aggregate")
        self.assertEqual(civil["resource_types"], ["hazard_feed"])
        self.assertEqual(public["security.public_warning.official"]["hazard_types"], ["public_safety"])

    def test_actual_option_merge_preserves_explicit_saved_choices(self):
        namespace = audit.option_namespace()
        merge = namespace["_options_with_defaults"]
        saved = {"enabled_providers": ["dwd"], "enabled_domains": ["weather"],
                 "router_enabled": False, "show_sidebar_panel": False}
        original = deepcopy(saved)
        merged = merge(saved)
        self.assertEqual(saved, original)
        for key, value in saved.items():
            self.assertEqual(merged[key], value)
        empty = dict(saved, enabled_providers=[])
        self.assertEqual(merge(empty)["enabled_providers"], [])
        self.assertEqual(set(merge({})["enabled_providers"]),
                         set(self.findings["registry_current_defaults"]))
        self.assertTrue(all(self.findings["registry_current_defaults"].values()))

    def test_aurora_declared_roles_offsets_missing_and_invalid_time(self):
        module = audit.pure_module("_s2_time_probe", COMPONENT / "time_normalization.py")
        for field, role in (("data_time", "observed_at"), ("valid_time", "valid_at")):
            utc = module.normalize_provider_time("noaa_swpc", "aurora_ovation_latest", field, "2026-01-01T10:00:00Z")
            offset = module.normalize_provider_time("noaa_swpc", "aurora_ovation_latest", field, "2026-01-01T12:00:00+02:00")
            self.assertEqual(utc.iso, offset.iso)
            self.assertEqual(utc.role, role)
            for value in (None, "2026-01-01T10:00:00", "broken", 1767261600):
                result = module.normalize_provider_time("noaa_swpc", "aurora_ovation_latest", field, value)
                self.assertIsNone(result.iso)
        self.assertIsNone(module.normalize_provider_time("noaa_swpc", "aurora_ovation_latest", "forecast_reference_time", "2026-01-01T10:00:00Z").iso)

    def test_actual_consumer_time_boundary_uses_registry_and_preserves_missing(self):
        package = types.ModuleType("_s2_time_boundary")
        package.__path__ = [str(COMPONENT)]
        module = audit.pure_module("_s2_time_boundary.time_normalization", COMPONENT / "time_normalization.py")
        namespace = audit.functions(COMPONENT / "consumer_api.py", {"_provider_time"}, {"__package__":package.__name__})
        candidate = types.SimpleNamespace(provider=types.SimpleNamespace(id="noaa_swpc"),
                                         capability=types.SimpleNamespace(id="aurora_ovation_latest"))
        with patch.dict(sys.modules, {package.__name__: package, package.__name__ + ".time_normalization":module}):
            errors = set()
            fn = namespace["_provider_time"]
            self.assertEqual(fn(candidate, "data_time", "2026-01-01T10:00:00Z", {}, errors), "2026-01-01T10:00:00Z")
            self.assertEqual(fn(candidate, "valid_time", "2026-01-01T12:30:00+02:00", {}, errors), "2026-01-01T10:30:00Z")
            self.assertIsNone(fn(candidate, "data_time", None, {}, errors))
            self.assertEqual(errors, set())
            self.assertIsNone(fn(candidate, "data_time", "bad", {}, errors))
            self.assertEqual(errors, {"invalid_timestamp"})

    def test_export_observations_keep_unresolved_unknown_number_explicit(self):
        observations = self.findings["export_counterprobe"]
        self.assertIs(observations["real_git_export"], False)
        a, b, c, unknown_present, unknown_absent, mismatch = observations["cases"]
        self.assertEqual({a["displayed"],b["displayed"],c["displayed"]}, {"206"})
        self.assertEqual(a["exported"], a["displayed"])
        # Additional unknown-discovery edge, beyond the original two-item fixture.
        self.assertTrue(unknown_present["unregistered"])
        self.assertIsNone(unknown_present["exported"], "Authorized R8b fix omits unregistered UI placeholders")
        self.assertIsNone(unknown_absent["exported"])
        self.assertEqual(mismatch["calls"], 0)
        self.assertTrue(all(row["trace_unchanged"] for row in observations["cases"]))

    def test_actual_header_export_mark_follows_current_trace(self):
        current, different = self.findings["export_counterprobe"]["header"]
        self.assertEqual(current["label"], "✓ Export2Git")
        self.assertIs(current["highlighted"], True)
        self.assertEqual(different["label"], "Export2Git")
        self.assertIs(different["highlighted"], False)


class AuroraAdapterCounterprobes(unittest.IsolatedAsyncioTestCase):
    async def test_complete_real_adapter_with_synthetic_http_keeps_both_times(self):
        payload = {"Observation Time":"2026-01-01T10:00:00Z", "Forecast Time":"2026-01-01T10:30:00Z",
                   "Data Format":"Longitude Latitude Probability", "coordinates":[[0,0,20]]}
        class Response:
            async def __aenter__(self): return self
            async def __aexit__(self, *args): return False
            def raise_for_status(self): pass
            async def json(self): return payload
        calls = []
        session = types.SimpleNamespace(get=lambda *args, **kwargs: (calls.append((args,kwargs)) or Response()))
        diagnostic = types.ModuleType("_s2_adapter.diagnostic_center")
        diagnostic.observed_clientsession = lambda hass, provider, client: client
        package = types.ModuleType("_s2_adapter")
        package.__path__ = [str(COMPONENT)]
        namespace = audit.functions(COMPONENT / "providers/noaa_swpc.py", {"async_get_data_file"}, {
            "__package__":"_s2_adapter.providers", "async_get_clientsession":lambda hass:session,
            "_OVATION_URL":"https://example.invalid/synthetic", "_USER_AGENT":"synthetic-offline-probe"})
        provider = types.SimpleNamespace(id="noaa_swpc", name="NOAA SWPC")
        with patch.dict(sys.modules, {"_s2_adapter":package, "_s2_adapter.diagnostic_center":diagnostic}):
            fn = namespace["async_get_data_file"]
            result = await fn(provider, None, "aurora_ovation_latest")
            self.assertEqual(result["data_time"], payload["Observation Time"])
            self.assertEqual(result["valid_time"], payload["Forecast Time"])
            self.assertFalse(result["provider_metadata"]["local_visibility_guarantee"])
            for key in ("Observation Time", "Forecast Time"):
                original = payload.pop(key)
                with self.assertRaises(ValueError):
                    await fn(provider, None, "aurora_ovation_latest")
                payload[key] = original
            self.assertEqual(len(calls), 3)


if __name__ == "__main__":
    unittest.main()
