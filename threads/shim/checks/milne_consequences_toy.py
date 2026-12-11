"""Toy checks for shim/milne-consequences-deduction.

Part A (finite model of the Sh(g,f) formalism).  A "datum" is a finite group A
(standing in for G(A^infty)), a subgroup Gam (standing in for G(Q)) and a finite
set Y with a Gam-action.  Sh_U = Gam \\ (A/U x Y).  Sh(g,f)[(a,y)] =
[(f(a) g^{-1}, f(y))].  We check
  (i)   Sh(g1,f1) o Sh(g2,f2) = Sh(g1 f1(g2), f1 f2)                 (p.38 (1));
  (ii)  the uniqueness lemma: if the Hecke orbit of the base point is everything,
        a map with prescribed base point and prescribed Hecke twist is unique;
        if it is not, uniqueness fails (so density is really used);
  (iii) the (1)-type deduction: for an automorphism c of the target datum,
        Psi = Sh(1,conj_c) o Phi has Hecke twist conj_c o beta, and it equals the
        unique map with that twist and base point (1,y0) IFF conj_c fixes the base
        point class.  When c does not fix it, the formula fails: this is the
        falsification of the base-point step.

  (iv)  item 2 (functoriality) for f = conj_c: Phi o Sh(g,f) = Sh(beta g, f') o Phi,
        equal to the unique normalized map with twist beta o f;
  (v)   item 3 (cocycle rule) for two successive transports.

Part B (torus geometry).  T = Res_{K/Q} G_m in GL_3, K = Q(2^{1/3}) (defined over Q),
mu a cocharacter of T_C, tau = complex conjugation.  Check that tau(mu) is again a
cocharacter of T (weight moved to the conjugate root), so it commutes with T(Q) and
T(C), hence with (ad mu~)(gamma) in the image of T(E).  Falsification: for a torus
conjugated by a non-real g, tau(mu') no longer commutes with that torus.
"""
import itertools
import random

import numpy as np

random.seed(1)

# ---------------------------------------------------------------- Part A
# A = S_4 as permutation tuples.
N = 4
A = list(itertools.permutations(range(N)))


def mul(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(N))


def inv(p):
    r = [0] * N
    for i, pi in enumerate(p):
        r[pi] = i
    return tuple(r)


E = tuple(range(N))


def conj(c, g):
    return mul(mul(c, g), inv(c))


def gen_subgroup(gens):
    S = {E}
    frontier = [E]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = mul(x, g)
            if y not in S:
                S.add(y)
                frontier.append(y)
    return frozenset(S)


# U = Klein four group V4 (normal in S4), so Hecke operators preserve level.
V4 = gen_subgroup([(1, 0, 3, 2), (2, 3, 0, 1)])


class Datum:
    def __init__(self, gam, Y, act):
        self.gam, self.Y, self.act = gam, Y, act  # act(gamma, y)

    def points(self, U):
        """Orbit representatives: canonical form of [(aU, y)]."""
        pts = {}
        for a in A:
            for y in self.Y:
                pts[self.canon(a, y, U)] = None
        return list(pts)

    def canon(self, a, y, U):
        best = None
        for gm in self.gam:
            for u in U:
                key = (mul(mul(gm, a), u), self.act(gm, y))
                if best is None or key < best:
                    best = key
        return best


def Sh(src, tgt, g, f_grp, f_Y, U_src, U_tgt):
    """Return dict point->point for Sh(g,f): Sh(src)_U_src -> Sh(tgt)_U_tgt."""
    for u in U_src:
        assert mul(mul(g, f_grp(u)), inv(g)) in U_tgt
    out = {}
    for (a, y) in src.points(U_src):
        out[(a, y)] = tgt.canon(mul(f_grp(a), inv(g)), f_Y(y), U_tgt)
    return out


def compose(m1, m2):  # m1 o m2
    return {k: m1[v] for k, v in m2.items()}


ident = lambda x: x

# Source datum: Gam = A3 (even perms fixing 3), Y = {0,1,2} with Gam acting by
# permutation (transitive).
A3 = gen_subgroup([(1, 2, 0, 3)])
src = Datum(A3, [0, 1, 2], lambda gm, y: gm[y])

