"""Finite (torsion) model of the c-factor step in kott5 p.86-87 (C-level eta_{D/E,*} on H^+).

Claim tested (Key Lemma of [[rigidified-eta-composition]], one place v at a time):
  For c in T_{2,D}(A_F) and u | w | v with  c_u in C_u^x X_{D,C}  one has
      (i)  c_u in D_u^x (X_{D,C} cap C_D)          ("the decomposition can be chosen G-invariant")
      (ii) eta(c)_w = N_{D/E}(c_u) in C_w^x X_{E,C}.
  (iii) see below.
Model (additive): H = Gal(C/F) a finite group, G = Gal(C/D) and GE = Gal(C/E) normal in H, G <= GE.
One place v of F with decomposition group Z of a place c0 of C.  The local unit group at a place of
C is L = Z/m; for an archimedean v with |Z| = 2 the generator acts by -1 (complex conjugation on
mu_m in C^x); otherwise trivially.  A_v = Ind_Z^H L (the v-part of the ideles of C, torsion only).
Places of D (resp. E) over v = G-orbits (resp. GE-orbits) of places of C.  C_u = part of A_v
supported on the places over u, D_u = C_u^G.  Connected components (torsion part): (D_u^x)^0 = C_u^G
if v archimedean and D_u = C (i.e. the conjugation is not in G), else 0; Delta_D = sum_u (D_u^x)^0,
Delta_E likewise.  This keeps exactly the two facts the proof uses:
  (S) local pieces at distinct places are independent (support injectivity), and
  (F) C_u^x cap Delta_D = (D_u^x)^0, which is NONZERO at complex u (the kott5 p.85 erratum).
X_{D,C} = {x in A_v : s x - x in Delta_D for all s in H}.  The global part of C_C is not modelled.
Also asserted: (iii) Step 3 of the proof -- if SOME decomposition c_u = d x has tau d != d for a tau in
Gal(C/D) (chi != 1), then u is the only place of D over v (H fixes u); such instances must occur
(non-vacuity).  Reported: kott5's printed claim 'C_u^x cap Delta_D trivial' fails at complex u in the
model.  Negative control: replacing Delta_D by the C-level group of all local units at v (so that
Delta_D is no longer inside C_D = (C_C)^{Gal(C/D)}) must break the Step-3 prediction (iii): Step 3
uses exactly that Delta_D is fixed by Gal(C/D) and that d is supported at the places over u.
"""
import itertools, sys

def compose(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[i] for i in q)

def closure(gens):
    n = len(gens[0]); e = tuple(range(n)); els = {e}; frontier = [e]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                b = compose(a, g)
                if b not in els:
                    els.add(b); new.append(b)
        frontier = new
    return sorted(els)

def inv(p):
    r = [0]*len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)

def subgroup(gens, n):
    return closure(gens) if gens else [tuple(range(n))]

def is_normal(N, H):
    Ns = set(N)
    return all(compose(compose(h, x), inv(h)) in Ns for h in H for x in N)

class Model:
    def __init__(self, H, G, GE, Z, arch, m, delta_mode="local"):
        self.H, self.G, self.GE, self.Z, self.m = H, G, GE, Z, m
        Zs = set(Z)
        # left cosets hZ = places of C over v, with representatives
        self.places, self.rep, seen = [], [], set()
        for h in H:
            key = frozenset(compose(h, z) for z in Z)
            if key not in seen:
                seen.add(key); self.places.append(key); self.rep.append(h)
        self.pidx = {p: i for i, p in enumerate(self.places)}
        self.n = len(self.places)
        self.eps = {z: 1 for z in Z}
        if arch and len(Z) == 2:
            s = [z for z in Z if z != tuple(range(len(z)))][0]
            self.eps[s] = -1
            self.conj = s
        else:
            self.conj = None
        self.arch = arch
        # action matrices: sigma acts on vector a: (sigma a)[sigma p] = eps(z) a[p], sigma r_p = r_{sigma p} z
        self.act = {}
        for s in H:
            perm, sign = [0]*self.n, [1]*self.n
            for i, r in enumerate(self.rep):
                sr = compose(s, r)
                j = self.pidx[frozenset(compose(sr, z) for z in Z)]
                z = compose(inv(self.rep[j]), sr)
                assert z in Zs
                perm[i], sign[i] = j, self.eps[z]
            self.act[s] = (perm, sign)
        self.Dorb = self.orbits(G); self.Eorb = self.orbits(GE)
        # D_u complex iff conj not in G (D_u = C^{...}); similarly E_w
        Gs, GEs = set(G), set(GE)
        def conn(orbs, grp):
            gens = []
            if not arch:
                return gens
            # E_w / D_u complex iff conjugation at a place over it is not in the group (normal => any place)
            if self.conj is not None and self.conj in grp:
                return gens  # real place: torsion-free identity component
            for orb in orbs:
                gens += self.invariants_supported(orb, grp)
            return gens
        self.DeltaD = self.span(conn(self.Dorb, Gs))
        self.DeltaE = self.span(conn(self.Eorb, GEs))
        if delta_mode == "deltaC":   # negative control: Delta_D := C-level local units (not inside C_D = A^G)
            self.DeltaD = self.span(self.invariants_supported(list(range(self.n)), [tuple(range(len(H[0])))])) if arch else self.DeltaD

    def apply(self, s, a):
        perm, sign = self.act[s]; out = [0]*self.n
        for i in range(self.n):
            out[perm[i]] = (sign[i]*a[i]) % self.m
        return tuple(out)

    def orbits(self, grp):
        seen, orbs = set(), []
        for i in range(self.n):
            if i in seen: continue
            orb = sorted({self.act[g][0][i] for g in grp}); seen |= set(orb); orbs.append(orb)
        return orbs

    def vectors_on(self, supp):
        for vals in itertools.product(range(self.m), repeat=len(supp)):
            a = [0]*self.n
            for i, x in zip(supp, vals): a[i] = x
            yield tuple(a)

    def invariants_supported(self, supp, grp):
        return [a for a in self.vectors_on(supp) if all(self.apply(g, a) == a for g in grp)]

    def span(self, gens):
        S = {tuple([0]*self.n)}
        for g in gens:
            if g in S: continue
            new = set(S)
            for k in range(1, self.m):
                kg = tuple((k*x) % self.m for x in g)
                new |= {tuple((x+y) % self.m for x, y in zip(s, kg)) for s in S}
            S = new
        return S

    def X(self, Delta):
        return {x for x in self.vectors_on(list(range(self.n)))
                if all(tuple((y-z) % self.m for y, z in zip(self.apply(s, x), x)) in Delta for s in self.H)}

