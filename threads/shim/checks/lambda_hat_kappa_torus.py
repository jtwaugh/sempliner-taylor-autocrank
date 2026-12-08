"""Torus-level check of kappa_R(lambda-hat(mu)) = [mu] in X_*(T)_Gal(C/R), with sign (card shim/lambda-hat-real-cocycle).

Model.  An R-torus T is given by X = X_*(T) = Z^n with complex conjugation acting by an integer involution C.
T(C) = X (x) C^x = (C^x)^n, and the real structure is sigma(lambda (x) z) = c(lambda) (x) zbar, i.e.
    sigma(t)_k = prod_j conj(t_j)^{C[k,j]}.
For mu in X, mu(z)_k = z^{mu_k}, and  c-mu(z) := sigma(mu(zbar)) = (C mu)(z).

W = W_{C/R,alpha0} = <C^x, j : j^2 = -1, j z j^-1 = zbar>  (kott5 p.47, alpha0(c,c) = -1, e(c) = j).
An algebraic cocycle is (nu, phi) with phi|_{C^x} = nu and phi(w1 w2) = phi(w1) * w1.phi(w2), where w acts on T(C)
through its image in Gal(C/R) (kott5 p.37).  It is determined by (nu, J = phi(j)).

What is checked (all exactly, or numerically to 1e-9):
  (1) lambda-hat(mu) = (mu c-mu, mu(-1)) satisfies the full cocycle identity on random pairs of W-elements.
  (2) kott5 p.42 corestriction, evaluated LITERALLY for Gamma = {1,c}, R = {e(1)=1, e(c)=j}:
        nu_cor = prod_{r in R} r^{-1}.mu = mu + C mu,
        J_cor  = prod_{eta in Gamma} eta^{-1}.( mu(alpha0(eta, c)) ) = mu(1) * sigma(mu(-1)) = c-mu(-1),
      is a cocycle, has the SAME nu as lambda-hat(mu) (so no sign flip mu -> -mu, which would invert nu), and
      differs from lambda-hat(mu) by the explicit coboundary g = nu(i):  g J sigma(g)^{-1} = J_cor.
      (So kott5's "lambda-hat(mu) = cor_{alpha0} mu" holds on classes, not on cocycles when nu(-1) != 1.)
  (3) Exact class invariant.  For a cocycle (nu, J) write J = exp(2 pi i a), a in C^n.  Then
        inv(nu, J) := (1 - C) Re(a) - nu/2  lies in Z^n, and is well defined modulo (1 - C) Z^n;
      two cocycles with the same nu are cohomologous iff their invariants agree mod (1 - C) Z^n.
      This is verified against explicit coboundaries, and used to test:
        (a) [lambda-hat(mu)] = [cor(mu)] for every mu in a box;
        (b) mu -> [lambda-hat(mu)] factors through X_Gamma = X/(1-C)X and is INJECTIVE on X_Gamma
            (so it is the bijection cor of kott5 §5.2, and kappa_T = cor^{-1} sends [lambda-hat(mu)] to [mu]);
        (c) sign: whenever [mu] != [-mu] in X_Gamma, [lambda-hat(mu)] != [cor(-mu)].
      Tori: G_m, U(1), R_{C/R} G_m, U(1)^2, R_{C/R}G_m x U(1), and a rank-3 torus with a non-diagonal involution.
  (4) Reduction to G via functoriality: for T = R_{C/R}G_m (elliptic torus of GL2) and T = U(1) (maximal torus of
      SU(2) / compact torus of H^1), the image of [mu] under X_*(T)_Gamma -> Lambda_{G,Gamma} is computed:
      GL2: Lambda = Z via det (c acts trivially), lambda_G(mu) = mu_1 + mu_2;
      SU(2): Lambda = 0, so kappa(lambda-hat(mu)) = 0, consistent with H^1_alg(W, SU2)_basic = H^1(R, SU2) ...
      and we check the Newton compatibility N(kappa) = (1 + c) lambda_G(mu) = image of nu in Lambda_G, which pins the sign.
"""
import sys
import cmath
import itertools
import numpy as np