# (i) composition law with f = conj by s4 elements (automorphisms of A that
# preserve Gam need not exist in general; we test Sh(g,1) compositions and
# Sh(g, conj_c) with c normalizing Gam and acting on Y compatibly).
norm_A3 = [c for c in A if all(conj(c, x) in A3 for x in A3)]
U = V4
cnt = 0
for _ in range(30):
    g1, g2 = random.choice(A), random.choice(A)
    c1, c2 = random.choice(norm_A3), random.choice(norm_A3)
    f1 = lambda x, c=c1: conj(c, x)
    f2 = lambda x, c=c2: conj(c, x)
    fY1 = lambda y, c=c1: c[y] if y < 3 else y
    fY2 = lambda y, c=c2: c[y] if y < 3 else y
    # c in N(A3) inside S4 fixes 3, so c permutes {0,1,2}; check equivariance
    assert all(fY1(gm[y]) == conj(c1, gm)[fY1(y)] for gm in A3 for y in range(3))
    lhs = compose(Sh(src, src, g1, f1, fY1, U, U), Sh(src, src, g2, f2, fY2, U, U))
    rhs = Sh(src, src, mul(g1, f1(g2)), lambda x: f1(f2(x)), lambda y: fY1(fY2(y)), U, U)
    assert lhs == rhs
    cnt += 1
print(f"[A-i] composition law Sh(g1,f1)Sh(g2,f2)=Sh(g1 f1(g2), f1f2): {cnt} random cases OK")

# Twisted target: transport by an automorphism beta = conj_b of A (b in S4).
# Target datum: Gam' = beta(Gam), Y' = Y, action gm'.y = beta^{-1}(gm')[y].
b = (1, 2, 3, 0)
beta = lambda x: conj(b, x)
tgt = Datum(frozenset(beta(x) for x in A3), [0, 1, 2], lambda gm, y: conj(inv(b), gm)[y])
y0 = 0
U_t = frozenset(beta(u) for u in U)  # = V4 (normal)
Phi = {}
for (a, y) in src.points(U):
    Phi[(a, y)] = tgt.canon(beta(a), y, U_t)
base_src = src.canon(E, y0, U)
base_tgt = tgt.canon(E, y0, U_t)
assert Phi[base_src] == base_tgt
hecke = lambda D, g, Ul: {p: D.canon(mul(p[0], inv(g)), p[1], Ul) for p in D.points(Ul)}
for g in A:
    assert compose(Phi, hecke(src, g, U)) == compose(hecke(tgt, beta(g), U_t), Phi)
print("[A] model Phi: base point and Hecke twist beta OK")


def all_twisted_maps(D1, U1, D2, U2, tw, p1, p2):
    """Brute force all maps Psi with Psi(p1)=p2 and Psi o Sh(g,1) = Sh(tw(g),1) o Psi."""
    P1, P2 = D1.points(U1), D2.points(U2)
    H1 = {g: hecke(D1, g, U1) for g in A}
    H2 = {g: hecke(D2, tw(g), U2) for g in A}
    # orbit of p1 determines Psi there; elsewhere free subject to equivariance.
    sols = []
    for images in itertools.product(P2, repeat=len(P1)):
        Psi = dict(zip(P1, images))
        if Psi[p1] != p2:
            continue
        if all(Psi[H1[g][x]] == H2[g][Psi[x]] for g in A for x in P1):
            sols.append(Psi)
    return sols


sols = all_twisted_maps(src, U, tgt, U_t, beta, base_src, base_tgt)
orbit = {hecke(src, g, U)[base_src] for g in A}
print(f"[A-ii] Hecke orbit of base point: {len(orbit)}/{len(src.points(U))} points; "
      f"maps with prescribed base point+twist: {len(sols)}")
assert len(orbit) == len(src.points(U)) and len(sols) == 1 and sols[0] == Phi

