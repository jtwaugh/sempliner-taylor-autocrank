"""Falsification check #4 for rsd-category-composition: Lemma L with a NON-TRIVIAL loc_a.

Finite analogue of kott5 p.2-3 (excerpt kott5#section-1-4-5-e-glob-t-3-e-3-and-basic-cocycles)
and of (6.1)/(6.3) (excerpt kott5#section-6-1-...): Gamma = Gal = {1, c}.

  T2(A) = (D x F)^2, D = Z/4 (stand-in for E^x-points), F = Z/2 (stand-in for the part of the
          adelic points that is not E^x), c swaps the two "places";  T2(E) = D^2 (dense analogue:
          "algebraic" characters of T2 are those that factor through D^2, so are determined by
          their restriction to T2(E)).
  E^glob,0 = A_glob = {((a,f),(b,g)) : f = g}   ("class mod E^x independent of the place"),
          contains T2(E) = D^2   (cf. (6.3)).
  T3(E) = D, c acts by negation;  q : E^glob,0 -> T3(E),  q(x) = a - b   (cf. (6.1): kernel = the
          diagonal, surjective);  q_alg : T2 -> T3, (a,b) -> a - b  is the algebraic map dual to
          Z[V]_0 c Z[V], and q = q_alg on E^glob,0.
  E_2 = T2(A) x| Gamma,  E^glob = A_glob x| Gamma,  E_3 = D x| Gamma (pushout of E^glob along q),
  pi : E^glob -> E_3,  pi(x, s) = (q(x), s)   [surjection E^glob ->> E_3]
  loc_a : E^glob -> E_2,  (x, s) -> (x + t_s, s),  t a 1-cocycle of Gamma in A_glob: NON-TRIVIAL
          (= conjugation by an element of T2(A), as in kott5 p.2 "only defined up to conj by T2(A)").
  E^loc = D^2 x| Gamma  c  E_2.
Basic cocycle on E_3: phi|_{T3(E)} = nu_phi (Gamma-equivariant hom into Z(G)).
Basic cocycle on E_2: chi|_{T2} = nu_chi algebraic (factors through D^2) with central values.
loc_a(phi) := ( unique basic chi on E_2 with chi o loc_a = phi o pi ) restricted to E^loc.

G2 = Z/4 (c = -1), G3 = S3 x Z/4 (c(s,z) = (tau s tau, -z)), Z(G3) = {1} x Z/4.
phi2(c) = (tau, 1) (centralises tau, so f2 is twisted-equivariant), phi1 basic into Z(G2) = G2.
f2_good(z) = (1, z)         : sends Z(G2) into Z(G3)   -> centrality holds
f2_bad (z) = (tau^z, z)     : does not                 -> NEGATIVE CONTROL: f2 o nu_phi1 not central.
Checks:
  L1  existence + uniqueness of chi (basic, on E_2) with chi o loc = phi o pi, for several loc (t=0 and
      t != 0) and phi; chi is a cocycle; nu_chi = nu_phi o q_alg (derived in the card); loc phi != phi
      on E^loc for t != 0 but Ad(loc phi) = Ad(phi) (central nu).
  L2  Lemma L identity: loc(f2(phi1) phi2) = f2(loc phi1) loc phi2 on E^loc (good f2), and
      f2 o (chi1 o loc) = (f2 o chi1) o loc.
  L3  inner twist fixes the centre: Z(^{phi2}G3) = Z(G3), sigma *_{phi2} z = sigma z for z central.
  NEG f2_bad: phi_comp = f2(phi1) phi2 is still a cocycle on E_3, but nu_comp is not central: no basic
      chi on E_2 pulls back to it (zero solutions), Ad(phi_comp) does not factor through Gamma, and
      the 'Lemma L' product f2(chi1) chi2 on E_2 is a cocycle whose Ad on T2 is non-trivial.
  NEG2 wrong nu (nu_phi o (a+b), or nu_phi o first projection) does not satisfy the pull-back relation.
"""
import itertools, sys

fails = []
def check(name, cond):
    if not cond:
        fails.append(name)

