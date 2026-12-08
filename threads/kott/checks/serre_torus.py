"""Check of the Serre-torus formalism of kott5 §2.3 (p.21) / §9.1 (p.99-100) on explicit Galois groups.

X^*(S_E) = {(phi, w) in Z^G x Z : phi(sigma c tau) + phi(sigma tau) = w  for all sigma, tau in G},
G = Gal(E/Q) (E in C), c = complex conjugation.  We verify:
 (1) the left action sigma(phi,w) = (tau -> phi(sigma^{-1} tau), w) and X^*([tau])(phi,w) = (tau' -> phi(tau' tau^{-1}), w)
     preserve X^*(S_E), and [tau1 tau2] = [tau1][tau2] (X^* contravariant);
 (2) wt = ([c tau] mu^can)([tau] mu^can) for every tau, i.e. phi(tau^{-1} c) + phi(tau^{-1}) = w on X^*;
 (3) sigma mu^can = [sigma^{-1}] o mu^can, computed from both action formulas on lattice + generic vectors;
 (4b) N normal; integral lattice map X^*(N)(phi0,w)=(phi0 o pr,w) is a bijection; E^H CM/TR iff N <= H;
 (4) N_{E/E0} : S_E -> S_{E0} is an isomorphism, where E0 = fixed field of N = <c c' : c' ~ c>
     (maximal CM-or-totally-real subfield): every phi in X^*(S_E) is N-invariant and the ranks agree;
 (5) rank X^*(S_E) = [E0:Q]/2 + 1 for E0 CM, 1 if E0 totally real (c trivial on E0).
These are exact rational linear-algebra computations.
"""
import os, sys, math, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def kernel_Q(rows, ncols):
    A = [[Fraction(x) for x in r] for r in rows]
    piv = []; r = 0
    for col in range(ncols):
        pr = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 / A[r][col]
        A[r] = [x * inv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(col); r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncols; v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        basis.append(v)
    return basis

def X_star(G, c):
    n = len(G); idx = {g: i for i, g in enumerate(G)}
    rows = []
    for s in G:
        for t in G:
            r = [0] * (n + 1)
            r[idx[pmul(pmul(s, c), t)]] += 1
            r[idx[pmul(s, t)]] += 1
            r[n] -= 1
            rows.append(r)
    return kernel_Q(rows, n + 1), idx

def in_X(G, c, idx, v):
    n = len(G)
    return all(v[idx[pmul(pmul(s, c), t)]] + v[idx[pmul(s, t)]] == v[n] for s in G for t in G)

def run(name, G, c, expected_rank):
    n = len(G)
    B, idx = X_star(G, c)
    rk = len(B)
    check(rk == expected_rank, f"{name}: rank X^*(S_E) = {rk}, expected {expected_rank}")
    for v in B:
        for s in G:
            left = [v[idx[pmul(pinv(s), t)]] for t in G] + [v[n]]
            check(in_X(G, c, idx, left), f"{name}: left Galois action preserves X^*")
            right = [v[idx[pmul(t, pinv(s))]] for t in G] + [v[n]]
            check(in_X(G, c, idx, right), f"{name}: [tau] action preserves X^*")
        for t in G:
            check(v[idx[pmul(pinv(t), c)]] + v[idx[pinv(t)]] == v[n], f"{name}: wt = ([c tau]mu)([tau]mu)")
    # (3) sigma mu^can = [sigma^{-1}] o mu^can, tested via the actual action formulas on a GENERIC
    # function (distinct values) and on lattice vectors, so a wrong formula (e.g. phi(sigma^{-1})) would fail.
    #   <sigma mu, chi> = <mu, sigma^{-1} chi> = (sigma^{-1} chi)(1),  sigma chi = (t -> phi(sigma^{-1} t))
    #   <[t] o mu, chi> = <mu, X^*([t]) chi> = (X^*([t]) chi)(1),       X^*([t]) chi = (t' -> phi(t' t^{-1}))
    e = idx[identity(G)]
    gen = [Fraction(i * i + 3 * i + 1) for i in range(n)] + [Fraction(0)]
    def left_act(s, u):
        return [u[idx[pmul(pinv(s), t)]] for t in G] + [u[n]]
    def bracket(t, u):
        return [u[idx[pmul(x, pinv(t))]] for x in G] + [u[n]]
    for u in B + [gen]:
        for s in G:
            lhs = left_act(pinv(s), u)[e]
            rhs = bracket(pinv(s), u)[e]
            check(lhs == rhs == u[idx[s]], f"{name}: sigma mu^can = [sigma^{{-1}}] mu^can")
            # wt identity via the bracket formula, with wt paired as (phi,w) -> w
            if u is not gen:
                check(bracket(pmul(c, s), u)[e] + bracket(s, u)[e] == u[n], f"{name}: wt via [c tau],[tau]")
    # sanity: the generic function distinguishes sigma from sigma^{-1} when G has an element of order > 2
    if any(pinv(s) != s for s in G):
        check(any(gen[idx[s]] != gen[idx[pinv(s)]] for s in G), f"{name}: generic test function is discriminating")
    # [t1 t2] = [t1][t2] on a generic function
    phi = list(range(1, n + 1))
    for t1 in G:
        for t2 in G:
            a = [phi[idx[pmul(x, pinv(pmul(t1, t2)))]] for x in G]
            step1 = [phi[idx[pmul(x, pinv(t1))]] for x in G]
            b = [step1[idx[pmul(x, pinv(t2))]] for x in G]
            check(a == b, f"{name}: X^*([t1 t2]) = X^*([t2]) o X^*([t1])")
    # (4) E0
    conjs = {pmul(pmul(g, c), pinv(g)) for g in G}
    Ngens = sorted({pmul(c, cc) for cc in conjs})
    N = gen_group(Ngens) if Ngens else [identity(G)]
    Ninv = all(v[idx[pmul(m, t)]] == v[idx[t]] for v in B for m in N for t in G)
    check(Ninv, f"{name}: every phi in X^*(S_E) factors through G/N (N_E/E0 surjective on X^*)")
    # rank of X^*(S_E0) computed on the quotient group G/N acting on itself
    cos = sorted({frozenset(pmul(g, m) for m in N) for g in G}, key=min)
    cidx = {x: i for i, x in enumerate(cos)}
    Q = [tuple(cidx[frozenset(pmul(g, x) for x in cc)] for cc in cos) for g in G]
    Qg = sorted(set(Q))
    cq = Q[G.index(c)]
    B0, _ = X_star(Qg, cq)
    check(len(B0) == rk, f"{name}: rank X^*(S_E0) = rank X^*(S_E)")
    # N normal in G
    Nset = set(N)
    check(all(pmul(pmul(g, m), pinv(g)) in Nset for g in G for m in N), f"{name}: N normal")
    # integral lattice map of the norm: X^*(N)(phi0,w) = (phi0 o pr, w).  Both directions are integer
    # coordinate maps (pullback; descent = restriction to coset representatives); check they land in the
    # right lattices and are mutually inverse, so X^*(N_{E/E0}) is a Z-lattice isomorphism.
    _, idx0 = X_star(Qg, cq)
    pr = {g: Q[G.index(g)] for g in G}
    def pull(v0):
        return [v0[idx0[pr[g]]] for g in G] + [v0[len(Qg)]]
    def descend(v):
        out = [None] * len(Qg) + [v[n]]
        for g in G:
            out[idx0[pr[g]]] = v[idx[g]]
        return out
    for v0 in B0:
        pv = pull(v0)
        check(in_X(G, c, idx, pv), f"{name}: pullback of X^*(S_E0) lands in X^*(S_E)")
        check(descend(pv) == v0, f"{name}: descend o pull = id")
    for v in B:
        d = descend(v)
        check(in_X(Qg, cq, idx0, d), f"{name}: descent of X^*(S_E) lands in X^*(S_E0)")
        check(pull(d) == v, f"{name}: pull o descend = id")
    # integral vectors: clear denominators of a basis vector and check integrality is preserved both ways
    for v in B:
        den = 1
        for x in v:
            den = den * x.denominator // math.gcd(den, x.denominator)
        vi = [x * den for x in v]
        d = descend(vi)
        check(all(x.denominator == 1 for x in d) and pull(d) == vi, f"{name}: integral lattice map")
    # maximality: a subgroup H gives a CM/TR field E^H iff c' c in H for all conjugates c' (=> N <= H);
    # brute-force over all subgroups that the CM/TR criterion (cg)|_K = (gc)|_K and c normalizes H forces N <= H
    for H in all_subgroups(G):
        Hs = set(H)
        cosH = lambda g: frozenset(pmul(g, h) for h in H)
        crit = all(cosH(pmul(c, g)) == cosH(pmul(g, c)) for g in G) and all(pmul(pmul(c, h), pinv(c)) in Hs for h in H)
        check(crit == Nset.issubset(Hs), f"{name}: E^H CM/TR iff N <= H")
    print(f"{name}: |G|={n} rank X^*(S_E)={rk} [E0:Q]={len(Qg)} c central mod N: {all(pmul(cq, q) == pmul(q, cq) for q in Qg)} N_E/E0 iso: {Ninv and len(B0) == rk}")

def all_subgroups(G):
    subs = set()
    for a in G:
        for b in G:
            subs.add(frozenset(gen_group([a, b])))
    return [sorted(H) for H in subs]

C2 = gen_group([(1, 0)])
run("imag. quadratic", C2, (1, 0), 2)
S3 = gen_group([(1, 0, 2), (1, 2, 0)])
run("Q(2^(1/3), zeta3): S3, c transposition (E0 = Q(sqrt-3))", S3, (1, 0, 2), 2)
C4 = gen_group([(1, 2, 3, 0)])
run("cyclic quartic CM: C4, c = r^2", C4, (2, 3, 0, 1), 3)
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
run("Q(2^(1/4), i): D4, c reflection (E0 = Q(zeta8), CM quartic)", D4, (0, 3, 2, 1), 3)
run("D4 CM octic: c = r^2 central", D4, (2, 3, 0, 1), 5)
run("totally real: c = 1", S3, identity(S3), 1)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
