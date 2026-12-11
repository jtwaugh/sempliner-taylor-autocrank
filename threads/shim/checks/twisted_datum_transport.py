"""Falsification check for shim/twisted-shimura-datum, Steps 0, 4 and 6 (transport + reflex field).

Complements checks/twisted_datum_real_forms.py (which tests the purely real Steps 1-3, 5).
Here we test the parts the round-2 referee flagged as untested:

(A) Step 4, g-transport.  For a NON-real, non-unitary random g in G(C) put J_inf = g J_1 c_G(g)^{-1}
    (J_1 = mu'(-1) mu(-1)), i.e. phi_inf = ^g(psi phi_0).  Recompute from scratch (no formula reuse):
    c_inf = Ad(J_inf) o c_G is an involution, conj_g intertwines c_1 and c_inf, and conj_g mu' is basic,
    compactifying and in C for c_inf.   (U(2,1), tau nontrivial on K.)
    Negative: transporting by conj_{g'} with g' unrelated to the cohomology (g' != g) breaks it.

(B) Step 0/4, an honest global inner form and kappa_rho.  G = GL_2/Q, ^phi G = D^x with
    D = (a,b)_Q, a < 0, split by E = Q(sqrt a).  iota_phi^{-1} : D (x) E -> M_2(E) is the explicit
    splitting s(i) = diag(sqrt a, -sqrt a), s(j) = [[0,b],[1,0]].  The adjoint Galois cocycle is
    READ OFF numerically from sigma iota(x) = iota(ad A (sigma x)) (not entered by hand), and then:
      * c' o kappa_rho = kappa_rho o Ad(rho A) o c_G on C-points, for both embeddings rho, rho-bar
        (c' = coefficientwise complex conjugation on D (x)_Q C, computed in the basis 1,i,j,k) -- SANITY only,
        A is solved from it; the non-circular test is that the solved A equals the hand-predicted s(j);
      * rho-independence / sigma_* kappa_rho: SANITY only (automatic by Skolem-Noether / same identity);
      * the real form c_inf = Ad(rho A) o c_G (exact (T), h = 1) is compact mod centre iff a<0 and b<0
        (Hilbert symbol (a,b)_R = -1), checked against the Killing form for several (a,b);
      * for indefinite D: a compactifying cocharacter mu'' for c_inf goes under kappa_rho to a
        cocharacter of (D (x) C)^x that is compactifying for the HONEST real structure c' of D (x) R
        (Killing-form test on Lie D^x computed in the quaternion basis).
(C) Why (T) must hold at G(C)-level, not only up to G^ad-cohomology (referee round-2 counterexample):
    G = U(1,1), tau = 1, phi = 1, mu = diag(z,1).  The exact transport (h = 1) returns Y.
    h = Ad(w), w = antidiag(1,1), is a REAL point of G^ad (it commutes with c_G) and therefore also
    intertwines the real structures, but it does not lift to U(1,1)(R) and it moves Y to the other
    U(1,1)(R)-class (the weight-1 line of mu becomes negative for the hermitian form).  An h in the
    image of U(1,1)(R) keeps Y.  So an adjoint-level (T) does not determine the real class.
(E) Steps 0'+4 end to end: G=U(1,1), tau=1, phi=1, mu=diag(z,1); for both admissible mu'
    (diag(z,1), diag(1,z)) solve phi_inf = ^g(psi phi_0) and check conj_g(mu') lies in Y (not Ybar);
    negative: dropping g returns Ybar.
(D) Step 6, reflex field.  Cubic F = Q(alpha), alpha^3 - 4 alpha + 1 (disc 229, not a square, so the
    Galois group is S_3 and F is not Galois): G = Res_{F/Q} D^x with D split at exactly one real place.
    Geometric class [Y] <-> the split embedding; Aut(C) acts through S_3 on the 3 embeddings.
    Checks: Stab(tau_* C) = tau Stab(C) tau^{-1} for all tau in S_3; the reflex field (fixed field of
    the stabiliser) is iota_{tau(1)}(F) = tau(iota_1(F)); and it is NOT iota_1(F) when tau moves 1,
    so E(^phi G, ^{tau,phi} Y) = tau(E(G,Y)) is not the naive "same field".
"""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(7)
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def inv(x):
    return np.linalg.inv(x)


