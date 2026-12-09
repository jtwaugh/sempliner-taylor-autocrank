"""Falsification check for shim/twisted-shimura-datum (shim2 §2.4 p.24, §2.5 p.25).

Setting (all over R, inside a block-diagonal product of GL_n(C)'s):
  G_R  : real form of G_C given by an antiholomorphic involution c_G;
  mu   : compactifying, minuscule cocharacter of G (the class Y);
  C    : a G(C)-class of cocharacters (in the card C = tau[Y]_G);
  H    : twist of G_R by lambda-hat(mu) = (mu c-mu, mu(-1)):  c_H = Ad mu(-1) o c_G   (H^ad(R) compact);
  mu'  : element of C factoring through a c_H-stable maximal torus (= Y(C)^{-1}_H inverted);
  phi_inf = lambda-hat_H(mu'^{-1}) * lambda-hat_G(mu)  (twisted product), J = phi_inf(j) = mu'(-1) mu(-1);
  twisted real form  c_phi = Ad(J) o c_G.
The card's proof claims: c_phi is an involution, mu' is basic and compactifying for c_phi, minuscule,
and lies in C.  We test this numerically on
  (U)  U(2,1) with tau acting on X_* by inverse (tau nontrivial on K): C = class of diag(1,1,z^-1);
       mu' through the diagonal torus and through a RANDOM conjugate k T k^-1, k in H(R)=U(3);
  (Q)  the intro's cubic quaternionic example at infinity, G_R = GL2(R) x H^x x H^x, tau permuting the
       factors: C has the nontrivial weight in factor 2 (or 3);  expected twisted form H^x x GL2(R) x H^x;
  (G)  GL2(R), C = [Y] (tau fixing Q): the twisted form must be GL2(R) again.
Also: the Hodge-type characters of ad o h_{mu'} (Deligne axiom (1)) and ad h_{mu'}(i) = ad mu'(-1)
via the twisted real structure; signatures of the twisted real forms.
Negative controls (must FAIL some property):
  (N1) wrong order J = mu(-1) mu'(-1) with mu' through a random torus that does not commute with mu;
  (N2) mu'' in C through a torus that is c_G-stable but NOT c_H-stable (random GL conjugate);
  (N3) twisting by lambda-hat(mu) alone (forgetting psi) while declaring mu' in tau[Y]: mu' not
       compactifying in general (U(2,1) case);
  (N4) a non-minuscule element of C' = class of mu'^2: twisted datum not minuscule;
  (N5) part (b): an inner transport keeps the geometric class, the outer transpose-inverse moves it.
Weights / classes are recovered numerically from eigenvalues of mu(2) and of Ad mu(2) (not read off the
exponent lists); for U(2,1) and GL2, C = tau[Y] is computed with tau = complex conjugation
(tau_* mu = c-mu); for the quaternionic case tau permutes the factors of Res_{F/Q} and C is entered
by hand.  Not tested: the global objects (loc, theta, kappa) and the reflex-field computation.
"""
import sys
import numpy as np

rng = np.random.default_rng(1)
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# ---------- block-diagonal matrix utilities ----------
class Grp:
    """Product of GL_{n_b}(C) with a real structure c (antiholomorphic involution on group & Lie algebra)."""

    def __init__(self, sizes, c_grp, c_lie):
        self.sizes = sizes
        self.n = sum(sizes)
        self.c_grp = c_grp
        self.c_lie = c_lie

    def blocks(self, X):
        out, i = [], 0
        for s in self.sizes:
            out.append(X[i:i + s, i:i + s])
            i += s
        return out

    def is_central(self, g, tol=1e-8):
        ok, i = True, 0
        for s in self.sizes:
            b = g[i:i + s, i:i + s]
            ok &= np.allclose(b, b[0, 0] * np.eye(s), atol=tol)
            i += s
        off = g.copy()
        i = 0
        for s in self.sizes:
            off[i:i + s, i:i + s] = 0
            i += s
        return ok and np.allclose(off, 0, atol=tol)


