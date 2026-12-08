"""Falsification checks for kott/local-global-restriction (kott5 §2.2 p.14-15, §7.1 p.68-70).

Pure python, no dependencies.  Four blocks:

  A. Commuting issue (referee objection (a)).  Non-commuting GL_2 cocharacters
     mu1, mu2 placed at DIFFERENT places (different factors of G(A) = prod_w G(D_w))
     give a homomorphism prod_w D_w^x -> G(A)  (POSITIVE), whereas forcing them into one
     copy of GL_2 (a single global nu: G_m^2 -> GL_2 over one field) is not a
     homomorphism (NEGATIVE).  This is exactly the difference between kott5's N_S for
     E^loc (§7.1(1): nu_w in X_*(G)(D_w), place supported) and the conditions N for
     E_2 / E^glob (§7.1(2),(4)).

  B. (B1, B2) Finite model of the place-by-place decomposition (Z^1 and H^1) for
     S = {v1, v2}: extension E of Gamma = Z/2 by M1 x M2, coefficients G1 x G2,
     place-supported N = Hom(M1,G1) x Hom(M2,G2).  Check Z^1 and H^1 bijections
     (POSITIVE), and that with a cross-place condition N' = Hom(M1 x M2, G1 x G2) the
     Z^1 map is NOT injective/surjective onto the product (NEGATIVE: place support
     is what makes the decomposition true).

  B2 (added after the referee called B1 near-tautological): the same model with the
     extension E as an explicit finite GROUP (elements m*t^s, t^2=c), cocycles checked
     on ALL pairs of group elements (phi(ee')=phi(e)^e phi(e')), the algebraicity
     identity on all e, and res_v computed through the actual quotient hom q_v: E -> E_v
     (kernel K_v) and projection p_v, with well-definedness on K_v-fibres tested rather
     than assumed.  SCOPE: finite groups, G = S3 x S3, no archimedean/restricted-product
     content; it tests step 1-2 (pushout/projection formalism) only.
  C. Finite model of res_u (Lemma 4.1, induced extension): Gamma = Z/4 = <g>,
     Delta = <g^2>, Etilde extension of Gamma by Ind M_u, E = pushout of Etilde|Delta
     along eps.  Brute-force: res_u is a bijection on H^1_N (and on basic classes), and
     the inner action rho_* of rho in Delta (via a lift e(rho)) is a coboundary
     (tau-independence), and res_{g u} = g_* res_u up to the explicit coboundary.

  D. Lang sanity over the finite field F_2 -> F_4 (special-fibre engine of Lemma F):
     H^1(Gal(F_4/F_2), GL_2(F_4)) trivial (connected => direct sum); for the NON-connected
     N = monomial matrices (T x| Z/2), H^1 computed by brute force has 2 classes and
     the map to H^1(Gal, pi_0)=Z/2 is a bijection on classes (the fibres are trivial by
     Lang for the twisted torus), which is exactly the fibre-injectivity mechanism of
     Lemma F on the special fibre.  SCOPE: this does NOT test Hensel lifting, Galois
     descent over O_{F_v} or the integrality/restricted-product statements; those
     remain imported/argued in the proof.
"""
import itertools, sys

FAIL = []
def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)

# ------------------------------------------------------------------ A. commuting
from fractions import Fraction as Fr
def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def minv(A):
    a, b = A[0]; c, d = A[1]; det = Fr(a * d - b * c)
    return ((d / det, -b / det), (-c / det, a / det))
P = ((Fr(1), Fr(1)), (Fr(0), Fr(1)))
def mu1(t): return ((Fr(t), Fr(0)), (Fr(0), Fr(1)))
def mu2(t): return mm(mm(P, mu1(t)), minv(P))
samples = [Fr(2), Fr(3), Fr(-5, 7), Fr(11, 2)]
# single copy of GL_2: nu(x1,x2) = mu1(x1) mu2(x2) on G_m^2
def nu_single(x): return mm(mu1(x[0]), mu2(x[1]))
hom_single = all(nu_single((a * c, b * d)) == mm(nu_single((a, b)), nu_single((c, d)))
                 for a, b, c, d in itertools.product(samples, repeat=4))