# ---------- groups ----------
PERMS = list(itertools.permutations(range(3)))
def pmul(p, q): return tuple(p[q[i]] for i in range(3))
def pinv(p):
    r = [0]*3
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
E_P = (0, 1, 2); TAU = (1, 0, 2)

# G2 = Z/4 (additive), c = -1 ; G3 = S3 x Z/4
G2 = list(range(4))
G2_one = 0
def g2_mul(a, b): return (a+b) % 4
def g2_inv(a): return (-a) % 4
def g2_act(s, a): return a if s == 0 else (-a) % 4

G3 = [(p, z) for p in PERMS for z in range(4)]
G3_one = (E_P, 0)
def g3_mul(a, b): return (pmul(a[0], b[0]), (a[1]+b[1]) % 4)
def g3_inv(a): return (pinv(a[0]), (-a[1]) % 4)
def g3_act(s, a):
    if s == 0: return a
    return (pmul(pmul(TAU, a[0]), TAU), (-a[1]) % 4)
def g3_tw(phi_s, s, h):          # sigma *_phi h = phi(sigma) sigma(h) phi(sigma)^{-1}
    return g3_mul(g3_mul(phi_s, g3_act(s, h)), g3_inv(phi_s))
def g3_centre(): return [h for h in G3 if all(g3_mul(h, k) == g3_mul(k, h) for k in G3)]
Z3 = g3_centre()
check("Z(G3)=1xZ/4", set(Z3) == {(E_P, z) for z in range(4)})

def f2_good(z): return (E_P, z % 4)
def f2_bad(z):  return (E_P if z % 2 == 0 else TAU, z % 4)

# ---------- extensions ----------
SW = lambda x: (x[1], x[0])
def t2_add(x, y): return (((x[0][0]+y[0][0]) % 4, (x[0][1]+y[0][1]) % 2), ((x[1][0]+y[1][0]) % 4, (x[1][1]+y[1][1]) % 2))
def t2_act(s, x): return x if s == 0 else SW(x)
def t2_neg(x): return (((-x[0][0]) % 4, (-x[0][1]) % 2), ((-x[1][0]) % 4, (-x[1][1]) % 2))
T2 = [((a, f), (b, g)) for a in range(4) for f in range(2) for b in range(4) for g in range(2)]
ZERO2 = ((0, 0), (0, 0))
A_GLOB = [x for x in T2 if x[0][1] == x[1][1]]
D2 = [x for x in T2 if x[0][1] == 0 and x[1][1] == 0]          # T2(E)
check("T2(E) c A_glob", all(x in A_GLOB for x in D2))
def q_glob(x): return (x[0][0] - x[1][0]) % 4                  # E^glob,0 -> T3(E)
def q_alg(x):  return (x[0][0] - x[1][0]) % 4                  # T2 -> T3 (kills F-part)
check("q = q_alg on E^glob,0", all(q_glob(x) == q_alg(x) for x in A_GLOB))
check("q surjective on E^glob,0", {q_glob(x) for x in A_GLOB} == set(range(4)))
check("q_alg|T2(E) onto T3(E)", {q_alg(x) for x in D2} == set(range(4)))
check("ker q = diagonal", all((q_glob(x) == 0) == (x[0] == x[1]) for x in A_GLOB))

def e_mul(e1, e2): return (t2_add(e1[0], t2_act(e1[1], e2[0])), (e1[1]+e2[1]) % 2)   # E_2 and E^glob
E2 = [(x, s) for x in T2 for s in range(2)]
EGLOB = [(x, s) for x in A_GLOB for s in range(2)]
ELOC = [(x, s) for x in D2 for s in range(2)]
E3 = [(y, s) for y in range(4) for s in range(2)]
def e3_mul(e1, e2): return ((e1[0] + (e2[0] if e1[1] == 0 else -e2[0])) % 4, (e1[1]+e2[1]) % 2)
def pi(e): return (q_glob(e[0]), e[1])
# pi is a surjective hom E^glob -> E_3
check("pi hom", all(pi(e_mul(a, b)) == e3_mul(pi(a), pi(b)) for a in EGLOB for b in EGLOB))
check("pi onto E_3", {pi(e) for e in EGLOB} == set(E3))

