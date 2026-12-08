"""Checks for card shim/lambda-hat-real-cocycle (shim2 p.23-24, section 2.4).

Groups: GL2 (sigma = conj), PU(2,1) (sigma(g) = H g^{-*} H), H^x (quaternionic), and U(3).
For each basic mu we verify:
  (1) the full W_{C/R} cocycle relations for f(z) = (mu c-mu)(z), f(j) = mu(-1), where W = <C^x, j>,
      j^2 = -1, j z j^-1 = zbar, and j acts on G(C) by sigma:
        f(jz) = f(zbar j)  [i.e. J sigma(nu(z)) = nu(zbar) J],  f(j^2) = J sigma(J) = nu(-1),
      and nu(z) is central with sigma(nu(z)) = nu(zbar)  (nu in X_*(Z(G))(R)).
  (2) mu and c-mu commute (derived from c-mu(z) = mu(z)^{-1} nu(z)).
  (3) G(R)-invariance: for random g in G(R), the cocycle of g mu g^{-1} is (nu, g J g^{-1}), and
      g J g^{-1} = g J sigma(g)^{-1} (the paper's equivalence criterion J' = g J cg^{-1}).
  (4) NEGATIVE CONTROL for the Statement's clause "lambda-hat(Y-Y') is the class of the PLAIN product
      lambda-hat(mu) lambda-hat(mu')^{-1}": for GL2, mu elliptic, mu' = g mu g^{-1}, g = diag(2,1) in GL2(R),
      K = J J'^{-1} fails K sigma(K) = (nu nu'^{-1})(-1) = 1 (it equals diag(1/4,4)), so the plain
      product is not a cocycle, although mu, mu' are basic with the same central part.
  (5) the same check with a *twisted* product (paper p.24: inner form phi G, sigma_phi = Ad(J) sigma) is
      consistent: J' = g J sigma(g)^-1 with g real gives the coboundary relation in G(C).
Not tested: kappa(lambda-hat(mu)) = lambda_G(mu) (imported from the paper p.23; the Kottwitz map on
W_{C/R} is not implemented here).
"""
import sys
import numpy as np

rng = np.random.default_rng(1)
fails = []
def check(name, cond):
    if not cond:
        fails.append(name); print("  FAIL:", name)

def diagpow(P, exps):
    Pi = np.linalg.inv(P)
    return lambda z: P @ np.diag([z ** e for e in exps]) @ Pi

def expm(X, terms=40):
    out = np.eye(X.shape[0], dtype=complex); t = np.eye(X.shape[0], dtype=complex)
    for k in range(1, terms):
        t = t @ X / k; out = out + t
    return out

def is_scalar(M, tol=1e-8):
    return np.linalg.norm(M - M[0, 0] * np.eye(M.shape[0])) < tol

J2 = np.array([[0, 1], [-1, 0]], dtype=complex)
w, V = np.linalg.eig(J2)
P2 = V[:, np.argsort(-w.imag)]
Hh = np.diag([1, 1, -1]).astype(complex)

cases = {
    "GL2 elliptic": (lambda g: np.conj(g), diagpow(P2, [1, 0]), True),     # centre = scalars
    "PU(2,1)->U(2,1) diag(z,z,1)": (lambda g: Hh @ np.linalg.inv(g.conj().T) @ Hh,
                                    diagpow(np.eye(3, dtype=complex), [1, 1, 0]), True),
    "H^x diag(z,z^-1)": (lambda g: J2 @ np.conj(g) @ np.linalg.inv(J2),
                         diagpow(np.eye(2, dtype=complex), [1, -1]), True),
    "U(3) diag(z,1,z^-1)": (lambda g: np.linalg.inv(g.conj().T),
                            diagpow(np.eye(3, dtype=complex), [1, 0, -1]), True),
}