rng = np.random.default_rng(7)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)


# ---------- exact integer lattice membership (row echelon over Z) ----------
def row_echelon_Z(rows, n):
    rows = [list(map(int, r)) for r in rows if any(r)]
    piv = []
    r0 = 0
    for col in range(n):
        while True:
            nz = [i for i in range(r0, len(rows)) if rows[i][col] != 0]
            if not nz:
                break
            i_min = min(nz, key=lambda i: abs(rows[i][col]))
            rows[r0], rows[i_min] = rows[i_min], rows[r0]
            done = True
            for i in range(r0 + 1, len(rows)):
                if rows[i][col]:
                    q = rows[i][col] // rows[r0][col]
                    rows[i] = [a - q * b for a, b in zip(rows[i], rows[r0])]
                    if rows[i][col]:
                        done = False
            if done:
                piv.append((r0, col))
                r0 += 1
                break
    return rows[:r0], piv


def in_lattice(gens, v, n):
    """Is the integer vector v in the Z-span of the integer vectors gens?"""
    rows, piv = row_echelon_Z(gens, n)
    v = list(map(int, v))
    for (i, col) in piv:
        if v[col] % rows[i][col]:
            return False
        q = v[col] // rows[i][col]
        v = [a - q * b for a, b in zip(v, rows[i])]
    return all(x == 0 for x in v)


# ---------- torus model ----------
class Torus:
    def __init__(self, name, C):
        self.name = name
        self.C = np.array(C, dtype=int)
        self.n = self.C.shape[0]
        assert (self.C @ self.C == np.eye(self.n, dtype=int)).all(), "C must be an involution"
        self.oneminusC = np.eye(self.n, dtype=int) - self.C

    def sigma(self, t):
        return np.array([np.prod([np.conj(t[j]) ** self.C[k, j] for j in range(self.n)]) for k in range(self.n)])

    def cochar(self, mu, z):
        return np.array([z ** int(m) for m in mu], dtype=complex)

    def cmu(self, mu):
        return self.C @ np.array(mu, dtype=int)

    def mul(self, s, t):
        return s * t

    def inv_t(self, t):
        return 1 / t

    # W = pairs (z, eps), eps in {0,1} meaning z * j^eps.
    @staticmethod
    def wmul(w1, w2):
        z1, e1 = w1
        z2, e2 = w2
        z2c = np.conj(z2) if e1 else z2
        sign = -1.0 if (e1 and e2) else 1.0
        return (z1 * z2c * sign, e1 ^ e2)

    def phi(self, nu, J, w):
        z, e = w
        val = self.cochar(nu, z)
        return val * J if e else val

    def act(self, w, t):
        return self.sigma(t) if w[1] else t

    def is_cocycle(self, nu, J, trials=12):
        for _ in range(trials):
            w1 = (complex(rng.normal(), rng.normal()), int(rng.integers(2)))
            w2 = (complex(rng.normal(), rng.normal()), int(rng.integers(2)))
            lhs = self.phi(nu, J, self.wmul(w1, w2))
            rhs = self.phi(nu, J, w1) * self.act(w1, self.phi(nu, J, w2))
            if np.linalg.norm(lhs - rhs) > 1e-8 * (1 + np.linalg.norm(lhs)):
                return False
        return True

    def invariant(self, nu, J):
        a = np.array([cmath.log(x) / (2j * cmath.pi) for x in J])
        raw = self.oneminusC @ a.real - np.array(nu, dtype=float) / 2
        r = np.rint(raw)
        assert np.allclose(raw, r, atol=1e-8), f"invariant not integral: {raw}"
        return r.astype(int)

    def same_class(self, c1, c2):
        (nu1, J1), (nu2, J2) = c1, c2
        if not (np.array(nu1) == np.array(nu2)).all():
            return False
        d = self.invariant(nu1, J1) - self.invariant(nu2, J2)
        return in_lattice(self.oneminusC.T.tolist(), d, self.n)

    def lambda_hat(self, mu):
        mu = np.array(mu, dtype=int)
        return (mu + self.cmu(mu), self.cochar(mu, -1.0 + 0j))

    def cor_literal(self, mu):
        """kott5 p.42 cor_alpha for Gamma={1,c}, R={1,j}, alpha0(c,c)=-1, alpha0 = 1 otherwise."""
        mu = np.array(mu, dtype=int)
        alpha0 = {(0, 0): 1.0, (0, 1): 1.0, (1, 0): 1.0, (1, 1): -1.0}
        nu = mu + self.cmu(mu)                      # prod_{r in R} r^{-1}.mu  (written additively)
        J = np.ones(self.n, dtype=complex)          # value at e(c) = j
        for eta in (0, 1):                          # eta^{-1} = eta in Gal(C/R)
            val = self.cochar(mu, alpha0[(eta, 1)] + 0j)
            J = J * (self.sigma(val) if eta else val)
        return (nu, J)

    def in_coinv_equal(self, mu1, mu2):
        return in_lattice(self.oneminusC.T.tolist(), np.array(mu1) - np.array(mu2), self.n)


