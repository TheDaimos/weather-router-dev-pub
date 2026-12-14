"""Christian Köhler – additive stage-1 preservation, real code with synthetic I/O.

No installed HA/device result is implied. All old tests remain untouched.
"""
import asyncio
import ast
from copy import deepcopy
import importlib.util
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/weather_router"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


package = types.ModuleType("_dwd_preserved_runtime")
package.__path__ = [str(COMPONENT)]
sys.modules[package.__name__] = package
service = load(package.__name__ + ".raster_mosaic_service", COMPONENT / "raster_mosaic_service.py")
opera = load("_dwd_preserved_opera", COMPONENT / "opera_config.py")
profiles = load("_dwd_preserved_profiles", COMPONENT / "consumer_profiles.py")
mask = load("_dwd_preserved_mask", COMPONENT / "dwd_frame_mask.py")
gate = load("_dwd_preservation_gate", ROOT / "scripts/dwd_baseline/preservation.py")
recovery = load("_dwd_recovery_gate", ROOT / "scripts/dwd_baseline/recovery.py")
config_entries = types.ModuleType("homeassistant.config_entries")
config_entries.ConfigEntry = object
ha_core = types.ModuleType("homeassistant.core")
ha_core.HomeAssistant = object
with patch.dict(sys.modules, {"homeassistant.config_entries": config_entries,
                             "homeassistant.core": ha_core}):
    extensions = load(package.__name__ + ".extensions", COMPONENT / "extensions.py")

NOW = "2026-01-01T12:00:00Z"
IDS = ("dwd/radar_precipitation", "opera/opera_rate_raster", "nasa/gibs")


def request():
    return {"type": "weather_router/consumer/resolve_mosaic", "contract_version": 2,
        "capability": "weather.precipitation.layer",
        "context": {"type": "bbox", "west": 0, "south": 0, "east": 3, "north": 1},
        "time": {"mode": "latest_coherent", "max_data_age_seconds": 1650},
        "limits": {"max_layers": 12, "max_tile_requests": 12}}


def sources(bad=None, mode="http", received=None):
    result = []
    for i, identifier in enumerate(IDS):
        async def fetch(identifier=identifier):
            if received is not None:
                received.append(identifier)
            if identifier == bad:
                if mode == "timeout":
                    await asyncio.Event().wait()
                elif mode == "http":
                    raise OSError("synthetic HTTP 503")
                elif mode == "missing":
                    return None
            return {"tile_url": "https://example.invalid/{z}/{x}/{y}.png",
                    "attribution": "Synthetic preservation fixture", "legend": {},
                    "data_time": "2025-12-01T00:00:00Z" if identifier == bad and mode == "stale" else NOW}
        result.append({"source_id": identifier, "eligible": identifier != bad or mode != "disabled",
            "machine_coverage": {"scope": "bbox", "bbox": {
                "west": i, "south": 0, "east": i + 1, "north": 1}},
            "semantics": {"quantity": "precipitation_rate", "unit": "mm/h",
                          "measurement_method": "radar", "observation_kind": "observation"},
            "async_fetch": fetch})
    return result