# Non-transitive Y: add a second Gam-orbit {3}; orbit of base point no longer
# everything, and uniqueness must fail.
src2 = Datum(A3, [0, 1, 2, 3], lambda gm, y: gm[y])
tgt2 = Datum(tgt.gam, [0, 1, 2, 3], lambda gm, y: conj(inv(b), gm)[y])
s2 = all_twisted_maps(src2, U, tgt2, U_t, beta, src2.canon(E, 0, U), tgt2.canon(E, 0, U_t))
print(f"[A-ii] non-dense Hecke orbit: {len(s2)} maps with same base point+twist (expect >1)")
assert len(s2) > 1

# (iii) the (1)-type step.  c ranges over elements normalizing Gam'; Sh(1,conj_c)
# is an automorphism of tgt (target datum mapped to itself with twist conj_c).
norm_t = [c for c in A if all(conj(c, x) in tgt.gam for x in tgt.gam)]
good = bad = 0
for c in norm_t:
    cY = lambda y, c=c: conj(inv(b), c)[y]  # action of c on Y' compatible with Gam'
    # equivariance of cY w.r.t. Gam'
    if not all(cY(tgt.act(gm, y)) == tgt.act(conj(c, gm), cY(y)) for gm in tgt.gam for y in range(3)):
        continue
    ShC = Sh(tgt, tgt, E, lambda x, c=c: conj(c, x), cY, U_t, U_t)
    Psi = compose(ShC, Phi)
    tw = lambda g, c=c: conj(c, beta(g))
    # Psi has Hecke twist conj_c o beta (formal):
    assert all(compose(Psi, hecke(src, g, U)) == compose(hecke(tgt, tw(g), U_t), Psi) for g in A)
    uniq = all_twisted_maps(src, U, tgt, U_t, tw, base_src, base_tgt)
    fixes = ShC[base_tgt] == base_tgt
    if fixes:
        assert uniq == [Psi]
        good += 1
    else:
        assert Psi not in uniq
        bad += 1
print(f"[A-iii] Sh(1,conj_c) o Phi equals the base-point-normalized map iff c fixes base: "
      f"{good} c fixing base (formula holds), {bad} c moving base (formula fails, as predicted)")
assert good > 0 and bad > 0

# (iv) item 2 (functoriality) in the model.  f = conj_c with c normalizing Gam is
# a morphism src -> src; mu_1 := c^{-1}.y0 so that f o mu_1 = y0.  Twisted map
# f' must satisfy beta o f = f' o beta, i.e. f' = conj_{beta(c)} (= f on underlying
# groups up to the transport).  L = Phi o Sh(g,f), R = Sh(beta(g), f') o Phi, and
# both must equal the unique map with base point [(1,y_1)] -> [(1,f'(y_1))] and
# Hecke twist beta o f.
n2 = 0
for c in norm_A3:
    f = lambda x, c=c: conj(c, x)
    fY = lambda y, c=c: c[y]
    fp = lambda x, c=c: conj(beta(c), x)
    fpY = lambda y, c=c: conj(inv(b), beta(c))[y]  # = c[y]
    for g in random.sample(A, 4):
        L = compose(Phi, Sh(src, src, g, f, fY, U, U))
        R = compose(Sh(tgt, tgt, beta(g), fp, fpY, U_t, U_t), Phi)
        assert L == R
    # g = 1 case against brute-force uniqueness with twist beta o f
    y1 = inv(c)[y0]
    L1 = compose(Phi, Sh(src, src, E, f, fY, U, U))
    sols = all_twisted_maps(src, U, tgt, U_t, lambda h, f=f: beta(f(h)),
                            src.canon(E, y1, U), tgt.canon(E, fpY(y1), U_t))
    assert sols == [L1]
    n2 += 1
print(f"[A-iv] item 2: Phi o Sh(g,f) = Sh(beta g, f') o Phi and equals the unique normalized map ({n2} f's)")

