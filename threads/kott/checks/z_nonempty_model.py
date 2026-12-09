"""Finite model for kott5 §6.2 / Lemma 6.3(5): Z(E/F)_D is non-empty.

Model: G = Gal(D/F) cyclic of prime order p; M = F_p (+) F_p[G] (+) F_p[G] plays T_{2,E}(A_D);
Gl, L are distinct G-fixed lines (Gl cap L = 0) playing E^glob(E/F)^0_D, E^loc(E/F)^0_D, so
H^2(G,Gl) = H^2(G,L) = F_p and the classes used are NONTRIVIAL in their own coefficients
(asserted), while H^2(G,Gl) -> H^2(G,M) can kill them (norm elements) or not (the F_p summand).
Whether the images agree is decided independently of the beta-solver, by Tate periodicity
([carry*u] <-> u mod N M).
alpha^g in Z^2(G, Gl), alpha^l in Z^2(G, L) are cocycles; the twist (convention twist_beta)
  ^beta alpha (g1,g2) = alpha(g1,g2) + beta(g1g2) - beta(g1) - g1 beta(g2) = alpha - d beta
is transcribed additively. Z = {(alpha^g, alpha^l, beta) : ^beta alpha^l = alpha^g in Z^2(G,M)}.

Tested:
  (P) if the images of [alpha^g], [alpha^l] in H^2(G, M) agree, then for EVERY choice of
      representatives (random coboundary shifts inside Gl, L) some beta in C^1(G, M) exists
      with ^beta alpha^l = alpha^g, and the twist formula is verified pointwise;
  (N) negative control: if the images differ, no beta exists (Z is empty), so the
      equality-of-images input (Lemma 6.3(5)) is what the proof uses.
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(11)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def solve_beta(M, target, p):
    """Find beta in C^1(G,M) with d beta = target (additive), or None."""
    G = M.G
    cols, labels = [], []
    for g in G:
        for j in range(M.d):
            v = tuple(1 if i == j else 0 for i in range(M.d))
            beta = {h: (v if h == g else M.zero) for h in G}
            cols.append(flatten2(M, coboundary1(M, beta))); labels.append((g, j))
    n = len(cols)
    tgt = flatten2(M, target)
    rows = [[cols[c][r] for c in range(n)] + [tgt[r]] for r in range(len(tgt))]
    R, piv = rref_mod_p(rows, p)
    if n in piv:
        return None
    x = [0] * n
    for i, c in enumerate(piv):
        x[c] = R[i][n] % p
    beta = {g: [0] * M.d for g in G}
    for (g, j), val in zip(labels, x):
        beta[g][j] = val
    return {g: tuple(beta[g]) for g in G}

def twist(M, beta, al):
    G = M.G
    return {(g, h): M.sub(M.sub(M.add(al[(g, h)], beta[pmul(g, h)]), beta[g]), M.act(g, beta[h]))
            for g in G for h in G}

def const_cochain(M, f):
    return {(g, h): f(g, h) for g in M.G for h in M.G}

def run(p):
    # G = cyclic of order p as permutations of range(p)
    gen = tuple((i + 1) % p for i in range(p))
    G = gen_group([gen])
    e = identity(G)
    power = {}
    x = e
    for k in range(p):
        power[x] = k; x = pmul(gen, x)
    # M = F_p (+) F_p[G] (+) F_p[G]   (coordinates: 0 | 1..p | p+1..2p)
    d = 1 + 2 * p
    rho = {}
    for g in G:
        Mx = [[0] * d for _ in range(d)]
        Mx[0][0] = 1
        for i in range(p):
            Mx[1 + g[i]][1 + i] = 1
            Mx[1 + p + g[i]][1 + p + i] = 1
        rho[g] = Mx
    M = Module(G, p, d, rho)
    def vec(a, n1, n2):  # a*(1) + n1*N_1 + n2*N_2, N_k = norm element of k-th regular copy
        return tuple([a % p] + [n1 % p] * p + [n2 % p] * p)
    # carry cocycle: generator of H^2(C_p, Z) reduced; c(g^a, g^b) = 1 if a + b >= p
    carry = lambda g, h: 1 if power[g] + power[h] >= p else 0
    def M_sub2(a, b):
        return {k: M.sub(a[k], b[k]) for k in a}
    def shift(al, gens):
        beta = {g: M.zero for g in G}
        for g in G:
            for v in gens:
                c = rng.randrange(p)
                beta[g] = M.add(beta[g], tuple((c * t) % p for t in v))
        return M_sub2(al, coboundary1(M, beta))
    # Tate periodicity for cyclic G: [carry * u] in H^2(G, A) <-> u mod N A  (u in A^G).
    # For A = M: N M = 0 (+) F_p N_1 (+) F_p N_2, so the class of carry*u is the 0-th coordinate of u.
    # For A = trivial line F_p w (w G-fixed): N A = p A = 0, so carry*w is a NONTRIVIAL class.
    def h2_class_in_M(u):
        return u[0] % p
    configs = [
        # (name, Gl generator, L generator, expect same image)
        ("glob=<(1,N1,0)>, loc=<(1,0,N2)>: nontrivial classes, equal nonzero image", vec(1, 1, 0), vec(1, 0, 1), True),
        ("glob=<(0,N1,0)>, loc=<(0,0,N2)>: nontrivial classes, both image 0",         vec(0, 1, 0), vec(0, 0, 1), True),
        ("glob=<(1,N1,0)>, loc=<(0,0,N2)>: images 1 vs 0 (negative control)",        vec(1, 1, 0), vec(0, 0, 1), False),
    ]
    for name, wg, wl, expect in configs:
        Gl_gens, L_gens = [wg], [wl]
        assert all(M.act(g, wg) == wg and M.act(g, wl) == wl for g in G)
        assert not in_span_mod_p([list(wg)], list(wl), p)          # Gl != L, Gl cap L = 0
        found = 0
        for _ in range(15):
            cg = cl = 1 + rng.randrange(p - 1)   # same nonzero scalar on both sides
            u_g = tuple((cg * t) % p for t in wg); u_l = tuple((cl * t) % p for t in wl)
            al_g = {(g, h): tuple((carry(g, h) * t) % p for t in u_g) for g in G for h in G}
            al_l = {(g, h): tuple((carry(g, h) * t) % p for t in u_l) for g in G for h in G}
            # each class is nontrivial in its own (trivial, 1-dim) submodule: not a coboundary there
            check(not is_2coboundary_mod_p(M, al_g, p, sub=Gl_gens), "glob class trivial in Gl")
            check(not is_2coboundary_mod_p(M, al_l, p, sub=L_gens), "loc class trivial in L")
            al_g = shift(al_g, Gl_gens); al_l = shift(al_l, L_gens)
            check(is_2cocycle(M, al_g) and is_2cocycle(M, al_l), "shifted cocycles")
            same = h2_class_in_M(u_g) == h2_class_in_M(u_l)       # independent (Tate) criterion
            check(same == expect, "config expectation")
            beta = solve_beta(M, M_sub2(al_l, al_g), p)
            if same:
                check(beta is not None, "Z empty although images agree")
                if beta is not None:
                    check(twist(M, beta, al_l) == al_g, "^beta alpha^l != alpha^g")
                    check(any(beta[g] != M.zero for g in G), "beta trivial")
                    found += 1
            else:
                check(beta is None, "beta found although images differ")
        print(f"C_{p}: {name}: {'beta found + twist verified' if expect else 'no beta'} ({found if expect else 15}/15)")

for p in (2, 3):
    run(p)
print("ALL CHECKS PASSED" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