def bd(*mats):
    n = sum(m.shape[0] for m in mats)
    out = np.zeros((n, n), complex)
    i = 0
    for m in mats:
        s = m.shape[0]
        out[i:i + s, i:i + s] = m
        i += s
    return out


def twist(Gr, J):
    """Real structure Ad(J) o c."""
    Ji = np.linalg.inv(J)
    return Grp(Gr.sizes, lambda g: J @ Gr.c_grp(g) @ Ji, lambda X: J @ Gr.c_lie(X) @ Ji)


def block_mask(sizes):
    n = sum(sizes)
    m = np.zeros((n, n), bool)
    i = 0
    for s in sizes:
        m[i:i + s, i:i + s] = True
        i += s
    return m


def real_form_basis(Gr):
    """Real basis of {X in Lie G_C : c(X) = X}."""
    mask = block_mask(Gr.sizes)
    idx = list(zip(*np.nonzero(mask)))
    basis = []
    for (a, b) in idx:
        for u in (1.0, 1j):
            E = np.zeros((Gr.n, Gr.n), complex)
            E[a, b] = u
            basis.append(E)

    def vec(X):
        v = np.array([X[a, b] for (a, b) in idx])
        return np.concatenate([v.real, v.imag])

    M = np.array([vec(Gr.c_lie(E)) - vec(E) for E in basis]).T  # columns: (s-1)(basis)
    # real coordinates of basis element k is e_k in R^{2N} ordered (re..., im...) -- rebuild consistently
    N = len(idx)
    coords = []
    for k in range(len(basis)):
        coords.append(vec(basis[k]))
    B = np.array(coords).T  # 2N x 2N, maps coefficient vector -> real coords
    # solve (s-1)(sum t_k basis_k) = 0 for real t
    u, sv, vt = np.linalg.svd(M)
    null = vt[np.sum(sv > 1e-9):].T
    return [sum(t[k] * basis[k] for k in range(len(basis))) for t in null.T]


def killing(Gr, X, Y):
    tot = 0
    for xb, yb in zip(Gr.blocks(X), Gr.blocks(Y)):
        s = xb.shape[0]
        tot += 2 * s * np.trace(xb @ yb) - 2 * np.trace(xb) * np.trace(yb)
    return tot


def noncompact_dim(Gr):
    V = real_form_basis(Gr)
    K = np.array([[killing(Gr, X, Y) for Y in V] for X in V])
    check_imag = np.allclose(K.imag, 0, atol=1e-7)
    K = (K.real + K.real.T) / 2
    ev = np.linalg.eigvalsh(K)
    scale = max(1.0, np.abs(ev).max())
    return int(np.sum(ev > 1e-7 * scale)), len(V), check_imag


def is_involution(Gr):
    ok = True
    for _ in range(3):
        X = rng.normal(size=(Gr.n, Gr.n)) + 1j * rng.normal(size=(Gr.n, Gr.n))
        X = X * block_mask(Gr.sizes)
        ok &= np.allclose(Gr.c_lie(Gr.c_lie(X)), X, atol=1e-8)
    return ok


class Cochar:
    """mu(z) = P diag(z^a) P^{-1}."""

    def __init__(self, P, a):
        self.P = P
        self.Pi = np.linalg.inv(P)
        self.a = np.array(a)

    def __call__(self, z):
        return self.P @ np.diag(np.asarray(z, complex) ** self.a) @ self.Pi

    def conj(self, g):
        return Cochar(g @ self.P, self.a)


def is_basic(Gr, mu):
    ok = True
    for z in (0.7 + 1.3j, -2.1 + 0.4j):
        ok &= Gr.is_central(mu(z) @ Gr.c_grp(mu(np.conj(z))))
    return ok


def is_compactifying(Gr, mu):
    if not is_basic(Gr, mu):
        return False
    p, _, _ = noncompact_dim(twist(Gr, mu(-1)))
    return p == 0


