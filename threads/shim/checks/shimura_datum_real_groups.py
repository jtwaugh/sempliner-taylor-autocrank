"""Numerical falsification check for shim2 §2.4 / §3.1 (p.22-23, p.31-32):
  * definitions of basic / compactifying / minuscule cocharacters,
  * the equivalence  mu  <->  h_mu  between the cocharacter and Deligne h-formulations,
    including ad h(i) = ad mu(-1) and Deligne's axiom (1) on the characters of ad o h_C,
  * the real cocycle lambda-hat_G(mu) = (mu c-mu, mu(-1)) satisfies J . cJ = nu(-1)  (p.23).

Groups (as real forms of complex matrix groups, real structure sigma = antiholomorphic involution):
  GL2       sigma(g) = conj(g);                    Lie G^ad(R) = sl2(R)
  GSp4      sigma(g) = conj(g), form J4;           Lie G^ad(R) = sp4(R)
  PU(2,1)   sigma(g) = H (g^*)^{-1} H, H=diag(1,1,-1); Lie = su(2,1)
  H^x       sigma(g) = Jq conj(g) Jq^{-1} (quaternions); Lie = su(2)
  and the quaternionic group of the intro's cubic example, G_i(R) = GL2(R) x H^x x H^x (componentwise).
c-mu is computed as z -> sigma(mu(conj z)).  Compactifying is tested as: theta = Ad mu(-1) preserves
Lie G^ad(R) and the trace form B(X, theta X) is negative definite there (trace form = positive
multiple of the Killing form on each simple factor).
Negative controls (must be detected): split cocharacter diag(z,1) of GL2 (not basic); the square of the
elliptic cocharacter (not minuscule, not compactifying); diag(z,1,1) on PU(2,1) (basic, minuscule,
but NOT compactifying); diag(z,1) on H^x (basic, as the paper's p.22 remark predicts for compact
G^ad(R), but NOT compactifying).  Round trip h -> mu_h -> h_{mu_h} = h for GL2 and GSp4.

Lemma 2.2 section (card basic-compactifying-classes), G^ad(R) compact (H^x and U(3)):
 (A) counterexample to "compact G^ad(R): compactifying => central": diag(z,z^{-1}) on H^x is basic and
     compactifying but non-central (and not minuscule);
 (B) uniqueness: for random maximal R-tori T (centralizers of random regular X in Lie G(R), built
     independently of the diagonal torus) and EVERY mu in X_*(T) n C (all Weyl permutations of the
     weights), mu is basic and an explicit h in G(R) with h mu0 h^{-1} = mu is found (classes
     diag(z,1) on H^x; (1,0,0), (1,1,0), (1,0,-1) on U(3));
 (C) basic <=> through an R-torus along a path g(s)=exp(sA) (A Hermitian) leaving the R-tori: basic
     only at s=0;
 (D) proof step: basic mu has mu(S^1) inside G^ad(R) (sigma(mu(z)) mu(z)^{-1} central for |z|=1);
 (E) corrected criterion: for all diag(z^a,z^b,z^c) on U(3), |a|,|b|,|c|<=2: compactifying <=> all
     adjoint weights even; minuscule + compactifying => central; non-central compactifying classes exist.
Not tested: Lemma 2.2 for non-compact G^ad(R) (it is only claimed for compact), groups beyond
H^x/U(3), or the general Weyl-group input W_T(C) = W_{T,R} beyond these instances.
"""
import sys
import numpy as np

rng = np.random.default_rng(0)
fails = []
def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)

TOL = 1e-8


def real_basis_of_lie(n, constraints):
    """Real basis of {X in M_n(C): all constraints(X) == 0} (constraints real-linear)."""
    dim = 2 * n * n
    def vec_to_mat(v):
        return (v[:n * n] + 1j * v[n * n:]).reshape(n, n)
    cols = []
    for k in range(dim):
        e = np.zeros(dim); e[k] = 1
        X = vec_to_mat(e)
        out = np.concatenate([np.concatenate([c(X).real.ravel(), c(X).imag.ravel()]) for c in constraints])
        cols.append(out)
    A = np.array(cols).T
    u, s, vt = np.linalg.svd(A)
    rank = int((s > 1e-9).sum())
    null = vt[rank:]
    return [vec_to_mat(v) for v in null]