def is_central(g, tol=1e-8):
    return np.allclose(g, g[0, 0] * np.eye(g.shape[0]), atol=tol)


def lie_real_basis(c_lie, n):
    """Real basis of {X in gl_n(C): c(X) = X}."""
    basis = []
    for a in range(n):
        for b in range(n):
            for u in (1.0, 1j):
                E = np.zeros((n, n), complex)
                E[a, b] = u
                basis.append(E)

    def vec(X):
        return np.concatenate([X.real.ravel(), X.imag.ravel()])
    M = np.array([vec(c_lie(E)) - vec(E) for E in basis]).T
    _, sv, vt = np.linalg.svd(M)
    null = vt[np.sum(sv > 1e-9):].T
    return [sum(t[k] * basis[k] for k in range(len(basis))) for t in null.T]


def noncompact_dim(c_lie, n):
    V = lie_real_basis(c_lie, n)
    K = np.array([[2 * n * np.trace(X @ Y) - 2 * np.trace(X) * np.trace(Y) for Y in V] for X in V])
    K = (K.real + K.real.T) / 2
    ev = np.linalg.eigvalsh(K)
    return int(np.sum(ev > 1e-7 * max(1.0, np.abs(ev).max())))


def cochar(P, a):
    Pi = inv(P)
    return lambda z: P @ np.diag(np.asarray(z, complex) ** np.array(a)) @ Pi


def basic(c_grp, mu):
    return all(is_central(mu(z) @ c_grp(mu(np.conj(z)))) for z in (0.7 + 1.3j, -2.1 + 0.4j))


def compactifying(c_grp, c_lie, mu, n):
    if not basic(c_grp, mu):
        return False
    J = mu(-1)
    return noncompact_dim(lambda X: J @ c_lie(X) @ inv(J), n) == 0


def involution(c_grp, n):
    X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.allclose(c_grp(c_grp(X)), X, atol=1e-8)


def weights(mu, t=2.0):
    ev = np.linalg.eigvals(mu(t))
    e = np.log(ev.astype(complex)).real / np.log(t)
    assert np.allclose(e, np.round(e), atol=1e-6)
    return sorted(int(round(x)) for x in e)


# ======================= (A) g-transport in U(2,1) =======================
print("--- (A) Step 4 g-transport, U(2,1)")
I21 = np.diag([1, 1, -1]).astype(complex)
cG = lambda g: I21 @ inv(g.conj().T) @ I21
cG_lie = lambda X: -I21 @ X.conj().T @ I21
mu = cochar(np.eye(3, dtype=complex), [0, 0, 1])
cH = lambda g: mu(-1) @ cG(g) @ inv(mu(-1))
cH_lie = lambda X: mu(-1) @ cG_lie(X) @ inv(mu(-1))
# random c_H-stable maximal torus: eigenbasis of a random element of Lie H(R) = u(3)
A_ = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
Xr = A_ + cH_lie(A_)
_, P = np.linalg.eig(Xr)
mup = cochar(P, [-1, 0, 0])                     # in C = tau[Y] = class of diag(z^-1,1,1)
J1 = mup(-1) @ mu(-1)
g = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
Jinf = g @ J1 @ inv(cG(g))                      # phi_inf = ^g(psi phi_0)  (coboundary action, c_G(g) = j.g)
cinf = lambda x: Jinf @ cG(x) @ inv(Jinf)
cinf_lie = lambda X: Jinf @ cG_lie(X) @ inv(Jinf)
c1 = lambda x: J1 @ cG(x) @ inv(J1)
mup_g = cochar(g @ P, [-1, 0, 0])
check("(A) c_inf = Ad(g J_1 c_G(g)^-1) c_G is an involution", involution(cinf, 3))
x = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
check("(A) conj_g intertwines c_1 and c_inf", np.allclose(cinf(g @ x @ inv(g)), g @ c1(x) @ inv(g)))
check("(A) conj_g mu' basic for c_inf", basic(cinf, mup_g))
check("(A) conj_g mu' compactifying for c_inf", compactifying(cinf, cinf_lie, mup_g, 3))
check("(A) conj_g mu' still in C (weights -1,0,0)", weights(mup_g) == [-1, 0, 0])
check("(A) g is genuinely non-real (not in the fixed points of c_1)", not np.allclose(c1(g), g))
gp = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
check("NEG (A) conj_{g'} for an unrelated g' is not compactifying for c_inf",
      not compactifying(cinf, cinf_lie, cochar(gp @ P, [-1, 0, 0]), 3))

