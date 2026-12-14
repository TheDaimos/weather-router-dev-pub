"""Christian Köhler – actual DRA126 guard path; all six accepted counterprobes."""
import importlib.util,json,sys,unittest,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('_wr_dra126_probe',ROOT/'scripts/dwd_baseline/dra126_probe.py')
probe=importlib.util.module_from_spec(spec);spec.loader.exec_module(probe)


class Dra126GuardTests(unittest.IsolatedAsyncioTestCase):
    async def test_01_exact_reported_regression_is_reproduced(self):
        result,_=await probe.probe(probe.actual_source(probe.BAD_REVISION))
        self.assertEqual((result['marker'],result['status'],result['warning']),('LAB_FRONTEND_REV','downgrade',True))
        self.assertEqual(result['source_version'],probe.BAD_REVISION)
        self.assertEqual(result['local_version'],probe.OLD_REVISION)
    async def test_02_actual_hotfix_upgrade_marker_and_no_false_warning(self):
        result,calls=await probe.probe()
        self.assertEqual((result['marker'],result['status'],result['regression'],result['warning']),('LAB_FRONTEND_REV','upgrade',False,False))
        self.assertEqual(result['source_version'],probe.REVISION)
        self.assertNotIn('frontend/weather-router-lab.js',calls)
    async def test_03_later_installed_date_remains_a_real_regression(self):
        result,_=await probe.probe(local=probe.installed_markers('2026-12-15-wr-v1.0.4-dev2-loader335'))
        self.assertEqual((result['status'],result['regression'],result['warning']),('downgrade',True,True))
    async def test_04_already_installed_bad_marker_can_upgrade(self):
        result,_=await probe.probe(local=probe.installed_markers(probe.BAD_REVISION))
        self.assertEqual((result['status'],result['warning']),('upgrade',False))
    async def test_05_same_marker_with_file_changes_still_warns(self):
        result,_=await probe.probe(local=probe.installed_markers(probe.REVISION))
        self.assertEqual((result['status'],result['warning'],result['reason']),('same',True,'same_version_with_file_changes'))
    async def test_06_higher_manifest_cannot_override_selected_frontend_marker(self):
        source=probe.actual_source(probe.BAD_REVISION);source['custom_components/weather_router/manifest.json']=b'{"version":"9.0.0"}'
        result,_=await probe.probe(source)
        self.assertEqual((result['marker'],result['status']),('LAB_FRONTEND_REV','downgrade'))


class HotfixScopeTests(unittest.TestCase):
    def test_only_one_literal_changed_against_approved_build(self):
        policy=json.loads((ROOT/'docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json').read_text())
        row=policy['runtime_override'];raw=(ROOT/row['path']).read_bytes().replace(b'\r\n',b'\n')
        self.assertEqual(hashlib.sha256(raw).hexdigest(),row['approved_sha256'])
        self.assertEqual(raw.count(row['new_literal'].encode()),1)
        old=raw.replace(row['new_literal'].encode(),row['old_literal'].encode())
        self.assertEqual(hashlib.sha256(old).hexdigest(),row['before_sha256'])
    def test_prior_1243_and167_test_identities_are_retained(self):
        data=json.loads((ROOT/'docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json').read_text())
        def ids(suite):
            for x in suite:
                if isinstance(x,unittest.TestSuite):yield from ids(x)
                else:yield x.id()
        actual=set(ids(unittest.defaultTestLoader.discover(str(ROOT/'tests'),pattern='test_*.py')))
        self.assertEqual(len(data['prior_full_ids']),1243)
        self.assertEqual(len(data['prior_preservation_ids']),167)
        self.assertTrue(set(data['prior_full_ids']).issubset(actual))
        self.assertTrue(set(data['prior_preservation_ids']).issubset(actual))
    def test_real_v1_marker_ranks_and_unpaired_old_loader(self):
        ns,markers=probe.guard_namespace()
        self.assertEqual(markers._rank('LAB_FRONTEND_REV'),70)
        self.assertEqual(markers._rank('manifest.version'),50)
        old=probe.installed_markers()['custom_components/weather_router/const.py']
        self.assertFalse(any(m.name=='DEV_LOADER_REV' for m in markers.extract_version_markers('integration','const.py',old)))
        self.assertTrue(any(m.name=='DEV_LOADER_REV' and m.rank==90 for m in markers.extract_version_markers('integration','const.py',probe.actual_source()['custom_components/weather_router/const.py'])))
    def test_separate_dev_final_numeric_defect_is_not_silently_fixed(self):
        ns,_=probe.guard_namespace()
        self.assertEqual(ns['_version_order']('1.0.4','1.0.4.dev1'),'downgrade')
        self.assertEqual(ns['_version_order']('1.0.4.dev1','0.10.330'),'upgrade')
        self.assertEqual(ns['_version_order']('1.0-loader-334','0.10-loader-333'),'upgrade')
