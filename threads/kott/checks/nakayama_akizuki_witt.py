"""Falsification check for the Nakayama map of kott5 §3.2 (p.27):
  (nak_s alpha)(g1,g2) = prod_h alpha(h, s1 s2 s12^{-1}) . ^h alpha(s1,s2) / ^h alpha(s1 s2 s12^{-1}, s12)
Tests, on several finite (G, H normal, F_p[G]-module A):
  (a) nak_s alpha takes values in A^H and is a 2-cocycle of G/H;
  (b) its class is independent of the section s;
  (c) inf o nak = N_{H,*} in H^2(G, A^H)        [coboundary with values in A^H];
  (d) incl_* o inf o nak = #H in H^2(G, A)  (Akizuki-Witt, with the inclusion A^H c A made explicit);
  (P) the explicit cochain identities used in the card's proof, checked EXACTLY (not up to coboundary):
      (P1) inf(nak_s alpha) = N_H alpha + d(beta), beta(k s(g)) = N_H alpha(k, s(g)) - c(k), c(k) = sum_h alpha(h,k);
      (P2) c(k) lies in A^H for k in H;
      (P3) nak_s alpha - nak_s' alpha = d(theta) on G/H, theta(gbar) = beta(s'(gbar));
      (P4) nak_s(d gamma) = d(eta-bar), eta-bar(gbar) = N_H gamma(s(gbar))  (nak preserves coboundaries);
  (T) teeth for the #H scalar: cases with p NOT dividing #H (S3>A3 over F2, A4>V4 over F3, Z/6>Z/3 over F2)
      where H^2(G,A) != 0; there we ASSERT that some trial has a nontrivial class [alpha], that the nak class
      is then nontrivial, and that inf o nak is NOT cohomologous to 0 or to (#H+1).alpha (so the scalar #H is
      really detected, not just "0 mod p");
  plus a negative control: dropping the ^h twists breaks (a)/(c) in some case.
"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(7)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def nak(M, al, H, s, coset, twist=True):
    G = M.G
    Q = sorted(set(coset.values()), key=lambda c: min(c))
    out = {}
    for q1 in Q:
        for q2 in Q:
            s1, s2 = s[q1], s[q2]
            q12 = coset[pmul(s1, s2)]
            s12 = s[q12]
            x = pmul(pmul(s1, s2), pinv(s12))
            assert x in H
            tot = M.zero
            for h in H:
                t1 = al[(h, x)]
                t2 = M.act(h, al[(s1, s2)]) if twist else al[(s1, s2)]
                t3 = M.act(h, al[(x, s12)]) if twist else al[(x, s12)]
                tot = M.add(tot, M.sub(M.add(t1, t2), t3))
            out[(q1, q2)] = tot
    return Q, out

def q_is_coboundary(M, Q, s, coset, c, sub, p):
    """Is c (a 2-cochain on Q with values in A^H) = d(beta), beta: Q -> span(sub)?"""
    def d(beta):
        return {(q1, q2): M.add(M.sub(M.act(s[q1], beta[q2]), beta[coset[pmul(s[q1], s[q2])]]), beta[q1])
                for q1 in Q for q2 in Q}
    gens = []
    for q in Q:
        for v in sub:
            beta = {r: (tuple(v) if r == q else M.zero) for r in Q}
            db = d(beta)
            gens.append([x for q1 in Q for q2 in Q for x in db[(q1, q2)]])
    target = [x for q1 in Q for q2 in Q for x in c[(q1, q2)]]
    return in_span_mod_p(gens, target, p)

def q_is_cocycle(M, Q, s, coset, c):
    for a in Q:
        for b in Q:
            for e in Q:
                ab = coset[pmul(s[a], s[b])]; be = coset[pmul(s[b], s[e])]
                lhs = M.add(M.act(s[a], c[(b, e)]), c[(a, be)])
                rhs = M.add(c[(ab, e)], c[(a, b)])
                if lhs != rhs:
                    return False
    return True

def explicit_identities(name, M, G, H, Q, s1, s2, coset, al, n1, n2, p):
    """(P1)-(P4): exact cochain identities from the card's proof."""
    NHa = {k: sum_H(M, H, al[k]) for k in al}
    c = {k: sumvals(M, [al[(h, k)] for h in H]) for k in H}
    check(all(all(M.act(h, c[k]) == c[k] for h in H) for k in H), f"{name}: (P2) c(k) in A^H")
    def beta_for(s):
        b = {}
        for g in G:
            sg = s[coset[g]]
            k = pmul(g, pinv(sg))
            assert k in H
            b[g] = M.sub(NHa[(k, sg)], c[k])
        return b
    beta = beta_for(s1)
    check(all(all(M.act(h, v) == v for h in H) for v in beta.values()), f"{name}: (P1) beta valued in A^H")
    db = coboundary1(M, beta)
    check(all(n1[(coset[g], coset[h])] == M.add(NHa[(g, h)], db[(g, h)]) for g in G for h in G),
          f"{name}: (P1) inf(nak_s alpha) = N_H alpha + d beta exactly")
    theta = {q: beta[s2[q]] for q in Q}
    ok = True
    for q1 in Q:
        for q2 in Q:
            q12 = coset[pmul(s1[q1], s1[q2])]
            dth = M.add(M.sub(M.act(s1[q1], theta[q2]), theta[q12]), theta[q1])
            ok &= M.sub(n1[(q1, q2)], n2[(q1, q2)]) == dth
    check(ok, f"{name}: (P3) nak_s - nak_s' = d theta exactly")
    gam = {g: tuple(rng.randrange(p) for _ in range(M.d)) for g in G}
    dg = coboundary1(M, gam)
    _, nd = nak(M, dg, H, s1, coset)
    etab = {q: sum_H(M, H, gam[s1[q]]) for q in Q}
    ok = True
    for q1 in Q:
        for q2 in Q:
            q12 = coset[pmul(s1[q1], s1[q2])]
            ok &= nd[(q1, q2)] == M.add(M.sub(M.act(s1[q1], etab[q2]), etab[q12]), etab[q1])
    check(ok, f"{name}: (P4) nak_s(d gamma) = d(eta-bar) exactly")