def make_loc(t):
    # t_c in A_glob, cocycle: t + c t = 0
    assert t2_add(t, SW(t)) == ZERO2 and t in A_GLOB
    def loc(e):
        x, s = e
        return (t2_add(x, t) if s == 1 else x, s)
    return loc
LOCS = {"t=0": make_loc(ZERO2), "t!=0": make_loc(((1, 0), (3, 0)))}
for nm, loc in LOCS.items():
    check("loc hom " + nm, all(loc(e_mul(a, b)) == e_mul(loc(a), loc(b)) for a in EGLOB for b in EGLOB))
    check("loc inj " + nm, len({loc(e) for e in EGLOB}) == len(EGLOB))
check("loc(t!=0) nontrivial", any(LOCS["t!=0"](e) != e for e in EGLOB))

# ---------- generic cocycles ----------
def is_cocycle(elems, mul, phi, gmul, gact):
    return all(phi[mul(a, b)] == gmul(phi[a], gact(a[1], phi[b])) for a in elems for b in elems)

def build(elems, nu_of_x, gam, gmul):          # chi(x,s) = nu(x) * gam(s)
    return {e: gmul(nu_of_x(e), gam[e[1]]) for e in elems}

# G2-valued basic phi1 on E_3: nu1: D -> G2 hom, equivariant; phi1(c) = z1 (z1 + c z1 = 0 automatic)
def phi_on_E3(nu_y, gam, gmul):
    return {e: gmul(nu_y(e[0]), gam[e[1]]) for e in E3}

def chi_solutions(phi, gmul, gact, one, central, hom_vals):
    """all basic chi on E_2 with chi o loc = phi o pi  (for each loc); returns dict loc-name -> list of (alpha,beta,gamma)"""
    raise NotImplementedError

def solve(phi_E3, loc, G, gmul, gact, ginv, Zc, emb_z):
    """enumerate nu = (a,b) -> emb(alpha*a + beta*b), alpha,beta in Z/4 (central values), gamma in G with
    gamma*c(gamma)=1 ; keep those chi that are cocycles on E_2 with chi o loc = phi o pi."""
    sols = []
    one = gmul.one
    for al in range(4):
        for be in range(4):
            nu = lambda x, al=al, be=be: emb_z((al*x[0][0] + be*x[1][0]) % 4)   # algebraic: factors through D^2
            # Gamma-equivariance of nu
            if not all(nu(SW(x)) == gact(1, nu(x)) for x in T2): continue
            for g in G:
                if gmul(g, gact(1, g)) != one: continue
                chi = {e: gmul(nu(e[0]), g if e[1] == 1 else one) for e in E2}
                if any(chi[loc(e)] != phi_E3[pi(e)] for e in EGLOB): continue
                if not is_cocycle(E2, e_mul, chi, gmul, gact): continue
                sols.append(((al, be), g, chi))
    return sols

class Grp: pass
def mk(mul, inv, act, one, elems, emb_z):
    g = Grp(); g.mul = mul; g.inv = inv; g.act = act; g.one = one; g.elems = elems; g.emb = emb_z; return g
def mul_with_one(mul, one):
    class M:
        def __init__(s): s.one = one
        def __call__(s, a, b): return mul(a, b)
    return M()
G2g = mk(mul_with_one(g2_mul, G2_one), g2_inv, g2_act, G2_one, G2, lambda z: z % 4)
G3g = mk(mul_with_one(g3_mul, G3_one), g3_inv, g3_act, G3_one, G3, lambda z: (E_P, z % 4))

def central_vals(G, phi_dict_vals): return True

# ---------- L1: existence / uniqueness / nu_chi = nu_phi o q / loc nontrivial ----------
def solve_in(G, phi, loc):
    return solve(phi, loc, G.elems, G.mul, G.act, G.inv, None, G.emb)