# (v) item 3 (cocycle rule) in the model: transports beta_2 then beta_1 compose to
# beta_1 beta_2, with base points preserved; uniqueness pins the composite.
b2 = (2, 0, 1, 3)
beta2 = lambda x: conj(b2, x)
mid = Datum(frozenset(beta2(x) for x in A3), [0, 1, 2], lambda gm, y: conj(inv(b2), gm)[y])
U_m = frozenset(beta2(u) for u in U)
Phi2 = {pt: mid.canon(beta2(pt[0]), pt[1], U_m) for pt in src.points(U)}
b1 = (3, 1, 0, 2)
beta1 = lambda x: conj(b1, x)
b12 = mul(b1, b2)
fin = Datum(frozenset(conj(b12, x) for x in A3), [0, 1, 2], lambda gm, y: conj(inv(b12), gm)[y])
U_f = frozenset(beta1(u) for u in U_m)
Phi1 = {pt: fin.canon(beta1(pt[0]), pt[1], U_f) for pt in mid.points(U_m)}
comp12 = compose(Phi1, Phi2)
sols = all_twisted_maps(src, U, fin, U_f, lambda h: conj(b12, h), base_src, fin.canon(E, y0, U_f))
assert sols == [comp12]
print("[A-v] item 3: Phi(beta_1) o Phi(beta_2) is the unique normalized map for beta_1 beta_2")

# ---------------------------------------------------------------- Part B
np.random.seed(1)  # reproducible Part B
# T = Res_{K/Q} G_m, K = Q(2^{1/3}), embedded in GL_3 by the regular representation
# on the basis 1, th, th^2.  This T is defined over Q.  Over C it is diagonalised by
# the Vandermonde matrix of the three roots of x^3 - 2.  mu = the cocharacter with
# weight 1 on the eigenline of a complex root r1.  tau = complex conjugation.
r = np.roots([1, 0, 0, -2])
r = sorted(r, key=lambda x: (abs(x.imag) < 1e-9, x.imag))  # r[0], r[1] complex conj pair, r[2] real
V = np.array([[ri ** j for j in range(3)] for ri in r])  # rows: eigen-covectors
Vi = np.linalg.inv(V)


def torus_elt(d):  # element of T(C) with eigenvalues d on the three root-lines
    return Vi @ np.diag(d) @ V


def mu3(z, k=0):
    d = [1, 1, 1]
    d[k] = z
    return torus_elt(d)


def tau(M_fun):
    return lambda z: np.conj(M_fun(np.conj(z)))


# regular representation of x = a + b th + c th^2 on basis (1, th, th^2) is rational
def regrep(a, b, c):
    return np.array([[a, 2 * c, 2 * b], [b, a, 2 * c], [c, b, a]], dtype=complex)


okB = True
tmu = tau(lambda z: mu3(z, 0))
k_conj = 1  # complex conjugation swaps r[0] and r[1]
for _ in range(30):
    z = complex(*np.random.randn(2))
    M = tmu(z)
    okB &= np.allclose(M, mu3(z, k_conj))  # tau(mu) is the cocharacter of T for r[1]
    t_rat = regrep(*np.random.randint(-5, 6, size=3))  # element of T(Q) subset T(E)
    okB &= np.allclose(t_rat @ M, M @ t_rat)
    t_C = torus_elt(np.random.randn(3) + 1j * np.random.randn(3))
    okB &= np.allclose(t_C @ M, M @ t_C)
assert okB
# sanity: the regular representation really lies in the torus diagonalised by V
assert np.allclose(V @ regrep(1, 2, 3) @ Vi, np.diag(np.diag(V @ regrep(1, 2, 3) @ Vi)))
# falsification of the rationality input: a torus T' = g T g^{-1} with g in GL_3(C)
# not real is NOT stable under complex conjugation, and tau(mu') leaves X_*(T').
g = np.eye(3) + 0.7j * np.random.randn(3, 3)
gi = np.linalg.inv(g)
mu_p = lambda z: g @ mu3(z, 0) @ gi
M = tau(mu_p)(1.7 + 0.4j)
t_p = g @ torus_elt(np.array([2.0, 3.0 + 1j, -1.5])) @ gi
assert not np.allclose(t_p @ M, M @ t_p)
print("[B] cubic torus Res_{Q(2^(1/3))/Q} G_m in GL3: tau(mu) is again a cocharacter of T "
      "(weight moved to the conjugate root) and is centralized by T(Q) and T(C); "
      "for a non-Q-rational conjugate torus this fails")
print("ALL CHECKS PASSED")
