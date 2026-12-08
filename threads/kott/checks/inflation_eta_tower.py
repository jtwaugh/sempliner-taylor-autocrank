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
so the toy covers BASIC cocycles; non-central nu is not modelled.  alpha = triples (alpha^g, alpha^l, beta)
with alpha^g = alpha^l - d beta (loc: e_g(s) -> -beta(s) + e_l(s)); alpha^l = d s_E (H^2 vanishes since
M_Y is free, so all extensions here are split; the identities tested are literal cochain identities).

Tested:
 (T1) eta_*, inf, ^t are literal on triples:  eta_*(^s alpha) = ^{eta(s)} eta_* alpha,  inf(^r alpha)=^r inf alpha,
      eta_{D/E}eta_{C/D} = eta_{C/E} (weights multiply), inf o inf = inf, inf o eta_* = eta_* o inf.
 (T2) j: E_alpha(D/F) -> E_{eta alpha}(E/F), (k,s)->(eta k,s) is a homomorphism and E_{eta alpha} = j(E_alpha) K_E.
 (T3) inf and eta^* send cocycles to cocycles (full group-law check), nu_{inf_t phi} = nu_phi o eta.
 (T4) Lemma 6.7 (literal): eta_{C/E,*} alpha_C = ^{t eta(t')} inf_{C/E} alpha_E; and composition
      inf_{C/D,t'} o inf_{D/E,t} = inf_{C/E, t eta(t')} on cocycles.
 (T5) loc commutes with inf and eta^*; loc_{alpha_D}(inf_t phi^g) = ^{nu(t)} inf_t(loc phi^g).
 (T6) injectivity on cohomology: ^b inf(phi) lies in the image of inflation iff b in G(A_E) (b ranges over
      G(A_D)); eta^*: a -> a*e injective iff e is a unit mod 3 (eta^0 epi on characters).
NEGATIVE CONTROLS: (N1) non-equivariant eta breaks j being a homomorphism; (N2) e=0 mod 3 makes eta^* non
injective and j non surjective on kernels; (N3) wrong weights e_{C/E} != e_{C/D} e_{D/E} break Lemma 6.7;
(N4) b in G(A_D) \\ G(A_E) breaks inflation-closure; (N5) loc without the beta-term breaks loc compat.
"""
import itertools, random, sys

rng = random.Random(11)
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
def hact(k, x):          # Gal(C/F) acts by conjugation by the 8-cycle^k, trivially on Z/3
    return (pmul(pmul(psi(k), x[0]), pinv(psi(k))), x[1])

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
    z, = [(f[s][1] + a * S(k)) % P]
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
def nu_s(a, s):  # (id, a S(s))
    return (ID, (a * S(s)) % P)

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
def inf_pair(pair, n_old, n_new, e):     # inf then eta^*: (a, f) -> (a*e, f o rho)   [t enters only via representatives]
    a, f = pair
    return ((a * e) % P, {s: f[s % n_old] for s in range(n_new)})

def main():
    # weights: e_{D/E} = eDE, e_{C/D} = eCD constant (mod 3); e_{C/E} = product
    eDE, eCD = 2, 2
    eCE = (eDE * eCD) % P
    f_DE = lambda u: eDE; f_CD = lambda u: eCD
    sE, aE = build_E()
    aEg, aEl, bE = aE
    # ---------------- level D representative:  eta_* alpha_D = ^t inf alpha_E
    t = rand_pt(2, 4)                                   # t in T_E(A_D)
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
                # T5: loc_{alpha_D}(inf_t phi^g) = ^{nu(t)} inf_t(loc phi^g); nu(t) central and Gal-fixed
                lhs = loc_pair(ig, bD, 4)
                g = (ID, (a * S(t)) % P)
                rhs = (il[0], {s: hmul(hmul(g, il[1][s]), hinv(hact(s, g))) for s in range(4)})
                check(lhs == rhs, "T5: loc(inf_t phi) = ^{nu(t)} inf_t(loc phi)")
                # N5: wrong loc (no beta term) fails
                wrong = (ig[0], dict(ig[1]))
                neg(wrong == rhs, "N5: loc without the beta-term must not match")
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
    # composition on cocycles
    for a in (1, 2):
        ph = pair_E(a, sE, 1, rng.choice(GA["E"]))
        i1 = inf_pair(ph, 2, 4, eDE)
        i2 = inf_pair(i1, 4, 8, eCD)
        direct = inf_pair(ph, 2, 8, eCE)
        check(i2 == direct, "T4: inf_{C/D,t'} o inf_{D/E,t} = inf_{C/E,t eta(t')} on cocycles")
        check(is_cocycle(i2, aC[1], 8, 8, nt=2), "T4: composite is a cocycle on X_{alpha^l_C}")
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
    for e in (1, 2):
        check(len({(a * e) % P for a in range(P)}) == P, "T6: eta^*: a -> a*e injective for e unit")
    neg(len({(a * 0) % P for a in range(P)}) == P, "N2: e=0 mod 3: eta^* injective on nu must fail")
    # N4 included above: elements b in G(A_D)\G(A_E) are non-inflated
    # functoriality in G / products: apply a hom G -> G x G diagonal is componentwise (pairs are componentwise)
    print("fails:", fails)
    sys.exit(1 if fails else 0)

main()
