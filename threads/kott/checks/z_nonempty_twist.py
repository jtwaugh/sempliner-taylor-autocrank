#!/usr/bin/env python3
"""Falsification check for kott/the-set-of-cocycle-triples-z-e-f-d-is-non-empty.

Claim tested (finite linear model, additive notation, coefficients F_p):
  G finite group, T a G-module, iA: A -> T and iB: B -> T equivariant maps
  (A plays E^glob(E/F)^0_D, B plays E^loc(E/F)^0_D, T plays T_{2,E}(A_D)).
  For alpha_A in Z^2(G,A), alpha_B in Z^2(G,B):
     iA_* alpha_A and iB_* alpha_B cohomologous in Z^2(G,T)
        <=>  there is beta in C^1(G,T) with  ^beta(iB alpha_B) = iA alpha_A,
  where (convention twist_beta, transcribed additively)
     ^beta alpha(g1,g2) = alpha(g1,g2) + beta(g1 g2) - beta(g1) - g1.beta(g2).
  The direction '=>' is the content of the card (Z(E/F)_D non-empty given that the
  two classes have the same image in H^2(G,T), kott5 Lemma 6.3(5)); '<=' is the
  negative control (if the images differ, no beta exists, so the input is needed).
Also checked: ^beta alpha is again a 2-cocycle; ^{beta beta'} = ^beta ^beta'.
Models: G = Z/2 x Z/2 (trivial action, p = 2) and G = S3 on a twisted F_3-module.
"""
import itertools
import random
import sys

rng = random.Random(20261209)
FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


# ---------- linear algebra mod p ----------
def rank_mod_p(rows, p):
    rows = [list(r) for r in rows]
    if not rows:
        return 0
    ncol = len(rows[0])
    r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def solve_mod_p(cols, target, p):
    """Find x with sum x_j cols[j] = target (mod p), or None."""
    n = len(target)
    m = len(cols)
    aug = [[cols[j][i] % p for j in range(m)] + [target[i] % p] for i in range(n)]
    r = 0
    pivcols = []
    for c in range(m):
        piv = next((i for i in range(r, n) if aug[i][c]), None)
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        inv = pow(aug[r][c], p - 2, p)
        aug[r] = [x * inv % p for x in aug[r]]
        for i in range(n):
            if i != r and aug[i][c]:
                f = aug[i][c]
                aug[i] = [(x - f * y) % p for x, y in zip(aug[i], aug[r])]
        pivcols.append(c)
        r += 1
    for i in range(r, n):
        if aug[i][m]:
            return None
    x = [0] * m
    for i, c in enumerate(pivcols):
        x[c] = aug[i][m]
    return x


def kernel_mod_p(rows, ncol, p):
    """Basis of {x : rows . x = 0}."""
    A = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncol
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-A[i][fc]) % p
        basis.append(v)
    return basis


# ---------- group / module model ----------
class Module:
    def __init__(self, G, mul, act, dim, p):
        self.G, self.mul, self.actm, self.dim, self.p = G, mul, act, dim, p

    def act(self, g, v):
        M = self.actm(g)
        return tuple(sum(M[i][j] * v[j] for j in range(self.dim)) % self.p for i in range(self.dim))

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))


def d1(M, beta):
    """(d beta)(g1,g2) = g1.beta(g2) + beta(g1) - beta(g1 g2)."""
    return {(a, b): M.sub(M.add(M.act(a, beta[b]), beta[a]), beta[M.mul(a, b)]) for a in M.G for b in M.G}


def twist(M, beta, al):
    """^beta alpha = alpha - d beta."""
    db = d1(M, beta)
    return {k: M.sub(al[k], db[k]) for k in al}


def is_2cocycle(M, al):
    for a, b, c in itertools.product(M.G, repeat=3):
        lhs = M.add(M.act(a, al[(b, c)]), al[(a, M.mul(b, c))])
        rhs = M.add(al[(M.mul(a, b), c)], al[(a, b)])
        if lhs != rhs:
            return False
    return True


def flat2(M, al):
    return [x for k in sorted(al) for x in al[k]]


def z2_basis(M):
    """Basis of Z^2(G,M) as dicts."""
    keys = [(a, b) for a in M.G for b in M.G]
    keys.sort()
    n = len(keys) * M.dim
    idx = {(k, i): j for j, (k, i) in enumerate((k, i) for k in keys for i in range(M.dim))}
    rows = []
    for a, b, c in itertools.product(M.G, repeat=3):
        # a.al(b,c) + al(a,bc) - al(ab,c) - al(a,b) = 0, componentwise
        Ma = M.actm(a)
        for i in range(M.dim):
            row = [0] * n
            for j in range(M.dim):
                row[idx[((b, c), j)]] += Ma[i][j]
            row[idx[((a, M.mul(b, c)), i)]] += 1
            row[idx[((M.mul(a, b), c), i)]] -= 1
            row[idx[((a, b), i)]] -= 1
            rows.append([x % M.p for x in row])
    basis = kernel_mod_p(rows, n, M.p)
    out = []
    for v in basis:
        out.append({k: tuple(v[idx[(k, i)]] for i in range(M.dim)) for k in keys})
    return out