def real_group_elements(name, sig, n):
    """Random elements of G(R) = fixed points of sig, built from exp of real Lie algebra elements."""
    out = []
    for _ in range(4):
        # solve for X in M_n(C) with  sig-linearised constraint: use Cayley/exponential of derivative of sigma
        # Lie algebra: X with dsigma(X) = X, where dsigma(X) = d/dt sigma(1+tX) (computed numerically).
        eps = 1e-6
        def dsig(X): return (sig(np.eye(n) + eps * X) - np.eye(n)) / eps
        dim = 2 * n * n
        cols = []
        for k in range(dim):
            e = np.zeros(dim); e[k] = 1
            X = (e[:n*n] + 1j * e[n*n:]).reshape(n, n)
            d = dsig(X) - X
            cols.append(np.concatenate([d.real.ravel(), d.imag.ravel()]))
        A = np.array(cols).T
        u, s, vt = np.linalg.svd(A)
        null = vt[int((s > 1e-4).sum()):]
        v = sum(rng.normal() * x for x in null)
        X = (v[:n*n] + 1j * v[n*n:]).reshape(n, n) * 0.3
        out.append(expm(X))
    return out

for name, (sig, mu, _) in cases.items():
    print(f"[{name}]")
    n = mu(1.0 + 0j).shape[0]
    cmu = lambda z: sig(mu(np.conj(z)))
    nu = lambda z: mu(z) @ cmu(z)
    J = mu(-1.0 + 0j)
    for _ in range(5):
        z = complex(rng.normal(), rng.normal()); wv = complex(rng.normal(), rng.normal())
        check(f"{name}: mu, c-mu commute", np.linalg.norm(mu(z) @ cmu(wv) - cmu(wv) @ mu(z)) < 1e-8)
        check(f"{name}: nu(z) central (scalar)", is_scalar(nu(z)))
        check(f"{name}: sigma(nu(z)) = nu(zbar)", np.linalg.norm(sig(nu(z)) - nu(np.conj(z))) < 1e-8)
        check(f"{name}: c-mu(z) = mu(z)^-1 nu(z)", np.linalg.norm(cmu(z) - np.linalg.inv(mu(z)) @ nu(z)) < 1e-8)
        # f(j z) = f(zbar j):  J sigma(nu(z)) = nu(zbar) J
        check(f"{name}: cocycle f(jz)=f(zbar j)", np.linalg.norm(J @ sig(nu(z)) - nu(np.conj(z)) @ J) < 1e-8)
        # f is multiplicative on C^x
        check(f"{name}: nu homomorphism", np.linalg.norm(nu(z * wv) - nu(z) @ nu(wv)) < 1e-8)
    check(f"{name}: f(j^2) = J sigma(J) = nu(-1)", np.linalg.norm(J @ sig(J) - nu(-1.0 + 0j)) < 1e-8)
    # G(R)-invariance
    for g in real_group_elements(name, sig, n):
        check(f"{name}: g in G(R)", np.linalg.norm(sig(g) - g) < 1e-6)
        mup = lambda z, g=g: g @ mu(z) @ np.linalg.inv(g)
        cmup = lambda z, g=g: sig(mup(np.conj(z)))
        nup = lambda z: mup(z) @ cmup(z)
        Jp = mup(-1.0 + 0j)
        check(f"{name}: nu unchanged under G(R)-conjugation", np.linalg.norm(nup(2.5 + 1j) - nu(2.5 + 1j)) < 1e-6)
        check(f"{name}: J' = g J sigma(g)^-1 (coboundary)",
              np.linalg.norm(Jp - g @ J @ np.linalg.inv(sig(g))) < 1e-6)

# (4) negative control for the plain-product difference class (GL2)
print("[GL2: plain product of two basic cocycles is not a cocycle]")
sig = lambda g: np.conj(g)
mu = diagpow(P2, [1, 0])
g = np.diag([2.0, 1.0]).astype(complex)
mup = lambda z: g @ mu(z) @ np.linalg.inv(g)
nu = lambda z: mu(z) @ sig(mu(np.conj(z)))
nup = lambda z: mup(z) @ sig(mup(np.conj(z)))
check("GL2: common central part nu = nu'", np.linalg.norm(nu(3.0 + 0j) - nup(3.0 + 0j)) < 1e-8)
K = mu(-1.0 + 0j) @ np.linalg.inv(mup(-1.0 + 0j))
KcK = K @ sig(K)
print("   K sigma(K) =", np.round(KcK, 6).tolist())
check("GL2: K sigma(K) != 1 = (nu nu'^-1)(-1)  (plain product is NOT a cocycle)",
      np.linalg.norm(KcK - np.eye(2)) > 1e-3)

if fails:
    print("FAILED:", fails); sys.exit(1)
print("OK: lambda-hat is a W_{C/R}-cocycle, G(R)-invariant; the plain-product difference class is not a cocycle.")
