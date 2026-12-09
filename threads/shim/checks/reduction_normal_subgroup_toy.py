r"""Falsification check for the set-theoretic core of shim2 Lemma 3.3(4) (card reduction-normal-subgroup).

Finite toy of the adelic situation:
  A      = finite group standing in for G(A^infty)          (permutation group)
  N      = normal subgroup standing in for H(A^infty)
  pi     : A -> A/N, standing in for G(A^infty) -> (G/H)(A^infty)
  Gamma  = subgroup of A standing in for G(Q) (embedded diagonally); Gamma_H = Gamma cap N plays H(Q)
  U      = subgroup of A standing in for the open compact U
  Y      = a Gamma-set (disjoint union of coset spaces Gamma/Delta), standing in for Y with its G(Q)-action.

Claim tested (the proof's argument for (4)): if the UNIFORM condition
  (3')  pi(Gamma) cap pi(x U x^{-1}) = {1}   for every x in A
holds, then
  coprod_{h in Gamma N \ A / U}  Gamma_H \ ( N/(hUh^{-1} cap N) x Y )  -->  Gamma \ ( A/U x Y ),
  (a, y) |-> (a h U, y)
is well defined and bijective.

Tests:
 POS   (3') holds  ==> the map is well defined (independent of the U_h-coset representative and of the
       Gamma_H-orbit representative) and bijective   (must never fail);
 NEG   there are examples where (3) holds only for x = 1 (pi(Gamma) cap pi(U) = {1}) but (3') fails and
       the map is NOT injective.  This shows the uniform (conjugation-invariant) form (3') is what (4)
       needs, i.e. the referee's objection to deducing (4) from (3) at x = 1 alone is real.
 INFO  examples where (3') fails yet the map is still bijective (e.g. the offending elements act
       trivially), recorded only as information.
"""
import itertools
import random
import sys

random.seed(20261209)


def mul(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[i] for i in q)


def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    S = {e}
    frontier = [e]
    gens = [g for g in gens]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if y not in S:
                    S.add(y)
                    new.append(y)
        frontier = new
    return frozenset(S)


def direct_product_perm(n1, n2):
    """Generators of S_n1 x S_n2 acting on n1+n2 points."""
    n = n1 + n2
    gens = []
    for (a, b) in [(0, 1)] + ([(0, n1 - 1)] if n1 > 2 else []):
        p = list(range(n)); p[a], p[b] = p[b], p[a]
        gens.append(tuple(p))
    # n1-cycle
    p = list(range(n)); p[:n1] = list(range(1, n1)) + [0]; gens.append(tuple(p))
    p = list(range(n)); p[n1], p[n1 + 1] = p[n1 + 1], p[n1]; gens.append(tuple(p))
    p = list(range(n)); p[n1:] = [n1 + ((i + 1) % n2) for i in range(n2)]; gens.append(tuple(p))
    return gens, n


