"""Falsification check for Lemma 2.1 of shim2 (p.13) as used in Lemma 4.2(2),(3) (card
label-transitivity), with NON-ABELIAN G and Z(G) != G.

Finite model.  Gamma = Gal(E/Q) is a finite group; G(E) is a finite non-abelian group M with a
Gamma-action theta : Gamma -> Aut(M); Z = Z(M) carries the induced action.  The role of G^ad(E) is
played by a Gamma-stable subgroup A of Aut(M) containing Inn(M) = M/Z, with Gamma acting by
conjugation through theta.  "Z(G) connected" (G(E) -> G^ad(E) onto, by Hilbert 90 for the E-split
torus Z) corresponds to A = Inn(M); "Z(G) disconnected" (G^ad(E)/im G(E) = H^1(E,Z) != 0) corresponds
to A strictly bigger than Inn(M).  Places: every cyclic subgroup of Gamma is a decomposition group
(Chebotarev), so ker^1 = classes whose restriction to every cyclic subgroup is trivial; the local
H^1(Gal(E_w/Q_v), G(E_w)) is modelled by H^1(D, M) (Shapiro).  One subgroup D_inf = <c> of order <= 2
plays the real place.  Inflation-injectivity + the Hasse principle for G^ad are modelled by checking
triviality in H^1(Gamma, A) directly.

Tests:
 PROOF  (the proved case, A = Inn(M)): for every theta and every x in ker^1(Gamma, M) whose image in
        H^1(Gamma, A) is trivial, x lies in the image of H^1(Gamma, Z) -> H^1(Gamma, M) (exactness of
        Z -> M -> M/Z), and every lift zeta is locally trivial in M.
 INF    (archimedean adjustment): with A = Inn(M), and c of order 2 as the real place, if every class
        of ker(H^1(<c>,Z) -> H^1(<c>,M)) is delta_c(gamma) for some gamma in A^Gamma that lifts to M
        (the analogue of "each component of G^ad(R) meets G^ad(Q)_E"), then every x in ker^1 has a
        central lift zeta with zeta|<c> trivial in H^1(<c>, Z) -- the paper's o(gamma) trick, checked
        exhaustively.  Also checks the trick itself: zeta * o(gamma)^{-1} has the same image in
        H^1(Gamma, M) as zeta.
 NONEXACT (the referee's objection): with A strictly bigger than Inn(M), find classes x in H^1(Gamma,M)
        with trivial image in H^1(Gamma, A) but NOT in the image of H^1(Gamma, Z): exactness of
        H^1(Z) -> H^1(G) -> H^1(G^ad) fails when G(E) -> G^ad(E) is not onto.  Required to occur, and
        each witness must have nonzero obstruction a*Inn in (A/Inn)^Gamma modulo the image of A^Gamma.
 ker^1 GAP (reported, not asserted): the same search restricted to x in ker^1.  In every model here it
        finds none -- the local conditions kill the obstruction -- but these finite models identify the
        local groups with restrictions of the global one (Shapiro), which is much stronger than the real
        situation, so this is weak evidence only.
 HEIS   M = Heis(Z/8) with Gamma = (Z/8)^x acting through the Grunwald-Wang character: nontrivial
        ker^1(Gamma, M); every ker^1 class with trivial image in H^1(Gamma, M/Z) has a locally trivial
        central lift (PROOF on a nontrivial class), while a class with nontrivial image in H^1(Gamma,M/Z)
        exists and has no central lift (in the toy the 'adjoint' M/Z violates the Hasse principle that the
        paper uses for G^ad).
This does not decide Lemma 2.1 for a disconnected centre: it confirms the proved case (exactness when
G(E) -> G^ad(E) is onto, plus the o(gamma) adjustment at the real place) and confirms that the paper's
one-line step is not a formal consequence of the Hasse principle for G^ad.
"""
import itertools
import sys

fails = []


def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)


