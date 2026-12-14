"""Christian Köhler – exact authorized version metadata, no semantic allowances."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]


def normalize_build_metadata(path,source):
    policy=json.loads((ROOT/'docs/dwd/real01-build/BUILD-PRESERVATION.json').read_text(encoding='utf-8'))
    hotfix=json.loads((ROOT/'docs/dwd/real01-hotfix/HOTFIX-PRESERVATION.json').read_text(encoding='utf-8'))
    change=hotfix['runtime_override']
    if path==change['path']:
        row=policy['runtime_metadata'][path].copy()
        row.update(approved_sha256=change['approved_sha256'])
        row['replacements']=row['replacements']+[[change['old_literal'],change['new_literal']]]
    else:row=policy['runtime_metadata'].get(path)
    if row is None:return source
    raw=source.replace('\r\n','\n')
    assert hashlib.sha256(raw.encode()).hexdigest()==row['approved_sha256'],path
    for before,after in reversed(row['replacements']):
        assert raw.count(after)==1,(path,after)
        raw=raw.replace(after,before,1)
    assert hashlib.sha256(raw.encode()).hexdigest()==row['handoff_sha256'],path
    return raw