def run_case(A, N, Gamma, U, Ydeltas, n):
    e = tuple(range(n))
    # cosets
    def coset_N(a):
        return frozenset(mul(a, x) for x in N)

    def pi(a):
        return coset_N(a)

    piGamma = {pi(g) for g in Gamma}
    one = pi(e)
    cond3 = (piGamma & {pi(u) for u in U}) == {one}
    cond3u = all((piGamma & {pi(mul(mul(x, u), inv(x))) for u in U}) == {one} for x in A)

    # Gamma-set Y = disjoint union of Gamma/Delta (left cosets g Delta), Gamma acting by left mult.
    Y = []
    for k, D in enumerate(Ydeltas):
        seen = set()
        for g in Gamma:
            c = frozenset(mul(g, d) for d in D)
            if c not in seen:
                seen.add(c)
                Y.append((k, c))
    Yindex = {y: i for i, y in enumerate(Y)}

    def act(g, yi):
        k, c = Y[yi]
        return Yindex[(k, frozenset(mul(g, x) for x in c))]

    def leftU(a):
        return frozenset(mul(a, u) for u in U)

    # target: Gamma-orbits on A/U x Y
    AU = {}
    for a in A:
        AU.setdefault(leftU(a), a)
    tgt_orbit = {}
    norb = 0
    for cU in AU:
        for yi in range(len(Y)):
            if (cU, yi) in tgt_orbit:
                continue
            for g in Gamma:
                tgt_orbit[(leftU(mul(g, AU[cU])), act(g, yi))] = norb
            norb += 1

    # double cosets Gamma N \ A / U
    GN = closure(list(Gamma) + list(N), n)
    reps = []
    covered = set()
    for a in A:
        if a in covered:
            continue
        reps.append(a)
        for x in GN:
            for u in U:
                covered.add(mul(mul(x, a), u))

    GammaH = [g for g in Gamma if g in N]
    images = []
    well_defined = True
    for h in reps:
        Uh = frozenset(x for x in N if mul(mul(inv(h), x), h) in U)  # hUh^{-1} cap N
        # Gamma_H orbits on N/Uh x Y
        src_seen = {}
        for a in N:
            for yi in range(len(Y)):
                key = (frozenset(mul(a, x) for x in Uh), yi)
                if key in src_seen:
                    continue
                orbit_keys = []
                img = set()
                for g in GammaH:
                    ga = mul(g, a)
                    k2 = (frozenset(mul(ga, x) for x in Uh), act(g, yi))
                    orbit_keys.append(k2)
                    # well-definedness: every representative ga*x (x in U_h) of the U_h-coset, and every
                    # point of the Gamma_H-orbit, must map to the same target orbit
                    for x in Uh:
                        img.add(tgt_orbit[(leftU(mul(mul(ga, x), h)), act(g, yi))])
                for k2 in orbit_keys:
                    src_seen[k2] = True
                if len(img) != 1:
                    well_defined = False
                images.append(next(iter(img)))
    injective = len(images) == len(set(images))
    surjective = set(images) == set(range(norb))
    return cond3, cond3u, well_defined, injective, surjective


def random_subgroup(A, k):
    return closure(random.sample(sorted(A), k), len(next(iter(A))))


def main():
    gens, n = direct_product_perm(3, 3)  # S3 x S3, |A| = 36
    A = closure(gens, n)
    # N = S3 x 1 (normal); A/N = S3 non-abelian
    N = frozenset(a for a in A if all(a[i] == i for i in range(3, 6)))
    assert len(A) == 36 and len(N) == 6
    assert all(frozenset(mul(mul(x, a), inv(x)) for a in N) == N for x in A)

    gens2, n2 = direct_product_perm(4, 2)  # S4 x S2, |A| = 48; N = A4 x S2 (normal), A/N = Z/2
    A2 = closure(gens2, n2)
    A4 = [a for a in A2 if all(a[i] == i for i in (4, 5))]

    def sign(p):
        s, seen = 1, set()
        for i in range(len(p)):
            if i in seen:
                continue
            j, L = i, 0
            while j not in seen:
                seen.add(j); j = p[j]; L += 1
            s *= (-1) ** (L - 1)
        return s
    N2 = frozenset(a for a in A2 if sign(tuple(a[i] for i in range(4))) == 1)
    assert len(A2) == 48 and len(N2) == 24

    stats = dict(pos=0, pos_fail=0, neg=0, info=0, other=0)
    for (AA, NN, nn) in [(A, N, n), (A2, N2, n2)]:
        elems = sorted(AA)
        for trial in range(500):
            Gamma = closure(random.sample(elems, random.choice([1, 1, 2])), nn)
            U = closure(random.sample(elems, random.choice([0, 1, 1, 2])) or [tuple(range(nn))], nn)
            Gl = sorted(Gamma)
            Ydeltas = [closure(random.sample(Gl, min(len(Gl), random.choice([0, 1]))) or [tuple(range(nn))], nn)
                       for _ in range(random.choice([1, 2]))]
            c3, c3u, wd, inj, sur = run_case(AA, NN, Gamma, U, Ydeltas, nn)
            ok = wd and inj and sur
            if c3u:
                stats["pos"] += 1
                if not ok:
                    stats["pos_fail"] += 1
                    print("POS FAIL", Gamma, U, file=sys.stderr)
            elif c3 and not inj:
                stats["neg"] += 1
            elif ok:
                stats["info"] += 1
            else:
                stats["other"] += 1
    print(stats)
    assert stats["pos"] >= 50, "too few positive cases"
    assert stats["pos_fail"] == 0, "uniform (3') did not imply bijectivity of (4)"
    assert stats["neg"] >= 1, "no example showing (3) at x=1 alone is insufficient"
    print("PASS: POS (3') => (4) bijective in", stats["pos"], "cases; NEG non-uniform (3) breaks injectivity in",
          stats["neg"], "cases")


if __name__ == "__main__":
    main()