class SourceGuardTests(unittest.TestCase):
    def test_inventory_anchor_is_portable_but_content_sensitive(self):
        self.assertEqual(gate.inventory_digest(b'{"files": {}}\n'),
                         gate.inventory_digest(b'{"files": {}}\r\n'))
        self.assertNotEqual(gate.inventory_digest(b'{"files": {}}\n'),
                            gate.inventory_digest(b'{"files": {"changed": 1}}\n'))
        self.assertEqual(gate.inventory_digest(gate.SNAPSHOT.read_bytes()), gate.SNAPSHOT_SHA256)

    def test_all_original_files_are_preserved(self):
        self.assertEqual(gate.verify(), [])

    def test_gate_detects_changes_deletions_and_new_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", str(root)], check=True, capture_output=True)
            file = root / "module.py"
            file.write_bytes(b"original\n")
            snapshot = {"source_commit": gate.BASE, "exceptions": [], "files": {
                "module.py": {"sha256": gate.digest(b"original\n"), "lf_text": True}}}
            self.assertEqual(gate.verify(root, snapshot), [])
            file.write_bytes(b"changed\n")
            self.assertIn("changed:module.py", gate.verify(root, snapshot))
            file.unlink()
            self.assertIn("missing_or_symlink:module.py", gate.verify(root, snapshot))
            file.write_bytes(b"original\r\n")
            self.assertEqual(gate.verify(root, snapshot), [])
            (root / "unexpected.py").write_text("pass", encoding="utf-8")
            self.assertIn("unapproved_addition:unexpected.py", gate.verify(root, snapshot))

    def test_no_stage1_exceptions(self):
        snapshot = json.loads(gate.SNAPSHOT.read_text(encoding="utf-8"))
        snapshot["exceptions"] = ["provider"]
        self.assertIn("stage1_baseline_or_exceptions_changed", gate.verify(snapshot=snapshot))

    def test_gate_detects_staged_change_behind_original_working_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", str(root)], check=True, capture_output=True)
            file = root / "module.py"
            original = b"original\n"
            oid = recovery.hashlib.sha1(b"blob 9\0" + original).hexdigest()
            snapshot = {"source_commit": gate.BASE, "exceptions": [], "files": {
                "module.py": {"sha256": gate.digest(original), "lf_text": True,
                              "git_blob": oid, "git_mode": "100644"}}}
            file.write_bytes(b"changed\n")
            subprocess.run(["git", "add", "--", "module.py"], cwd=root, check=True, capture_output=True)
            file.write_bytes(original)
            self.assertIn("index_changed:module.py", gate.verify(root, snapshot))

    def test_provider_and_capability_inventory_exact(self):
        current = json.loads((COMPONENT / "consumer_capability_map.json").read_text(encoding="utf-8"))
        self.assertEqual(len(current["providers"]), 39)
        self.assertEqual(sum(map(len, current["providers"].values())), 283)
        self.assertEqual(len(current["public_capabilities"]), 230)
        self.assertIn("opera", current["providers"])

    def test_manifest_and_loader_current_versions(self):
        manifest = json.loads((COMPONENT / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "1.0.4.dev1")
        self.assertIn("astronomy-engine==2.1.19", manifest["requirements"])
        self.assertIn("timezonefinder==8.2.0", manifest["requirements"])
        tree = ast.parse((COMPONENT / "const.py").read_text(encoding="utf-8"))
        backend = next(ast.literal_eval(n.value) for n in tree.body
                       if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)
                       and n.target.id == "DEV_LOADER_REV")
        loader = (COMPONENT / "frontend/weather-router-lab-dev-loader.js").read_text(encoding="utf-8")
        self.assertEqual(backend, re.search(r'LOADER_REV\s*=\s*"([^"]+)"', loader)[1])

    def test_profile_is_deny_only(self):
        profile = {"enabled": True, "excluded_providers": ["dwd"]}
        self.assertFalse(profiles.profile_allows_provider(profile, "dwd"))
        self.assertTrue(profiles.profile_allows_provider(profile, "nasa"))
        self.assertFalse(profiles.profile_allows_capability(
            {"enabled": False}, {}, "weather.warning.official")[0])

    def test_opera_saved_options_roundtrip_and_input_immutable(self):
        options = {"opera_services": {"RATE": False, "DBZH": True, "ACRR": False},
                   "opera_max_age_seconds": 1800, "unrelated_option": "keep"}
        before = deepcopy(options)
        updated = opera.update_config(options, {"max_stale_age_seconds": 3500})
        self.assertEqual(options, before)
        self.assertEqual(updated["unrelated_option"], "keep")
        self.assertEqual(opera.read_config(updated)["services"], before["opera_services"])
        self.assertEqual(opera.read_config(updated)["max_age_seconds"], 1800)
        self.assertEqual(opera.read_config(updated)["max_stale_age_seconds"], 3500)

    def test_opera_boundary_and_scientific_gate(self):
        settings = opera.read_config({})
        self.assertEqual((settings["max_age_seconds"], settings["stale_after_seconds"],
                          settings["max_stale_age_seconds"]), (1650, 1651, 3600))
        self.assertEqual(set(settings["scientific_status"].values()), {"UNVERIFIED"})
        self.assertEqual(opera.frame_status(1650, settings), "CURRENT")
        self.assertEqual(opera.frame_status(1651, settings), "UNAVAILABLE")
        stale = opera.read_config({"opera_serve_stale": True})
        self.assertEqual(opera.frame_status(3600, stale), "STALE")
        self.assertEqual(opera.frame_status(3601, stale), "UNAVAILABLE")

    def test_missing_dwd_mask_never_fabricates_coverage(self):
        self.assertEqual(mask.cached_mask(None, {}), (None, "not_configured"))

    def test_recovery_rejects_archive_traversal(self):
        for value in ("../source", "/source", "C:/source", "a\\b"):
            with self.assertRaises(ValueError):
                recovery.safe_name(value)

    def test_extension_manifest_valid_and_wrong_contract_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "synthetic_extension"
            root.mkdir()
            (root / "__init__.py").write_text("", encoding="utf-8")
            manifest = {"schema": "weather_router.extension.v1", "id": root.name,
                "provider": {"id": "synthetic_provider", "class": "SyntheticProvider",
                             "domains": ["weather"], "default_enabled": False},
                "consumer": {"provider_capabilities": {"temperature": ["weather.synthetic.temperature"]},
                             "public_capabilities": {"weather.synthetic.temperature": {"family": "temperature"}}}}
            file = root / "extension.json"
            file.write_text(json.dumps(manifest), encoding="utf-8")
            spec = extensions._extension_spec(root)
            self.assertEqual(spec.provider_id, "synthetic_provider")
            self.assertFalse(spec.default_enabled)
            manifest["schema"] = "weather_router.extension.invalid"
            file.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(ValueError):
                extensions._extension_spec(root)