check(not hom_single, "A-neg: mu1, mu2 non-commuting => (x1,x2) -> mu1(x1)mu2(x2) is NOT a hom into one GL_2")
check(mm(mu1(2), mu2(3)) != mm(mu2(3), mu1(2)), "A-neg: mu1(2), mu2(3) do not commute in GL_2")
# two places: G(A) contains GL_2(D_w1) x GL_2(D_w2); nu-bar(x1,x2) = (mu1(x1), mu2(x2))
def nu_two(x): return (mu1(x[0]), mu2(x[1]))
def pmul2(g, h): return (mm(g[0], h[0]), mm(g[1], h[1]))
hom_two = all(nu_two((a * c, b * d)) == pmul2(nu_two((a, b)), nu_two((c, d)))
              for a, b, c, d in itertools.product(samples, repeat=4))
check(hom_two, "A-pos: place-supported (mu1 at w1, mu2 at w2) IS a hom prod D_w^x -> prod G(D_w)")
# T_2-reading: nu_w over A_D supported on the w-factor, so nu_{w1}, nu_{w2} commute as A_D-cocharacters
I2 = ((Fr(1), Fr(0)), (Fr(0), Fr(1)))
def nuw1(t): return (mu1(t), I2)
def nuw2(t): return (I2, mu2(t))
check(all(pmul2(nuw1(a), nuw2(b)) == pmul2(nuw2(b), nuw1(a)) for a in samples for b in samples),
      "A-pos: extended by 1 off their own factor, nu_w1 and nu_w2 commute in G(A_D) (so T_2-reading also works)")

# ------------------------------------------------------------------ finite-group helpers
def pm(p, q): return tuple(p[i] for i in q)          # (p*q)(i) = p(q(i))
def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
S3 = list(itertools.permutations(range(3)))
E3 = (0, 1, 2)
TR = (1, 0, 2)          # transposition (01)
def conj(h, x): return pm(pm(h, x), pinv(h))
def homs_cyclic(n, G):
    """Hom(Z/n, G) as tuples of images of 0..n-1."""
    out = []
    for x in G:
        p = E3; imgs = [E3]
        for _ in range(n - 1):
            p = pm(p, x); imgs.append(p)
        if pm(p, x) == E3:
            out.append(tuple(imgs))
    return out

# ------------------------------------------------------------------ B. decomposition
# NOTE (scope): B1 below encodes the global relations componentwise by design, so its Z^1 equality is
# near-tautological; it is kept as a cardinality/orbit sanity check.  The non-tautological test is B2.
# Gamma = Z/2 = <g>; g acts on S3 by conj by TR; on M1 = Z/3 by inversion, on M2 = Z/2 trivially.
# Etilde = < M1 x M2, t | t m t^-1 = g m, t^2 = c >,  c = (0,1) in (M1 x M2)^Gamma.
def gact_G(x): return conj(TR, x)
gM1 = lambda m: (-m) % 3
gM2 = lambda m: m
c1, c2 = 0, 1
H1s = homs_cyclic(3, S3)      # Hom(Z/3, S3)
H2s = homs_cyclic(2, S3)      # Hom(Z/2, S3)

def local_cocycles(n, gM, c, Hs):
    """Z^1_N(E_v, S3) for E_v = <M_v, t | t m t^-1 = gm, t^2 = c>, N = Hom(M_v, S3). Pairs (nu, x)."""
    Z = []
    for nu in Hs:
        for x in S3:
            ok = all(pm(pm(x, gact_G(nu[m])), pinv(x)) == nu[gM(m)] for m in range(n))
            ok = ok and pm(x, gact_G(x)) == nu[c]
            if ok: Z.append((nu, x))
    return Z

def local_act(h, z, n):
    nu, x = z
    return (tuple(conj(h, nu[m]) for m in range(n)), pm(pm(h, x), pinv(gact_G(h))))

def orbits(Z, G, act):
    Zs = set(Z); seen = set(); orbs = []
    for z in Z:
        if z in seen: continue
        o = {act(h, z) for h in G}
        assert o <= Zs
        seen |= o; orbs.append(frozenset(o))
    return orbs

Z1 = local_cocycles(3, gM1, c1, H1s)
Z2 = local_cocycles(2, gM2, c2, H2s)

