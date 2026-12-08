"""Converse direction for card mu-h-equivalence (shim2 p.31-32): start from a REAL h: S -> G_R given
directly as a formula in (a,b) = (Re z, Im z) (NOT built from a cocharacter) and verify
  (a) h_C(x,y) := h evaluated at a=(x+y)/2, b=(x-y)/(2i)   (S(R) in C^x -> (z, zbar) in G_m^2)
      is a homomorphism G_m^2 -> G_C and commutes with the real structure
      h_C(conj y, conj x) = sigma(h_C(x,y))      [real structure (x,y) -> (conj y, conj x) on S_C];
  (b) second component of h_C = c-conjugate of first:  h_C(1,y) = sigma(mu_h(conj y)), mu_h = h_C(.,1);
  (c) Deligne axiom (1) on characters of ad o h_C, hence w_h(t) = h_C(t,t) = mu_h(t) c-mu_h(t) central
      (basic), minuscule mu_h;  ad h(i) = ad mu_h(-1);
  (d) round trip h_{mu_h}(z) = mu_h(z) c-mu_h(zbar) = mu_h(z) sigma(mu_h(z)) = h(z)  for random complex z (descent of
      (mu_h, c-mu_h) recovers h).
Groups: GL2 (modular curve), GSp4 (Siegel), U(2,1) (sigma(g) = H g^{-*} H on GL3).
Negative controls: (N1) h_C(x,y)=diag(x,y) on split GL2 is NOT real (identification fails);
(N2) real h(z)=diag(z zbar,1) on GL2: identification holds but w_h non-central, axiom (1) fails,
mu_h not basic; (N3) a wrong 'c-mu' (mu(z) instead of sigma(mu(zbar))) fails the round trip.
"""
import sys
import numpy as np

rng = np.random.default_rng(1)
fails = []
def check(name, cond):
    print(("  ok:   " if cond else "  FAIL: ") + name)
    if not cond:
        fails.append(name)

conj = np.conj
def rc(): return complex(rng.normal(), rng.normal())

def real_basis_of_lie(n, constraints):
    dim = 2 * n * n
    v2m = lambda v: (v[:n * n] + 1j * v[n * n:]).reshape(n, n)
    cols = []
    for k in range(dim):
        e = np.zeros(dim); e[k] = 1
        X = v2m(e)
        cols.append(np.concatenate([np.concatenate([c(X).real.ravel(), c(X).imag.ravel()]) for c in constraints]))
    u, s, vt = np.linalg.svd(np.array(cols).T)
    rank = int((s > 1e-9).sum())
    return [v2m(v) for v in vt[rank:]]

def ad_matrix(basis, g):
    gi = np.linalg.inv(g)
    B = np.array([b.ravel() for b in basis]).T
    cols = []
    for b in basis:
        c, *_ = np.linalg.lstsq(B, (g @ b @ gi).ravel(), rcond=None)
        assert np.linalg.norm(B @ c - (g @ b @ gi).ravel()) < 1e-7
        cols.append(c)
    return np.array(cols).T

def central(M, basis): return all(np.linalg.norm(M @ b - b @ M) < 1e-7 for b in basis)

def analyse(name, n, sigma, lie, h_ab, expect_axiom1=True, expect_real=True):
    """h_ab(a,b): matrix, polynomial/rational in a,b (valid for complex a,b)."""
    print(f"[{name}]")
    basis = real_basis_of_lie(n, lie)
    hC = lambda x, y: h_ab((x + y) / 2, (x - y) / 2j)
    # h on S(R)=C^x : z = a+ib <-> (x,y)=(z,zbar); check agreement and that h(z) is a real point
    z = rc()
    check(f"{name}: h_C(z,zbar) = h(a,b)", np.linalg.norm(hC(z, conj(z)) - h_ab(z.real, z.imag)) < 1e-9)
    check(f"{name}: h(z) in G(R)", np.linalg.norm(sigma(h_ab(z.real, z.imag)) - h_ab(z.real, z.imag)) < 1e-8)
    # homomorphism on G_m^2
    x1, y1, x2, y2 = rc(), rc(), rc(), rc()
    check(f"{name}: h_C is a homomorphism G_m^2 -> G_C",
          np.linalg.norm(hC(x1 * x2, y1 * y2) - hC(x1, y1) @ hC(x2, y2)) < 1e-8)
    # (a) real structure
    x, y = rc(), rc()
    real_ok = np.linalg.norm(hC(conj(y), conj(x)) - sigma(hC(x, y))) < 1e-8
    check(f"{name}: real structure h_C(conj y, conj x) = sigma(h_C(x,y))", real_ok == expect_real)
    mu = lambda t: hC(t, 1.0 + 0j)
    mu2 = lambda t: hC(1.0 + 0j, t)
    cmu = lambda t: sigma(mu(conj(t)))
    # (b) identification
    t = rc()
    check(f"{name}: second component = c-conjugate of first, h_C(1,y) = c-mu_h(y)",
          np.linalg.norm(mu2(t) - cmu(t)) < 1e-8)
    check(f"{name}: h_C(x,y) = mu_h(x) c-mu_h(y)", np.linalg.norm(hC(x, y) - mu(x) @ cmu(y)) < 1e-8)
    # (c) axiom (1), weights, basic
    ev = np.linalg.eigvals(ad_matrix(basis, hC(2.0 + 0j, 3.0 + 0j)))
    allowed = (2 / 3, 1.0, 3 / 2)
    ax1 = all(min(abs(e - a) for a in allowed) < 1e-7 for e in ev)
    check(f"{name}: Deligne axiom (1) == {expect_axiom1}", ax1 == expect_axiom1)
    wh = hC(t, t)
    check(f"{name}: w_h = mu_h c-mu_h central <=> axiom (1)", central(wh, basis) == ax1)
    evm = np.linalg.eigvals(ad_matrix(basis, mu(2.0 + 0j)))
    mini = all(min(abs(e - a) for a in (0.5, 1.0, 2.0)) < 1e-7 for e in evm)
    check(f"{name}: axiom (1) => mu_h minuscule", mini or not ax1)
    if ax1:
        hi = hC(1j, -1j)
        d = hi @ np.linalg.inv(mu(-1.0 + 0j))
        check(f"{name}: ad h(i) = ad mu_h(-1)", central(d, basis))
    # (d) round trip: h_{mu_h}(z) = mu_h(z) c-mu_h(zbar) = h(z), z complex random
    for _ in range(3):
        z = rc()
        hmu = mu(z) @ cmu(conj(z))      # = mu(z) sigma(mu(z))
        check(f"{name}: h_(mu_h)(z) = h(z)", np.linalg.norm(hmu - h_ab(z.real, z.imag)) < 1e-8)
    return basis

