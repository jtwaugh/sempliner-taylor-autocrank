#!/usr/bin/env python3
"""Falsification check for kott/g-element-eta-pushforward (kott5 Lemma 8.8(6)).

Finite end-to-end model (everything additive, coefficients F_p, p = 101).

  * G = Gal(D/F) a finite group (S3, D4, S4, ...), H = Gal(D/E) a NORMAL subgroup
    (including H = 1 and H = G).
  * Places V_D: three G-orbits of cosets G/K -- the orbit "v" (places above the
    chosen place v of F), an orbit "inf" (stand-in for archimedean places) and an
    extra finite orbit "o".  Places of E: V_E = H-orbits on V_D.
  * Ideles: M = F_p[G x V_D] with (sigma m)[g,u] = m[sigma^-1 g, sigma^-1 u]
    (a free G-module, the u-column is "D_u^x").  Subgroups of M:
      D_v   = elements supported on the v-orbit             (model of D_v^x)
      Dglob = { iota(r) : r in F_p[G] }, iota(r)[g,u] = r[g] (model of D^x, G-stable)
      S_D   = elements supported on the inf-orbit            (model of Delta_D)
      S_E   = H-invariant elements supported on inf-orbit    (model of Delta_E),
    so N_{D/E} S_D <= S_E <= S_D.
    Q_D = D_v + Dglob + S_D,  Q_E = D_v + Dglob + S_E.
  * T_{2,D}(A_D) = M^{V_D}, (sigma t)_u = sigma(t_{sigma^-1 u}); T_{2,E}(A_D) = M^{V_E};
    eta(t)_w = sum_{zeta in H} t_{zeta u} (u | w); [c] = constant element.
  * A triple alpha = (alpha_glob, alpha_loc, beta) is built so that every structural
    hypothesis holds: kappa_l local (kappa_l(s)_u supported in column u),
    alpha_loc = d kappa_l (local 2-cocycle), beta = kappa_l - [kappa_g] + delta + (s c - c) with
    delta Dglob-valued and c in T_{2,D}(A_D) arbitrary (without the last term every
    beta-product would vanish mod D^x D_v^x and the beta-terms would be untested), alpha_glob := alpha_loc - d beta, i.e.
    beta(s1 s2) alpha_loc(s1,s2) = beta(s1) s1(beta(s2)) alpha_glob(s1,s2) (so alpha_glob lies in
    E^glob(D/F)^0: components congruent mod Dglob -- asserted).  All cochains normalized.
  * Extensions E_?(D) = T_{2,D} x_{alpha_?} G, (t1,s1)(t2,s2) = (t1+s1 t2+alpha(s1,s2), s1 s2);
    loc(t,s) = (t - beta(s), s) (asserted to be a homomorphism -- this pins the sign of
    the relation between alpha_glob, alpha_loc, beta).  E-level extensions use eta(alpha_?),
    eta(beta); pushout map Phi(t_E,(s,sigma)) = (t_E + eta(s), sigma) (asserted hom).
  * gbar (definition, kott5 p.88): for a place u = u(rho~) above v and x = tau^{rho~} in G,
    gbar = ((loc Y)^-1 e_loc(x))_{u'} with u' = x^-1 u = u(tau rho~), Y any lift of
    Gamma(x).  Lifts are randomized: Y = ([k] + d + [s], x) with d Dglob-noise and s in
    S_D (Delta_D-ambiguity of Gamma(x)).
  * E-level value of eta_* Gamma at x (kott5 Lemma 8.2(10), taken as input):
    Phi([gamma_{E,u,alpha}(Y)], Y), gamma as on kott5 p.76 with alpha_glob read at a
    random component (it is only defined mod D^x).
  * Galois translate (kott5 p.79 / p.89): Gamma_{rho~ sigma}(sigma^-1 x sigma) is
    conj by [beta(sigma^-1)_{u(rho~ sigma)}] e_glob(sigma^-1) of Gamma_{rho~}(x).

Checks (all x in G, all u in the v-orbit, several random triples):
  (1) first equality:  gbar_E - N(gbar_D) - sum_zeta(beta(zeta)_{zeta u} - beta(zeta)_{zeta u'}) in Q_E,
      with gbar_E, gbar_D computed from INDEPENDENT random lifts.
  (2) consistent lifts: for a random lift g~ of gbar_D, g~_zeta := zeta(g~) + beta(zeta)_{zeta u}
      - beta(zeta)_{zeta u'} is a lift of gbar_{rho~ zeta^-1} (computed end-to-end) mod Q_D, and
      sum_zeta g~_zeta - gbar_E in Q_E.
  (3) weak form: sum of independently lifted gbar_{rho~ zeta^-1} minus gbar_E lies in Q_D.
  Negative controls (must FAIL somewhere, else the check has no teeth):
  (N1) independently lifted product vs gbar_E modulo Q_E (the printed second equality read
       in A_D^x/D^x Delta_E D_v^x) fails when H != 1 -- the ill-posedness fixed in the card;
  (N2) beta-product with inverted sign; (N3) u' := x u instead of x^-1 u; (N4) no beta-product.
"""
import itertools
import random
import sys