# ======================= (B) quaternion algebra, kappa_rho =======================
print("--- (B) explicit inner form D^x of GL_2, kappa_rho, exact (T)")
# quaternion basis 1,i,j,k as 4x4 left-regular matrices over the coefficient ring
def quat_mult(a, b, x, y):
    # (x0+x1 i+x2 j+x3 k)(y0+...) in (a,b), i^2=a, j^2=b, ij=k=-ji
    x0, x1, x2, x3 = x
    y0, y1, y2, y3 = y
    return np.array([
        x0*y0 + a*x1*y1 + b*x2*y2 - a*b*x3*y3,
        x0*y1 + x1*y0 - b*x2*y3 + b*x3*y2,
        x0*y2 + x2*y0 + a*x1*y3 - a*x3*y1,
        x0*y3 + x3*y0 + x1*y2 - x2*y1,
    ])


def run_quaternion(a, b, rho_sign):
    """rho: sqrt(a) -> rho_sign * i sqrt|a| in C.  Returns diagnostics."""
    sa = rho_sign * 1j * np.sqrt(-a)                 # rho(sqrt a)
    # splitting s: D (x) C -> M_2(C) (base change along rho of the E-rational splitting)
    S = [np.eye(2, dtype=complex), np.diag([sa, -sa]), np.array([[0, b], [1, 0]], complex)]
    S.append(S[1] @ S[2])
    def s(q):                                          # quaternion coords (complex) -> matrix
        return sum(q[t] * S[t] for t in range(4))
    Sinv_basis = np.array([St.ravel() for St in S]).T   # 4x4: coords -> vec(matrix)
    def s_inv(M):
        return np.linalg.solve(Sinv_basis, M.ravel())
    kappa = lambda M: s_inv(M)                         # kappa_rho = iota_phi (x)_rho C : GL2(C) -> (D(x)C)^x
    cprime = lambda q: np.conj(q)                      # complex conjugation on D (x)_Q C (coeffwise)
    # read off the adjoint cocycle: M -> s(c'(kappa(conj M))) must be inner: = A M A^-1
    def T(M):
        return s(cprime(kappa(np.conj(M))))
    # solve A M = T(M) A for basis matrices M (linear in A)
    rows = []
    for (p, q) in itertools.product(range(2), range(2)):
        M = np.zeros((2, 2), complex); M[p, q] = 1
        TM = T(M)
        L = np.zeros((4, 4), complex)
        for (u, v) in itertools.product(range(2), range(2)):
            Aeu = np.zeros((2, 2), complex); Aeu[u, v] = 1
            L[:, 2*u+v] = (Aeu @ M - TM @ Aeu).ravel()
        rows.append(L)
    _, sv, vt = np.linalg.svd(np.vstack(rows))
    A = vt[-1].conj().reshape(2, 2)
    ok_inner = sv[-1] < 1e-9 and abs(np.linalg.det(A)) > 1e-6
    # c' o kappa = kappa o Ad(A) o c_G on random C-points
    M = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    ok_descent = np.allclose(cprime(kappa(M)), kappa(A @ np.conj(M) @ inv(A)))
    cocycle_central = is_central(A @ np.conj(A))
    return dict(A=A, kappa=kappa, s=s, ok_inner=ok_inner, ok_descent=ok_descent,
                cocycle_central=cocycle_central, sa=sa)


