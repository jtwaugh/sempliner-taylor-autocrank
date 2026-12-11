"""Falsification check for taniyama-b-relation (2): kott5 Lemma 9.1(2) on explicit Galois groups.

Setting.  E/Q finite Galois with group G, E inside C via rho_0 (the inclusion), c0 in G the complex
conjugation at w0 = w(rho_0).  Infinite places of E = left cosets g<c0> (w(rho_0 sigma) = sigma^{-1} w0,
convention rho_mu).  Serre torus: X^*(S) = {(phi, w) in Z^G x Z : phi(s c0 t) + phi(s t) = w for all s, t},
with Galois action (g phi)(t) = phi(g^{-1} t), and X_*(S) = Hom(X^*(S), Z) with (g lambda)(x) = lambda(g^{-1} x).
mu^can = evaluation at 1; [g] mu^can = evaluation at g^{-1}.  Transport along rho_0 sigma: ^{(rho_0 sigma)^{-1}} lambda
= sigma^{-1} lambda;  ^tau lambda = taubar lambda (tau acting through taubar in G).

The character  chi_{lambda,tau} = prod_rho ^{rho^{-1}}(lambda / ^tau lambda) o pi_{w(rho)} : T_{2,E} -> S  is, as an
element of Hom(X^*(S), Z[places]), the map
      x  |->  sum_sigma ( lambda(sigma x) - lambda(taubar^{-1} sigma x) ) . [sigma^{-1} w0].
Lemma 9.1(2) says it is zero (for lambda = mu^can; the card proves it for all lambda).

Checks (exact rational arithmetic; a rational basis of X^*(S) suffices since the map is linear):
  L91  chi_{lambda,tau} = 0 for every taubar in G and every lambda in {[g] mu^can} and random lambda,
       for G in {S3 x C2, D4, C4, C2 x C2, S3} and EVERY involution c0 (and c0 = 1: 'totally real' shadow);
  NEG1 on the full lattice Map(G,Z) x Z (no Serre relation; R_{E,C}-type), the same element is nonzero
       for some taubar, so the Serre relation is what makes it vanish;
  L911 the single product prod_rho ^{rho^{-1}} mu^can o pi_{w(rho)} (no division by ^tau mu^can) equals
       wt (x) sum_{w | infty} w (wt/2 (x) sum when c0 = 1, where 2 phi = w), the computation in the proof of
       Lemma 9.1(1); in particular it is NONZERO,
       so the vanishing in L91 is not an artefact of the bookkeeping;
  NDE  N_{D/E} o mu^can_D = mu^can_E on character lattices for quotient maps G_D ->> G_E (c_D |-> c_E).
"""
import os, sys, random, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import gen_group, pmul, pinv, identity

