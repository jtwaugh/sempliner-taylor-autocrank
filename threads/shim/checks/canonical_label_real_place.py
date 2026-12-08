"""Falsification check for the archimedean half of card canonical-model-descent (shim2 p.23-25, p.53).

Claim tested.  Let (G,Y) be a Deligne Shimura datum, mu in Y, C = [Y]_G, and psi_inf = lambda-hat_G(mu) =
(nu, J) = (mu c-mu, mu(-1)).  Put H = twist of G_R by psi_inf (real structure sigma_H = Ad J o sigma).  Then
 (R1) sigma_H is an involution and H^ad(R) is compact (Y compactifying);
 (R2) mu^{-1} is basic for sigma_H and {}^{sigma_H}mu = {}^{sigma}mu (so mu^{-1} lies in the Lemma 2.2 class
      Y(C)^{-1}_H, using card basic-compactifying-classes (a),(b));
 (R3) the twisted product lambda-hat_H(mu^{-1}) . lambda-hat_G(mu) is the TRIVIAL cocycle (nu-part and J-part
      both 1), so lambda-hat_G(Y - C) is trivial: label condition (1) holds for (phi,b) = (1,1), and the
      real condition res_{C/R} loc phi_{G,Y,tau} = lambda-hat_G(Y - tau[Y]_G) is met by phi = 1 when tau C = C;
 (R4) twisting H by lambda-hat_H(mu^{-1}) gives back sigma (so the label group ^1 G is G with its own real
      structure), and the canonical class (Y(C)^{-1}_H)^{-1} transported to G is G(R).mu = Y, i.e. Y(C)_G = Y:
      checked by verifying that mu is basic and compactifying for the recovered real structure.
Groups: GL2 (modular curve), GSp4 (Siegel), U(2,1) with mu = diag(z,z,1), H^x with mu trivial, and the
cubic example GL2 x H^x x H^x componentwise (via its factors).
Negative control (must be detected): for mu = diag(z,1,1) on U(2,1) (basic, minuscule, NOT compactifying),
H^ad(R) is not compact, so the hypothesis "Y compactifying" is genuinely used in (R1).
Not tested: the kappa half (see kappa_cubic), the global/adelic assembly of psi, Thm 4.3, canonicity.
"""
import sys
import numpy as np

rng = np.random.default_rng(1)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)


def real_basis(n, constraints):
    dim = 2 * n * n
    def v2m(v):
        return (v[:n * n] + 1j * v[n * n:]).reshape(n, n)
    cols = []
    for k in range(dim):
        e = np.zeros(dim); e[k] = 1
        X = v2m(e)
        cols.append(np.concatenate([np.concatenate([c(X).real.ravel(), c(X).imag.ravel()]) for c in constraints]))
    A = np.array(cols).T
    _, s, vt = np.linalg.svd(A)
    r = int((s > 1e-9).sum())
    return [v2m(v) for v in vt[r:]]


def fixed_lie(n, sig_lie, extra):
    """real Lie algebra {X : sig_lie(X) = X} intersected with extra (traceless) constraints."""
    return real_basis(n, [lambda X: sig_lie(X) - X] + extra)


def compact_adjoint(basis):
    if not basis:
        return True
    M = np.array([[np.trace(a @ b).real for b in basis] for a in basis])
    return np.linalg.eigvalsh((M + M.T) / 2).max() < -1e-9


def central(g, basis_c):
    return all(np.linalg.norm(g @ b - b @ g) < 1e-8 for b in basis_c)


def diagpow(P, exps):
    Pi = np.linalg.inv(P)
    return lambda z: P @ np.diag([complex(z) ** e for e in exps]) @ Pi


