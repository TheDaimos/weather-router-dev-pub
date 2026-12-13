"""Christian Köhler – reproducible immutable-baseline candidate and DRA PREP probe.

No HA connection, release, version change or private source copying. DRA engines
are imported read-only from supplied local references; mutations target new fixtures.
"""
from __future__ import annotations
import argparse,asyncio,hashlib,importlib,io,json,re,subprocess,sys,types,zipfile
from pathlib import Path
from functools import lru_cache

ROOT=Path(__file__).resolve().parents[2]
CODE='a93d1a821b1de86083355b8a6b41eed006b4685f'
HANDOFF='227b75346fecf446374574b91877926888674f54'


def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args])
@lru_cache(maxsize=1)
def payloads():
    inventory={}
    common=Path(git('rev-parse','--git-common-dir').decode().strip())
    if not common.is_absolute():common=(ROOT/common).resolve()
    for row in git('ls-tree','-r',CODE,'custom_components/weather_router').decode().splitlines():
        info,name=row.split('\t',1);mode,kind,blob=info.split();assert kind=='blob' and mode=='100644'
        raw=git('cat-file','blob',blob);oid=None
        match=re.fullmatch(rb'version https://git-lfs.github.com/spec/v1\noid sha256:([a-f0-9]{64})\nsize (\d+)\n',raw)
        if match:
            oid=match[1].decode();raw=(common/'lfs/objects'/oid[:2]/oid[2:4]/oid).read_bytes()
            assert sha(raw)==oid and len(raw)==int(match[2])
        inventory[name]={'payload':raw,'git_blob':blob,'lfs_oid':oid,'sha256':sha(raw),'bytes':len(raw)}
    assert len(inventory)==184
    assert git('ls-tree','-r',CODE,'custom_components/weather_router')==git('ls-tree','-r',HANDOFF,'custom_components/weather_router')
    return inventory


