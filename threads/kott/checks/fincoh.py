"""Shared finite-model helpers for the kott checks (pure python, no deps).

Groups: elements are permutation tuples; product (p*q)(i) = p[q[i]] (apply q first).
Modules: (Z/n)^d with a left action given by integer matrices rho[g] (d x d, mod n).
Cochains: dicts keyed by tuples of group elements, values are tuples in (Z/n)^d.
"""
import itertools, random

# ---------------------------------------------------------------- groups
def pmul(p, q):
    return tuple(p[i] for i in q)

def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

def gen_group(gens):
    n = len(gens[0])
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = pmul(g, x)
                if y not in G:
                    G.add(y); new.append(y)
        frontier = new
    return sorted(G)

def identity(G):
    return tuple(range(len(G[0])))

# ---------------------------------------------------------------- modules
class Module:
    """(Z/n)^d with left G-action g -> matrix (list of rows)."""
    def __init__(self, G, n, d, rho):
        self.G, self.n, self.d, self.rho = G, n, d, rho
        self.zero = tuple([0] * d)
        for g in G:
            for h in G:
                assert self.mat_eq(self.matmul(rho[g], rho[h]), rho[pmul(g, h)]), "not a representation"
    def matmul(self, A, B):
        d, n = self.d, self.n
        return [[sum(A[i][k] * B[k][j] for k in range(d)) % n for j in range(d)] for i in range(d)]
    def mat_eq(self, A, B):
        return all(A[i][j] % self.n == B[i][j] % self.n for i in range(self.d) for j in range(self.d))
    def act(self, g, a):
        M = self.rho[g]
        return tuple(sum(M[i][k] * a[k] for k in range(self.d)) % self.n for i in range(self.d))
    def add(self, a, b):
        return tuple((x + y) % self.n for x, y in zip(a, b))
    def neg(self, a):
        return tuple((-x) % self.n for x in a)
    def sub(self, a, b):
        return self.add(a, self.neg(b))
    def elements(self):
        return list(itertools.product(range(self.n), repeat=self.d))
    def rand(self, rng):
        return tuple(rng.randrange(self.n) for _ in range(self.d))
    def fixed(self):
        return [a for a in self.elements() if all(self.act(g, a) == a for g in self.G)]

def perm_module(G, n, points_action):
    """Permutation module (Z/n)[X] where points_action(g) is a permutation of range(|X|)."""
    k = len(points_action(G[0]))
    rho = {}
    for g in G:
        p = points_action(g)
        M = [[0] * k for _ in range(k)]
        for i in range(k):
            M[p[i]][i] = 1
        rho[g] = M
    return Module(G, n, k, rho)

# ---------------------------------------------------------------- cochains (additive notation)
def coboundary1(M, beta):
    """d beta for a 1-cochain: (g1,g2) -> g1 b(g2) - b(g1 g2) + b(g1)."""
    G = M.G
    return {(g, h): M.add(M.sub(M.act(g, beta[h]), beta[pmul(g, h)]), beta[g]) for g in G for h in G}

def coboundary0(M, a):
    """1-cocycle g -> g a - a."""
    return {g: M.sub(M.act(g, a), a) for g in M.G}

def is_2cocycle(M, al):
    G = M.G
    for g1 in G:
        for g2 in G:
            for g3 in G:
                lhs = M.add(M.act(g1, al[(g2, g3)]), al[(g1, pmul(g2, g3))])
                rhs = M.add(al[(pmul(g1, g2), g3)], al[(g1, g2)])
                if lhs != rhs:
                    return False
    return True

def is_1cocycle(M, b):
    G = M.G
    return all(b[pmul(g, h)] == M.add(b[g], M.act(g, b[h])) for g in G for h in G)

# ---------------------------------------------------------------- linear algebra mod prime p
def rref_mod_p(rows, p):
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    ncols = len(rows[0]) if rows else 0
    for c in range(ncols):
        pr = None
        for i in range(r, len(rows)):
            if rows[i][c] % p:
                pr = i; break
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
        if r == len(rows):
            break
    return rows[:r], piv

def in_span_mod_p(vectors, target, p):
    if not vectors:
        return all(x % p == 0 for x in target)
    R, _ = rref_mod_p(vectors, p)
    R2, _ = rref_mod_p(vectors + [list(target)], p)
    return len(R2) == len(R)

