"""Christian Köhler – versioned DEV package, exact nonfunctional scope and DRA probe."""
from __future__ import annotations
import argparse,asyncio,hashlib,importlib.util,json,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('_real01_prep_tool',Path(__file__).with_name('real01_prep.py'))
prep=importlib.util.module_from_spec(spec);spec.loader.exec_module(prep)
VERSION='1.0.4.dev1';LOADER='1.0-loader-334';BASE='9ef2890534e6a7c6f0b4c4941c438c24fdd2c8d5'


def scope(source):
    data=json.loads(prep.git('show',source+':docs/dwd/real01-build/BUILD-PRESERVATION.json'))
    if prep.git('ls-tree',source,'docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json').strip():
        change=json.loads(prep.git('show',source+':docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json'))['runtime_override']
        row=data['runtime_metadata'][change['path']]
        row.update(approved_sha256=change['approved_sha256'],approved_git_blob=change['approved_git_blob'])
        row['replacements']=row['replacements']+[[change['old_literal'],change['new_literal']]]
    before={n:i.split()[2] for i,n in (row.split('\t',1) for row in prep.git('ls-tree','-r',BASE,'custom_components/weather_router').decode().splitlines())}
    after={n:i.split()[2] for i,n in (row.split('\t',1) for row in prep.git('ls-tree','-r',source,'custom_components/weather_router').decode().splitlines())}
    assert set(before)==set(after) and len(after)==184
    changed=[]
    for path,blob in after.items():
        if blob==before[path]:continue
        row=data['runtime_metadata'][path];raw=prep.git('cat-file','blob',blob).decode().replace('\r\n','\n')
        assert prep.sha(raw.encode())==row['approved_sha256']
        for old,new in reversed(row['replacements']):assert raw.count(new)==1;raw=raw.replace(new,old,1)
        assert prep.sha(raw.encode())==row['handoff_sha256'];changed.append(path)
    assert set(changed)==set(data['runtime_metadata']) and len(changed)==5
    assert prep.git('ls-tree','-r',source,'contracts')==prep.git('ls-tree','-r',BASE,'contracts')
    return {'baseline':BASE,'runtime_files':184,'byte_identical_files':179,'metadata_only_files':changed,'semantic_equivalence_after_exact_metadata_reversal':True,'contracts_unchanged':True}


def configure(source):
    result=scope(source);prep.CODE=source;prep.HANDOFF=source;prep.payloads.cache_clear();return result


def package(output,source):
    proof=configure(source);output.mkdir(parents=True,exist_ok=False)
    payloads=prep.payloads();files={name:row['payload'] for name,row in payloads.items()}
    for name in ('LICENSE.md','COPYRIGHT.md','BRANDING.md','deploy-relay.json'):files[name]=prep.git('show',source+':'+name)
    manifest=json.loads(files['custom_components/weather_router/manifest.json']);assert manifest['version']==VERSION
    archive=output/'WeatherRouter-1.0.4.dev1-DEV.zip'
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
        for name,raw in sorted(files.items()):
            item=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0));item.external_attr=0o100644<<16;item.compress_type=zipfile.ZIP_DEFLATED;z.writestr(item,raw)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))==188
        for name,raw in files.items():assert z.read(name)==raw and not raw.startswith(b'version https://git-lfs')
    result={'creator':'Christian Köhler','status':'DEV_BUILD_NOT_AUTHORIZED_FOR_HA_INSTALL','source_commit':source,'product_version':VERSION,'loader_revision':LOADER,'runtime_scope':proof,'archive':archive.as_posix(),'archive_bytes':archive.stat().st_size,'archive_sha256':prep.sha(archive.read_bytes()),'package_files':188,'runtime_payloads':[{k:v for k,v in dict(path=name,**row).items() if k!='payload'} for name,row in sorted(payloads.items())]}
    (output/'CANDIDATE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(output/'SHA256SUMS.txt').write_text(result['archive_sha256']+'  '+archive.name+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in result.items() if k!='runtime_payloads'}))


async def dra(engine,output,source):
    proof=configure(source)
    assert prep.git('show',source+':deploy-relay.json').replace(b'\r\n',b'\n')==(ROOT/'deploy-relay.json').read_bytes().replace(b'\r\n',b'\n')
    await prep.dra_probe(engine,output,source)
    name='_real01_'+prep.sha(str(engine).encode())[:10]
    markers=sys.modules[name+'.version_markers'];values=set()
    for path,row in prep.payloads().items():
        values.update(marker.value for marker in markers.extract_version_markers('integration',path.removeprefix('custom_components/weather_router/'),row['payload']))
    assert VERSION in values and LOADER in values
    report=json.loads((output/'DRA-RESULT.json').read_text(encoding='utf-8'));report.update(product_version=VERSION,loader_revision=LOADER,source_scope=proof,actual_engine_version_markers_verified=True)
    (output/'DRA-RESULT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--source',required=True);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--dra-engine',type=Path);args=parser.parse_args()
    if args.dra_engine:asyncio.run(dra(args.dra_engine,args.output,args.source))
    else:package(args.output,args.source)
