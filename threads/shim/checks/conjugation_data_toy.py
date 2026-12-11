"""Falsification check for the conjugation-data card (shim2 §2.5 p.25-26), self-contained.

Finite shadow
-------------
* Gamma = Gal(E/Q) = Z/2 = {1, c}.  A 1-cocycle phi of Gamma in a group X with involutive action
  theta is determined by x = phi(c) with x * theta(x) = 1.
* "G(E)" = H = GL2(F3), theta = transpose-inverse.  H^1(Gamma, H) has TWO classes: the trivial one
  (6 cocycles) and a nontrivial one (12 cocycles, e.g. [[0,2],[2,0]]).  Both are used below.
* "G(A_E^infty)" = H x H with Theta(y1, y2) = (theta y2, theta y1): a SPLIT pair of places swapped by c.
  loc = diagonal.  In this model every global cocycle is locally a coboundary (bΘ(b)^{-1} = diag(x) is
  solvable for every cocycle x), which is the shadow of res^infty loc phi_{G,Y,tau} = 1: the global class
  may be nontrivial while all finite places are trivial.  G(Q) = H^theta, G(A^infty) = (H x H)^Theta.
* Twist by a cocycle x (paper sigma*g = ad phi(sigma)(sigma g)): theta_x(y) = x theta(y) x^{-1}, and
  Theta_x(y) = diag(x) Theta(y) diag(x)^{-1}.
* Twisted product (paper p.18-19): psi a cocycle for theta_x, then (psi phi)(c) = psi(c) x.
* Coboundary action: (^g phi)(c) = g x act(g)^{-1} with act the action of the group phi lives in.

What is tested (exhaustively unless stated)
  CLASSES  H^1 has a nontrivial class; both classes occur as phi_2 and as phi_1 below.
  (1)      for EACH class K: the action (gamma,h)(x,b) = (^gamma x, diag(gamma) b h^{-1}) preserves
           Conj_K = {(x,b): x in K, bΘ(b)^{-1} = diag(x)}, is transitive (explicit orbit), and the
           stabilizer of a base point equals {(d, b^{-1} d b): d in H^{theta_x}} as a SET.
  (2A)     for all cocycles x2 of theta and all cocycles x1 of theta_{x2}: x1 x2 is a cocycle of theta,
           and theta_{x1 x2} = (theta_{x2})_{x1} pointwise.
  (2B)     for all such (x1,x2), sampled b2 with loc, and ALL b1 with b1 Theta_{x2}(b1)^{-1} = diag(x1):
           (b1 b2) Θ(b1 b2)^{-1} = diag(x1 x2).
  (iii)    ^g-equivariance: conj_g(x1) is a cocycle of theta_{^g x2} and conj_g(x1) * ^g x2 = ^g(x1 x2).
  (3)      associativity for chains x3, x2 in Z^1(theta_{x3}), x1 in Z^1(theta_{x2 x3}); the cocycle sets of
           theta_{x2 x3} and (theta_{x3})_{x2} coincide.
  NEG1     (x1 x2, b2 b1) violates the local condition for some (x1,x2,b1,b2).
  NEG2     if x1 is a cocycle for the UNtwisted theta (instead of theta_{x2}), x1 x2 fails to be a cocycle
           for some nontrivial x2.
  NEG3     inert-place model Theta_inert = theta on one copy of H: the nontrivial class is NOT locally
           trivial there (so the split model is needed for a faithful shadow, and the class is genuinely
           nontrivial).
Not modelled: kappa, the real place, Steps C-D of the proof (no Kottwitz invariant in a finite group).
"""
import itertools
import random
import sys
from collections import Counter

P = 3
rng = random.Random(20261210)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P,
            (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P)