import numpy as np

P = 101


# ---------------------------------------------------------------- groups
def compose(a, b):
    return tuple(a[i] for i in b)


def gen_group(gens):
    n = len(gens[0])
    e = tuple(range(n))
    elems = {e}
    frontier = [e]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in elems:
                    elems.add(h)
                    new.append(h)
        frontier = new
    return sorted(elems)


def inverse(a):
    inv = [0] * len(a)
    for i, ai in enumerate(a):
        inv[ai] = i
    return tuple(inv)


class Model:
    def __init__(self, G, H, Kv, Kinf, Ko, rng):
        self.G = G
        self.nG = len(G)
        self.gi = {g: i for i, g in enumerate(G)}
        self.e = tuple(range(len(G[0])))
        self.H = H
        Hs = set(H)
        for g in G:  # normality
            gin = inverse(g)
            assert all(compose(compose(g, h), gin) in Hs for h in H), "H not normal"
        self.rng = rng
        # places: cosets gK for the three orbits
        places = []
        orbit_of = []
        for name, K in (("v", Kv), ("inf", Kinf), ("o", Ko)):
            seen = set()
            for g in G:
                c = (name, frozenset(compose(g, k) for k in K))
                if c not in seen:
                    seen.add(c)
                    places.append(c)
                    orbit_of.append(name)
        self.places = places
        self.orbit = orbit_of
        self.nV = len(places)
        self.pi = {c: i for i, c in enumerate(places)}
        # permutations
        self.pG = {}
        self.pV = {}
        for s in G:
            self.pG[s] = np.array([self.gi[compose(s, g)] for g in G])
            self.pV[s] = np.array([self.pi[(c[0], frozenset(compose(s, x) for x in c[1]))] for c in places])
        # places of E = H-orbits
        Wl, wof = [], [None] * self.nV
        for u in range(self.nV):
            if wof[u] is None:
                orb = sorted({int(self.pV[h][u]) for h in H})
                for x in orb:
                    wof[x] = len(Wl)
                Wl.append(orb)
        self.W = Wl
        self.wof = wof
        self.nW = len(Wl)
        self.pW = {s: np.array([wof[int(self.pV[s][Wl[w][0]])] for w in range(self.nW)]) for s in G}
        self.vplaces = [u for u in range(self.nV) if orbit_of[u] == "v"]
        self.infplaces = [u for u in range(self.nV) if orbit_of[u] == "inf"]
        self._build_Q()

    # ------------------------------------------------ G-actions
    def actM(self, s, m):
        out = np.zeros_like(m)
        out[np.ix_(self.pG[s], self.pV[s])] = m
        return out

    def actTD(self, s, t):
        out = np.zeros_like(t)
        for u in range(self.nV):
            out[self.pV[s][u]] = self.actM(s, t[u])
        return out

    def actTE(self, s, t):
        out = np.zeros_like(t)
        for w in range(self.nW):
            out[self.pW[s][w]] = self.actM(s, t[w])
        return out

    def eta(self, t):
        out = np.zeros((self.nW, self.nG, self.nV), dtype=np.int64)
        for w, orb in enumerate(self.W):
            u = orb[0]
            for h in self.H:
                out[w] += t[self.pV[h][u]]
        return out % P

    def norm(self, m):
        return sum(self.actM(h, m) for h in self.H) % P

    def constD(self, c):
        return np.array([c] * self.nV) % P

    def constE(self, c):
        return np.array([c] * self.nW) % P

    def iota(self, r):
        return np.repeat(r[:, None], self.nV, axis=1) % P

    # ------------------------------------------------ random elements
    def rM(self):
        return self.rng_arr((self.nG, self.nV))

    def rng_arr(self, shape):
        return np.array(self.rng.integers(0, P, size=shape), dtype=np.int64)

    def r_local_TD(self):
        t = np.zeros((self.nV, self.nG, self.nV), dtype=np.int64)
        for u in range(self.nV):
            t[u][:, u] = self.rng_arr(self.nG)
        return t

    def r_Dglob(self):
        return self.iota(self.rng_arr(self.nG))

    def r_Dglob_TD(self):
        return np.array([self.r_Dglob() for _ in range(self.nV)])

    def r_SD(self):
        m = np.zeros((self.nG, self.nV), dtype=np.int64)
        for u in self.infplaces:
            m[:, u] = self.rng_arr(self.nG)
        return m

    def r_Dv(self):
        m = np.zeros((self.nG, self.nV), dtype=np.int64)
        for u in self.vplaces:
            m[:, u] = self.rng_arr(self.nG)
        return m

    # ------------------------------------------------ quotient membership
    def _basis(self, vecs):
        rows = []  # list of (pivot, row) reduced
        for v in vecs:
            r = self._reduce(rows, np.array(v, dtype=np.int64).ravel() % P)
            nz = np.nonzero(r)[0]
            if len(nz):
                piv = nz[0]
                r = r * pow(int(r[piv]), P - 2, P) % P
                rows.append((piv, r))
        return rows

    @staticmethod
    def _reduce(rows, v):
        v = v.copy()
        for piv, r in rows:
            if v[piv]:
                v = (v - v[piv] * r) % P
        return v

    def _build_Q(self):
        unit = lambda g, u: np.eye(1, self.nG * self.nV, g * self.nV + u, dtype=np.int64).reshape(self.nG, self.nV)
        Dv = [unit(g, u) for g in range(self.nG) for u in self.vplaces]
        Dg = [self.iota(np.eye(1, self.nG, g, dtype=np.int64).ravel()) for g in range(self.nG)]
        SD = [unit(g, u) for g in range(self.nG) for u in self.infplaces]
        SE = [self.norm(unit(g, u)) for g in range(self.nG) for u in self.infplaces]
        self.QD = self._basis(Dv + Dg + SD)
        self.QE = self._basis(Dv + Dg + SE)
        self.dimM = self.nG * self.nV

    def inQ(self, Q, m):
        return not self._reduce(Q, np.array(m).ravel() % P).any()

    # ------------------------------------------------ cochains & extensions
    def coboundary(self, c, act):
        return {(a, b): (c[a] + act(a, c[b]) - c[compose(a, b)]) % P for a in self.G for b in self.G}

    def make_triple(self):
        G, e = self.G, self.e
        kg = {s: (np.zeros((self.nG, self.nV), dtype=np.int64) if s == e else self.rM()) for s in G}
        kl = {s: (np.zeros((self.nV, self.nG, self.nV), dtype=np.int64) if s == e else self.r_local_TD()) for s in G}
        de = {s: (np.zeros((self.nV, self.nG, self.nV), dtype=np.int64) if s == e else self.r_Dglob_TD()) for s in G}
        cc = self.rng_arr((self.nV, self.nG, self.nV))  # psi = d c: a 1-cocycle, keeps all relations
        beta = {s: (kl[s] - self.constD(kg[s]) + de[s] + self.actTD(s, cc) - cc) % P for s in G}
        aloc = self.coboundary(kl, self.actTD)
        dbeta = self.coboundary(beta, self.actTD)
        aglob = {k: (aloc[k] - dbeta[k]) % P for k in aloc}
        # structural sanity: alpha_loc local, alpha_glob in E^glob^0 (components congruent mod Dglob)
        Dg = self._basis([self.iota(np.eye(1, self.nG, g, dtype=np.int64).ravel()) for g in range(self.nG)])
        for k, a in aglob.items():
            for u in range(self.nV):
                assert not self._reduce(Dg, (a[u] - a[0]).ravel() % P).any(), "alpha_glob not in E^glob^0"
        for k, a in aloc.items():
            for u in range(self.nV):
                mask = np.ones(self.nV, bool)
                mask[u] = False
                assert not a[u][:, mask].any(), "alpha_loc not local"
        return aglob, aloc, beta

    @staticmethod
    def mul(act, alpha, x, y):
        (t1, s1), (t2, s2) = x, y
        return ((t1 + act(s1, t2) + alpha[(s1, s2)]) % P, compose(s1, s2))

    def inv(self, act, alpha, x):
        t, s = x
        si = inverse(s)
        return ((-act(si, t + alpha[(s, si)])) % P, si)

    # ------------------------------------------------ the objects of the lemma
    def setup(self):
        self.aglob, self.aloc, self.beta = self.make_triple()
        self.aglobE = {k: self.eta(a) for k, a in self.aglob.items()}
        self.alocE = {k: self.eta(a) for k, a in self.aloc.items()}
        self.betaE = {s: self.eta(b) for s, b in self.beta.items()}

    def loc_D(self, y):
        return ((y[0] - self.beta[y[1]]) % P, y[1])

    def loc_E(self, y):
        return ((y[0] - self.betaE[y[1]]) % P, y[1])

    def Phi(self, tE, y):
        return ((tE + self.eta(y[0])) % P, y[1])

    def zeroD(self):
        return np.zeros((self.nV, self.nG, self.nV), dtype=np.int64)

    def zeroE(self):
        return np.zeros((self.nW, self.nG, self.nV), dtype=np.int64)

    def gbar_D(self, u, x, Y):
        up = int(self.pV[inverse(x)][u])
        L = self.loc_D(Y)
        z = self.mul(self.actTD, self.aloc, self.inv(self.actTD, self.aloc, L), (self.zeroD(), x))
        assert z[1] == self.e
        return z[0][up]

    def gbar_E(self, u, x, YE):
        up = int(self.pV[inverse(x)][u])
        L = self.loc_E(YE)
        z = self.mul(self.actTE, self.alocE, self.inv(self.actTE, self.alocE, L), (self.zeroE(), x))
        assert z[1] == self.e
        return z[0][self.wof[up]]

    def gamma(self, u, Y):
        a = Y[0][self.rng.integers(self.nV)]  # common component mod D^x
        s = Y[1]
        out = (self.norm(a) - len(self.H) * a) % P
        for h in self.H:
            hu = int(self.pV[h][u])
            ag1 = self.aglob[(h, s)][self.rng.integers(self.nV)]
            ag2 = self.aglob[(s, h)][self.rng.integers(self.nV)]
            bh = self.beta[h][hu]
            out = (out + ag1 + bh - ag2 - self.actM(s, bh)) % P
        return out

    def random_lift(self, k, x):
        """A random lift Y in E^glob(D/F) of a fixed Gamma(x) = class of ([k], x)."""
        t = (self.constD(k) + self.r_Dglob_TD() + self.constD(self.r_SD())) % P
        return (t, x)

    def translate(self, Y, sigma, u):
        """Lift of Gamma_{rho~ sigma}(sigma^-1 x sigma) from a lift Y of Gamma_{rho~}(x) (kott5 p.89)."""
        si = inverse(sigma)
        u_rs = int(self.pV[si][u])  # u(rho~ sigma) = sigma^-1 u
        c = (self.constD(self.beta[si][u_rs]), self.e)
        eg = (self.zeroD(), si)
        A = self.aglob
        m = lambda a, b: self.mul(self.actTD, A, a, b)
        iv = lambda a: self.inv(self.actTD, A, a)
        return m(m(m(m(c, eg), Y), iv(eg)), iv(c))

    def betaprod(self, u, up, sign=1):
        out = np.zeros((self.nG, self.nV), dtype=np.int64)
        for z in self.H:
            out += sign * (self.beta[z][int(self.pV[z][u])] - self.beta[z][int(self.pV[z][up])])
        return out % P