def coords(basis, X):
    """complex coordinates of X in the C-span of the real basis."""
    B = np.array([b.ravel() for b in basis]).T
    c, res, *_ = np.linalg.lstsq(B, X.ravel(), rcond=None)
    assert np.linalg.norm(B @ c - X.ravel()) < 1e-7, "X not in span"
    return c


def ad_matrix(basis, g):
    gi = np.linalg.inv(g)
    return np.array([coords(basis, g @ b @ gi) for b in basis]).T


def analyse(name, n, sigma_grp, lie_constraints, mu, expect, center_test=None):
    """mu: function z -> matrix. expect: dict of expected booleans."""
    print(f"[{name}]")
    basis = real_basis_of_lie(n, lie_constraints)
    cmu = lambda z: sigma_grp(mu(np.conj(z)))
    # minuscule: eigenvalues of Ad mu(2) on Lie G^ad_C in {1/2, 1, 2}
    ev = np.linalg.eigvals(ad_matrix(basis, mu(2.0 + 0j)))
    minuscule = all(min(abs(e - t) for t in (0.5, 1.0, 2.0)) < 1e-7 for e in ev)
    # basic: mu(z) cmu(z) central (commutes with Lie algebra)
    z = complex(rng.normal(), rng.normal())
    prod = mu(z) @ cmu(z)
    basic = all(np.linalg.norm(prod @ b - b @ prod) < 1e-7 for b in basis)
    # compactifying
    J = mu(-1.0 + 0j)
    theta = lambda X: J @ X @ np.linalg.inv(J)
    preserves = all(max(np.abs(c(theta(b))).max() for c in lie_constraints) < 1e-7 for b in basis)
    M = np.array([[np.trace(bi @ theta(bj)).real for bj in basis] for bi in basis])
    sym = np.allclose(M, M.T, atol=1e-8)
    eigs = np.linalg.eigvalsh((M + M.T) / 2)
    compactifying = basic and preserves and sym and eigs.max() < -1e-9
    print(f"   dim Lie G^ad(R) = {len(basis)}; minuscule={minuscule} basic={basic} "
          f"compactifying={compactifying} (trace-form eigenvalues in [{eigs.min():.3g},{eigs.max():.3g}])")
    for key, val in (("minuscule", minuscule), ("basic", basic), ("compactifying", compactifying)):
        if key in expect:
            check(f"{name}: {key} == {expect[key]}", val == expect[key])
    if basic:
        # lambda-hat cocycle condition J . cJ = (mu c-mu)(-1)
        check(f"{name}: lambda-hat cocycle J cJ = nu(-1)",
              np.linalg.norm(J @ sigma_grp(J) - mu(-1 + 0j) @ cmu(-1 + 0j)) < 1e-8)
        # mu and c-mu commute
        w = complex(rng.normal(), rng.normal())
        check(f"{name}: mu and c-mu commute", np.linalg.norm(mu(z) @ cmu(w) - cmu(w) @ mu(z)) < 1e-8)
        # h_mu(z) = mu(z) c-mu(conj z) is real (sigma-fixed): descent of (mu, c-mu) to S
        hz = mu(z) @ cmu(np.conj(z))
        check(f"{name}: h_mu(z) is sigma-real", np.linalg.norm(sigma_grp(hz) - hz) < 1e-8)
        # Deligne axiom (1): characters of Ad h_C(x,y) on Lie G^ad_C in {(1,-1),(0,0),(-1,1)}
        x, y = 2.0 + 0j, 3.0 + 0j
        hC = mu(x) @ cmu(y)   # h_C(x, y) = (mu(x), c-mu(y)) under S_C = G_m^2
        ev2 = np.linalg.eigvals(ad_matrix(basis, hC))
        allowed = (x / y, 1.0, y / x)
        ax1 = all(min(abs(e - t) for t in allowed) < 1e-7 for e in ev2)
        if "minuscule" in expect and expect["minuscule"]:
            check(f"{name}: Deligne axiom (1)", ax1)
        # ad h(i) = ad mu(-1): h(i) mu(-1)^{-1} central
        hi = mu(1j) @ cmu(-1j)
        d = hi @ np.linalg.inv(J)
        check(f"{name}: ad h(i) = ad mu(-1)", all(np.linalg.norm(d @ b - b @ d) < 1e-7 for b in basis))
    return dict(minuscule=minuscule, basic=basic, compactifying=compactifying)


