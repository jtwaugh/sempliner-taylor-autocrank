"""Falsification check for the formal part of kott/kottwitz-kappa-properties.

Claim: for Gamma finite acting on a finite set V (a model of V_E) and on a f.g. abelian group
Lambda (a model of Lambda_G, possibly with torsion), with Sigma: Z[V] (x) Lambda -> Lambda,
sum w (x) x_w |-> sum x_w, and j: Z[V]_0 (x) Lambda -> Z[V] (x) Lambda the inclusion,
  (a) Sigma o j = 0 already before coinvariants, and Sigma is Gamma-equivariant;
  (b) on Gamma-coinvariants, im(j_Gamma) = ker(Sigma_Gamma) and Sigma_Gamma is onto.
(b) is tested as: coker(j_Gamma) and Lambda_Gamma have the same abelian invariants; since
Sigma_Gamma induces a surjection coker(j_Gamma) -> Lambda_Gamma (Sigma is onto, Sigma j = 0) and
f.g. abelian groups are Hopfian, equality of invariants is equivalent to exactness.
Non-trivial actions: S3 and D4 on several coset spaces, Lambda with sign/permutation actions,
Lambda with torsion, and V with fixed points (decomposition group = Gamma).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import gen_group, pmul, smith_invariants

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def kron(A, B):
    return [[A[i // len(B)][k // len(B[0])] * B[i % len(B)][k % len(B[0])]
             for k in range(len(A[0]) * len(B[0]))] for i in range(len(A) * len(B))]

def matvec(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]

def invariants(ngens, rels):
    """Abelian invariants of Z^ngens / span(rels) as sorted list (0 = free factor)."""
    if not rels:
        return [0] * ngens
    d = [x for x in smith_invariants(rels) if x != 1]
    nz = len([x for x in smith_invariants(rels) if x != 0])
    free = ngens - nz
    return sorted([x for x in d if x != 0]) + [0] * free

def coinv_rels(G, rep, n_lam, lam_rep, lam_rels):
    """Relations for (X (x) Lambda)_G with X free of rank r (matrices rep[g]),
    Lambda = Z^n_lam / lam_rels (matrices lam_rep[g])."""
    r = len(rep[G[0]])
    N = r * n_lam
    rels = []
    for g in G:
        K = kron(rep[g], lam_rep[g])
        for c in range(N):
            v = [K[i][c] - (1 if i == c else 0) for i in range(N)]
            if any(v):
                rels.append(v)
    for i in range(r):
        for l in lam_rels:
            v = [0] * N
            for k in range(n_lam):
                v[i * n_lam + k] = l[k]
            rels.append(v)
    return rels

def perm_rep(G, points, act):
    idx = {p: i for i, p in enumerate(points)}
    rep = {}
    for g in G:
        M = [[0] * len(points) for _ in points]
        for p in points:
            M[idx[act(g, p)]][idx[p]] = 1
        rep[g] = M
    return rep

def run(name, G, cosets_subgroups, lam_n, lam_rep, lam_rels):
    # V = disjoint union of G/H_k ; points (k, frozenset coset)
    V = []
    for k, H in enumerate(cosets_subgroups):
        cos = sorted({frozenset(pmul(g, h) for h in H) for g in G}, key=lambda c: sorted(c))
        V += [(k, c) for c in cos]
    act = lambda g, p: (p[0], frozenset(pmul(g, x) for x in p[1]))
    P = perm_rep(G, V, act)          # Z[V]
    m = len(V)
    # Z[V]_0 basis f_i = e_i - e_0 (i>=1); inclusion matrix J (m x (m-1))
    J = [[(1 if i == c + 1 else 0) - (1 if i == 0 else 0) for c in range(m - 1)] for i in range(m)]
    # action on Z[V]_0 in f-basis: sigma f_c = P e_{c+1} - P e_0, rewrite e_i - e_0 coordinates
    rep0 = {}
    for g in G:
        cols = []
        for c in range(m - 1):
            v = [P[g][i][c + 1] - P[g][i][0] for i in range(m)]
            check(sum(v) == 0, f"{name}: Z[V]_0 not stable")
            cols.append(v[1:])          # coordinates in f-basis
        rep0[g] = [[cols[c][i] for c in range(m - 1)] for i in range(m - 1)]
        # verify J rep0 = P J
        for c in range(m - 1):
            lhs = matvec(J, [rep0[g][i][c] for i in range(m - 1)])
            rhs = matvec(P[g], [J[i][c] for i in range(m)])
            check(lhs == rhs, f"{name}: rep0 wrong")
    # Sigma: Z[V] (x) Lambda -> Lambda, block row of identities
    Sig = [[1 if k % lam_n == i else 0 for k in range(m * lam_n)] for i in range(lam_n)]
    Jl = kron(J, [[1 if a == b else 0 for b in range(lam_n)] for a in range(lam_n)])
    # (a) Sigma j = 0 exactly; Sigma equivariant
    for c in range(len(Jl[0])):
        check(all(x == 0 for x in matvec(Sig, [Jl[i][c] for i in range(len(Jl))])), f"{name}: Sigma j != 0")
    for g in G:
        K = kron(P[g], lam_rep[g])
        for c in range(m * lam_n):
            col = [K[i][c] for i in range(m * lam_n)]
            e = [1 if i == c else 0 for i in range(m * lam_n)]
            check(matvec(Sig, col) == matvec(lam_rep[g], matvec(Sig, e)), f"{name}: Sigma not equivariant")
    # (b) coker(j_Gamma) vs Lambda_Gamma
    RB = coinv_rels(G, P, lam_n, lam_rep, lam_rels)
    jcols = [[Jl[i][c] for i in range(len(Jl))] for c in range(len(Jl[0]))]
    coker = invariants(m * lam_n, RB + jcols)
    lamG = invariants(lam_n, coinv_rels(G, {g: [[1]] for g in G}, lam_n, lam_rep, lam_rels))
    check(coker == lamG, f"{name}: coker j_G {coker} != Lambda_G {lamG}")
    print(f"{name}: |V|={m} coker(j_G)={coker} Lambda_G={lamG}")

# S3 on {0,1,2}
s3 = gen_group([(1, 0, 2), (1, 2, 0)])
e3 = (0, 1, 2)
sign = lambda p: 1 if sum(1 for i in range(3) for k in range(i + 1, 3) if p[i] > p[k]) % 2 == 0 else -1
permZ3 = {g: [[1 if g[c] == i else 0 for c in range(3)] for i in range(3)] for g in s3}
C2 = [e3, (1, 0, 2)]
C3 = gen_group([(1, 2, 0)])
# Lambda = Z^3 permutation (X_* of a maximal torus of GL3 with Weil-restricted action)
run("S3/perm-Z3/V=S3/C2+S3/C3+pt", s3, [C2, C3, s3], 3, permZ3, [])
# Lambda = Z^3/(1,1,1)  (PGL3-type quotient, torsion-free) with permutation action
run("S3/Z3mod111", s3, [C2, [e3], s3], 3, permZ3, [[1, 1, 1]])
# Lambda = Z with sign action, Lambda = Z/3 with sign action (torsion)
sgn = {g: [[sign(g)]] for g in s3}
run("S3/sign-Z", s3, [C2, C3], 1, sgn, [])
run("S3/sign-Z/3", s3, [C2, C3, [e3]], 1, sgn, [[3]])
run("S3/sign-Z/2", s3, [C3, s3], 1, sgn, [[2]])
# D4 acting on 4 points, Lambda = Z^2 via rotation matrices (faithful nontrivial)
d4 = gen_group([(1, 2, 3, 0), (3, 2, 1, 0)])
def d4mat(g):
    # action on Z^2 = span(p0-p2, p1-p3)
    vecs = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
    c0 = vecs[g[0]]; c1 = vecs[g[1]]
    return [[c0[0], c1[0]], [c0[1], c1[1]]]
D4rep = {g: d4mat(g) for g in d4}
e4 = (0, 1, 2, 3)
run("D4/rot-Z2", d4, [[e4, (2, 3, 0, 1)], [e4, (3, 2, 1, 0)], d4], 2, D4rep, [])
run("D4/rot-Z2-mod2", d4, [[e4], [e4, (1, 0, 3, 2)]], 2, D4rep, [[2, 0], [0, 2]])

print("FAILS:", fails)
sys.exit(1 if fails else 0)
