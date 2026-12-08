"""Finite toy model of the cocycle bookkeeping in Sempliner-Taylor (shim2).

Not a check by itself: helper imported by the shim checks.

Model
-----
* Gamma = Gal(E/Q) is Z/2 = {1, c}.  A 1-cocycle phi: Gamma -> X (X a group with
  an involutive Gamma-action theta) is determined by x = phi(c) with x * theta(x) = 1.
* "G(E)"   = H = GL(2, F_3) with theta = transpose-inverse (an involutive automorphism
  fixing the centre {+-I} pointwise).
* "G(A_E)" = H^3 with Theta(y0, y1, y2) = (theta y0, theta y2, theta y1): place 0 is
  "inert", places 1,2 are a "split pair" swapped by c.  loc = diagonal H -> H^3 is
  Gamma-equivariant.  G(Q) = H^theta, G(A) = (H^3)^Theta.
* Twisting by a cocycle x: theta_x(y) = x theta(y) x^{-1}  (paper: sigma*g = ad phi(sigma)(sigma g)).
* Twisted product (paper p.18-19): psi in Z^1(phi G), phi in Z^1(G):
  (psi phi)(c) = psi(c) phi(c)  is a cocycle of G.
* Coboundary action (paper ^g phi): (^g phi)(c) = g phi(c) theta(g)^{-1}  (theta = the action of
  the group in which phi is a cocycle).
"""
import itertools
import random

P = 3


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P,
            (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P)


def det(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def inv(a):
    d = det(a)
    di = pow(d, P - 2, P)
    return ((a[3] * di) % P, (-a[1] * di) % P, (-a[2] * di) % P, (a[0] * di) % P)


I = (1, 0, 0, 1)
H = [m for m in itertools.product(range(P), repeat=4) if det(m) != 0]
assert len(H) == 48
CENTER = [m for m in H if all(mul(m, h) == mul(h, m) for h in H)]
assert sorted(CENTER) == sorted([(1, 0, 0, 1), (2, 0, 0, 2)])


def transpose(a):
    return (a[0], a[2], a[1], a[3])


def theta(a):  # transpose-inverse: involutive automorphism of GL2
    return inv(transpose(a))


assert all(theta(theta(h)) == h for h in H)
assert all(theta(mul(a, b)) == mul(theta(a), theta(b)) for a in H[:12] for b in H)


def conj(k, y):
    return mul(mul(k, y), inv(k))


# ---- products over H^3 ("adelic" points)
def mul3(a, b):
    return tuple(mul(x, y) for x, y in zip(a, b))


def inv3(a):
    return tuple(inv(x) for x in a)


def Theta(a):
    return (theta(a[0]), theta(a[2]), theta(a[1]))


def diag(x):
    return (x, x, x)


I3 = diag(I)


# ---- twisted Gamma-actions (functions of the cocycle value)
def twisted(action, x, cubed=False):
    """Return y -> x action(y) x^{-1}  (x is an element of H or H^3)."""
    if cubed:
        return lambda y: mul3(mul3(x, action(y)), inv3(x))
    return lambda y: mul(mul(x, action(y)), inv(x))


def is_cocycle(x, action, cubed=False):
    if cubed:
        return mul3(x, action(x)) == I3
    return mul(x, action(x)) == I


def cob(g, x, action, cubed=False):
    """^g phi for phi(c)=x in the group with Gamma-action `action`."""
    if cubed:
        return mul3(mul3(g, x), inv3(action(g)))
    return mul(mul(g, x), inv(action(g)))


def cocycles(action):
    return [x for x in H if is_cocycle(x, action)]


def fixed(action):
    return [y for y in H if action(y) == y]


H3_ALL = None


def all_H3():
    global H3_ALL
    if H3_ALL is None:
        H3_ALL = [tuple(t) for t in itertools.product(H, repeat=3)]
    return H3_ALL


def adelic_fixed(action3):
    # (H^3)^Theta-type fixed points; for Theta-like actions coordinate 2 is determined by 1,
    # but we enumerate honestly.
    return [y for y in all_H3() if action3(y) == y]


def random_adelic_cocycle(action3, rng):
    """Random cocycle w (w * action3(w) = 1) obtained as a coboundary twist of a random
    diagonal global cocycle and a random local modification at the inert place."""
    while True:
        y = (rng.choice(H), rng.choice(H), rng.choice(H))
        if mul3(y, action3(y)) == I3:
            return y
