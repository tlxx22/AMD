"""Offline comparison helpers only. Preparation producers are archived separately."""
import csv
import hashlib
import io
import os
from pathlib import Path
import tempfile
import time
import zipfile
from .charged_dual import CITIES, PACKAGE, SOURCE, VARIANT, digest, verify_assets
from .test_results import require
from .imports import sha
from .runtime_io import read, write_new

OFFICIAL = ('sites.csv','volume.csv','weather.csv','distance.csv')


def check_blob(path, record):
    require(path.is_file() and not path.is_symlink() and path.stat().st_size==record['size'],'official size')
    h=hashlib.sha1(f"blob {record['size']}\0".encode())
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):
            h.update(chunk)
    require(h.hexdigest()==record['sha'],'official Git object '+record['path'])
    return sha(path)


def download(c):
    raise RuntimeError('official acquisition retired for the independent package')


def compare_array(label, ours, theirs):
    import numpy as np
    require(ours.shape==theirs.shape,label+' shape')
    valid=np.isfinite(ours)&np.isfinite(theirs)
    mismatch=int(np.count_nonzero(np.isnan(ours)!=np.isnan(theirs)))
    diff=np.abs(ours[valid].astype(float)-theirs[valid].astype(float))
    errors=int(np.count_nonzero(diff))
    invalid=int(np.isinf(ours).sum()+np.isinf(theirs).sum())
    return dict(shape=list(ours.shape),elements=int(ours.size),finite=int(valid.sum()),
                missing_project=int(np.isnan(ours).sum()),missing_official=int(np.isnan(theirs).sum()),
                mask_mismatch=mismatch,different_finite=errors,invalid=invalid,
                max_abs=float(diff.max()) if diff.size else None,equal=not (mismatch or errors or invalid))


def aligned(frame, columns, clock):
    import pandas as pd
    times=pd.DatetimeIndex(pd.to_datetime(frame.iloc[:,0],errors='raise'))
    require(times.is_unique and len(times)==len(clock) and times.isin(clock).all(),'time coverage')
    require(frame.columns.is_unique and set(columns)<=set(frame.columns[1:]),'feature columns')
    return frame.set_index(times).loc[clock,columns].apply(pd.to_numeric,errors='raise').to_numpy(float)


def compare(city, prefix, temp, refs, spec):
    import numpy as np
    import pandas as pd
    from .data import causal_fill, fit_scaler
    from .prepare_data import prefix as table
    meta=read(prefix/'metadata.json')
    nodes=spec['node_order']
    require(nodes==meta['node_order'] and meta['dataset_variant']==VARIANT,'projection order')
    base=meta['member_base']
    def official(file):
        p=temp/(city+'_remove_zero-'+file)
        require(sha(p)==refs[p.name],'temporary file drift')
        return p
    clock=pd.date_range('2023-04-01',periods=4392,freq='h')
    report={}
    def check(k,a,b):
        report[k]=compare_array(k,a,b)
    weather_names=['temp','humidity','pressure']
    inputs=[]
    with zipfile.ZipFile(meta['source_archive']['path']) as z:
        for file in ('volume.csv','weather.csv'):
            with z.open(base+'/'+file) as f,io.TextIOWrapper(f,encoding='utf-8-sig') as src,official(file).open(encoding='utf-8-sig') as ref:
                left,right=table(src,len(clock)),table(ref,len(clock))
                require(not ref.read().strip() and not src.read().strip(),'unexpected trailing rows')
            if file=='volume.csv':
                require(set(right.columns[1:])==set(nodes) and list(left.columns[1:])==spec['full_order'],'volume IDs')
                cols=nodes
            else:
                cols=weather_names
            a,b=aligned(left,cols,clock),aligned(right,cols,clock)
            if file=='volume.csv':
                check('raw.volume',a,b)
            else:
                for i,k in enumerate(cols):
                    check('raw.'+k,a[:,i],b[:,i])
            inputs.append(b[:3952])
            del left,right,a,b
        sites=pd.read_csv(official('sites.csv'))
        sid=next(k for k in ['site_id','site'] if k in sites)
        sites.index=sites.pop(sid).astype(str)
        require(sites.index.is_unique and set(sites.index)==set(nodes),'site IDs')
        source=pd.read_csv(z.open(base+'/sites.csv'))
        source.index=source.pop(meta['station_id_column']).astype(str)
        require(source.index.is_unique and set(source.index)==set(spec['full_order']) and set(source)==set(sites),'attribute schema')
        for col in sorted(sites):
            check('raw.site.'+col,source.loc[nodes,col].to_numpy(float),sites.loc[nodes,col].to_numpy(float))
        dist=pd.read_csv(official('distance.csv'),index_col=0)
        dist.index=dist.index.astype(str)
        require(dist.index.is_unique and set(dist.index)==set(dist.columns)==set(nodes),'distance IDs')
        original=pd.read_csv(z.open(base+'/distance.csv'),index_col=0)
        original.index=original.index.astype(str)
        check('raw.distance',original.loc[nodes,nodes].to_numpy(float),dist.loc[nodes,nodes].to_numpy(float))
    volume,weather=inputs
    raw=np.concatenate([volume[...,None],np.broadcast_to(weather[:,None],(*volume.shape,3))],-1)
    mask=np.isfinite(raw)
    mean,scale=fit_scaler(raw[:3513],mask[:3513],(1,2,3))
    check('train.mean',np.asarray(meta['scaler']['mean']),mean)
    check('train.scale',np.asarray(meta['scaler']['scale']),scale)
    for key,v in dict(distance=dist.loc[nodes,nodes].to_numpy(float),
                      coordinates=sites.loc[nodes,['longitude','latitude']].to_numpy(float),
                      x=((causal_fill(raw,mask,mean)-mean)/scale).astype('float32'),
                      y=((volume-mean[0])/scale[0]).astype('float32'),valid=mask[...,0]).items():
        check('projected.'+key,np.load(prefix/(key+'.npy'),allow_pickle=False),v)
    require(np.array_equal(np.load(prefix/'times.npy'),clock[:3952].to_numpy()),'prefix times')
    return dict(source_hours=4392,generated_hours=3952,fields=report,identity_only=True,
                equal=all(r['equal'] for r in report.values()),order=digest(nodes),
                project_archive=meta['source_archive'],official_commit=SOURCE,city=city,
                generated_sha256=meta['files'],official_files={k:v for k,v in refs.items() if k.startswith(city+'_')})


def prepare(c,folder,anchor,stop):
    raise RuntimeError('attempt-local preparation retired, verify the independent package')
