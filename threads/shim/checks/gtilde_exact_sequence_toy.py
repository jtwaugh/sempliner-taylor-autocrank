"""Falsification check for the group G~_{E,psi}(A), its exact sequence (shim2 p.8, p.52) and the
action on labels (p.54, Lemma 4.2 (2),(5)) in a finite toy model with nontrivial centre.

Toy (toy_cocycles.py): Gamma = Z/2, G(E) = H = GL2(F3), Z(G)(E) = {+-I} (fixed by theta),
G(A_E) = H^3 (inert place + split pair), loc = diagonal.  No archimedean place is modelled, so
the quotient by Z(G)(Q) psiG(R) and the res_{C/R} part of the Label condition are omitted.

  G~(A) = {(zeta, g) : zeta in Z^1(Gamma, Z(G)(E)), g in H^3, (loc zeta)(^g psi) = psi}.
Tests, for many random adelic cocycles psi:
 SUB  G~(A) is closed under (zeta2,g2)(zeta1,g1) = (zeta2 zeta1, g2 g1) and inverses;
 EMB  z -> (^z 1, z^{-1}) maps Z(G)(E) into G~(A) homomorphically; g -> (1,g) identifies
      psiG(A) := {g : ^g psi = psi} (= fixed points of the psi-twisted action) with ker(zeta);
 EX   image of zeta = ker(Z^1(Gamma,Z) -> H^1(Gamma, psiG(A_E))), the latter computed
      independently as {z : exists k, z = k . Theta_psi(k)^{-1}};
      and |G~(A)| = |psiG(A)| * |image|  (exactness in the middle, by counting);
 LBL  the action (gamma,(zeta,g))(phi,b) = (^gamma phi zeta, gamma b g^{-1}) preserves labels,
      is an action, is transitive (Lemma 4.2(2)), and the stabilizer in G(E) x psiG(A) of (phi,b)
      is {(d, b^{-1} d b) : d in phiG(Q)} (Lemma 4.2(5));
 NEG  teeth: we check that the naive guess "image(zeta) = all of Z^1(Gamma,Z)" is FALSE for at
      least one psi (with the trivial Galois action and psi = 1 at the inert place, -I is not a
      twisted coboundary), so the kernel condition in the exact sequence is not vacuous in the model.
 Both the transpose-inverse and the trivial Gamma-action on GL2(F3) are tested.
"""
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toy_cocycles import (H, I, I3, inv, inv3, mul, mul3, diag, twisted,
                          is_cocycle, cob, fixed, all_H3, CENTER)
import toy_cocycles

rng = random.Random(11)
fails = []
def check(name, cond):
    if not cond:
        fails.append(name)

naive_false = 0
ACTIONS = {
    "transpose-inverse": toy_cocycles.theta,
    "trivial": (lambda a: a),
}
for act_name, theta in ACTIONS.items():
    def Theta(a, theta=theta):
        return (theta(a[0]), theta(a[2]), theta(a[1]))
    print("== Galois action on G(E):", act_name)
    ZCOC = [z for z in CENTER if is_cocycle(z, theta)]
    COC = [x for x in H if is_cocycle(x, theta)]
    H3 = all_H3()


    def cob3(g, w, act=Theta):
        return mul3(mul3(g, w), inv3(act(g)))


    def rand_adelic_cocycle(forced=None):
        # local cocycles at the inert place need not be global: pick any x0 with x0 theta(x0) = 1
        x0 = rng.choice(COC) if forced is None else forced
        y1 = rng.choice(H)
        return (x0, y1, inv(theta(y1)))


    for trial in range(4):
        psi = rand_adelic_cocycle(I if trial == 0 else None)
        # also twist psi at the inert place by a non-global-looking coboundary
        psi = cob3((rng.choice(H), I, I), psi)
        act_psi = twisted(Theta, psi, cubed=True)
        Gt = [(z, g) for z in ZCOC for g in H3 if mul3(diag(z), cob3(g, psi)) == psi]
        Gt_set = set(Gt)
        # SUB
        for _ in range(200):
            (z1, g1), (z2, g2) = rng.choice(Gt), rng.choice(Gt)
            check("SUB: closed", (mul(z2, z1), mul3(g2, g1)) in Gt_set)
            check("SUB: inverses", (inv(z1), inv3(g1)) in Gt_set)
        # EMB
        for z in CENTER:
            e = (cob(z, I, theta), inv3(diag(z)))
            check("EMB: Z(G)(E) -> G~", e in Gt_set)
        psiGA = [g for g in H3 if act_psi(g) == g]
        ker = [g for (z, g) in Gt if z == I]
        check("EMB: ker zeta = psiG(A)", sorted(ker) == sorted(psiGA))
        check("EMB: ^g psi = psi  <=>  g fixed by psi-twisted action",
              all((cob3(g, psi) == psi) == (act_psi(g) == g) for g in rng.sample(H3, 2000)))
        # EX
        image = {z for (z, g) in Gt}
        kernel_H1 = {z for z in ZCOC if any(diag(z) == cob3(k, I3, act_psi) for k in H3)}
        check("EX: image(zeta) = ker(Z^1(Z) -> H^1(psiG(A_E)))", image == kernel_H1)
        check("EX: |G~| = |psiG(A)| * |image|", len(Gt) == len(psiGA) * len(image))
        if image != set(ZCOC):
            naive_false += 1
        print(f"psi #{trial}: |G~(A)|={len(Gt)} |psiG(A)|={len(psiGA)} image={len(image)}/{len(ZCOC)}")

        # LBL: labels (phi,b): phi global cocycle, diag(phi) = ^b psi   (finite-place condition only)
        labels = [(x, b) for x in COC for b in H3 if diag(x) == cob3(b, psi)]
        if not labels:
            continue
        lab_set = set(labels)
        def act(gam, zg, lab):
            (z, g), (x, b) = zg, lab
            return (mul(cob(gam, x, theta), z), mul3(mul3(diag(gam), b), inv3(g)))
        for _ in range(100):
            lab = rng.choice(labels); gam = rng.choice(H); zg = rng.choice(Gt)
            new = act(gam, zg, lab)
            check("LBL: preserves labels", new in lab_set)
            gam2 = rng.choice(H); zg2 = rng.choice(Gt)
            comp = act(mul(gam2, gam), (mul(zg2[0], zg[0]), mul3(zg2[1], zg[1])), lab)
            check("LBL: is an action", comp == act(gam2, zg2, new))
        base = labels[0]
        orbit = {act(gam, zg, base) for gam in H for zg in Gt}
        check("LBL: transitive (Lemma 4.2(2))", orbit == lab_set)
        x, b = base
        phiGQ = fixed(twisted(theta, x))
        stab = [(gam, h) for gam in H for h in psiGA if act(gam, (I, h), base) == base]
        expected = sorted((d, mul3(mul3(inv3(b), diag(d)), b)) for d in phiGQ)
        check("LBL: stabilizer = (1 x conj_b^-1)(phiG(Q)) (Lemma 4.2(5))", sorted(stab) == expected)
        print(f"   labels={len(labels)} orbit={len(orbit)} |stab|={len(stab)} |phiG(Q)|={len(phiGQ)}")

check("NEG: kernel condition non-vacuous for some psi", naive_false > 0)
if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: G~ is a group, exact sequence holds in the toy, label action transitive with the stated stabilizer.")
