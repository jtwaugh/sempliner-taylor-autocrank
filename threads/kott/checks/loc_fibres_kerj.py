"""Falsification check for the formal part of kott/loc-onto-ker-kappabar.

Finite models: Gamma finite (permutation group), V a finite Gamma-set (model of V_E: union of
coset spaces Gamma/H, H = decomposition group), Lambda = Z^n / lam_rels with a Gamma-action
(model of Lambda_G, torsion allowed). j: (Z[V]_0 (x) Lambda)_Gamma -> (Z[V] (x) Lambda)_Gamma.

  (A) Shapiro: for each orbit (place v) with base point vt, the map pi_v (w (x) x |-> sigma_w x,
      sigma_w w = vt, into Lambda_{Gamma_vt}) is well defined on coinvariants (independent of the
      choice of sigma_w and killed by (g-1)), and beta = pi_v o j, where
      beta(sum w (x) l_w) = sum_{sigma in Gamma_vt \\ Gamma} sigma l_{sigma^-1 vt}   (kott5 p.74).
  (B) ker(j_Gamma) is finite and killed by |Gamma|  (it is a quotient of H_1(Gamma, Lambda)).
  Negative control: some model has ker(j_Gamma) != 0, so j is not injective and the finite-fibre
  argument genuinely needs (B).
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import gen_group, pmul, pinv, smith_invariants

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def matvec(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]

def lat_rank_prod(vs):
    vs = [v for v in vs if any(v)]
    if not vs:
        return 0, 1
    d = [x for x in smith_invariants(vs) if x != 0]
    p = 1
    for x in d:
        p *= x
    return len(d), p

def in_lattice(L, x):
    if not any(x):
        return True
    r1, p1 = lat_rank_prod(L)
    r2, p2 = lat_rank_prod(L + [x])
    return r1 == r2 and p1 == p2

def int_kernel(N, ncols):
    """Z-basis of {x in Z^ncols : N x = 0} by unimodular column reduction."""
    rows = len(N)
    C = [[N[i][c] for i in range(rows)] for c in range(ncols)]          # columns of N
    U = [[1 if i == c else 0 for i in range(ncols)] for c in range(ncols)]  # transforms
    piv_row = 0
    start = 0
    for r in range(rows):
        if start >= ncols:
            break
        while True:
            nz = [c for c in range(start, ncols) if C[c][r] != 0]
            if len(nz) <= 1:
                break
            m = min(nz, key=lambda c: abs(C[c][r]))
            for c in nz:
                if c != m:
                    q = C[c][r] // C[m][r]
                    C[c] = [a - q * b for a, b in zip(C[c], C[m])]
                    U[c] = [a - q * b for a, b in zip(U[c], U[m])]
        nz = [c for c in range(start, ncols) if C[c][r] != 0]
        if nz:
            c = nz[0]
            C[start], C[c] = C[c], C[start]
            U[start], U[c] = U[c], U[start]
            start += 1
    return [U[c] for c in range(start, ncols)]

def run(name, G, subgroups, n, lam, lam_rels, expect_nonzero=None):
    global fails
    e = tuple(range(len(G[0])))
    order = len(G)
    # V = disjoint union of G/H ; base point of orbit k is the coset H itself
    V, base, stab = [], {}, {}
    for k, H in enumerate(subgroups):
        cos = sorted({frozenset(pmul(g, h) for h in H) for g in G}, key=lambda c: sorted(c))
        for c in cos:
            V.append((k, c))
        base[k] = (k, frozenset(H)); stab[k] = H
    act = lambda g, p: (p[0], frozenset(pmul(g, x) for x in p[1]))
    m = len(V); idx = {p: i for i, p in enumerate(V)}
    N = m * n
    def gact(g, vec):          # action on Z[V] (x) Z^n, coordinates (w, i)
        out = [0] * N
        for w in range(m):
            img = idx[act(g, V[w])]
            lx = matvec(lam[g], vec[w * n:(w + 1) * n])
            for i in range(n):
                out[img * n + i] += lx[i]
        return out
    unit = lambda k: [1 if i == k else 0 for i in range(N)]
    RB = []                    # relations of (Z[V] (x) Lambda)_Gamma
    for g in G:
        for c in range(N):
            v = [a - b for a, b in zip(gact(g, unit(c)), unit(c))]
            if any(v): RB.append(v)
    for w in range(m):
        for l in lam_rels:
            v = [0] * N
            for i in range(n): v[w * n + i] = l[i]
            RB.append(v)
    # Z[V]_0 (x) Lambda basis: (e_w - e_0) (x) f_i, w >= 1 ; inclusion J : Z^{(m-1)n} -> Z^N
    a = (m - 1) * n
    Jcols = []
    for w in range(1, m):
        for i in range(n):
            v = [0] * N; v[w * n + i] = 1; v[i] -= 1; Jcols.append(v)
    J = [[Jcols[c][r] for c in range(a)] for r in range(N)]
    # relations of (Z[V]_0 (x) Lambda)_Gamma, pulled back along the injective J
    RA = []
    for g in G:
        for c in range(a):
            img = [x - y for x, y in zip(gact(g, Jcols[c]), Jcols[c])]
            # coordinates of img in the J-basis: img[w*n+i] for w>=1 (J is injective, img in Z[V]_0)
            check(all(sum(img[w * n + i] for w in range(m)) == 0 for i in range(n)), f"{name}: Z[V]_0 not stable")
            coords = img[n:]
            check(matvec(J, coords) == img, f"{name}: J-coords wrong")
            if any(coords): RA.append(coords)
    for w in range(1, m):
        for l in lam_rels:
            v = [0] * a
            for i in range(n): v[(w - 1) * n + i] = l[i]
            RA.append(v)
    # (A) Shapiro projection pi_v and beta
    for k, H in enumerate(subgroups):
        vt = base[k]
        LH = [x for h in H for c in range(n)
              for x in [[matvec(lam[h], [1 if t == c else 0 for t in range(n)])[i] - (1 if i == c else 0) for i in range(n)]]
              if any(x)] + [list(l) for l in lam_rels]   # relations of Lambda_{Gamma_vt}
        def sig_choices(w):
            return [g for g in G if act(g, V[w]) == vt]
        def pi(vec, pick=0):
            out = [0] * n
            for w in range(m):
                if V[w][0] != k: continue
                ch = sig_choices(w); s = ch[pick % len(ch)]
                lx = matvec(lam[s], vec[w * n:(w + 1) * n])
                out = [x + y for x, y in zip(out, lx)]
            return out
        rng = random.Random(1000 + k)
        # well-defined: independent of sigma_w, kills (g-1)
        for _ in range(6):
            vec = [rng.randint(-3, 3) for _ in range(N)]
            p0 = pi(vec, 0)
            for pick in range(1, 4):
                check(in_lattice(LH, [x - y for x, y in zip(pi(vec, pick), p0)]), f"{name}: pi_v depends on sigma_w")
            for g in G:
                d = [x - y for x, y in zip(pi(gact(g, vec)), p0)]
                check(in_lattice(LH, d), f"{name}: pi_v not Gamma-invariant")
        # beta = pi_v o j on Z[V]_0 (x) Lambda
        cos_reps = []                               # right cosets Gamma_vt \ Gamma
        seen = set()
        for g in G:
            rc = frozenset(pmul(h, g) for h in H)
            if rc not in seen:
                seen.add(rc); cos_reps.append(g)
        for _ in range(8):
            x = [rng.randint(-3, 3) for _ in range(a)]
            vec = matvec(J, x)
            beta = [0] * n
            for s in cos_reps:
                w = idx[act(pinv(s), vt)]
                beta = [p + q for p, q in zip(beta, matvec(lam[s], vec[w * n:(w + 1) * n]))]
            check(in_lattice(LH, [p - q for p, q in zip(beta, pi(vec))]), f"{name}: beta != pi_v o j")
    # (B) ker j_Gamma = {x : Jx in span RB} / span RA
    Nmat = [[J[r][c] for c in range(a)] + [RB[t][r] for t in range(len(RB))] for r in range(N)]
    K = int_kernel(Nmat, a + len(RB))
    for kv in K:
        check(all(x == 0 for x in matvec(Nmat, kv)), f"{name}: int_kernel returned a non-kernel vector")
    P = [kv[:a] for kv in K if any(kv[:a])]
    # completeness of the kernel basis on random kernel elements: J x = sum c_t RB_t
    rng = random.Random(7)
    for _ in range(4):
        cs = [rng.randint(-2, 2) for _ in RB]
        tgt = [sum(c * RB[t][r] for t, c in enumerate(cs)) for r in range(N)]
        # tgt in im(J) iff its column sums over w vanish; then x = tgt[n:]
        if all(sum(tgt[w * n + i] for w in range(m)) == 0 for i in range(n)):
            x = tgt[n:]
            check(in_lattice(RA + P, x), f"{name}: kernel basis incomplete")
    rA, prodA = lat_rank_prod(RA)
    rPA, prodPA = lat_rank_prod(RA + P)
    finite = (rA == rPA)
    check(finite, f"{name}: ker j_Gamma infinite (rank {rA} vs {rPA})")
    size = prodA // prodPA if finite else None
    for p in P:
        check(in_lattice(RA, [order * x for x in p]), f"{name}: ker j not killed by |Gamma|={order}")
    print(f"{name}: |V|={m} |Gamma|={order} |ker j_Gamma|={size}")
    if expect_nonzero is not None:
        check((size or 0) > 1, f"{name}: negative control expected ker j != 0")
    return size

# C2 regular: ker j = Z/2 (negative control: j not injective)
c2 = gen_group([(1, 0)]); e2 = (0, 1)
triv = lambda G, n: {g: [[1 if i == k else 0 for k in range(n)] for i in range(n)] for g in G}
run("C2/V=C2/1/Lambda=Z", c2, [[e2]], 1, triv(c2, 1), [], expect_nonzero=True)
run("C2/V=C2/1+pt/Lambda=Z", c2, [[e2], c2], 1, triv(c2, 1), [])
# S3 models
s3 = gen_group([(1, 0, 2), (1, 2, 0)]); e3 = (0, 1, 2)
sign = lambda p: 1 if sum(1 for i in range(3) for k in range(i + 1, 3) if p[i] > p[k]) % 2 == 0 else -1
permZ3 = {g: [[1 if g[c] == i else 0 for c in range(3)] for i in range(3)] for g in s3}
C2s = [e3, (1, 0, 2)]; C3 = gen_group([(1, 2, 0)])
run("S3/V=S3/C2+S3/1/perm-Z3", s3, [C2s, [e3]], 3, permZ3, [])
run("S3/V=S3/C3+S3/C2/Z3mod111", s3, [C3, C2s], 3, permZ3, [[1, 1, 1]])
run("S3/V=S3/1/sign-Z", s3, [[e3]], 1, {g: [[sign(g)]] for g in s3}, [], expect_nonzero=True)
run("S3/V=S3/C2+pt/sign-Z/3", s3, [C2s, s3], 1, {g: [[sign(g)]] for g in s3}, [[3]])
# V4 = C2 x C2 on 4 points, trivial Lambda = Z and Z/2
v4 = gen_group([(1, 0, 3, 2), (2, 3, 0, 1)]); e4 = (0, 1, 2, 3)
run("V4/V=V4/1/Z", v4, [[e4]], 1, triv(v4, 1), [], expect_nonzero=True)
run("V4/V=V4/C2a+V4/C2b/Z", v4, [[e4, (1, 0, 3, 2)], [e4, (2, 3, 0, 1)]], 1, triv(v4, 1), [])
# D4 rotation action on Z^2
d4 = gen_group([(1, 2, 3, 0), (3, 2, 1, 0)])
def d4mat(g):
    vecs = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
    c0 = vecs[g[0]]; c1 = vecs[g[1]]
    return [[c0[0], c1[0]], [c0[1], c1[1]]]
run("D4/V=D4/C2+D4/C2'/rot-Z2", d4, [[e4, (2, 3, 0, 1)], [e4, (3, 2, 1, 0)]], 2, {g: d4mat(g) for g in d4}, [])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
