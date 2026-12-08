"""Falsification check for the composition law of morphisms of rational Shimura data
(shim2 §4.1 p.51; printed with an index slip in the introduction p.8), and for the functoriality
of the induced map on labels (p.55-56).

Toy model (toy_cocycles.py): Gamma = Z/2, G(E) = GL2(F3) (theta = transpose-inverse), G(A_E) = H^3
with one inert place and one split pair, loc = diagonal.  All G_i are the base group; a morphism
(phi, g, f): (G1,psi1) -> (G2,psi2) is
   phi = global cocycle of G2,  g in G2(A_E) = H^3,  f = Ad k : G1 -> phi G2 Gamma-equivariant,
subject to   f o psi1 = (^{g^{-1}} psi2) . loc(phi)^{-1}        (paper p.51, first bullet).
Composite (paper p.51):  (phi2,g2,f2) o (phi1,g1,f1) = (f2(phi1) phi2, g2 f2(g1), f2 o f1).

Tests:
 M   the generated triples really satisfy the morphism condition, and conj_g o f maps the twisted
     fixed points psi1 G1(A) into psi2 G2(A)  (the paper's parenthetical remark);
 CMP the composite satisfies the morphism condition (well-definedness of composition);
 ASSOC associativity on random triples; identity (1,1,1) is a two-sided unit;
 LBL Label(phi,g,f)(phi1,b1) = ((f o phi1) phi, f(b1) g^{-1}) lands in Label(G2,psi2) (finite-place
     part of the Label condition), and Label(m2 o m1) = Label(m2) o Label(m1);
     equivariance Label(m)((gamma,h)(phi1,b1)) = (f(gamma), g f(h) g^{-1}) Label(m)(phi1,b1);
 NEG the composite with the g-factors in the other order (f2(g1) g2), and the reading of the intro's
     printed law with the same cocycle in both slots, (phi1, g2, f2), must fail somewhere.
"""
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toy_cocycles import (H, I, I3, inv, inv3, mul, mul3, theta, Theta, diag, conj, twisted,
                          is_cocycle, cob, fixed, adelic_fixed)

rng = random.Random(7)
fails = []
def check(name, cond):
    if not cond:
        fails.append(name)

COC = [x for x in H if is_cocycle(x, theta)]


def apply_f(k, y):          # f = Ad k on H
    return conj(k, y)


def apply_f3(k, y):
    return tuple(conj(k, t) for t in y)


def valid_f(k, x):
    """Ad k : (H,theta) -> (H, theta_x) is Gamma-equivariant."""
    tx = twisted(theta, x)
    return all(conj(k, theta(y)) == tx(conj(k, y)) for y in H)


def rand_adelic_cocycle():
    x0 = rng.choice(COC)
    y1 = rng.choice(H)
    w = (x0, y1, inv(theta(y1)))
    assert mul3(w, Theta(w)) == I3
    return w


def cob3(g, w):  # ^g w for a cocycle w of the base adelic group
    return mul3(mul3(g, w), inv3(Theta(g)))


def morphism_ok(m, psi1, psi2):
    x, g, k = m
    if not is_cocycle(x, theta) or not valid_f(k, x):
        return False
    lhs = apply_f3(k, psi1)
    rhs = mul3(cob3(inv3(g), psi2), inv3(diag(x)))
    return lhs == rhs


def make_morphism_from(psi1):
    """random (x,g,k) and the forced target psi2 with (x,g,k): (G,psi1)->(G,psi2)."""
    while True:
        x = rng.choice(COC)
        ks = [k for k in H if valid_f(k, x)]
        if ks:
            break
    k = rng.choice(ks)
    g = (rng.choice(H), rng.choice(H), rng.choice(H))
    # f o psi1 = (^{g^-1} psi2) x^{-1}  =>  ^{g^-1}psi2 = f(psi1) x  =>  psi2 = ^g (f(psi1) x)
    psi2 = cob3(g, mul3(apply_f3(k, psi1), diag(x)))
    check("M: psi2 is a cocycle", mul3(psi2, Theta(psi2)) == I3)
    return (x, g, k), psi2


def compose(m2, m1):
    x2, g2, k2 = m2
    x1, g1, k1 = m1
    return (mul(conj(k2, x1), x2), mul3(g2, apply_f3(k2, g1)), mul(k2, k1))


def label_ok(psi, lab):
    x, b = lab
    return is_cocycle(x, theta) and diag(x) == cob3(b, psi)


def label_map(m, lab):
    x, g, k = m
    x1, b1 = lab
    return (mul(conj(k, x1), x), mul3(apply_f3(k, b1), inv3(g)))


