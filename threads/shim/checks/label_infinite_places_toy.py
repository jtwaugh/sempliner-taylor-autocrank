"""Falsification check for card label-transitivity: Label condition (1) at the place infinity of Q when E has
TWO infinite places w0, w1 = sigma w0 (E totally complex, Gal(E/Q) = <c> x <sigma>, c = decomposition group of w0).

Claim modelled (card, items (0), (2)=transitivity step, (F), and the 'place infinity' paragraph):
  Label (1) at v = infinity is ONE identity of classes in H^1_alg(E^loc_{infty}, G(E x R)).  Because
  res_{w0} is bijective (S = {infinity}), the identity is equivalent to the identity of the res_{w0} classes, and
  the class at sigma w0 is sigma_*(class at w0)  (res_{sigma u} = sigma_* o res_u).  In particular the class of
  lambda-hat[psi] at sigma w0 is sigma_*(lambda-hat) sigma_*(psi_{w0}), NOT the class of psi at sigma w0.

Model: G = T = U(1)^2 = R_{K/Q}U(1)-like torus, X_*(T) = Z^2; c acts on X_* as -1 (so sigma_T(t) = conj(t)^-1 at the
real place), sigma swaps the two coordinates (commutes with c).  A basic algebraic cocycle at w0 is (nu, J), nu in Z^2,
J in (C^x)^2 with J sigma_T(J) = nu(-1), i.e. J/conj(J) = (-1)^nu; coboundaries J -> y J conj(y) change J by R_{>0}^2.
So a class is (nu, theta) with J_i = r_i exp(i theta_i pi/2), theta_i in Z/4, theta_i = nu_i mod 2.
Products add (nu, theta); lambda-hat(m) = (nu_m, m(-1)) = (0, 2m mod 4) (here nu_m = m * sigma_T(m(conj z)) = 1);
sigma_*(nu, theta) = (swap nu, swap theta); a Q-morphism f = integer matrix M (commuting with swap) acts by M.

Tests:
 EQV   a global class is a family (class_w)_{w|infty} with class_{w1} = sigma_* class_{w0}; sigma_*^2 = 1, sigma_* is
       compatible with products and with lambda-hat.
 TWIST class_{w1}(lambda-hat(m) psi) = sigma_*(lambda-hat(m)) . class_{w1}(psi), which differs from class_{w1}(psi)
       whenever sigma m has an odd entry (m = (1,0) here).
 LAB0  (0): multiplying a label by zeta with zeta_{w0} trivial in H^1(Gal(C/R), Z(G)(C)) keeps (1) at w0 AND at w1
       (the latter automatically); with zeta_{w0} nontrivial (J -> -J) (1) fails at w0.  Nothing separate at w1.
 FF    (F): f = M equivariant (commutes with swap): label condition at w0 for the image implies it at w1 with the same
       sigma_* bookkeeping; f(lambda-hat m) = lambda-hat(M m).
 NEG1  the FALSE claim of the old proof ('at w1 the class of loc phi' equals the class of psi_2, no lambda-hat') fails
       for the genuine image, for odd sigma(f m).
 NEG2  a family with class_{w0} = lambda-hat psi and class_{w1} = psi_{w1} (untwisted) is not sigma_*-equivariant, so
       it is not the localisation of any global class: the false claim is inconsistent with Label (1) at w0.
 NEG3  f not commuting with swap breaks equivariance of f_* (hypothesis is needed; f = Q-morphism must be Gamma-equivariant).
Scope: abelian torus, one real structure, classes only; no finite places, no restricted-product topology.
"""
import itertools
import sys

fails = []


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def cls(nu, th):
    nu = tuple(nu)
    th = tuple(t % 4 for t in th)
    assert all((t - n) % 2 == 0 for t, n in zip(th, nu)), "J/conj(J) = (-1)^nu violated"
    return (nu, th)


def mul(a, b):
    return cls([x + y for x, y in zip(a[0], b[0])], [x + y for x, y in zip(a[1], b[1])])


def sig(a):  # sigma_*: swap the two coordinates
    return cls(a[0][::-1], a[1][::-1])


def lam(m):  # lambda-hat(m) = (0, m(-1)) ; m(-1) = (-1)^m = exp(i pi m) -> theta = 2m mod 4
    return cls((0, 0), [2 * x for x in m])


def act(M, a):  # morphism f = M on classes
    nu = [sum(M[i][k] * a[0][k] for k in range(2)) for i in range(2)]
    th = [sum(M[i][k] * a[1][k] for k in range(2)) for i in range(2)]
    return cls(nu, th)


def glob(a):  # localisation of a global class: family indexed by w0, w1 = sigma w0
    return {"w0": a, "w1": sig(a)}


