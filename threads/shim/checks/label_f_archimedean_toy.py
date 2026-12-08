"""Falsification check for item (F) of card label-transitivity AT THE ARCHIMEDEAN PLACE, in a toy where
f does NOT preserve centres.

Real place: W = W_{C/R} = <C^x, j>, j^2 = -1, j z j^-1 = zbar.  An algebraic basic cocycle is a pair
(nu, J) = (phi|C^x, phi(j)) with nu a central cocharacter, J sigma(J) = nu(-1); conjugation
^y(nu,J) = (nu, y J sigma(y)^-1); twisted product (c psi)(e) = c(e) psi(e).

Groups:  G2 = H^x (units of the Hamilton quaternions) = GL2(C) with sigma(A) = Jq conj(A) Jq^-1,
         Jq = [[0,-1],[1,0]]   (adjoint group SO(3), compact);   G2(R) = {[[a,-bbar],[b,abar]]}.
         G1 = T = {diag(a,b)} with the real structure sigma_T = sigma|_T: diag(a,b) -> diag(bbar,abar), so
         T = R_{C/R} G_m.  f = inclusion T -> G2.  Z(T) = T is NOT mapped into Z(G2) = scalars: f does not
         preserve centres.  C1 = {z -> diag(z,1)}, C2 = GL2-class of diag(z,1) (minuscule), f(C1) in C2.

Data (a morphism (phi, g, f) with phi = 1, g in G2(R) nontrivial, psi1 = (1, diag(a, 1/abar)) nontrivial):
         psi2 := ^g (f o psi1), so f o psi1 = ^{g^-1} psi2 . phi^-1 holds.
Tests:
 ADJ   H2 = ^{psi2} G2 has compact adjoint (real points of the adjoint form: Ad-fixed points are in SO(3)-like
       compact group; tested via the real structure sigma2' = Ad(psi2(j)) sigma having no split torus: the
       fixed algebra of sigma2' on sl2 has negative definite Killing form).
 REAL  f' = Ad g . f : H1 -> H2 is real:  sigma2'(f'(t)) = f'(sigma1'(t)),  H1 = ^{psi1} T.
 CEN   f(Z(T)) is not central in G2 (the toy has teeth: f does not preserve centres).
 YMEM  f'(Y(C1)_{H1}) subset Y(C2)_{H2}: f'(mu1) factors through the sigma2'-stable maximal torus f'(T),
       and f'(mu1) is basic (mu cmu central) with nu_{Y2} = f' o nu_{Y1}  (Lemma 2.2(b) criterion).
 NEG   a generic GL2(C)-conjugate of f'(mu1) is NOT basic (so basicness is a real condition).
 LAM   f' o lambda-hat_{H1}(mu1) = lambda-hat_{H2}(f' mu1) as cocycles (functoriality).
 LAB   with c1 = ^x(lambda-hat_{H1}(mu1^-1) psi1), x in T(C) random: the cocycle (f o c1) phi equals
       ^{f(x) g^-1}(lambda-hat_{H2}(f' mu1^-1) psi2) on generators z, j, i.e. condition (1) at infinity holds
       for the image label, with g_infty absorbed by a coboundary.
 NUM   nu of the image cocycle is nu_{psi2} nu_{Y2}^-1 (the basicness line of (F)).
Not modelled: finite places and the adelic gluing (see rsd_composition for finite places), non-inner f.
"""
import sys, numpy as np
rng = np.random.default_rng(7)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

JQ = np.array([[0, -1], [1, 0]], dtype=complex)
def sigma(A): return JQ @ A.conj() @ np.linalg.inv(JQ)
def cj(z): return np.conj(z)
def close(A, B, tol=1e-9): return np.allclose(A, B, atol=tol)
def rz(): return complex(*rng.normal(size=2))
def diag(a, b): return np.array([[a, 0], [0, b]], dtype=complex)
def real_elt():
    a, b = rz(), rz(); return np.array([[a, -np.conj(b)], [b, np.conj(a)]], dtype=complex)

