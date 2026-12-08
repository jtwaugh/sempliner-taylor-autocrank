"""Falsification check for the Kottwitz-invariant formula defining phi_{G,Y,tau} (shim2 p.5, p.25)
on the intro's cubic quaternionic example (p.1-2), with honest coinvariant computations over Z.

Setup.  F = Q(alpha), alpha^3 - 4 alpha + 1 = 0 (verified below: totally real, Galois group S3),
K = Q(i), E = (Galois closure of F).K, Gal(E/Q) = S3 x C2, complex conjugation c = (1, -1) (central;
the Galois closure of a totally real field is totally real).  G_i = D_i^x with D_i/F split exactly
at the i-th real place.  G_i^der = SL_1(D_i) is simply connected, so
   Lambda_G = X_*(G/G^der) = X_*(Res_{F/Q} G_m) = Z[Hom(F, Qbar)] (permutation module),
and lambda_G(Y_i) = e_{tau_i} (the reduced norm of mu_i is z at the i-th real place, 1 elsewhere).
Embeddings rho: E -> C are rho0 o sigma (sigma in Gal); tau in Aut(C) is encoded by t in Gal with
tau o rho0 = rho0 o t; infinite places w(rho) are cosets of <c>; Gal acts on places by
sigma.w(rho) = w(rho o sigma^{-1}).

kappa(phi_{G,Y,tau}) = rho^{-1}lambda_G(Y) (x) (w(rho) - w(tau rho)) in (Lambda (x) Z[V_inf])_{Gal}.

Tests:
 IND  the class is independent of rho (all 12 choices), as asserted on p.5/p.25;
 REF  kappa = 0  <=>  tau fixes tau_i(F) = E(G_i, X_i) (reflex field of the intro, p.2);
      #distinct kappa values = [E(G_i,X_i):Q] = 3; and E(G_i,X_i) are three distinct fields;
 COC  telescoping/cocycle compatibility forced by Thm 3.5(4) and kappa(psi phi) = kappa(psi)+kappa(phi):
      kappa_Y(tau1 tau2) = kappa_{tau2 Y}(tau1) + kappa_Y(tau2), with lambda(tau2 Y) = tau2 . lambda(Y);
 INF  compatibility of the two defining conditions via Kottwitz's cartesian square ((9), p.21):
      the image of kappa(phi) under (Lambda (x) Z[V])_Gal -> Lambda_{Gal(E_w/R)} equals
      kappa_R(lambda-hat(Y - tau[Y])) = lambda(Y) - lambda(tau[Y])  (p.24, written multiplicatively);
 NEG  the variant with w(tau^{-1} rho) in place of w(tau rho) must break COC (nonabelian S3 gives teeth).
"""
from sage.all import QQ, PolynomialRing, NumberField, ZZ, matrix, vector, SymmetricGroup, Permutations
import itertools
import sys

fails = []
def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)

# ---- the cubic field
R = PolynomialRing(QQ, 'x'); x = R.gen()
f = x**3 - 4*x + 1
Fld = NumberField(f, 'a')
check("cubic totally real", Fld.signature() == (3, 0))
check("cubic Galois group S3 (non-Galois)", f.galois_group().order() == 6)
print("F = Q[x]/(x^3-4x+1): signature", Fld.signature(), " |Gal(closure)| =", f.galois_group().order())

# ---- abstract Gal(E/Q) = S3 x C2
S3 = list(itertools.permutations(range(3)))
Gal = [(p, s) for p in S3 for s in (0, 1)]
def gmul(a, b):  # (a*b)(j) = a(b(j))
    return (tuple(a[0][b[0][j]] for j in range(3)), (a[1] + b[1]) % 2)
def ginv(a):
    p = [0] * 3
    for j in range(3):
        p[a[0][j]] = j
    return (tuple(p), a[1])
e = ((0, 1, 2), 0)
c = ((0, 1, 2), 1)
places = sorted({frozenset([g, gmul(g, c)]) for g in Gal}, key=lambda s: sorted(s))
pidx = {g: i for i, P in enumerate(places) for g in P}   # w(rho0 o g) -> index
nV, nL = len(places), 3
assert nV == 6
def act_place(sig, i, conv):
    g = next(iter(places[i]))
    # conv A: sigma . w(rho0 g) = w(rho0 g sigma^{-1});  conv B: w(rho0 g sigma)
    return pidx[gmul(g, ginv(sig))] if conv == "A" else pidx[gmul(g, sig)]
def act_lam(sig, j):
    return sig[0][j]
def idx(j, i):
    return j * nV + i