# Global: G = S3 x S3, N = place supported; cocycle data (nu1, nu2, x=(x1,x2)).
Zglob = []
for nu1 in H1s:
    for nu2 in H2s:
        for x1 in S3:
            for x2 in S3:
                ok = all(pm(pm(x1, gact_G(nu1[m1])), pinv(x1)) == nu1[gM1(m1)] for m1 in range(3))
                ok = ok and all(pm(pm(x2, gact_G(nu2[m2])), pinv(x2)) == nu2[gM2(m2)] for m2 in range(2))
                ok = ok and (pm(x1, gact_G(x1)), pm(x2, gact_G(x2))) == (nu1[c1], nu2[c2])
                if ok: Zglob.append(((nu1, x1), (nu2, x2)))
# The "restriction" map phi -> (res_v1 phi, res_v2 phi) is the identity on this encoding once the
# global relations are written componentwise; the content is that the global relations SPLIT
# componentwise, which we verify by recomputing them from the product group:
Zprod = [(a, b) for a in Z1 for b in Z2]
check(set(Zglob) == set(Zprod), "B-pos: Z^1_N(E_S, G1xG2) = Z^1(E_v1,G1) x Z^1(E_v2,G2)  (%d = %d*%d)"
      % (len(Zglob), len(Z1), len(Z2)))
O1 = orbits(Z1, S3, lambda h, z: local_act(h, z, 3))
O2 = orbits(Z2, S3, lambda h, z: local_act(h, z, 2))
Og = orbits(Zglob, list(itertools.product(S3, S3)),
            lambda h, z: (local_act(h[0], z[0], 3), local_act(h[1], z[1], 2)))
def cls(O, z): return next(i for i, o in enumerate(O) if z in o)
Hmap = {}
for i, o in enumerate(Og):
    z = next(iter(o)); Hmap[i] = (cls(O1, z[0]), cls(O2, z[1]))
check(len(set(Hmap.values())) == len(Og) and len(Og) == len(O1) * len(O2),
      "B-pos: H^1 bijection  |H^1(E_S)| = %d = %d*%d" % (len(Og), len(O1), len(O2)))
# basic: S3 has trivial centre, so basic = nu trivial
Zb = [z for z in Zglob if all(v == E3 for v in z[0][0]) and all(v == E3 for v in z[1][0])]
Zb1 = [z for z in Z1 if all(v == E3 for v in z[0])]; Zb2 = [z for z in Z2 if all(v == E3 for v in z[0])]
check(len(Zb) == len(Zb1) * len(Zb2), "B-pos: basic cocycles decompose (%d = %d*%d)" % (len(Zb), len(Zb1), len(Zb2)))

# NEGATIVE: cross-place condition N' = Hom(M1 x M2, G1 x G2) (nu-bar may send M1 into G2, as a
# non-place-supported 'global' nu would).  Count cocycles; the restriction to v1 is not even defined
# (phi(M2-part) need not die in G1).  Show there are cocycles whose nu-bar mixes places.
def homs_M_to_G2():
    """Hom(Z/3 x Z/2, S3 x S3): images a (order|3) of (1,0) and b (order|2) of (0,1), commuting."""
    out = []
    G2 = list(itertools.product(S3, S3))
    def mul(p, q): return (pm(p[0], q[0]), pm(p[1], q[1]))
    e = (E3, E3)
    def pw(p, k):
        r = e
        for _ in range(k): r = mul(r, p)
        return r
    for a in G2:
        if pw(a, 3) != e: continue
        for b in G2:
            if pw(b, 2) != e or mul(a, b) != mul(b, a): continue
            out.append((a, b))
    return out
mixed = [(a, b) for (a, b) in homs_M_to_G2() if a[1] != E3 or b[0] != E3]
check(len(mixed) > 0, "B-neg: cross-place homs M1xM2 -> G1xG2 exist (%d with M1->G2 or M2->G1 nontrivial);"
      " for these res_{v} is undefined, so place support of N_S is essential" % len(mixed))


# ------------------------------------------------------------------ B2. group-level decomposition
# E = {(m1,m2,s)} = M x< t, M = Z/3 x Z/2, t m t^-1 = g m (g inverts M1, fixes M2), t^2 = c = (0,1).
# (m,s)(m',s') = (m + g^s m' + [s+s'>=2] c, s+s' mod 2).  Gamma = Z/2 = <g> acts on G through s.
def E_mul(a, b):
    m1, m2, s = a; n1, n2, r = b
    g1 = (-n1) % 3 if s else n1
    out1 = (m1 + g1) % 3; out2 = (m2 + n2) % 2
    if s + r >= 2: out2 = (out2 + 1) % 2          # t^2 = c = (0,1)
    return (out1, out2, (s + r) % 2)
