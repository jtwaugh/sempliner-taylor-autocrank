"""Sanity check for shim/milne-without-ncf: the group-element identities that the
p.41-44 gluing argument reduces to, tested on random elements of a non-abelian
group (GL_3(F_7)), together with the Sh(g,f) composition calculus
Sh(g1,f1) o Sh(g2,f2) = Sh(g1 f1(g2), f1 f2) encoded on pairs (g, f).

Elements: bt (= b-tilde for mu), bt1, bt2 (b-tilde for mu_1, mu_2), gam (a rational
element gamma), gs (= gamma_*), g, h, u.  Conjugations conj_x(y) = x y x^{-1}.
All identities are checked as equalities of matrices; a mismatch raises.
"""
import random

import numpy as np

p = 7
n = 3
random.seed(7)
rng = np.random.default_rng(7)


def rand_gl():
    while True:
        M = rng.integers(0, p, size=(n, n))
        if round(np.linalg.det(M)) % p != 0:
            return M % p


def mul(*Ms):
    R = np.eye(n, dtype=np.int64)
    for M in Ms:
        R = (R @ M) % p
    return R


def inv(M):
    # adjugate inverse mod p
    det = int(round(np.linalg.det(M))) % p
    adj = np.round(np.linalg.inv(M) * np.linalg.det(M)).astype(np.int64) % p
    return (adj * pow(det, -1, p)) % p


def conj(x, y):
    return mul(x, y, inv(x))


def eq(A, B):
    return np.array_equal(A % p, B % p)


# Sh calculus on pairs (g, f) with f an inner automorphism conj_c (stored as c):
# Sh(g1,c1) o Sh(g2,c2) = Sh(g1 c1 g2 c1^{-1}, c1 c2).
def comp(S1, S2):
    g1, c1 = S1
    g2, c2 = S2
    return (mul(g1, conj(c1, g2)), mul(c1, c2))


I = np.eye(n, dtype=np.int64)
trials = 200
for _ in range(trials):
    bt, bt1, bt2, gam, gs, g, h, u = (rand_gl() for _ in range(8))
    # (a) p.43: gamma * b_{mu, conj_{gamma^-1} mu} = conj_b(gamma), with
    #     b_{mu,mu'} = bt' bt^{-1} and bt' = conj_{gamma^{-1}}(bt).
    b_mu_mu2 = mul(conj(inv(gam), bt), inv(bt))
    assert eq(mul(gam, b_mu_mu2), conj(bt, gam))
    # (b) p.43 reduction: Sh(conj_b g, conj_gam) o Sh(b' gs^{-1}, conj_gs)
    #     == Sh(conj_b(g gam) gs^{-1} gam^{-1}, conj_{gam gs}).
    lhs = comp((conj(bt, g), gam), (mul(b_mu_mu2, inv(gs)), gs))
    rhs = (mul(conj(bt, mul(g, gam)), inv(gs), inv(gam)), mul(gam, gs))
    assert eq(lhs[0], rhs[0]) and eq(lhs[1], rhs[1])
    # (c) p.42 triangle: h' = g gam h u; Sh(h'^{-1}, i) o Sh(g, conj_gam)
    #     = Sh(u^{-1}, 1) o Sh(gam^{-1}... ) : first entries h'^{-1} g = u^{-1} h^{-1} gam^{-1}.
    hp = mul(g, gam, h, u)
    assert eq(mul(inv(hp), g), mul(inv(u), inv(h), inv(gam)))
    #     and Sh(u gam^{-1}, conj_gam) o Sh(h^{-1}, 1) has first entry u h^{-1} gam^{-1}
    #     (p.39 (3) identity on the G-side); with u -> u^{-1} this matches.
    S = comp((mul(inv(u), inv(gam)), gam), (inv(h), I))
    assert eq(S[0], mul(inv(u), inv(h), inv(gam)))
    # (d) Hecke on components: conj_b(g) conj_b(h)^{-1} = conj_b(h g^{-1})^{-1}.
    assert eq(mul(conj(bt, g), inv(conj(bt, h))), inv(conj(bt, mul(h, inv(g)))))
    # (e) change of special point on components: b = bt2 bt1^{-1};
    #     conj_{bt2}(h)^{-1} b gs^{-1} == b gs^{-1} . gs conj_{bt1}(h)^{-1} gs^{-1}
    b12 = mul(bt2, inv(bt1))
    left = comp((inv(conj(bt2, h)), I), (mul(b12, inv(gs)), gs))
    right = comp((mul(b12, inv(gs)), gs), (inv(conj(bt1, h)), I))
    assert eq(left[0], right[0]) and eq(left[1], right[1])
    # (f) conj_{b^{-1}}-image of the decomposition: conj_b is a group isomorphism,
    #     so conj_b(h U h^{-1}) = conj_b(h) conj_b(U) conj_b(h)^{-1} (pointwise).
    assert eq(conj(bt, mul(h, u, inv(h))), mul(conj(bt, h), conj(bt, u), inv(conj(bt, h))))

# Falsification of (e) with the wrong order b = bt1^{-1} bt2 (should fail generically)
fails = 0
for _ in range(50):
    bt1, bt2, gs, h = (rand_gl() for _ in range(4))
    bwrong = mul(inv(bt1), bt2)
    l = comp((inv(conj(bt2, h)), I), (mul(bwrong, inv(gs)), gs))
    r = comp((mul(bwrong, inv(gs)), gs), (inv(conj(bt1, h)), I))
    fails += not eq(l[0], r[0])
assert fails > 40
print(f"{trials} random GL3(F7) trials: identities (a)-(f) OK; wrong-order b breaks (e) in {fails}/50")

# (g) p.42 twisted-cocycle substitution.  Fix sigma; phi = phi~(sigma) (values in G^nc),
#     gamma rational (so sigma(gamma) = gamma).  phi~_{mu'}(sigma) = gamma^{-1} phi gamma.
#     The defining relation phi~_{mu'} phi^{-1} = gs phi sigma(gs)^{-1} phi^{-1} determines
#     sigma(gs); check that then gamma gs = phi sigma(gamma gs) phi^{-1}, i.e. gamma gs is
#     fixed by the twisted Galois action (lies in G'(Q)).
for _ in range(trials):
    phi, gam, gs = rand_gl(), rand_gl(), rand_gl()
    lhs = mul(inv(gam), phi, gam, inv(phi))  # phi~_{mu'} phi~^{-1}
    # solve gs phi s^{-1} phi^{-1} = lhs  for s = sigma(gs)
    s_inv = mul(inv(phi), inv(gs), lhs, phi)
    s_ = inv(s_inv)
    sigma_gamgs = mul(gam, s_)
    assert eq(mul(gam, gs), mul(phi, sigma_gamgs, inv(phi)))
print("(g) twisted-cocycle substitution gamma*gamma_* in G'(Q): OK")
print("ALL CHECKS PASSED")