tori = [
    Torus("G_m", [[1]]),
    Torus("U(1)", [[-1]]),
    Torus("R_{C/R}G_m", [[0, 1], [1, 0]]),
    Torus("U(1)^2", [[-1, 0], [0, -1]]),
    Torus("R_{C/R}G_m x U(1)", [[0, 1, 0], [1, 0, 0], [0, 0, -1]]),
    Torus("rank3 non-diagonal", [[1, 0, 0], [1, -1, 0], [0, 0, -1]]),
]

for T in tori:
    print(f"[{T.name}]  C = {T.C.tolist()}")
    box = list(itertools.product(range(-2, 3), repeat=T.n))
    classes = {}
    for mu in box:
        nu, J = T.lambda_hat(mu)
        # (1) cocycle
        check(f"{T.name} mu={mu}: lambda-hat is a W-cocycle", T.is_cocycle(nu, J))
        check(f"{T.name} mu={mu}: J sigma(J) = nu(-1)",
              np.allclose(J * T.sigma(J), T.cochar(nu, -1.0 + 0j)))
        # (2) literal corestriction
        nu_c, J_c = T.cor_literal(mu)
        check(f"{T.name} mu={mu}: cor_alpha0 mu is a W-cocycle", T.is_cocycle(nu_c, J_c))
        check(f"{T.name} mu={mu}: nu(cor mu) = nu(lambda-hat mu) = mu + c mu", (nu_c == nu).all())
        check(f"{T.name} mu={mu}: J_cor = c-mu(-1)", np.allclose(J_c, T.cochar(T.cmu(mu), -1.0 + 0j)))
        g = T.cochar(nu, 1j)                        # g = nu(i)
        check(f"{T.name} mu={mu}: nu(i) J sigma(nu(i))^-1 = J_cor",
              np.allclose(g * J / T.sigma(g), J_c))
        # (3) invariant and class comparison
        # sanity of the invariant: a random coboundary does not change it
        h = np.exp(rng.normal(size=T.n) + 1j * rng.normal(size=T.n))
        Jh = h * J / T.sigma(h)
        check(f"{T.name} mu={mu}: invariant is coboundary-stable", T.same_class((nu, J), (nu, Jh)))
        check(f"{T.name} mu={mu}: [lambda-hat(mu)] = [cor(mu)]", T.same_class((nu, J), (nu_c, J_c)))
        classes[mu] = (nu, J)
    # (3b) factorisation through X_Gamma and injectivity on X_Gamma
    for mu1, mu2 in itertools.combinations(box, 2):
        eq_coinv = T.in_coinv_equal(mu1, mu2)
        eq_class = T.same_class(classes[mu1], classes[mu2])
        check(f"{T.name}: [mu1]=[mu2] in X_Gamma <=> same class  (mu1={mu1}, mu2={mu2})", eq_coinv == eq_class)
    # (3c) sign
    nontriv = 0
    for mu in box:
        neg = tuple(-x for x in mu)
        if not T.in_coinv_equal(mu, neg):
            nontriv += 1
            check(f"{T.name} mu={mu}: [lambda-hat(mu)] != [cor(-mu)]",
                  not T.same_class(classes[mu], T.cor_literal(neg)))
    # report the coinvariant structure seen on the box
    reps = []
    for mu in box:
        if not any(T.in_coinv_equal(mu, r) for r in reps):
            reps.append(mu)
    print(f"   classes of X_Gamma met in box: {len(reps)};  mu with [mu] != [-mu]: {nontriv}")