def coinv_quotient(conv):
    rows = []
    for sig in [((1, 0, 2), 0), ((1, 2, 0), 0), c]:   # generators of S3 x C2
        for j in range(nL):
            for i in range(nV):
                v = [0] * (nL * nV)
                v[idx(act_lam(sig, j), act_place(sig, i, conv))] += 1
                v[idx(j, i)] -= 1
                rows.append(v)
    M = ZZ**(nL * nV)
    return M / M.span([vector(ZZ, r) for r in rows])

def kappa_elem(lam_j, rho_g, t, variant=False):
    """rho = rho0 o rho_g; lambda_G(Y) = e_{tau_{lam_j}} pulled back: iota with rho o iota = tau_j
       => rho_g(iota) = iota_j => iota = rho_g^{-1}(j)."""
    iota = ginv(rho_g)[0][lam_j]
    v = [0] * (nL * nV)
    v[idx(iota, pidx[rho_g])] += 1
    tt = ginv(t) if variant else t
    v[idx(iota, pidx[gmul(tt, rho_g)])] -= 1          # tau o rho0 o g = rho0 o t o g
    return vector(ZZ, v)

for conv in ("A", "B"):
    Q = coinv_quotient(conv)
    print(f"convention {conv}: coinvariants (Lambda (x) Z[V_inf])_Gal ~ {Q.invariants() or 'Z^r'}"
          f"")
    ok_ind = True; ok_ref = True; ok_coc = True; ok_inf = True; neg_broke = False
    for lam_j in range(3):
        stab = [g for g in Gal if g[0][lam_j] == lam_j]
        vals = set()
        for t in Gal:
            classes = {Q(kappa_elem(lam_j, g, t)) for g in Gal}
            if len(classes) != 1:
                ok_ind = False
            k = classes.pop()
            vals.add(k)
            if (k == 0) != (t in stab):
                ok_ref = False
            # INF: local image at w0 = w(rho0): sum over sigma in <c>\Gal of sigma.lambda_{sigma^{-1} w0}
            # computed on the representative with rho = rho0
            v = kappa_elem(lam_j, e, t)
            loc = [0, 0, 0]
            for sig_rep in {frozenset([g, gmul(c, g)]) for g in Gal}:
                sig = sorted(sig_rep)[0]
                tgt = act_place(ginv(sig), pidx[e], conv)
                for j in range(nL):
                    coef = v[idx(j, tgt)]
                    if coef:
                        loc[act_lam(sig, j)] += coef
            expected = [0, 0, 0]
            expected[lam_j] += 1; expected[t[0][lam_j]] -= 1      # lambda(Y) - lambda(tau[Y]) (c acts trivially on Lambda)
            if loc != expected:
                ok_inf = False
        if len(vals) != 3:
            ok_ref = False
        # COC
        for t1 in Gal:
            for t2 in Gal:
                lhs = Q(kappa_elem(lam_j, e, gmul(t1, t2)))
                rhs = Q(kappa_elem(t2[0][lam_j], e, t1)) + Q(kappa_elem(lam_j, e, t2))
                if lhs != rhs:
                    ok_coc = False
                lv = Q(kappa_elem(lam_j, e, gmul(t1, t2), True))
                rv = Q(kappa_elem(t2[0][lam_j], e, t1, True)) + Q(kappa_elem(lam_j, e, t2, True))
                if lv != rv:
                    neg_broke = True
    print(f"   IND={ok_ind} REF={ok_ref} COC={ok_coc} INF={ok_inf} NEG(variant breaks COC)={neg_broke}")
    if conv == "A":
        check(f"[{conv}] IND", ok_ind)
        check(f"[{conv}] REF", ok_ref)
        check(f"[{conv}] COC", ok_coc)
        check(f"[{conv}] NEG teeth", neg_broke)
        check("[A] INF (two defining conditions of phi_{G,Y,tau} compatible)", ok_inf)
    else:
        # g -> w(rho0 g sigma) is a RIGHT action, so 'diagonal' coinvariants are not the paper's object;
        # reported only to show the tests are sensitive to the action convention.
        print("   (convention B = right action on places; informational only, expected to fail)")

# reflex fields tau_i(F) are three distinct subfields of the closure (stabilisers distinct)
stabs = [frozenset(g for g in Gal if g[0][j] == j) for j in range(3)]
check("three distinct reflex fields", len(set(stabs)) == 3)

if fails:
    print("FAILED:", fails)
    sys.exit(1)
print("OK: kappa(phi_{G_i,Y_i,tau}) is rho-independent, vanishes exactly for tau fixing E(G_i,X_i)=tau_i F, "
      "is a cocycle in tau, and matches lambda-hat(Y - tau[Y]) at infinity (convention A).")