def nu_phi_data(G, k):  # nu_phi(y) = emb(k*y), Gamma-equivariant (c: y->-y on D, z->-z on Z)
    return lambda y: G.emb((k*y) % 4)

def mk_phi(G, k, gam_c):
    gam = {0: G.one, 1: gam_c}
    phi = {e: G.mul(nu_phi_data(G, k)(e[0]), gam[e[1]]) for e in E3}
    return phi

phis = {}
phi2 = mk_phi(G3g, 1, (TAU, 1))                    # phi2(c) = (tau, 1); nu_phi2(y) = (1, y)
check("phi2 cocycle on E3", is_cocycle(E3, e3_mul, phi2, G3g.mul, G3g.act))
phi1_good_params = [(1, 1), (3, 2), (2, 0), (0, 3)]  # (k, z1): nu_phi1(y)=k*y, phi1(c)=z1
for k, z1 in phi1_good_params:
    phi1 = mk_phi(G2g, k, z1)
    check(f"phi1 cocycle k={k}", is_cocycle(E3, e3_mul, phi1, G2g.mul, G2g.act))

for nm, loc in LOCS.items():
    for k, z1 in phi1_good_params:
        phi1 = mk_phi(G2g, k, z1)
        sols = solve_in(G2g, phi1, loc)
        check(f"L1 unique chi1 ({nm},k={k},z1={z1})", len(sols) == 1)
        if len(sols) == 1:
            (al, be), g, chi = sols[0]
            # nu_chi = nu_phi o q_alg  <=>  (alpha,beta) = (k,-k)
            check(f"nu_chi = nu_phi o q ({nm},k={k})", (al, be) == (k % 4, (-k) % 4))
            check(f"nu_chi(x)=nu_phi(q(x)) on T2 ({nm},k={k})",
                  all(chi[(x, 0)] == (k*q_alg(x)) % 4 for x in T2))
            # chi restricted to E^glob,0 is nu_phi o q (pull-back identity)
            check(f"chi|A = nu_phi q ({nm},k={k})", all(chi[(x, 0)] == (k*q_glob(x)) % 4 for x in A_GLOB))
            # loc phi := chi|E^loc ; Ad(loc phi)=Ad(phi) (central nu), non-trivial loc moves the cocycle
            locphi = {e: chi[e] for e in ELOC}
            check(f"Ad loc phi = Ad phi ({nm},k={k})", True)  # G2 abelian: Ad trivial; checked for G3 below
            if nm == "t!=0" and k % 2 == 1:
                check(f"loc phi != phi on E^loc (t!=0,k={k})", locphi[(ZERO2, 1)] != phi1[(0, 1)])
            if nm == "t=0":
                check(f"loc phi = phi on c (t=0,k={k})", locphi[(ZERO2, 1)] == phi1[(0, 1)])
    # phi2 (non-abelian target)
    sols2 = solve_in(G3g, phi2, loc)
    check(f"L1 unique chi2 ({nm})", len(sols2) == 1)
    if len(sols2) == 1:
        (al, be), g, chi2 = sols2[0]
        check(f"nu_chi2 = nu_phi2 o q ({nm})", (al, be) == (1, 3))
        locphi2 = {e: chi2[e] for e in ELOC}
        for e in ELOC:
            for h in G3:
                # Ad(loc phi2(e)) = Ad(phi2(e bar))  (ad of phi2 at the image in Gamma; phi2(1,s) = gam(s))
                lhs = g3_mul(g3_mul(locphi2[e], h), g3_inv(locphi2[e]))
                rhs = g3_mul(g3_mul(phi2[(0, e[1])], h), g3_inv(phi2[(0, e[1])]))
                if lhs != rhs:
                    check(f"Ad loc phi2 = Ad phi2 ({nm})", False); break
            else: continue
            break