# ----- cocycles: (nu as function z -> matrix, J matrix, sigma used) -----
class Cocycle:
    def __init__(self, nu, J, sig): self.nu, self.J, self.sig = nu, J, sig
    def conj(self, y, sig=None):   # ^y c, sigma unchanged (conjugation by y acts on values via y . sigma(y)^-1)
        s = sig or self.sig
        return Cocycle(lambda z, n=self.nu: y @ n(z) @ np.linalg.inv(y), y @ self.J @ np.linalg.inv(s(y)), self.sig)
    def mul(self, other):          # twisted product c * other (pointwise product of values)
        return Cocycle(lambda z, a=self.nu, b=other.nu: a(z) @ b(z), self.J @ other.J, other.sig)
    def apply(self, f, sig):       # f o c
        return Cocycle(lambda z, n=self.nu: f(n(z)), f(self.J), sig)
def equal(c1, c2, zs):
    return close(c1.J, c2.J) and all(close(c1.nu(z), c2.nu(z)) for z in zs)
def is_cocycle(c, sig, zs):
    # J sigma(J) = nu(-1); J sigma(nu(z)) J^-1 = nu(zbar)
    ok = close(c.J @ sig(c.J), c.nu(-1))
    for z in zs: ok &= close(c.J @ sig(c.nu(z)) @ np.linalg.inv(c.J), c.nu(cj(z)))
    return ok
zs = [rz() for _ in range(5)]

# ----- data -----
g = real_elt(); assert close(sigma(g), g)
a = complex(0.7, 0.4)                                  # |a| != 1 so psi1 is not a scalar twist
Jpsi1 = diag(a, 1 / np.conj(a))
psi1 = Cocycle(lambda z: np.eye(2, dtype=complex), Jpsi1, sigma)
check("psi1 is a cocycle for sigma_T", is_cocycle(psi1, sigma, zs))
f = lambda A: A                                       # inclusion T -> G2 (phi = 1)
psi2 = psi1.conj(g)                                    # psi2 = ^g (f o psi1)
check("psi2 is a cocycle in G2", is_cocycle(psi2, sigma, zs))
# f o psi1 = ^{g^-1} psi2 . phi^-1 with phi = 1
gi = np.linalg.inv(g)
check("morphism relation f o psi1 = ^{g^-1} psi2", equal(psi1, psi2.conj(gi), zs))

# real structures of the twisted forms
sig1 = lambda A: Jpsi1 @ sigma(A) @ np.linalg.inv(Jpsi1)       # on T(C) (T commutative: = sigma_T)
Jpsi2 = psi2.J
sig2 = lambda A: Jpsi2 @ sigma(A) @ np.linalg.inv(Jpsi2)
fprime = lambda A: g @ A @ gi

# ADJ: compact adjoint for H2 = ^{psi2}G2: fixed Lie algebra of sig2 on sl2(C) has negative definite Killing form
basis = [np.array(m, dtype=complex) for m in ([[1, 0], [0, -1]], [[0, 1], [0, 0]], [[0, 0], [1, 0]])]
def fixed_algebra(sg):
    # solve real-linear X -> sg(X) = X on sl2(C) (6 real dims) by projection (1 + sg)/2 on a real basis
    vecs = []
    for m in basis:
        for s in (1, 1j):
            X = s * m; vecs.append((X + sg(X)) / 2)
    M = np.array([v.flatten() for v in vecs]); u, sv, vh = np.linalg.svd(np.hstack([M.real, M.imag]))
    r = (sv > 1e-9).sum(); return [(vh[k][:4] + 1j * vh[k][4:]).reshape(2, 2) for k in range(r)]
def killing(X, Y): return 4 * np.trace(X @ Y) - 2 * np.trace(X) * np.trace(Y)   # sl2: 4 tr(XY)
fa = fixed_algebra(sig2)
# a real-linear span of vectors; compute Killing on a real basis extracted by Gram-Schmidt over R
real_basis = []
for X in fa:
    v = np.concatenate([X.real.flatten(), X.imag.flatten()])
    for w in real_basis: v = v - w @ v * w
    if np.linalg.norm(v) > 1e-8: real_basis.append(v / np.linalg.norm(v))
mats = [(w[:4] + 1j * w[4:]).reshape(2, 2) for w in real_basis]
kvals = np.array([[killing(X, Y) for Y in mats] for X in mats])
check("ADJ: dim of Lie(H2^ad(R)) = 3 and Killing form negative definite (compact)",
      len(mats) == 3 and np.all(np.linalg.eigvalsh((kvals + kvals.T).real / 2) < 0))