# ---- GL2: h(a+ib) = [[a,b],[-b,a]]
analyse("GL2 h", 2, conj, [lambda X: X - conj(X), lambda X: np.array([[np.trace(X)]])],
        lambda a, b: np.array([[a, b], [-b, a]], dtype=complex))

# ---- GSp4: h(a+ib) = a + b J4
J4 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(complex)
analyse("GSp4 h", 4, conj, [lambda X: X - conj(X), lambda X: X.T @ J4 + J4 @ X],
        lambda a, b: a * np.eye(4, dtype=complex) + b * J4)

# ---- U(2,1): sigma(g) = H g^{-*} H on GL3(C); h(z) = diag(z/zbar, z/zbar, 1) (written in a,b)
H = np.diag([1, 1, -1]).astype(complex)
sig_u = lambda g: H @ np.linalg.inv(g.conj().T) @ H
def h_u(a, b):
    r = (a + 1j * b) ** 2 / (a * a + b * b)       # z/zbar as a rational function of (a,b)
    return np.diag([r, r, 1]).astype(complex)
# conjugated copy so that h is not diagonal (genuinely not built from a diagonal cocharacter)
# a real element g in U(2,1): exp of an element of u(2,1) = {X: X^* H + H X = 0}
A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
X = 0.2 * (A - H @ A.conj().T @ H)
g = np.eye(3, dtype=complex); term = np.eye(3, dtype=complex)
for k in range(1, 30):
    term = term @ X / k; g = g + term
assert np.linalg.norm(sig_u(g) - g) < 1e-9
su21_lie = [lambda X: X.conj().T @ H + H @ X, lambda X: np.array([[np.trace(X)]])]
analyse("U(2,1) h (conjugated by element of G(R))", 3, sig_u, su21_lie,
        lambda a, b: g @ h_u(a, b) @ np.linalg.inv(g))

# ---------------- negative controls
print("== negative controls")
sl2 = [lambda X: X - conj(X), lambda X: np.array([[np.trace(X)]])]
# N1: not a real morphism: h_C(x,y) = diag(x,y) (split torus); identification must be detected as failing
b2 = real_basis_of_lie(2, sl2)
hC = lambda x, y: np.diag([x, y]).astype(complex)
x, y = rc(), rc()
check("N1: diag(x,y) is NOT real: h_C(conj y, conj x) != sigma(h_C(x,y))",
      np.linalg.norm(hC(conj(y), conj(x)) - conj(hC(x, y))) > 1e-3)
check("N1: and h_C(1,y) != c-mu(y)", np.linalg.norm(hC(1, y) - conj(hC(conj(y), 1.0))) > 1e-3)
# N2: real h(z)=diag(z zbar, 1): identification OK, but axiom (1) fails and mu_h not basic
analyse("N2 GL2 h(z)=diag(|z|^2,1) [axiom (1) fails, mu_h not basic]", 2, conj, sl2,
        lambda a, b: np.diag([a * a + b * b, 1]).astype(complex), expect_axiom1=False)
# N3: wrong c-mu (omit the conjugate argument) breaks the round trip for the elliptic h
hell = lambda a, b: np.array([[a, b], [-b, a]], dtype=complex)
mu_e = lambda t: hell((t + 1) / 2, (t - 1) / 2j)
z = rc()
check("N3: with c-mu(zbar) := sigma(mu(zbar)) (wrong, extra conj) round trip FAILS",
      np.linalg.norm(mu_e(z) @ conj(mu_e(conj(z))) - hell(z.real, z.imag)) > 1e-3)

if fails:
    print("FAILED:", fails); sys.exit(1)
print("OK: h_C = (mu_h, c-mu_h), basicness, minusculeness and h_{mu_h} = h confirmed from real h; controls detected.")