# ---------------------------------------------------------------- finite groups as Cayley tables
class Grp:
    def __init__(self, elems, mul):
        self.el = list(elems)
        self.ix = {e: i for i, e in enumerate(self.el)}
        n = len(self.el)
        self.n = n
        self.m = [[self.ix[mul(a, b)] for b in self.el] for a in self.el]
        self.e = next(i for i in range(n) if all(self.m[i][j] == j for j in range(n)))
        self.inv = [next(j for j in range(n) if self.m[i][j] == self.e) for i in range(n)]

    def mul(self, a, b):
        return self.m[a][b]

    def gens(self):
        # greedy small generating set
        gs, H = [], {self.e}
        for g in range(self.n):
            if g not in H:
                gs.append(g)
                H = self.closure(gs)
                if len(H) == self.n:
                    break
        return gs

    def closure(self, gs):
        H = {self.e}
        frontier = [self.e]
        while frontier:
            new = []
            for h in frontier:
                for g in gs:
                    k = self.m[h][g]
                    if k not in H:
                        H.add(k)
                        new.append(k)
            frontier = new
        return H

    def center(self):
        return [z for z in range(self.n) if all(self.m[z][g] == self.m[g][z] for g in range(self.n))]


def automorphisms(G):
    gs = G.gens()
    auts = []
    for imgs in itertools.product(range(G.n), repeat=len(gs)):
        f = {G.e: G.e}
        frontier = [G.e]
        ok = True
        while frontier and ok:
            new = []
            for h in frontier:
                for g, ig in zip(gs, imgs):
                    k = G.m[h][g]
                    v = G.m[f[h]][ig]
                    if k in f:
                        if f[k] != v:
                            ok = False
                            break
                    else:
                        f[k] = v
                        new.append(k)
                if not ok:
                    break
            frontier = new
        if not ok or len(f) != G.n or len(set(f.values())) != G.n:
            continue
        if all(f[G.m[a][b]] == G.m[f[a]][f[b]] for a in range(G.n) for b in range(G.n)):
            auts.append(tuple(f[i] for i in range(G.n)))
    return auts


def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[q[i]] for i in range(len(q)))


def pinv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


# ---------------------------------------------------------------- nonabelian H^1 by brute force
def cocycles(Gam, act, M_n, M_mul, M_e):
    """act(s, m) = s.m.  Returns list of cocycles as tuples indexed by Gam elements."""
    gs = Gam.gens()
    out = []
    for vals in itertools.product(range(M_n), repeat=len(gs)):
        x = {Gam.e: M_e}
        frontier = [Gam.e]
        ok = True
        while frontier and ok:
            new = []
            for s in frontier:
                for g, xg in zip(gs, vals):
                    t = Gam.m[s][g]
                    v = M_mul(x[s], act(s, xg))
                    if t in x:
                        if x[t] != v:
                            ok = False
                            break
                    else:
                        x[t] = v
                        new.append(t)
                if not ok:
                    break
            frontier = new
        if not ok:
            continue
        if all(x[Gam.m[s][t]] == M_mul(x[s], act(s, x[t])) for s in range(Gam.n) for t in range(Gam.n)):
            out.append(tuple(x[s] for s in range(Gam.n)))
    return out


def cobound_orbit(x, Gam, act, M_n, M_mul, M_inv, sub=None):
    S = range(Gam.n) if sub is None else sub
    return {tuple(M_mul(M_mul(m, x[s]), act(s, M_inv[m])) if True else 0 for s in S) for m in range(M_n)}


def is_trivial(x, Gam, act, M_n, M_mul, M_inv, M_e, sub):
    S = list(sub)
    target = tuple(x[s] for s in S)
    for m in range(M_n):
        if all(target[i] == M_mul(m, act(s, M_inv[m])) for i, s in enumerate(S)):
            return True
    return False