def run_case(label, G, H, Kv, Kinf, Ko, seeds):
    fails = []
    neg = {"N1": False, "N2": False, "N3": False, "N4": False}
    ntests = 0
    for seed in seeds:
        rng = np.random.default_rng(seed)
        Mo = Model(G, H, Kv, Kinf, Ko, rng)
        Mo.setup()
        # sanity: loc and Phi are homomorphisms, eta equivariant
        for _ in range(6):
            a = (rng.integers(0, P, size=(Mo.nV, Mo.nG, Mo.nV)), G[rng.integers(len(G))])
            b = (rng.integers(0, P, size=(Mo.nV, Mo.nG, Mo.nV)), G[rng.integers(len(G))])
            lhs = Mo.loc_D(Mo.mul(Mo.actTD, Mo.aglob, a, b))
            rhs = Mo.mul(Mo.actTD, Mo.aloc, Mo.loc_D(a), Mo.loc_D(b))
            if not (np.array_equal(lhs[0], rhs[0]) and lhs[1] == rhs[1]):
                fails.append(f"{label}: loc not a homomorphism")
            s = G[rng.integers(len(G))]
            if not np.array_equal(Mo.eta(Mo.actTD(s, a[0])), Mo.actTE(s, Mo.eta(a[0]))):
                fails.append(f"{label}: eta not equivariant")
            tE = rng.integers(0, P, size=(Mo.nW, Mo.nG, Mo.nV))
            lhs = Mo.Phi(tE, Mo.mul(Mo.actTD, Mo.aglob, a, b))
            rhs = Mo.mul(Mo.actTE, Mo.aglobE, Mo.Phi(tE, a), Mo.Phi(np.zeros_like(tE), b))
            # Phi on the semidirect product: (tE,a)(0,b) = (tE, ab)
            if not (np.array_equal(lhs[0], rhs[0]) and lhs[1] == rhs[1]):
                fails.append(f"{label}: Phi not a homomorphism")
        for x in G:
            xi = inverse(x)
            for u in Mo.vplaces:
                up = int(Mo.pV[xi][u])
                k = Mo.rM()
                # E-level gbar from one lift Y1, via Lemma 8.2(10) and the pushout Phi
                Y1 = Mo.random_lift(k, x)
                gE = Mo.gbar_E(u, x, Mo.Phi(Mo.constE(Mo.gamma(u, Y1)), Y1))
                # D-level gbar from an independent lift Y2
                Y2 = Mo.random_lift(k, x)
                gD = Mo.gbar_D(u, x, Y2)
                bp = Mo.betaprod(u, up)
                ntests += 1
                # (1) first equality mod Q_E
                if not Mo.inQ(Mo.QE, gE - Mo.norm(gD) - bp):
                    fails.append(f"{label} seed={seed} x={x} u={u}: first equality fails")
                # (2) consistent lifts
                gt = (gD + Mo.r_Dglob() + Mo.r_SD() + Mo.r_Dv()) % P
                tot = np.zeros_like(gt)
                indep = np.zeros_like(gt)
                for z in H:
                    zi = inverse(z)
                    gz_tilde = (Mo.actM(z, gt) + Mo.beta[z][int(Mo.pV[z][u])] - Mo.beta[z][int(Mo.pV[z][up])]) % P
                    Yz = Mo.translate(Mo.random_lift(k, x), zi, u)  # Gamma_{rho~ zeta^-1}
                    assert Yz[1] == compose(compose(z, x), zi)
                    gz = Mo.gbar_D(int(Mo.pV[z][u]), Yz[1], Yz)
                    if not Mo.inQ(Mo.QD, gz_tilde - gz):
                        fails.append(f"{label} seed={seed} x={x} u={u} z={z}: translate rule (upstream (1)) fails")
                    tot = (tot + gz_tilde) % P
                    indep = (indep + gz + Mo.r_Dglob() + Mo.r_SD() + Mo.r_Dv()) % P
                if not Mo.inQ(Mo.QE, tot - gE):
                    fails.append(f"{label} seed={seed} x={x} u={u}: consistent-lift product != gbar_E mod Q_E")
                # (3) weak form mod Q_D
                if not Mo.inQ(Mo.QD, indep - gE):
                    fails.append(f"{label} seed={seed} x={x} u={u}: independent product != gbar_E mod Q_D")
                # negative controls
                if not Mo.inQ(Mo.QE, indep - gE):
                    neg["N1"] = True
                if not Mo.inQ(Mo.QE, gE - Mo.norm(gD) - Mo.betaprod(u, up, sign=-1)):
                    neg["N2"] = True
                upw = int(Mo.pV[x][u])
                if not Mo.inQ(Mo.QE, gE - Mo.norm(gD) - Mo.betaprod(u, upw)):
                    neg["N3"] = True
                if not Mo.inQ(Mo.QE, gE - Mo.norm(gD)):
                    neg["N4"] = True
    return fails, neg, ntests


