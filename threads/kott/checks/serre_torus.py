"""Check of the Serre-torus formalism of kott5 §2.3 (p.21) / §9.1 (p.99-100) on explicit Galois groups.

X^*(S_E) = {(phi, w) in Z^G x Z : phi(sigma c tau) + phi(sigma tau) = w  for all sigma, tau in G},
G = Gal(F/Q), F = E ∩ C, c = complex conjugation (an involution in G).
Actions: (s.phi)(t) = phi(s^{-1} t) (Galois, left);  X^*([t])phi (x) = phi(x t^{-1}) (right).
Cocharacter mu^can pairs as <mu, (phi,w)> = phi(1);  wt pairs as <wt,(phi,w)> = w.

We verify, by exact rational linear algebra and brute force on small groups:
 (1) the left and right actions preserve X^*(S_E); X^*([t1 t2]) = X^*([t2]) o X^*([t1]);
 (2) wt = ([c tau]mu^can)([tau]mu^can) for every tau, pairing with every chi in X^*;
     sigma mu^can = [sigma^{-1}] mu^can, tested by pairing both sides with every chi, where the
     left side uses the Galois action (sigma^{-1}.chi) and the right side uses the right translation
     by sigma^{-1}; these are separate code paths, and a sign-convention control is reported;
 (3) N = <c1 c2 : c1, c2 conjugate to c> is normal; c is central mod N; the pullback
     X^*(N_{E/E0})(phi0,w) = (phi0 o pr, w) from G/N lands in X^*(S_E), is injective, and its image
     is all of X^*(S_E) (every phi in X^*(S_E) is N-invariant, and the ranks agree);
 (4) maximality: among subgroups H <= G, F^H is CM or totally real iff (Cl(c) inside H) or
     (Cl(c) meets H trivially and some index-2 overgroup H+ of H contains Cl(c));
     in every such case N is contained in H; and E0 = F^N itself satisfies this.
 Note: the integral (Z-lattice) surjectivity is argued in the card's Proof; the check is rational.
"""
import os, sys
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
        pr_ = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if pr_ is None:
            continue
        A[r], A[pr_] = A[pr_], A[r]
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

def rank_Q(vecs, ncols):
    return ncols - len(kernel_Q(vecs, ncols)) if vecs else 0

def X_star(Gl, mul, c):
    """Basis of X^*(S) for an abstract finite group Gl (list), product mul, conjugation element c."""
    n = len(Gl); idx = {g: i for i, g in enumerate(Gl)}
    rows = []
    for s in Gl:
        for t in Gl:
            r = [0] * (n + 1)
            r[idx[mul(mul(s, c), t)]] += 1
            r[idx[mul(s, t)]] += 1
            r[n] -= 1
            rows.append(r)
    return kernel_Q(rows, n + 1), idx

def in_X(Gl, mul, c, idx, v):
    n = len(Gl)
    return all(v[idx[mul(mul(s, c), t)]] + v[idx[mul(s, t)]] == v[n] for s in Gl for t in Gl)

def subgroups(G):
    subs = {tuple(gen_group([g])) for g in G} | {tuple(gen_group([a, b])) for a in G for b in G}
    subs.add(tuple(gen_group([identity(G)])))
    return [set(S) for S in subs]

