"""Checks for card shim/lambda-hat-real-cocycle (shim2 p.23-24, section 2.4; kott5 §5.3 p.47-48).

Groups (realised inside GL_n(C) with an explicit real structure sigma):
  GL2 elliptic (z,1)            sigma = conj                       nu(z) = z I    (non-trivial)
  GL4 elliptic (z,z,1,1)        sigma = conj                       nu(z) = z I    (non-trivial)
  GSp4 Siegel (z,z,1,1)         sigma = conj, mu(z) in GSp4(C)     nu(z) = z I    (non-trivial, multiplier z)
  H^x (z,1)                     sigma(g) = J2 conj(g) J2^-1        nu(z) = z I    (non-trivial)
  U(2,1) diag(z,z,1)            sigma(g) = H g^{-*} H              nu = 1
  H^x diag(z,1/z)               sigma(g) = J2 conj(g) J2^-1        nu = 1
  U(3) diag(z,1,1/z)            sigma(g) = g^{-*}                  nu = 1
For each basic mu we verify:
  (1) the full W_{C/R} cocycle relations for f(z) = (mu c-mu)(z), f(j) = mu(-1), where W = <C^x, j>,
      j^2 = -1, j z j^-1 = zbar, and j acts on G(C) by sigma:
        f(jz) = f(zbar j)  [i.e. J sigma(nu(z)) = nu(zbar) J],  f(j^2) = J sigma(J) = nu(-1),
      and nu(z) is central with sigma(nu(z)) = nu(zbar)  (nu in X_*(Z(G))(R)); for the first four groups we also
      assert that nu is non-trivial, and for GSp4 that mu(z) preserves the symplectic form up to the scalar z.
  (2) mu and c-mu commute (derived from c-mu(z) = mu(z)^{-1} nu(z)).
  (3) G(R)-invariance: for random g in G(R), the cocycle of g mu g^{-1} is (nu, g J g^{-1}), and
      g J g^{-1} = g J sigma(g)^{-1} (the paper's equivalence criterion J' = g J cg^{-1}).
  (4) NEGATIVE CONTROL (Remark in the Proof): for GL2, mu elliptic, mu' = g mu g^{-1}, g = diag(2,1) in GL2(R),
      K = J J'^{-1} fails K sigma(K) = 1 (it equals diag(1/4,4)), so the PLAIN product of two basic cocycles with
      the same central part is not a cocycle.
  (5) TWISTED product (Remark; shim2 p.24 uses products in an inner form): for phi = lambda-hat(mu) = (nu, J), the inner
      form phi G has real structure sigma_phi = Ad(J) o sigma.  For h in (phi G)(R) and mu1 = h mu^{-1} h^{-1}
      (basic for sigma_phi), K = mu1(-1) satisfies K sigma_phi(K) = nu^{-1}(-1), the twisted product (1, K J) is a
      cocycle for sigma, and it is the coboundary of h: K J = h sigma(h)^{-1}.  Tested on GL2, GL4, GSp4, H^x(z,1).
The kappa clause is tested separately in checks/lambda_hat_kappa_torus.py (torus level, with sign).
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

J4 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(complex)
w4, V4 = np.linalg.eig(J4)
P4 = V4[:, np.argsort(-w4.imag)]          # first two columns: eigenvalue +i
Omega = J4.real.copy()                      # standard symplectic form; J4 lies in Sp4(R)

cases = {
    "GL2 elliptic": (lambda g: np.conj(g), diagpow(P2, [1, 0]), True),     # centre = scalars
    "GL4 elliptic (z,z,1,1)": (lambda g: np.conj(g), diagpow(P4, [1, 1, 0, 0]), True),
    "GSp4 Siegel (z,z,1,1)": (lambda g: np.conj(g), diagpow(P4, [1, 1, 0, 0]), True),
    "H^x (z,1)": (lambda g: J2 @ np.conj(g) @ np.linalg.inv(J2),
                  diagpow(np.eye(2, dtype=complex), [1, 0]), True),
    "PU(2,1)->U(2,1) diag(z,z,1)": (lambda g: Hh @ np.linalg.inv(g.conj().T) @ Hh,
                                    diagpow(np.eye(3, dtype=complex), [1, 1, 0]), False),
    "H^x diag(z,z^-1)": (lambda g: J2 @ np.conj(g) @ np.linalg.inv(J2),
                         diagpow(np.eye(2, dtype=complex), [1, -1]), False),
    "U(3) diag(z,1,z^-1)": (lambda g: np.linalg.inv(g.conj().T),
                            diagpow(np.eye(3, dtype=complex), [1, 0, -1]), False),
}

def real_group_elements(name, sig, n):
    """Random elements of G(R) = fixed points of sig, built from exp of real Lie algebra elements."""
    out = []
    for _ in range(4):
        # solve for X in M_n(C) with  sig-linearised constraint: use Cayley/exponential of derivative of sigma
        # Lie algebra: X with dsigma(X) = X, where dsigma(X) = d/dt sigma(1+tX) (computed numerically).
        eps = 1e-6
        def dsig(X): return (sig(np.eye(n) + eps * X) - sig(np.eye(n) - eps * X)) / (2 * eps)  # central difference, O(eps^2)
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

def gsp4_real_elements(k=4):
    """exp of X = Omega^{-1} S + t I (S real symmetric): elements of GSp4(R)."""
    out = []
    for _ in range(k):
        S = rng.normal(size=(4, 4)); S = (S + S.T) * 0.15
        X = np.linalg.inv(Omega) @ S + rng.normal() * 0.3 * np.eye(4)
        out.append(expm(X.astype(complex)))
    return out

for name, (sig, mu, nontriv_nu) in cases.items():
    print(f"[{name}]")
    n = mu(1.0 + 0j).shape[0]
    if nontriv_nu:
        check(f"{name}: nu non-trivial", np.linalg.norm(mu(2.0 + 0j) @ sig(mu(2.0 + 0j)) - np.eye(n)) > 1e-3)
    if name.startswith("GSp4"):
        for z in (2.0 + 1j, -0.5 + 3j):
            M = mu(z)
            check(f"{name}: mu(z)^T Omega mu(z) = z Omega", np.linalg.norm(M.T @ Omega @ M - z * Omega) < 1e-8)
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
    reals = gsp4_real_elements() if name.startswith("GSp4") else real_group_elements(name, sig, n)
    for g in reals:
        check(f"{name}: g in G(R)", np.linalg.norm(sig(g) - g) < 1e-6)
        if name.startswith("GSp4"):
            check(f"{name}: g in GSp4", np.linalg.norm(g.T @ Omega @ g - (g.T @ Omega @ g)[0, 2] / Omega[0, 2] * Omega) < 1e-6)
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

# (5) twisted product in the inner form (shim2 p.24 style), non-trivial nu groups
print("[twisted product in the inner form phi G]")
for name in ["GL2 elliptic", "GL4 elliptic (z,z,1,1)", "GSp4 Siegel (z,z,1,1)", "H^x (z,1)"]:
    sig, mu, _ = cases[name]
    n = mu(1.0 + 0j).shape[0]
    J = mu(-1.0 + 0j)
    nu = lambda z, mu=mu, sig=sig: mu(z) @ sig(mu(np.conj(z)))
    sig_phi = lambda g, J=J, sig=sig: J @ sig(g) @ np.linalg.inv(J)
    A = np.eye(n) + 0.3 * rng.normal(size=(n, n))
    check(f"{name}: sigma_phi is an involution", np.linalg.norm(sig_phi(sig_phi(A)) - A) < 1e-8)
    # (for GSp4 the h below are real points of the inner form of the ambient GL4; the identity tested is the same)
    for h in real_group_elements(name + " phi", sig_phi, n)[:3]:
        check(f"{name}: h in (phi G)(R)", np.linalg.norm(sig_phi(h) - h) < 1e-6)
        mu1 = lambda z, h=h, mu=mu: h @ np.linalg.inv(mu(z)) @ np.linalg.inv(h)
        nu1 = lambda z, mu1=mu1, sig_phi=sig_phi: mu1(z) @ sig_phi(mu1(np.conj(z)))
        check(f"{name}: mu1 basic for sigma_phi with nu1 = nu^-1",
              np.linalg.norm(nu1(1.7 + 0.4j) @ nu(1.7 + 0.4j) - np.eye(n)) < 1e-6)
        K = mu1(-1.0 + 0j)
        check(f"{name}: K sigma_phi(K) = nu^-1(-1)",
              np.linalg.norm(K @ sig_phi(K) - np.linalg.inv(nu(-1.0 + 0j))) < 1e-6)
        KJ = K @ J
        check(f"{name}: twisted product KJ is a sigma-cocycle with trivial nu: KJ sigma(KJ) = 1",
              np.linalg.norm(KJ @ sig(KJ) - np.eye(n)) < 1e-6)
        check(f"{name}: KJ = h sigma(h)^-1 (difference class of Y with itself is trivial)",
              np.linalg.norm(KJ - h @ np.linalg.inv(sig(h))) < 1e-6)

if fails:
    print("FAILED:", fails); sys.exit(1)
print("OK: lambda-hat is a W_{C/R}-cocycle (non-trivial nu on GL2, GL4, GSp4, H^x), G(R)-invariant; plain product is not a cocycle; twisted product is.")
