#!/usr/bin/env python3
"""Falsification check for kott/b-element-properties (5)(c) (kott5 Lemma 8.10(3), case C = D):

    bbar_{eta_{D/E,*} a+, v, mu, tau} = bbar_{a+, v, mu, tau}   in Q_D(T),   a+ in H(D/F)^+_D.

Reuses the finite end-to-end model of checks/g_element_eta_pushforward.py (imported, not
modified): G = Gal(D/F), normal H = Gal(D/E), ideles M = F_p[G x V_D], with models
D_v (v-orbit columns), Dglob = iota(F_p[G]) (model of D^x), S_D (inf-orbit columns, model of
Delta_D), S_E (H-invariant part of S_D, model of Delta_E).  gbar_D and gbar_E are computed from
the DEFINITION (explicit extensions, loc, Lemma 8.2(10), pushout) with randomized lifts.

Torus: X_*(T) = F_p[G/H] (regular Gal(E/F)-lattice, so T is split by E and H acts trivially),
T(A_D) = X_* (x) M with diagonal G-action; lambda = lambda_rho a random element of X_*
(H-fixed automatically);  lambda(x) = lambda (x) x.
Q_D(T) = T(A_D) / N with the model
    N = X_*(x)D_v + X_*(x)Dglob + (X_*(x)S_D)^G      ((X_*(x)S_D)^G models closure T(F)T(F_inf)^0).
(p = 101 is prime to |G|, so G-invariants are exact.)

Defining products (card, Definition):
  level E (eta_* a+ in H(E/F)^+_D):  sum_{eta in G/H} eta~^{-1}[ lambda (x) (X_E(eta~) + g) ],
      X_E(th) = eta(beta(th))_{w(u')} - eta(beta(th))_{w(u)},  g a lift of gbar_E, eta~ RANDOM
      coset representatives;
  level D (a+ in H(D/F)^+_D, D in the role of E, no lifts): sum_{th in G} th^{-1}[ lambda (x) (X_D(th) + g0) ],
      X_D(th) = beta(th)_{u'} - beta(th)_u,  g0 a lift of gbar_D.
Here u = u(rho~_0) in the v-orbit, x = tau^{rho^_0} in G, u' = x^{-1} u.

Positive checks (every x in G, every u in the v-orbit, several random triples / lifts):
  (P1) the claim with g = an independent random lift of gbar_E (noise in Q_E) and g0 a random lift
       of gbar_D (noise in Q_D), random eta~: tests (5)(c) together with the lift-independence (0);
  (P2) the proof's route: g = sum_zeta g~_zeta with g~_zeta = zeta(g0) + beta(zeta)_{zeta u}
       - beta(zeta)_{zeta u'} (upstream Part 2, one lift g0 for all zeta);
  (P3) the proof's regrouping identity factor by factor, in A_D^x mod D^x D_v^x (X_*-free):
       for each (eta~, zeta), X_D^{rho0 zeta}(eta~) - X_D^{rho0 zeta}(zeta^{-1}) + zeta^{-1}(g0)
       == zeta^{-1}( X_D^{rho0}(zeta eta~) + g0 )    (Lemma 6.9 at level D).
Negative controls (must be detected, else the check has no teeth):
  (N1) g = sum of INDEPENDENTLY lifted gbar_{rho~ zeta^{-1}} (each with its own Delta_D = S_D noise):
       must fail for some instance whenever H != 1 -- Q_D(T) does NOT kill the Delta_D-ambiguities,
       so the consistent-lift form of upstream Part 2 is genuinely needed;
  (N2) g = N_{D/E}(g0) without the beta-product B;   (N3) level D with u' := x u.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g_element_eta_pushforward import (  # noqa: E402
    P, Model, compose, gen_group, inverse,
)


class TorusModel:
    def __init__(self, Mo, rng):
        self.Mo = Mo
        G, H = Mo.G, Mo.H
        Hs = set(H)
        cos = []
        seen = set()
        for g in G:
            c = frozenset(compose(g, h) for h in Hs)
            if c not in seen:
                seen.add(c)
                cos.append(c)
        self.cosets = cos
        self.nX = len(cos)
        ci = {c: i for i, c in enumerate(cos)}
        self.pX = {s: np.array([ci[frozenset(compose(s, y) for y in c)] for c in cos]) for s in G}
        self.lam = np.array(rng.integers(1, P, size=self.nX), dtype=np.int64)
        self.gens = G  # test invariance against all of G (small groups)

    def act(self, s, t):  # t: (nX, nG, nV)
        Mo = self.Mo
        out = np.zeros_like(t)
        for i in range(self.nX):
            out[self.pX[s][i]] = Mo.actM(s, t[i])
        return out

    def lam_of(self, m):
        return (self.lam[:, None, None] * m[None, :, :]) % P

    def inN(self, t):
        """t in X(x)D_v + X(x)Dglob + (X(x)S_D)^G ?"""
        Mo = self.Mo
        t = t.copy() % P
        t[:, :, Mo.vplaces] = 0  # kill X(x)D_v
        oplaces = [u for u in range(Mo.nV) if Mo.orbit[u] == "o"]
        # X(x)Dglob part is determined by the o-columns (all equal to r)
        r = t[:, :, oplaces[0]].copy()
        for u in oplaces:
            if not np.array_equal(t[:, :, u], r):
                return False
        t = (t - r[:, :, None]) % P
        t[:, :, Mo.vplaces] = 0
        if t[:, :, oplaces].any():
            return False
        # remainder must be supported on inf columns and G-invariant
        for s in self.gens:
            if not np.array_equal(self.act(s, t) % P, t):
                return False
        return True


def bbar_E(Mo, Tm, u, up, g, reps):
    out = np.zeros((Tm.nX, Mo.nG, Mo.nV), dtype=np.int64)
    w, wp = Mo.wof[u], Mo.wof[up]
    for th in reps:
        XE = (Mo.betaE[th][wp] - Mo.betaE[th][w]) % P
        out = (out + Tm.act(inverse(th), Tm.lam_of((XE + g) % P))) % P
    return out


def XD(Mo, th, u, up):
    return (Mo.beta[th][up] - Mo.beta[th][u]) % P


def bbar_D(Mo, Tm, u, up, g0):
    out = np.zeros((Tm.nX, Mo.nG, Mo.nV), dtype=np.int64)
    for th in Mo.G:
        out = (out + Tm.act(inverse(th), Tm.lam_of((XD(Mo, th, u, up) + g0) % P))) % P
    return out


def inQvD(Mo, m):
    """m in D^x D_v^x (model Dglob + D_v)."""
    m = m.copy() % P
    m[:, Mo.vplaces] = 0
    nonv = [u for u in range(Mo.nV) if u not in set(Mo.vplaces)]
    r = m[:, nonv[0]].copy()
    return all(np.array_equal(m[:, c], r) for c in nonv)


def run_case(label, G, H, Kv, Kinf, Ko, seeds):
    fails = []
    neg = {"N1": False, "N2": False, "N3": False}
    n = 0
    for seed in seeds:
        rng = np.random.default_rng(seed)
        Mo = Model(G, H, Kv, Kinf, Ko, rng)
        Mo.setup()
        Tm = TorusModel(Mo, rng)
        for x in G:
            xi = inverse(x)
            for u in Mo.vplaces:
                up = int(Mo.pV[xi][u])
                k = Mo.rM()
                Y1 = Mo.random_lift(k, x)
                gE = Mo.gbar_E(u, x, Mo.Phi(Mo.constE(Mo.gamma(u, Y1)), Y1))
                gD = Mo.gbar_D(u, x, Mo.random_lift(k, x))
                reps = [sorted(c)[rng.integers(len(c))] for c in Tm.cosets]
                # independent random lifts
                g = (gE + Mo.r_Dglob() + Mo.r_Dv() + Mo.norm(Mo.r_SD())) % P
                g0 = (gD + Mo.r_Dglob() + Mo.r_Dv() + Mo.r_SD()) % P
                bD = bbar_D(Mo, Tm, u, up, g0)
                n += 1
                # (P1)
                if not Tm.inN(bbar_E(Mo, Tm, u, up, g, reps) - bD):
                    fails.append(f"{label} seed={seed} x={x} u={u}: (P1) bbar_eta* != bbar")
                # (P2) consistent lift from one g0
                gc = np.zeros_like(g0)
                indep = np.zeros_like(g0)
                for z in H:
                    zu, zup = int(Mo.pV[z][u]), int(Mo.pV[z][up])
                    gc = (gc + Mo.actM(z, g0) + Mo.beta[z][zu] - Mo.beta[z][zup]) % P
                    zi = inverse(z)
                    Yz = Mo.translate(Mo.random_lift(k, x), zi, u)
                    gz = Mo.gbar_D(zu, Yz[1], Yz)
                    indep = (indep + gz + Mo.r_Dglob() + Mo.r_Dv() + Mo.r_SD()) % P
                if not Tm.inN(bbar_E(Mo, Tm, u, up, gc, reps) - bD):
                    fails.append(f"{label} seed={seed} x={x} u={u}: (P2) consistent-lift route fails")
                # (P3) regrouping identity, factor by factor
                for th in reps:
                    for z in H:
                        zi = inverse(z)
                        zu, zup = int(Mo.pV[zi][u]), int(Mo.pV[zi][up])  # u(rho0 z) = z^{-1} u
                        lhs = (XD(Mo, th, zu, zup) - XD(Mo, zi, zu, zup) + Mo.actM(zi, g0)) % P
                        rhs = Mo.actM(zi, (XD(Mo, compose(z, th), u, up) + g0) % P)
                        if not inQvD(Mo, lhs - rhs):
                            fails.append(f"{label} seed={seed} x={x} u={u}: (P3) regrouping fails")
                # negatives
                if not Tm.inN(bbar_E(Mo, Tm, u, up, indep, reps) - bD):
                    neg["N1"] = True
                if not Tm.inN(bbar_E(Mo, Tm, u, up, Mo.norm(g0), reps) - bD):
                    neg["N2"] = True
                upw = int(Mo.pV[x][u])
                if not Tm.inN(bbar_E(Mo, Tm, u, up, g, reps) - bbar_D(Mo, Tm, u, upw, g0)):
                    neg["N3"] = True
    return fails, neg, n


def main():
    S3 = gen_group([(1, 0, 2), (1, 2, 0)])
    e3 = (0, 1, 2)
    A3 = gen_group([(1, 2, 0)])
    T01 = [e3, (1, 0, 2)]
    D4 = gen_group([(1, 2, 3, 0), (3, 2, 1, 0)])
    e4 = (0, 1, 2, 3)
    Z4 = gen_group([(1, 2, 3, 0)])
    C2 = [e4, (2, 3, 0, 1)]
    V4b = gen_group([(2, 3, 0, 1), (3, 2, 1, 0)])
    refl = [e4, (3, 2, 1, 0)]
    S4 = gen_group([(1, 0, 2, 3), (1, 2, 3, 0)])
    V4 = gen_group([(1, 0, 3, 2), (2, 3, 0, 1)])
    S3in4 = [g for g in S4 if g[3] == 3]
    A4 = gen_group([(1, 2, 0, 3), (1, 0, 3, 2)])
    cases = [
        ("S3/A3", S3, A3, T01, [e3], A3, [1, 2]),
        ("S3/S3 (E=F)", S3, S3, T01, T01, A3, [3]),
        ("S3/1 (D=E)", S3, [e3], T01, [e3], A3, [4]),
        ("D4/C2", D4, C2, refl, [e4], Z4, [5, 6]),
        ("D4/V4", D4, V4b, refl, C2, Z4, [7]),
        ("S4/V4", S4, V4, S3in4, gen_group([(1, 2, 3, 0), (3, 2, 1, 0)]), A4, [8]),
    ]
    all_fails = []
    for (label, G, H, Kv, Ki, Ko, seeds) in cases:
        fails, neg, n = run_case(label, G, H, Kv, Ki, Ko, seeds)
        all_fails += fails
        print(f"[{label}] |G|={len(G)} |H|={len(H)} tests={n} failures={len(fails)} negatives={neg}")
        if len(H) > 1:
            for key in ("N1", "N2"):
                if not neg[key]:
                    all_fails.append(f"{label}: negative control {key} not detected (no teeth)")
        if not neg["N3"]:
            all_fails.append(f"{label}: negative control N3 not detected (no teeth)")
        if len(H) == 1 and neg["N1"]:
            all_fails.append(f"{label}: N1 detected although H = 1 (model error)")
    if all_fails:
        print("FAIL")
        for f in all_fails[:20]:
            print("  ", f)
        sys.exit(1)
    print("PASS: Lemma 8.10(3) (C = D) holds in Q_D(T) with arbitrary lifts; consistent-lift route and "
          "level-D regrouping verified; independent Delta_D-lifts are NOT killed in Q_D(T).")


if __name__ == "__main__":
    main()