def package(output,metadata_commit):
    output.mkdir(parents=True,exist_ok=False)
    files=payloads();manifest=git('show',metadata_commit+':deploy-relay.json')
    archive=output/'WeatherRouter-REAL01-PREP-a93d1a8.zip'
    packaged={name:row['payload'] for name,row in files.items()}
    for name in ('LICENSE.md','COPYRIGHT.md','BRANDING.md'):packaged[name]=git('show',CODE+':'+name)
    packaged['deploy-relay.json']=manifest
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
        for name,raw in sorted(packaged.items()):
            item=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0));item.external_attr=0o100644<<16;item.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(item,raw)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))==188
        assert set(z.namelist())==set(packaged)
        for name,raw in packaged.items():assert z.read(name)==raw
        assert not any(raw.startswith(b'version https://git-lfs') for raw in packaged.values())
    report={'creator':'Christian Köhler','status':'PREP_ONLY_NOT_AUTHORIZED_FOR_HA_INSTALL','runtime_code_commit':CODE,'protected_handoff_commit':HANDOFF,'deployment_metadata_commit':metadata_commit,
        'product_version':'1.0.3','loader_revision':'1.0-loader-333','version_changed':False,'runtime_components':184,'runtime_payloads_unchanged':True,
        'lfs_runtime_payloads':sum(row['lfs_oid'] is not None for row in files.values()),'package_files':len(packaged),'archive':archive.as_posix(),'archive_sha256':sha(archive.read_bytes()),'archive_bytes':archive.stat().st_size,
        'files':[{k:v for k,v in dict(path=name,**row).items() if k!='payload'} for name,row in sorted(files.items())]}
    (output/'CANDIDATE.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (output/'SHA256SUMS.txt').write_text(report['archive_sha256']+'  '+archive.name+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='files'}))


async def dra_probe(engine,output,source_commit=CODE):
    name='_real01_'+sha(str(engine).encode())[:10];pkg=types.ModuleType(name);pkg.__path__=[str(engine)];sys.modules[name]=pkg
    modules={k:importlib.import_module(name+'.'+k) for k in ('manifest','planner','source_inventory','preview','deployment')}
    raw_manifest=git('show',source_commit+':deploy-relay.json') if source_commit!=CODE else (ROOT/'deploy-relay.json').read_bytes()
    manifest=modules['manifest'].parse_manifest(raw_manifest,expected_repository='TheDaimos/weather-router-dev-pub',expected_project_id='weather_router')
    assert git('ls-tree','-r',source_commit,'custom_components/weather_router')==git('ls-tree','-r',CODE,'custom_components/weather_router')
    files=payloads();captures=[]
    class Client:
        def __init__(self,*args):pass
        async def async_list_directory(self,repository,path,*,ref):
            assert ref==source_commit;prefix=path.rstrip('/')+'/'
            rows={}
            for name,row in files.items():
                if not name.startswith(prefix):continue
                rest=name[len(prefix):];first=rest.split('/')[0];isdir='/' in rest
                rows[first]=types.SimpleNamespace(path=prefix+first,type='dir' if isdir else 'file',size=0 if isdir else row['bytes'],sha=row['git_blob'])
            return tuple(rows.values())
        async def async_iter_file_bytes(self,repository,path,*,ref,max_bytes=None,**kwargs):
            assert ref==source_commit;raw=files[path]['payload'];assert max_bytes is None or len(raw)<=max_bytes
            captures.append(path)
            for i in range(0,len(raw),65536):yield raw[i:i+65536]
        async def async_get_file_bytes(self,repository,path,*,ref,max_bytes=None,**kwargs):
            return b''.join([b async for b in self.async_iter_file_bytes(repository,path,ref=ref,max_bytes=max_bytes)])
    for key in ('source_inventory','deployment'):modules[key].GitHubClient=Client
    inv=await modules['source_inventory'].async_build_source_inventory(None,manifest,source_ref='feature/dwd-baseline-repair',source_commit=source_commit)
    assert inv.total_files==184
    output.mkdir(parents=True,exist_ok=False);config=output/'synthetic-config';config.mkdir()
    target=config/'custom_components/weather_router';target.mkdir(parents=True)
    (target/'old.txt').write_bytes(b'SYNTHETIC_OLD_RUNTIME')
    untouched=config/'custom_components/unrelated';untouched.mkdir();(untouched/'keep.txt').write_bytes(b'SYNTHETIC_UNRELATED')
    preview=modules['preview'].build_preview(manifest,inv,config_root=config)
    result=await modules['deployment'].async_execute_deployment(None,manifest,inv,preview,token=None,config_root=config)
    assert result.error is None,(result.state,result.error)
    for path,row in files.items():assert (config/path).read_bytes()==row['payload']
    assert not (target/'old.txt').exists()
    assert (untouched/'keep.txt').read_bytes()==b'SYNTHETIC_UNRELATED'
    if hasattr(modules['deployment'],'restore_project_backup'):
        modules['deployment'].restore_project_backup(config_root=config,project_id='weather_router',repository='TheDaimos/weather-router-dev-pub',backup_transaction_id=result.transaction_id)
        restore_path='existing manual backup restore engine'
    else:
        modules['deployment']._rollback(config_root=config,backup_root=Path(result.backup_path),transaction_id=result.transaction_id)
        restore_path='existing internal rollback engine; no manual restore API claimed'
    assert (target/'old.txt').read_bytes()==b'SYNTHETIC_OLD_RUNTIME'
    assert {p.relative_to(target).as_posix():p.read_bytes() for p in target.rglob('*') if p.is_file()}=={'old.txt':b'SYNTHETIC_OLD_RUNTIME'}
    assert (untouched/'keep.txt').read_bytes()==b'SYNTHETIC_UNRELATED'
    negatives=[]
    for bad in ('../outside','.storage','custom_components/../outside'):
        raw=json.loads((ROOT/'deploy-relay.json').read_text(encoding='utf-8'));raw['deployment']['groups'][0]['target']=bad
        try:modules['planner'].build_plan(modules['manifest'].parse_manifest(raw),source_ref='x',source_commit=CODE)
        except ValueError:negatives.append(bad)
        else:raise AssertionError('unsafe target accepted')
    result_report={'creator':'Christian Köhler','engine_path':engine.as_posix(),'runtime_code_commit':CODE,'deployment_source_commit':source_commit,'synthetic_filesystem_only':True,'ha_connected':False,'network_transport':'synthetic client; separate live Raw-Contents PNG probes recorded',
        'inventory_files':inv.total_files,'inventory_bytes':inv.total_bytes,'install_state':str(result.state),'restart_required':result.restart_required,'restart_executed':False,'all_184_payloads_verified':True,'rollback_verified':True,'rollback_path':restore_path,'unrelated_target_untouched':True,'negative_target_cases_rejected':negatives,
        'engine_files':{k:sha((engine/(k+'.py')).read_bytes().replace(b'\r\n',b'\n')) for k in modules}}
    (output/'DRA-RESULT.json').write_text(json.dumps(result_report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(result_report))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--metadata-commit');parser.add_argument('--dra-engine',type=Path);args=parser.parse_args()
    if args.dra_engine:asyncio.run(dra_probe(args.dra_engine,args.output,args.metadata_commit or CODE))
    elif args.metadata_commit:package(args.output,args.metadata_commit)
    else:parser.error('select --metadata-commit or --dra-engine')