def exps_numeric(Gr, mu, t=2.0):
    """Exponents of mu per block, recovered numerically from the eigenvalues of mu(t) (not from mu.a)."""
    out = []
    for b in Gr.blocks(mu(t)):
        ev = np.linalg.eigvals(b)
        e = np.log(ev.astype(complex)).real / np.log(t)
        assert np.allclose(e, np.round(e), atol=1e-6) and np.allclose(np.abs(np.angle(ev)), 0, atol=1e-6)
        out.append(sorted(int(round(x)) for x in e))
    return out


def adjoint_weights(Gr, mu, t=2.0):
    """Weights of Ad o mu on Lie G_C, from the eigenvalues of X -> mu(t) X mu(t)^-1 (numerically)."""
    g = mu(t)
    gi = np.linalg.inv(g)
    ws = set()
    mask = block_mask(Gr.sizes)
    idx = list(zip(*np.nonzero(mask)))
    M = np.zeros((len(idx), len(idx)), complex)
    for k, (a, b) in enumerate(idx):
        E = np.zeros((Gr.n, Gr.n), complex)
        E[a, b] = 1
        F = g @ E @ gi
        M[:, k] = [F[x, y] for (x, y) in idx]
    for ev in np.linalg.eigvals(M):
        e = np.log(complex(ev)).real / np.log(t)
        assert abs(e - round(e)) < 1e-6
        ws.add(int(round(e)))
    return ws


def is_minuscule(Gr, mu):
    return adjoint_weights(Gr, mu) <= {-1, 0, 1}


def in_class(Gr, mu, weights_per_block):
    return exps_numeric(Gr, mu) == [sorted(w) for w in weights_per_block]


def maximal_torus_basis(Gr):
    """Eigenbasis of a random regular element of the real Lie algebra (spans a c-stable maximal torus),
    block diagonal."""
    V = real_form_basis(Gr)
    X = sum(rng.normal() * v for v in V)
    blocks = []
    for xb in Gr.blocks(X):
        _, P = np.linalg.eig(xb)
        blocks.append(P)
    return bd(*blocks)


def deligne_axiom1_and_cartan(Gr, mu):
    """Characters of ad o h_C on Lie: (a,-a) with a an adjoint weight of mu (needs basic); and
    h(i) := mu(i) c-mu(-i) satisfies Ad h(i) = Ad mu(-1)."""
    if not is_basic(Gr, mu):
        return False
    h_i = mu(1j) @ Gr.c_grp(mu(np.conj(-1j)))
    D = h_i @ np.linalg.inv(mu(-1))
    return Gr.is_central(D) and is_minuscule(Gr, mu)


def run_case(name, Gr, mu, C_weights, mup, expect_same_type=None, expect_p=None):
    print(f"--- {name}")
    check(f"{name}: c_G involution", is_involution(Gr))
    check(f"{name}: mu compactifying in G", is_compactifying(Gr, mu))
    check(f"{name}: mu minuscule", is_minuscule(Gr, mu))
    H = twist(Gr, mu(-1))
    check(f"{name}: H = twist by lambda-hat(mu) is an involution with H^ad(R) compact",
          is_involution(H) and noncompact_dim(H)[0] == 0)
    check(f"{name}: mu'^-1 basic in H (lambda-hat_H(mu'^-1) is a cocycle)",
          is_basic(H, Cochar(mup.P, -mup.a)))
    J = mup(-1) @ mu(-1)
    Phi = twist(Gr, J)
    check(f"{name}: c_phi = Ad(mu'(-1)mu(-1)) c_G is an involution", is_involution(Phi))
    check(f"{name}: c_phi = Ad(mu'(-1)) c_H", np.allclose(
        Phi.c_lie(np.eye(Gr.n) + 0.3j * np.arange(Gr.n**2).reshape(Gr.n, Gr.n) * block_mask(Gr.sizes)),
        twist(H, mup(-1)).c_lie(np.eye(Gr.n) + 0.3j * np.arange(Gr.n**2).reshape(Gr.n, Gr.n) * block_mask(Gr.sizes))))
    check(f"{name}: mu' in C", in_class(Gr, mup, C_weights))
    check(f"{name}: mu' basic for c_phi", is_basic(Phi, mup))
    check(f"{name}: mu' compactifying for c_phi", is_compactifying(Phi, mup))
    check(f"{name}: mu' minuscule", is_minuscule(Phi, mup))
    check(f"{name}: Deligne axiom (1)/(2) dictionary for h_mu' in twisted form", deligne_axiom1_and_cartan(Phi, mup))
    p, d, re = noncompact_dim(Phi)
    p0, _, _ = noncompact_dim(Gr)
    print(f"   noncompact dim: G {p0}, twisted {p} (real dim {d})")
    check(f"{name}: Killing form real on twisted real form", re)
    if expect_p is not None:
        check(f"{name}: twisted noncompact dim = {expect_p}", p == expect_p)
    return Phi, H