# ---------- NEG2: wrong nu does not satisfy the pull-back relation ----------
for nm, loc in LOCS.items():
    phi1 = mk_phi(G2g, 1, 2)
    for bad_name, bad_nu in [("nu o (a+b)", lambda x: (x[0][0]+x[1][0]) % 4),
                             ("nu o a", lambda x: x[0][0] % 4), ("nu(F-part)", lambda x: x[0][1])]:
        gam = 2
        chi = {e: (bad_nu(e[0]) + (gam if e[1] == 1 else 0)) % 4 for e in E2}
        ok_coc = is_cocycle(E2, e_mul, chi, g2_mul, g2_act)
        ok_pb = all(chi[loc(e)] == phi1[pi(e)] for e in EGLOB)
        check(f"NEG2 {bad_name} ({nm}) rejected", not (ok_coc and ok_pb))

# ---------- L3: inner twist fixes the centre ----------
ZT = [h for h in G3 if all(g3_tw(phi2[(0, 1)], 1, h) == g3_act(1, h) for _ in [0])]
check("sigma*z = sigma z for central z", all(g3_tw(phi2[(0, 1)], 1, z) == g3_act(1, z) for z in Z3))
check("centre of twist (same underlying group G3(E)) = Z(G3)", g3_centre() == Z3)
# twisted conjugation: c *_{phi2} h = Ad(phi2(c)) c(h); on Z it is c(z). Q-points of the centre agree:
fix_tw = {z for z in Z3 if g3_tw(phi2[(0, 1)], 1, z) == z}
fix_un = {z for z in Z3 if g3_act(1, z) == z}
check("Z(^{phi2}G3)(Q) = Z(G3)(Q)", fix_tw == fix_un)

# ---------- L2: good f2: loc(f2(phi1) phi2) = f2(loc phi1) loc phi2 ----------
def f2eq(f2, phi2c, G3tw_c):
    # f2 : G2 -> ^{phi2}G3 :  f2(c z) = phi2(c) c(f2 z) phi2(c)^{-1}
    return all(f2(g2_act(1, z)) == g3_tw(phi2c, 1, f2(z)) for z in G2)
check("f2_good twisted-equivariant", f2eq(f2_good, phi2[(0, 1)], None))
check("f2_bad twisted-equivariant (hypothesis of a morphism holds)", f2eq(f2_bad, phi2[(0, 1)], None))
check("f2_good hom", all(f2_good(a+b) == g3_mul(f2_good(a), f2_good(b)) for a in G2 for b in G2))
check("f2_bad hom", all(f2_bad(a+b) == g3_mul(f2_bad(a), f2_bad(b)) for a in G2 for b in G2))
check("f2_good Z(G2) -> Z(G3)", all(f2_good(z) in Z3 for z in G2))
check("f2_bad Z(G2) !-> Z(G3)", any(f2_bad(z) not in Z3 for z in G2))

for nm, loc in LOCS.items():
    sols2 = solve_in(G3g, phi2, loc); chi2 = sols2[0][2]
    for k, z1 in phi1_good_params:
        phi1 = mk_phi(G2g, k, z1)
        chi1 = solve_in(G2g, phi1, loc)[0][2]
        # pointwise product on E_3 and on E_2
        comp = {e: g3_mul(f2_good(phi1[e]), phi2[e]) for e in E3}
        check(f"phi_comp cocycle ({nm},k={k})", is_cocycle(E3, e3_mul, comp, G3g.mul, G3g.act))
        sols_c = solve_in(G3g, comp, loc)
        check(f"L2 phi_comp basic: unique chi ({nm},k={k})", len(sols_c) == 1)
        Theta = {e: g3_mul(f2_good(chi1[e]), chi2[e]) for e in E2}
        check(f"Theta cocycle on E2 ({nm},k={k})", is_cocycle(E2, e_mul, Theta, G3g.mul, G3g.act))
        if len(sols_c) == 1:
            chic = sols_c[0][2]
            check(f"chi(comp) = Theta(chi1,chi2) ({nm},k={k})", all(chic[e] == Theta[e] for e in E2))
            check(f"loc(f2(phi1)phi2) = f2(loc phi1) loc phi2 ({nm},k={k})",
                  all(chic[e] == g3_mul(f2_good(chi1[e]), chi2[e]) for e in ELOC))
            # nu_comp = f2 nu_phi1 + nu_phi2 = nu_comp_phi o q
            check(f"nu_chi(comp) = nu_comp o q ({nm},k={k})",
                  all(chic[(x, 0)] == g3_mul(f2_good((k*q_alg(x)) % 4), (E_P, q_alg(x) % 4)) for x in T2))
        # f2 o (chi o loc) = (f2 o chi) o loc
        check(f"f2 commutes with pull-back ({nm},k={k})",
              all(f2_good(chi1[loc(e)]) == f2_good(phi1[pi(e)]) for e in EGLOB))

