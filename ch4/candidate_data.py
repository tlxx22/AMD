"""Fixed-source ST v1 / MP v3. No training-side calls to graph or scaler fitting."""
from pathlib import Path
from datetime import datetime, timedelta
from xml.etree import ElementTree as ET
import sys
import zipfile
import csv
import numpy as np
from .bd_spec import PROFILES
from .imports import sha

ST, MP = 'ST-EVCDP-v1', 'MP-EVData'
EPOCH = {ST:'2022-06-19', MP:'2024-01-01'}
SPLIT = {ST:[432,576,720], MP:[7008,7896,8784]}
STATIONS = ['A1','A2','A3','A4','A5','A6','A9']


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def bucket(raw, average):
    x = np.asarray(raw, np.float64)
    require(x.ndim == 2 and len(x)%12 == 0, 'complete five minute index required')
    y = x.reshape(-1, 12, x.shape[1])
    good = np.isfinite(y).all(axis=1)
    return np.where(good, y.mean(1) if average else y.sum(1), np.nan)


def weather(path, wheel, times):
    sys.path.insert(0, str(wheel))
    try:
        import xlrd
        require(xlrd.__file__.startswith(str(wheel)+'/'), 'unbound xls reader')
        sh = xlrd.open_workbook(str(path)).sheet_by_index(0)
    finally:
        sys.path.pop(0)
    head = sh.row_values(0)
    cols = [head.index(n) for n in ('T', 'P', 'U')]
    rows = {}
    for i in range(1, sh.nrows):
        when = datetime.strptime(sh.cell_value(i, 0), '%d.%m.%Y %H:%M')
        require(when not in rows, 'duplicate weather hour')
        rows[when] = [float(sh.cell_value(i, j)) for j in cols]
    require(sorted(rows) == times, 'weather hours')
    return np.asarray([rows[t] for t in times])


def station_sheet(book, sheet, strings, times):
    xml = ET.fromstring(book.read(sheet))
    result = []
    for i, row in enumerate(xml.findall('.//{*}sheetData/{*}row')):
        cells = {c.get('r').rstrip('0123456789'):c.findtext('{*}v') for c in row.findall('{*}c')}
        if not i:
            require([strings[int(cells[c])] for c in 'AB']==['datetime','power'], 'time/power')
            continue
        if not cells.get('A') and not cells.get('B'):
            continue
        when = datetime(1899,12,30)+timedelta(seconds=round(float(cells['A'])*86400))
        require(when == times[0]+timedelta(hours=len(result)), 'station time axis')
        result.append(float(cells['B']) if cells.get('B') else np.nan)
    require(len(result) in (8784,8808), 'station coverage')
    return result[:8784]


