"""Falsification check for kott5 §3.2 (p.26): the cocycle model E_alpha of a group
extension, the isomorphisms i_beta, the rule i_{^a beta} = conj_a o i_beta, and
Aut(E_alpha as extension) = Z^1(G,A) with inner automorphisms <-> B^1(G,A).
Consequence tested: when H^1(G,A)=0 every automorphism is conjugation by A (the
fact that makes Kottwitz extensions 'unique up to iso unique up to conj').
Also a negative control: when H^1 != 0 there are non-inner automorphisms.
Strengthened: the Aut count tests each i_beta for being an actual homomorphism on all pairs,
compares i_beta with the conjugation maps by j(a) computed in the group (inner <-> B^1 as maps),
tests the composition law i_b o i_b' = i_{b b'}, and tests the section argument of part (4)
(alpha_s = ^(gam^-1) alpha, s(1) = j(alpha_s(1,1)), Phi_s an iso of extensions, induced action).
Additive notation for A. E_alpha = A x G with
  (a1,g1)(a2,g2) = (a1 + g1.a2 + alpha(g1,g2), g1 g2),
embedding of A: a -> (a - alpha(1,1), 1)   [paper: a -> a alpha(1,1)^{-1} e(1)].
"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(20261207)
fails = 0

def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)

def twist2(M, al, beta):
    # ^beta alpha(g1,g2) = alpha(g1,g2) + beta(g1g2) - beta(g1) - g1.beta(g2)
    return {(g, h): M.sub(M.sub(M.add(al[(g, h)], beta[pmul(g, h)]), beta[g]), M.act(g, beta[h]))
            for g in M.G for h in M.G}

def mul(M, al, x, y):
    (a1, g1), (a2, g2) = x, y
    return (M.add(M.add(a1, M.act(g1, a2)), al[(g1, g2)]), pmul(g1, g2))

def embedA(M, al, a):
    e = identity(M.G)
    return (M.sub(a, al[(e, e)]), e)

def inv(M, al, x):
    E = [(a, g) for a in M.elements() for g in M.G]
    one = embedA(M, al, M.zero)
    for y in E:
        if mul(M, al, x, y) == one:
            return y
    raise RuntimeError

def run_case(name, M, p, expect_H1_zero):
    G = M.G
    e = identity(G)
    Z2 = z2_basis_mod_p(M, p)
    for trial in range(3):
        al = random_z2(M, p, rng, Z2)
        assert is_2cocycle(M, al)
        E = [(a, g) for a in M.elements() for g in G]
        one = embedA(M, al, M.zero)
        # group axioms
        ok_assoc = all(mul(M, al, mul(M, al, x, y), z) == mul(M, al, x, mul(M, al, y, z))
                       for x, y, z in (tuple(rng.choice(E) for _ in range(3)) for _ in range(400)))
        check(ok_assoc, f"{name}: associativity")
        check(all(mul(M, al, one, x) == x and mul(M, al, x, one) == x for x in E), f"{name}: identity alpha(1,1)^-1 e(1)")
        # embedding of A is a homomorphism landing in the kernel
        A = M.elements()
        check(all(mul(M, al, embedA(M, al, a), embedA(M, al, b)) == embedA(M, al, M.add(a, b)) for a in A for b in A),
              f"{name}: A -> E_alpha homomorphism")
        # i_beta : E_alpha -> E_{^beta alpha} is an isomorphism of extensions, any beta
        beta = {g: M.rand(rng) for g in G}
        al2 = twist2(M, al, beta)
        check(is_2cocycle(M, al2), f"{name}: ^beta alpha is a 2-cocycle")
        ib = lambda x: (M.add(x[0], beta[x[1]]), x[1])
        check(all(ib(mul(M, al, x, y)) == mul(M, al2, ib(x), ib(y)) for x in E for y in rng.sample(E, min(12, len(E)))),
              f"{name}: i_beta homomorphism")
        check(all(ib(embedA(M, al, a)) == embedA(M, al2, a) for a in A), f"{name}: i_beta restricts to id on A")
        # i_{^a beta} = conj_a o i_beta  with (^a beta)(g) = beta(g) + a - g.a
        a0 = M.rand(rng)
        abeta = {g: M.sub(M.add(beta[g], a0), M.act(g, a0)) for g in G}
        check(twist2(M, al, abeta) == al2, f"{name}: ^(^a beta)alpha = ^beta alpha")
        iab = lambda x: (M.add(x[0], abeta[x[1]]), x[1])
        A0 = embedA(M, al2, a0); A0i = inv(M, al2, A0)
        conj = lambda x: mul(M, al2, mul(M, al2, A0, x), A0i)
        check(all(iab(x) == conj(ib(x)) for x in E), f"{name}: i_(^a beta) = conj_a o i_beta")
        # wrong-sign negative control: (^a beta)(g) = beta(g) - a + g.a should give conj_{-a}
        abeta_bad = {g: M.add(M.sub(beta[g], a0), M.act(g, a0)) for g in G}
        if M.n > 2 and any(M.sub(a0, M.act(g, a0)) != M.zero for g in G):
            check(any((M.add(x[0], abeta_bad[x[1]]), x[1]) != conj(ib(x)) for x in E),
                  f"{name}: negative control (sign flip) unexpectedly passes")
        # automorphisms of the extension, by brute force: every set map (a,g)->(a+b(g),g) is tested
        # for being an ACTUAL homomorphism E_alpha -> E_alpha on all pairs (not via the cocycle formula)
        allbeta = itertools.product(A, repeat=len(G))
        n_aut = n_inner = 0
        inner_set = set()
        for a in A:
            inner_set.add(tuple(M.sub(a, M.act(g, a)) for g in G))   # (^a 1)(g) = a - g.a
        # conjugation maps by j(a), a in A, computed inside the group E_alpha
        conj_maps = {}
        for a in A:
            J = embedA(M, al, a); Ji = inv(M, al, J)
            conj_maps[a] = tuple(mul(M, al, mul(M, al, J, x), Ji) for x in E)
        conj_set = set(conj_maps.values())
        cocycles = []
        for vals in allbeta:
            b = dict(zip(G, vals))
            ibx = lambda x: (M.add(x[0], b[x[1]]), x[1])
            is_hom = all(ibx(mul(M, al, x, y)) == mul(M, al, ibx(x), ibx(y)) for x in E for y in E)
            cyc = is_1cocycle(M, b)
            check(is_hom == cyc, f"{name}: i_beta in Aut(E_alpha) iff beta in Z^1")
            check((twist2(M, al, b) == al) == cyc, f"{name}: ^beta alpha = alpha iff beta in Z^1")
            if is_hom:
                n_aut += 1
                cocycles.append(b)
                graph = tuple(ibx(x) for x in E)
                in_B1 = tuple(b[g] for g in G) in inner_set
                # inner (equal as a map to conjugation by some j(a)) <-> beta in B^1
                check((graph in conj_set) == in_B1, f"{name}: i_beta inner iff beta in B^1")
                if in_B1:
                    n_inner += 1
        check(len(conj_set) == len(inner_set), f"{name}: #distinct conj_a = |B^1|")
        # composition law i_b o i_b' = i_{b b'} for cocycles (additively b + b')
        for _ in range(20):
            b1, b2 = rng.choice(cocycles), rng.choice(cocycles)
            i1 = lambda x: (M.add(x[0], b1[x[1]]), x[1]); i2 = lambda x: (M.add(x[0], b2[x[1]]), x[1])
            i12 = lambda x: (M.add(x[0], M.add(b1[x[1]], b2[x[1]])), x[1])
            check(all(i1(i2(x)) == i12(x) for x in E), f"{name}: i_b o i_b' = i_(b b')")
        # section argument (part 4): treat E_alpha as an abstract extension, pick a random section
        # s(g) = (gam(g), g), read off alpha_s from s(g1)s(g2) = j(alpha_s) s(g1g2), and check
        # alpha_s = alpha + d(gam) = ^(gam^-1) alpha, s(1) = j(alpha_s(1,1)), and
        # Phi_s : E_{alpha_s} -> E_alpha, (a,g) -> j(a)s(g) is an isomorphism of extensions
        gam = {g: M.rand(rng) for g in G}
        s = {g: (gam[g], g) for g in G}
        al_s = {}
        for g1 in G:
            for g2 in G:
                prod = mul(M, al, s[g1], s[g2])
                t = mul(M, al, prod, inv(M, al, s[pmul(g1, g2)]))
                check(t[1] == e, f"{name}: section defect lies in A")
                al_s[(g1, g2)] = M.add(t[0], al[(e, e)])      # j^{-1}(a - alpha(1,1), 1) = a
        check(is_2cocycle(M, al_s), f"{name}: alpha_s is a 2-cocycle")
        neg_gam = {g: M.neg(gam[g]) for g in G}
        check(al_s == twist2(M, al, neg_gam), f"{name}: alpha_s = ^(gam^-1) alpha")
        check(s[e] == embedA(M, al, al_s[(e, e)]), f"{name}: s(1) = j(alpha_s(1,1))")
        Phi = lambda x: mul(M, al, embedA(M, al, x[0]), s[x[1]])
        check(len({Phi(x) for x in E}) == len(E), f"{name}: Phi_s bijective")
        check(all(Phi(mul(M, al_s, x, y)) == mul(M, al, Phi(x), Phi(y)) for x in E for y in E),
              f"{name}: Phi_s homomorphism")
        check(all(Phi(embedA(M, al_s, a)) == embedA(M, al, a) for a in A), f"{name}: Phi_s identity on A")
        # induced action of G on j(A) by conjugation is the given module action
        check(all(mul(M, al, mul(M, al, s[g], embedA(M, al, a)), inv(M, al, s[g])) == embedA(M, al, M.act(g, a))
                  for g in G for a in A), f"{name}: conjugation action on A = module action")
        n_B1 = len(inner_set)
        check(n_inner == n_B1, f"{name}: #inner automorphisms = |B^1|")
        h1_zero = (n_aut == n_B1)
        check(h1_zero == expect_H1_zero, f"{name}: H^1 vanishing expectation (|Z1|={n_aut}, |B1|={n_B1})")
        if trial == 0:
            print(f"{name}: |E|={len(E)} |Aut(ext)|=|Z^1|={n_aut} |inner|=|B^1|={n_B1} H^1=0: {h1_zero}")

# S3 as permutations of 3 points
S3 = gen_group([(1, 0, 2), (1, 2, 0)])
sgn = lambda g: 1 if sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2 == 0 else -1
# F_3 with trivial action: H^1(S3,F3) = Hom(S3,F3) = 0
run_case("S3 on F3 trivial", Module(S3, 3, 1, {g: [[1]] for g in S3}), 3, True)
# F_3 with sign action: H^1 = F_3 != 0 -> outer automorphisms exist
run_case("S3 on F3(sign)", Module(S3, 3, 1, {g: [[sgn(g) % 3]] for g in S3}), 3, False)
# Z/2 x Z/2 acting on F_2^2 through the regular-ish 2-dim rep (one factor swaps coords)
V4 = gen_group([(1, 0, 2, 3), (0, 1, 3, 2)])
def rho_v4(g):
    return [[0, 1], [1, 0]] if g[0] == 1 else [[1, 0], [0, 1]]
run_case("V4 on F2^2 (Z[Z/2]-type)", Module(V4, 2, 2, {g: rho_v4(g) for g in V4}), 2, False)
# Z/2 acting on F_2[Z/2] (free): H^1 = 0
C2 = gen_group([(1, 0)])
run_case("C2 on F2[C2] (free)", Module(C2, 2, 2, {g: ([[0, 1], [1, 0]] if g == (1, 0) else [[1, 0], [0, 1]]) for g in C2}), 2, True)

print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
