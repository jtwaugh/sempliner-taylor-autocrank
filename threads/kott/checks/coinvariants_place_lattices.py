"""Falsification check for kott5 Lemma 6.2 (p.50) on finite 'place-set' models.

Model: Gamma = Gal(D/F), H = Gal(D/E) normal, a finite list of places v of F each with a chosen
decomposition group D_v <= Gamma. Places of D over v <-> Gamma/D_v (left cosets), places of E over v
<-> H \\ Gamma / D_v. Gal(D_u/E_w) = H cap g D_v g^{-1} for u = g u_v.
Compute with integer Smith normal form:
  (Z[V_D])_H              -- should be free of rank |V_E|           (first assertion)
  (Z[V_D]_0)_H            -- paper: = Z[V_E]_0 (free, rank |V_E|-1)  (second assertion)
and compare the torsion of (Z[V_D]_0)_H with the obstruction predicted by the proof:
  coker( (+)_u (H cap D_u)^ab -> H^ab ) =: K.
For the real V_D (Chebotarev: every cyclic subgroup is a decomposition group) the obstruction
vanishes; finite place sets missing decomposition groups must show nonzero torsion. A = Z throughout.
Extension to A = Z/m (m = 2, 3, 4): right-exactness gives coker(f tensor A) = coker(f) tensor A, so the
kernel of (Z[V_D]_0 tensor Z/m)_H -> Z[V_E]_0 tensor Z/m has order prod gcd(t_i, m) over the torsion
invariants t_i. The expected value gcd(|K|, m) holds for the test cases, where K is cyclic (checked by
hand: K = Z/3, Z/2, Z/4 in the negative cases, trivial in the positive cases).
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def subgroup(G, gens):
    e = identity(G)
    return gen_group(list(gens)) if gens else [e]

def places(Gam, H, decomp):
    VD = []  # (v index, coset frozenset)
    for vi, Dv in enumerate(decomp):
        cos = sorted({frozenset(pmul(g, d) for d in Dv) for g in Gam}, key=min)
        VD += [(vi, c) for c in cos]
    idx = {u: i for i, u in enumerate(VD)}
    def act(h, u):
        vi, c = u
        return (vi, frozenset(pmul(h, x) for x in c))
    # H-orbits = places of E
    seen, orbits = set(), []
    for u in VD:
        if u in seen:
            continue
        orb = {act(h, u) for h in H}
        seen |= orb; orbits.append(orb)
    return VD, idx, act, orbits

def coinvariants(VD, idx, act, H, degree_zero):
    N = len(VD)
    rels = []
    for h in H:
        for u in VD:
            v = [0] * N
            v[idx[act(h, u)]] += 1
            v[idx[u]] -= 1
            if degree_zero:
                # h f_i - f_i with f_i = e_i - e_0 ; h e_0 - e_0 contributes too.
                pass
            rels.append(v)
    if not degree_zero:
        return abelian_invariants(N, [r for r in rels if any(r)])
    # basis f_i = e_i - e_0 (i >= 1); relations h.f_i - f_i
    rels0 = []
    u0 = VD[0]
    for h in H:
        for i in range(1, N):
            x = [0] * N
            x[idx[act(h, VD[i])]] += 1; x[idx[act(h, u0)]] -= 1
            x[i] -= 1; x[0] += 1
            assert sum(x) == 0
            row = x[1:]
            if any(row):
                rels0.append(row)
    return abelian_invariants(N - 1, rels0)

def predicted_obstruction(Gam, H, decomp):
    comm = [pmul(pmul(a, b), pmul(pinv(a), pinv(b))) for a in H for b in H]
    gens = set(comm)
    for Dv in decomp:
        for g in Gam:
            conj = {pmul(pmul(g, d), pinv(g)) for d in Dv}
            gens |= (conj & set(H))
    S = subgroup(Gam, sorted(gens))
    return len(H) // len(S)

def run(name, Gam, H, decomp, expect_iso):
    VD, idx, act, orbits = places(Gam, H, decomp)
    r1, t1 = coinvariants(VD, idx, act, H, False)
    r0, t0 = coinvariants(VD, idx, act, H, True)
    nE = len(orbits)
    check(r1 == nE and t1 == [], f"{name}: (Z[V_D])_H = Z[V_E]  (got rank {r1}, torsion {t1}, |V_E|={nE})")
    tors = 1
    for x in t0:
        tors *= x
    pred = predicted_obstruction(Gam, H, decomp)
    check(r0 == nE - 1, f"{name}: rank (Z[V_D]_0)_H = |V_E|-1")
    check(tors == pred, f"{name}: torsion {t0} matches predicted coker order {pred}")
    iso = (t0 == [])
    check(iso == expect_iso, f"{name}: iso={iso}, expected {expect_iso}")
    for m in (2, 3, 4):
        km = 1
        for x in t0:
            km *= math.gcd(x, m)
        check(km == math.gcd(pred, m), f"{name}: kernel tensor Z/{m} has order {km}, expected gcd(|K|,{m})={math.gcd(pred, m)}")
    print(f"{name}: |V_D|={len(VD)} |V_E|={nE}  (Z[V_D]_0)_H = Z^{r0} + torsion {t0}  predicted |coker|={pred}  iso={iso}")

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
e3 = identity(S3)
A3 = subgroup(S3, [(1, 2, 0)])
T01 = subgroup(S3, [(1, 0, 2)])
# all cyclic subgroups of S3 (Chebotarev shadow)
cyc = lambda G: sorted({tuple(sorted(subgroup(G, [g]))) for g in G})
allcyc_S3 = [list(c) for c in cyc(S3)]
run("S3, H=A3, all cyclic decomposition groups", S3, A3, allcyc_S3 + [S3], True)
run("S3, H=A3, only split + transposition places", S3, A3, [[e3], T01, [e3]], False)
run("S3, H=S3 (E=F), all cyclic", S3, S3, allcyc_S3, True)
run("S3, H=S3, only A3-type places", S3, S3, [A3, [e3]], False)
V4 = gen_group([(1, 0, 2, 3), (0, 1, 3, 2)])
allcyc_V4 = [list(c) for c in cyc(V4)]
run("V4, H=V4, all cyclic (non-cyclic H generated by cyclic decomposition groups)", V4, V4, allcyc_V4, True)
run("V4, H=V4, one Z/2 only", V4, V4, [allcyc_V4[1], [identity(V4)]], False)
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
R4 = subgroup(D4, [(1, 2, 3, 0)])
run("D4, H=C4, all cyclic", D4, R4, [list(c) for c in cyc(D4)], True)
run("D4, H=C4, reflections + split only", D4, R4, [subgroup(D4, [(0, 3, 2, 1)]), subgroup(D4, [(1, 0, 3, 2)]), [identity(D4)]], False)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