def sumvals(M, vs):
    tot = M.zero
    for v in vs:
        tot = M.add(tot, v)
    return tot

def sum_H(M, H, a):
    return sumvals(M, [M.act(h, a) for h in H])

def run(name, G, H, M, p, trials=4, coprime_teeth=False):
    coset = {g: frozenset(pmul(g, h) for h in H) for g in G}
    Q = sorted(set(coset.values()), key=lambda c: min(c))
    # A^H basis
    rows = []
    for h in H:
        Mh = M.rho[h]
        for i in range(M.d):
            rows.append([(Mh[i][j] - (1 if i == j else 0)) % p for j in range(M.d)])
    AH = kernel_mod_p(rows, M.d, p)
    inAH = lambda a: all(M.act(h, a) == a for h in H)
    Z2 = z2_basis_mod_p(M, p)
    neg_control_broke = False
    nontriv = 0
    alpha_nontriv = 0
    teeth = 0
    if coprime_teeth:
        check(len(H) % p != 0, f"{name}: coprime case expected")
    for t in range(trials):
        al = random_z2(M, p, rng, Z2)
        s1 = {q: min(q) for q in Q}
        s2 = {q: rng.choice(sorted(q)) for q in Q}
        Qa, n1 = nak(M, al, H, s1, coset)
        _, n2 = nak(M, al, H, s2, coset)
        check(all(inAH(v) for v in n1.values()), f"{name}: nak values in A^H")
        check(q_is_cocycle(M, Q, s1, coset, n1), f"{name}: nak_s alpha is a 2-cocycle on G/H")
        diff = {k: M.sub(n1[k], n2[k]) for k in n1}
        check(q_is_coboundary(M, Q, s1, coset, diff, AH, p), f"{name}: nak class independent of section")
        explicit_identities(name, M, G, H, Q, s1, s2, coset, al, n1, n2, p)
        nak_nontriv = not q_is_coboundary(M, Q, s1, coset, n1, AH, p)
        if nak_nontriv:
            nontriv += 1
        al_nontriv = not is_2coboundary_mod_p(M, al, p)
        if al_nontriv:
            alpha_nontriv += 1
        infn = {(g, h): n1[(coset[g], coset[h])] for g in G for h in G}
        NH = {(g, h): (lambda vs: vs)(M.zero) for g in G for h in G}
        for k in NH:
            tot = M.zero
            for hh in H:
                tot = M.add(tot, M.act(hh, al[k]))
            NH[k] = tot
        dc = {k: M.sub(infn[k], NH[k]) for k in infn}
        check(is_2coboundary_mod_p(M, dc, p, sub=[tuple(v) for v in AH]), f"{name}: inf o nak = N_H,* in H^2(G,A^H)")
        dd = {k: M.sub(infn[k], tuple((len(H) * x) % p for x in al[k])) for k in infn}
        check(is_2coboundary_mod_p(M, dd, p), f"{name}: incl o inf o nak = #H in H^2(G,A) (Akizuki-Witt)")
        if coprime_teeth and al_nontriv:
            # #H is invertible mod p and [alpha] != 0: nak class must be nontrivial, and the scalar must be #H,
            # not 0 and not #H + 1 (a wrong scalar would also have to differ from #H mod p).
            check(nak_nontriv, f"{name}: nak class nontrivial when [alpha] != 0 (coprime case)")
            d0 = {k: infn[k] for k in infn}
            dw = {k: M.sub(infn[k], tuple(((len(H) + 1) * x) % p for x in al[k])) for k in infn}
            bad0 = is_2coboundary_mod_p(M, d0, p)
            badw = is_2coboundary_mod_p(M, dw, p)
            check(not bad0, f"{name}: inf o nak not cohomologous to 0 (scalar #H detected)")
            check(not badw, f"{name}: inf o nak not cohomologous to (#H+1) alpha")
            if not bad0 and not badw:
                teeth += 1
        # negative control: drop the ^h twists
        _, nb = nak(M, al, H, s1, coset, twist=False)
        okA = all(inAH(v) for v in nb.values()) and q_is_cocycle(M, Q, s1, coset, nb)
        if okA:
            infb = {(g, h): nb[(coset[g], coset[h])] for g in G for h in G}
            dcb = {k: M.sub(infb[k], NH[k]) for k in infb}
            okA = is_2coboundary_mod_p(M, dcb, p, sub=[tuple(v) for v in AH])
        if not okA:
            neg_control_broke = True
    print(f"{name}: |G|={len(G)} |H|={len(H)} dim A={M.d} dim A^H={len(AH)} nontrivial [alpha]: {alpha_nontriv}/{trials}; "
          f"nontrivial nak classes: {nontriv}/{trials}; coprime scalar teeth: {teeth}; untwisted formula broken: {neg_control_broke}")
    if coprime_teeth:
        check(teeth > 0, f"{name}: coprime case never exercised a nontrivial class (no teeth)")
    return neg_control_broke, nontriv