for (a, b) in [(-1, 3), (-1, -1), (-3, 2), (-2, -5), (-7, 1)]:
    R = run_quaternion(a, b, +1)
    Rb = run_quaternion(a, b, -1)
    check(f"(B) (a,b)=({a},{b}): c' o kappa_rho o c_G^-1 is INNER (adjoint cocycle exists)", R["ok_inner"])
    check(f"(B) (a,b)=({a},{b}): [sanity, A solved from this identity] c' o kappa_rho = kappa_rho o Ad(rho A) o c_G", R["ok_descent"])
    check(f"(B) (a,b)=({a},{b}): A c(A) central (cocycle)", R["cocycle_central"])
    # NON-circular: predicted by hand from the E-rational splitting: sigma(s(i)) = -s(i), sigma(s(j)) = s(j),
    # and Ad(s(j)) negates s(i) and fixes s(j), so the adjoint cocycle is A = s(j)
    # up to a scalar; compare with the A solved numerically.
    Apred = np.array([[0, b], [1, 0]], complex)
    ratio = R["A"] @ inv(Apred)
    check(f"(B) (a,b)=({a},{b}): solved A agrees with the hand-predicted cocycle s(j) up to scalar",
          is_central(ratio))
    # independence of rho up to inner modification: kappa_{rho-bar} = kappa_rho o Ad(something)
    M = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    trans = lambda X: R["s"](Rb["kappa"](X))
    # solve trans(X) = B X B^-1
    rows = []
    for (p, q) in itertools.product(range(2), range(2)):
        X = np.zeros((2, 2), complex); X[p, q] = 1
        TX = trans(X)
        L = np.zeros((4, 4), complex)
        for (u, v) in itertools.product(range(2), range(2)):
            Bu = np.zeros((2, 2), complex); Bu[u, v] = 1
            L[:, 2*u+v] = (Bu @ X - TX @ Bu).ravel()
        rows.append(L)
    _, sv, vt = np.linalg.svd(np.vstack(rows))
    check(f"(B) (a,b)=({a},{b}): [sanity, automatic by Skolem-Noether] kappa_rho^-1 o kappa_rho-bar is inner",
          sv[-1] < 1e-9)
    # sigma_* kappa_rho = c o kappa_rho o c = kappa_rho o Ad(rho A)
    A = R["A"]
    lhs = np.conj(R["kappa"](np.conj(M)))
    rhs = R["kappa"](A @ M @ inv(A))
    check(f"(B) (a,b)=({a},{b}): [sanity, same identity] sigma_* kappa_rho = kappa_rho o Ad(rho A)",
          np.allclose(lhs, rhs))
    # real form c_inf = Ad(A) o c_G on GL2(C): compact mod centre iff (a,b)_R = -1 iff a<0,b<0
    cinf_lie = lambda X, A=A: A @ np.conj(X) @ inv(A)
    p = noncompact_dim(cinf_lie, 2)
    expect_compact = (a < 0 and b < 0)
    check(f"(B) (a,b)=({a},{b}): twisted real form compact-mod-centre={p == 0} matches Hilbert symbol "
          f"(expected {expect_compact})", (p == 0) == expect_compact)
    if not expect_compact:
        # a compactifying cocharacter for c_inf, pushed by kappa_rho, is compactifying for c' on D (x) R
        cinf = lambda x, A=A: A @ np.conj(x) @ inv(A)
        found = None
        for _ in range(200):
            Z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
            Xr = Z + cinf_lie(Z)
            _, P = np.linalg.eig(Xr)
            for wts in ([1, 0], [0, 1]):
                m = cochar(P, wts)
                if compactifying(cinf, cinf_lie, m, 2):
                    found = m
                    break
            if found is not None:
                break
        check(f"(B) (a,b)=({a},{b}): found a compactifying mu'' for c_inf", found is not None)
        if found is not None:
            # honest test on D (x) R: Lie D^x real = {q : conj(q) = q}; Ad(kappa(mu''(-1))) Cartan iff
            # Killing form B(X, Ad X) negative definite on the trace-zero real part
            u = R["kappa"](found(-1))
            ui = R["kappa"](inv(found(-1)))
            mulq = lambda x, y: quat_mult(a, b, x, y)
            basis = [np.eye(4)[t].astype(complex) for t in (1, 2, 3)]   # pure quaternions, real
            ad = lambda q: mulq(mulq(u, q), ui)
            # Killing form of sl_2 = 4 tr(XY), evaluated through the splitting s (any splitting gives the
            # same trace form); the real subspace and Ad are computed in the quaternion basis.
            Kmat = np.array([[4 * np.trace(R["s"](X) @ R["s"](ad(Y))) for Y in basis] for X in basis])
            Ks = (Kmat.real + Kmat.real.T) / 2
            check(f"(B) (a,b)=({a},{b}): Ad kappa(mu''(-1)) preserves the real form D(x)R",
                  all(np.allclose(np.conj(ad(Y)), ad(Y), atol=1e-8) for Y in basis))
            check(f"(B) (a,b)=({a},{b}): kappa(mu'') compactifying for HONEST D(x)R (B(X,Ad X) < 0)",
                  np.all(np.linalg.eigvalsh(Ks) < -1e-8))
            # negative: a non-compactifying cocharacter (through a split torus) fails the same test
            check(f"NEG (B) (a,b)=({a},{b}): random non-c_inf-stable cochar is not compactifying for c_inf",
                  not compactifying(cinf, cinf_lie, cochar(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)), [1, 0]), 2))