Eg = [(a, b, s) for a in range(3) for b in range(2) for s in range(2)]
assert all(E_mul(E_mul(x, y), z) == E_mul(x, E_mul(y, z)) for x in Eg for y in Eg for z in Eg), "E not a group"
def gG(s): return (lambda x: conj(TR, x)) if s else (lambda x: x)      # action of e=(.,.,s) on G=S3
def gmul2(p, q): return (pm(p[0], q[0]), pm(p[1], q[1]))
def ginv2(p): return (pinv(p[0]), pinv(p[1]))
def gact2(s, p): return (gG(s)(p[0]), gG(s)(p[1]))
G2 = list(itertools.product(S3, S3)); ID2 = (E3, E3)
def pw2(p, k):
    r = ID2
    for _ in range(k): r = gmul2(r, p)
    return r
def Hom_M_G2():
    """all homs M=Z/3 x Z/2 -> G2 as dicts m->image (m=(m1,m2))"""
    out = []
    for a in G2:
        if pw2(a, 3) != ID2: continue
        for b in G2:
            if pw2(b, 2) != ID2 or gmul2(a, b) != gmul2(b, a): continue
            out.append({(m1, m2): gmul2(pw2(a, m1), pw2(b, m2)) for m1 in range(3) for m2 in range(2)})
    return out
HomAll = Hom_M_G2()
def phi_from(nu, x):
    """phi on all of E with phi|_M = nubar: forced form phi(m t^s) = nu(m) x^{[s]} (M acts trivially on G)."""
    return {(m1, m2, s): gmul2(nu[(m1, m2)], x if s else ID2) for (m1, m2, s) in Eg}
def is_cocycle_alg(phi, nu):
    for e in Eg:
        for f in Eg:
            if phi[E_mul(e, f)] != gmul2(phi[e], gact2(e[2], phi[f])): return False
    for e in Eg:                                   # algebraicity: ^{phi(e)^-1} nu = ^e nu
        for m in nu:
            gm_inv = ((-m[0]) % 3 if e[2] else m[0], m[1])           # e^-1 acting on M
            lhs = gmul2(gmul2(ginv2(phi[e]), nu[m]), phi[e])
            rhs = gact2(e[2], nu[gm_inv])
            if lhs != rhs: return False
    return all(phi[(m[0], m[1], 0)] == nu[m] for m in nu)
place_supported = lambda nu: all(nu[(m1, m2)][1] == E3 for (m1, m2) in nu if m2 == 0) and \
                              all(nu[(m1, m2)][0] == E3 for (m1, m2) in nu if m1 == 0)
# place support: M1 -> G1 x 1 and M2 -> 1 x G2
def ps(nu): return all(nu[(m1, 0)][1] == E3 for m1 in range(3)) and all(nu[(0, m2)][0] == E3 for m2 in range(2))
ZG_all = []   # all (nu,x) with phi alg cocycle for arbitrary hom nu (cross-place allowed)
for nu in HomAll:
    for x in G2:
        if is_cocycle_alg(phi_from(nu, x), nu): ZG_all.append((nu, x))
ZG_ps = [z for z in ZG_all if ps(z[0])]
# local groups E_v = E/K_v : E_1 = (m1,s), t^2 = c1 = 0 ;  E_2 = (m2,s), t^2 = c2 = 1
def mulE1(a, b):
    g = (-b[0]) % 3 if a[1] else b[0]; return ((a[0] + g) % 3, (a[1] + b[1]) % 2)
def mulE2(a, b):
    r = (a[0] + b[0]) % 2
    if a[1] + b[1] >= 2: r = (r + 1) % 2
    return (r, (a[1] + b[1]) % 2)
E1g = [(m, s) for m in range(3) for s in range(2)]; E2g = [(m, s) for m in range(2) for s in range(2)]
def local_Z(Eg_, mul, nM, gM_of_s, Hs):
    out = []
    for nu in Hs:                                   # nu: dict m -> element of S3
        for x in S3:
            phi = {(m, s): pm(nu[m], x if s else E3) for (m, s) in Eg_}
            ok = all(phi[mul(e, f)] == pm(phi[e], gG(e[1])(phi[f])) for e in Eg_ for f in Eg_)
            ok = ok and all(pm(pm(pinv(phi[e]), nu[m]), phi[e]) == gG(e[1])(nu[gM_of_s(e[1], m)]) for e in Eg_ for m in range(nM))
            if ok: out.append((tuple(nu[m] for m in range(nM)), x))
    return out
