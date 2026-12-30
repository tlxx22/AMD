"""Test-only publication. Producers and exact scalar inputs stay in sealed fragments."""
import fcntl
import json
import math
import os
import tempfile
from pathlib import Path
from .imports import sha
from .runtime_io import read, write_new

CITIES = ('AMS','JHB','LOA','MEL','SPO','SZH')
DOMAINS = ('UrbanEV',)+CITIES+('PEMS04','PEMS08','ST-EVCDP-v1','MP-EVData')
FIELDS = ('version','dataset_variant','domain','H','P','mode','seed')
ROOT = Path(__file__).resolve().parents[2]/'amd-execution-evidence/m7'
TARGET = ROOT/'CH4_Version_Test_Results.md'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def metric(m):
    n = m['count']
    require(type(n) is int and n > 0, 'empty count')
    for name,total in [('mae','sae'),('mse','sse')]:
        v = m[total]/n
        require(math.isfinite(v) and v >= 0 and v == m[name], 'aggregate mismatch '+name)
    return m['mae'], m['mse']


def row(folder, task, version, commit):
    name = task['id']
    result = folder/name/'test-result.json'
    claim = folder/'claims'/(name+'.json')
    r = read(result)
    require(r['task_id']==read(claim)['task_id']==name, 'claim mismatch')
    m = r['formal_train_standardized']
    metric(m)
    return dict(version=version, dataset_variant=task.get('dataset_variant','full' if task['domain'] in CITIES else '—'),
                domain=task['domain'], H=task['H'], P=task['P'], mode=task.get('ablation') or 'full',
                seed=task['seed'], producer=str(folder/name), commit=commit, claim_sha256=sha(claim),
                result_sha256=sha(result), metric=m, **({'stations':r['stations']} if task['domain']=='MP-EVData' else {}))


def render(rows):
    unique = {}
    for r in rows:
        key = tuple(r[k] for k in FIELDS)
        require(key not in unique or unique[key]==r, 'producer conflict '+str(key))
        require(r['seed']==2024 and r['domain'] in DOMAINS and r['dataset_variant'] in
                (('full','remove_zero') if r['domain'] in CITIES else ('—',)), 'invalid result identity')
        metric(r['metric'])
        unique[key] = r
    lines = ['# 第四章各版本 Test 结果（标准化 MAE/MSE，seed=2024）']
    for version in sorted({r['version'] for r in unique.values()}):
        lines.extend(['',('## 独立时间参照 ModernTCN-U+V v10' if version==0 else f'## v{version}'),'','| 数据集 | 数据版本 | H | P | 配置 | MAE | MSE |',
                      '|---|---|---:|---:|---|---:|---:|'])
        values = [r for r in unique.values() if r['version']==version]
        for mode in sorted({r['mode'] for r in values},key=lambda x:(x!='full',x)):
            for variant in ('—','full','remove_zero'):
                subset = sorted([r for r in values if r['mode']==mode and r['dataset_variant']==variant],
                                key=lambda r:(DOMAINS.index(r['domain']),r['H']))
                totals = {d:[r for r in subset if r['domain']==d] for d in ('UrbanEV','ST-EVCDP-v1')}
                for r in subset:
                    mae,mse = metric(r['metric'])
                    lines.append(f"| {r['domain']} | {variant} | {r['H']} | {r['P']} | {mode} | {mae:.15g} | {mse:.15g} |")
                    d=r['domain']
                    four=totals.get(d)
                    if four and r is four[-1] and [x['H'] for x in four]==[3,6,9,12]:
                        a,b=[math.fsum(x['metric'][k] for x in four)/4 for k in ('mae','mse')]
                        lines.append(f'| {d} 四H等权 | — | — | 1 | {mode} | {a:.15g} | {b:.15g} |')
                    if d=='MP-EVData':
                        require(set(r['stations'])==set('A1 A2 A3 A4 A5 A6 A9'.split()),'MP station set')
                        for station,s in sorted(r['stations'].items()):
                            a,b=metric(s)
                            lines.append(f'| MP-EVData {station} | — | 3 | 1 | {mode} | {a:.15g} | {b:.15g} |')
                if [r['domain'] for r in subset]==list(CITIES):
                    a,b=[math.fsum(x['metric'][k] for x in subset)/6 for k in ('mae','mse')]
                    lines.append(f'| CHARGED 六城等权 | {variant} | 1 | 1 | {mode} | {a:.15g} | {b:.15g} |')
    return ('\n'.join(lines)+'\n').encode()


def merge(target, previous, additions, receipt, source):
    """Caller supplies immutable prior fragments. Never accept unaccounted MD bytes."""
    with target.with_suffix('.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        old = target.read_bytes() if target.exists() else None
        data = render(previous+additions)
        if receipt.exists():
            doc = read(receipt)
            require(doc['source']==source and doc['after']==sha(target) and old==data, 'publication drift')
            return doc
        require(old==data or old==(render(previous) if previous else None), 'unknown prior table')
        before = sha(target) if old is not None else None
        import hashlib
        after = hashlib.sha256(data).hexdigest()
        record = dict(source=source,before=before,after=after)
        intent = receipt.with_suffix('.intent.json')
        if intent.exists():
            saved = read(intent)
            require(saved['source']==source and saved['after']==after and before in (saved['before'],after), 'retry conflict')
            record = saved
        else:
            write_new(intent,record)
        if old!=data:
            with tempfile.NamedTemporaryFile(dir=target.parent,prefix='.results-',delete=False) as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(f.name,target)
            fd = os.open(target.parent,os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        require(sha(target)==after,'publication mismatch')
        write_new(receipt,record)
        return record


def publish(folder, history, history_sha, target=TARGET):
    require(sha(history)==history_sha,'prior source mismatch')
    done = read(folder/'complete.json')
    manifest = folder/'manifest.json'
    fragment = folder/'results-fragment.json'
    require(done['manifest_sha256']==sha(manifest) and done['checksums_sha256']==sha(folder/'checksums.sha256')
            and done['system_checksum_returncode']==0 and not (folder/'STOP').exists()
            and not (folder/'failure.json').exists(), 'unsealed batch')
    files = read(manifest)['files']
    require(files[fragment.name]==sha(fragment) and files['config.json']==sha(folder/'config.json'), 'fragment binding')
    require(files['runtime.json']==sha(folder/'runtime.json') and files['source-ledger.json']==sha(folder/'source-ledger.json'),
            'producer metadata drift')
    ledger = {r['task']:r for r in read(folder/'source-ledger.json')}
    tasks = read(folder/'config.json')['tasks']
    require(set(ledger)=={t['id'] for t in tasks} and len(ledger)==len(tasks),'ledger coverage')
    require(len(tasks)==done['training_tasks']==done['formal_test_evaluations'], 'partial run')
    rows = read(fragment)
    expected = []
    for t in tasks:
        if t.get('chapter_version') is not None:
            r = row(folder,t,t['chapter_version'],read(folder/'runtime.json')['commit'])
            require(files[t['id']+'/test-result.json']==r['result_sha256'] and
                    files['claims/'+t['id']+'.json']==r['claim_sha256'],'producer mismatch')
            require(ledger[t['id']]['test_result_sha256']==r['result_sha256'] and
                    ledger[t['id']]['producer']==r['producer'],'fragment provenance')
            expected.append(r)
    require(rows==expected and rows,'incomplete fragment')
    return merge(target,read(history),rows,folder.parent/'publication.json',
                 dict(fragment=sha(fragment),history=history_sha,complete=sha(folder/'complete.json')))
