"""Finite tower model C > D > E > F (cyclic, Gal(C/F)=Z/8, Gal(D/F)=Z/4, Gal(E/F)=Z/2) of the
comparison maps  inf_{D/E,t} = eta^* o z_t o inf  of kott5 §2.2 p.17 / §7.1 p.71-72, in the
pair description (nu, f) of an algebraic cocycle phi on E_alpha = {k e_alpha(sigma)}:
    phi(k e(sigma)) = nu(k) f(sigma),  nu = phi|_{E^0},  f(sigma) = phi(e(sigma)).
Additive notation in the kernel K; multiplication (k,s)(k',s') = (k + s k' + alpha(s,s'), s s').

Model.  M_Y = F_3[Gal(C/F)]^{Gal(C/Y)} (plays A_Y^x; free over Gal(Y/F)), places: V_E 2, V_D 4, V_C 8
(cyclic, V_D -> V_E and V_C -> V_D reduction mod 2 and mod 4).  T_X(A_Y) = M_Y^{V_X}.
eta_{D/E}: T_D -> T_E, x -> (sum_{u|w} e_u x_u)_w with constant local degrees e (so Galois equivariant);
iota-type section s: T_E -> T_D, y_u = (2 e)^{-1} y_{w(u)}, eta o s = id (needs e a unit mod 3).
Coefficients G(A_Y) = (centralizer of g^{n_Y} in S_8) x Z/3, Gal(C/F)=<g> acting by conjugation by the
8-cycle on S_8 and trivially on Z/3.  nu(k) = (1, a*S(k)) in the central Z/3 (S = sum of coordinates),
so the MAIN tower covers BASIC cocycles (central nu); non-central nu is covered only by the separate
standalone toy noncentral_toy() at the bottom (K = Z/3, G = S_3, three levels Z/2 < Z/4 < Z/8), NOT by a full non-central tower.
The whole tower test is run for NSEEDS = 60 seeds (1000..1059); T6 (exhaustive over 384 conjugators) on the first 6.  alpha = triples (alpha^g, alpha^l, beta)
with alpha^g = alpha^l - d beta (loc: e_g(s) -> -beta(s) + e_l(s)); alpha^l = d s_E (H^2 vanishes since
M_Y is free, so all extensions here are split; the identities tested are literal cochain identities).

Tested:
 (T1) eta_*, inf, ^t are literal on triples:  eta_*(^s alpha) = ^{eta(s)} eta_* alpha,  inf(^r alpha)=^r inf alpha,
      eta_{D/E}eta_{C/D} = eta_{C/E} (weights multiply), inf o inf = inf, inf o eta_* = eta_* o inf.
 (T2) j: E_alpha(D/F) -> E_{eta alpha}(E/F), (k,s)->(eta k,s) is a homomorphism and E_{eta alpha} = j(E_alpha) K_E.
 (T3) inf and eta^* send cocycles to cocycles (full group-law check), nu_{inf_t phi} = nu_phi o eta.
 (T4) Lemma 6.7 (literal): eta_{C/E,*} alpha_C = ^{t eta(t')} inf_{C/E} alpha_E; and composition
      inf_{C/D,t'} o inf_{D/E,t} = inf_{C/E, t eta(t')} on cocycles, using the FULL formula (*) at both steps with t, t',
      gamma, gamma' != 1 (representatives built from the literal relations; gamma'' = eta(gamma') + gamma o rho verified
      literally on triples to be the C/E gamma; control N10).
 (T5) loc commutes with inf and eta^*; loc_{alpha_D}(inf_t phi^g) = ^{nu(t)} inf_t(loc phi^g), nu(t) = a*Sx(t)
      (NOT a*S(t): S(t) != Sx(t) on ~2/3 of seeds, where the wrong twist is rejected, control N6).
 (T6) injectivity on cohomology: ^b inf(phi) lies in the image of inflation iff b in G(A_E) (b ranges over
      G(A_D)); eta^* on the level-D cocycle set of X_{eta_* alpha_D}(E/F)_D, G(A_D) non-abelian with sign action:
      eta^*psi' ~ eta^*psi (conjugation by all g in G(A_D)) => psi' ~ psi, iff e is a unit mod 3 (eta^0 epi).
 (T7) formula (*) with gamma != 1 (representative eta_* alpha_D' = ^gamma ^t inf alpha_E, alpha'=alpha-d gamma,
      beta'=beta+gamma^g-gamma^l): f' = nu(gamma)^{-1} f o rho is a cocycle; loc rule with gamma != 1.
 (T8) pointwise product psi*phi, psi Z(G)-valued (Z(G)=Z/3), phi arbitrary: cocycle, nu multiplicative,
      inf_{D/E,t}(psi phi) = inf(psi) inf(phi) (gamma != 1, glob and loc), twisted group unchanged.
NONTRIVIAL TWIST: Gal acts on the Z/3 factor by (-1)^k and nu = a*Sx with Sx the signed coordinate sum, so nu(t) is central
but not Galois fixed (Sx(t) != 0 enforced) and the coboundary twist by nu(t) in the loc rule is non-trivial.
NEGATIVE CONTROLS: (N1) non-equivariant eta breaks j being a homomorphism; (N2) e=0 mod 3 makes eta^* non
injective and j non surjective on kernels; (N3) wrong weights e_{C/E} != e_{C/D} e_{D/E} break Lemma 6.7;
(N4) b in G(A_D) \\ G(A_E) breaks inflation-closure; (N5) loc without the beta-term breaks loc compat;
(N6) loc without the nu(t)-twist fails (twist non-trivial); (N7) gamma=1 formula on gamma != 1 representative fails;
(N10) composite without the gamma o rho term / with gamma=1 formulas fails; (N11) dropping nu(gamma)^{-1} breaks the
non-central cocycle; (N2') e=0 makes eta^* non-injective with non-central nu; (N8) product of non-central cocycles is not a cocycle; (N9) the reordering step fails for non-central f_psi.
"""
import itertools, random, sys

rng = random.Random(11)
NSEEDS = 60
STATS = {'seeds': 0, 'S_ne_Sx': 0, 'wrong_twist_rejected': 0}
P = 3
B = 8
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1
        print("FAIL:", m)
def neg(c, m):          # a negative control must FAIL the property; c is the property's truth value
    global fails
    if c:
        fails += 1
        print("NEGATIVE CONTROL DID NOT FIRE:", m)

# ---- S_8 x Z/3 coefficients
def pmul(p, q): return tuple(p[i] for i in q)
def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def psi(k): return tuple((i + k) % B for i in range(B))
ID = tuple(range(B))
def hmul(x, y): return (pmul(x[0], y[0]), (x[1] + y[1]) % P)
def hinv(x): return (pinv(x[0]), (-x[1]) % P)
def hact(k, x):          # Gal(C/F) acts by conjugation by the 8-cycle^k on S_8 and by (-1)^k on Z/3
    return (pmul(pmul(psi(k), x[0]), pinv(psi(k))), (x[1] * (-1) ** k) % P)

