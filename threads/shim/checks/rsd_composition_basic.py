"""Falsification check #3 for rsd-category-composition: does composition in the paper's
RSD(E,a;L) (shim2 p.51) preserve the *basic* condition on the phi-part?

Band / nu model.  Everything is reduced to cocharacter lattices with a Gamma = Gal(K/Q) = {1,c}
action (K imaginary quadratic, E = K for the toy; enlarging E is handled in the card Notes):
  * a lattice X = Z^r with c acting by a sign per coordinate (-1: U(1)-type, +1: G_m-type);
  * nu of a global basic cocycle phi in Z^1_alg(E_3, G(E))_basic is an element of
    (Z[V_E]_0 (x) X_*(Z(G)))^Gamma (shim2 p.16 (1): nu_phi : T_{3,E} -> Z(G), char group Z[V_E]_0);
  * nu of an adelic basic cocycle psi is an element of (Z[V_E] (x) X_*(Z(G)))^Gamma (p.17 (2));
  * loc keeps nu (Z[V_E]_0 inside Z[V_E]);
  * restricting the morphism condition f o psi1 = (^{g^{-1}} psi2) loc(phi)^{-1} to the kernel
    E^loc(E/Q)^0 (acting trivially on G(A_E), so the coboundary by g and the twist drop out, and
    nu_psi2, nu_phi are central) gives  f_*(nu_psi1) = nu_psi2 - nu_phi   (additively);
  * nu of the composite phi-part f2(phi1) phi2 is f2_*(nu_phi1) + nu_phi2 (restriction to T_3(E),
    which acts trivially on G(E), so the twisted action is invisible there).
A cocycle is basic iff its nu lies in X_*(Z(G)) (x) Z[V], i.e. every place-component is central.

Places: inf (complex place of K, c-fixed), u (over an inert prime, c-fixed), w0, w0b (over a split
prime, swapped by c).

C1  Counterexample (referee's sketch, completed):  G1 = G2 = U(1), G3 = definite U(2),
    m1 = (phi1, 1, id) : (U(1), loc phi1^{-1}, 0, U) -> (U(1), 1, 0, U),
    m2 = (1, 1, f2 = diag(t,1)) : (U(1), 1, 0, U) -> (U(2), 1, 0, U'),
    nu_phi1 = n (w0 - w0b) (x) 1, n = [E:Q] (existence: 5-term sequence, see C0).
    Checks: object/morphism nu-relations hold, kappa-bar(psi1) = 0 = lambda(trivial C),
    and nu(f2(phi1) phi2) is NOT central -> composite not basic, and moreover NO basic phi
    can make (phi, g, f2 o f1) a morphism obj1 -> obj3.
C0  Toy transgression: on Z/4 -> Z/2 with A = 2Z/4, a Gamma-hom nu : A -> M need not extend to a
    cocycle (obstruction nu_*[ext] in H^2), but |Gamma| nu always does.
CTRL positive controls: f2 scalar diag(t,t) -> composite basic; hypothesis (H) nu_phi = 0 -> basic.
SWEEP random lattices / centres / equivariant maps / nu's satisfying all object and morphism
    nu-relations:  composite basic  <=>  f2_* nu_phi1 central  <=>  (f2 f1)_* nu_psi1 central;
    violations occur in general; none under (H) [nu_phi = 0] or (A) [f(Z(G1)) in Z(G2)].
"""
import random, sys
from fractions import Fraction
from itertools import product

fails = []
def check(name, cond):
    if not cond:
        fails.append(name)

PLACES = ["inf", "u", "w0", "w0b"]
CACT = {"inf": "inf", "u": "u", "w0": "w0b", "w0b": "w0"}

def zero(r): return tuple([0] * r)
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def neg(a): return tuple(-x for x in a)
def scal(k, a): return tuple(k * x for x in a)
def mat(M, v): return tuple(sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M)))

def nu_add(n1, n2): return {w: add(n1[w], n2[w]) for w in PLACES}
def nu_neg(n): return {w: neg(n[w]) for w in PLACES}
def nu_map(M, n): return {w: mat(M, n[w]) for w in PLACES}
def nu_zero(r): return {w: zero(r) for w in PLACES}

def c_vec(signs, v): return tuple(s * x for s, x in zip(signs, v))
def invariant(signs, n):
    return all(n[CACT[w]] == c_vec(signs, n[w]) for w in PLACES)
def sum_zero(n):
    r = len(next(iter(n.values())))
    tot = zero(r)
    for w in PLACES: tot = add(tot, n[w])
    return tot == zero(r)