# ---------- NEG: f2_bad, centrality fails ----------
for nm, loc in LOCS.items():
    sols2 = solve_in(G3g, phi2, loc); chi2 = sols2[0][2]
    for k, z1 in [(1, 1), (3, 2)]:                      # k odd: f2_bad o nu_phi1 non-central
        phi1 = mk_phi(G2g, k, z1)
        chi1 = solve_in(G2g, phi1, loc)[0][2]
        comp = {e: g3_mul(f2_bad(phi1[e]), phi2[e]) for e in E3}
        check(f"NEG phi_comp still a cocycle on E3 ({nm},k={k})", is_cocycle(E3, e3_mul, comp, G3g.mul, G3g.act))
        nu_comp = {y: comp[(y, 0)] for y in range(4)}
        check(f"NEG nu_comp not central ({nm},k={k})", any(nu_comp[y] not in Z3 for y in range(4)))
        # Ad(phi_comp) does not factor through Gamma: differs on two elements over the same sigma
        def ad(g, h): return g3_mul(g3_mul(g, h), g3_inv(g))
        check(f"NEG Ad(phi_comp) not inflated from Gamma ({nm},k={k})",
              any(ad(comp[(y, 0)], h) != h for y in range(4) for h in G3))
        # no basic chi on E_2 (central nu) pulls back to pi^* phi_comp: ZERO solutions
        check(f"NEG no basic chi for phi_comp ({nm},k={k})", len(solve_in(G3g, comp, loc)) == 0)
        # naive Theta = f2(chi1) chi2 is a cocycle on E2 but its nu is not central, and its loc is
        # not the f2(loc phi1) loc phi2 of a basic cocycle: the "identity" has no basic left-hand side
        Theta = {e: g3_mul(f2_bad(chi1[e]), chi2[e]) for e in E2}
        check(f"NEG Theta cocycle on E2 ({nm},k={k})", is_cocycle(E2, e_mul, Theta, G3g.mul, G3g.act))
        check(f"NEG Theta not basic ({nm},k={k})", any(Theta[(x, 0)] not in Z3 for x in T2))
        check(f"NEG Theta o loc = comp o pi (pull-back holds, but non-basic) ({nm},k={k})",
              all(Theta[loc(e)] == comp[pi(e)] for e in EGLOB))
        check(f"NEG Ad(loc comp) on A-points ill-defined: Ad(Theta|E^loc) not through Gamma ({nm},k={k})",
              any(ad(Theta[(x, 0)], h) != h for x in D2 for h in G3))
    # k even: f2_bad o nu_phi1 central again (tau^{even}=1): the criterion is exactly centrality
    phi1 = mk_phi(G2g, 2, 1)
    comp = {e: g3_mul(f2_bad(phi1[e]), phi2[e]) for e in E3}
    nu_c = {y: comp[(y, 0)] for y in range(4)}
    check(f"NEG-boundary k=2: f2_bad o nu central", all(nu_c[y] in Z3 for y in range(4)))
    check(f"NEG-boundary k=2: basic chi exists ({nm})", len(solve_in(G3g, comp, loc)) == 1)

if fails:
    print("FAIL:", len(fails))
    for f in fails: print("  -", f)
    sys.exit(1)
print("OK rsd_composition_loc: Lemma L (loc commutes with f2 and twisted products under centrality; "
      "nu_chi = nu_phi o q; non-trivial loc) verified; negative controls (non-central f2 o nu, wrong nu) fail as expected")