def kernel_mod_p(A, ncols, p):
    """Basis of {x : A x = 0} over F_p; A is list of rows."""
    if not A:
        return [[1 if i == j else 0 for i in range(ncols)] for j in range(ncols)]
    R, piv = rref_mod_p(A, p)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % p
        basis.append(v)
    return basis

def flatten2(M, al):
    return [x for g in M.G for h in M.G for x in al[(g, h)]]

def is_2coboundary_mod_p(M, al, p, sub=None):
    """Is the 2-cocycle al a coboundary d(beta) with beta valued in M (or in the
    submodule spanned by the vectors `sub`)? Linear algebra over F_p."""
    G = M.G
    basis_vals = sub if sub is not None else [tuple(1 if i == j else 0 for i in range(M.d)) for j in range(M.d)]
    gens = []
    for g in G:
        for v in basis_vals:
            beta = {h: (v if h == g else M.zero) for h in G}
            gens.append(flatten2(M, coboundary1(M, beta)))
    return in_span_mod_p(gens, flatten2(M, al), p)

def z2_basis_mod_p(M, p):
    """Basis of Z^2(G, M) for an F_p-module M (n == p)."""
    G = M.G
    idx = {}
    k = 0
    for g in G:
        for h in G:
            for i in range(M.d):
                idx[(g, h, i)] = k; k += 1
    rows = []
    for g1 in G:
        for g2 in G:
            for g3 in G:
                # g1 al(g2,g3) - al(g1g2,g3) + al(g1,g2g3) - al(g1,g2) = 0
                for i in range(M.d):
                    row = [0] * k
                    Mg = M.rho[g1]
                    for j in range(M.d):
                        row[idx[(g2, g3, j)]] = (row[idx[(g2, g3, j)]] + Mg[i][j]) % p
                    row[idx[(pmul(g1, g2), g3, i)]] = (row[idx[(pmul(g1, g2), g3, i)]] - 1) % p
                    row[idx[(g1, pmul(g2, g3), i)]] = (row[idx[(g1, pmul(g2, g3), i)]] + 1) % p
                    row[idx[(g1, g2, i)]] = (row[idx[(g1, g2, i)]] - 1) % p
                    rows.append(row)
    B = kernel_mod_p(rows, k, p)
    def unflat(v):
        return {(g, h): tuple(v[idx[(g, h, i)]] for i in range(M.d)) for g in G for h in G}
    return [unflat(v) for v in B]

def random_z2(M, p, rng, basis=None):
    basis = basis or z2_basis_mod_p(M, p)
    al = {(g, h): M.zero for g in M.G for h in M.G}
    for b in basis:
        c = rng.randrange(p)
        for key in al:
            al[key] = M.add(al[key], tuple((c * x) % p for x in b[key]))
    return al

# ---------------------------------------------------------------- integer Smith normal form (small)
def smith_invariants(A):
    """Invariant factors (nonzero diagonal) of an integer matrix A (list of rows)."""
    A = [list(r) for r in A]
    m = len(A); n = len(A[0]) if m else 0
    diag = []
    t = 0
    while t < min(m, n):
        # find nonzero entry with minimal abs value in submatrix
        best = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j] != 0 and (best is None or abs(A[i][j]) < abs(A[best[0]][best[1]])):
                    best = (i, j)
        if best is None:
            break
        i, j = best
        A[t], A[i] = A[i], A[t]
        for r in A:
            r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[t])]
                if A[i][t] != 0:
                    A[t], A[i] = A[i], A[t]; done = False
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A:
                        r[j] -= q * r[t]
                if A[t][j] != 0:
                    for r in A:
                        r[t], r[j] = r[j], r[t]
                    done = False
            if done:
                # divisibility condition
                for i in range(t + 1, m):
                    for j in range(t + 1, n):
                        if A[i][j] % A[t][t] != 0:
                            A[t] = [x + y for x, y in zip(A[t], A[i])]
                            done = False
                            break
                    if not done:
                        break
        diag.append(abs(A[t][t]))
        t += 1
    return diag

def abelian_invariants(gens_count, relations):
    """Z^gens_count / <relations>: returns (free_rank, torsion list)."""
    if not relations:
        return gens_count, []
    d = smith_invariants(relations)
    rank = gens_count - len(d)
    return rank, [x for x in d if x != 1]