def cohomologous(x, y, Gam, act, M_n, M_mul, M_inv):
    # y(s) = m x(s) s(m)^-1 for some m
    for m in range(M_n):
        if all(y[s] == M_mul(M_mul(m, x[s]), act(s, M_inv[m])) for s in range(Gam.n)):
            return True
    return False


# ---------------------------------------------------------------- concrete groups
def q8():
    # quaternion group as pairs (sign, unit) with unit in 1,i,j,k
    tab = {('1', '1'): (1, '1'), ('1', 'i'): (1, 'i'), ('1', 'j'): (1, 'j'), ('1', 'k'): (1, 'k'),
           ('i', '1'): (1, 'i'), ('i', 'i'): (-1, '1'), ('i', 'j'): (1, 'k'), ('i', 'k'): (-1, 'j'),
           ('j', '1'): (1, 'j'), ('j', 'i'): (-1, 'k'), ('j', 'j'): (-1, '1'), ('j', 'k'): (1, 'i'),
           ('k', '1'): (1, 'k'), ('k', 'i'): (1, 'j'), ('k', 'j'): (-1, 'i'), ('k', 'k'): (-1, '1')}
    els = [(s, u) for s in (1, -1) for u in '1ijk']

    def mul(a, b):
        s, u = tab[(a[1], b[1])]
        return (a[0] * b[0] * s, u)
    return Grp(els, mul)


def dihedral(n):
    els = [(r, f) for f in (0, 1) for r in range(n)]

    def mul(a, b):
        r1, f1 = a
        r2, f2 = b
        return ((r1 + (-r2 if f1 else r2)) % n, f1 ^ f2)
    return Grp(els, mul)


def abelian(*ns):
    els = list(itertools.product(*[range(k) for k in ns]))
    return Grp(els, lambda a, b: tuple((x + y) % k for x, y, k in zip(a, b, ns)))


def subgroups_containing(auts_grp, base_idx):
    """All subgroups of the finite group auts_grp (a Grp) that contain the subset base_idx."""
    res = set()
    elems = range(auts_grp.n)
    base = auts_grp.closure(list(base_idx))
    # generate by adding up to 2 extra generators (enough for the small cases here)
    res.add(frozenset(base))
    for a in elems:
        H = auts_grp.closure(list(base) + [a])
        res.add(frozenset(H))
        for b in elems:
            res.add(frozenset(auts_grp.closure(list(H) + [b])))
    return res