def run(name, n, sig, sig_lie_of, extra, mu, expect_compact=True):
    """sig: antiholomorphic involution on G(C) (group level); sig_lie_of(J): induced map on Lie for Ad J o sig."""
    print(f"[{name}]")
    # complex Lie algebra of G^der: basis for the centrality test
    basis_c = real_basis(n, extra) if extra else [np.eye(n)]
    cmu = lambda z: sig(mu(np.conj(z)))
    z = complex(rng.normal(), rng.normal())
    J = mu(-1.0)
    nu = lambda w: mu(w) @ cmu(w)
    check(f"{name}: mu basic", central(nu(z), basis_c))
    check(f"{name}: J cJ = nu(-1)", np.linalg.norm(J @ sig(J) - nu(-1.0)) < 1e-8)
    sigH = lambda g: J @ sig(g) @ np.linalg.inv(J)
    g0 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    check(f"{name}: (R1) sigma_H involution", np.linalg.norm(sigH(sigH(g0)) - g0) < 1e-6 * np.linalg.norm(g0))
    LH = fixed_lie(n, sig_lie_of(J), extra)
    cpt = compact_adjoint(LH)
    print(f"   dim Lie H^der(R) = {len(LH)}, H^ad(R) compact = {cpt}")
    check(f"{name}: (R1) H^ad(R) compact == {expect_compact}", cpt == expect_compact)
    if not expect_compact:
        return
    minv = lambda w: np.linalg.inv(mu(w))
    cH_minv = lambda w: sigH(minv(np.conj(w)))
    check(f"{name}: (R2) mu^-1 basic for sigma_H", central(minv(z) @ cH_minv(z), basis_c))
    check(f"{name}: (R2) cH mu = c mu", np.linalg.norm(sigH(mu(np.conj(z))) - cmu(z)) < 1e-8)
    # (R3) twisted product of cocycles on W_{C/R}: nu-part and J-part
    for w in (z, complex(rng.normal(), rng.normal())):
        nu_prod = (minv(w) @ cH_minv(w)) @ nu(w)
        check(f"{name}: (R3) nu-part of product trivial", np.linalg.norm(nu_prod - np.eye(n)) < 1e-8)
    JH = minv(-1.0)
    check(f"{name}: (R3) J-part of product trivial", np.linalg.norm(JH @ J - np.eye(n)) < 1e-10)
    # (R4) twisting H back by (mu^{-1} cH mu^{-1}, mu(-1)^{-1}) recovers sigma
    sig_back = lambda g: JH @ sigH(g) @ np.linalg.inv(JH)
    check(f"{name}: (R4) twist back = sigma", np.linalg.norm(sig_back(g0) - sig(g0)) < 1e-8 * np.linalg.norm(g0))
    # canonical class (mu^{-1})^{-1} = mu is basic and compactifying for the recovered real structure.
    # Since sig_back == sig (checked just above), "compactifying for sig_back" is computed with sig_lie_of,
    # which is built from sig; this re-confirms (R1) from the G side.
    J2 = mu(-1.0)
    LG = fixed_lie(n, sig_lie_of(J2), extra)
    check(f"{name}: (R4) mu compactifying for recovered G (Y(C)_G = Y)", compact_adjoint(LG))


conj = np.conj
sl = lambda X: np.array([[np.trace(X)]])

# GL2, sigma = complex conjugation
J2m = np.array([[0, 1], [-1, 0]], dtype=complex)
w, V = np.linalg.eig(J2m)
P = V[:, np.argsort(-w.imag)]
sig_gl = lambda g: conj(g)
lie_gl = lambda J: (lambda X: J @ conj(X) @ np.linalg.inv(J))
run("GL2 modular curve", 2, sig_gl, lie_gl, [sl], diagpow(P, [1, 0]))

# GSp4 Siegel
J4 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(complex)
w4, V4 = np.linalg.eig(J4)
P4 = V4[:, np.argsort(-w4.imag)]
sp4 = lambda X: X.T @ J4 + J4 @ X
run("GSp4 Siegel", 4, sig_gl, lie_gl, [sp4], diagpow(P4, [1, 1, 0, 0]))

# U(2,1): sigma(g) = Hh g^{-*} Hh ; on Lie: X -> -Hh X^* Hh
Hh = np.diag([1, 1, -1]).astype(complex)
sig_u = lambda g: Hh @ np.linalg.inv(g.conj().T) @ Hh
lie_u = lambda J: (lambda X: J @ (-Hh @ X.conj().T @ Hh) @ np.linalg.inv(J))
run("U(2,1) mu=diag(z,z,1)", 3, sig_u, lie_u, [sl], diagpow(np.eye(3, dtype=complex), [1, 1, 0]))
run("U(2,1) mu=diag(z,1,1) [neg: not compactifying]", 3, sig_u, lie_u, [sl],
    diagpow(np.eye(3, dtype=complex), [1, 0, 0]), expect_compact=False)

# H^x (compact form) with trivial mu (the quaternion factors of the intro's cubic example)
sig_q = lambda g: J2m @ conj(g) @ np.linalg.inv(J2m)
lie_q = lambda J: (lambda X: J @ J2m @ conj(X) @ np.linalg.inv(J2m) @ np.linalg.inv(J))
run("H^x trivial mu", 2, sig_q, lie_q, [sl], diagpow(np.eye(2, dtype=complex), [0, 0]))

if fails:
    print("FAILED:", sorted(set(fails)))
    sys.exit(1)
print("OK: lambda-hat_G(Y - [Y]_G) is trivial, the (1,1) label group is G, and Y(C)_G = Y in all cases; "
      "non-compactifying control detected.")