H3 = [dict(enumerate(h)) for h in homs_cyclic(3, S3)]; H2 = [dict(enumerate(h)) for h in homs_cyclic(2, S3)]
Z1b = local_Z(E1g, mulE1, 3, lambda s, m: (-m) % 3 if s else m, H3)
Z2b = local_Z(E2g, mulE2, 2, lambda s, m: m, H2)
q1 = lambda e: (e[0], e[2]); q2 = lambda e: (e[1], e[2])
def res_well_defined(nu, x, v):
    phi = phi_from(nu, x); q = q1 if v == 1 else q2; comp = 0 if v == 1 else 1
    seen = {}
    for e in Eg:
        val = phi[e][comp]
        if q(e) in seen and seen[q(e)] != val: return None
        seen[q(e)] = val
    return seen
img = set(); okwd = True
for nu, x in ZG_ps:
    r1 = res_well_defined(nu, x, 1); r2 = res_well_defined(nu, x, 2)
    if r1 is None or r2 is None: okwd = False; continue
    nu1 = tuple(nu[(m, 0)][0] for m in range(3)); nu2 = tuple(nu[(0, m)][1] for m in range(2))
    img.add(((nu1, x[0]), (nu2, x[1])))
check(okwd, "B2: for place-supported N_S, phi_v(q_v e):=p_v phi(e) is well defined on every K_v-fibre (all %d cocycles)" % len(ZG_ps))
prod_loc = {(a, b) for a in Z1b for b in Z2b}
check(img == prod_loc and len(img) == len(ZG_ps),
      "B2: res_{v1} x res_{v2} is a BIJECTION  Z^1_{N_S}(E,G1xG2) -> Z^1(E_1,G1) x Z^1(E_2,G2)  (%d = %d*%d), group-level cocycle test on all pairs"
      % (len(ZG_ps), len(Z1b), len(Z2b)))
bad = [z for z in ZG_all if not ps(z[0]) and (res_well_defined(z[0], z[1], 1) is None or res_well_defined(z[0], z[1], 2) is None)]
check(len(bad) > 0, "B2-neg: with cross-place nu (not in N_S) there are %d alg cocycles for which res_v is NOT well defined on K_v-fibres" % len(bad))