def diagpow(P, exps):
    Pi = np.linalg.inv(P)
    return lambda z: P @ np.diag([z ** e for e in exps]) @ Pi


conj = np.conj
sl = lambda X: np.array([[np.trace(X)]])

# ---------------- GL2, modular curve
J2 = np.array([[0, 1], [-1, 0]], dtype=complex)
sig_split = lambda g: conj(g)
gl2_lie = [lambda X: X - conj(X), sl]            # sl2(R)
# elliptic mu = mu_h for h(a+ib) = [[a,b],[-b,a]]: x on the +i eigenspace of J2, 1 on the -i one
w, V = np.linalg.eig(J2)
order = np.argsort(-w.imag)            # +i first
P = V[:, order]
mu_ell = diagpow(P, [1, 0])
r = analyse("GL2 elliptic mu_h", 2, sig_split, gl2_lie, mu_ell,
            dict(minuscule=True, basic=True, compactifying=True))
# round trip h -> mu_h -> h_mu = h
for a, b in [(0.3, 1.2), (-2.0, 0.5)]:
    zz = complex(a, b)
    h_orig = np.array([[a, b], [-b, a]], dtype=complex)
    h_back = mu_ell(zz) @ sig_split(mu_ell(zz))   # h(z) = mu(z) . (c-mu)(conj z) = mu(z) sigma(mu(z))
    check("GL2: h_{mu_h} = h", np.linalg.norm(h_back - h_orig) < 1e-9)
analyse("GL2 split diag(z,1) [neg]", 2, sig_split, gl2_lie, diagpow(np.eye(2, dtype=complex), [1, 0]),
        dict(minuscule=True, basic=False, compactifying=False))
analyse("GL2 elliptic squared [neg]", 2, sig_split, gl2_lie, diagpow(P, [2, 0]),
        dict(minuscule=False, basic=True, compactifying=False))

# ---------------- GSp4 Siegel
J4 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(complex)
sp4_lie = [lambda X: X - conj(X), lambda X: X.T @ J4 + J4 @ X]
w4, V4 = np.linalg.eig(J4)
P4 = V4[:, np.argsort(-w4.imag)]
mu_siegel = diagpow(P4, [1, 1, 0, 0])
analyse("GSp4 Siegel mu_h", 4, sig_split, sp4_lie, mu_siegel,
        dict(minuscule=True, basic=True, compactifying=True))
# h(z) = a + b J4 is a symplectic similitude with factor |z|^2
zz = complex(0.7, -1.1)
hz = zz.real * np.eye(4) + zz.imag * J4
check("GSp4: h(z) in GSp4 with nu=|z|^2", np.linalg.norm(hz.T @ J4 @ hz - abs(zz) ** 2 * J4) < 1e-9)
check("GSp4: h_{mu_h}(z) = h(z)", np.linalg.norm(mu_siegel(zz) @ conj(mu_siegel(zz)) - hz) < 1e-9)

# ---------------- PU(2,1)
Hh = np.diag([1, 1, -1]).astype(complex)
sig_u = lambda g: Hh @ np.linalg.inv(g.conj().T) @ Hh
su21_lie = [lambda X: X.conj().T @ Hh + Hh @ X, sl]
analyse("PU(2,1) mu=diag(z,z,1)", 3, sig_u, su21_lie, diagpow(np.eye(3, dtype=complex), [1, 1, 0]),
        dict(minuscule=True, basic=True, compactifying=True))
analyse("PU(2,1) mu=diag(z,1,1) [neg]", 3, sig_u, su21_lie, diagpow(np.eye(3, dtype=complex), [1, 0, 0]),
        dict(minuscule=True, basic=True, compactifying=False))

# ---------------- quaternions H^x and the intro's cubic example G_i(R) = GL2(R) x H^x x H^x
Jq = J2
sig_q = lambda g: Jq @ conj(g) @ np.linalg.inv(Jq)
su2_lie = [lambda X: X - Jq @ conj(X) @ np.linalg.inv(Jq), sl]
rq = analyse("H^x trivial mu", 2, sig_q, su2_lie, diagpow(np.eye(2, dtype=complex), [0, 0]),
             dict(minuscule=True, basic=True, compactifying=True))