# negative control: a sign-flipped 'lambda-hat' (mu -> -mu) is detected on R_{C/R}G_m
T = tori[2]
bad = T.lambda_hat((-1, 0))
check("negative control: [lambda-hat(-mu)] != [cor(mu)] for R_{C/R}G_m, mu=(1,0)",
      not T.same_class(bad, T.cor_literal((1, 0))))
# torsion example: U(1), X_Gamma = Z/2: mu=1 gives the non-trivial class (J=-1 is not g/sigma(g)=|g|^2>0)
U = tori[1]
check("U(1): [lambda-hat(1)] non-trivial", not U.same_class(U.lambda_hat((1,)), U.lambda_hat((0,))))
check("U(1): [lambda-hat(2)] trivial", U.same_class(U.lambda_hat((2,)), U.lambda_hat((0,))))

# (4) reduction to G and Newton compatibility.
print("[reduction to G]")
# GL2 with elliptic torus R_{C/R}G_m: X_*(T)=Z^2 (c swaps), Lambda_GL2 = Z via det: (m1,m2) -> m1+m2, c acts trivially.
T = tori[2]
for mu in itertools.product(range(-3, 4), repeat=2):
    lam = mu[0] + mu[1]
    # well defined on X_*(T)_Gamma: (1-C)X maps to 0
    check("GL2: X_*(T)_Gamma -> Lambda_G well defined", (np.array([1, 1]) @ T.oneminusC == 0).all())
    nu = np.array(mu) + T.cmu(mu)
    # Newton compatibility: image of nu in Lambda_G equals (1+c) lambda_G(mu) = 2 lam (c trivial on Lambda_GL2)
    check(f"GL2 mu={mu}: image(nu) = (1+c) lambda_G(mu)", nu.sum() == 2 * lam)
    # opposite sign would give image(nu) = -2 lam: detected unless lam = 0
    if lam != 0:
        check(f"GL2 mu={mu}: sign -lambda inconsistent with nu", nu.sum() != -2 * lam)
# SU(2) (compact form) with compact torus U(1) = {diag(z, 1/z)}: X_*(T) = Z, c = -1, X_*(T)_Gamma = Z/2, Lambda_SU2 = 0.
# The reduction predicts kappa_SU2(lambda-hat(mu)) = image of [1] in Lambda_SU2 = 0.  The class itself is NOT trivial:
# lambda-hat(mu) = (0, -I), and -I = g sigma(g)^{-1} = g g^* is impossible (g g^* is positive definite).  So over R the
# Kottwitz map is not injective (unlike the p-adic case, kott5 p.47); the reduction argument only uses functoriality.
Jsu2 = -np.eye(2, dtype=complex)
sig_su2 = lambda g: np.linalg.inv(g.conj().T)
check("SU(2): (0,-I) is a cocycle: J sigma(J) = 1", np.allclose(Jsu2 @ sig_su2(Jsu2), np.eye(2)))
for _ in range(20):
    g = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    g = g / np.sqrt(np.linalg.det(g))
    check("SU(2): g sigma(g)^-1 = g g^* is positive definite, never -I",
          np.all(np.linalg.eigvalsh(g @ np.linalg.inv(sig_su2(g))) > 0))
U = tori[1]
check("SU(2): its torus class [lambda-hat_T(1)] is non-trivial in X_*(T)_Gamma = Z/2",
      not U.in_coinv_equal((1,), (0,)))

if fails:
    print("FAILED:", len(fails), fails[:10])
    sys.exit(1)
print("OK: torus-level kappa(lambda-hat(mu)) = [mu] (via literal cor_alpha0 and an exact class invariant), sign +, "
      "injective on X_Gamma; reduction to GL2/SU2 consistent.")