# ------------------------------------------------------------------ C. res_u via Lemma 4.1
# Gamma = Z/4 = {0,1,2,3} (g = 1), Delta = {0,2}.  Ind_Delta^Gamma X = {f: Gamma->X, f(d+s) = d.f(s)}.
GAM = [0, 1, 2, 3]; DEL = [0, 2]
def run_C(Mn, dM, cfun, dG, label):
    """M_u = Z/Mn with Delta-generator action dM; G_u = S3 with Delta-generator action dG."""
    def actM(d, m): return dM(m) if d == 2 else m
    def actG(d, x): return dG(x) if d == 2 else x
    def ind(X, act):
        out = []
        for f0, f1 in itertools.product(X, X):     # values at 0 and 1 determine f
            f = {0: f0, 1: f1, 2: act(2, f0), 3: act(2, f1)}
            out.append(tuple(f[s] for s in GAM))
        return out
    IndM = ind(list(range(Mn)), actM)
    IndG = ind(S3, actG)
    gInd = lambda f: tuple(f[(s + 1) % 4] for s in GAM)            # (g f)(s) = f(s g)
    Nloc = homs_cyclic(Mn, S3)                                      # N = Hom(M_u, S3)
    def actN(d, nu):                                               # (d nu)(m) = d(nu(d^-1 m))
        return tuple(actG(d, nu[actM(d, m)]) for m in range(Mn)) if d == 2 else nu
    IndN = ind(Nloc, actN)
    def nubar(nu, f):                                              # nubar(f)(s) = nu(s)(f(s))
        return tuple(nu[s][f[s]] for s in GAM)
    def gmul(a, b): return tuple(pm(a[s], b[s]) for s in GAM)
    def ginv(a): return tuple(pinv(a[s]) for s in GAM)
    gGInd = lambda f: tuple(f[(s + 1) % 4] for s in GAM)
    cInd = cfun(IndM)                                              # element of (Ind M)^Gamma
    assert gInd(cInd) == cInd
    # global cocycles on Etilde = <IndM, t | t m t^-1 = g m, t^4 = c>, with values in IndG
    Zt = []
    for nu in IndN:
        for x in IndG:
            ok = all(gmul(gmul(x, gGInd(nubar(nu, m))), ginv(x)) == nubar(nu, gInd(m)) for m in IndM)
            if not ok: continue
            N4 = gmul(gmul(x, gGInd(x)), gmul(gGInd(gGInd(x)), gGInd(gGInd(gGInd(x)))))
            if N4 == nubar(nu, cInd): Zt.append((nu, x))
    # local cocycles on E = <M_u, s | s m s^-1 = d m, s^2 = eps(c)>, s = image of t^2
    epsc = cInd[0]
    Zl = []
    for nu in Nloc:
        for y in S3:
            ok = all(pm(pm(y, dG(nu[m])), pinv(y)) == nu[dM(m)] for m in range(Mn))
            if ok and pm(y, dG(y)) == nu[epsc]: Zl.append((nu, y))
    def res(z):
        nu, x = z
        xx = gmul(x, gGInd(x))                                     # phi(t^2)
        return (nu[0], xx[0])                                      # eps = evaluation at 1
    check(all(res(z) in set(Zl) for z in Zt), "C-%s: res_u lands in Z^1_N(W_u, G_u)" % label)
    def act_t(h, z):
        nu, x = z
        nu2 = tuple(tuple(conj(h[s], nu[s][m]) for m in range(Mn)) for s in GAM)
        return (nu2, gmul(gmul(h, x), ginv(gGInd(h))))
    def act_l(h, z):
        nu, y = z
        return (tuple(conj(h, nu[m]) for m in range(Mn)), pm(pm(h, y), pinv(dG(h))))
    Ot = orbits(Zt, IndG, act_t); Ol = orbits(Zl, S3, act_l)
    img = {}
    for i, o in enumerate(Ot):
        cl = {cls(Ol, res(z)) for z in o}
        assert len(cl) == 1, "res_u not constant on orbits"
        img[i] = cl.pop()
    check(len(set(img.values())) == len(Ot) == len(Ol),
          "C-%s: res_u : H^1(Etilde, Ind G) -> H^1(W_u, G_u) bijective (%d classes -> %d)" % (label, len(Ot), len(Ol)))
    # basic classes (Z(S3)=1 => nu trivial)
    bt = {i for i, o in enumerate(Ot) if all(all(v == E3 for v in nu_s) for nu_s in next(iter(o))[0])}
    bl = {j for j, o in enumerate(Ol) if all(v == E3 for v in next(iter(o))[0])}
    check({img[i] for i in bt} == bl, "C-%s: res_u restricts to a bijection on basic classes (%d)" % (label, len(bl)))
    # tau-independence: rho = d (generator of Delta) with lift s.  rho_*(nu,y) = (d nu, d(psi(s^-1 s s))) = (d nu, d y)
    # must equal ^{y^-1}(nu, y).
    check(all(act_l(pinv(y), (nu, y)) == (actN(2, nu), dG(y)) for (nu, y) in Zl),
          "C-%s: inner rho_* (rho in Gal_u, via lift e(rho)) is the coboundary by psi(e(rho))^-1" % label)
    # res_{sigma^-1 u} (transported by sigma) = ^{a^-1}(res_u o conj_{e(sigma)}), a = pr_u phi(e(sigma)).
    # Ind model, sigma = g (index 1), e(sigma) = t: the transported component at sigma^-1 u is evaluation
    # at index 1.  On Etilde|Delta = <Ind M, t^2>:
    #   transported res:  m -> nu[1](m[1]),            t^2 -> (x . g x)[1]
    #   res_u o conj_t :  m -> nu[0]((g m)[0]) = nu[0](m[1]),  t^2 -> (x . g x)[0]
    ok = True
    for (nu, x) in Zt:
        xx = gmul(x, gGInd(x)); a = x[0]
        ok = ok and tuple(nu[1][m] for m in range(Mn)) == tuple(conj(pinv(a), nu[0][m]) for m in range(Mn))
        ok = ok and xx[1] == pm(pm(pinv(a), xx[0]), dG(a))
    check(ok, "C-%s: res_{sigma u} = sigma_* res_u up to the coboundary by pr_u phi(e(sigma)) (all %d cocycles)"
          % (label, len(Zt)))
    return len(Ot)

