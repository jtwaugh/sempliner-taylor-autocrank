"""Falsification check for kott/cor-isomorphisms-tori: descent of cor_alpha to Gamma-coinvariants,
and independence of alpha within a twist class, up to coboundary, on finite models.

Model (additive): Gamma finite, M finite F_p[Gamma]-module (stands for E^0 / T_{3,E}(E) / prod_w E_w^x),
alpha in Z^2(Gamma, M), E_alpha as in sec. 3.2, T a finite F_p[Gamma]-module, nu: M -> T an F_p-linear map
(NOT assumed equivariant: it stands for chi in Hom(T_{3,E},T)).  Gamma acts on nu by (sigma nu)(x)=sigma nu(sigma^-1 x).
  cor_alpha nu (e(tau)) = sum_eta eta^-1 nu(alpha(eta,tau)),   cor_alpha nu (iota a) = sum_eta eta^-1 nu(eta a).

Tested (exact identities, then 'cohomologous' by brute force search for b in T):
 (D1) DESCENT: cor_alpha(sigma nu) = ^{B_sigma} cor_alpha(nu) with B_sigma = sum_theta theta^-1 nu(alpha(sigma^-1, sigma theta)).
 (D2) hence cor_alpha(sigma nu) ~ cor_alpha(nu) (cohomologous) for all sigma.
 (D3) the restriction of cor_alpha nu to M is Gamma-equivariant (algebraicity/basic condition N for abelian G).
 (I1) INDEPENDENCE OF alpha: for gamma in C^1(Gamma,M), i_gamma^* cor_{^gamma alpha} nu ~ cor_alpha nu.
 (I2) cor_alpha is additive in nu (so it descends to a homomorphism on coinvariants).
Negative controls (must fire for some data):
 (N1) comparing cor_alpha(nu o sigma^-1) (conjugating the source only, no sigma on T) with cor_alpha(nu): NOT cohomologous in general.
 (N2) comparing i_gamma^* cor_{^gamma alpha}(nu') for an unrelated nu' with cor_alpha(nu): NOT cohomologous in general.
 (N3) cor_alpha(nu) is not Gamma-equivariant on M if the inner eta is dropped from the restriction.
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(2024)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def mul(M, al, x, y):
    (a1, g1), (a2, g2) = x, y
    return (M.add(M.add(a1, M.act(g1, a2)), al[(g1, g2)]), pmul(g1, g2))

def twist2(M, al, beta):
    return {(g, h): M.sub(M.sub(M.add(al[(g, h)], beta[pmul(g, h)]), beta[g]), M.act(g, beta[h]))
            for g in M.G for h in M.G}

def lin(nu, a, p):
    return tuple(sum(nu[i][j] * a[j] for j in range(len(a))) % p for i in range(len(nu)))

def conj_nu(M, T, nu, sig, p):
    """(sigma nu)(x) = sigma nu(sigma^-1 x), returned as a function."""
    return lambda x: T.act(sig, lin(nu, M.act(pinv(sig), x), p))

def cor(M, T, al, nu_fn, inner=True):
    G = M.G
    def res(a):
        t = T.zero
        for eta in G:
            t = T.add(t, T.act(pinv(eta), nu_fn(M.act(eta, a) if inner else a)))
        return t
    def onE(s):
        t = T.zero
        for eta in G:
            t = T.add(t, T.act(pinv(eta), nu_fn(al[(eta, s)])))
        return t
    return lambda x: T.add(res(x[0]), onE(x[1]))

def cob(T, b, phi):
    return lambda x: T.sub(T.add(b, phi(x)), T.act(x[1], b))

def cohomologous(T, E, phi1, phi2):
    return any(all(phi1(x) == cob(T, b, phi2)(x) for x in E) for b in T.elements())

def run(name, M, T, p, trials=4):
    G = M.G
    Z2 = z2_basis_mod_p(M, p)
    E = [(a, g) for a in M.elements() for g in G]
    fired = {"N1": False, "N2": False, "N3": False}
    for _ in range(trials):
        nu = [[rng.randrange(p) for _ in range(M.d)] for _ in range(T.d)]
        nu_fn = lambda x, nu=nu: lin(nu, x, p)
        al = random_z2(M, p, rng, Z2)
        phi = cor(M, T, al, nu_fn)
        # (D3) restriction to M is equivariant; (N3) dropping inner eta breaks it
        e1 = identity(G)
        iota = lambda a: (M.sub(a, al[(e1, e1)]), e1)   # iota(a) = (a - alpha(1,1), 1), cf. ext-uniqueness
        for s in G:
            for a in M.elements():
                check(phi(iota(M.act(s, a))) == T.act(s, phi(iota(a))), f"{name}: D3 equivariance on M")
        badres = cor(M, T, al, nu_fn, inner=False)
        if any(badres(iota(M.act(s, a))) != T.act(s, badres(iota(a))) for s in G for a in M.elements()):
            fired["N3"] = True
        for sig in G:
            nus = conj_nu(M, T, nu, sig, p)
            phis = cor(M, T, al, nus)
            # (D1) exact formula with B_sigma
            B = T.zero
            for th in G:
                B = T.add(B, T.act(pinv(th), nu_fn(al[(pinv(sig), pmul(sig, th))])))
            check(all(phis(x) == cob(T, B, phi)(x) for x in E), f"{name}: D1 cor(sigma nu) = ^B cor(nu)")
            # (D2)
            check(cohomologous(T, E, phis, phi), f"{name}: D2 cor(sigma nu) ~ cor(nu)")
            # (N1) conjugate source only
            wrong = lambda x, sig=sig: nu_fn(M.act(pinv(sig), x))
            if not cohomologous(T, E, cor(M, T, al, wrong), phi):
                fired["N1"] = True
        # (I2) additivity
        nu2 = [[rng.randrange(p) for _ in range(M.d)] for _ in range(T.d)]
        nusum = [[(nu[i][j] + nu2[i][j]) % p for j in range(M.d)] for i in range(T.d)]
        f1, f2, f12 = phi, cor(M, T, al, lambda x: lin(nu2, x, p)), cor(M, T, al, lambda x: lin(nusum, x, p))
        check(all(f12(x) == T.add(f1(x), f2(x)) for x in E), f"{name}: I2 additivity")
        # (I1) independence of alpha within the twist class
        beta = {g: M.rand(rng) for g in G}
        al2 = twist2(M, al, beta)
        phi2 = cor(M, T, al2, nu_fn)
        ib = lambda x: (M.add(x[0], beta[x[1]]), x[1])
        pulled = lambda x: phi2(ib(x))
        check(cohomologous(T, E, pulled, phi), f"{name}: I1 i_gamma^* cor_(^gamma alpha) ~ cor_alpha")
        # (N2) unrelated nu'
        nu3 = [[rng.randrange(p) for _ in range(M.d)] for _ in range(T.d)]
        phi3 = cor(M, T, al2, lambda x: lin(nu3, x, p))
        if not cohomologous(T, E, lambda x: phi3(ib(x)), phi):
            fired["N2"] = True
    print(f"{name}: |E|={len(E)} negative controls fired: {fired}")
    return fired

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
sgn = lambda g: 1 if sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2 == 0 else -1
Mp = perm_module(S3, 3, lambda g: g)
Tsgn = Module(S3, 3, 1, {g: [[sgn(g) % 3]] for g in S3})
Tperm = perm_module(S3, 3, lambda g: g)
res = [run("S3, M=F3[3 pts], T=F3(sign)", Mp, Tsgn, 3),
       run("S3, M=F3[3 pts], T=F3[3 pts]", Mp, Tperm, 3, trials=2)]
V4 = gen_group([(1, 0, 2, 3), (0, 1, 3, 2)])
Mv = perm_module(V4, 2, lambda g: g)
Tv = Module(V4, 2, 2, {g: ([[0, 1], [1, 0]] if g[0] == 1 else [[1, 0], [0, 1]]) for g in V4})
res.append(run("V4, M=F2[4 pts], T=F2^2", Mv, Tv, 2, trials=3))
for k in ("N1", "N2", "N3"):
    check(any(r[k] for r in res), f"negative control {k} never fired")
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
