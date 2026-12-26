#!/usr/bin/env python3
# Copyright (c) 2026 Keven Crick. SPDX-License-Identifier: Apache-2.0
"""Independent H5 Cayley export. Arguments: directory of raw proofs, output directory."""
import ast
import json
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import factorial, prod, comb
from pathlib import Path


def shapes(n, minimum=1):
    if not n:
        yield ()
    for k in range(minimum, n+1):
        for rest in shapes(n-k, k):
            yield rest + (k,)


@lru_cache(None)
def coefficient(exponents, cycles):
    # [x^exponents] det(x_i^(l-j)) * product of power sums.
    # Alternation lets us discard ties and sort after each subtraction.
    if not cycles:
        return int(exponents == tuple(reversed(range(len(exponents)))))
    total = 0
    for i, e in enumerate(exponents):
        v = e - cycles[0]
        if v < 0 or v in exponents:
            continue
        j = sum(u > v for u in exponents) - 1
        nxt = exponents[:i] + exponents[i+1:j+1] + (v,) + exponents[j+1:]
        total += (-1)**(j-i) * coefficient(nxt, cycles[1:])
    return total


def character(shape, t):
    return coefficient(tuple(x+len(shape)-1-i for i,x in enumerate(shape)), t)


@lru_cache(None)
def swaps(t):
    # A pair on separate cycles joins them. On a single cycle count
    # ordered start/offset choices, quotienting the two orientations.
    counts = Counter()
    for i,j in combinations(range(len(t)), 2):
        rest = t[:i]+t[i+1:j]+t[j+1:]
        counts[tuple(sorted(rest+(t[i]+t[j],), reverse=True))] += t[i]*t[j]
    for i,k in enumerate(t):
        for a in range(1,k//2+1):
            dest = t[:i]+t[i+1:]+(a,k-a)
            counts[tuple(sorted(dest, reverse=True))] += k//2 if 2*a == k else k
    if sum(counts.values()) != comb(sum(t),2):
        raise ValueError('swap total')
    return counts


@lru_cache(None)
def fixed_ordered(t, rooms):
    # Each labelled cycle goes into one labelled block, intact.
    if not t:
        return int(not any(rooms))
    return sum(fixed_ordered(t[1:], rooms[:i]+(r-t[0],)+rooms[i+1:])
               for i,r in enumerate(rooms) if r >= t[0])


def fixed(t, action):
    if action == ((3,2),(1,1)):
        # The singleton is fixed; the other six points split into two
        # unlabelled triples. Fixing both uses labelled assignments / 2;
        # exchanging requires all remaining cycles even, alternating colors.
        both = fixed_ordered(t,(3,3,1))//2
        exchange = 2**(len(t)-2) if t.count(1)==1 and all(k%2==0 for k in t[:-1]) else 0
        return both + exchange
    if not all(isinstance(k,int) for k in action):
        raise ValueError(action)
    return fixed_ordered(t,action)


def inequality(key, cols, n):
    kind, arg, *extra = key
    if kind == 'chi':
        return [-character(arg,t) for t in cols], 0
    if kind == 'cut':
        a, = extra
        m, *f = [fixed(t,arg) for t in cols]
        return [2*a*m]+[-x for x in f], m*m*a*(a+1)
    b = factorial(n)//prod(k**r*factorial(r) for k,r in Counter(arg).items())
    # Keep the center count symbolic (x_id) on the left in both rows.
    if kind == "cross":
        row = [swaps(t)[arg] for t in cols]
        row[0] -= b
        return row, 0
    if kind == "hole":
        row = [-sum(c*swaps(u)[arg] for u,c in swaps(t).items()) for t in cols]
        row[0] += 2*comb(n,2)*b
        return row, b*(factorial(n)//2)
    raise ValueError(key)


def export(src, dst, n, N):
    size, terms = ast.literal_eval((src/f'proof{n}4').read_text())
    if size != N:
        raise ValueError('wrong target')
    cols = [(1,)*n]+sorted(t for t in shapes(n) if n-len(t)>=4 and (n-len(t))%2==0)
    name = f'h5_c{n}d4_N{N}'
    constraints, weights = [], []

    def add(label, vector, rhs, weight, relation='<='):
        entries = [[0,i,i,str(z)] for i,z in enumerate(vector) if z]
        constraints.append(dict(name=label, entries=entries, rel=relation, rhs=str(rhs)))
        weights.append(str(weight))

    pivot = Fraction(1)
    for key, raw in reversed(terms):
        vector, rhs = inequality(key,cols,n)
        y = Fraction(raw)
        pivot += vector[0]*y
        add(repr(key),vector,rhs,y)
    add('identity',[1],N,-pivot,'=')
    add('mass',[1]*len(cols),N*N,1,'=')
    instance = dict(format='autocert-sdp-1', name=name, comment='columns: '+repr(cols),
                    blocks=[dict(type='nonneg',size=len(cols))], objective=[], constraints=constraints)
    data = (json.dumps(instance,indent=1)+'\n').encode()
    ray = dict(format='autocert-sdpsol-1',instance_sha256=sha256(data).hexdigest(),y=weights)
    (dst/(name+'.json')).write_bytes(data)
    (dst/(name+'.exact')).write_text(json.dumps(ray,indent=1)+'\n')


if __name__ == '__main__':
    source, output = map(Path,sys.argv[1:])
    output.mkdir(parents=True,exist_ok=True)
    for case in [(7,105),(9,4850),(10,39668)]:
        export(source,output,*case)