def add(a, b, m): return tuple((x+y) % m for x, y in zip(a, b))
def sub(a, b, m): return tuple((x-y) % m for x, y in zip(a, b))

def run_case(name, H, G, GE, Z, arch, m, delta_mode="local"):
    M = Model(H, G, GE, Z, arch, m, delta_mode)
    XD, XE = M.X(M.DeltaD), M.X(M.DeltaE)
    Gs = set(G)
    XD_CD = {x for x in XD if all(M.apply(g, x) == x for g in G)}
    stats = dict(tested=0, chi_nontriv=0, fail_i=0, fail_ii=0, fail_step3=0, erratum=0)
    lifts = []  # coset reps of GE/G
    seen = set()
    for g in GE:
        key = frozenset(compose(g, x) for x in G)
        if key not in seen: seen.add(key); lifts.append(g)
    for orb in M.Dorb:
        Hu = [s for s in H if M.act[s][0][orb[0]] in orb]   # stabilizer of u
        Cu = list(M.vectors_on(orb))
        Du = [d for d in Cu if all(M.apply(g, d) == d for g in G)]
        # erratum witness: C_u cap Delta_D nonzero
        if any(any(d) for d in Cu if d in M.DeltaD): stats["erratum"] += 1
        w = [o for o in M.Eorb if orb[0] in o][0]
        Cw = list(M.vectors_on(w))
        for cu in M.vectors_on(list(range(M.n))):
            if not all(M.apply(s, cu) == cu for s in Hu):
                continue  # c in T_{2,D}(A_F): c_u fixed by the stabilizer of u
            decs = [d for d in Cu if sub(cu, d, m) in XD]
            if not decs: continue
            stats["tested"] += 1
            # chi(tau) = tau d - d for the first decomposition found
            chi_dec = [d for d in decs if any(any(sub(M.apply(g, d), d, m)) for g in G)]
            if chi_dec:
                stats["chi_nontriv"] += 1
                # Step 3 prediction: a decomposition with chi != 1 forces H to fix u
                if len(Hu) != len(H): stats["fail_step3"] += 1
            ok_i = any(sub(cu, d, m) in XD_CD for d in Du)
            if not ok_i: stats["fail_i"] += 1
            # eta(c)_w = sum over Gal(D/E) of lift(c_u)  (c_{zeta u} = zeta~ c_u)
            eta = tuple([0]*M.n)
            for l in lifts: eta = add(eta, M.apply(l, cu), m)
            ok_ii = any(sub(eta, k, m) in XE for k in Cw)
            if not ok_ii: stats["fail_ii"] += 1
    return stats