def triv(G, p, d=1):
    return Module(G, p, d, {g: [[1 if i == j else 0 for j in range(d)] for i in range(d)] for g in G})

broke = False
nontriv_cases = {}
def RUN(name, *a, **k):
    global broke
    b, nt = run(name, *a, **k)
    broke |= b
    nontriv_cases[name] = nt
# Z/4 > Z/2 on F_2
C4 = gen_group([(1, 2, 3, 0)]); H = [g for g in C4 if pmul(g, g) == identity(C4)]
RUN("Z/4>Z/2, F2", C4, H, triv(C4, 2), 2)
# S3 > A3 on F_3 trivial and sign
S3 = gen_group([(1, 0, 2), (1, 2, 0)])
A3 = [g for g in S3 if sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2 == 0]
sgn = lambda g: 1 if g in A3 else -1
RUN("S3>A3, F3", S3, A3, triv(S3, 3), 3)
RUN("S3>A3, F3(sign)", S3, A3, Module(S3, 3, 1, {g: [[sgn(g) % 3]] for g in S3}), 3)
# D4 > <r> on F_2[D4/<r>] and F_2 trivial
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
R = gen_group([(1, 2, 3, 0)])
def perm_on_cosets(G, Hs):
    cos = sorted({frozenset(pmul(g, h) for h in Hs) for g in G}, key=min)
    idx = {c: i for i, c in enumerate(cos)}
    return lambda g: tuple(idx[frozenset(pmul(g, x) for x in c)] for c in cos)