def equivariant(fam):
    return fam["w1"] == sig(fam["w0"])


psi = cls((1, 0), (1, 0))   # nu = (1,0), J = (i r, 1)
psi2 = cls((0, 1), (0, 3))  # another class
m = (1, 0)

# EQV
allc = [cls(nu, th) for nu in itertools.product(range(-2, 3), repeat=2)
        for th in itertools.product(range(4), repeat=2) if all((t - n) % 2 == 0 for t, n in zip(th, nu))]
check("EQV sigma_*^2 = 1, multiplicative", all(sig(sig(a)) == a and sig(mul(a, b)) == mul(sig(a), sig(b))
                                               for a in allc[:40] for b in allc[:40]))
check("EQV sigma_* lambda-hat(m) = lambda-hat(sigma m)", all(sig(lam(mm)) == lam(mm[::-1])
                                                           for mm in itertools.product(range(3), repeat=2)))

# TWIST
target = mul(lam(m), psi)                 # class at w0 required by Label (1)
fam = glob(target)                        # the class of lambda-hat[psi] at both infinite places
check("TWIST class at w1 = sigma_*(lambda-hat) sigma_*(psi)", fam["w1"] == mul(sig(lam(m)), sig(psi)))
check("TWIST class of lambda-hat[psi] at w1 differs from psi at w1 (sigma m = (0,1) odd)", fam["w1"] != sig(psi))
check("TWIST ... but for m = (2,0) (even) the twist is invisible at w1", mul(lam((2, 0)), psi) == psi)

# NEG2: untwisted-at-w1 family is not equivariant, hence not a localisation
bad = {"w0": target, "w1": sig(psi)}
check("NEG2 family (lambda-hat psi at w0, psi at w1) is NOT sigma_*-equivariant", not equivariant(bad))
check("NEG2 the genuine family is equivariant", equivariant(fam))

# LAB0 : zeta with trivial / nontrivial w0-class
phi = target
zeta_triv = cls((0, 0), (0, 0))          # |z|^2 > 0: J -> |z|^2 J, class unchanged
zeta_bad = cls((0, 0), (2, 0))           # zeta(j) = -1 in first factor: nontrivial in H^1(Gal(C/R), U(1))
phi_z = mul(phi, zeta_triv)
check("LAB0 trivial zeta_{w0}: (1) at w0 preserved, and at w1 (sigma_*) automatically",
      phi_z == phi and glob(phi_z)["w1"] == glob(phi)["w1"])
check("LAB0 nontrivial zeta_{w0}: (1) fails at w0 (so Lemma 4.1 hypothesis in (3) matters)", mul(phi, zeta_bad) != phi)

# FF : f = M, Gamma-equivariant (commutes with swap)
M = [[1, 1], [1, 1]]
swap = [[0, 1], [1, 0]]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


check("FF M commutes with swap (Q-morphism)", matmul(M, swap) == matmul(swap, M))
fm = tuple(sum(M[i][k] * m[k] for k in range(2)) for i in range(2))
check("FF f(lambda-hat m) = lambda-hat(f m)", act(M, lam(m)) == lam(fm))
psi1_cls, psi2_cls = psi, act(M, psi)      # g = 1, varphi = 1: psi2 = f psi1
img_w0 = act(M, target)                    # f o (lambda-hat(m) psi1) at w0
want_w0 = mul(lam(fm), psi2_cls)           # lambda-hat(f m) psi2 at w0   (Label (1) for the image)
check("FF Label (1) for the image at w0", img_w0 == want_w0)
img_fam = {"w0": img_w0, "w1": act(M, sig(target))}   # f applied to each component
want_fam = glob(want_w0)
check("FF image family equals the localisation of lambda-hat(f m) psi2 at w1 (determined by sigma_*, nothing extra)",
      img_fam == want_fam)
# NEG1: the old false claim
check("NEG1 false claim 'class at w1 of the image equals psi2 at w1' fails (sigma(f m) = (1,1) odd)",
      img_fam["w1"] != sig(psi2_cls))

# NEG3: non-equivariant f
M_bad = [[1, 0], [0, 0]]
check("NEG3 M_bad does not commute with swap", matmul(M_bad, swap) != matmul(swap, M_bad))
fam_bad = {"w0": act(M_bad, target), "w1": act(M_bad, sig(target))}
check("NEG3 componentwise image under non-equivariant f is not sigma_*-equivariant", not equivariant(fam_bad))

if fails:
    print("FAILED:", fails)
    sys.exit(1)
print("OK: Label (1) at infinity with two infinite places: one identity, determined by res_{w0}; class at sigma w0 is "
      "sigma_* of the class at w0 (lambda-hat included); the false 'no lambda-hat at w != w0' claim is refuted.")
