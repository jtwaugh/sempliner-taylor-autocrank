#!/usr/bin/env python3
"""Falsification checks for kott/g-element-properties part (7) (kott5 Lemma 8.9(2)).

Block A -- the printed Lemma 8.9(2) ("tau continuous => gbar = 1") FAILS for continuous
tau outside the image of the Weil group; the corrected part (7) (tau in the Weil image)
holds.  Model: F = E = D = Q, v = p finite.  Then
    A_Q^x / Q^x Delta_Q Q_p^x  =  prod_{l != p} Z_l^x / p^Z ,
and for continuous tau with Frobenius exponent nu in Zhat, part (6) gives
    gbar(tau) = class of (p^{-+nu})_{l != p}.
The finite quotients (Z/N)^x, N = p^m - 1, have ord_N(p) = m exactly.  We check:
  * Weil case nu in Z: class trivial (p^{-nu} in p^Z);
  * nu in Zhat \\ Z (nu = 0 in Z_2, nu = 1 in Z_l for l odd): for every integer n with
    |n| <= B there is a finite quotient separating p^{-nu} from p^n, so gbar != 1;
  (two non-integral nu are tested; in each finite quotient the class is trivially a
    power of p, so the failure is exactly the non-closedness of D^x Delta_E D_v^x).

Block B -- the twisted relation used in the proof of (7).  Finite model: G = S3,
places V = G/H (H = <(0 1)>), w = H, G_w = H, R = (Z/n)[G] (regular action, standing
in for A_D^x), T2 = R^V with (sigma t)_u = sigma(t_{sigma^{-1} u}), E2 = T2 x_alpha G
(alpha = d kappa, nonzero on G_w x G_w; split -- block C repeats the test on a
NON-split extension G = Z/4), W = preimage of G_w.  For two homomorphisms
phi, psi : W -> E2 over the same eta : W -> G_w, put f(s) = (phi(s)^{-1} psi(s))_w in R.
Check f(s1 s2) = eta(s2)^{-1}(f(s1)) + f(s2) (additively), that the untwisted and
eta(s1)-twisted variants FAIL, and the propagation: if N is a G_w-stable subgroup
containing f(generators), then f(W) lies in N; with a non-stable N it can fail.
"""
import itertools
import random
import sys

random.seed(20261209)
FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


# ---------------------------------------------------------------- Block A
def nu_mod(m, spec, default):
    """nu in Zhat = prod_l Z_l with nu = spec[l] in Z_l (else `default`), reduced mod m."""
    x, M = 0, 1
    mm, l = m, 2
    while mm > 1:
        if mm % l == 0:
            e = 1
            while mm % l == 0:
                mm //= l
                e *= l
            r = spec.get(l, default) % e
            # CRT combine x mod M with r mod e
            for y in range(x, M * e, M):
                if y % e == r:
                    x = y
                    break
            M *= e
        l += 1
    return x % m


NUS = [({2: 0}, 1),            # 0 in Z_2, 1 in Z_l (l odd)
       ({2: 1, 3: 0, 5: 2}, -1)]  # a second non-integral nu