# ---------- (U) U(2,1) ----------
I21 = np.diag([1, 1, -1]).astype(complex)
U21 = Grp([3], lambda g: I21 @ np.linalg.inv(g.conj().T) @ I21, lambda X: -I21 @ X.conj().T @ I21)
mu_U = Cochar(np.eye(3, dtype=complex), [0, 0, 1])       # Y: compactifying, minuscule
# tau = complex conjugation (nontrivial on K): tau_* mu = c-mu, z -> c_G(mu(conj z)); C computed numerically
class _CMu:
    def __init__(self, Gr, mu):
        self.Gr, self.mu = Gr, mu
    def __call__(self, z):
        return self.Gr.c_grp(self.mu(np.conj(z)))
C_U = exps_numeric(U21, _CMu(U21, mu_U))
print("computed tau[Y] for U(2,1), tau = complex conjugation:", C_U)
check("U(2,1): computed tau[Y] = class of diag(1,1,z^-1) and differs from [Y]",
      C_U == [[-1, 0, 0]] and C_U != exps_numeric(U21, mu_U))
mup_diag = Cochar(np.eye(3, dtype=complex), [-1, 0, 0])   # through the diagonal (c_H-stable) torus
run_case("U(2,1) mu'=diag(z^-1,1,1)", U21, mu_U, C_U, mup_diag, expect_p=4)
run_case("U(2,1) mu'=diag(1,1,z^-1)", U21, mu_U, C_U, Cochar(np.eye(3, dtype=complex), [0, 0, -1]), expect_p=4)
H_U = twist(U21, mu_U(-1))
for t in range(3):
    P = maximal_torus_basis(H_U)                          # random c_H-stable maximal torus
    perm = rng.permutation([0, 0, -1])
    run_case(f"U(2,1) random H-torus #{t}", U21, mu_U, C_U, Cochar(P, perm), expect_p=4)
    if t == 0:
        mup_rand = Cochar(P, perm)

# (N1) wrong order
J_wrong = mu_U(-1) @ mup_rand(-1)
Wr = twist(U21, J_wrong)
bad = not (is_involution(Wr) and is_compactifying(Wr, mup_rand))
check("NEG (N1) wrong order J=mu(-1)mu'(-1): some property fails", bad)
# (N2) mu'' in C through a c_G-stable but not c_H-stable torus
P_G = maximal_torus_basis(U21)
found = False
for t in range(5):
    P_G = maximal_torus_basis(U21)
    mupp = Cochar(P_G, rng.permutation([0, 0, -1]))
    if not (is_basic(H_U, Cochar(mupp.P, -mupp.a))):
        Wr = twist(U21, mupp(-1) @ mu_U(-1))
        found |= not (is_involution(Wr) and is_compactifying(Wr, mupp))
check("NEG (N2) mu'' through a G-torus that is not H-stable: fails", found)
# (N3) forget psi: c = c_H, declare mu' in tau[Y]
check("NEG (N3) mu'=diag(z^-1,1,1) not compactifying for c_H alone (twist forgot psi)",
      not is_compactifying(H_U, mup_diag) or not is_compactifying(H_U, Cochar(np.eye(3, dtype=complex), [0, -1, 0])))
# (N4) non-minuscule class
mup2 = Cochar(np.eye(3, dtype=complex), [-2, 0, 0])
check("NEG (N4) mu'^2 class: not minuscule", not is_minuscule(twist(U21, mup2(-1) @ mu_U(-1)), mup2))

