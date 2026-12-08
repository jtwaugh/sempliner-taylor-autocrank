"""Finite model of kott5 §6.2 (p.53-54): the set H(E/F)_D = Z/B and its T_{2,E}(A_D)-action.

Model: G = Gal(D/F) finite; M plays T_{2,E}(A_D); Gl, L are submodules (images of P under
equivariant injections iG, iL) playing E^glob(E/F)^0_D and E^loc(E/F)^0_D; M^G plays T_{2,E}(A_F).
Z = {(ag, al, beta) : iL(al) - d beta = iG(ag)}, with ag, al in fixed cohomology classes,
B = C^1(G,P) x C^1(G,P) acting by (ag - d gg, al - d gl, beta + iG gg - iL gl),
T = M acting by beta -> beta + del t, (del t)(s) = t - s.t   [= ^t beta in additive notation].
(Additive transcriptions of ^gamma alpha, gamma^glob beta (gamma^loc)^{-1}, ^t beta.)

Tested (positive model, p odd so that signs are visible):
  (1) T acts transitively on H = Z/B                  (paper: because H^1(G, T_2(A_D)) = 0)
  (2) Stab_T(class) = Gl + L + M^G                   (Corollary 6.6)
  (3) gamma with alpha' = ^gamma alpha is unique       (Corollary 6.5, needs Lemma 6.4(2))
  (4) for t = a+b+c, a in M^G, b in Gl, c in L, and an algebraic cocycle phi:
        z_t(phi) = ^{nu(b)} phi       on the glob extension,
        z_t(phi) = ^{nu(c^{-1})} phi  on the loc extension          (p.17, p.70-72)
      and the PRINTED hypothesis 'c in E^glob' makes the second family of formulas fail.
Negative controls: H^1(G,M) != 0 breaks (1); Gl = L breaks (3).
"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(3)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def lin(mat, v, n):
    return tuple(sum(mat[i][j] * v[j] for j in range(len(v))) % n for i in range(len(mat)))

def C1(Mod):
    return [dict(zip(Mod.G, vals)) for vals in itertools.product(Mod.elements(), repeat=len(Mod.G))]

def d1(Mod, b):
    return coboundary1(Mod, b)

def delta(Mod, t):
    return {s: Mod.sub(t, Mod.act(s, t)) for s in Mod.G}

class Model:
    def __init__(self, G, P, M, iG, iL, n):
        self.G, self.P, self.M, self.iG, self.iL, self.n = G, P, M, iG, iL, n
        self.Z1P = [b for b in C1(P) if is_1cocycle(P, b)]
        self.C1P = C1(P)
    def mapc(self, i, c):
        return {k: lin(i, v, self.n) for k, v in c.items()}
    def in_Z(self, x):
        ag, al, be = x
        lhs = {k: self.M.sub(lin(self.iL, al[k], self.n), v) for k, v in d1(self.M, be).items()}
        return lhs == self.mapc(self.iG, ag)
    def actB(self, g, x):
        gg, gl = g
        ag, al, be = x
        P, M = self.P, self.M
        dg, dl = d1(P, gg), d1(P, gl)
        return ({k: P.sub(ag[k], dg[k]) for k in ag}, {k: P.sub(al[k], dl[k]) for k in al},
                {s: M.sub(M.add(be[s], lin(self.iG, gg[s], self.n)), lin(self.iL, gl[s], self.n)) for s in be})
    def actT(self, t, x):
        ag, al, be = x
        dt = delta(self.M, t)
        return (ag, al, {s: self.M.add(be[s], dt[s]) for s in be})
    def gammas(self, x, y):
        """all gamma in B with ^gamma x = y"""
        out = []
        P, M = self.P, self.M
        cg = [g for g in self.C1P if {k: P.sub(x[0][k], v) for k, v in d1(P, g).items()} == y[0]]
        cl = [g for g in self.C1P if {k: P.sub(x[1][k], v) for k, v in d1(P, g).items()} == y[1]]
        for gg in cg:
            for gl in cl:
                if self.actB((gg, gl), x) == y:
                    out.append((gg, gl))
        return out
    def random_Z(self):
        # alpha_l = -d(lam), alpha_g = -d(mu), beta = mu - lam  (plus a random del t) : lies in Z
        P, M = self.P, self.M
        lam = {s: P.rand(rng) for s in self.G}; mu = {s: P.rand(rng) for s in self.G}
        al = {k: P.neg(v) for k, v in d1(P, lam).items()}
        ag = {k: P.neg(v) for k, v in d1(P, mu).items()}
        if not hasattr(self, 'Z1M'):
            # G = C2 = {e, s}: a 1-cocycle is z(e) = 0, z(s) = v with v + s.v = 0
            e_, s_ = identity(self.G), [g for g in self.G if g != identity(self.G)][0]
            self.Z1M = [{e_: M.zero, s_: v} for v in M.elements() if M.add(v, M.act(s_, v)) == M.zero]
            assert all(is_1cocycle(M, z) for z in self.Z1M)
        z = rng.choice(self.Z1M)   # arbitrary 1-cocycle, not just a coboundary del t
        be = {s: M.add(M.sub(lin(self.iG, mu[s], self.n), lin(self.iL, lam[s], self.n)), z[s]) for s in self.G}
        x = (ag, al, be)
        assert self.in_Z(x)
        return x

def transitive(md, trials=6):
    for _ in range(trials):
        x, y = md.random_Z(), md.random_Z()
        # random B-translate of y too
        y = md.actB(({s: md.P.rand(rng) for s in md.G}, {s: md.P.rand(rng) for s in md.G}), y)
        assert md.in_Z(y)
        ok = any(md.gammas(md.actT(t, x), y) for t in md.M.elements())
        if not ok:
            return False
    return True

def stabilizer(md, x):
    return {t for t in md.M.elements() if md.gammas(md.actT(t, x), x)}

def span_set(M, gens_sets):
    S = {M.zero}
    for gens in gens_sets:
        S = {M.add(a, g) for a in S for g in gens}
    return S

def run(name, md, expect_trans, expect_unique, test_z=True):
    G, P, M, n = md.G, md.P, md.M, md.n
    x = md.random_Z()
    tr = transitive(md)
    check(tr == expect_trans, f"{name}: transitivity = {tr}, expected {expect_trans}")
    St = stabilizer(md, x)
    Gl = {lin(md.iG, p_, n) for p_ in P.elements()}
    L = {lin(md.iL, p_, n) for p_ in P.elements()}
    MG = set(M.fixed())
    pred = span_set(M, [Gl, L, MG])
    check(St == pred, f"{name}: Stab_T = Gl + L + M^G  (|Stab|={len(St)}, |pred|={len(pred)})")
    g0 = ({s: P.rand(rng) for s in G}, {s: P.rand(rng) for s in G})
    nG = len(md.gammas(x, md.actB(g0, x)))
    check((nG == 1) == expect_unique, f"{name}: uniqueness of gamma: {nG} solutions, expected unique={expect_unique}")
    # full stabilizer in B x T (Cor. 6.6, first sentence), brute force over ALL gamma in C^1 x C^1 (small models only)
    if len(md.C1P) ** 2 * len(M.elements()) <= 1_000_000:
        full = set()
        for t in M.elements():
            xt = md.actT(t, x)
            for gg in md.C1P:
                for gl in md.C1P:
                    if md.actB((gg, gl), xt) == x:
                        full.add((tuple(sorted(gg.items())), tuple(sorted(gl.items())), t))
        # predicted: ((^a1, ^b1), b + c - a), a in Gl-source P, b in L-source P, c in M^G ; ^a1 = coboundary of a (additively -da... via delta on P)
        pred_full = set()
        for a_ in P.elements():
            da = tuple(sorted(delta(P, a_).items()))
            for b_ in P.elements():
                db = tuple(sorted(delta(P, b_).items()))
                for c_ in MG:
                    tt = M.add(M.sub(lin(md.iL, b_, n), lin(md.iG, a_, n)), c_)
                    pred_full.add((da, db, tt))
        # sign conventions: (^a1)(g) = a/(ga) = delta; stab t = bc/a
        check(full == pred_full, f"{name}: full Stab_(BxT) = {{((^a1,^b1), b+c-a)}} (|full|={len(full)}, |pred|={len(pred_full)})")
    # uniqueness of gamma sampled repeatedly
    for _ in range(4):
        g1 = ({s: P.rand(rng) for s in G}, {s: P.rand(rng) for s in G})
        if expect_unique:
            check(len(md.gammas(x, md.actB(g1, x))) == 1, f"{name}: gamma unique (sample)")
    print(f"{name}: transitive={tr} |Stab|={len(St)} =|Gl+L+M^G| {len(St)==len(pred)} #gamma={nG}")
    if not test_z:
        return
    # (4) z_{abct} formulas. Target T = F_n with G acting through a character chi_T.
    Tm = Module(G, n, 1, {s: [[1]] if s == identity(G) else [[n - 1]] for s in G})
    nu = [[1, 0, 0, 2]] if M.d == 4 else [[rng.randrange(1, n) for _ in range(M.d)]]  # nu : M -> T, chosen so nu o iG is not killed by the Galois average
    e = identity(G)
    def cocycle_on(alpha, iota):
        """an algebraic cocycle on E_alpha (extension of G by P, P -> M via iota), nu-part nu o iota,
        built as cor_alpha (§4(E)) -- valid 1-cocycle by cor_twist_and_loc.py."""
        def nuP(a):
            return lin(nu, lin(iota, a, n), n)
        def phi(xx):
            a, g = xx
            tot = Tm.zero
            for eta in G:
                tot = Tm.add(tot, Tm.act(pinv(eta), nuP(P.act(eta, a))))
                tot = Tm.add(tot, Tm.act(pinv(eta), nuP(alpha[(eta, g)])))
            return tot
        return phi, (lambda a: (lambda s: s)(Tm.zero) if False else
                     Tm.sub(phi((P.sub(a, alpha[(e, e)]), e)), phi((P.sub(P.zero, alpha[(e, e)]), e))))
    ag, al, be = x
    phig, nug = cocycle_on(ag, md.iG)
    phil, nul = cocycle_on(al, md.iL)
    Eel = [(a, g) for a in P.elements() for g in G]
    def cob(b, phi):
        return lambda xx: Tm.sub(Tm.add(b, phi(xx)), Tm.act(xx[1], b))
    def nuM(m):
        return lin(nu, m, n)
    bad_seen = False
    for _ in range(4):
        a_ = rng.choice(sorted(MG)); bp = P.rand(rng); cp = P.rand(rng)
        b_, c_ = lin(md.iG, bp, n), lin(md.iL, cp, n)
        t = M.add(M.add(a_, b_), c_)
        gs = md.gammas(md.actT(t, x), x)  # gamma with ^gamma(t.x) = x  ... we need ^t x = ^gamma x
        gs2 = md.gammas(x, md.actT(t, x))
        check(len(gs2) == 1, f"{name}: unique gamma for t in stabilizer")
        gg, gl = gs2[0]
        # z_t = (i_gamma)^{-1} as automorphism of E_alpha ; z_t(phi) = phi o i_gamma
        zg = lambda xx: phig((P.add(xx[0], gg[xx[1]]), xx[1]))
        zl = lambda xx: phil((P.add(xx[0], gl[xx[1]]), xx[1]))
        check(all(zg(xx) == cob(nug(bp), phig)(xx) for xx in Eel), f"{name}: z_(abct) = ^nu(b) z_t on glob")
        check(all(zl(xx) == cob(nul(P.neg(cp)), phil)(xx) for xx in Eel), f"{name}: z_(abct) = ^nu(c^-1) z_t on loc")
        # printed hypothesis: c in E^glob.  Then t' = a + b + c' with c' in Gl:
        for _try in range(25):
            if bad_seen:
                break
            cg = lin(md.iG, P.rand(rng), n)
            t2 = M.add(M.add(a_, b_), cg)
            g3 = md.gammas(x, md.actT(t2, x))
            gg3, gl3 = g3[0]
            zg3 = lambda xx: phig((P.add(xx[0], gg3[xx[1]]), xx[1]))
            if any(zg3(xx) != cob(nug(bp), phig)(xx) for xx in Eel):
                bad_seen = True
    print(f"{name}: printed variant 'c in E^glob' contradicted at least once: {bad_seen}")
    check(bad_seen, f"{name}: could not exhibit failure of printed 'c in E^glob' variant")

C2 = gen_group([(1, 0)])
s = (1, 0)
for p in (3, 5):
    P = Module(C2, p, 2, {g: ([[0, 1], [1, 0]] if g == s else [[1, 0], [0, 1]]) for g in C2})  # F_p[C2]
    M = Module(C2, p, 4, {g: ([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]] if g == s else
                              [[1 if i == j else 0 for j in range(4)] for i in range(4)]) for g in C2})
    iG = [[1, 0], [0, 1], [1, 0], [0, 1]]   # x -> (x, x)
    iL = [[1, 0], [0, 1], [0, 0], [0, 0]]   # x -> (x, 0)
    run(f"C2, p={p}, M=F_p[C2]^2, Gl=diag, L=first", Model(C2, P, M, iG, iL, p), True, True)
    run(f"C2, p={p}, Gl = L (Lemma 6.4 fails)", Model(C2, P, M, iG, iG, p), True, False, test_z=False)
    if p == 3:
        sw = lambda k: [[(1 if (j == (i ^ 1)) else 0) for j in range(2 * k)] for i in range(2 * k)]
        M3 = Module(C2, p, 6, {g: (sw(3) if g == s else [[1 if i == j else 0 for j in range(6)] for i in range(6)]) for g in C2})
        iG3 = [[1, 0], [0, 1], [1, 0], [0, 1], [0, 0], [0, 0]]
        iL3 = [[1, 0], [0, 1], [0, 0], [0, 0], [0, 0], [0, 0]]
        run(f"C2, p={p}, M=F_p[C2]^3 (H has several points)", Model(C2, P, M3, iG3, iL3, p), True, True, test_z=False)
# H^1(G,M) != 0 : p = 2, M = F_2^2 trivial action, P = F_2 trivial
P2 = Module(C2, 2, 1, {g: [[1]] for g in C2})
M2 = Module(C2, 2, 3, {g: [[1, 0, 0], [0, 1, 0], [0, 0, 1]] for g in C2})
run("C2, p=2 trivial modules (H^1(M) not absorbed)", Model(C2, P2, M2, [[1], [1], [0]], [[1], [0], [0]], 2), False, True, test_z=False)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