rng = random.Random(91)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def kernel_Q(rows, ncols):
    """rational basis of {v : rows . v = 0}."""
    A = [[Fraction(x) for x in r] for r in rows]
    piv = []; r = 0
    for col in range(ncols):
        pr = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 / A[r][col]
        A[r] = [x * inv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(col); r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncols
        v[f] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -A[i][f]
        basis.append(v)
    return basis

def serre_lattice(G, c0):
    """rational basis of X^*(S) inside Q^G x Q (coords: phi(g) for g in G, then w)."""
    idx = {g: i for i, g in enumerate(G)}
    n = len(G)
    rows = []
    for s in G:
        for t in G:
            row = [0] * (n + 1)
            row[idx[pmul(pmul(s, c0), t)]] += 1
            row[idx[pmul(s, t)]] += 1
            row[n] -= 1
            rows.append(row)
    return kernel_Q(rows, n + 1), idx

def gal_act(G, idx, g, x):
    """(g phi)(t) = phi(g^{-1} t); w unchanged."""
    n = len(G)
    y = [Fraction(0)] * (n + 1)
    gi = pinv(g)
    for t in G:
        y[idx[t]] = x[idx[pmul(gi, t)]]
    y[n] = x[n]
    return y

def evaluate(lam, x):
    return sum(a * b for a, b in zip(lam, x))

def chi_element(G, idx, c0, basis, lam, taubar, place_of):
    """returns dict basis_index -> {place: coefficient}; all zero iff chi = 0."""
    out = {}
    ti = pinv(taubar)
    for bi, x in enumerate(basis):
        coeffs = {}
        for sigma in G:
            u = place_of(sigma)
            val = evaluate(lam, gal_act(G, idx, sigma, x)) - evaluate(lam, gal_act(G, idx, pmul(ti, sigma), x))
            coeffs[u] = coeffs.get(u, 0) + val
        out[bi] = {u: v for u, v in coeffs.items() if v != 0}
    return out

def coset(g, c0):
    return frozenset({g, pmul(g, c0)})

def run(name, G):
    e = identity(G)
    n = len(G)
    invols = [g for g in G if g != e and pmul(g, g) == e] + [e]
    neg1_fired = neg2_fired = False
    tested = 0
    for c0 in invols:
        basis, idx = serre_lattice(G, c0)
        full = [[Fraction(int(i == j)) for j in range(n + 1)] for i in range(n + 1)]   # Map(G,Z) x Z
        place = lambda sigma: coset(pinv(sigma), c0)           # w(rho_0 sigma) = sigma^{-1} w0
        lams = []
        for g in G:                                            # [g] mu^can = ev_{g^{-1}}
            lam = [Fraction(0)] * (n + 1); lam[idx[pinv(g)]] = Fraction(1); lams.append((f"[{g}]mu", lam))
        for _ in range(3):
            lams.append(("random", [Fraction(rng.randint(-3, 3)) for _ in range(n + 1)]))
        for taubar in G:
            for lname, lam in lams:
                el = chi_element(G, idx, c0, basis, lam, taubar, place)
                check(all(not v for v in el.values()), f"{name}, c0={c0}, taubar={taubar}, lambda={lname}: chi != 0")
                tested += 1
            # NEG1: full lattice, lambda = mu^can
            mu = lams[G.index(e)][1]
            el = chi_element(G, idx, c0, full, mu, taubar, place)
            if any(v for v in el.values()):
                neg1_fired = True
        # L911: sum_sigma mu^can(sigma x) [sigma^{-1} w0]  ==  x_w * (sum of all places), and nonzero
        mu = lams[G.index(e)][1]
        places = {coset(g, c0) for g in G}
        for x in basis:
            coeffs = {}
            for sigma in G:
                u = place(sigma)
                coeffs[u] = coeffs.get(u, 0) + evaluate(mu, gal_act(G, idx, sigma, x))
            expected = x[n] if c0 != e else x[n] / 2     # totally real shadow: 2 phi = w, mu^can = wt/2
            check(all(coeffs.get(u, 0) == expected for u in places), f"{name}, c0={c0}: single product != wt (x) sum of places")
            if any(coeffs.values()):
                neg2_fired = True
    print(f"{name}: |G|={n}, involutions c0 tested={len(invols)-1} (+ c0=1), rank X^*(S) at first c0 = {len(serre_lattice(G, invols[0])[0])}, "
          f"chi-instances={tested}; NEG1 (no Serre relation) fired={neg1_fired}; L911 single product nonzero={neg2_fired}")
    return neg1_fired, neg2_fired

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
C2 = gen_group([(1, 0)])
def direct(G1, G2):
    n1 = len(G1[0])
    return sorted({tuple(list(a) + [n1 + x for x in b]) for a in G1 for b in G2})
S3xC2 = direct(S3, C2)
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
C4 = gen_group([(1, 2, 3, 0)])
V4 = gen_group([(1, 0, 3, 2), (2, 3, 0, 1)])
results = [run("S3xC2", S3xC2), run("D4", D4), run("C4", C4), run("C2xC2", V4), run("S3", S3)]
check(any(r[0] for r in results), "NEG1 never fired: the Serre relation was not needed in any model")
check(all(r[1] for r in results), "L911: the single product vanished identically in some model")

# NDE: N_{D/E} o mu^can_D = mu^can_E for a quotient G_D ->> G_E.  X^*(N)(phi,w) = (t -> phi(t|_E), w).
def nde(name, GD, GE, proj, cD):
    cE = proj(cD)
    basisE, idxE = serre_lattice(GE, cE)
    basisD, idxD = serre_lattice(GD, cD)
    nD, nE = len(GD), len(GE)
    eD, eE = identity(GD), identity(GE)
    for x in basisE:
        y = [Fraction(0)] * (nD + 1)
        for t in GD:
            y[idxD[t]] = x[idxE[proj(t)]]
        y[nD] = x[nE]
        # y lies in X^*(S_D): check the Serre relation
        ok = all(y[idxD[pmul(pmul(s, cD), t)]] + y[idxD[pmul(s, t)]] == y[nD] for s in GD for t in GD)
        check(ok, f"NDE {name}: X^*(N) does not land in X^*(S_D)")
        check(y[idxD[eD]] == x[idxE[eE]], f"NDE {name}: mu_D o X^*(N) != mu_E")
    print(f"NDE {name}: X^*(N_{{D/E}}) maps X^*(S_E) (rank {len(basisE)}) into X^*(S_D) (rank {len(basisD)}) and mu^can_D o X^*(N) = mu^can_E")

# S3 x C2 ->> C2 (kill S3) and D4 ->> C2 x C2 (kill the centre)
nde("S3xC2->C2", S3xC2, C2, lambda t: tuple(x - 3 for x in t[3:]), (0, 1, 2, 4, 3))
D4_center = (2, 3, 0, 1)
cosets = {}
reps = []
for g in D4:
    k = frozenset({g, pmul(g, D4_center)})
    if k not in cosets:
        cosets[k] = len(reps); reps.append(k)
V4_from_D4 = gen_group([(1, 0, 3, 2), (2, 3, 0, 1)])
# build the quotient map D4 -> V4 by matching multiplication tables
def quotient_iso():
    gens = [(1, 2, 3, 0), (0, 3, 2, 1)]
    images = {identity(D4): identity(V4_from_D4)}
    # r -> a, s -> b, as abstract generators of V4 = <a,b>
    a, b = (1, 0, 3, 2), (2, 3, 0, 1)
    frontier = [identity(D4)]
    while frontier:
        new = []
        for g in frontier:
            for gen, im in ((gens[0], a), (gens[1], b)):
                h = pmul(gen, g); hi = pmul(im, images[g])
                if h not in images:
                    images[h] = hi; new.append(h)
                else:
                    assert images[h] == hi
        frontier = new
    return images
img = quotient_iso()
nde("D4->C2xC2", D4, V4_from_D4, lambda t: img[t], (0, 3, 2, 1))

print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