def block_a():
    for p in (2, 3, 5, 7):
        # ord_{p^m-1}(p) = m exactly
        mods = []
        for a in range(0, 9):
            for b in range(0, 3):
                for c in range(0, 2):
                    m = 2 ** a * 3 ** b * 5 ** c
                    if p ** m - 1 <= 1:
                        continue
                    N = p ** m - 1
                    # ord_N(p) = m exactly: p^m = 1 and p^(m/q) != 1 for primes q | m
                    ok(pow(p, m, N) == 1 % N, "p^m != 1")
                    for q in (2, 3, 5):
                        if m % q == 0:
                            ok(pow(p, m // q, N) != 1, f"ord_(p^m-1)(p) < m for p={p}, m={m}")
                    mods.append((m, N))
        mods.sort()
        # Weil case (nu in Z): p^{-nu} is literally an element of p^Z, so gbar = 1;
        # sanity: reduction is compatible, p^{-nu} mod N = p^{(-nu) mod m} mod N.
        for nu in range(-5, 6):
            for m, N in mods[:20]:
                ok(pow(p, (-nu) % m, N) == pow(p, -nu, N), "weil reduction")
        # Non-Weil nu: no integer n has p^{-nu} = p^n; separate for |n| <= B.
        # (In each single finite quotient p^{-nu} IS a power of p -- trivially, since
        # -nu mod m is an integer -- which is why the failure is invisible to finite
        # quotients: D^x Delta_E D_v^x is dense but not closed.)
        B = 200
        for spec, default in NUS:
            for n in range(-B, B + 1):
                sep = False
                for m, N in mods:
                    lhs = pow(p, (-nu_mod(m, spec, default)) % m, N)
                    rhs = pow(p, n % m, N)
                    if lhs != rhs:
                        sep = True
                        break
                ok(sep, f"p={p}: could not separate p^-nu from p^{n} (printed 8.9(2) not refuted)")
    print("Block A: printed Lemma 8.9(2) refuted for non-Weil continuous tau; "
          "Weil case trivial.")


# ---------------------------------------------------------------- Block B
G = list(itertools.permutations(range(3)))
IDX = {g: i for i, g in enumerate(G)}


def gmul(a, b):
    return tuple(a[b[i]] for i in range(3))


def ginv(a):
    r = [0] * 3
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


E = (0, 1, 2)
TAU = (1, 0, 2)
H = [E, TAU]
# cosets gH
cosets = []
for g in G:
    c = frozenset(gmul(g, h) for h in H)
    if c not in cosets:
        cosets.append(c)
V = cosets
w0 = V.index(frozenset(H))


def act_place(g, u):
    return V.index(frozenset(gmul(g, x) for x in V[u]))


n = 4  # Z/4: has 2-torsion, makes stabilities non-automatic
NG = len(G)


def r_act(g, r):  # left regular: (g r)[h] = r[g^{-1} h]
    gi = ginv(g)
    return tuple(r[IDX[gmul(gi, h)]] for h in G)


def r_add(a, b):
    return tuple((x + y) % n for x, y in zip(a, b))


def r_neg(a):
    return tuple((-x) % n for x in a)


RZ = tuple([0] * NG)


def t_act(g, t):  # (g t)_u = g(t_{g^{-1} u})
    gi = ginv(g)
    return tuple(r_act(g, t[act_place(gi, u)]) for u in range(len(V)))


def t_add(a, b):
    return tuple(r_add(x, y) for x, y in zip(a, b))


def t_neg(a):
    return tuple(r_neg(x) for x in a)


TZ = tuple(RZ for _ in V)


def rand_r():
    return tuple(random.randrange(n) for _ in range(NG))


def rand_t():
    return tuple(rand_r() for _ in V)


kappa = {g: rand_t() for g in G}
kappa[E] = TZ
kappa[TAU] = rand_t()  # alpha nonzero on G_w x G_w (reset to 0 for the negative control)


def alpha(g1, g2):  # coboundary of kappa (so this S3 model is split; see block C)
    return t_add(t_add(kappa[g1], t_act(g1, kappa[g2])), t_neg(kappa[gmul(g1, g2)]))


def emul(x, y):
    (t1, g1), (t2, g2) = x, y
    return (t_add(t_add(t1, t_act(g1, t2)), alpha(g1, g2)), gmul(g1, g2))


def einv(x):
    t, g = x
    gi = ginv(g)
    # (t,g)^{-1} = (s, g^{-1}) with t + g s + alpha(g, g^{-1}) = alpha(1,1)=0
    s = t_act(gi, t_neg(t_add(t, alpha(g, gi))))
    return (s, gi)


def check_inverse():
    for _ in range(20):
        x = (rand_t(), random.choice(G))
        y = emul(x, einv(x))
        ok(y == (TZ, E), "einv")


def conj(m, s):
    return emul(emul(m, s), einv(m))


def block_b():
    check_inverse()
    # phi, psi: conjugation by kernel elements m1, m2 (homs W -> E2 over the same eta),
    # psi additionally twisted by conjugation by a lift of an element of G_w's centraliser
    # (identity here) -- general enough to exercise the cocycle bookkeeping.
    for trial in range(12):
        m1 = (rand_t(), E)
        m2 = (rand_t(), E)
        k = random.randrange(n)
        phi = lambda s: conj(m1, s)
        # psi: conj by m2 after the non-inner homomorphism (t, g) -> (k t + (k-1) kappa(g), g)
        # of W (a hom because alpha = d kappa); f is then not just a coboundary.
        psi = lambda s: conj(m2, (t_add(tuple(tuple((k * a) % n for a in r) for r in s[0]),
                                        tuple(tuple(((k - 1) * a) % n for a in r)
                                              for r in kappa[s[1]])), s[1]))

        def f(s):
            k, g = emul(einv(phi(s)), psi(s))
            ok(g == E, "phi, psi not over same eta")
            return k[w0]

        good_twisted = good_plain = good_wrongtwist = True
        for _ in range(40):
            s1 = (rand_t(), random.choice(H))
            s2 = (rand_t(), random.choice(H))
            lhs = f(emul(s1, s2))
            twisted = r_add(r_act(ginv(s2[1]), f(s1)), f(s2))
            plain = r_add(f(s1), f(s2))
            wrong = r_add(r_act(ginv(s1[1]), f(s1)), f(s2))
            good_twisted &= lhs == twisted
            good_plain &= lhs == plain
            good_wrongtwist &= lhs == wrong
        ok(good_twisted, "twisted relation f(s1s2)=eta2^{-1}f(s1)+f(s2) fails")
        if trial == 0:
            print("  untwisted relation holds on sample:", good_plain,
                  "| eta1-twisted holds:", good_wrongtwist)
        ok(not good_plain or trial > 0, "untwisted relation unexpectedly holds (weak test)")

        # Propagation from generators.
        gens = []
        for u in range(len(V)):
            for i in range(NG):
                t = [list(RZ) for _ in V]
                t[u][i] = 1
                gens.append((tuple(tuple(x) for x in t), E))
        gens.append((rand_t(), TAU))
        fg = [f(s) for s in gens]
        # N = Z/n-span of the G_w-orbits of f(gens): G_w-stable.
        orbit = [r_act(h, x) for x in fg for h in H]
        span, frontier = {RZ}, [RZ]
        while frontier:
            y = frontier.pop()
            for x in orbit:
                z = r_add(x, y)
                if z not in span:
                    span.add(z)
                    frontier.append(z)
        for h in H:
            ok(all(r_act(h, x) in span for x in span), "N not G_w-stable")
        for _ in range(60):
            s = (TZ, E)
            for _ in range(random.randrange(1, 25)):
                g = random.choice(gens)
                s = emul(s, g if random.random() < 0.6 else einv(g))
            ok(f(s) in span, "propagation from generators fails for G_w-stable N")
    print("Block B: twisted relation and propagation verified on S3 model.")

    # Negative control: a non-G_w-stable N can contain f(generators) without containing
    # f(W).  phi = inclusion, psi(t, g) = (2t, g); then f(t, g) = g^{-1}(t_w).  Generators:
    # e_{w, g_j} for right-coset reps g_j of H\\G, all e_{u, i} (u != w), and (0, tau).
    # N = span{delta_{g_j}} is not tau-stable; tau e_{w,g_1} tau^{-1} has f = delta_{tau g_1}.
    kappa[TAU] = TZ  # alpha|_{G_w x G_w} = 0, so (t, g) -> (2t, g) is a hom on W
    phi = lambda s: s
    psi = lambda s: (tuple(tuple((2 * a) % n for a in r) for r in s[0]), s[1])
    f = lambda s: emul(einv(phi(s)), psi(s))[0][w0]
    for _ in range(30):
        s1 = (rand_t(), random.choice(H))
        s2 = (rand_t(), random.choice(H))
        ok(f(emul(s1, s2)) == r_add(r_act(ginv(s2[1]), f(s1)), f(s2)), "twisted (doubling)")
    reps, seen = [], set()
    for g in G:
        c = frozenset(gmul(h, g) for h in H)
        if c not in seen:
            seen.add(c)
            reps.append(g)

    def basis(u, g):
        t = [list(RZ) for _ in V]
        t[u][IDX[g]] = 1
        return (tuple(tuple(x) for x in t), E)

    gens = [basis(w0, g) for g in reps]
    gens += [basis(u, g) for u in range(len(V)) if u != w0 for g in G]
    gens.append((TZ, TAU))

    def inN(x):  # span of delta_{g_j}, j over reps
        return all(x[IDX[g]] == 0 for g in G if g not in reps)

    ok(all(inN(f(x)) for x in gens), "neg control: f(gens) not in N")
    delta1 = tuple(1 if i == IDX[reps[0]] else 0 for i in range(NG))
    ok(not inN(r_act(TAU, delta1)), "neg control: N unexpectedly tau-stable")
    bad = f(conj((TZ, TAU), gens[0]))
    found = not inN(bad)
    ok(found, "negative control: stability of N should be necessary")
    print("Block B negative control: non-G_w-stable N breaks propagation:", found)


# ---------------------------------------------------------------- Block C
def block_c():
    """Non-split model.  G = Z/4 = <sigma>, G_w = H = {0, 2}, places V = G/H = {0, 1}
    (sigma swaps them, H fixes both), w = 0.  R = (Z/4)^2 + (Z/4)[G]: sigma acts on the
    first summand by (x, y) -> (y, -x) (so sigma^2 = -1) and on the second by the regular
    shift.  T2 = R^V with (g t)_u = g(t_{u - g}).  alpha(a, b) = floor((a + b)/4) c with
    c = ((2,0;0), (0,2;0)) in T2^G: its restriction to H x H is c, and H^2(H, T2) =
    Hhat^0 = T2^H / N_H T2 detects c (N_H kills the first summand's H-invariants), so the
    extension E2 is NON-split over G_w."""
    m4 = 4
    RL = 6

    def sact(k, r):
        x, y = r[0], r[1]
        for _ in range(k % 4):
            x, y = y, (-x) % m4
        reg = r[2:]
        reg = tuple(reg[(i - k) % 4] for i in range(4))
        return (x, y) + reg

    def radd(a, b):
        return tuple((x + y) % m4 for x, y in zip(a, b))

    RZ0 = (0,) * RL

    def tact(k, t):
        return tuple(sact(k, t[(u - k) % 2]) for u in range(2))

    def tadd(a, b):
        return tuple(radd(x, y) for x, y in zip(a, b))

    def tneg(a):
        return tuple(tuple((-x) % m4 for x in r) for r in a)

    TZ0 = (RZ0, RZ0)
    cvec = ((2, 0, 0, 0, 0, 0), (0, 2, 0, 0, 0, 0))
    ok(all(tact(k, cvec) == cvec for k in range(4)), "c not G-invariant")

    def al(a, b):
        return cvec if a + b >= 4 else TZ0

    # 2-cocycle identity
    for a, b, d in itertools.product(range(4), repeat=3):
        lhs = tadd(al(a, b), al((a + b) % 4, d))
        rhs = tadd(tact(a, al(b, d)), al(a, (b + d) % 4))
        ok(lhs == rhs, "alpha not a 2-cocycle")
    # non-split over H: no kappa: H -> T2 with alpha(2,2) = kappa(2) + 2.kappa(2) - kappa(0)
    # i.e. c = (1 + sigma^2) kappa(2) (normalised).  (1 + sigma^2) kills the first summand.
    # (1 + sigma^2) T2 has zero first-summand components, while c does not:
    for u in range(2):
        for i in range(RL):
            t = [list(RZ0), list(RZ0)]
            t[u][i] = 1
            t = (tuple(t[0]), tuple(t[1]))
            im = tadd(t, tact(2, t))
            ok(all(im[v][j] == 0 for v in range(2) for j in range(2)), "C: (1+s^2) image")
    ok(any(cvec[v][j] for v in range(2) for j in range(2)), "C: c split")

    def mul(x, y):
        (t1, a), (t2, b) = x, y
        return (tadd(tadd(t1, tact(a, t2)), al(a, b)), (a + b) % 4)

    def inv(x):
        t, a = x
        ai = (-a) % 4
        return (tact(ai, tneg(tadd(t, al(a, ai)))), ai)

    def rt():
        return tuple(tuple(random.randrange(m4) for _ in range(RL)) for _ in range(2))

    def cj(m, s):
        return mul(mul(m, s), inv(m))

    Hs = [0, 2]
    for trial in range(10):
        m1, m2 = (rt(), 0), (rt(), 0)
        k = random.choice([1, 3])  # (t,g)->(3t,g) is a hom on W since 2 alpha = 0

        def phi(s):
            return cj(m1, s)

        def psi(s):
            return cj(m2, (tuple(tuple((k * a) % m4 for a in r) for r in s[0]), s[1]))

        def f(s):
            kk, g = mul(inv(phi(s)), psi(s))
            ok(g == 0, "C: not over same eta")
            return kk[0]

        for _ in range(60):
            s1, s2 = (rt(), random.choice(Hs)), (rt(), random.choice(Hs))
            ok(f(mul(s1, s2)) == radd(sact(-s2[1], f(s1)), f(s2)), "C: twisted relation fails")
        # propagation with a G_w-stable N
        gens = []
        for u in range(2):
            for i in range(RL):
                t = [list(RZ0), list(RZ0)]
                t[u][i] = 1
                gens.append(((tuple(t[0]), tuple(t[1])), 0))
        gens.append((rt(), 2))
        orbit = [sact(h, f(x)) for x in gens for h in Hs]
        span, fr = {RZ0}, [RZ0]
        while fr:
            y = fr.pop()
            for x in orbit:
                z = radd(x, y)
                if z not in span:
                    span.add(z)
                    fr.append(z)
        for _ in range(60):
            s_ = (TZ0, 0)
            for _ in range(random.randrange(1, 25)):
                g = random.choice(gens)
                s_ = mul(s_, g if random.random() < 0.6 else inv(g))
            ok(f(s_) in span, "C: propagation fails")
    print("Block C: twisted relation and propagation verified on non-split Z/4 model.")


if __name__ == "__main__":
    block_a()
    block_b()
    block_c()
    if FAIL:
        print(f"{len(FAIL)} failures")
        sys.exit(1)
    print("ALL CHECKS PASSED")