def run_case(Mname, M, Gname, Gam):
    auts = automorphisms(M)
    Aut = Grp(auts, compose)
    inn = sorted({Aut.ix[tuple(M.m[M.m[g][h]][M.inv[g]] for h in range(M.n))] for g in range(M.n)})
    Zl = M.center()
    Zset = set(Zl)
    # conj map M -> Aut index
    conj = [Aut.ix[tuple(M.m[M.m[g][h]][M.inv[g]] for h in range(M.n))] for g in range(M.n)]
    # homomorphisms Gamma -> Aut
    gg = Gam.gens()
    homs = []
    for imgs in itertools.product(range(Aut.n), repeat=len(gg)):
        f = {Gam.e: Aut.e}
        frontier = [Gam.e]
        ok = True
        while frontier and ok:
            new = []
            for s in frontier:
                for g, ig in zip(gg, imgs):
                    t = Gam.m[s][g]
                    v = Aut.m[f[s]][ig]
                    if t in f:
                        if f[t] != v:
                            ok = False
                            break
                    else:
                        f[t] = v
                        new.append(t)
                if not ok:
                    break
            frontier = new
        if ok and all(f[Gam.m[s][t]] == Aut.m[f[s]][f[t]] for s in range(Gam.n) for t in range(Gam.n)):
            homs.append(tuple(f[s] for s in range(Gam.n)))
    # cyclic subgroups of Gamma
    cyc = sorted({frozenset(Gam.closure([s])) for s in range(Gam.n)}, key=len)
    invols = [s for s in range(Gam.n) if s != Gam.e and Gam.m[s][s] == Gam.e]
    Asubs = subgroups_containing(Aut, inn)
    stats = dict(proof_x=0, inf_cases=0, gap=0, gap_all=0, ker1_nontriv=0)
    gap_examples = []
    for th in homs:
        actM = lambda s, m, th=th: Aut.el[th[s]][m]
        cocM = cocycles(Gam, actM, M.n, M.mul, M.e)
        # classes
        classes = []
        for x in cocM:
            if not any(cohomologous(x, y, Gam, actM, M.n, M.mul, M.inv) for y in classes):
                classes.append(x)
        ker1 = [x for x in classes
                if all(is_trivial(x, Gam, actM, M.n, M.mul, M.inv, M.e, D) for D in cyc)]
        cocZ = [z for z in cocM if all(v in Zset for v in z)]
        stats['ker1_nontriv'] += sum(1 for x in ker1 if not is_trivial(x, Gam, actM, M.n, M.mul, M.inv, M.e, range(Gam.n)))

        def central_lifts(x):
            return [z for z in cocZ if cohomologous(z, x, Gam, actM, M.n, M.mul, M.inv)]

        for Aidx in Asubs:
            A = sorted(Aidx)
            # Gamma-stable?
            if not all(Aut.m[Aut.m[th[s]][a]][Aut.inv[th[s]]] in Aidx for s in range(Gam.n) for a in A):
                continue
            actA = lambda s, a, th=th: Aut.m[Aut.m[th[s]][a]][Aut.inv[th[s]]]
            is_inn = (len(A) == len(inn))
            if not is_inn:
                # non-exactness of H^1(Z) -> H^1(M) -> H^1(A) over ALL classes (not only ker^1)
                for x in classes:
                    xA = tuple(conj[v] for v in x)
                    if any(all(xA[s] == Aut.m[a][actA(s, Aut.inv[a])] for s in range(Gam.n)) for a in A) \
                            and not central_lifts(x):
                        stats['gap_all'] += 1
                        if len(gap_examples) < 2:
                            a_s = [a for a in A
                                   if all(xA[s] == Aut.m[a][actA(s, Aut.inv[a])] for s in range(Gam.n))]
                            AGam = [a for a in A if all(actA(s, a) == a for s in range(Gam.n))]
                            innAG = {Aut.m[i][b] for i in inn for b in AGam}
                            nonzero = len(a_s) > 0 and all(a not in innAG for a in a_s)
                            gap_examples.append((th, len(A), x, nonzero))
            for x in ker1:
                xA = tuple(conj[v] for v in x)
                trivA = any(all(xA[s] == Aut.m[a][actA(s, Aut.inv[a])] for s in range(Gam.n)) for a in A)
                if not trivA:
                    continue
                lifts = central_lifts(x)
                if is_inn:
                    stats['proof_x'] += 1
                    check(f"PROOF {Mname}/{Gname} theta={th}: x has a central lift", len(lifts) > 0)
                    for z in lifts:
                        check("PROOF lift locally trivial in M",
                              all(is_trivial(z, Gam, actM, M.n, M.mul, M.inv, M.e, D) for D in cyc))
                    # archimedean adjustment
                    for c in invols:
                        Dc = [Gam.e, c]
                        # ker(H^1(<c>,Z) -> H^1(<c>,M)): central values z with z * c(z) = 1 trivial in M
                        Zc = [zv for zv in Zl if M.m[zv][actM(c, zv)] == M.e]
                        def zc_triv_in_Z(zv):
                            return any(zv == M.m[u][actM(c, M.inv[u])] for u in Zl)
                        def zc_triv_in_M(zv):
                            return any(zv == M.m[u][actM(c, M.inv[u])] for u in range(M.n))
                        kerZc = [zv for zv in Zc if zc_triv_in_M(zv)]
                        # A^Gamma elements that lift to M (G^ad(Q)_E analogue): inner by g with g^-1 s(g) central
                        AGam_E = [g for g in range(M.n)
                                  if all(M.m[M.inv[g]][actM(s, g)] in Zset for s in range(Gam.n))]
                        def o(g):  # cocycle s -> g s(g)^-1, central
                            return tuple(M.m[g][actM(s, M.inv[g])] for s in range(Gam.n))
                        hyp = all(any(zc_triv_in_Z(M.m[o(g)[c]][M.inv[zv]]) for g in AGam_E)
                                  for zv in kerZc)
                        if not hyp or not lifts:
                            continue
                        stats['inf_cases'] += 1
                        z0 = lifts[0]
                        # o(g) is trivial in H^1(Gamma,M) and multiplying by it preserves the image
                        for g in AGam_E:
                            zz = tuple(M.m[z0[s]][M.inv[o(g)[s]]] for s in range(Gam.n))
                            check("INF zeta*o(gamma)^-1 same image", cohomologous(zz, z0, Gam, actM, M.n, M.mul, M.inv))
                        good = any(zc_triv_in_Z(z[c]) for z in lifts)
                        check(f"INF {Mname}/{Gname} theta={th} c={c}: lift trivial at real place", good)
                else:
                    if not lifts:
                        stats['gap'] += 1
    return stats, gap_examples