# ======================= (C) U(1,1): adjoint-level h moves the real class =======================
print("--- (C) U(1,1), tau = 1, phi = 1: why (T) is needed at G(C)-level")
I11 = np.diag([1, -1]).astype(complex)
cU = lambda g: I11 @ inv(g.conj().T) @ I11
cU_lie = lambda X: -I11 @ X.conj().T @ I11
muY = cochar(np.eye(2, dtype=complex), [1, 0])
check("(C) mu = diag(z,1) compactifying for U(1,1)", compactifying(cU, cU_lie, muY, 2))


def sign_invariant(m):
    """U(1,1)(R)-invariant of a compactifying cocharacter: sign of the hermitian form on its weight-1 line."""
    M = m(2.0)
    ev, V = np.linalg.eig(M)
    v = V[:, np.argmin(abs(ev - 2.0))]
    return np.sign((v.conj() @ I11 @ v).real)


w = np.array([[0, 1], [1, 0]], complex)
# w is a similitude with factor -1, so Ad(w) commutes with c_U: a real point of G^ad
x = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
check("(C) Ad(w) commutes with c_U (real point of the adjoint group)",
      np.allclose(w @ cU(x) @ inv(w), cU(w @ x @ inv(w))))
check("(C) Ad(w) not in the image of U(1,1)(R): (lambda w)^* I (lambda w) = -|lambda|^2 I != I", np.allclose(w.conj().T @ I11 @ w, -I11))
moved = cochar(inv(w), [1, 0])   # Ad(w)^{-1} o mu
check("(C) exact transport (h = 1) returns Y: invariant +1", sign_invariant(muY) == 1)
check("NEG (C) h = Ad(w) (adjoint-level (T) only) moves Y to the other U(1,1)(R)-class",
      compactifying(cU, cU_lie, moved, 2) and sign_invariant(moved) == -1)
# an h in the image of U(1,1)(R): random element of U(1,1)(R) = exp(Lie)
Z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
Xu = Z + cU_lie(Z)
ev, V = np.linalg.eig(Xu)
gR = V @ np.diag(np.exp(ev)) @ inv(V)
check("(C) sanity: random g in U(1,1)(R)", np.allclose(cU(gR), gR))
check("(C) h in image of U(1,1)(R) keeps the class Y", sign_invariant(cochar(inv(gR), [1, 0])) == 1)

