#!/usr/bin/env python3
# Copyright (c) 2026 Keven Crick. SPDX-License-Identifier: Apache-2.0
"""Export the 3 Cayley distance-4 refutations of re1847/h5 (proof74, proof94, proof104) as autocert-sdp-1
instances with an exact infeasibility ray, using the rows of the authors' verify.py (its functions executed
verbatim; the row construction below copies its check() line by line).

Instance: one nonnegative block over the identity and the relative types t with n - len(t) >= 4 and even
(the authors' parity reduction), identity first, then verify.py's partition order; rows r.x <= rhs
(characters and cross: rhs 0; cuts: m^2 r(r+1); holes: b_q n!/2); sum x = N^2; x_id = N. No objective.
Ray: the authors' weights, 1 on the sum row, -V_id on the x_id row, so that sum_c y_c A_c = V - V_id e_id >= 0
on the block and b'y = N^2 + cost - N V_id < 0, verify.py's conclusion moved to one side.
usage: export_h5.py H5_DIR OUT_DIR"""
import ast
import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
code = (src / "verify.py").read_text()
G = {}
exec(compile(code.split("\ndef reject(fn):")[0], str(src / "verify.py"), "exec"), G)  # functions only
CASES = [(7, 104), (9, 4849), (10, 39667)]
out.mkdir(parents=True, exist_ok=True)
for n, U in CASES:
    N, Y = ast.literal_eval((src / f"proof{n}4").read_text())
    assert N == U + 1
    P = list(G["partitions"](n))
    T = G["table"](P)
    F = math.factorial(n)
    h = math.comb(n, 2)
    S = {t: G["step"](t) for t in P}
    ident = len(P) - 1
    assert P[ident] == (1,) * n
    allowed = [ident] + [i for i, t in enumerate(P) if i != ident and n - len(t) >= 4 and (n - len(t)) % 2 == 0]
    pos = {i: k for k, i in enumerate(allowed)}
    cons, ray, V, cost = [], [], [Fraction(1)] * len(P), Fraction(0)
    for k, y in Y:  # verify.py check(), with the right-hand side of each row recorded
        y = Fraction(y)
        assert y >= 0
        kind, q = k[:2]
        rhs = Fraction(0)
        if kind == "chi":
            a = [-x for x in T[q]]
        elif kind == "cut":
            r = k[2]
            assert type(r) == int
            a = [-x for x in G["character"](q, P)]
            m = -a[-1]
            a[-1] = 2 * r * m
            rhs = m * m * r * (r + 1)
        else:
            b = F // G["central"](q)
            if kind == "cross":
                a = [S[t][q] for t in P]
                a[-1] -= b
            else:
                assert kind == "hole"
                a = [-sum(v * S[u][q] for u, v in S[t].items()) for t in P]
                a[-1] += 2 * h * b
                rhs = Fraction(b * (F // 2))
        cost += y * rhs
        V = [v + y * x for v, x in zip(V, a)]
        cons.append({"name": "_".join(str(z) for z in (kind, q, *k[2:])).replace(" ", ""),
                     "entries": [[0, pos[i], pos[i], str(Fraction(a[i]))] for i in allowed if a[i]], "rel": "<=", "rhs": str(rhs)})
        ray.append(y)
    cons.append({"name": "eq_sum", "entries": [[0, pos[i], pos[i], "1"] for i in allowed], "rel": "=", "rhs": str(N * N)})
    ray.append(Fraction(1))
    cons.append({"name": "eq_id", "entries": [[0, 0, 0, "1"]], "rel": "=", "rhs": str(N)})
    ray.append(-V[ident])
    assert all(V[i] >= 0 for i in allowed[1:]) and N * V[ident] - cost > N * N  # verify.py's conclusion
    name = f"h5_c{n}d4_N{N}"
    inst = {"format": "autocert-sdp-1", "name": name,
            "comment": f"Cayley permutation code n={n}, minimum transposition distance 4, size N={N}: ordered pair counts by relative "
                       f"cycle type after the parity reduction, rows of re1847/h5/verify.py; infeasible, so A_C({n},4) <= {U}",
            "blocks": [{"type": "nonneg", "size": len(allowed)}], "objective": [], "constraints": cons}
    f = out / f"{name}.json"
    f.write_text(json.dumps(inst, indent=1) + "\n")
    (out / f"{name}.exact").write_text(json.dumps({"format": "autocert-sdpsol-1", "instance_sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                                                   "y": [str(v) for v in ray]}) + "\n")
    print(name, "types", len(allowed), "rows", len(cons), "b.y", float(sum(v * Fraction(c["rhs"]) for v, c in zip(ray, cons))), flush=True)