RUN("D4>C4, F2[D4/C4]", D4, R, perm_module(D4, 2, perm_on_cosets(D4, R)), 2)
Zc = [g for g in D4 if all(pmul(g, x) == pmul(x, g) for x in D4)]
RUN("D4>Z(D4), F2", D4, Zc, triv(D4, 2), 2)
C8 = gen_group([(1, 2, 3, 4, 5, 6, 7, 0)]); H8 = gen_group([(2, 3, 4, 5, 6, 7, 0, 1)])
RUN("Z/8>Z/4, F2", C8, H8, triv(C8, 2), 2, trials=3)
RUN("D4>Z(D4), F2[D4/<s>]", D4, Zc, perm_module(D4, 2, perm_on_cosets(D4, [identity(D4), (0, 3, 2, 1)])), 2)
# Q8 (regular permutation rep) > centre, F_2 trivial
quat = ['1', 'i', 'j', 'k', '-1', '-i', '-j', '-k']
def qm(a, b):
    sa = a.startswith('-'); sb = b.startswith('-')
    x, y = a.lstrip('-'), b.lstrip('-')
    tab = {('1', z): (False, z) for z in '1ijk'}
    tab.update({(z, '1'): (False, z) for z in '1ijk'})
    tab.update({('i', 'i'): (True, '1'), ('j', 'j'): (True, '1'), ('k', 'k'): (True, '1'),
                ('i', 'j'): (False, 'k'), ('j', 'k'): (False, 'i'), ('k', 'i'): (False, 'j'),
                ('j', 'i'): (True, 'k'), ('k', 'j'): (True, 'i'), ('i', 'k'): (True, 'j')})
    neg, z = tab[(x, y)]
    neg ^= sa ^ sb
    return ('-' if neg else '') + z
Li = tuple(quat.index(qm('i', q)) for q in quat)
Lj = tuple(quat.index(qm('j', q)) for q in quat)
Q8 = gen_group([Li, Lj])
ZQ = [g for g in Q8 if all(pmul(g, x) == pmul(x, g) for x in Q8)]
RUN("Q8>Z(Q8), F2", Q8, ZQ, triv(Q8, 2), 2, trials=2)
# ---- coprime cases: #H invertible mod p, so the Akizuki-Witt scalar #H is genuinely tested
Z6 = gen_group([(1, 2, 3, 4, 5, 0)]); H3 = [g for g in Z6 if pmul(g, pmul(g, g)) == identity(Z6)]
RUN("Z/6>Z/3, F2 [coprime]", Z6, H3, triv(Z6, 2), 2, trials=4, coprime_teeth=True)
RUN("S3>A3, F2 [coprime]", S3, A3, triv(S3, 2), 2, trials=4, coprime_teeth=True)
RUN("S3>A3, F2[S3/<(01)>] [coprime]", S3, A3, perm_module(S3, 2, perm_on_cosets(S3, [identity(S3), (1, 0, 2)])), 2,
  trials=3, coprime_teeth=True)
A4 = gen_group([(1, 2, 0, 3), (1, 0, 3, 2)])
V4 = [g for g in A4 if pmul(g, g) == identity(A4)]
assert len(A4) == 12 and len(V4) == 4
RUN("A4>V4, F3 [coprime, H non-central]", A4, V4, triv(A4, 3), 3, trials=3, coprime_teeth=True)
# ---- nontrivial nak classes must actually occur (asserted, not just printed)
for nm in ("Z/4>Z/2, F2", "Z/8>Z/4, F2", "Z/6>Z/3, F2 [coprime]", "S3>A3, F2 [coprime]",
           "A4>V4, F3 [coprime, H non-central]"):
    check(nontriv_cases[nm] > 0, f"{nm}: expected some nontrivial nak class")
check(broke, "negative control: untwisted nak formula never failed (test has no teeth)")
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