def main():
    out_ok = True
    cases = []
    # S3 acting on 3 points; D4, Q8 (regular), A4, C4, V4
    s3 = closure([(1, 0, 2), (1, 2, 0)])
    e3 = tuple(range(3)); a3 = closure([(1, 2, 0)])
    cases.append(("S3: C/F, D=E=fixed(A3)?  G=A3,GE=A3", s3, a3, a3))
    cases.append(("S3: G=1, GE=A3", s3, [e3], a3))
    cases.append(("S3: G=1, GE=S3 (E=F)", s3, [e3], s3))
    cases.append(("S3: G=A3, GE=S3 (E=F)", s3, a3, s3))
    # D4 on square vertices
    r = (1, 2, 3, 0); f = (0, 3, 2, 1); d4 = closure([r, f]); e4 = tuple(range(4))
    z = closure([compose(r, r)]); rot = closure([r]); v1 = closure([compose(r, r), f])
    for nm, G, GE in [("1,Z", [e4], z), ("Z,rot", z, rot), ("Z,V", z, v1), ("Z,D4", z, d4),
                      ("1,rot", [e4], rot), ("rot,D4", rot, d4), ("1,D4", [e4], d4), ("V,D4", v1, d4)]:
        cases.append(("D4: G=%s GE=%s" % tuple(nm.split(",")), d4, G, GE))
    # Q8 regular representation
    import itertools as it
    q = {}
    names = ["1", "-1", "i", "-i", "j", "-j", "k", "-k"]
    tbl = {("i", "j"): "k", ("j", "k"): "i", ("k", "i"): "j", ("j", "i"): "-k", ("k", "j"): "-i", ("i", "k"): "-j"}
    def qmul(a, b):
        sa = -1 if a.startswith("-") else 1; sb = -1 if b.startswith("-") else 1
        a0, b0 = a.lstrip("-"), b.lstrip("-")
        if a0 == "1": r0 = b0; s = 1
        elif b0 == "1": r0 = a0; s = 1
        elif a0 == b0: r0 = "1"; s = -1
        else:
            t = tbl[(a0, b0)]; s = -1 if t.startswith("-") else 1; r0 = t.lstrip("-")
        s *= sa*sb
        return r0 if s == 1 else "-" + r0
    def lperm(a): return tuple(names.index(qmul(a, b)) for b in names)
    q8 = closure([lperm("i"), lperm("j")]); eq = tuple(range(8))
    zq = closure([lperm("-1")]); iq = closure([lperm("i")])
    for nm, G, GE in [("1,Z", [eq], zq), ("Z,<i>", zq, iq), ("Z,Q8", zq, q8), ("<i>,Q8", iq, q8), ("1,<i>", [eq], iq)]:
        cases.append(("Q8: G=%s GE=%s" % tuple(nm.split(",")), q8, G, GE))
    total_tested = 0; total_chi = 0
    for (nm, H, G, GE) in cases:
        assert is_normal(G, H) and is_normal(GE, H) and set(G) <= set(GE), nm
        # decomposition groups: trivial, and every order-2 subgroup (archimedean), plus cyclic finite ones
        n = len(H[0]); e = tuple(range(n))
        invols = [h for h in H if h != e and compose(h, h) == e]
        Zs = [([e], True), ([e], False)] + [([e, s], True) for s in invols] + [([e, s], False) for s in invols[:1]]
        for (Z, arch) in Zs:
            for m in ([3, 4] if len(H) <= 6 else [3, 4]):
                if len(H)//len(Z) > 6 and m == 4:
                    continue
                st = run_case(nm, H, G, GE, Z, arch, m)
                total_tested += st["tested"]; total_chi += st["chi_nontriv"]
                bad = st["fail_i"] or st["fail_ii"] or st["fail_step3"]
                if bad:
                    out_ok = False
                print("%-28s |Z|=%d arch=%-5s m=%d  tested=%5d chi!=1=%4d fail(i)=%d fail(ii)=%d fail(step3)=%d C_u∩Δ_D≠0 at %d u%s" % (
                    nm, len(Z), arch, m, st["tested"], st["chi_nontriv"], st["fail_i"], st["fail_ii"], st["fail_step3"], st["erratum"],
                    "  <-- FAIL" if bad else ""))
    print("total positive instances:", total_tested, "with non-invariant first decomposition (chi!=1):", total_chi)
    # negative control: Delta_D not Gal(C/D)-fixed; expect failures of the Step-3 prediction
    neg_fail = 0
    for (nm, H, G, GE) in cases:
        n = len(H[0]); e = tuple(range(n))
        invols = [h for h in H if h != e and compose(h, h) == e]
        for Z in [[e]] + [[e, s] for s in invols]:
            if len(H)//len(Z) > 4: continue
            st = run_case(nm, H, G, GE, Z, True, 4, delta_mode="deltaC")
            neg_fail += st["fail_step3"]
    print("negative control (Delta_D replaced by the C-level group, not G-fixed): Step-3 failures =", neg_fail, "(expected > 0)")
    if neg_fail == 0:
        print("WARNING: negative control did not trigger"); out_ok = False
    if total_tested == 0 or total_chi == 0:
        print("WARNING: vacuous run"); out_ok = False
    print("PASS" if out_ok else "FAIL")
    sys.exit(0 if out_ok else 1)

if __name__ == "__main__":
    main()
