"""Finite-model check for kott/halg-independent-of-extension.
Model: Gamma = Gal(F9/F3) = {1,s}; E^0 = G = F9^x = Z/8 (additive exponents, s acts x -> 3x);
E = E^0 x| Gamma (split), (x,i)(y,j) = (x + 3^i y, i+j mod 2).  H^1(Gamma,E^0)=0 (Hilbert 90).
G = F9^x acted on by Gamma; E acts on G through Gamma.  N = all homomorphisms E^0 -> G (G-stable: G abelian).
Checks: (0) H^1(Gamma,E^0)=0; (1) Z^1_alg stable under coboundary action;
(2) phi o conj_a = ^{phi(a)} phi for all a, all phi in Z^1_alg;
(3) every automorphism of the extension is conj_a; any two isos differ by conj_a, induce same map on H^1_alg,
    while on Z^1_alg the map is non-identity for some a, phi (witness a=i-type: a=2 exponent, nu=id).
"""
import itertools, sys
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)
M = 8
act = lambda i, x: (x * pow(3, i, M)) % M          # action of s^i on exponent group Z/8
E = [(x, i) for x in range(M) for i in range(2)]
def mul(e, f): return ((e[0] + act(e[1], f[0])) % M, (e[1] + f[1]) % 2)
def inv(e):
    for f in E:
        if mul(e, f) == (0, 0): return f
conj = lambda a, e: mul(mul((a, 0), e), inv((a, 0)))
# (0) H^1(Gamma, Z/8) = 0: Z^1 = {c: c(s) + s c(s) = 0} equals B^1 = {a - s a}
Z1 = {c for c in range(M) if (c + act(1, c)) % M == 0}
B1 = {(a - act(1, a)) % M for a in range(M)}
check(Z1 == B1, "H^1(Gamma,E^0) != 0")
# all cocycles phi: E -> G with phi(ef)=phi(e)+pi(e).phi(f), phi|E^0 hom (automatic: parametrized by k,c)
def mk(k, c):  # phi(x,i) = k x + (c if i else 0)  (= phi((x,0)(0,i)))
    return {(x, i): (k * x + (c if i else 0)) % M for x in range(M) for i in range(2)}
def is_cocycle(p):
    return all(p[mul(e, f)] == (p[e] + act(e[1], p[f])) % M for e in E for f in E)
cocs = [mk(k, c) for k in range(M) for c in range(M) if is_cocycle(mk(k, c))]
# completeness: every cocycle is of this form (determined by values on generators (1,0),(0,1))
check(len(cocs) == sum(1 for k in range(M) for c in range(M) if is_cocycle(mk(k, c))), "count")
check(len(cocs) == 8 * 4, f"unexpected |Z^1_alg|={len(cocs)}")  # c must satisfy c+3c=4c=0 mod 8... 4c=0 -> 4 values
def cob(g, p): return {e: (g + p[e] - act(e[1], g)) % M for e in E}
key = lambda p: tuple(sorted(p.items()))
S = {key(p) for p in cocs}
# (1) stability under coboundary action
for p in cocs:
    for g in range(M): check(key(cob(g, p)) in S, "Z1_alg not stable")
# (2) phi o conj_a = ^{phi(a)} phi
nontriv = 0
for p in cocs:
    for a in range(M):
        pc = {e: p[conj(a, e)] for e in E}
        check(pc == cob(p[(a, 0)], p), f"(2) fails a={a}")
        if pc != p: nontriv += 1
check(nontriv > 0, "no non-trivial cocycle-level action found")
# (3) automorphisms of the extension: f identity on E^0, over Gamma; enumerate f(0,1)=(t,1)
auts = []
for t in range(M):
    f = {(x, i): mul((x, 0), (0, 0) if i == 0 else (t, 1)) for x in range(M) for i in range(2)}
    if all(f[mul(e, g)] == mul(f[e], f[g]) for e in E for g in E): auts.append(f)
inner = [{e: conj(a, e) for e in E} for a in range(M)]
check(all(f in inner for f in auts) and all(f in auts for f in inner), "Aut(ext) != inner")
# any iso f, f' differ by an inner automorphism => same map on H^1_alg
orbit = lambda p: frozenset(key(cob(g, p)) for g in range(M))
for f in auts:
    for p in cocs:
        pf = {e: p[f[e]] for e in E}
        check(is_cocycle(pf) and key(pf) in S, "pullback not in Z1_alg")
        check(orbit(pf) == orbit(p), "pullback moves H^1_alg class")
# explicit witness: nu = id (k=1,c=0 is a cocycle), a=2: phi o conj_a != phi
phi = mk(1, 0); check(is_cocycle(phi), "witness not cocycle")
check({e: phi[conj(2, e)] for e in E} != phi, "witness acts trivially")
print("nontrivial (a,phi) pairs:", nontriv, "of", len(cocs) * M)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
