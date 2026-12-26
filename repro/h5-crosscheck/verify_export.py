#!/usr/bin/env python3
# Copyright (c) 2026 Keven Crick. SPDX-License-Identifier: Apache-2.0
"""Compare canonical and Gen2 directories; check both rays in exact arithmetic."""
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(x):
    require(type(x) in (str,int),'not exact')
    return Q(x)


def read(directory, name, width, second):
    raw = (directory/(name+'.json')).read_bytes()
    d = json.loads(raw)
    s = json.loads((directory/(name+'.exact')).read_bytes())
    require(d['format']=='autocert-sdp-1' and d['name']==name and d['objective']==[],name)
    require(d['blocks']==[dict(type='nonneg',size=width)], 'cone')
    require(s['format']=='autocert-sdpsol-1' and s['instance_sha256']==sha256(raw).hexdigest(),'binding')
    require(len(s['y'])==len(d['constraints']), 'ray length')
    out = []
    for c,y in zip(d['constraints'],s['y']):
        a = [Q(0)]*width
        used = set()
        for k,i,j,v in c['entries']:
            require(k==0 and type(i)==int and i==j and 0<=i<width and i not in used,'diagonal')
            used.add(i)
            a[i] = number(v)
        if second:
            a[1:] = reversed(a[1:])  # Gen2 increasing, canonical decreasing, identity first
        out.append((c.get('rel','='),tuple(a),number(c['rhs']),number(y)))
    return out


def contradiction(rows):
    if any(r not in ('=','<=') or (r=='<=' and w<0) for r,a,b,w in rows):
        return False
    return (sum(b*w for r,a,b,w in rows)<0 and
            all(sum(a[i]*w for r,a,b,w in rows)>=0 for i in range(len(rows[0][1]))))


def compare(left,right,n,N,width,count):
    name = f'h5_c{n}d4_N{N}'
    A = read(left,name,width,False)
    B = read(right,name,width,True)
    expected = Counter([((1,)*width,N*N), ((1,)+(0,)*(width-1),N)])
    for rows in (A,B):
        require(len(rows)==count and Counter((a,b) for r,a,b,w in rows if r=='=')==expected,'equations')
        require(contradiction(rows),'invalid ray '+name)
    baseline = Counter(A)
    require(baseline==Counter(B), f'{name}: mismatch {baseline-Counter(B)}')
    r,a,b,w = B[0]
    controls = {key:Counter([row]+B[1:])!=baseline for key,row in {
        'coefficient': (r,(a[0]+1,)+a[1:],b,w), 'rhs': (r,a,b+1,w),
        'weight': (r,a,b,w+Q(1,10**12)), 'relation': ('=',a,b,w)}.items()}
    controls['labels'] = Counter((r, (a[0],)+a[:0:-1], b,w) for r,a,b,w in B)!=baseline
    controls['zeroed'] = not contradiction([(r,a,b,w if r=='=' else 0) for r,a,b,w in B])
    require(all(controls.values()),'missed control')
    return name,dict(types=width, rows=count, identical=True, equations=2, infeasible=True,
                     rhs_dot_ray=str(sum(b*w for r,a,b,w in B)), controls_rejected=controls)


if __name__=='__main__':
    left,right = map(Path,sys.argv[1:])
    print(json.dumps(dict(compare(left,right,*c) for c in [(7,105,6,7),(9,4850,14,14),(10,39668,20,21)])))