# G^ad(R) compact: any mu through a real maximal torus is basic (paper p.22 / Lemma 2.2), but a
# nontrivial one is not compactifying (the only Cartan involution of a compact group is the identity).
analyse("H^x mu=diag(z,1) through a real torus [neg: basic, not compactifying]", 2, sig_q, su2_lie,
        diagpow(np.eye(2, dtype=complex), [1, 0]), dict(basic=True, compactifying=False))
print("Cubic example: G_i(R) = GL2(R) x H^x x H^x with mu_i = (mu_ell, 1, 1) is minuscule, basic and "
      "compactifying componentwise:", r["compactifying"] and rq["compactifying"])
check("cubic example compactifying", r["compactifying"] and rq["compactifying"])


# =====================================================================================
# Lemma 2.2 (p.22) and the compact-adjoint case of "compactifying"  [card basic-compactifying-classes]
# =====================================================================================
print("== Lemma 2.2 / compact G^ad(R) section")
# (A) COUNTEREXAMPLE to the retracted claim "if G^ad(R) is compact, compactifying => central":
#     mu = diag(z, z^{-1}) on H^x: basic, compactifying (ad mu(-1) = 1 is the Cartan involution of the
#     compact form), NOT minuscule (adjoint weights +-2), NOT central.
mu_pm = diagpow(np.eye(2, dtype=complex), [1, -1])
r_pm = analyse("H^x mu=diag(z,z^-1) [basic, compactifying, not minuscule, non-central]", 2, sig_q, su2_lie,
               mu_pm, dict(minuscule=False, basic=True, compactifying=True))
check("H^x diag(z,z^-1) is non-central", np.linalg.norm(mu_pm(2.0) - mu_pm(2.0)[0, 0] * np.eye(2)) > 1e-6)
check("H^x diag(z,z^-1): ad mu(-1) = identity", np.allclose(mu_pm(-1.0 + 0j), -np.eye(2)))

def is_basic(n, sigma_grp, mu, basis):
    z = complex(rng.normal(), rng.normal())
    prod = mu(z) @ sigma_grp(mu(np.conj(z)))
    return max(np.linalg.norm(prod @ b - b @ prod) for b in basis)

def conj_mu(g, mu):
    gi = np.linalg.inv(g)
    return lambda z: g @ mu(z) @ gi

def in_GR(sigma_grp, h):
    return np.linalg.norm(sigma_grp(h) - h) < 1e-8

# (B) Lemma 2.2 uniqueness on H^x (sigma = quaternionic structure) and U(3) (sigma(g) = g^{-*}),
#     both with G^ad(R) compact.  Maximal R-tori are produced INDEPENDENTLY of the base torus, as
#     centralizers of random regular X in Lie G(R); for every assignment of the weights of C to the
#     eigenlines of X (i.e. every element of X_*(T) n C, Weyl group orbit included) we construct
#     mu' and look for h in G(R) with h mu h^{-1} = mu', built from an orthonormal eigenbasis.
B_su2 = real_basis_of_lie(2, su2_lie)
def unitary_from_eigvecs(V):
    Q, R = np.linalg.qr(V)
    return Q
for trial in range(20):
    # H^x: X in su(2) = {[[ia, b],[-conj b, -ia]]}
    a = rng.normal(); b = complex(rng.normal(), rng.normal())
    X = np.array([[1j * a, b], [-np.conj(b), -1j * a]])
    w_, V = np.linalg.eig(X)
    for perm in ([0, 1], [1, 0]):
        Vp = V[:, perm]
        mu_p = conj_mu(Vp, diagpow(np.eye(2, dtype=complex), [1, 0]))
        check("L2.2 H^x: mu through a random maximal R-torus is basic",
              is_basic(2, sig_q, mu_p, B_su2) < 1e-7)
        # h in H^x = {[[p, q],[-conj q, conj p]]}: first column = unit eigenvector v1 for weight 1
        v1 = Vp[:, 0] / np.linalg.norm(Vp[:, 0])
        h = np.array([[v1[0], -np.conj(v1[1])], [v1[1], np.conj(v1[0])]])
        check("L2.2 H^x: h in G(R)", in_GR(sig_q, h))
        check("L2.2 H^x: h mu h^-1 = mu' (unique G(R)-class)",
              np.linalg.norm(conj_mu(h, diagpow(np.eye(2, dtype=complex), [1, 0]))(2.0) - mu_p(2.0)) < 1e-8)
