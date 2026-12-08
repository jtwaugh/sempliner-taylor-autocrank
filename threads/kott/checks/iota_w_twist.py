"""Finite model of the iota_w relation  conj_{t_w} o z_t o iota^a_w = iota^{^t a}_w o z_t  (kott5 p.12, p.55-56),
together with the companion loc relation  z_t o loc_a = conj_t o loc_{^t a} o z_t.

Model (additive notation, G = Gal(D/F) finite):
  M = F_p[X] (x) A  plays T_{2,E}(A_D) = prod_{w in V_E} (A_D^x)_w : X a G-set (places of E), A = F_p with G acting
      through a character chi, g(a (x) x) = chi(g) a (x) gx;  pi_w = coordinate of the point w = x0, G_w = Stab(x0),
      so for sigma in G_w :  pi_w(sigma m) = chi(sigma) pi_w(m)  (this is the 'convention t2' action formula).
  Gl = L = M (the two submodules are not needed for the iota relation), alpha = (ag, al, beta) in Z:  al - d beta = ag.
  W_w  : extension of G_w by A with cocycle  pi_w o al      (pushout of E^loc along pi_w)
  W    : extension of G_w by A with cocycle  pi_w o ag      (E^glob pushed out; in the toy the map E^glob,0 -> A_D^x/D^x
         restricted to the w-part is pi_w, which makes iota a homomorphism -- see the check below)
  iota^alpha_w (a, s) = (a + pi_w beta(s), s)               [formula of kott5 p.55]
  loc_alpha    (a, s) = (a - beta(s), s) : Ext(ag) -> Ext(al) [= i_{beta^{-1}}]
  ^t alpha = (ag, al, beta + delta t),  (delta t)(s) = t - s t;    ^gamma alpha = (al - d g^l, ag - d g^g, beta + g^g - g^l)
  conj_x(y) = j(x) y j(x)^{-1}, j(x) = image of x in the kernel (symbol (x - c(1,1), 1)).

Tested (random alpha in Z with NON-coboundary beta and nontrivial classes, random t, random gamma):
  (i)   iota^alpha, iota^{^t alpha}, loc_alpha, loc_{^t alpha} are homomorphisms of extensions;
  (ii)  iota^{^t alpha} = conj_{t_w} o iota^alpha  (t_w = pi_w t, conjugation in the TARGET W)  -- i.e. the paper's relation
        because z_t is the identity on representatives;   loc_alpha = conj_t o loc_{^t alpha}   (paper's first relation);
  (iii) well-definedness on classes: i_gamma o iota^alpha = iota^{^gamma alpha} o i_gamma, i_gamma commutes with conj_{t_w},
        and the relation (ii) for alpha is equivalent to the relation for ^gamma alpha;
  controls: conj_{t_w^{-1}} in place of conj_{t_w} FAILS whenever the G_w-action on D_w^x is non-trivial (sign matters; in the
        trivial-action model C3 conjugation by kernel elements is trivial and the control is vacuous, so it is not asserted there).
  Placement: iota^alpha is the identity on the kernel, so iota^alpha o conj^{W_w}_{t_w} = conj^{W}_{t_w} o iota^alpha; the check
        asserts this too, i.e. the source- and target-side placements of conj_{t_w} agree as maps W_w -> W.
"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(11)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1
        print("FAIL:", m)

def sign_perm(p):
    s, seen = 1, set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, l = i, 0
        while j not in seen:
            seen.add(j); j = p[j]; l += 1
        s *= -1 if l % 2 == 0 else 1
    return s

def build_M(G, p, X_act, chi):
    k = len(X_act(G[0]))
    rho = {}
    for g in G:
        pm = X_act(g)
        mat = [[0] * k for _ in range(k)]
        for i in range(k):
            mat[pm[i]][i] = chi(g) % p
        rho[g] = mat
    return Module(G, p, k, rho)

def z1_basis(M, p):
    G = M.G
    idx = {(g, i): n for n, (g, i) in enumerate(itertools.product(G, range(M.d)))}
    rows = []
    for g in G:
        for h in G:
            for i in range(M.d):
                row = [0] * len(idx)
                row[idx[(pmul(g, h), i)]] = (row[idx[(pmul(g, h), i)]] + 1) % p
                row[idx[(g, i)]] = (row[idx[(g, i)]] - 1) % p
                for j in range(M.d):
                    row[idx[(h, j)]] = (row[idx[(h, j)]] - M.rho[g][i][j]) % p
                rows.append(row)
    B = kernel_mod_p(rows, len(idx), p)
    return [{g: tuple(v[idx[(g, i)]] for i in range(M.d)) for g in G} for v in B]

def rand_comb(M, basis, p):
    out = {g: M.zero for g in M.G}
    for b in basis:
        c = rng.randrange(p)
        for g in out:
            out[g] = M.add(out[g], tuple((c * x) % p for x in b[g]))
    return out

class Ext:
    """extension of H (subset of G, closed under product) by a G_w-module (here: A or M) with 2-cocycle c.
    elements (a, s); (a1,s1)(a2,s2) = (a1 + s1 a2 + c(s1,s2), s1 s2); `act` is the H-action on the kernel."""
    def __init__(self, H, K_elems, act, add, c, zero):
        self.H, self.K, self.act, self.add, self.c, self.zero = H, K_elems, act, add, c, zero
        self.e1 = identity(H)
        self.neg_ = lambda a: tuple((-x) % P_MOD for x in a)
    def mul(self, x, y):
        (a1, s1), (a2, s2) = x, y
        return (self.add(self.add(a1, self.act(s1, a2)), self.c[(s1, s2)]), pmul(s1, s2))
    def elements(self):
        return [(a, s) for a in self.K for s in self.H]
    def j(self, a):
        return (self.add(a, self.neg_(self.c[(self.e1, self.e1)])), self.e1)
    def inv(self, x):
        if not hasattr(self, '_inv'):
            self._inv = {}
        if x in self._inv:
            return self._inv[x]
        for y in self.elements():
            if self.mul(x, y) == self.j(self.zero) and self.mul(y, x) == self.j(self.zero):
                self._inv[x] = y
                return y
        raise ValueError
    def conj(self, a, x):
        return self.mul(self.mul(self.j(a), x), self.inv(self.j(a)))

def is_hom(src, tgt, f):
    return all(f(src.mul(x, y)) == tgt.mul(f(x), f(y)) for x in src.elements() for y in src.elements())

def run(name, G, p, X_act, chi, ntrials=6):
    global P_MOD
    P_MOD = p
    M = build_M(G, p, X_act, chi)
    e = identity(G)
    # w = x0 : stabilizer of point 0
    Gw = [g for g in G if X_act(g)[0] == 0]
    Aact = lambda s, a: tuple((chi(s) * x) % p for x in a)
    pw = lambda m: (m[0],)                         # pi_w : M -> A = F_p
    A = [(x,) for x in range(p)]
    Aadd = lambda a, b: tuple((x + y) % p for x, y in zip(a, b))
    Aneg = lambda a: tuple((-x) % p for x in a)
    Aprobe = Module(G, p, 1, {g: [[chi(g) % p]] for g in G})
    z2b = z2_basis_mod_p(M, p)
    z1b = z1_basis(M, p)
    d = lambda b: coboundary1(M, b)
    cob = lambda xs, ys: {k: M.sub(xs[k], ys[k]) for k in xs}
    delta = lambda t: {s: M.sub(t, M.act(s, t)) for s in G}
    t_nontrivial = 0
    sign_differs = 0
    for _ in range(ntrials):
        al0 = random_z2(M, p, rng, z2b)
        lam = {s: M.rand(rng) for s in G}; mu = {s: M.rand(rng) for s in G}
        z = rand_comb(M, z1b, p)
        al = cob(al0, d(lam)); ag = cob(al0, d(mu))
        be = {s: M.add(M.sub(mu[s], lam[s]), z[s]) for s in G}
        check(cob(al, d(be)) == ag, f"{name}: alpha in Z")
        t = M.rand(rng)
        be_t = {s: M.add(be[s], delta(t)[s]) for s in G}
        check(cob(al, d(be_t)) == ag, f"{name}: ^t alpha in Z")
        tw = pw(t)
        # extensions
        def mk(c, H):
            cc = {(s1, s2): pw(c[(s1, s2)]) for s1 in H for s2 in H}
            return Ext(H, A, Aact, Aadd, cc, (0,))
        Wl, Wg = mk(al, Gw), mk(ag, Gw)
        iota = lambda b: (lambda x: (Aadd(x[0], pw(b[x[1]])), x[1]))
        i_a, i_ta = iota(be), iota(be_t)
        check(is_hom(Wl, Wg, i_a), f"{name}: iota^alpha is a homomorphism")
        check(is_hom(Wl, Wg, i_ta), f"{name}: iota^{{^t alpha}} is a homomorphism")
        conj_tw = lambda x: Wg.conj(tw, x)
        conj_tw_inv = lambda x: Wg.conj(Aneg(tw), x)
        check(all(i_ta(x) == conj_tw(i_a(x)) for x in Wl.elements()),
              f"{name}: iota^{{^t alpha}} = conj_{{t_w}} o iota^alpha")
        if any(i_ta(x) != conj_tw_inv(i_a(x)) for x in Wl.elements()):
            sign_differs += 1
        # source-side placement (conj_{t_w} in W_w then iota^alpha) is the same thing only because kernel is central
        # for the kernel; it is NOT the same as conj on the source of iota^{^t alpha} -- record whether it differs from iota^{^t alpha}
        conj_src = lambda x: Wl.conj(tw, x)
        check(all(i_a(conj_src(x)) == i_ta(x) for x in Wl.elements()), f"{name}: source-side placement agrees")
        if any(M.sub(t, M.act(s, t))[0] != 0 for s in Gw):
            t_nontrivial += 1
        # loc relation: loc_alpha : Ext(ag) -> Ext(al) with kernel M ; z_t o loc_a = conj_t o loc_{^t a} o z_t
        def mkM(c):
            return Ext(G, M.elements(), M.act, M.add, c, M.zero)
        Eg, El = mkM(ag), mkM(al)
        loc = lambda b: (lambda x: (M.sub(x[0], b[x[1]]), x[1]))
        l_a, l_ta = loc(be), loc(be_t)
        Eg.neg_ = El.neg_ = M.neg
        check(is_hom(Eg, El, l_a) and is_hom(Eg, El, l_ta), f"{name}: loc_alpha homomorphisms")
        check(all(l_a(x) == El.conj(t, l_ta(x)) for x in Eg.elements()),
              f"{name}: loc_alpha = conj_t o loc_{{^t alpha}}")
        # (iii) change of representative
        gg = {s: M.rand(rng) for s in G}; gl = {s: M.rand(rng) for s in G}
        al1, ag1 = cob(al, d(gl)), cob(ag, d(gg))
        be1 = {s: M.sub(M.add(be[s], gg[s]), gl[s]) for s in G}
        check(cob(al1, d(be1)) == ag1, f"{name}: ^gamma alpha in Z")
        be1t = {s: M.add(be1[s], delta(t)[s]) for s in G}
        check(be1t == {s: M.sub(M.add(be_t[s], gg[s]), gl[s]) for s in G}, f"{name}: ^t(^gamma alpha) = ^gamma(^t alpha)")
        Wl1, Wg1 = mk(al1, Gw), mk(ag1, Gw)
        i_src = lambda x: (Aadd(x[0], pw(gl[x[1]])), x[1])
        i_tgt = lambda x: (Aadd(x[0], pw(gg[x[1]])), x[1])
        check(is_hom(Wl, Wl1, i_src) and is_hom(Wg, Wg1, i_tgt), f"{name}: i_gamma homomorphisms")
        i_a1 = iota(be1); i_ta1 = iota(be1t)
        check(all(i_tgt(i_a(x)) == i_a1(i_src(x)) for x in Wl.elements()), f"{name}: i_gamma o iota^alpha = iota^{{alpha1}} o i_gamma")
        check(all(i_tgt(i_ta(x)) == i_ta1(i_src(x)) for x in Wl.elements()), f"{name}: same for ^t alpha")
        conj1 = lambda x: Wg1.conj(tw, x)
        check(all(i_ta1(x) == conj1(i_a1(x)) for x in Wl1.elements()), f"{name}: relation (ii) holds for the representative ^gamma alpha too")
        check(all(i_tgt(conj_tw(y)) == conj1(i_tgt(y)) for y in Wg.elements()), f"{name}: i_gamma commutes with conj_{{t_w}}")
    # controls must actually bite (otherwise the model is too degenerate to see sign/side)
    nontrivial_action = any(chi(g) % p != 1 for g in Gw)
    check((sign_differs > 0) or not nontrivial_action, f"{name}: control conj_(t_w^-1) never differed (model too degenerate)")
    print(f"{name}: |G|={len(G)} |G_w|={len(Gw)} M=F_{p}^{M.d};  sign control differed in {sign_differs}/{ntrials} trials,"
          f" t_w non-invariant in {t_nontrivial}/{ntrials}")

# model 1: G = C3 trivial action, two places, trivial chi (class H^2 nonzero, beta = homomorphisms are non-coboundary)
C3 = gen_group([(1, 2, 0)])
run("C3 trivial, X={x0,x1}, p=3", C3, 3, lambda g: [0, 1], lambda g: 1)
# model 2: G = C2, one place, chi = sign: G_w = G acts by -1 on D_w^x
C2 = gen_group([(1, 0)])
run("C2 sign, X=pt, p=5", C2, 5, lambda g: [0], lambda g: sign_perm(g))
# model 3: G = S3, X = G/<(01)> three places, chi = sign; G_w = C2 (decomposition group proper), nontrivial permutation action on places
S3 = gen_group([(1, 0, 2), (1, 2, 0)])
def S3_X(g):
    # S3 acting on {0,1,2} (cosets of the stabiliser of 2); point 0 is moved by many elements; we use the stabiliser of the POINT 0
    return list(g)
run("S3 on 3 points, chi=sign, p=5", S3, 5, S3_X, lambda g: sign_perm(g), ntrials=3)
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
