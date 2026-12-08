"""Falsification check for the pushout / coefficient bookkeeping in part (3) (Lemma 7.2, kott5 p.73) of
kott/cor-cocycle-twist, where E^glob,0, E^loc,0 and T_{2,E}(A_E) are DIFFERENT groups.

Model (additive notation), Gamma = S3, p = 5:
  M2 = F_5[3 pts]             stands for T_{2,E}(A_E)   (beta takes values here)
  M3 = sum-zero submodule     stands for T_{3,E}(E); pi : M2 -> M3 equivariant projection (kernel = diagonal G_m)
  M_glob = M3                 stands for E^glob,0 (here already inside M2; pi restricted is the map to T_3(E))
  alpha_glob in Z^2(Gamma, M3), beta : Gamma -> M2 (NOT valued in M3),
  alpha_loc := (^{beta^-1}) alpha_glob in Z^2(Gamma, M2)  (so alpha_glob = ^beta alpha_loc in M2),
  chi : M3 -> T arbitrary F_5-linear (NOT Gamma-equivariant), nu_2 = chi o pi : M2 -> T.
  E_3 = E_{alpha_glob}; E_2 = E_{alpha_loc} (over M2); loc_a = i_{beta^-1} o f where f : E_{alpha_glob}(M3)
  -> E_{alpha_glob}(M2) is the pushout (inclusion), i.e. loc_a(a, s) = (a - beta(s), s).
Tested, for every sample:
  (A) f is a homomorphism and cor_{f alpha} nu_2 o f = cor_alpha (nu_2|M3)  (cor commutes with pushout);
  (B) psi := ^b cor_{alpha_loc}(nu_2), b = - sum eta^{-1} chi(pi beta(eta)), is a 1-cocycle on E_2;
  (C) psi o loc_a = cor_{alpha_glob}(chi) on E_3   (so psi = loc_a cor_glob(chi), Lemma 7.2, using loc_a^* injective);
  (D) control: the opposite sign of b fails (C).
beta is deliberately NOT M3-valued, so alpha_loc is not M3-valued and chi enters only through chi o pi.
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(5)
p = 5
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
sgn = lambda g: 1 if sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2 == 0 else -1
M2 = perm_module(S3, p, lambda g: g)
Tsgn = Module(S3, p, 1, {g: [[sgn(g) % p]] for g in S3})
Tperm = perm_module(S3, p, lambda g: g)
inv3 = pow(3, -1, p)
def pi(x):
    s = (sum(x) * inv3) % p
    return tuple((xi - s) % p for xi in x)
in_M3 = lambda x: sum(x) % p == 0
Z2 = z2_basis_mod_p(M2, p)
e0 = identity(S3)

def lin(nu, a):
    return tuple(sum(nu[i][j] * a[j] for j in range(len(a))) % p for i in range(len(nu)))

def mulE(al, x, y):
    (a1, g1), (a2, g2) = x, y
    return (M2.add(M2.add(a1, M2.act(g1, a2)), al[(g1, g2)]), pmul(g1, g2))

def cor(T, al, nu):
    """cor_alpha nu on symbols (a, s) = iota(a) e(s) (a in the coefficient module, here M2-coordinates)."""
    def phi(x):
        a, s = x
        tot = T.zero
        for eta in S3:
            tot = T.add(tot, T.act(pinv(eta), lin(nu, M2.act(eta, a))))
            tot = T.add(tot, T.act(pinv(eta), lin(nu, al[(eta, s)])))
        return tot
    return phi

def twist(al, beta):
    return {(g, h): M2.sub(M2.sub(M2.add(al[(g, h)], beta[pmul(g, h)]), beta[g]), M2.act(g, beta[h]))
            for g in S3 for h in S3}

def run(name, T, trials=3):
    signbroke = False
    for _ in range(trials):
        raw = random_z2(M2, p, rng, Z2)
        a_glob = {k: pi(v) for k, v in raw.items()}            # valued in M3
        beta = {g: M2.rand(rng) for g in S3}
        while all(in_M3(beta[g]) for g in S3):
            beta = {g: M2.rand(rng) for g in S3}
        mbeta = {g: M2.neg(beta[g]) for g in S3}
        a_loc = twist(a_glob, mbeta)                            # alpha_loc, valued in M2
        check(twist(a_loc, beta) == a_glob, f"{name}: ^beta alpha_loc = alpha_glob")
        check(any(not in_M3(v) for v in a_loc.values()), f"{name}: alpha_loc not M3-valued (model nondegenerate)")
        chi = [[rng.randrange(p) for _ in range(3)] for _ in range(T.d)]   # linear on coordinates, used only via pi
        nu2 = lambda x: lin(chi, pi(x))                          # chi o pi on M2
        nu2m = [[sum(chi[i][k] * (1 if k == j else 0) for k in range(3)) for j in range(3)] for i in range(T.d)]
        # matrix of chi o pi
        Pm = [[((1 if i == j else 0) - inv3) % p for j in range(3)] for i in range(3)]
        nu2m = [[sum(chi[r][k] * Pm[k][j] for k in range(3)) % p for j in range(3)] for r in range(T.d)]
        check(all(lin(nu2m, x) == nu2(x) for x in M2.elements()), f"{name}: matrix of chi o pi")
        E3 = [(a, s) for a in M2.elements() if in_M3(a) for s in S3]
        E2 = [(a, s) for a in M2.elements() for s in S3]
        S2 = rng.sample(E2, 40)
        S3s = rng.sample(E3, 40)
        # (A) pushout compatibility (f = inclusion on coordinates)
        cor_glob_M3 = cor(T, a_glob, nu2m)       # cor_{alpha_glob}(nu_2|M3): only M3-values of alpha_glob, a in M3
        cor_glob_M2 = cor(T, a_glob, nu2m)       # same formula in the M2 model: cor_{f alpha}(nu_2)
        check(all(cor_glob_M3(x) == cor_glob_M2(x) for x in E3), f"{name}: (A) trivial coordinate agreement")
        check(all(in_M3(a) for (a, s) in E3) and all(in_M3(v) for v in a_glob.values()), f"{name}: E_3 symbols in M3")
        check(all(mulE(a_glob, x, y)[0] in {z for z in M2.elements() if in_M3(z)} for x in S3s for y in S3s),
              f"{name}: E_3 closed under product")
        # cor_{alpha_glob}(nu_2|M3) is a cocycle on E_3 (part (1))
        check(all(cor_glob_M3(mulE(a_glob, x, y)) == T.add(cor_glob_M3(x), T.act(x[1], cor_glob_M3(y))) for x in S3s for y in S3s),
              f"{name}: cor_glob cocycle on E_3")
        # (B) psi cocycle on E_2
        Phi = cor(T, a_loc, nu2m)
        b = T.zero
        for eta in S3:
            b = T.sub(b, T.act(pinv(eta), nu2(beta[eta])))
        cob = lambda bb: (lambda x: T.sub(T.add(bb, Phi(x)), T.act(x[1], bb)))
        psi = cob(b)
        check(all(psi(mulE(a_loc, x, y)) == T.add(psi(x), T.act(x[1], psi(y))) for x in S2 for y in S2), f"{name}: (B) psi cocycle on E_2")
        # (C) psi o loc_a = cor_glob(chi) on E_3; loc_a(a, s) = (a - beta(s), s)
        loc_a = lambda x: (M2.sub(x[0], beta[x[1]]), x[1])
        check(all(loc_a(mulE(a_glob, x, y)) == mulE(a_loc, loc_a(x), loc_a(y)) for x in S3s for y in S3s), f"{name}: loc_a hom E_3 -> E_2")
        check(all(psi(loc_a(x)) == cor_glob_M3(x) for x in E3), f"{name}: (C) psi o loc_a = cor_glob(chi)")
        psi_bad = cob(T.neg(b))
        if any(psi_bad(loc_a(x)) != cor_glob_M3(x) for x in E3):
            signbroke = True
        # injectivity-type sanity in the model: loc_a^* on cocycles of E_2 of the form cob(c)Phi: distinct b give distinct pullbacks
    print(f"{name}: opposite-sign b broke (C): {signbroke}")
    return signbroke

r = [run("S3/F5, T=sign", Tsgn), run("S3/F5, T=perm", Tperm, trials=2)]
check(any(r), "sign control never fired")
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