def in_span(basis, v):
    """v in Q-span(basis)?  (X_*(Z(G)) = X_*(G) cap Q-span for our saturated centres.)"""
    if all(x == 0 for x in v): return True
    if not basis: return False
    rows = [list(map(Fraction, b)) for b in basis]
    def rank(rs):
        rs = [r[:] for r in rs]; rk = 0; ncol = len(rs[0])
        for col in range(ncol):
            piv = next((i for i in range(rk, len(rs)) if rs[i][col] != 0), None)
            if piv is None: continue
            rs[rk], rs[piv] = rs[piv], rs[rk]
            for i in range(len(rs)):
                if i != rk and rs[i][col] != 0:
                    f = rs[i][col] / rs[rk][col]
                    rs[i] = [a - f * b for a, b in zip(rs[i], rs[rk])]
            rk += 1
        return rk
    return rank(rows) == rank(rows + [list(map(Fraction, v))])
def central(Zb, n): return all(in_span(Zb, n[w]) for w in PLACES)

# ---------------- C0: toy transgression obstruction ----------------
# E~ = Z/4 (gen x), A = {0,2}, Gamma = E~/A = Z/2; M = Z/4 with x acting by -1.
def cocycles(act):
    out = []
    for vals in product(range(4), repeat=4):
        ok = all(vals[(a + b) % 4] == (vals[a] + act(a, vals[b])) % 4
                 for a in range(4) for b in range(4))
        if ok: out.append(vals)
    return out
act_minus = lambda a, m: m % 4 if a % 2 == 0 else (-m) % 4
restr = {v[2] for v in cocycles(act_minus)}            # value on the generator 2 of A
check("C0 nu(2)=2 does NOT extend (obstruction nonzero)", 2 not in restr)
check("C0 |Gamma|*nu = 0 extends", 0 in restr)
act_triv = lambda a, m: m % 4
check("C0 with trivial action nu(2)=2 extends", 2 in {v[2] for v in cocycles(act_triv)})

# ---------------- C1: the counterexample ----------------
S1 = (-1,)            # X_*(U(1)), c = -1
S3 = (-1, -1)         # X_*(diagonal torus of U(2)), c = -1
Z1 = [(1,)]           # U(1) is its own centre
Z3 = [(1, 1)]         # centre of U(2) = scalars
n = 2                 # [E:Q] for E = K
nu_phi1 = {"inf": (0,), "u": (0,), "w0": (n,), "w0b": (-n,)}
check("C1 nu_phi1 Gamma-invariant", invariant(S1, nu_phi1))
check("C1 nu_phi1 in Z[V]_0 (x) X", sum_zero(nu_phi1))
check("C1 nu_phi1 nonzero", any(any(x) for x in nu_phi1.values()))
nu_psi1 = nu_neg(nu_phi1)               # psi1 = loc(phi1)^{-1}
nu_psi2 = nu_zero(1); nu_psi3 = nu_zero(2)
nu_phi2 = nu_zero(2)                    # m2 has phi2 = 1
f1 = [[1]]; f2 = [[1], [0]]             # id ; t -> diag(t,1)
# objects basic
check("C1 psi1 basic", central(Z1, nu_psi1))
# kappa-bar(psi1): any kappa(phi1) representative lies in Z[V]_0 (x) Lambda, so its total is 0
kappa_phi1 = {"inf": (0,), "u": (-1,), "w0": (1,), "w0b": (0,)}   # a representative; norm = (w0 - w0b)
norm = nu_add(kappa_phi1, {w: c_vec(S1, kappa_phi1[CACT[w]]) for w in PLACES})
check("C1 kappa rep has norm w0 - w0b", norm == {"inf": (0,), "u": (0,), "w0": (1,), "w0b": (-1,)})
check("C1 kappa-bar(loc phi1^{-1}) = 0 = lambda(trivial C)", sum_zero(kappa_phi1))
# morphism nu-relations  f_* nu_psi_src = nu_psi_tgt - nu_phi
check("C1 m1 relation", nu_map(f1, nu_psi1) == nu_add(nu_psi2, nu_neg(nu_phi1)))
check("C1 m2 relation", nu_map(f2, nu_psi2) == nu_add(nu_psi3, nu_neg(nu_phi2)))
check("C1 phi1, phi2 basic", central(Z1, nu_phi1) and central(Z3, nu_phi2))
# f2 is defined over Q: equivariant (commutes with c = -1) trivially; f2(Z(G2)) not central:
check("C1 f2 does not preserve centres", not in_span(Z3, mat(f2, (1,))))
comp = nu_add(nu_map(f2, nu_phi1), nu_phi2)
print("nu of composite phi-part f2(phi1)phi2:", comp)
check("C1 COUNTEREXAMPLE: composite phi-part is NOT basic", not central(Z3, comp))
need = nu_add(nu_psi3, nu_neg(nu_map(f2, nu_map(f1, nu_psi1))))   # forced nu_phi for any (phi,g,f2 f1)
check("C1 no basic phi works for f = f2 f1", not central(Z3, need) and need == comp)