class CacheAndExtensionIsolationTests(unittest.IsolatedAsyncioTestCase):
    def dwd_namespace(self):
        """Compile unchanged functions from the real provider, not a reconstruction."""
        source = ast.parse((COMPONENT / "providers/dwd.py").read_text(encoding="utf-8"))
        provider = next(n for n in source.body if isinstance(n, ast.ClassDef) and n.name == "DwdProvider")
        names = {"_cached_coverage_result", "_observe_background_result"}
        nodes = [n for n in source.body if isinstance(n, ast.FunctionDef) and n.name in names]
        nodes.append(next(n for n in provider.body if isinstance(n, ast.AsyncFunctionDef)
                          and n.name == "async_get_coverage_ready"))
        nodes.append(next(n for n in provider.body if isinstance(n, ast.AsyncFunctionDef)
                          and n.name == "async_get_hazard_feed"))
        namespace = {"asyncio": asyncio, "_CAPABILITY_MAP": {
            "radar": types.SimpleNamespace(layer="radar")}, "monotonic": lambda: 10,
            "_coverage_inflight_loop": asyncio.get_running_loop(),
            "_coverage_inflight": {}, "_coverage_failure_retry_until": {},
            "_coverage_last_refresh_reason": {}, "_coverage_result_cache": {},
            "_CAPABILITIES_TTL_SECONDS": 300,
            "__package__": package.__name__ + ".providers"}
        code = ast.Module(body=[ast.ImportFrom(module="__future__", names=[ast.alias(name="annotations")], level=0),
                               *nodes], type_ignores=[])
        exec(compile(ast.fix_missing_locations(code), "real_dwd_provider_functions", "exec"), namespace)
        return namespace

    async def test_cold_dwd_coverage_schedules_without_waiting(self):
        ns = self.dwd_namespace()
        calls = []
        class Host:
            def _start_coverage_lookup(self, hass, spec):
                calls.append(spec.layer)
            async def async_get_coverage(self, *args):
                raise AssertionError("cold preflight must not wait on network")
        result = await ns["async_get_coverage_ready"](Host(), None, "radar")
        self.assertIsNone(result)
        self.assertEqual(calls, ["radar"])

    async def test_warm_dwd_cache_and_hard_expiry(self):
        ns = self.dwd_namespace()
        ns["_coverage_result_cache"]["radar"] = {
            "loaded_at": 1, "valid_until": 20, "coverage": {"scope": "global"}}
        result = ns["_cached_coverage_result"]("radar", 10)
        self.assertEqual(result["scope"], "global")
        self.assertTrue(result["cache"]["valid"])
        self.assertIsNone(ns["_cached_coverage_result"]("radar", 20))
        self.assertEqual(ns["_coverage_result_cache"]["radar"]["valid_until"], 20)

    async def test_failed_extension_hook_does_not_block_independent_extension(self):
        calls = []
        async def broken(*args):
            raise RuntimeError("synthetic extension unavailable")
        async def healthy(*args):
            calls.append("healthy")
        hass = types.SimpleNamespace(data={extensions._EXTENSION_STATE_KEY: {
            "broken": types.SimpleNamespace(async_routing_changed=broken),
            "healthy": types.SimpleNamespace(async_routing_changed=healthy)}})
        diagnostics = types.ModuleType(package.__name__ + ".diagnostic_center")
        diagnostics.record = lambda *args, **kwargs: None
        with patch.dict(sys.modules, {diagnostics.__name__: diagnostics}):
            await extensions.async_notify_routing_changed(hass, None, {})
        self.assertEqual(calls, ["healthy"])

    async def test_cap_http_failure_does_not_mutate_radar_cache(self):
        ns = self.dwd_namespace()
        ns["_coverage_result_cache"]["radar"] = {
            "loaded_at": 1, "valid_until": 20, "coverage": {"scope": "global"}}
        before = deepcopy(ns["_coverage_result_cache"])
        class HttpFailure:
            async def __aenter__(self):
                raise OSError("synthetic CAP 503")
            async def __aexit__(self, *args):
                return False
        session = types.SimpleNamespace(get=lambda *args, **kwargs: HttpFailure())
        ns.update(async_get_clientsession=lambda hass: session,
                  _DWD_CAP_WARNINGS_URL="https://example.invalid/cap",
                  _REQUEST_TIMEOUT_SECONDS=20)
        diagnostics = types.ModuleType(package.__name__ + ".diagnostic_center")
        diagnostics.observed_clientsession = lambda hass, name, client: client
        with patch.dict(sys.modules, {diagnostics.__name__: diagnostics}):
            with self.assertRaises(OSError):
                await ns["async_get_hazard_feed"](types.SimpleNamespace(), None,
                                                   "official_weather_warnings")
        self.assertEqual(ns["_coverage_result_cache"], before)
        self.assertTrue(ns["_cached_coverage_result"]("radar", 10)["cache"]["valid"])


