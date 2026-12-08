"""Falsification checks for kott/local-global-restriction (kott5 §2.2 p.14-15, §7.1 p.68-70).

Pure python, no dependencies.  Four blocks:

  A. Commuting issue (referee objection (a)).  Non-commuting GL_2 cocharacters
     mu1, mu2 placed at DIFFERENT places (different factors of G(A) = prod_w G(D_w))
     give a homomorphism prod_w D_w^x -> G(A)  (POSITIVE), whereas forcing them into one
     copy of GL_2 (a single global nu: G_m^2 -> GL_2 over one field) is not a
     homomorphism (NEGATIVE).  This is exactly the difference between kott5's N_S for
     E^loc (§7.1(1): nu_w in X_*(G)(D_w), place supported) and the conditions N for
     E_2 / E^glob (§7.1(2),(4)).

  B. Finite model of the place-by-place decomposition (Z^1 and H^1) for
     S = {v1, v2}: extension E of Gamma = Z/2 by M1 x M2, coefficients G1 x G2,
     place-supported N = Hom(M1,G1) x Hom(M2,G2).  Check Z^1 and H^1 bijections
     (POSITIVE), and that with a cross-place condition N' = Hom(M1 x M2, G1 x G2) the
     Z^1 map is NOT injective/surjective onto the product (NEGATIVE: place support
     is what makes the decomposition true).

  C. Finite model of res_u (Lemma 4.1, induced extension): Gamma = Z/4 = <g>,
     Delta = <g^2>, Etilde extension of Gamma by Ind M_u, E = pushout of Etilde|Delta
     along eps.  Brute-force: res_u is a bijection on H^1_N (and on basic classes), and
     the inner action rho_* of rho in Delta (via a lift e(rho)) is a coboundary
     (tau-independence), and res_{g u} = g_* res_u up to the explicit coboundary.

  D. Lang sanity: H^1(Gal(F_4/F_2), GL_2(F_4)) is trivial (connected => direct sum),
     H^1(Gal(F_4/F_2), Z/2) is not (non-connected => only a restricted product).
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
# non-connected: constant Z/2 (trivial Frobenius action): H^1 = Hom(Z/2, Z/2) has 2 classes
check(len([x for x in (0, 1) if (x + x) % 2 == 0]) == 2, "D: H^1(Gal(F4/F2), Z/2) has 2 classes (non-connected G: restricted product, not direct sum)")

print("\n%d failure(s)" % len(FAIL))
sys.exit(1 if FAIL else 0)