def heisenberg():
    """Non-abelian M with NONTRIVIAL ker^1: M = Heis(Z/8) = {(a,b,c)}, (a,b,c)(a',b',c') =
    (a+a', b+b', c+c'+ab'), centre Z = {(0,0,c)} = Z/8, M/Z = (Z/8)^2.  Gamma = (Z/8)^x acts by
    u.(a,b,c) = (a, ub, uc), so Z is the Grunwald-Wang module of label_ker1_toy and M/Z = Z/8 + Z/8(u).
    Decomposition groups: the three cyclic subgroups.  Counts ker^1(Gamma, M), and checks that every
    ker^1 class whose image in H^1(Gamma, M/Z) is trivial has a central lift that is locally trivial
    (exactness -- the step valid when G(E) -> G^ad(E) is onto), while classes with nontrivial image in
    H^1(Gamma, M/Z) exist and have no central lift (in this toy the 'adjoint' M/Z has nontrivial
    ker^1, so the Hasse principle for G^ad that the paper invokes is exactly what excludes them)."""
    N = 8
    GAM = [1, 3, 5, 7]
    DS = [[1, 3], [1, 5], [1, 7]]

    def mul(x, y):
        return ((x[0] + y[0]) % N, (x[1] + y[1]) % N, (x[2] + y[2] + x[0] * y[1]) % N)

    def inv(x):
        a, b, c = x
        return ((-a) % N, (-b) % N, (-c + a * b) % N)

    def act(u, x):
        return (x[0], (u * x[1]) % N, (u * x[2]) % N)

    E = (0, 0, 0)
    els = [(a, b, c) for a in range(N) for b in range(N) for c in range(N)]
    check("HEIS inverse", all(mul(x, inv(x)) == E for x in els))
    check("HEIS action is by automorphisms",
          all(act(u, mul(x, y)) == mul(act(u, x), act(u, y)) for u in GAM for x in els[::37] for y in els[::41]))

    def is_coc(x):
        return all(x[(s * t) % N] == mul(x[s], act(s, x[t])) for s in GAM for t in GAM)

    cocs = []
    for X in els:
        if mul(X, act(3, X)) != E:
            continue
        for Y in els:
            if mul(Y, act(5, Y)) != E:
                continue
            x = {1: E, 3: X, 5: Y, 7: mul(X, act(3, Y))}
            if is_coc(x):
                cocs.append(x)

    def triv_on(x, S):
        return any(all(x[s] == mul(m, act(s, inv(m))) for s in S) for m in els)

    def canon(x):
        return min(tuple(mul(mul(m, x[s]), act(s, inv(m))) for s in GAM) for m in els)

    reps = {}
    for x in cocs:
        if all(triv_on(x, D) for D in DS):
            reps.setdefault(canon(x), x)
    ker1 = list(reps.values())
    nontriv = [x for x in ker1 if not triv_on(x, GAM)]
    print(f"HEIS(Z/8), Gamma=(Z/8)^x: #ker^1(Gamma,M) = {len(ker1)} (nontrivial: {len(nontriv)})")
    check("HEIS ker^1 nontrivial (non-vacuous test)", len(nontriv) > 0)
    cent = [x for x in cocs if all(x[s][0] == 0 and x[s][1] == 0 for s in GAM)]

    def ad_trivial(x):  # image in H^1(Gamma, M/Z), M/Z = (a,b) with u.(a,b) = (a,ub)
        return any(all(x[s][0] == 0 and x[s][1] == (q - s * q) % N for s in GAM) for q in range(N))

    n_ad_triv = n_ad_non = 0
    for x in ker1:
        cx = canon(x)
        lifts = [z for z in cent if canon(z) == cx]
        if ad_trivial(x):
            n_ad_triv += 1
            check("HEIS PROOF: ad-trivial ker^1 class has a central lift", len(lifts) > 0)
            check("HEIS PROOF: the central lift is locally trivial in M",
                  all(all(triv_on(z, D) for D in DS) for z in lifts))
        else:
            n_ad_non += 1
            check("HEIS: ad-nontrivial class has no central lift", len(lifts) == 0)
    print(f"  ker^1 classes with trivial image in H^1(M/Z): {n_ad_triv} (all centrally liftable); "
          f"with nontrivial image: {n_ad_non} (no central lift)")
    check("HEIS PROOF exercised on a nontrivial class",
          any(ad_trivial(x) and not triv_on(x, GAM) for x in ker1))
    check("HEIS ad-nontrivial ker^1 classes exist", n_ad_non > 0)