class ProviderIsolationTests(unittest.IsolatedAsyncioTestCase):
    async def resolve(self, bad=None, mode="http", received=None):
        return await service.resolve_mosaic_snapshot(request(), sources=sources(bad, mode, received),
            server_now=NOW, fetch_timeout_seconds=0.1)

    def identifiers(self, answer):
        return {row["source_id"] for row in answer["layers"]}

    async def test_three_independent_sources(self):
        self.assertEqual(self.identifiers(await self.resolve()), set(IDS))

    async def test_http_failure_isolated_each_direction(self):
        for bad in IDS:
            with self.subTest(bad=bad):
                self.assertEqual(self.identifiers(await self.resolve(bad)), set(IDS) - {bad})

    async def test_timeout_isolated_each_direction(self):
        for bad in IDS:
            with self.subTest(bad=bad):
                self.assertEqual(self.identifiers(await self.resolve(bad, "timeout")), set(IDS) - {bad})

    async def test_missing_payload_isolated_each_direction(self):
        for bad in IDS:
            with self.subTest(bad=bad):
                self.assertEqual(self.identifiers(await self.resolve(bad, "missing")), set(IDS) - {bad})

    async def test_stale_not_relabelled_fresh(self):
        for bad in IDS:
            with self.subTest(bad=bad):
                self.assertEqual(self.identifiers(await self.resolve(bad, "stale")), set(IDS) - {bad})

    async def test_disabled_source_not_contacted(self):
        calls = []
        answer = await self.resolve(IDS[0], "disabled", calls)
        self.assertNotIn(IDS[0], calls)
        self.assertEqual(self.identifiers(answer), set(IDS[1:]))

    async def test_concurrent_requests_leave_no_contact_task(self):
        answers = await asyncio.gather(self.resolve(IDS[0]), self.resolve(IDS[1]))
        self.assertEqual(self.identifiers(answers[0]), set(IDS[1:]))
        self.assertEqual(self.identifiers(answers[1]), {IDS[0], IDS[2]})
        pending = [task for task in asyncio.all_tasks()
                   if task is not asyncio.current_task() and not task.done()]
        self.assertEqual(pending, [])


if __name__ == "__main__":
    unittest.main()