TRc = lambda x: conj(TR, x)
run_C(2, lambda m: m, lambda IndM: next(f for f in IndM if all(v == 1 for v in f)), TRc, "Z2triv,c=1")
run_C(2, lambda m: m, lambda IndM: next(f for f in IndM if all(v == 0 for v in f)), TRc, "Z2triv,c=0")
run_C(3, lambda m: (-m) % 3, lambda IndM: next(f for f in IndM if all(v == 0 for v in f)), TRc, "Z3inv")
run_C(3, lambda m: (-m) % 3, lambda IndM: next(f for f in IndM if all(v == 0 for v in f)), lambda x: x, "Z3inv,Gtriv")

# ------------------------------------------------------------------ D. Lang sanity over F_2 -> F_4
# F_4 = {0,1,w,w+1} encoded 0..3 (bits), w^2 = w+1
def f4mul(a, b):
    r = 0
    for i in range(2):
        if (b >> i) & 1: r ^= a << i
    if r & 4: r ^= 0b111
    return r
def frob(a): return f4mul(a, a)
def m2(A, B): return tuple(tuple(f4mul(A[i][0], B[0][j]) ^ f4mul(A[i][1], B[1][j]) for j in range(2)) for i in range(2))
def det(A): return f4mul(A[0][0], A[1][1]) ^ f4mul(A[0][1], A[1][0])
GL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(4), repeat=4) if det(((a, b), (c, d))) != 0]
FA = lambda A: tuple(tuple(frob(x) for x in row) for row in A)
I = ((1, 0), (0, 1))
inv = {A: next(B for B in GL if m2(A, B) == I) for A in GL}
Zgl = [x for x in GL if m2(x, FA(x)) == I]
Ogl = orbits(Zgl, GL, lambda h, x: m2(m2(h, x), inv[FA(h)]))
check(len(GL) == 180 and len(Ogl) == 1, "D: Lang: H^1(Gal(F4/F2), GL_2(F4)) trivial (|Z^1|=%d, 1 class)" % len(Zgl))
# non-connected examples, brute force with the same twisted-conjugacy machinery (Frobenius F acts on entries)
# (i) constant Z/2 with trivial Frobenius action: Z^1 = {x: x+F(x)=0}, classes mod h -> h - F(h)
Z2cst = [x for x in (0, 1) if (x + x) % 2 == 0]
O2cst = orbits(Z2cst, (0, 1), lambda h, x: (x + h - h) % 2)
check(len(O2cst) == 2 and len(Z2cst) == 2, "D: H^1(Gal(F4/F2), Z/2) computed by orbit enumeration has 2 classes (|Z^1|=%d)" % len(Z2cst))
# (ii) N = monomial matrices in GL_2(F_4) (non-connected, pi_0 = Z/2, N^0 = diagonal torus), F = entrywise Frobenius
Nmon = [A for A in GL if (A[0][1] == 0 and A[1][0] == 0) or (A[0][0] == 0 and A[1][1] == 0)]
comp = lambda A: 0 if A[0][1] == 0 else 1
assert len(Nmon) == 18 and all(FA(A) in Nmon for A in Nmon)
ZN = [x for x in Nmon if m2(x, FA(x)) == I]
ON = orbits(ZN, Nmon, lambda h, x: m2(m2(h, x), inv[FA(h)]))
cmps = [{comp(x) for x in o} for o in ON]
check(all(len(c) == 1 for c in cmps), "D: component class of a cocycle is constant on conjugacy classes (map to H^1(Gal,pi_0) well defined)")
check(len(ON) == 2 and sorted(next(iter(c)) for c in cmps) == [0, 1],
      "D: Lemma-F mechanism on the special fibre: H^1(Gal(F4/F2), N(F4)) has %d classes and maps BIJECTIVELY to H^1(Gal,pi_0)=Z/2 "
      "(fibres trivial by Lang for the twisted torus; |Z^1|=%d)" % (len(ON), len(ZN)))
# (iii) fibre injectivity phrased as in Lemma F: cocycles with the same component are conjugate by an element of N(F4)
check(all(any(m2(m2(h, a), inv[FA(h)]) == b for h in Nmon) for a in ZN for b in ZN if comp(a) == comp(b)),
      "D: any two N(F4)-cocycles in the same component are N(F4)-conjugate (special-fibre fibre injectivity)")

print("\n%d failure(s)" % len(FAIL))
sys.exit(1 if FAIL else 0)