def det(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def inv(a):
    d = det(a)
    di = pow(d, P - 2, P)
    return ((a[3] * di) % P, (-a[1] * di) % P, (-a[2] * di) % P, (a[0] * di) % P)


def theta(a):
    return inv((a[0], a[2], a[1], a[3]))


def conj(k, y):
    return mul(mul(k, y), inv(k))


I = (1, 0, 0, 1)
H = [m for m in itertools.product(range(P), repeat=4) if det(m) != 0]
assert len(H) == 48 and all(theta(theta(h)) == h for h in H)
assert all(theta(mul(a, b)) == mul(theta(a), theta(b)) for a in H for b in H[::5])


def twisted(act, x):
    return lambda y: mul(mul(x, act(y)), inv(x))


def cocycles(act):
    return [x for x in H if mul(x, act(x)) == I]


def cob(g, x, act):
    return mul(mul(g, x), inv(act(g)))


def fixed(act):
    return [y for y in H if act(y) == y]


def classes(act):
    """H^1 as a list of frozensets of cocycle values."""
    Z = cocycles(act)
    seen, out = set(), []
    for x in Z:
        if x in seen:
            continue
        K = frozenset(cob(g, x, act) for g in H)
        seen |= K
        out.append(K)
    return out


# --- adelic (two swapped places)
def mul2(a, b):
    return (mul(a[0], b[0]), mul(a[1], b[1]))


def inv2(a):
    return (inv(a[0]), inv(a[1]))


def Theta(y):
    return (theta(y[1]), theta(y[0]))


def diag(x):
    return (x, x)


def twisted2(act2, x):
    return lambda y: mul2(mul2(diag(x), act2(y)), inv2(diag(x)))


H2 = [(a, b) for a in H for b in H]
GA = [y for y in H2 if Theta(y) == y]
assert len(GA) == 48


def loc_solutions(x, act2):
    """all b in H^2 with b act2(b)^{-1} = diag(x)."""
    return [b for b in H2 if mul2(b, inv2(act2(b))) == diag(x)]


# ---------- CLASSES
K = classes(theta)
sizes = sorted(len(k) for k in K)
print("H^1(Z/2, GL2(F3)) class sizes:", sizes)
check("CLASSES: a nontrivial class exists", len(K) == 2 and sizes == [6, 12])
triv = next(k for k in K if I in k)
nontriv = next(k for k in K if I not in k)

# every cocycle is locally a coboundary in the split model
check("split model: every cocycle locally trivial", all(loc_solutions(x, Theta) for x in cocycles(theta)))

# ---------- (1) for each class
for Kname, Kset in (("trivial", triv), ("nontrivial", nontriv)):
    Conj = {(x, b) for x in Kset for b in loc_solutions(x, Theta)}
    x0, b0 = min(Conj)
    # action preserves Conj and the orbit of (x0,b0) is all of Conj
    orbit = set()
    for g in H:
        xg = cob(g, x0, theta)
        for h in GA:
            pair = (xg, mul2(mul2(diag(g), b0), inv2(h)))
            check(f"(1) {Kname}: action lands in Conj", pair in Conj)
            orbit.add(pair)
    check(f"(1) {Kname}: transitive", orbit == Conj)
    stab = {(g, h) for g in H for h in GA
            if cob(g, x0, theta) == x0 and mul2(mul2(diag(g), b0), inv2(h)) == b0}
    GQ_tw = fixed(twisted(theta, x0))                       # _phi G(Q)
    expected = {(d, mul2(mul2(inv2(b0), diag(d)), b0)) for d in GQ_tw}
    check(f"(1) {Kname}: stabilizer = {{(d, b^-1 d b): d in phiG(Q)}}", stab == expected)
    check(f"(1) {Kname}: b^-1 d b is Galois-fixed", all(Theta(h) == h for (_, h) in expected))
    print(f"(1) {Kname}: |Conj| = {len(Conj)}, |Stab| = {len(stab)} = |phiG(Q)| = {len(GQ_tw)},"
          f" |G(E)||G(A)|/|Stab| = {48 * 48 // len(stab)}")
    check(f"(1) {Kname}: orbit-stabilizer", len(Conj) * len(stab) == 48 * 48)

# ---------- (2A), (2B), (iii), NEG1, NEG2
n_pairs = n_nontriv_pairs = 0
neg1 = neg2 = 0
for x2 in cocycles(theta):
    act2 = twisted(theta, x2)
    Act2 = twisted2(Theta, x2)
    Z1 = cocycles(act2)
    K2 = classes(act2)
    check("(2A) twisted group also has two classes", len(K2) == 2)
    triv2 = next(k for k in K2 if I in k)                   # trivial class of the twisted group
    b2 = rng.choice(loc_solutions(x2, Theta))
    for x1 in Z1:
        n_pairs += 1
        if x2 in nontriv and x1 not in triv2:
            n_nontriv_pairs += 1
        x12 = mul(x1, x2)
        check("(2A) x1 x2 is a cocycle of G", mul(x12, theta(x12)) == I)
        act12 = twisted(theta, x12)
        act_iter = twisted(act2, x1)
        check("(2A) theta_{x1x2} = (theta_{x2})_{x1}", all(act12(y) == act_iter(y) for y in H))
        for b1 in loc_solutions(x1, Act2):
            b12 = mul2(b1, b2)
            check("(2B) loc(x1 x2) = ^{b1 b2} 1", mul2(b12, inv2(Theta(b12))) == diag(x12))
            b21 = mul2(b2, b1)
            if mul2(b21, inv2(Theta(b21))) != diag(x12):
                neg1 += 1
        # (iii) ^g-equivariance
        g = rng.choice(H)
        x2g = cob(g, x2, theta)
        x1g = conj(g, x1)
        check("(iii) conj_g x1 is a cocycle of theta_{^g x2}", mul(x1g, twisted(theta, x2g)(x1g)) == I)
        check("(iii) (conj_g x1)(^g x2) = ^g(x1 x2)", mul(x1g, x2g) == cob(g, x12, theta))
    # NEG2: untwisted cocycle x1 in place of a theta_{x2}-cocycle
    for x1 in cocycles(theta):
        if mul(mul(x1, x2), theta(mul(x1, x2))) != I:
            neg2 += 1
print(f"(2) pairs (x1,x2) tested: {n_pairs}; with x2 nontrivial and x1 nontrivial in the twisted group: {n_nontriv_pairs}")
check("(2) nontrivial/nontrivial pairs occur", n_nontriv_pairs > 0)
check("NEG1: b2 b1 violates the local condition somewhere", neg1 > 0)
check("NEG2: untwisted cocycle x1 gives a non-cocycle product somewhere", neg2 > 0)
print(f"NEG1 hits: {neg1}; NEG2 hits: {neg2}")

# ---------- (3) associativity
n3 = 0
for x3 in rng.sample(cocycles(theta), 6):
    act3 = twisted(theta, x3)
    for x2 in cocycles(act3):
        x23 = mul(x2, x3)
        Zdirect = set(cocycles(twisted(theta, x23)))
        Ziter = set(cocycles(twisted(act3, x2)))
        check("(3) cocycle sets of theta_{x2x3} and (theta_{x3})_{x2} coincide", Zdirect == Ziter)
        for x1 in rng.sample(sorted(Zdirect), 3):
            n3 += 1
            check("(3) (x1 x2) x3 = x1 (x2 x3)", mul(mul(x1, x2), x3) == mul(x1, x23))
            b3 = rng.choice(loc_solutions(x3, Theta))
            b2 = rng.choice(loc_solutions(x2, twisted2(Theta, x3)))
            b1 = rng.choice(loc_solutions(x1, twisted2(Theta, x23)))
            lhs, rhs = mul2(mul2(b1, b2), b3), mul2(b1, mul2(b2, b3))
            check("(3) (b1 b2) b3 = b1 (b2 b3) and satisfies loc", lhs == rhs and
                  mul2(lhs, inv2(Theta(lhs))) == diag(mul(mul(x1, x2), x3)))
print(f"(3) chains tested: {n3}")

# ---------- NEG3: inert model
inert_ok = all(any(mul(b, inv(theta(b))) == x for b in H) for x in triv)
inert_bad = sum(1 for x in nontriv if not any(mul(b, inv(theta(b))) == x for b in H))
check("NEG3: nontrivial class not locally trivial at an inert place", inert_ok and inert_bad == len(nontriv))
print(f"NEG3: inert place — trivial class locally trivial: {inert_ok}; nontrivial cocycles with no b: {inert_bad}/{len(nontriv)}")

if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: (1) on both classes, (2A),(2B),(iii),(3) hold; negative controls NEG1-NEG3 fire.")
