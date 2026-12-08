"""Falsification check for Thm 3.5 (shim2 p.45-49) in a zero-dimensional, tau = 1 shadow.

What is modelled (see toy_cocycles.py): Gamma = Z/2, G(E) = GL2(F3) with theta = transpose-inverse,
G(A_E) = H^3 (one inert place, one split pair).  A "Shimura set"
    Sh(G)_U = G(Q) \\ G(A) / U ,  G(Q) = H^theta,  G(A) = (H^3)^Theta,
Sh(g,1): [y] -> [y g^{-1}] (level gUg^{-1}),  Sh(1,conj_d): [y] -> [d y d^{-1}].
Conj_1(G) = {(phi,b): phi cocycle of G(E), b in H^3, loc phi = ^b 1}  (paper p.25).
Phi(phi,b) is DEFINED exactly as in the proof of Thm 3.5 (p.45-46) with base point
(phi~,b~) = (1,1) (Milne's Phi(1,mu,1) = id): write (phi,b) = (^delta 1, delta h) and set
    Phi(phi,b) = Sh(1,conj_delta) o Sh(h,1).
We test (exhaustively / on random samples):
  W  well-definedness: independent of the choice of delta (the paper's argument p.46 using the
     stabilizer delta -> (delta, b^{-1} delta b)), and that it is a bijection of double cosets;
  T  G(E) x G(A) acts transitively on Conj_1 with stabilizer {(d, b^{-1} d b): d in phiG(Q)} (p.26);
  P1 property (1): Phi(phi,b) o Sh(g,1) = Sh(b g b^{-1},1) o Phi(phi,b);
  P3 property (3): Phi(^d phi, d b h) = Sh(1,conj_d) o Phi(phi,b) o Sh(h,1);
  C  closure (p.26): (phi1 phi2, b1 b2) in Conj_1(G) when (phi2,b2) in Conj_1(G), (phi1,b1) in Conj_1(phi2 G);
  P4 cocycle relation (4): Phi(phi1 phi2, b1 b2) = Phi_{phi2 G}(phi1,b1) o Phi_G(phi2,b2);
  NEG negative controls: the mis-ordered variants (phi2 phi1, b2 b1) / (phi1 phi2, b2 b1) must FAIL
     (otherwise the test has no teeth).
Limitations: tau = 1 only (no Galois action on the variety, no Taniyama-group input), zero-dimensional
(no Hermitian symmetric domain).  It tests the cocycle/twisting bookkeeping, not Milne's theorem.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toy_cocycles import (H, I, I3, inv, inv3, mul, mul3, theta, Theta, diag, conj, twisted,
                          is_cocycle, cob, fixed, adelic_fixed, all_H3)

rng = random.Random(20261207)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)


class TwistedGroup:
    """phi G for a global cocycle value x (cocycle of the base action)."""

    def __init__(self, x):
        self.x = x
        self.act = twisted(theta, x)
        self.act3 = twisted(Theta, diag(x), cubed=True)
        self.GQ = set(fixed(self.act))
        self.GA = None

    def ga(self):
        if self.GA is None:
            self.GA = adelic_fixed(self.act3)
        return self.GA


def double_coset_key(GQ, y, U):
    """canonical representative of GQ y U (U a list of elements of H^3)."""
    return min(mul3(mul3(diag(q), y), u) for q in GQ for u in U)


def Phi_on_point(grp, phi_x, b, y):
    """Phi(phi,b) evaluated on representative y in grp(A); phi_x is a cocycle of grp.
    Returns the list of all images obtained from all valid choices of delta (for W)."""
    outs = []
    for d in H:
        if cob(d, I, grp.act) != phi_x:  # need phi = ^d 1 in grp
            continue
        h = mul3(inv3(diag(d)), b)          # b = d h  with h in grp(A)
        assert grp.act3(h) == h, "h must be Theta-fixed"
        outs.append(mul3(mul3(diag(d), mul3(y, inv3(h))), inv3(diag(d))))
    return outs


base = TwistedGroup(I)
GA = base.ga()
print("|G(Q)| =", len(base.GQ), " |G(A)| =", len(GA))

# Conj_1(G): enumerate b for a few phi (all phi are coboundaries ^d 1 here).
def conj_data(grp, nsample):
    data = []
    for _ in range(nsample):
        d = rng.choice(H)
        x = cob(d, I, grp.act)                       # phi = ^d 1
        h = rng.choice(grp.ga())
        b = mul3(diag(d), h)
        assert mul3(mul3(b, I3), inv3(grp.act3(b))) == diag(x)  # loc phi = ^b 1
        data.append((x, b))
    return data


U = [I3]  # level: trivial (Sh is then a free G(Q)-orbit space)
U2 = [I3, diag((2, 0, 0, 2))]  # a nontrivial (central) level subgroup

# ---------- W: well-definedness + bijectivity
for (x, b) in conj_data(base, 6):
    tgt = TwistedGroup(x)
    for Ulev in (U, U2):
        bUb = [mul3(mul3(b, u), inv3(b)) for u in Ulev]
        imgs = {}
        for y in rng.sample(GA, 40):
            src_key = double_coset_key(base.GQ, y, Ulev)
            outs = Phi_on_point(base, x, b, y)
            keys = {double_coset_key(tgt.GQ, o, bUb) for o in outs}
            check("W: independent of delta", len(keys) == 1)
            # same double coset -> same image
            q = rng.choice(sorted(base.GQ)); u = rng.choice(Ulev)
            y2 = mul3(mul3(diag(q), y), u)
            k2 = {double_coset_key(tgt.GQ, o, bUb) for o in Phi_on_point(base, x, b, y2)}
            check("W: constant on double cosets", k2 == keys)
            imgs.setdefault(src_key, keys.pop())
        check("W: injective on sample", len(set(imgs.values())) == len(imgs))

# ---------- T: transitivity and stabilizer on Conj_1 (full enumeration for one phi)
x0 = cob(rng.choice(H), I, theta)
conj_set = [b for b in all_H3() if mul3(b, inv3(Theta(b))) == diag(x0)]
orbit = set()
d0 = None
b0 = conj_set[0]
stab = 0
for d in H:
    for h in GA:
        xx = cob(d, x0, theta)
        bb = mul3(mul3(diag(d), b0), inv3(h))
        if xx == x0 and bb == b0:
            stab += 1
            check("T: stabilizer has form (d, b^-1 d b)", h == mul3(mul3(inv3(b0), diag(d)), b0))
tgt0 = TwistedGroup(x0)
check("T: |Stab| = |phiG(Q)|", stab == len(tgt0.GQ))
# transitivity: count of Conj with fixed tau = |G(E)||G(A)|/|Stab| summed over phi in the class
all_phi = {cob(d, I, theta) for d in H}
total = sum(sum(1 for b in all_H3() if mul3(b, inv3(Theta(b))) == diag(xx)) for xx in all_phi)
check("T: transitive (orbit-stabilizer count)", total == len(H) * len(GA) // stab)
print("Conj_1 size", total, "= |G(E)||G(A)|/|Stab| =", len(H) * len(GA) // stab)

# ---------- P1, P3
def phi_map(grp, x, b, Ulev):
    tgt = TwistedGroup(x) if grp.x == I else TwistedGroup(mul(x, grp.x))
    bUb = [mul3(mul3(b, u), inv3(b)) for u in Ulev]
    return tgt, bUb, (lambda y: Phi_on_point(grp, x, b, y)[0])

for (x, b) in conj_data(base, 5):
    tgt, bUb, F = phi_map(base, x, b, U2)
    for _ in range(15):
        y = rng.choice(GA); g = rng.choice(GA)
        lhs = F(mul3(y, inv3(g)))                                   # Phi o Sh(g,1)
        bgb = mul3(mul3(b, g), inv3(b))
        rhs = mul3(F(y), inv3(bgb))                                  # Sh(bgb^-1,1) o Phi
        lvl = [mul3(mul3(bgb, u), inv3(bgb)) for u in bUb]
        check("P1", double_coset_key(tgt.GQ, lhs, lvl) == double_coset_key(tgt.GQ, rhs, lvl))
    for _ in range(15):
        d2 = rng.choice(H); h2 = rng.choice(GA); y = rng.choice(GA)
        x_new = cob(d2, x, theta); b_new = mul3(mul3(diag(d2), b), h2)
        tgt_new = TwistedGroup(x_new)
        lhs = Phi_on_point(base, x_new, b_new, y)[0]
        rhs = conj3 = mul3(mul3(diag(d2), F(mul3(y, inv3(h2)))), inv3(diag(d2)))
        lvl = [mul3(mul3(b_new, u), inv3(b_new)) for u in U2]
        check("P3", double_coset_key(tgt_new.GQ, lhs, lvl) == double_coset_key(tgt_new.GQ, rhs, lvl))

# ---------- C, P4, NEG
neg_hits = {"b2b1": 0, "phi2phi1": 0}
ntests = 0
for (x2, b2) in conj_data(base, 6):
    G2 = TwistedGroup(x2)                     # phi2 G
    for (x1, b1) in conj_data(G2, 4):         # (phi1,b1) in Conj_1(phi2 G)
        check("C: phi1 is a cocycle of phi2 G", is_cocycle(x1, G2.act))
        x12 = mul(x1, x2); b12 = mul3(b1, b2)
        check("C: phi1phi2 cocycle of G", is_cocycle(x12, theta))
        check("C: loc(phi1phi2) = ^{b1b2} 1", mul3(b12, inv3(Theta(b12))) == diag(x12))
        G12 = TwistedGroup(x12)
        check("C: (phi1 phi2)G = phi1(phi2 G) as Gamma-groups",
              all(G12.act(y) == twisted(G2.act, x1)(y) for y in H))
        lvl = [mul3(mul3(b12, u), inv3(b12)) for u in U2]
        for _ in range(8):
            y = rng.choice(GA)
            lhs = Phi_on_point(base, x12, b12, y)[0]
            mid = Phi_on_point(base, x2, b2, y)[0]
            rhs = Phi_on_point(G2, x1, b1, mid)[0]
            ntests += 1
            check("P4 cocycle relation", double_coset_key(G12.GQ, lhs, lvl) == double_coset_key(G12.GQ, rhs, lvl))
            # negative control 1: b2 b1 instead of b1 b2
            b21 = mul3(b2, b1)
            if mul3(b21, inv3(Theta(b21))) != diag(x12):
                neg_hits["b2b1"] += 1
            else:
                alt = Phi_on_point(base, x12, b21, y)[0]
                lvl21 = [mul3(mul3(b21, u), inv3(b21)) for u in U2]
                if double_coset_key(G12.GQ, alt, lvl21) != double_coset_key(G12.GQ, rhs, lvl):
                    neg_hits["b2b1"] += 1
            # negative control 2: phi2 phi1 (as plain product) is generally not even a cocycle of G
            if not is_cocycle(mul(x2, x1), theta) or mul(x2, x1) != x12:
                neg_hits["phi2phi1"] += 1
print("P4 instances tested:", ntests, " negative-control failures detected:", neg_hits)
check("NEG: b2b1 variant must fail somewhere", neg_hits["b2b1"] > 0)
check("NEG: phi2phi1 variant must fail somewhere", neg_hits["phi2phi1"] > 0)

if fails:
    from collections import Counter
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: Thm 3.5 toy (tau=1) properties W,T,P1,P3,C,P4 hold; mis-ordered variants are rejected.")