def read_inputs(domain, sources, count):
    import pandas as pd
    for name, ref in sources.items():
        p = Path(ref['path'])
        require(p.resolve()==p and p.is_file() and sha(p)==ref['sha256'], 'source drift '+name)
    def src(name):
        return Path(sources[name]['path'])
    hours = SPLIT[domain][-1]
    times = [datetime.fromisoformat(EPOCH[domain])+timedelta(hours=i) for i in range(hours)]
    require(count in SPLIT[domain][1:], 'invalid materialization length')
    if domain==MP:
        with zipfile.ZipFile(src('MP.xlsx')) as z:
            strings = [''.join(t.text or '' for t in s.iterfind('.//{*}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
            rels = {r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
            sheets = ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
            mapping = {s.get('name'):rels[next(v for k,v in s.attrib.items() if k.endswith('}id'))] for s in sheets}
            values = np.array([station_sheet(z, 'xl/'+mapping[n], strings, times) for n in STATIONS]).T
        require(np.isfinite(values).all(), 'unexpected missing station hours')
        return STATIONS, np.array(times[:count], 'datetime64[ns]'), values[:count, :, None]
    axis = pd.to_datetime(pd.read_csv(src('time.csv')))
    require(axis.tolist()==list(pd.date_range(times[0],periods=hours*12,freq='5min')), 'ST clock')
    cols = []
    for name in ('volume.csv','price.csv'):
        df = pd.read_csv(src(name), index_col=0, float_precision='round_trip')
        require(np.array_equal(df.index,np.arange(1,8641)), 'time row alignment')
        if not cols:
            nodes = list(df.columns)
            require(len(nodes)==len(set(nodes))==247, 'ST node set')
        require(set(df.columns)==set(nodes), 'station order mismatch')
        raw = df[nodes].to_numpy(dtype=np.float64)
        require(np.isfinite(raw).all(), 'missing five-minute observations')
        cols.append(bucket(raw[:12*count],name=='price.csv'))
    w = weather(src('SZweather20220619-20220718.xls'),src('reader'),times)
    require(np.isfinite(w).all(), 'weather T/P/U')
    return nodes, np.array(times[:count], 'datetime64[ns]'), np.concatenate(
        (np.stack(cols,2),np.broadcast_to(w[:count,None],(count,247,3))),2)


def transformed(times, raw, scaler):
    from .data import causal_fill, calendar
    good = np.isfinite(raw)
    mu, std = map(np.array, (scaler['mean'],scaler['scale']))
    x = (causal_fill(raw,good,mu)-mu)/std
    c = calendar(times)
    hours = times.astype('datetime64[h]').astype(np.int64)%24
    h, d = hours*(2*np.pi/24), c[:,1].astype(float)*(2*np.pi/7)
    g = np.stack([np.sin(h),np.cos(h),np.sin(d),np.cos(d),c[:,1]>=5],1)
    x = np.concatenate([x,np.broadcast_to(g[:,None,:],(*raw.shape[:2],5))],axis=-1)
    return dict(times=times, x=x.astype('f4'), valid=good[...,0], raw_valid=good,
                y=np.where(good[...,0],x[...,0],0).astype('f4'),target_scale=np.array(std[0]))


def physical(lon, lat):
    x,y = np.deg2rad(np.asarray([lon,lat],dtype='f8'))
    h = np.sin((y[:,None]-y)/2)**2 + np.cos(y[:,None])*np.cos(y)*np.sin((x[:,None]-x)/2)**2
    return 2*6371.0088*np.arcsin(np.sqrt(np.clip(h,0,1)))


def association(y):
    n = y.shape[1]
    a = np.eye(n)
    d = np.full((n,n),np.inf)
    np.fill_diagonal(d,0)
    for i in range(n):
        for j in range(i):
            pair = y[:,[i,j]]
            pair = pair[np.isfinite(pair).all(1)]
            if len(pair)<2 or not (np.ptp(pair,0)>0).all():
                continue
            rho = np.clip(np.corrcoef(pair.T)[0,1],-1.,1.)
            require(np.isfinite(rho),'Pearson')
            a[i,j] = a[j,i] = max(0.,rho)
            d[i,j] = d[j,i] = np.sqrt(max(0.,2*(1-rho)))
    return a,d


def tail(task, folder, dest):
    """Called by the test worker only, after the group freeze and exclusive claim."""
    from .runtime_io import read, write_new
    from .grouped_execution import freeze_path
    name = task['id']
    config = read(folder/'config.json')
    group = next(g for g in config['execution_groups'] if name in g['task_ids'])
    fp = freeze_path(config,folder,name)
    claim = read(folder/'claims'/(name+'.json'))
    require(claim['task_id']==name and claim['freeze_sha256']==sha(fp) and
            claim['freeze_path']==str(fp.relative_to(folder)) and
            read(fp)['config_sha256']==sha(folder/'config.json') and
            [r['task_id'] for r in read(fp)['tasks']]==group['task_ids'], 'test gate')
    source = Path(task['data_path'])
    require(sha(source/'metadata.json')==task['metadata_sha256'], 'prefix metadata')
    meta = read(source/'metadata.json')
    if not dest.exists():
        nodes,times,raw = read_inputs(task['domain'],meta['sources'],meta['endpoints'][2])
        require(nodes==meta['node_order']==task['node_order'], 'tail nodes')
        arrays = transformed(times,raw,meta['scaler'])
        dest.mkdir(parents=True,exist_ok=False)
        for fn,h in meta['files'].items():
            require(sha(source/fn)==h, 'prefix file')
            v = np.load(source/fn,allow_pickle=False)
            x = arrays.get(fn[:-4],v)
            require(np.array_equal(x[:len(v)] if v.ndim else x,v),'prefix mismatch '+fn)
            np.save(dest/fn,x,allow_pickle=False)
        write_new(dest/'metadata.json',dict(meta,files={k:sha(dest/k) for k in meta['files']},rows=len(times)))
        write_new(dest/'complete.json',dict(prefix=task['metadata_sha256'],metadata=sha(dest/'metadata.json')))
    require(read(dest/'complete.json')==dict(prefix=task['metadata_sha256'],metadata=sha(dest/'metadata.json')),'tail identity')
    actual=read(dest/'metadata.json')
    require(actual==dict(meta,files=actual['files'],rows=meta['endpoints'][2]) and
            set(meta['files'])==set(actual['files']) and all(actual['files'][f]==meta['files'][f]
            for f in ('target_scale.npy','geo.npy','sem.npy')), 'tail contract')
    for f,h in actual['files'].items():
        require(sha(dest/f)==h,'test content drift')
    return dest