# ---------------- CTRL ----------------
f2s = [[1], [1]]                                   # scalar embedding t -> diag(t,t)
check("CTRL scalar f2: composite basic", central(Z3, nu_add(nu_map(f2s, nu_phi1), nu_phi2)))
check("CTRL (H) nu_phi1 = 0: composite basic", central(Z3, nu_add(nu_map(f2, nu_zero(1)), nu_phi2)))

# ---------------- SWEEP ----------------
rng = random.Random(7)
def rand_signs(r): return tuple(rng.choice([-1, 1]) for _ in range(r))
def rand_centre(signs):
    # Gamma-stable saturated sublattice: spanned by random vectors supported in one sign block
    basis = []
    for s in (-1, 1):
        idx = [i for i, t in enumerate(signs) if t == s]
        if idx and rng.random() < 0.7:
            v = [0] * len(signs)
            for i in idx: v[i] = rng.choice([0, 1, 1, 2])
            if any(v): basis.append(tuple(v))
    return basis
def rand_equiv(sd, ss):
    return [[rng.randint(-2, 2) if sd[i] == ss[j] else 0 for j in range(len(ss))] for i in range(len(sd))]
def rand_central_nu(signs, Zb, zero_sum):
    r = len(signs); n_ = nu_zero(r)
    if not Zb: return n_
    def cvec():
        v = zero(r)
        for b in Zb: v = add(v, scal(rng.randint(-2, 2), b))
        return v
    for w in ("inf", "u"):
        v = cvec(); n_[w] = tuple(x if s == 1 else 0 for x, s in zip(v, signs))
    v = cvec(); n_["w0"] = v; n_["w0b"] = c_vec(signs, v)
    if zero_sum:
        tot = zero(r)
        for w in PLACES: tot = add(tot, n_[w])
        # kill the total on the fixed place 'inf' (total is Gamma-invariant, so lies in the +1 block)
        n_["inf"] = add(n_["inf"], neg(tot))
    return n_
stats = {"trials": 0, "nonbasic": 0, "nonbasic_H": 0, "nonbasic_A": 0}
for _ in range(4000):
    s1, s2, s3 = rand_signs(rng.randint(1, 2)), rand_signs(rng.randint(1, 3)), rand_signs(rng.randint(2, 4))
    Zb1, Zb2, Zb3 = rand_centre(s1), rand_centre(s2), rand_centre(s3)
    F1, F2 = rand_equiv(s2, s1), rand_equiv(s3, s2)
    H = rng.random() < 0.3
    p1 = rand_central_nu(s1, Zb1, False)
    q1 = nu_zero(len(s2)) if H else rand_central_nu(s2, Zb2, True)
    p2 = nu_add(nu_map(F1, p1), q1)
    q2 = nu_zero(len(s3)) if H else rand_central_nu(s3, Zb3, True)
    p3 = nu_add(nu_map(F2, p2), q2)
    if not (central(Zb2, p2) and central(Zb3, p3)):
        continue                                   # objects 2/3 not basic: not in RSD
    assert invariant(s2, p2) and invariant(s3, p3) and sum_zero(q1) and sum_zero(q2)
    stats["trials"] += 1
    comp = nu_add(nu_map(F2, q1), q2)
    basic = central(Zb3, comp)
    check("SWEEP basic <=> f2 nu_phi1 central", basic == central(Zb3, nu_map(F2, q1)))
    check("SWEEP basic <=> f2 f1 nu_psi1 central", basic == central(Zb3, nu_map(F2, nu_map(F1, p1))))
    A = all(in_span(Zb3, mat(F2, b)) for b in Zb2)
    if not basic:
        stats["nonbasic"] += 1
        if H: stats["nonbasic_H"] += 1
        if A: stats["nonbasic_A"] += 1
print("sweep:", stats)
check("SWEEP some valid trials", stats["trials"] > 200)
check("SWEEP composition leaves basic locus in general", stats["nonbasic"] > 0)
check("SWEEP never under (H) nu_phi = 0", stats["nonbasic_H"] == 0)
check("SWEEP never under (A) f(Z(G2)) in Z(G3)", stats["nonbasic_A"] == 0)

if fails:
    print("FAILED:", sorted(set(fails))); sys.exit(1)
print("OK: paper's RSD composition is not closed (U(1) -> definite U(2) counterexample); "
      "closed under (H) nu_phi = 1 and under (A) centre-preserving f.")