sig_U3 = lambda g: np.linalg.inv(g.conj().T)
su3_lie = [lambda X: X.conj().T + X, sl]
B_su3 = real_basis_of_lie(3, su3_lie)
import itertools as _it
for exps in ([1, 0, 0], [1, 1, 0], [1, 0, -1]):
    D = diagpow(np.eye(3, dtype=complex), exps)
    for trial in range(10):
        A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        X = A - A.conj().T                     # random element of u(3); centralizer = maximal R-torus
        w_, V = np.linalg.eig(X)
        for perm in set(_it.permutations(range(3))):
            Vp = V[:, list(perm)]
            mu_p = conj_mu(Vp, D)
            check(f"L2.2 U(3) {exps}: mu through random R-torus basic", is_basic(3, sig_U3, mu_p, B_su3) < 1e-7)
            u = unitary_from_eigvecs(Vp)       # eigenvectors of a normal matrix: QR keeps the lines
            check(f"L2.2 U(3) {exps}: u in G(R)", in_GR(sig_U3, u))
            check(f"L2.2 U(3) {exps}: u D u^-1 = mu' (unique G(R)-class)",
                  np.linalg.norm(conj_mu(u, D)(2.0) - mu_p(2.0)) < 1e-7)
    # (C) basic <=> through a maximal R-torus, along a path leaving the R-tori:
    #     g(s) = exp(s A), A Hermitian not commuting with D: mu_s = g(s) D g(s)^{-1} is basic only at s=0.
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); A = A + A.conj().T
    wA, VA = np.linalg.eigh(A)
    defects = []
    for s in np.linspace(-1, 1, 21):
        g = VA @ np.diag(np.exp(s * wA)) @ VA.conj().T
        defects.append((s, is_basic(3, sig_U3, conj_mu(g, D), B_su3)))
    check(f"basic only on R-tori along exp(sA) path {exps}",
          all((d < 1e-7) == (abs(s) < 1e-12) for s, d in defects))

# (D) proof step "basic => mu-bar(S^1) lies in G^ad(R)": sigma(mu(z)) mu(z)^{-1} central for |z| = 1.
for name, sg, basis, mu in (("H^x diag(z,z^-1)", sig_q, real_basis_of_lie(2, su2_lie), mu_pm),
                            ("U(3) diag(z,1,z^-1)", sig_U3, B_su3, diagpow(np.eye(3, dtype=complex), [1, 0, -1]))):
    for th in rng.uniform(0, 2 * np.pi, 5):
        zz = np.exp(1j * th)
        d = sg(mu(zz)) @ np.linalg.inv(mu(zz))
        check(f"{name}: mu(S^1) real mod centre", all(np.linalg.norm(d @ b - b @ d) < 1e-8 for b in basis))

# (E) corrected compact-case criterion: for G^ad(R) compact and mu basic,
#     compactifying  <=>  ad mu(-1) = 1  <=>  all weights of ad o mu even;  minuscule + compactifying => central.
n_even_noncentral = 0
for exps in _it.product(range(-2, 3), repeat=3):
    if exps[0] < exps[1] or exps[1] < exps[2]:
        continue
    D = diagpow(np.eye(3, dtype=complex), list(exps))
    print(f"   U(3) weights {exps}:", end=" ")
    res = analyse(f"U(3) diag{exps}", 3, sig_U3, su3_lie, D, {})
    diffs = [exps[i] - exps[j] for i in range(3) for j in range(3)]
    even = all(d % 2 == 0 for d in diffs)
    central = all(d == 0 for d in diffs)
    check(f"U(3) {exps}: basic (through the diagonal R-torus)", res["basic"])
    check(f"U(3) {exps}: compactifying <=> even adjoint weights", res["compactifying"] == even)
    if res["minuscule"] and res["compactifying"]:
        check(f"U(3) {exps}: minuscule + compactifying => central", central)
    if even and not central:
        n_even_noncentral += 1
check("compact case has non-central compactifying (non-minuscule) classes", n_even_noncentral > 0)
print(f"   non-central compactifying classes in U(3) with |weights|<=2: {n_even_noncentral}")

if fails:
    print("FAILED:", fails)
    sys.exit(1)
print("OK: all expected (non)properties confirmed; mu <-> h dictionary and lambda-hat cocycle condition hold.")
