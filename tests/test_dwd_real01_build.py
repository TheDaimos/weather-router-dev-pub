"""Christian Köhler – DEV identity, exact metadata scope, historical identity retention."""
import hashlib,importlib.util,json,subprocess,unittest
from copy import deepcopy
from pathlib import Path
from wr_real01_build_contract import normalize_build_metadata
from wr_public_version_contract import assert_current_version_surfaces
ROOT=Path(__file__).resolve().parents[1]
C=ROOT/'custom_components/weather_router'


class Real01BuildTests(unittest.TestCase):
    def test_actual_dev_manifest_loader_and_frontend(self):
        manifest=json.loads((C/'manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['version'],'1.0.4.dev1')
        result=assert_current_version_surfaces(self,(C/'const.py').read_text(encoding='utf-8'),(C/'frontend/weather-router-lab.js').read_text(encoding='utf-8'),(C/'frontend/weather-router-lab-dev-loader.js').read_text(encoding='utf-8'),manifest)
        self.assertEqual(result,((1,0,4),334))
    def test_only_five_runtime_metadata_paths_differ(self):
        policy=json.loads((ROOT/'docs/dwd/real01-build/BUILD-PRESERVATION.json').read_text(encoding='utf-8'))
        self.assertEqual(len(policy['runtime_metadata']),5)
        for path,row in policy['runtime_metadata'].items():
            source=(ROOT/path).read_text(encoding='utf-8')
            restored=normalize_build_metadata(path,source)
            self.assertEqual(hashlib.sha256(restored.encode()).hexdigest(),row['handoff_sha256'])
        self.assertIn('LAB_FRONTEND_REV = "2026-12-14-wr-v1.0.4-dev1-loader334"',(C/'__init__.py').read_text(encoding='utf-8'))
    def test_metadata_normalization_cannot_hide_semantic_edit(self):
        with self.assertRaises(AssertionError):normalize_build_metadata('custom_components/weather_router/const.py',(C/'const.py').read_text(encoding='utf-8')+'\nUNAUTHORIZED = True\n')
    def test_invalid_or_baseline_dev_versions_rejected(self):
        manifest=json.loads((C/'manifest.json').read_text(encoding='utf-8'));backend=(C/'const.py').read_text(encoding='utf-8');lab=(C/'frontend/weather-router-lab.js').read_text(encoding='utf-8');loader=(C/'frontend/weather-router-lab-dev-loader.js').read_text(encoding='utf-8')
        for invalid in ('1.0.3.dev1','1.0.4.dev0','1.0.4.dev01','1.0.4-dev1','1.0.4.rc1','1.0.04.dev1'):
            with self.subTest(version=invalid),self.assertRaises(AssertionError):assert_current_version_surfaces(self,backend,lab.replace('1.0.4.dev1',invalid),loader.replace('1.0.4.dev1',invalid),dict(manifest,version=invalid))
    def test_161_prior_test_identities_preserved(self):
        def ids(suite):
            for child in suite:
                if isinstance(child,unittest.TestSuite):yield from ids(child)
                else:yield child.id()
        actual=[]
        for pattern in ('test_dwd_baseline_preservation.py','test_dwd_baseline_versions.py','test_dwd_baseline_investigation.py','test_moon*.py','test_opera_defaults.py','test_consumer_routing_policy.py','test_log_git_default_targets.py','test_dwd_baseline_repairs.py','test_dwd_final_remainder.py','test_dwd_gbif_repair.py','test_dwd_r12_structure.py'):
            actual.extend(ids(unittest.defaultTestLoader.discover(str(ROOT/'tests'),pattern=pattern)))
        expected=json.loads((ROOT/'docs/dwd/real01-build/BUILD-PRESERVATION.json').read_text(encoding='utf-8'))['prior_161_ids']
        self.assertEqual(len(actual),161);self.assertEqual(set(actual),set(expected))
    def test_previous_release_identity_remains_valid(self):
        # Actual earlier public snapshot preserved in the immutable recovery bundle;
        # strict helper still understands stable versions without coupling patch/loader.
        backend=normalize_build_metadata('custom_components/weather_router/const.py',(C/'const.py').read_text(encoding='utf-8'))
        lab=normalize_build_metadata('custom_components/weather_router/frontend/weather-router-lab.js',(C/'frontend/weather-router-lab.js').read_text(encoding='utf-8'))
        loader=normalize_build_metadata('custom_components/weather_router/frontend/weather-router-lab-dev-loader.js',(C/'frontend/weather-router-lab-dev-loader.js').read_text(encoding='utf-8'))
        manifest=json.loads(normalize_build_metadata('custom_components/weather_router/manifest.json',(C/'manifest.json').read_text(encoding='utf-8')))
        self.assertEqual(assert_current_version_surfaces(self,backend,lab,loader,manifest),((1,0,3),333))