def main():
    cases = [("Q8", q8()), ("D8", dihedral(4)), ("D12", dihedral(6))]
    gams = [("Z2", abelian(2)), ("Z2xZ2", abelian(2, 2)), ("Z4", abelian(4))]
    total = dict(proof_x=0, inf_cases=0, gap=0, gap_all=0, ker1_nontriv=0)
    examples = []
    for Mname, M in cases:
        for Gname, Gam in gams:
            st, ex = run_case(Mname, M, Gname, Gam)
            print(f"{Mname:6s} Gamma={Gname:6s} proof-case x checked={st['proof_x']:4d} "
                  f"real-place cases={st['inf_cases']:4d} nontrivial ker1={st['ker1_nontriv']:3d} "
                  f"non-exact H1 witnesses={st['gap_all']:4d} ker1 GAP witnesses={st['gap']:3d}")
            for k in total:
                total[k] += st[k]
            examples += [(Mname, Gname) + e for e in ex]
    check("PROOF case exercised (some x with Z != G checked)", total['proof_x'] > 0)
    check("INF case exercised", total['inf_cases'] > 0)
    check("NONEXACT: H^1(Z)->H^1(M)->H^1(A) fails to be exact for some model with A != Inn",
          total['gap_all'] > 0)
    print(f"  ker^1 GAP witnesses (x in ker^1, trivial in H^1(A), no central lift): {total['gap']}")
    heisenberg()
    for e in examples[:4]:
        Mname, Gname, th, nA, x, nonzero = e
        print(f"  non-exactness witness: M={Mname} Gamma={Gname} theta={th} |A|={nA} x={x} "
              f"obstruction coset outside Inn*A^Gamma: {nonzero}")
        check("non-exactness witness has nonzero obstruction in (A/Inn)^Gamma / A^Gamma", nonzero)
    if fails:
        print(f"FAILED ({len(fails)})")
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
