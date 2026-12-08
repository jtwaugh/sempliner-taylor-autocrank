"""Sanity check probing a suspected sign inconsistency in shim2 §5 (p.78 vs Thm 5.1 p.78-79, Cor 5.4 p.82).

Paper data (Siegel case, B = Q, G = GSp(V), V = Q^4 with standard form J4):
  * mu_h acts by z on V_1 and 1 on V_c (p.76);  psi_infty restricted to E_w^x is wt, and
    psi_infty(j) = mu_h(-1)  (p.78)   =>  res_{C/R} psi = lambda-hat_G(mu_h) = (mu_h c-mu_h, mu_h(-1)).
  * kappa(lambda-hat_G(mu)) = lambda_G(mu)  (p.23).
  * RSD object condition (p.51): kappa-bar(psi) = lambda(C) in Lambda_{G,Gal}.
For GSp_{2g}: G^der = Sp_{2g} is simply connected, so Lambda_G = X_*(G/G^der) = X_*(G_m) = Z via the
similitude character nu, with trivial Galois action.  We compute numerically
  lambda(mu_h) = (exponent of nu o mu_h),  lambda(mu_h^{-1}) = -lambda(mu_h),
and check which of C = [mu_h] (used on p.78: "(G, psi, [mu]_G, U) in RSD", "C the G_c-class of mu_h")
and C = [mu_h^{-1}] (Thm 5.1 / Cor 5.4) satisfies kappa-bar(psi) = lambda(C).
Expected (and asserted): only C = [mu_h] does, since lambda(mu_h) = 1 != -1.
This does not decide whether the error is in Thm 5.1 or in the p.78 set-up (e.g. a dual
convention mu acting on V^vee); it only certifies that the two printed choices are incompatible
with the stated RSD condition as written.
"""
import sys
import numpy as np

J4 = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(complex)
w, V = np.linalg.eig(J4)
P = V[:, np.argsort(-w.imag)]
mu_h = lambda z: P @ np.diag([z, z, 1, 1]) @ np.linalg.inv(P)   # z on V_1 (+i eigenspace of h(i)=J4)

def nu(g):
    # g^T J g = nu(g) J
    M = g.T @ J4 @ g
    return M[0, 2] / J4[0, 2]

z = 1.37 + 0.4j
lam = np.log(nu(mu_h(z))) / np.log(z)
lam_inv = np.log(nu(np.linalg.inv(mu_h(z)))) / np.log(z)
print("nu(mu_h(z)) =", np.round(nu(mu_h(z)), 10), " => lambda(mu_h) =", np.round(lam.real, 10),
      ", lambda(mu_h^{-1}) =", np.round(lam_inv.real, 10))
kappa_psi = round(lam.real)       # kappa(lambda-hat(mu_h)) = lambda(mu_h)
ok_mu = kappa_psi == round(lam.real)
ok_muinv = kappa_psi == round(lam_inv.real)
print("RSD condition kappa-bar(psi) = lambda(C):  C=[mu_h] ->", ok_mu, ";  C=[mu_h^{-1}] ->", ok_muinv)
if not (ok_mu and not ok_muinv and abs(lam.real - 1) < 1e-9):
    print("UNEXPECTED")
    sys.exit(1)
print("OK (sanity): with the paper's psi, only C=[mu_h] satisfies the RSD condition; Thm 5.1/Cor 5.4 print [mu_h^{-1}].")