# ======================= (E) Steps 0' + 4 end to end, U(1,1), tau = 1, phi = 1 =======================
print("--- (E) end-to-end: tau = 1, phi = 1 must return Y in its own real class")
# phi = 1 so phi_inf = (1, 1) and kappa_rho = id.  C = [Y] = class of diag(z,1).
# Two admissible mu' (both through the c_H-stable diagonal torus); for each, solve the coboundary
# phi_inf = ^g(psi phi_0) i.e. g J_1 c_U(g)^-1 = 1 and nu-parts equal, then form conj_g(class of mu').
cHU = lambda x: muY(-1) @ cU(x) @ inv(muY(-1))
for name, wts in (("mu'=diag(z,1)", [1, 0]), ("mu'=diag(1,z)", [0, 1])):
    mp = cochar(np.eye(2, dtype=complex), wts)
    nu0 = lambda z: muY(z) @ cU(muY(np.conj(z)))
    nupsi = lambda z, mp=mp: inv(mp(z) @ cHU(mp(np.conj(z))))
    check(f"(E) {name}: nu(psi phi_0) = nu(phi_inf) = 1",
          all(np.allclose(nupsi(z) @ nu0(z), np.eye(2)) for z in (0.3 + 1.1j, 2 - 0.5j)))
    J1 = mp(-1) @ muY(-1)
    # find g with g J1 c_U(g)^{-1} = 1 by search over a small candidate set plus random U(1,1)-twists
    cands = [np.eye(2, dtype=complex), w, 1j * w, np.diag([1, 1j]).astype(complex)]
    g = next((c for c in cands if np.allclose(c @ J1 @ inv(cU(c)), np.eye(2))), None)
    check(f"(E) {name}: found g with ^g(psi phi_0) = phi_inf = 1", g is not None)
    if g is not None:
        res = cochar(g, wts)                  # conj_g o mu'
        check(f"(E) {name}: transported class compactifying for U(1,1)", compactifying(cU, cU_lie, res, 2))
        check(f"(E) {name}: ^(1,1)Y = Y (same U(1,1)(R)-class, invariant +1)", sign_invariant(res) == 1)
        # negative: forgetting g (using mu' itself) gives Ybar for mu'=diag(1,z)
        if wts == [0, 1]:
            check("NEG (E) forgetting the coboundary g returns Ybar for mu'=diag(1,z)", sign_invariant(mp) == -1)

# ======================= (D) reflex field via S_3 =======================
print("--- (D) reflex field, non-Galois cubic")
disc = -4 * (-4) ** 3 - 27 * 1 ** 2
check("(D) disc(x^3-4x+1) = 229 is not a square (Galois group S_3, F not Galois)",
      disc == 229 and int(round(disc ** 0.5)) ** 2 != disc)
check("(D) three real embeddings", np.allclose(np.roots([1, 0, -4, 1]).imag, 0))
S3 = list(itertools.permutations(range(3)))
compose = lambda s, t: tuple(s[t[i]] for i in range(3))
inverse = lambda s: tuple(sorted(range(3), key=lambda i: s[i]))
stab = lambda i: {s for s in S3 if s[i] == i}
ok_conj, ok_field, ok_moves = True, True, True
for tau in S3:
    for i in range(3):
        # geometric class C_i = "split at embedding i"; sigma_* C_i = C_{sigma(i)}
        lhs = stab(tau[i])
        rhs = {compose(compose(tau, s), inverse(tau)) for s in stab(i)}
        ok_conj &= (lhs == rhs)
        # fixed field of stab(j) is Q(alpha_j) = iota_j(F): it is the unique index fixed by all of stab(j)
        fixed = [k for k in range(3) if all(s[k] == k for s in stab(tau[i]))]
        ok_field &= (fixed == [tau[i]])
        if tau[i] != i:
            ok_moves &= (stab(tau[i]) != stab(i))
check("(D) Stab(tau_* C) = tau Stab(C) tau^-1 for all tau, C", ok_conj)
check("(D) reflex field of tau_* C is iota_{tau(1)}(F) = tau(iota_1(F))", ok_field)
check("(D) when tau moves the split place the reflex field genuinely changes (non-Galois F)", ok_moves)

if fails:
    print("FAILED:", fails)
    sys.exit(1)
print("OK: g-transport, exact (T) descent identity with explicit D^x, rho-independence, U(1,1) obstruction, reflex fields.")
