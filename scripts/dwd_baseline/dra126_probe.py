"""Christian Köhler – isolated test adapter for the pinned, unmodified DRA guard.

No HA, live HTTP or DRA mutation. GPL reference sources remain separately licensed
test data in docs/dwd/real01-hotfix/dra126; never packaged in WeatherRouter runtime.
"""
from pathlib import Path, PurePosixPath
import ast,asyncio,base64,binascii,hashlib,importlib.util,json,os,re,sys,tempfile
from stat import S_ISREG
from urllib.parse import quote,unquote,urlsplit,parse_qs

ROOT=Path(__file__).resolve().parents[2]
REFERENCE=ROOT/'docs/dwd/real01-hotfix/dra126'
REVISION='2026-12-14-wr-v1.0.4-dev1-loader334'
OLD_REVISION='2026-11-17-opera-lab-menu-v010327'
BAD_REVISION='real01-dev1-loader334'
INIT='custom_components/weather_router/__init__.py'


def blob(raw):
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()


def guard_namespace():
    provenance=json.loads((REFERENCE/'PROVENANCE.json').read_text(encoding='utf-8'))
    for name,row in provenance['files'].items():
        raw=(REFERENCE/name).read_bytes().replace(b'\r\n',b'\n')
        if hashlib.sha256(raw).hexdigest()!=row['sha256']:
            raise ValueError('dra126_reference_changed:'+name)
    spec=importlib.util.spec_from_file_location('_pinned_dra126_markers',REFERENCE/'version_markers.py')
    module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
    ns=dict(re=re,asyncio=asyncio,os=os,Path=Path,PurePosixPath=PurePosixPath,S_ISREG=S_ISREG,base64=base64,binascii=binascii,quote=quote,git_blob_sha=blob,PreflightError=ValueError,extract_version_markers=module.extract_version_markers,MAX_VERSION_MARKER_SCAN_BYTES=module.MAX_VERSION_MARKER_SCAN_BYTES)
    tree=ast.parse((REFERENCE/'remote_source.py').read_text(encoding='utf-8'))
    names={'_version_order','_read_local_version_file','_preview_version_guard'}
    functions=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in names]
    assert len(functions)==3
    exec(compile(ast.Module(body=functions,type_ignores=[]),str(REFERENCE/'remote_source.py'),'exec'),ns)
    return ns,module


def actual_source(revision=None):
    paths=('__init__.py','const.py','manifest.json','providers/__init__.py')
    result={'custom_components/weather_router/'+p:(ROOT/'custom_components/weather_router'/p).read_bytes().replace(b'\r\n',b'\n') for p in paths}
    if revision is not None:
        text=result[INIT].decode();match=re.findall(r'^LAB_FRONTEND_REV = "([^"]+)"$',text,re.M)
        assert len(match)==1
        result[INIT]=text.replace('LAB_FRONTEND_REV = "'+match[0]+'"','LAB_FRONTEND_REV = "'+revision+'"').encode()
    return result


def installed_markers(revision=OLD_REVISION):
    """Explicit synthetic marker fixture, not a private old-runtime source copy.

    Exact observed metadata and the old computed-f-string shape are preserved;
    no Python expression is executed by the real DRA literal marker extractor.
    Whole-runtime1/20/0/163 delta is independently evidenced by the DEPLOY inventory.
    """
    return {
        INIT:('LAB_FRONTEND_REV = "'+revision+'"\n').encode(),
        'custom_components/weather_router/const.py':b'DEV_BUILD_VERSION = read_manifest_version()\nDEV_LOADER_REV: Final = f"0.10-loader-{333}"\n',
        'custom_components/weather_router/manifest.json':b'{"version":"0.10.330"}',
        'custom_components/weather_router/providers/__init__.py':b'',
    }


async def probe(source=None,local=None):
    source=actual_source() if source is None else source
    local=installed_markers() if local is None else local
    ns,_=guard_namespace();calls=[];commit='a'*40
    async def get(session,url,token=None):
        parsed=urlsplit(url);name=unquote(parsed.path.split('/contents/',1)[1])
        assert parse_qs(parsed.query)=={'ref':[commit]}
        calls.append(name)
        return {'encoding':'base64','content':base64.b64encode(source[name]).decode()}
    ns['_get']=get
    with tempfile.TemporaryDirectory() as directory:
        root=Path(directory)
        for name,raw in local.items():
            path=root/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(raw)
        result=await ns['_preview_version_guard'](None,root,'https://synthetic.invalid',commit,{'groups':[{'source':'custom_components/weather_router','target':'custom_components/weather_router'}]},[{'path':n,'sha':blob(b),'size':len(b)} for n,b in source.items()],{n:blob(b) for n,b in local.items()},{'add':1,'change':20,'remove':0,'unchanged':163},None)
    return result,calls