def main():
    S3 = gen_group([(1, 0, 2), (1, 2, 0)])
    e3 = (0, 1, 2)
    A3 = gen_group([(1, 2, 0)])
    T01 = [e3, (1, 0, 2)]
    D4 = gen_group([(1, 2, 3, 0), (3, 2, 1, 0)])  # symmetries of a square
    e4 = (0, 1, 2, 3)
    Z4 = gen_group([(1, 2, 3, 0)])
    C2 = [e4, (2, 3, 0, 1)]  # center of D4
    V4b = gen_group([(2, 3, 0, 1), (3, 2, 1, 0)])  # a Klein subgroup of D4 (normal)
    refl = [e4, (3, 2, 1, 0)]
    S4 = gen_group([(1, 0, 2, 3), (1, 2, 3, 0)])
    V4 = gen_group([(1, 0, 3, 2), (2, 3, 0, 1)])
    S3in4 = [g for g in S4 if g[3] == 3]
    A4 = gen_group([(1, 2, 0, 3), (1, 0, 3, 2)])
    cases = [
        # label, G, H (normal), K_v, K_inf, K_o, seeds
        ("S3/A3", S3, A3, T01, [e3], A3, [1, 2, 3]),
        ("S3/S3 (E=F)", S3, S3, T01, T01, A3, [4, 5]),
        ("S3/1 (D=E)", S3, [e3], T01, [e3], A3, [6]),
        ("D4/C2", D4, C2, refl, [e4], Z4, [7, 8]),
        ("D4/V4", D4, V4b, refl, C2, Z4, [9]),
        ("S4/V4", S4, V4, S3in4, gen_group([(1, 2, 3, 0), (3, 2, 1, 0)]), A4, [10]),
    ]
    all_fails = []
    for (label, G, H, Kv, Ki, Ko, seeds) in cases:
        fails, neg, n = run_case(label, G, H, Kv, Ki, Ko, seeds)
        all_fails += fails
        nontriv_H = len(H) > 1
        print(f"[{label}] |G|={len(G)} |H|={len(H)} tests={n} failures={len(fails)} negatives={neg}")
        # teeth: N2/N3/N4 must be detected in every case with |H|>1 (for H = 1 the beta-product is
        # beta(1)_u/beta(1)_u' = 1, so they are vacuous; N3 also needs some x with x u != x^-1 u);
        # N1 must be detected whenever H != 1 (Delta_D-ambiguity not killed mod Delta_E).
        if nontriv_H:
            for key in ("N1", "N2", "N4"):
                if not neg[key]:
                    all_fails.append(f"{label}: negative control {key} not detected (check has no teeth)")
        if nontriv_H and not neg["N3"]:
            all_fails.append(f"{label}: negative control N3 not detected")
        if not nontriv_H and neg["N1"]:
            all_fails.append(f"{label}: N1 detected although H = 1 (model error)")
    if all_fails:
        print("FAIL")
        for f in all_fails[:20]:
            print("  ", f)
        sys.exit(1)
    print("PASS: first equality mod D^x Delta_E D_v^x; consistent-lift second equality; "
          "independent-lift product only mod D^x Delta_D D_v^x (printed form ill-posed mod Delta_E).")


if __name__ == "__main__":
    main()