def rand_comb(M, basis):
    keys = basis[0].keys() if basis else []
    res = {k: tuple([0] * M.dim) for k in keys}
    for bvec in basis:
        c = rng.randrange(M.p)
        res = {k: tuple((x + c * y) % M.p for x, y in zip(res[k], bvec[k])) for k in res}
    return res


def push(Msrc, Mtgt, mat, al):
    return {k: tuple(sum(mat[i][j] * v[j] for j in range(Msrc.dim)) % Mtgt.p for i in range(Mtgt.dim))
            for k, v in al.items()}


def find_beta(T, target_diff):
    """Find beta in C^1(G,T) with d beta = target_diff, or None."""
    G = T.G
    cols = []
    for g in G:
        for i in range(T.dim):
            beta = {h: tuple([0] * T.dim) for h in G}
            e = [0] * T.dim
            e[i] = 1
            beta[g] = tuple(e)
            cols.append(flat2(T, d1(T, beta)))
    x = solve_mod_p(cols, flat2(T, target_diff), T.p)
    if x is None:
        return None
    beta = {}
    k = 0
    for g in G:
        beta[g] = tuple(x[k:k + T.dim])
        k += T.dim
    return beta


def cohomologous(T, a1, a2):
    diff = {k: T.sub(a1[k], a2[k]) for k in a1}
    return find_beta(T, diff) is not None


def run_model(name, A, B, T, iA, iB, trials=40):
    ZA, ZB = z2_basis(A), z2_basis(B)
    pos = neg = 0
    for _ in range(trials):
        aA = rand_comb(A, ZA)
        aB = rand_comb(B, ZB)
        ok(is_2cocycle(A, aA) and is_2cocycle(B, aB), f"{name}: sampled cochains are cocycles")
        pA, pB = push(A, T, iA, aA), push(B, T, iB, aB)
        same = cohomologous(T, pA, pB)
        # want beta with pB - d beta = pA, i.e. d beta = pB - pA
        beta = find_beta(T, {k: T.sub(pB[k], pA[k]) for k in pA})
        ok((beta is not None) == same, f"{name}: beta exists iff images cohomologous")
        if beta is not None:
            pos += 1
            tw = twist(T, beta, pB)
            ok(tw == pA, f"{name}: ^beta alpha_loc = alpha_glob")
            ok(is_2cocycle(T, tw), f"{name}: twist is a cocycle")
            # composition ^{beta+beta'} = ^beta ^beta'
            b2 = {g: tuple(rng.randrange(T.p) for _ in range(T.dim)) for g in T.G}
            bsum = {g: T.add(beta[g], b2[g]) for g in T.G}
            ok(twist(T, bsum, pB) == twist(T, beta, twist(T, b2, pB)), f"{name}: twist composition")
        else:
            neg += 1
    print(f"{name}: dimZ2(A)={len(ZA)} dimZ2(B)={len(ZB)}  solvable={pos} unsolvable(neg control)={neg}")
    ok(pos > 0, f"{name}: some positive instances")
    return pos, neg


def main():
    # Model 1: G = Z/2 x Z/2, trivial action, p = 2. A = B = F_2^2, T = F_2,
    # iA = first projection, iB = second projection.
    G1 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    mul1 = lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)
    I2 = [[1, 0], [0, 1]]
    A1 = Module(G1, mul1, lambda g: I2, 2, 2)
    B1 = Module(G1, mul1, lambda g: I2, 2, 2)
    T1 = Module(G1, mul1, lambda g: [[1]], 1, 2)
    _, n1 = run_model("V4/F2", A1, B1, T1, [[1, 0]], [[0, 1]])
    ok(n1 > 0, "V4/F2: negative control occurs (input is genuinely needed)")

    # Model 2: G = S3 (perms of 3 points), p = 3. T = F_3^3 permutation module twisted by sign,
    # A = F_3 sign module embedded diagonally, B = T itself with identity.
    G2 = list(itertools.permutations(range(3)))
    mul2 = lambda a, b: tuple(a[b[i]] for i in range(3))

    def sign(g):
        s = 1
        for i in range(3):
            for j in range(i + 1, 3):
                if g[i] > g[j]:
                    s = -s
        return s

    def permmat(g):
        M = [[0] * 3 for _ in range(3)]
        for i in range(3):
            M[g[i]][i] = sign(g) % 3
        return M

    def mm(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) % 3 for j in range(3)] for i in range(3)]

    for g in G2:
        for h in G2:
            ok(mm(permmat(g), permmat(h)) == permmat(mul2(g, h)), "S3: action is a homomorphism")
    T2 = Module(G2, mul2, permmat, 3, 3)
    A2 = Module(G2, mul2, lambda g: [[sign(g) % 3]], 1, 3)
    B2 = Module(G2, mul2, permmat, 3, 3)
    run_model("S3/F3-twisted", A2, B2, T2, [[1], [1], [1]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]], trials=25)

    if FAIL:
        print(f"{len(FAIL)} failures")
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