def run(name, G, c, expected_rank):
    n = len(G); e = identity(G)
    idx = {g: i for i, g in enumerate(G)}
    B, _ = X_star(G, pmul, c)
    rk = len(B)
    check(rk == expected_rank, f"{name}: rank X^*(S_E) = {rk}, expected {expected_rank}")
    check(all(in_X(G, pmul, c, idx, v) for v in B), f"{name}: basis lies in X^*(S_E)")

    def act_left(s, v):      # s . phi, (s.phi)(t) = phi(s^{-1} t)
        return [v[idx[pmul(pinv(s), t)]] for t in G] + [v[n]]
    def act_right(t, v):     # X^*([t]) phi, (x) -> phi(x t^{-1})
        return [v[idx[pmul(x, pinv(t))]] for x in G] + [v[n]]
    def pair_mu(v):          # <mu^can, (phi,w)> = phi(1)
        return v[idx[e]]

    # (1)
    for v in B:
        for s in G:
            check(in_X(G, pmul, c, idx, act_left(s, v)), f"{name}: left Galois action preserves X^*")
            check(in_X(G, pmul, c, idx, act_right(s, v)), f"{name}: [t] action preserves X^*")
        for t1 in G:
            for t2 in G:
                check(act_right(pmul(t1, t2), v) == act_right(t2, act_right(t1, v)),
                      f"{name}: X^*([t1 t2]) = X^*([t2]) o X^*([t1])")

    # (2)
    for v in B:
        for t in G:
            # <[c tau]mu + [tau]mu, chi> must equal w
            lhs = pair_mu(act_right(pmul(c, t), v)) + pair_mu(act_right(t, v))
            check(lhs == v[n], f"{name}: <wt,chi> = <([c tau]mu)([tau]mu), chi>")
        for s in G:
            # <sigma mu, chi> = <mu, sigma^{-1} . chi>  (Galois action, integer values)
            lhs = pair_mu(act_left(pinv(s), v))
            # <[sigma^{-1}] mu, chi> = <mu, X^*([sigma^{-1}]) chi>
            rhs = pair_mu(act_right(pinv(s), v))
            check(lhs == rhs, f"{name}: sigma mu^can = [sigma^{-1}] mu^can")
    # sign-convention control (informational): [sigma] mu differs from sigma mu for some sigma
    ctrl = any(pair_mu(act_right(s, v)) != pair_mu(act_left(pinv(s), v)) for v in B for s in G)

    # (3) norm map
    conjs = {pmul(pmul(g, c), pinv(g)) for g in G}
    Ngens = sorted({pmul(c1, c2) for c1 in conjs for c2 in conjs})
    N = gen_group(Ngens)
    Nset = set(N)
    check(all(pmul(pmul(g, x), pinv(g)) in Nset for g in G for x in N), f"{name}: N is normal")
    cN = {pmul(c, m) for m in N}
    check(all(pmul(pmul(g, c), pinv(g)) in cN for g in G), f"{name}: c central mod N")
    check(all(pmul(c1, c2) in Nset for c1 in conjs for c2 in conjs), f"{name}: products of conjugates lie in N")
    cosets = sorted({frozenset(pmul(g, m) for m in N) for g in G}, key=min)
    pr = {}
    for i, C in enumerate(cosets):
        for g in C:
            pr[g] = i
    m = len(cosets)
    rep = [min(C) for C in cosets]
    mulbar = lambda i, j: pr[pmul(rep[i], rep[j])]
    B0, _ = X_star(list(range(m)), mulbar, pr[c])
    check(len(B0) == rk, f"{name}: rank X^*(S_E0) = rank X^*(S_E)")
    # the pullback phi0 o pr (with the same w) lands in X^*(S_E)
    Pulled = [[v0[pr[g]] for g in G] + [v0[m]] for v0 in B0]
    check(all(in_X(G, pmul, c, idx, pv) for pv in Pulled), f"{name}: pullback lands in X^*(S_E)")
    check(rank_Q(Pulled, n + 1) == len(B0), f"{name}: pullback injective")
    check(rank_Q(Pulled, n + 1) == rk, f"{name}: pullback surjective onto X^*(S_E) (rationally)")
    check(all(v[idx[pmul(nn, t)]] == v[idx[t]] for v in B for nn in N for t in G),
          f"{name}: every phi in X^*(S_E) is N-invariant")

    # (4) maximality of E0 = F^N among CM / totally real subfields
    def is_TR(H):
        return all(x in H for x in conjs)
    def is_CM(H):
        if any(x in H for x in conjs):
            return False
        return any(len(Hp) == 2 * len(H) and H <= Hp and all(x in Hp for x in conjs)
                   for Hp in subgroups(G))
    n_cm_tr = 0
    for H in subgroups(G):
        if is_TR(H) or is_CM(H):
            n_cm_tr += 1
            check(Nset <= H, f"{name}: CM/TR subfield F^H with H={len(H)} does not contain N")
    check(is_TR(Nset) or is_CM(Nset), f"{name}: E0 = F^N is CM or totally real")
    print(f"{name}: |G|={n} rank X^*(S_E)={rk} |G/N|={m} c central mod N=True, "
          f"CM/TR subgroups={n_cm_tr}, E0 CM-or-TR={is_TR(Nset) or is_CM(Nset)}, "
          f"sign-control discriminates={ctrl}")

C2 = gen_group([(1, 0)])
run("imag. quadratic", C2, (1, 0), 2)
S3 = gen_group([(1, 0, 2), (1, 2, 0)])
run("Q(2^(1/3), zeta3): S3, c transposition (E0 = Q(sqrt-3))", S3, (1, 0, 2), 2)
C4 = gen_group([(1, 2, 3, 0)])
run("cyclic quartic CM: C4, c = r^2", C4, (2, 3, 0, 1), 3)
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
run("Q(2^(1/4), i): D4, c reflection (E0 = Q(i,sqrt2))", D4, (0, 3, 2, 1), 3)
run("D4 CM octic: c = r^2 central", D4, (2, 3, 0, 1), 5)
run("totally real: c = 1", S3, identity(S3), 1)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
