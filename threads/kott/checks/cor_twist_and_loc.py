"""Falsification check of the cocycle-level formulas of kott5 §4(E) (p.42), Lemma 7.2 (p.73)
and the loc/z_t twist rule (p.16, p.70), on finite models.

Model: Gamma finite group, E^0 = M a finite F_p[Gamma]-module, alpha in Z^2(Gamma, M),
E_alpha as in §3.2; target abelian group T (F_p[Gamma]-module, E_alpha acting through Gamma);
nu : M -> T an arbitrary F_p-linear map (NOT assumed equivariant, like chi : T_{3,E} -> T over E).
Additive notation throughout.

Tested:
 (1) cor_alpha nu, defined by (cor_alpha nu)(e(sigma)) = sum_eta eta^{-1} nu(alpha(eta,sigma)) and
     restricted to M as  sum_eta eta^{-1} o nu o eta,  is a 1-cocycle on E_alpha.
     Negative control: restriction sum_eta eta^{-1} o nu (no inner eta) is NOT a cocycle in general.
 (2) i_beta^*(cor_{^beta alpha} nu) = ^b cor_alpha nu  with b = -sum_eta eta^{-1} nu(beta(eta)),
     where ^b phi(x) = b + phi(x) - xbar.b  (coboundary action).
 (3) Lemma 7.2:  loc_a cor_{alpha^glob}(chi) = ^b cor_{alpha^loc}(chi) with alpha^glob = ^beta alpha^loc,
     loc = i_{beta^{-1}} : E_{alpha^glob} -> E_{alpha^loc}, loc_a(phi) := phi o loc^{-1}.
 (4) loc_{t a}(phi) = ^{nu_phi(t)} loc_a(phi)  where t.beta = ^t beta (p.16 / p.70, z_t = id on representatives).
 (5) sign control: the opposite sign b' = +sum eta^{-1} nu(beta(eta)) fails (2) for some data.
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(11)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def twist2(M, al, beta):
    return {(g, h): M.sub(M.sub(M.add(al[(g, h)], beta[pmul(g, h)]), beta[g]), M.act(g, beta[h]))
            for g in M.G for h in M.G}

def mul(M, al, x, y):
    (a1, g1), (a2, g2) = x, y
    return (M.add(M.add(a1, M.act(g1, a2)), al[(g1, g2)]), pmul(g1, g2))

def linmap(nu, a, p):
    return tuple(sum(nu[i][j] * a[j] for j in range(len(a))) % p for i in range(len(nu)))

def cor(M, T, al, nu, p, inner=True):
    G = M.G
    def res(a):  # restriction to M (a = element of M, embedded as (a,1)-ish symbol)
        tot = T.zero
        for eta in G:
            x = M.act(eta, a) if inner else a
            tot = T.add(tot, T.act(pinv(eta), linmap(nu, x, p)))
        return tot
    def onE(sig):
        tot = T.zero
        for eta in G:
            tot = T.add(tot, T.act(pinv(eta), linmap(nu, al[(eta, sig)], p)))
        return tot
    # element (a, g) = iota(a) e(g)  (see §3.2 model: iota(a) = (a - alpha(1,1), 1))
    return lambda x: T.add(res(x[0]), onE(x[1]))

def is_cocycle_on_E(M, T, al, phi, E):
    return all(phi(mul(M, al, x, y)) == T.add(phi(x), T.act(x[1], phi(y))) for x in E for y in E)

def cob(T, b, phi):
    return lambda x: T.sub(T.add(b, phi(x)), T.act(x[1], b))

def run(name, M, T, p, trials=3):
    G = M.G
    Z2 = z2_basis_mod_p(M, p)
    E = [(a, g) for a in M.elements() for g in G]
    sample = lambda: rng.sample(E, min(len(E), 40))
    neg1 = neg5 = False
    for _ in range(trials):
        nu = [[rng.randrange(p) for _ in range(M.d)] for _ in range(T.d)]
        al = random_z2(M, p, rng, Z2)
        S = sample()
        phi = cor(M, T, al, nu, p)
        check(is_cocycle_on_E(M, T, al, phi, S), f"{name}: cor_alpha nu is a 1-cocycle on E_alpha")
        bad = cor(M, T, al, nu, p, inner=False)
        if not is_cocycle_on_E(M, T, al, bad, S):
            neg1 = True
        # (2) twist identity
        beta = {g: M.rand(rng) for g in G}
        al2 = twist2(M, al, beta)
        phi2 = cor(M, T, al2, nu, p)
        ib = lambda x: (M.add(x[0], beta[x[1]]), x[1])
        b = T.zero
        for eta in G:
            b = T.sub(b, T.act(pinv(eta), linmap(nu, beta[eta], p)))
        lhs = lambda x: phi2(ib(x))
        rhs = cob(T, b, phi)
        check(all(lhs(x) == rhs(x) for x in E), f"{name}: i_beta^* cor_(^beta alpha) nu = ^b cor_alpha nu")
        rhs_bad = cob(T, T.neg(b), phi)
        if any(lhs(x) != rhs_bad(x) for x in E):
            neg5 = True
        # (3) Lemma 7.2 : alpha_loc = al, alpha_glob = ^beta alpha_loc = al2 ; loc = i_{-beta}: E_glob -> E_loc
        mbeta = {g: M.neg(beta[g]) for g in G}
        check(twist2(M, al2, mbeta) == al, f"{name}: ^(beta^-1) alpha_glob = alpha_loc")
        loc = lambda x: (M.add(x[0], mbeta[x[1]]), x[1])
        # loc is a homomorphism E_glob -> E_loc
        check(all(loc(mul(M, al2, x, y)) == mul(M, al, loc(x), loc(y)) for x in S for y in S[:10]), f"{name}: loc hom")
        locinv = ib  # inverse of loc
        corglob = phi2
        loc_a_corglob = lambda x: corglob(locinv(x))   # cocycle on E_loc
        check(all(loc_a_corglob(x) == cob(T, b, phi)(x) for x in E), f"{name}: Lemma 7.2 loc_a cor_glob = ^b cor_loc")
        # (4) loc_{ta}(phi) = ^{nu(t)} loc_a(phi), for phi an algebraic cocycle on E_glob
        t = M.rand(rng)
        tbeta = {g: M.sub(M.add(beta[g], t), M.act(g, t)) for g in G}
        check(twist2(M, al, tbeta) == al2, f"{name}: (alpha_glob, alpha_loc, ^t beta) still in Z")
        g0 = T.rand(rng)
        phiG = cob(T, g0, corglob)   # another algebraic cocycle on E_glob (same nu)
        for ph in (corglob, phiG):
            # nu_phi on M: phi(iota(m)) with iota(m) = (m - alpha(1,1), 1)
            e = identity(G)
            nu_phi = lambda m: T.sub(ph((M.sub(m, al2[(e, e)]), e)), ph((M.sub(M.zero, al2[(e, e)]), e)))
            # sanity: nu_phi is additive
            loc_a = lambda x: ph((M.add(x[0], beta[x[1]]), x[1]))
            loc_ta = lambda x: ph((M.add(x[0], tbeta[x[1]]), x[1]))
            rhs4 = cob(T, nu_phi(t), loc_a)
            check(all(loc_ta(x) == rhs4(x) for x in E), f"{name}: loc_(ta)(phi) = ^nu(t) loc_a(phi)")
    print(f"{name}: |E|={len(E)} negative control (no inner eta) broke cocycle: {neg1}; opposite-sign b broke (2): {neg5}")
    return neg1, neg5

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
sgn = lambda g: 1 if sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2 == 0 else -1
Mperm = perm_module(S3, 3, lambda g: g)                      # F_3[V], V = 3 'places' permuted
Tsgn = Module(S3, 3, 1, {g: [[sgn(g) % 3]] for g in S3})
Tperm = perm_module(S3, 3, lambda g: g)
r = [run("S3, M=F3[3 pts], T=F3(sign)", Mperm, Tsgn, 3),
     run("S3, M=F3[3 pts], T=F3[3 pts]", Mperm, Tperm, 3, trials=2)]
V4 = gen_group([(1, 0, 2, 3), (0, 1, 3, 2)])
Mv = perm_module(V4, 2, lambda g: g)
Tv = Module(V4, 2, 2, {g: ([[0, 1], [1, 0]] if g[0] == 1 else [[1, 0], [0, 1]]) for g in V4})
r.append(run("V4, M=F2[4 pts], T=F2^2", Mv, Tv, 2, trials=2))
check(any(x[0] for x in r), "negative control for restriction never fired")
check(any(x[1] for x in r), "sign control never fired")
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