# REAL
ts = [diag(rz(), rz()) for _ in range(5)]
check("REAL: f' = Ad g . f is real H1 -> H2", all(close(sig2(fprime(t)), fprime(sig1(t))) for t in ts))
# CEN
t0 = diag(rz(), rz())
check("CEN: f(Z(T)) = T is not central in G2 (f does not preserve centres)",
      not close(f(t0), f(t0)[0, 0] * np.eye(2)))

# ----- Y membership -----
mu1 = lambda z: diag(z, 1)
mu1inv = lambda z: diag(1 / z, 1)
mu2 = lambda z: fprime(mu1(z))
def cmu(mu, sg): return lambda z: sg(mu(cj(z)))
def nu_of(mu, sg): return lambda z: mu(z) @ cmu(mu, sg)(z)
nu1 = nu_of(mu1, sig1); nu2 = nu_of(mu2, sig2)
scal = lambda A: close(A, A[0, 0] * np.eye(2))
check("YMEM: mu1 basic in H1 (nu central)", all(scal(nu1(z)) for z in zs))
check("YMEM: f'(mu1) basic in H2 (nu central in G2)", all(scal(nu2(z)) for z in zs))
check("YMEM: nu_{Y2} = f' o nu_{Y1}", all(close(nu2(z), fprime(nu1(z))) for z in zs))
# f'(mu1) factors through the sig2-stable maximal torus f'(T)
tor_stable = all(close(sig2(fprime(t)), fprime(sig1(t))) for t in ts) and ts[0].shape == (2, 2)
check("YMEM: f'(mu1) factors through the real maximal torus f'(T) (dim 2 = rank GL2)", tor_stable)
# NEG: generic conjugate is not basic
y = np.array([[rz(), rz()], [rz(), rz()]]); yi = np.linalg.inv(y)
mu_bad = lambda z: y @ mu2(z) @ yi
nubad = nu_of(mu_bad, sig2)
check("NEG: a generic GL2(C)-conjugate of f'(mu1) is not basic", not all(scal(nubad(z)) for z in zs))

# ----- LAM -----
def lamhat(mu, sg):
    nu = nu_of(mu, sg); return Cocycle(nu, mu(-1), sg)
lam1 = lamhat(mu1inv, sig1)                    # lambda-hat_{H1}(mu1^-1), mu1^-1 in Y1'^-1
check("lambda-hat_{H1}(mu1^-1) is a cocycle", is_cocycle(lam1, sig1, zs))
mu2inv = lambda z: fprime(mu1inv(z))
lam2 = lamhat(mu2inv, sig2)
check("LAM: f' o lambda-hat_{H1}(mu) = lambda-hat_{H2}(f' o mu)", equal(lam1.apply(fprime, sig2), lam2, zs))

# ----- LAB -----
x = diag(rz(), rz())                                 # x in T(C)
c1 = lam1.mul(psi1).conj(x, sig=sigma)               # ^x (lambda-hat psi1), a G1-cocycle for sigma_T
check("c1 is a G1 cocycle", is_cocycle(c1, sigma, zs))
img = c1.apply(f, sigma)                              # (f o c1) phi, phi = 1
y2 = f(x) @ gi
rhs = lam2.mul(psi2).conj(y2, sig=sigma)
check("LAB: (f o c1) phi = ^{f(x) g^-1}(lambda-hat_{H2}(f' mu) psi2)  (class condition (1) at infinity)",
      equal(img, rhs, zs))
check("LAB: image is a G2-cocycle", is_cocycle(img, sigma, zs))
# NUM: nu of image = nu_{psi2} nu_{Y2}^-1
nu_img = img.nu
nuY2inv = lambda z: np.linalg.inv(nu2(z))
check("NUM: nu_{image} = nu_{psi2} nu_{Y2'}^-1 and is central",
      all(close(nu_img(z), psi2.nu(z) @ nuY2inv(z)) and scal(nu_img(z)) for z in zs))
# NEG-LAB: if f' did not send mu1 into Y2 (use the bad conjugate), the identity fails
lam_bad = lamhat(lambda z: np.linalg.inv(mu_bad(z)), sig2)
check("NEG: with a non-basic target cocycle the identity fails (teeth)",
      not equal(lam1.apply(fprime, sig2), lam_bad, zs))

if fails:
    print("FAILED:", fails); sys.exit(1)
print("OK: (F) at infinity: f'(Y(C1)) in Y(C2), lambda-hat functoriality, g_infty absorbed, nu tracked, with f not centre-preserving.")