# (N5) part (b): transporting by an inner automorphism keeps the geometric class C, transporting by the
# outer automorphism x -> (x^T)^-1 (which also commutes with c_G up to inner) moves it: the identification
# G_C ~ phi G_C must be fixed up to INNER automorphisms (referee round 1).
g_rand = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
inner = Cochar(g_rand @ mup_rand.P, mup_rand.a)
check("(b) inner transport keeps the class C", in_class(U21, inner, C_U))
class _Outer:
    def __init__(self, mu):
        self.mu = mu
    def __call__(self, z):
        return np.linalg.inv(self.mu(z).T)
check("NEG (N5) outer transport (transpose-inverse) moves C to a different class",
      exps_numeric(U21, _Outer(mup_rand)) != C_U)

# ---------- (Q) GL2(R) x H^x x H^x ----------
w = np.array([[0, 1], [-1, 0]], complex)
wi = np.linalg.inv(w)


def c_split(g):
    return g.conj()


def c_quat(g):
    return w @ g.conj() @ wi


def cG_Q(g):
    b = [g[0:2, 0:2], g[2:4, 2:4], g[4:6, 4:6]]
    return bd(c_split(b[0]), c_quat(b[1]), c_quat(b[2]))


GQ = Grp([2, 2, 2], cG_Q, cG_Q)
Pell = np.array([[1, 1], [-1j, 1j]], complex)               # eigenvectors of [[0,-1],[1,0]]
mu_Q = Cochar(bd(Pell, np.eye(2), np.eye(2)), [1, 0, 0, 0, 0, 0])
if not is_compactifying(GQ, mu_Q):
    mu_Q = Cochar(bd(Pell, np.eye(2), np.eye(2)), [0, 1, 0, 0, 0, 0])
H_Q = twist(GQ, mu_Q(-1))
for slot in (1, 2):
    P = maximal_torus_basis(H_Q)
    a = [0] * 6
    a[2 * slot] = 1
    Cw = [[0, 0], [0, 0], [0, 0]]
    Cw[slot] = [1, 0]
    # all-blocks-random torus of H; weights (1,0) in block `slot`
    Phi, _ = run_case(f"quaternionic cubic, tau moves weight to factor {slot+1}", GQ, mu_Q, Cw,
                      Cochar(P, a), expect_p=None)
    # per-factor types: factor 1 compact, factor slot+1 split
    types = []
    for b in range(3):
        idx = slice(2 * b, 2 * b + 2)

        def cb(g, b=b, Phi=Phi):
            G6 = np.eye(6, dtype=complex)
            G6[2 * b:2 * b + 2, 2 * b:2 * b + 2] = g
            return Phi.c_lie(G6)[2 * b:2 * b + 2, 2 * b:2 * b + 2]
        types.append(noncompact_dim(Grp([2], cb, cb))[0])
    exp = [0, 0, 0]
    exp[slot] = 2
    print("   per-factor noncompact dims", types)
    check(f"quaternionic: twisted form is H^x-type except GL2(R) in factor {slot+1}", types == exp)

# ---------- (G) GL2(R), tau fixing Q ----------
GL2 = Grp([2], c_split, c_split)
mu_G = Cochar(Pell, [1, 0])
if not is_compactifying(GL2, mu_G):
    mu_G = Cochar(Pell, [0, 1])
H_G = twist(GL2, mu_G(-1))
P = maximal_torus_basis(H_G)
C_G = exps_numeric(GL2, _CMu(GL2, mu_G))
check("GL2: computed tau[Y] (tau = complex conjugation) = [Y]", C_G == exps_numeric(GL2, mu_G))
run_case("GL2, C=[Y]", GL2, mu_G, C_G, Cochar(P, [1, 0]), expect_p=2)

if fails:
    print("FAILED:", fails)
    sys.exit(1)
print("OK: twisted real structures are involutions; mu' basic, compactifying, minuscule, in C; negatives detected.")