def twisted_fixed_sample(psi, n):
    act = twisted(Theta, psi, cubed=True)
    out = []
    while len(out) < n:
        y = (rng.choice(H), rng.choice(H), rng.choice(H))
        # project: random y0 fixed by twisted action at place 0, and (y1, act-determined y2)
        # solve for coordinate 2 using the split-pair structure: act swaps 1 and 2
        t = act((y[0], y[1], y[1]))
        cand = (y[0], y[1], t[1])
        if act(cand) == cand:
            out.append(cand)
    return out


neg = Counter()
for trial in range(40):
    psi1 = rand_adelic_cocycle()
    m1, psi2 = make_morphism_from(psi1)
    m2, psi3 = make_morphism_from(psi2)
    m3, psi4 = make_morphism_from(psi3)
    check("M1", morphism_ok(m1, psi1, psi2))
    check("M2", morphism_ok(m2, psi2, psi3))
    # conj_g o f maps psi1 G1(A) into psi2 G2(A)
    act1 = twisted(Theta, psi1, cubed=True)
    act2 = twisted(Theta, psi2, cubed=True)
    for y in twisted_fixed_sample(psi1, 5):
        z = apply_f3(m1[2], y)
        z = mul3(mul3(m1[1], z), inv3(m1[1]))
        check("M: conj_g o f lands in psi2 G2(A)", act2(z) == z)
    c21 = compose(m2, m1)
    check("CMP: composite is a morphism", morphism_ok(c21, psi1, psi3))
    check("ASSOC", compose(m3, compose(m2, m1)) == compose(compose(m3, m2), m1))
    ident = (I, I3, I)
    check("UNIT", compose(ident, m1) == m1 and compose(m1, ident) == m1)
    # negative controls
    x2, g2, k2 = m2; x1, g1, k1 = m1
    bad_g = (c21[0], mul3(apply_f3(k2, g1), g2), c21[2])
    if not morphism_ok(bad_g, psi1, psi3):
        neg["g-order"] += 1
    bad_phi = (mul(x2, conj(k2, x1)), c21[1], c21[2])
    if not morphism_ok(bad_phi, psi1, psi3):
        neg["phi-order"] += 1
    # intro p.8 literal reading: second factor carries the first factor's cocycle
    if x1 != x2 and not morphism_ok((x1, g2, k2), psi2, psi3):
        neg["intro-literal"] += 1
    # labels
    # build a label of (G,psi1): need diag(x) = ^b psi1 ; choose b so that ^b psi1 is diagonal
    labs = []
    for xg in COC:
        # search b with diag(xg) = cob3(b, psi1): coordinates independent
        sol = [None, None, None]
        for hh in H:
            if sol[0] is None and mul(mul(hh, psi1[0]), inv(theta(hh))) == xg:
                sol[0] = hh
        for hh in H:
            # coordinates 1,2: b1 psi1[1] theta(b2)^-1 = xg and b2 psi1[2] theta(b1)^-1 = xg
            b2 = theta(inv(mul(inv(mul(hh, psi1[1])), xg)))
            cand = (sol[0], hh, b2) if sol[0] is not None else None
            if cand and label_ok(psi1, (xg, cand)):
                labs.append((xg, cand))
                break
    check("LBL: labels exist", len(labs) > 0)
    for lab in labs[:4]:
        l2 = label_map(m1, lab)
        check("LBL: image is a label", label_ok(psi2, l2))
        check("LBL: functorial", label_map(c21, lab) == label_map(m2, l2))
        gam = rng.choice(H)
        hfix = twisted_fixed_sample(psi1, 1)[0]
        moved = (cob(gam, lab[0], theta), mul3(mul3(diag(gam), lab[1]), inv3(hfix)))
        check("LBL: action preserves labels", label_ok(psi1, moved))
        x, g, k = m1
        fg = conj(k, gam)
        gfh = mul3(mul3(g, apply_f3(k, hfix)), inv3(g))
        lhs = label_map(m1, moved)
        img = label_map(m1, lab)
        rhs = (cob(fg, img[0], theta), mul3(mul3(diag(fg), img[1]), inv3(gfh)))
        check("LBL: equivariance", lhs == rhs)

print("negative controls rejected:", dict(neg))
check("NEG: g-order variant rejected somewhere", neg["g-order"] > 0)
check("NEG: intro literal reading rejected somewhere", neg["intro-literal"] > 0)
if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: RSD composition law (p.51) closes, is associative and unital; Label map is functorial "
      "and equivariant; reordered/intro-literal variants fail.")