ALLPERMS = list(itertools.permutations(range(B)))
def centralizer(n):
    c = psi(n)
    return [p for p in ALLPERMS if pmul(p, c) == pmul(c, p)]
GA = {"E": centralizer(2), "D": centralizer(4), "C": ALLPERMS}
NLEV = {"E": 2, "D": 4, "C": 8}

# ---- points of T_X(A_Y): vectors of length N_X*8 over F_3, Gal(C/F) acting by (place shift, coordinate shift)
def vadd(x, y): return tuple((a + b) % P for a, b in zip(x, y))
def vneg(x): return tuple((-a) % P for a in x)
def vsub(x, y): return vadd(x, vneg(y))
def act(k, x):
    N = len(x) // B
    new = [0] * len(x)
    for i in range(N):
        for j in range(B):
            new[((i + k) % N) * B + (j + k) % B] = x[i * B + j]
    return tuple(new)
def S(x): return sum(x) % P
def Sx(x):               # signed coordinate sum; Sx(act(k,x)) = (-1)^k Sx(x), Sx(eta x) = e Sx(x): Galois-EQUIVARIANT character
    return sum((-1) ** (j % B) * v for i in range(len(x) // B) for j, v in enumerate(x[i * B:(i + 1) * B])) % P
def rand_pt(N, n):       # point of M_Y^{V}, Y with [Y:F]=n (period n in the coordinate index)
    return tuple(v for i in range(N) for v in [rng.randrange(P) for _ in range(n)] * (B // n))

# ---- eta and section
def eta(x, e, Nsrc):             # T_src -> T_{src/2}, places mod Nsrc//2, weights e (a function of source place)
    Ntar = Nsrc // 2
    new = [0] * (Ntar * B)
    for u in range(Nsrc):
        for j in range(B):
            new[(u % Ntar) * B + j] = (new[(u % Ntar) * B + j] + e(u) * x[u * B + j]) % P
    return tuple(new)
def section(y, e, Ntar):         # T_tar -> T_{2 tar}, eta o section = id when e is a unit
    Nsrc = 2 * Ntar
    new = [0] * (Nsrc * B)
    for u in range(Nsrc):
        inv = pow((2 * e(u)) % P, -1, P)
        for j in range(B):
            new[u * B + j] = (inv * y[(u % Ntar) * B + j]) % P
    return tuple(new)

# ---- triples alpha = (ag, al, beta); 2-cochains are dicts (s,s')->pt, beta dict s->pt, level n
def d1(s, n):
    return {(a, b): vsub(vadd(s[a], act(a, s[b])), s[(a + b) % n]) for a in range(n) for b in range(n)}
def tw(alpha, x, n):             # ^x alpha = (ag, al, beta + (x - sigma x))
    ag, al, be = alpha
    return (ag, al, {a: vadd(be[a], vsub(x, act(a, x))) for a in range(n)})
def inf_tr(alpha, n_old, n_new):
    ag, al, be = alpha
    return ({k: ag[(k[0] % n_old, k[1] % n_old)] for k in itertools.product(range(n_new), repeat=2)},
            {k: al[(k[0] % n_old, k[1] % n_old)] for k in itertools.product(range(n_new), repeat=2)},
            {a: be[a % n_old] for a in range(n_new)})
def map_tr(alpha, F):
    ag, al, be = alpha
    return ({k: F(v) for k, v in ag.items()}, {k: F(v) for k, v in al.items()}, {k: F(v) for k, v in be.items()})
def tr_eq(A, Bt): return A == Bt
def build_E():
    n = 2
    sE = {a: rand_pt(2, n) for a in range(n)}
    al = d1(sE, n)
    be = {a: rand_pt(2, n) for a in range(n)}
    dbe = d1(be, n)
    ag = {k: vsub(al[k], dbe[k]) for k in al}
    return sE, (ag, al, be)

# ---- cocycles as pairs (a, f); extension X_alpha with kernel in T_X; Gal order n
def phi_val(pair, x):
    a, f = pair
    k, s = x
    z, = [(f[s][1] + a * Sx(k)) % P]
    return (f[s][0], z)
def xmul(x, y, alpha_c, n):
    (k, s), (k2, s2) = x, y
    return (vadd(vadd(k, act(s, k2)), alpha_c[(s, s2)]), (s + s2) % n)
def is_cocycle(pair, alpha_c, n, N, nt=25):
    for _ in range(nt):
        for s in range(n):
            for s2 in range(n):
                x = (rand_pt(N, n), s); y = (rand_pt(N, n), s2)
                lhs = phi_val(pair, xmul(x, y, alpha_c, n))
                rhs = hmul(phi_val(pair, x), hact(s, phi_val(pair, y)))
                if lhs != rhs: return False
    return True
def nu_s(a, s):  # (id, a Sx(s)): central but NOT Galois-fixed (Gal acts on Z/3 by sign), sigma(nu(k)) = nu(sigma k)
    return (ID, (a * Sx(s)) % P)

def pair_E(a, sE, m, b=None):    # f^l = nu(s_E) h, h(g^k) = psi(g)^{4k} (m in {0,1}); optional conj by b in G(A_E)
    f = {}
    for s in range(2):
        h = (psi(4 * m * s), 0)
        f[s] = hmul(nu_s(a, sE[s]), h)
    if b is not None:
        bb = (b, 0)
        f = {s: hmul(hmul(bb, f[s]), hinv(hact(s, bb))) for s in f}
    return (a, f)
def loc_pair(pair, beta, n):     # glob -> 2:  f_2 = nu(beta) f_g
    a, f = pair
    return (a, {s: hmul(nu_s(a, beta[s]), f[s]) for s in range(n)})
def inf_pair_g(pair, gam, n_old, n_new, e):   # formula (*): (nu o eta, sigma -> nu(gamma(sigma))^{-1} f(rho sigma))
    a, f = pair
    return ((a * e) % P, {s: hmul(hinv(nu_s(a, gam[s])), f[s % n_old]) for s in range(n_new)})
def pprod(p, q, n):      # pointwise product of cocycles: nu = nu_p nu_q (additive in Z/3), f = f_p f_q
    return ((p[0] + q[0]) % P, {s: hmul(p[1][s], q[1][s]) for s in range(n)})
def inf_pair(pair, n_old, n_new, e):     # inf then eta^*: (a, f) -> (a*e, f o rho)   [t enters only via representatives]
    a, f = pair
    return ((a * e) % P, {s: f[s % n_old] for s in range(n_new)})

def main(seed):
    global rng
    rng = random.Random(seed)
    STATS['seeds'] += 1
    # weights: e_{D/E} = eDE, e_{C/D} = eCD constant (mod 3); e_{C/E} = product
    eDE, eCD = 2, 2
    eCE = (eDE * eCD) % P
    f_DE = lambda u: eDE; f_CD = lambda u: eCD
    sE, aE = build_E()
    aEg, aEl, bE = aE
    # ---------------- level D representative:  eta_* alpha_D = ^t inf alpha_E
    t = rand_pt(2, 4)                                   # t in T_E(A_D)
    while Sx(t) == 0: t = rand_pt(2, 4)                 # so that nu(t) = a Sx(t) is NOT Galois fixed (odd sigma)
    STATS['S_ne_Sx'] += (S(t) != Sx(t))
    infE = inf_tr(aE, 2, 4)
    target = tw(infE, t, 4)
    secD = lambda y: section(y, f_DE, 2)
    aD = map_tr(target, secD)                           # triple of cochains with values in T_D(A_D)
    etaD = lambda x: eta(x, f_DE, 4)
    check(tr_eq(map_tr(aD, etaD), target), "T1: eta_* alpha_D = ^t inf alpha_E (literal)")
    agD, alD, bD = aD
    dbD = d1(bD, 4)
    check(all(agD[k] == vsub(alD[k], dbD[k]) for k in agD), "alpha^g = alpha^l - d beta at level D")
    # T1 equivariance eta_*(^s alpha) = ^{eta s} eta_* alpha, inf(^r alpha) = ^r inf alpha
    sD = rand_pt(4, 4)
    check(tr_eq(map_tr(tw(aD, sD, 4), etaD), tw(map_tr(aD, etaD), etaD(sD), 4)), "T1: eta_*(^s a)=^{eta s} eta_* a")
    # r in T_E(A_E) so that ^r a_E is a level-E triple
    rE = rand_pt(2, 2)
    check(tr_eq(inf_tr(tw(aE, rE, 2), 2, 4), tw(inf_tr(aE, 2, 4), rE, 4)), "T1: inf(^r a)=^r inf a")
    # T2: j homomorphism and surjectivity onto E_{eta alpha}
    ok = True
    for _ in range(40):
        x = (rand_pt(4, 4), rng.randrange(4)); y = (rand_pt(4, 4), rng.randrange(4))
        lhs = (etaD(xmul(x, y, alD, 4)[0]), (x[1] + y[1]) % 4)
        eal = {k: etaD(v) for k, v in alD.items()}
        rhs = xmul((etaD(x[0]), x[1]), (etaD(y[0]), y[1]), eal, 4)
        ok &= (lhs == rhs)
    check(ok, "T2: j=(eta,id) homomorphism E_alpha(D/F) -> E_{eta alpha}(E/F)")
    ok = all(etaD(secD(y)) == y for y in [rand_pt(2, 4) for _ in range(30)])
    check(ok, "T2: eta o s = id (eta onto on points): E_{eta alpha} = j(E_alpha) K_E")
    # N1: non-equivariant eta breaks homomorphism
    bad = lambda x: eta(x, lambda u: 1 + (u % 2), 4)
    okbad = True
    for _ in range(40):
        x = (rand_pt(4, 4), rng.randrange(4)); y = (rand_pt(4, 4), rng.randrange(4))
        lhs = (bad(xmul(x, y, alD, 4)[0]), (x[1] + y[1]) % 4)
        eal = {k: bad(v) for k, v in alD.items()}
        rhs = xmul((bad(x[0]), x[1]), (bad(y[0]), y[1]), eal, 4)
        okbad &= (lhs == rhs)
    neg(okbad, "N1: non-equivariant eta must break j being a homomorphism")
    # N2: e = 0 -> eta not onto
    z_eta = lambda x: eta(x, lambda u: 0, 4)
    neg(any(z_eta(rand_pt(4, 4)) != tuple([0] * 16) for _ in range(3)), "N2: e=0 eta is the zero map (not onto)")

    # ---------------- gamma != 1 representative: eta_* alpha_D' = ^gamma(^t inf alpha_E), gamma=(gamma^g,gamma^l) in T_E(A_D)-valued
    def rand_gam():
        while True:
            g_ = {a: rand_pt(2, 4) for a in range(4)}
            if Sx(g_[1]) and Sx(g_[3]): return g_
    gamg, gaml = rand_gam(), rand_gam()
    dgg, dgl = d1(gamg, 4), d1(gaml, 4)
    tg, tl, tb = target
    target2 = ({k: vsub(tg[k], dgg[k]) for k in tg}, {k: vsub(tl[k], dgl[k]) for k in tl},
               {a: vadd(tb[a], vsub(gamg[a], gaml[a])) for a in range(4)})        # alpha' = alpha - d gamma ; beta' = beta + gamma^g - gamma^l
    aD2 = map_tr(target2, secD)
    check(tr_eq(map_tr(aD2, etaD), target2), "T1: eta_* alpha_D' = ^gamma ^t inf alpha_E (literal, gamma != 1)")
    agD2, alD2, bD2 = aD2
    dbD2 = d1(bD2, 4)
    check(all(agD2[k] == vsub(alD2[k], dbD2[k]) for k in agD2), "alpha^g' = alpha^l' - d beta' (gamma != 1)")
    # ---------------- T3, T5: cocycles
    for a in (1, 2):
        for m in (0, 1):
            for b in [None, rng.choice(GA["E"])]:
                phl = pair_E(a, sE, m, b)                               # loc (E_2) cocycle on X_{alpha^l_E}
                check(is_cocycle(phl, aEl, 2, 2), "E-level loc cocycle")
                # glob cocycle = loc^*: f_g = nu(beta)^{-1} f_2
                phg = (a, {s: hmul(hinv(nu_s(a, bE[s])), phl[1][s]) for s in range(2)})
                check(is_cocycle(phg, aEg, 2, 2), "E-level glob cocycle (loc^*)")
                check(loc_pair(phg, bE, 2) == phl, "loc o loc^* = id (E level)")
                # inf_{D/E,t} on glob and loc
                ig = inf_pair(phg, 2, 4, eDE); il = inf_pair(phl, 2, 4, eDE)
                check(is_cocycle(ig, agD, 4, 4), "T3: inf_{D/E,t} phi^g cocycle on X_{alpha^g_D}")
                check(is_cocycle(il, alD, 4, 4), "T3: inf_{D/E,t} phi^l cocycle on X_{alpha^l_D}")
                check(ig[0] == (a * eDE) % P, "T3: nu_{inf phi} = nu o eta  (exponent a*e)")
                # T5: loc_{alpha_D}(inf_t phi^g) = ^{nu(t)} inf_t(loc phi^g); nu(t) central but NOT Gal-fixed (sign action), so the twist is non-trivial
                lhs = loc_pair(ig, bD, 4)
                g = (ID, (a * Sx(t)) % P)           # nu(t) = a*Sx(t): the model's nu, NOT a*S(t)
                gw = (ID, (a * S(t)) % P)           # the WRONG twist (S instead of Sx)
                rhs = (il[0], {s: hmul(hmul(g, il[1][s]), hinv(hact(s, g))) for s in range(4)})
                check(lhs == rhs, "T5: loc(inf_t phi) = ^{nu(t)} inf_t(loc phi)")
                # N5: wrong loc (no beta term) fails
                wrong = (ig[0], dict(ig[1]))
                if any(Sx(bD[s_]) for s_ in range(4)):      # non-degenerate beta (a*Sx(beta) != 0 somewhere)
                    neg(wrong == rhs, "N5: loc without the beta-term must not match")
                # ---- gamma != 1: formula (*) with the nu(gamma)^{-1} term; same t
                ig2 = inf_pair_g(phg, gamg, 2, 4, eDE); il2 = inf_pair_g(phl, gaml, 2, 4, eDE)
                check(is_cocycle(ig2, agD2, 4, 4), "T7: (*) with gamma != 1 is a cocycle on X_{alpha^g_D'}")
                check(is_cocycle(il2, alD2, 4, 4), "T7: (*) with gamma != 1 is a cocycle on X_{alpha^l_D'}")
                check(ig2[0] == (a * eDE) % P, "T7: nu_{inf_t phi} = nu o eta with gamma != 1")
                # N7: dropping the nu(gamma)^{-1} term (i.e. using the gamma=1 formula on this representative) must fail
                if any(Sx(dgg[k_]) for k_ in dgg):          # nu(d gamma^g) != 0 somewhere (non-degenerate gamma)
                    neg(is_cocycle(inf_pair(phg, 2, 4, eDE), agD2, 4, 4, nt=6), "N7: gamma=1 formula on gamma != 1 representative")
                # loc rule with gamma != 1 and non-Gal-fixed nu(t)
                lhs3 = loc_pair(ig2, bD2, 4)
                rhs3 = (il2[0], {s: hmul(hmul(g, il2[1][s]), hinv(hact(s, g))) for s in range(4)})
                check(lhs3 == rhs3, "T7: loc(inf_t phi) = ^{nu(t)} inf_t(loc phi) with gamma != 1")
                if S(t) != Sx(t):
                    # N6 (wrong twist a*S(t)): must be REJECTED on every seed where S(t) != Sx(t)
                    rhs_w = (il[0], {s: hmul(hmul(gw, il[1][s]), hinv(hact(s, gw))) for s in range(4)})
                    rhs3_w = (il2[0], {s: hmul(hmul(gw, il2[1][s]), hinv(hact(s, gw))) for s in range(4)})
                    neg(lhs == rhs_w, "N6: loc rule with the wrong twist a*S(t) (S(t) != Sx(t)), gamma=1")
                    neg(lhs3 == rhs3_w, "N6: loc rule with the wrong twist a*S(t) (S(t) != Sx(t)), gamma != 1")
                # N6: the twist is genuinely non-trivial (non-Galois-fixed nu(t)): omitting it must fail
                neg(lhs == il, "N6: loc without the ^{nu(t)} twist must not match (gamma=1)")
                neg(lhs3 == il2, "N6: loc without the ^{nu(t)} twist must not match (gamma != 1)")
                neg(g == hact(1, g), "N6: nu(t) is Galois-fixed (twist would be trivial)")
                # ---- T8: pointwise product psi*phi, psi Z(G)-valued (here Z(G) = Z/3 central), phi arbitrary, via (*) with gamma != 1
                for b0 in (1, 2):
                    psl = pair_E(b0, sE, 0)                                           # Z(G)-valued cocycle on X_{alpha^l_E}
                    psg = (b0, {s: hmul(hinv(nu_s(b0, bE[s])), psl[1][s]) for s in range(2)})
                    check(all(psl[1][s][0] == ID for s in range(2)), "T8: psi is Z(G)-valued")
                    for (Pc, Pf, ag_E, ag_D, gm, nm) in ((psl, phl, aEl, alD2, gaml, "loc"), (psg, phg, aEg, agD2, gamg, "glob")):
                        pr = pprod(Pc, Pf, 2)
                        check(is_cocycle(pr, ag_E, 2, 2), "T8: psi*phi is a cocycle at level E (" + nm + ")")
                        check(pr[0] == (Pc[0] + Pf[0]) % P, "T8: nu_{psi phi} = nu_psi nu_phi")
                        lhs8 = inf_pair_g(pr, gm, 2, 4, eDE)
                        rhs8 = pprod(inf_pair_g(Pc, gm, 2, 4, eDE), inf_pair_g(Pf, gm, 2, 4, eDE), 4)
                        check(lhs8 == rhs8, "T8: inf_{D/E,t}(psi phi) = inf_{D/E,t}(psi) inf_{D/E,t}(phi) (" + nm + ", gamma != 1)")
                        check(is_cocycle(lhs8, ag_D, 4, 4, nt=6), "T8: the product of inflations is a cocycle at level D (" + nm + ")")
                        # twisted-group compatibility: Ad(psi(e) phi(e)) = Ad(phi(e)) since psi(e) is central
                        tw_ok = True
                        for sg in range(4):
                            for x in rng.sample(GA["D"], 4):
                                xx = (x, rng.randrange(P))
                                cj = lambda u, y: hmul(hmul(u, y), hinv(u))
                                tw_ok &= cj(lhs8[1][sg], xx) == cj(inf_pair_g(Pf, gm, 2, 4, eDE)[1][sg], xx)
                        check(tw_ok, "T8: Ad(inf(psi phi)(e)) = Ad(inf(phi)(e)): twisted group unchanged (" + nm + ")")
                # eta^* and inf commute with loc individually
                # inf: loc_{inf alpha_E}(inf phi) = inf(loc phi)
                ibE = {s: bE[s % 2] for s in range(4)}
                check(loc_pair((a, {s: phg[1][s % 2] for s in range(4)}), ibE, 4) == (a, {s: phl[1][s % 2] for s in range(4)}),
                      "T5: inf o loc = loc o inf")
                # eta^*: loc_alpha(eta^*psi) = eta^* loc_{eta alpha}(psi): psi on X_{eta alpha_D} (glob), then eta^*
                etabD = {s: etaD(bD[s]) for s in range(4)}
                # psi on X_{eta alpha_D}(E/F), pair (a, f); eta^*psi = (a*e, f)
                lhs2 = loc_pair((((a * eDE) % P), ig[1]), bD, 4)          # loc_{alpha_D}(eta^* psi), nu o eta = a*e
                rhs2 = (((a * eDE) % P), {s: hmul(nu_s(a, etabD[s]), ig[1][s]) for s in range(4)})  # eta^*(loc_{eta alpha}(psi))
                check(lhs2 == rhs2, "T5: eta^* o loc_{eta a} = loc_a o eta^*  (nu(eta beta) = (nu o eta)(beta))")
    # ---------------- T4: level C
    tp = rand_pt(4, 8)                                  # t' in T_D(A_C)
    infD = inf_tr(aD, 4, 8)
    secC = lambda y: section(y, f_CD, 4)
    aC = map_tr(tw(infD, tp, 8), secC)
    etaCD = lambda x: eta(x, f_CD, 8)
    check(tr_eq(map_tr(aC, etaCD), tw(infD, tp, 8)), "T4: eta_{C/D,*} alpha_C = ^{t'} inf alpha_D (literal)")
    etaCE = lambda x: etaD(etaCD(x))
    x_tot = vadd(t, etaD(tp))
    lhs = map_tr(aC, etaCE)
    rhs = tw(inf_tr(aE, 2, 8), x_tot, 8)
    check(tr_eq(lhs, rhs), "T4 (Lemma 6.7 literal): eta_{C/E,*}alpha_C = ^{t eta(t')} inf_{C/E} alpha_E")
    # N3: wrong total weights
    etaCEbad = lambda x: eta(eta(x, f_CD, 8), lambda u: (eDE + 1) % P, 4)
    neg(tr_eq(map_tr(aC, etaCEbad), rhs), "N3: wrong weights break Lemma 6.7")
    # inf o inf = inf and inf o eta = eta o inf on triples
    check(tr_eq(inf_tr(inf_tr(aE, 2, 4), 4, 8), inf_tr(aE, 2, 8)), "T1: inf o inf = inf")
    check(tr_eq(inf_tr(map_tr(aD, etaD), 4, 8), map_tr(inf_tr(aD, 4, 8), etaD)), "T1: inf o eta_* = eta_* o inf")
    # ---- composition on cocycles with the FULL formula (*) at both steps (t, t', gamma, gamma' all non-trivial):
    #   inf_{C/D,t'}(nu,f) = (nu eta_CD, s -> nu(gamma'(s))^{-1} f(rho s)),  levels E(2) < D(4) < C(8).
    # Representatives are built from the literal relations
    #   eta_{D/E,*} alpha_D' = ^gamma ^t inf alpha_E            (aD2 above, gamma = (gamg, gaml)),
    #   eta_{C/D,*} alpha_C' = ^gamma' ^t' inf alpha_D'         (built here),
    # and the claim composes to inf_{C/E, t eta(t')} computed from the INDEPENDENT relation
    #   eta_{C/E,*} alpha_C' = ^gamma'' ^{t eta(t')} inf_{C/E} alpha_E   with gamma'' = eta(gamma') + gamma o rho
    # which is verified literally on triples (so gamma'' is the gamma of the C/E step; uniqueness by Cor. 6.5 / h-torsor-stabilizer).
    def twg(alpha, gg, gl, n):                  # ^gamma alpha = (ag - d gg, al - d gl, be + gg - gl)
        ag, al, be = alpha
        dg, dl = d1(gg, n), d1(gl, n)
        return ({k: vsub(ag[k], dg[k]) for k in ag}, {k: vsub(al[k], dl[k]) for k in al},
                {a_: vadd(be[a_], vsub(gg[a_], gl[a_])) for a_ in range(n)})
    def rand_gam8():
        while True:
            g_ = {a_: rand_pt(4, 8) for a_ in range(8)}
            if all(Sx(g_[a_]) for a_ in (1, 3, 5, 7)): return g_
    gp_g, gp_l = rand_gam8(), rand_gam8()          # gamma' in T_D(A_C)-valued 1-cochains
    tgtC = twg(tw(inf_tr(aD2, 4, 8), tp, 8), gp_g, gp_l, 8)
    aC2 = map_tr(tgtC, secC)
    check(tr_eq(map_tr(aC2, etaCD), tgtC), "T4: eta_{C/D,*} alpha_C' = ^gamma' ^t' inf alpha_D' (literal, gamma' != 1)")
    agC2, alC2, bC2 = aC2
    check(all(agC2[k] == vsub(alC2[k], d1(bC2, 8)[k]) for k in agC2), "alpha^g = alpha^l - d beta at level C (gamma' != 1)")
    gpp_g = {s_: vadd(etaD(gp_g[s_]), gamg[s_ % 4]) for s_ in range(8)}      # gamma'' = eta(gamma') + gamma o rho
    gpp_l = {s_: vadd(etaD(gp_l[s_]), gaml[s_ % 4]) for s_ in range(8)}
    rhsCE = twg(tw(inf_tr(aE, 2, 8), x_tot, 8), gpp_g, gpp_l, 8)
    check(tr_eq(map_tr(aC2, etaCE), rhsCE), "T4: eta_{C/E,*} alpha_C' = ^{gamma''} ^{t eta(t')} inf_{C/E} alpha_E (literal)")
    neg(tr_eq(map_tr(aC2, etaCE), twg(tw(inf_tr(aE, 2, 8), x_tot, 8),
        {s_: etaD(gp_g[s_]) for s_ in range(8)}, {s_: etaD(gp_l[s_]) for s_ in range(8)}, 8)),
        "N10: gamma'' without the gamma o rho term is not the C/E gamma")
    for a in (1, 2):
        for m in (0, 1):
            ph_l = pair_E(a, sE, m, rng.choice(GA["E"]))
            ph_g = (a, {s_: hmul(hinv(nu_s(a, bE[s_])), ph_l[1][s_]) for s_ in range(2)})
            for (ph_, gD, gC, gCE, aDx, aCx, nm) in ((ph_g, gamg, gp_g, gpp_g, agD2, agC2, "glob"),
                                                    (ph_l, gaml, gp_l, gpp_l, alD2, alC2, "loc")):
                i1 = inf_pair_g(ph_, gD, 2, 4, eDE)
                i2 = inf_pair_g(i1, gC, 4, 8, eCD)
                direct = inf_pair_g(ph_, gCE, 2, 8, eCE)
                check(i2 == direct, "T4: inf_{C/D,t'} o inf_{D/E,t} = inf_{C/E,t eta(t')} via (*) (gamma,gamma' != 1, %s)" % nm)
                check(is_cocycle(i1, aDx, 4, 4, nt=6), "T4: inf_{D/E,t} phi is a cocycle on X_{alpha_D'} (%s)" % nm)
                check(is_cocycle(i2, aCx, 8, 8, nt=2), "T4: composite is a cocycle on X_{alpha_C'} (%s)" % nm)
                check(is_cocycle(direct, aCx, 8, 8, nt=2), "T4: inf_{C/E} is a cocycle on X_{alpha_C'} (%s)" % nm)
                # negative controls: drop gamma o rho (=> not the C/E formula) or use gamma=1 formulas
                wrong = inf_pair_g(ph_, {s_: etaD(gC[s_]) for s_ in range(8)}, 2, 8, eCE)
                if any(Sx(gD[s_ % 4]) for s_ in range(8)):
                    neg(i2 == wrong, "N10: composite != inf_{C/E} with gamma''=eta(gamma') only (%s)" % nm)
                if any(Sx(gCE[s_]) for s_ in range(8)):
                    neg(i2 == inf_pair(ph_, 2, 8, eCE), "N10: composite != gamma=1 formula (%s)" % nm)
        # norm transitivity of the character-lattice maps, mod 3 and over Z
    # eta^0 composition over Z on lattices Z[V_E] -> Z[V_D] -> Z[V_C] with non-constant local degrees
    eD = {u: rng.randint(1, 3) for u in range(4)}
    eC = {c: rng.randint(1, 3) for c in range(8)}
    def lat_DE(w): return {u: eD[u] for u in range(4) if u % 2 == w}
    def lat_CD(u): return {c: eC[c] for c in range(8) if c % 4 == u}
    def lat_CE(w): return {c: eC[c] * eD[c % 4] for c in range(8) if c % 2 == w}
    for w in range(2):
        comp = {}
        for u, cu in lat_DE(w).items():
            for c, cc in lat_CD(u).items():
                comp[c] = comp.get(c, 0) + cu * cc
        check(comp == lat_CE(w), "norm transitivity of character maps over Z")
    check(all(len(lat_DE(w)) > 0 and all(v > 0 for v in lat_DE(w).values()) for w in range(2)),
          "character map Z[V_E]->Z[V_D] injective (disjoint supports, positive weights) => eta^0 epi")
    # ---------------- T8 negative controls: psi NOT central
    # Gamma = Z/2 acting on S_8 by conjugation by the involution tau; 1-cocycles f(1)=x tau x^{-1} tau^{-1} (coboundaries of non-central x)
    tau = (1, 0, 2, 3, 4, 5, 6, 7)
    def tact(x): return pmul(pmul(tau, x), pinv(tau))
    def is_c1(f): return pmul(f, tact(f)) == ID
    prod_cocycle = []
    for _ in range(40):
        x, y = rng.choice(ALLPERMS), rng.choice(ALLPERMS)
        f1 = pmul(x, pinv(tact(x))); f2 = pmul(y, pinv(tact(y)))
        check(is_c1(f1) and is_c1(f2), "N8 setup: f1, f2 are 1-cocycles")
        prod_cocycle.append(is_c1(pmul(f1, f2)))
    neg(all(prod_cocycle), "N8: pointwise product of two non-central S_8-valued cocycles is (in general) not a cocycle")
    reorder = []
    for _ in range(40):
        a1, b1, f1, f2 = (rng.choice(ALLPERMS) for _ in range(4))
        A, Bb, F1, F2 = (a1, 0), (b1, 0), (f1, 0), (f2, 0)
        lhs_ = hmul(hinv(hmul(A, Bb)), hmul(F1, F2))                 # (nu_psi nu_phi)(gamma)^{-1} f_psi f_phi
        rhs_ = hmul(hmul(hinv(A), F1), hmul(hinv(Bb), F2))           # [nu_psi(gamma)^{-1} f_psi][nu_phi(gamma)^{-1} f_phi]
        reorder.append(lhs_ == rhs_)
    neg(all(reorder), "N9: the reordering step of the product argument fails when f_psi is not central")
    if STATS['seeds'] > 6: return          # T6 (exhaustive over |G(A_D)|=384 conjugators) is seed-light: run on the first 6 seeds
    # ---------------- T6 injectivity
    ph = pair_E(1, sE, 1, rng.choice(GA["E"]))
    infph = inf_pair(ph, 2, 4, 1)
    def is_inflated(f): return all(f[s] == f[s % 2] for s in range(4))
    conj_ok = True
    for b in GA["D"]:
        bb = (b, 0)
        f2 = {s: hmul(hmul(bb, infph[1][s]), hinv(hact(s, bb))) for s in range(4)}
        infl = is_inflated(f2)
        conj_ok &= (infl == (b in set(GA["E"])))
    check(conj_ok, "T6: ^b inf(phi) is inflated  <=>  b in G(A_E)  (so inf injective on H^1)")
    check(len(GA["D"]) > len(GA["E"]), "G(A_D) strictly larger than G(A_E) in the model (nontrivial test)")
    # eta^* on cocycles of X_{eta_* alpha_D}(E/F)_D (level-D Galois group, G(A_D) = Cent(psi^4) x Z/3 non-abelian, sign action):
    # eta^*(nu,f) = (nu o eta, f).  Injectivity on H^1: eta^* psi' ~ eta^* psi over G(A_D)  =>  psi' ~ psi.
    sEta = {s: sE[s % 2] for s in range(4)}
    alEta = inf_tr(aE, 2, 4)[1]
    def psi_D(a, m): return (a, {s: hmul(nu_s(a, sEta[s]), (psi(4 * m * s), 0)) for s in range(4)})
    Psi0 = [(a, m) for a in range(P) for m in (0, 1)]
    for (a, m) in Psi0:
        check(is_cocycle(psi_D(a, m), alEta, 4, 2, nt=6), "T6: level-D source cocycle on X_{eta_* alpha_D}")
    def conjp(pr, g):
        gg = (g, 0)
        return (pr[0], {s: hmul(hmul(gg, pr[1][s]), hinv(hact(s, gg))) for s in range(4)})
    def eta_star(pr, e): return ((pr[0] * e) % P, pr[1])
    for e in (1, 2):
        hits = nontriv = 0
        for (a1, m1) in Psi0:
            for (a2, m2) in Psi0:
                for g in GA["D"]:
                    src, tgt = psi_D(a1, m1), psi_D(a2, m2)
                    if eta_star(tgt, e) == conjp(eta_star(src, e), g):
                        hits += 1; nontriv += (g != ID)
                        check(tgt == conjp(src, g), "T6: eta^* injective on H^1 (e=%d): eta^*psi' = ^g eta^*psi => psi' = ^g psi" % e)
        check(hits > 0 and nontriv > 0, "T6: eta^* injectivity test is non-vacuous (hits with g != 1 exist)")
    # (the pair (nu,f) remembers a through f here, so the e=0 failure is visible on nu o eta alone:)
    neg(len({(a * 0) % P for a in range(P)}) == P, "N2: e=0 mod 3: nu -> nu o eta is not injective")
    # N4 included above: elements b in G(A_D)\G(A_E) are non-inflated
    # functoriality in G / products: apply a hom G -> G x G diagonal is componentwise (pairs are componentwise)

# ======================================================================================================
# NON-CENTRAL nu: focused standalone toy (scope stated honestly: single K = Z/3, G = S_3 only; it is NOT
# a full non-central tower with S_8/places).  Levels Gamma_Y = Z/n (n = 2, 4, 8) with Gamma_Y -> Gamma_E
# the reductions; kernel K_Y = Z/3 with generator s acting by (-1)^s; G(A_Y) = S_3 with trivial Galois action.  Extension X_alpha = {(k,s)}, (k,s)(k',s') = (k+(-1)^s k'+alpha(s,s'), s+s').
# A cocycle is (nu,f), nu(k) = c^{m k} with the 3-cycle c (image A_3: NOT central, S_3 has trivial centre) and f:Z/n -> S_3.
# eta_{Y/Y'} = multiplication by e (unit mod 3, Galois-equivariant); alpha_Y is built from
#   eta alpha_D = inf alpha_E - d gamma  (alpha_E = 0),  i.e.  alpha_D = e^{-1}(-d gamma),
# so the relation eta_* alpha_D = ^gamma inf alpha_E has non-trivial gamma.  Tested with EXHAUSTIVE cocycle identities:
#  (NC1) formula (*) inf_{D/E,gamma}(nu,f) = (nu eta, s -> nu(gamma(s))^{-1} f(rho s)) is a cocycle on X_{alpha_D};
#  (NC2) representative change gamma -> gamma + eta(delta): the formula changes f by nu(eta delta)^{-1} on the LEFT, i_delta
#        carries one cocycle to the other (non-commuting values: the order matters, control N11);
#  (NC3) composition E < D < C of two (*)-steps equals the (*)-step with gamma'' = eta(gamma') + gamma o rho;
#  (NC4) eta^* injective on H^1 via Ad_g (g in S_3 non-central, hits with g != 1, nu != 1), and fails for e = 0 (N2').
# ======================================================================================================
def noncentral_toy():
    c = (1, 2, 0); tau0 = (1, 0, 2); I3 = (0, 1, 2)
    S3 = list(itertools.permutations(range(3)))
    def cp(p, k):
        r = I3
        for _ in range(k % 3): r = pmul(r, p)
        return r
    def ga(s, g):                     # Gamma acts trivially on G(A) = S_3 (so (R) forces f(s) to INVERT nu: f(s) reflection, non-commuting with nu)
        return g
    def sgn(s): return 1 if s % 2 == 0 else -1
    def mulX(x, y, al, n):
        (k, s), (k2, s2) = x, y
        return ((k + sgn(s) * k2 + al[(s % n, s2 % n)]) % 3, (s + s2) % n)
    def d1k(g, n):                    # (d gamma)(a,b) = gamma(a) + (-1)^a gamma(b) - gamma(a+b)
        return {(a, b): (g[a] + sgn(a) * g[b] - g[(a + b) % n]) % 3 for a in range(n) for b in range(n)}
    def is_cocycle_nc(m, f, al, n, e_pull=1):
        # phi(k,s) = c^{m k} f(s) (m already includes any eta-pullback), brute force over ALL pairs
        phi = lambda x: pmul(cp(c, m * x[0]), f[x[1]])
        X = [(k, s) for k in range(3) for s in range(n)]
        for x in X:
            for y in X:
                if phi(mulX(x, y, al, n)) != pmul(phi(x), ga(x[1], phi(y))): return False
        return True
    def all_cocycles(al, n):
        out = []
        for m in range(3):
            for fv in itertools.product(S3, repeat=n - 1):
                f = {0: I3}; f.update({i + 1: fv[i] for i in range(n - 1)})
                if is_cocycle_nc(m, f, al, n): out.append((m, f))
        return out
    inv3 = {1: 1, 2: 2}
    def level(e, n_new, n_old, gam, al_old):   # alpha_new = e^{-1}(inf alpha_old - d gamma)
        dg = d1k(gam, n_new)
        return {(a, b): (inv3[e] * (al_old[(a % n_old, b % n_old)] - dg[(a, b)])) % 3 for a in range(n_new) for b in range(n_new)}
    def inf_nc(m, f, gam, n_new, n_old):       # (*): (nu eta, s -> nu(gamma(s))^{-1} f(rho s)); returns (m*e-less pair; eta applied by caller)
        return {s: pmul(pinv(cp(c, m * gam[s])), f[s % n_old]) for s in range(n_new)}
    alE = {(a, b): 0 for a in range(2) for b in range(2)}
    nunit = 0
    for e1, e2 in ((1, 1), (2, 1), (2, 2), (1, 2)):
        gam = {0: 0}; gam.update({i: rng.randrange(1, 3) for i in range(1, 4)})
        alD = level(e1, 4, 2, gam, alE)
        # alpha_D is a 2-cocycle (it is a coboundary image) and normalised
        cocE = all_cocycles(alE, 2)
        check(len(cocE) > 3 and any(m != 0 and f[1] != I3 for m, f in cocE), "NC: level-E cocycle set non-trivial (nu non-central, f(s) a reflection)")
        for (m, f) in cocE:
            check(m == 0 or pmul(cp(c, 1), I3) != I3, "NC: nu non-trivial")
            fD = inf_nc(m, f, gam, 4, 2)
            check(is_cocycle_nc((m * e1) % 3, fD, alD, 4), "NC1: (*) with non-central nu, gamma != 1 is a cocycle on X_{alpha_D}")
            if m != 0:
                nunit += 1
                # N11: wrong order f * nu(gamma)^{-1} (right multiplication) is not a cocycle in general
        bad = 0; noncomm = 0
        for (m, f) in cocE:
            if m == 0: continue
            fw = {s: pmul(cp(c, m * gam[s]), f[s % 2]) for s in range(4)}          # missing inverse: nu(gamma) f
            bad += (not is_cocycle_nc((m * e1) % 3, fw, alD, 4))
            noncomm += any(pmul(pinv(cp(c, m * gam[s])), f[s % 2]) != pmul(f[s % 2], pinv(cp(c, m * gam[s]))) for s in range(4))
        check(bad > 0, "N11: dropping the inverse (nu(gamma) f instead of nu(gamma)^{-1} f) breaks the cocycle property (e=%d)" % e1)
        check(noncomm > 0, "NC: nu(gamma)^{-1} f(rho s) != f(rho s) nu(gamma)^{-1} for some cocycle (values genuinely non-commuting) (e=%d)" % e1)
        # NC2: representative change delta: K_D-valued (delta(0)=0): alpha_D' = alpha_D - d delta, gamma' = gamma + eta delta = gamma + e1*delta
        dl = {0: 0}; dl.update({i: rng.randrange(1, 3) for i in range(1, 4)})
        alD2 = {k: (alD[k] - d1k(dl, 4)[k]) % 3 for k in alD}
        gam2 = {s: (gam[s] + e1 * dl[s]) % 3 for s in range(4)}
        check(all(alD2[k] == level(e1, 4, 2, gam2, alE)[k] for k in alD2), "NC2: alpha_D' = e^{-1}(-d(gamma+eta delta))")
        for (m, f) in cocE:
            f1, f2 = inf_nc(m, f, gam, 4, 2), inf_nc(m, f, gam2, 4, 2)
            m4 = (m * e1) % 3
            check(is_cocycle_nc(m4, f2, alD2, 4), "NC2: (*) is a cocycle for the other representative")
            # i_delta : (k,s) -> (k + delta(s), s) from X_{alpha_D} to X_{alpha_D'} ; phi' o i_delta = phi
            ok = True
            for k in range(3):
                for s in range(4):
                    ph = pmul(cp(c, m4 * k), f1[s])
                    phi2_i = pmul(cp(c, m4 * (k + dl[s])), f2[s])
                    ok &= (ph == phi2_i)
            check(ok, "NC2: phi' o i_delta = phi (representative independence, non-commuting values)")
        # NC3: composition E < D < C (Z/2 < Z/4 < Z/8)
        gp = {0: 0}; gp.update({i: rng.randrange(1, 3) for i in range(1, 8)})
        alC = level(e2, 8, 4, gp, alD)
        gpp = {s: (e2 * 0 + e1 * gp[s] + gam[s % 4]) % 3 for s in range(8)}     # gamma'' = eta_{DE}(gamma') + gamma o rho
        alC_direct = level((e1 * e2) % 3, 8, 2, gpp, alE)
        check(alC == alC_direct, "NC3: alpha_C = (e e')^{-1}(inf alpha_E - d gamma'')  (gamma'' = eta gamma' + gamma rho)")
        nno = 0
        for (m, f) in cocE:
            m4 = (m * e1) % 3; m8 = (m4 * e2) % 3
            fD = inf_nc(m, f, gam, 4, 2)
            fC = inf_nc(m4, fD, gp, 8, 4)
            fdir = inf_nc(m, f, gpp, 8, 2)
            check(fC == fdir, "NC3: composite of two (*)-steps = (*) with gamma'' (non-central nu)")
            check(is_cocycle_nc(m8, fC, alC, 8), "NC3: composite is a cocycle on X_{alpha_C} (non-central nu)")
            fno = inf_nc(m, f, {s: gam[s % 4] for s in range(8)}, 8, 2)
            if m != 0 and any(gp[s] for s in range(8)): nno += (fC != fno)
        check(nno > 0, "N10': dropping gamma o rho (gamma'' = eta gamma' only) changes the composite for non-central nu (e=%d)" % e1)
        # NC4: eta^* injective on H^1 through Ad_g, g in G(A_D) = S_3 (non-central), Gamma_D = Z/4 acting through rho
        alY = {k: (e1 * alD[k]) % 3 for k in alD}              # eta_* alpha_D (kernel K_E = Z/3), extension X_Y of Gamma_D
        cocY = all_cocycles(alY, 4)
        hits = nont = 0
        def act_g(g, m, f, n):          # (nu,f) -> (Ad_g nu, g f(s) s(g)^{-1}); Ad_g nu = c^{m'} requires g normalises <c>
            return (g, m, {s: pmul(pmul(g, f[s]), pinv(ga(s, g))) for s in range(n)})
        for (m1, f1_) in cocY:
            for (m2, f2_) in cocY:
                for g in S3:
                    # conj of nu: g c^{m1} g^{-1} = c^{m2'}
                    gc = pmul(pmul(g, cp(c, m1)), pinv(g))
                    mm = [x for x in range(3) if cp(c, x) == gc][0]
                    # eta^* psi = (m e, f); equality of pairs (m2 e = mm e,  f2 = g f1 s(g)^-1)
                    eq_eta = ((m2 * e1) % 3 == (mm * e1) % 3) and all(f2_[s] == pmul(pmul(g, f1_[s]), pinv(ga(s, g))) for s in range(4))
                    eq_src = (m2 == mm) and all(f2_[s] == pmul(pmul(g, f1_[s]), pinv(ga(s, g))) for s in range(4))
                    if eq_eta:
                        hits += 1; nont += (g != I3 and m1 != 0)
                        check(eq_src, "NC4: eta^*psi' = ^g eta^*psi => psi' = ^g psi (non-central nu, Ad_g), e=%d" % e1)
        check(hits > 0 and nont > 0, "NC4: non-vacuous (hits with g != 1, nu != 1)")
        # eta^* of each source cocycle is a cocycle on X_{alpha_D}
        for (m1, f1_) in cocY:
            check(is_cocycle_nc((m1 * e1) % 3, f1_, alD, 4), "NC4: eta^* psi is a cocycle on X_{alpha_D}")
        # N2': e = 0 forgets nu: eta^* not injective (shown on the split extension alpha_Y = 0, Gamma_D = Z/4)
        zeroY = {(a, b): 0 for a in range(4) for b in range(4)}
        cocY0 = all_cocycles(zeroY, 4)
        collide = sum(1 for (m1, f1_) in cocY0 for (m2, f2_) in cocY0 if f1_ == f2_ and m1 == 0 and m2 != 0)
        check(collide > 0, "N2': with e=0 mod 3, eta^*(nu,f)=(0,f) identifies non-conjugate cocycles (nu=1 vs nu non-central): not injective")

def run_all():
    for sd in range(NSEEDS):
        main(1000 + sd)
    noncentral_toy(); noncentral_toy()   # two independent random draws of gamma, gamma', delta
    # non-vacuity of the S/Sx test: some seeds must have S(t) != Sx(t); and all of them rejected the wrong twist (via neg())
    check(STATS['S_ne_Sx'] > 0, "non-vacuity: some seed has S(t) != Sx(t)")
    check(STATS['S_ne_Sx'] < STATS['seeds'], "non-vacuity: some seed has S(t) == Sx(t) (the old coincidence is covered too)")
    print("seeds:", STATS['seeds'], " seeds with S(t) != Sx(t):", STATS['S_ne_Sx'])
    print("fails:", fails)
    sys.exit(1 if fails else 0)

run_all()
