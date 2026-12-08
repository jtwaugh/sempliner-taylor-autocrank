"""Index/sign check for the transport rules of the special elements b_{a+,v,mu,tau}
(kott5 Lemma 8.10(4) p.95-96, Corollary 8.11 p.96, Lemma 8.12(4),(5) p.97; summary p.5-6, p.21).

Finite model.  G = Gal(E/F) (permutation group), Dv <= G the decomposition group of w0 = w(rho0).
F-linear embeddings rho_g = rho0 o g (g in G);  w(rho_g) = g^{-1} w0 (places = cosets G/Dv);
tau in Aut(Fbar_v/F) is modelled by taubar in G with tau o rho_g = rho_{taubar g}; tau is
'continuous' iff taubar in Dv.  L = X_*(T) = Z[G] (regular lattice), mu_L = rho0^{-1} mu,
rho_g^{-1} mu = g^{-1}.mu_L, rho0^{-1}(tau mu) = taubar.mu_L.  Coefficients A = Z[G] (stand-in for
A_D^x, written additively), t = (t_w) in T_{2,E}(A) = A^{places}, (sigma t)_w = sigma(t_{sigma^{-1} w}).
For lambda in L, x in A:  lambda(x) := lambda (x) x in L (x) A = T(A); G acts diagonally.

Checks (all exact integer arithmetic):
 (1) the chain in the proof of 8.10(4):
       sum_eta eta^{-1}[ (rho^{-1}mu)((pi_w(rho) - pi_w(tau rho))(eta t)) ]   (any fixed rho)
     = sum_rho (rho^{-1}mu)(t_w(rho) - t_w(tau rho))
     = sum_rho rho^{-1}(mu - tau mu)(t_w(rho));
     and independence of the auxiliary rho.
 (2) consistency of Cor 8.11 with 8.10(4)+(2)+(3): b_E - b_D must equal -c(t); both printed
     expressions of Cor 8.11 are checked against -c(t)  (and the p.6 intro formula against +c(t)).
 (3) the correction term c(mu,tau,t) satisfies the same cocycle rule as b (8.12(4)):
       c(mu, tau1 tau2) = c(tau2 mu, tau1) + c(mu, tau2);  and c = 0 for continuous tau (8.12(3)).
 (4) the reindexing step in the proof of 8.12(5).
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fincoh import *

rng = random.Random(5)
fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1; print("FAIL:", m)

def model(G, Dv):
    idxG = {g: i for i, g in enumerate(G)}
    cosets = sorted({frozenset(pmul(g, d) for d in Dv) for g in G}, key=min)
    cidx = {c: i for i, c in enumerate(cosets)}
    def place_of(g):  # w(rho_g) = g^{-1} w0  <-> coset g^{-1} Dv
        return cidx[frozenset(pmul(pinv(g), d) for d in Dv)]
    def act_place(s, w):
        return cidx[frozenset(pmul(s, x) for x in cosets[w])]
    def actZG(s, vec):  # left regular action on Z[G]
        out = [0] * len(G)
        for i, g in enumerate(G):
            out[idxG[pmul(s, g)]] += vec[i]
        return out
    return idxG, cosets, place_of, act_place, actZG

def run(name, G, Dv):
    idxG, cosets, place_of, act_place, actZG = model(G, Dv)
    n = len(G); W = len(cosets)
    e = identity(G)
    def tensor(lam, x):
        return {(i, j): lam[i] * x[j] for i in range(n) for j in range(n) if lam[i] * x[j]}
    def tadd(a, b, sgn=1):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) + sgn * v
        return {k: v for k, v in out.items() if v}
    def tact(s, T):  # diagonal action on Z[G] (x) Z[G]
        out = {}
        for (i, j), v in T.items():
            k = (idxG[pmul(s, G[i])], idxG[pmul(s, G[j])])
            out[k] = out.get(k, 0) + v
        return out
    def vsub(a, b):
        return [x - y for x, y in zip(a, b)]
    def gal_t(s, t):  # (s t)_w = s(t_{s^{-1} w})
        return [actZG(s, t[act_place(pinv(s), w)]) for w in range(W)]
    def c_proof(muL, tb, t, base):
        """sum_eta eta^{-1}[ (rho^{-1} mu)((pi_w(rho)-pi_w(tau rho))(eta t)) ] with rho = rho_base"""
        tot = {}
        lam = actZG(pinv(base), muL)
        w1, w2 = place_of(base), place_of(pmul(tb, base))
        for eta in G:
            et = gal_t(eta, t)
            tot = tadd(tot, tact(pinv(eta), tensor(lam, vsub(et[w1], et[w2]))))
        return tot
    def c_sum(muL, tb, t):
        tot = {}
        for g in G:
            tot = tadd(tot, tensor(actZG(pinv(g), muL), vsub(t[place_of(g)], t[place_of(pmul(tb, g))])))
        return tot
    def c_mu(muL, tb, t):
        tot = {}
        diff = vsub(muL, actZG(tb, muL))
        for g in G:
            tot = tadd(tot, tensor(actZG(pinv(g), diff), t[place_of(g)]))
        return tot
    def cor811_a(muL, tb, t):  # sum_rho (rho^{-1} mu)(t_w(tau rho) / t_w(rho))
        tot = {}
        for g in G:
            tot = tadd(tot, tensor(actZG(pinv(g), muL), vsub(t[place_of(pmul(tb, g))], t[place_of(g)])))
        return tot
    def cor811_b(muL, tb, t):  # sum_rho rho^{-1}(tau mu / mu)(t_w(rho))
        tot = {}
        diff = vsub(actZG(tb, muL), muL)
        for g in G:
            tot = tadd(tot, tensor(actZG(pinv(g), diff), t[place_of(g)]))
        return tot
    def intro_p6(muL, tb, t):  # p.6: b_D = b_E prod (rho^{-1}mu)(t_w(rho)/t_w(tau rho))
        return c_sum(muL, tb, t)
    ncont = 0
    for trial in range(6):
        muL = [rng.randint(-3, 3) for _ in range(n)]
        t = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(W)]
        tb = rng.choice(G)
        c1 = c_proof(muL, tb, t, e)
        c1b = c_proof(muL, tb, t, rng.choice(G))
        c2 = c_sum(muL, tb, t)
        c3 = c_mu(muL, tb, t)
        check(c1 == c2, f"{name}: 8.10(4) chain step (Galois average -> sum over rho)")
        check(c2 == c3, f"{name}: 8.10(4) last reindexing (t_w(tau rho) -> tau mu)")
        check(c1 == c1b, f"{name}: independence of auxiliary rho")
        # (2) Cor 8.11: b_E - b_D = -c
        negc = {k: -v for k, v in c2.items()}
        check(cor811_a(muL, tb, t) == negc, f"{name}: Cor 8.11 first expression = -c(t)")
        check(cor811_b(muL, tb, t) == negc, f"{name}: Cor 8.11 second expression = -c(t)")
        check(intro_p6(muL, tb, t) == c2, f"{name}: p.6 intro formula (b_D = b_E * ...) = +c(t)")
        # (3) cocycle rule and continuity
        tb1, tb2 = rng.choice(G), rng.choice(G)
        lhs = c_sum(muL, pmul(tb1, tb2), t)
        rhs = tadd(c_sum(actZG(tb2, muL), tb1, t), c_sum(muL, tb2, t))
        check(lhs == rhs, f"{name}: c(mu,tau1tau2) = c(tau2 mu,tau1) + c(mu,tau2)")
        dcont = rng.choice(Dv)
        check(c_sum(muL, dcont, t) == {}, f"{name}: c = 0 for continuous tau")
        if c2:
            ncont += 1
        # (4) reindexing in proof of 8.12(5): x = beta(sigma) in T_{2,E}(A)
        x = t
        base = rng.choice(G)
        lam = actZG(pinv(base), muL)
        lhs5 = {}
        for eta in G:
            # eta~^{-1} (rho'^{-1} mu)( eta~( x_w(tau rho' eta) - x_w(rho' eta) ) )
            y = vsub(x[place_of(pmul(pmul(tb, base), eta))], x[place_of(pmul(base, eta))])
            lhs5 = tadd(lhs5, tact(pinv(eta), tensor(lam, actZG(eta, y))))
        rhs5 = {}
        for g in G:
            rhs5 = tadd(rhs5, tensor(actZG(pinv(g), muL), vsub(x[place_of(pmul(tb, g))], x[place_of(g)])))
        check(lhs5 == rhs5, f"{name}: 8.12(5) reindexing")
    # negative control: using w(rho o eta) = eta w(rho) (wrong convention) must break (1) somewhere
    broke = False
    for _ in range(6):
        muL = [rng.randint(-3, 3) for _ in range(n)]
        t = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(W)]
        tb = rng.choice(G)
        def gal_t_bad(s, t):
            return [actZG(s, t[act_place(s, w)]) for w in range(W)]
        tot = {}
        lam = muL
        for eta in G:
            et = gal_t_bad(eta, t)
            tot = tadd(tot, tact(pinv(eta), tensor(lam, vsub(et[place_of(e)], et[place_of(tb)]))))
        if tot != c_sum(muL, tb, t):
            broke = True
    print(f"{name}: |G|={n} |Dv|={len(Dv)} places={W}; nonzero corrections seen {ncont}/6; wrong Galois-action convention detected: {broke}")
    return broke

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
D4 = gen_group([(1, 2, 3, 0), (0, 3, 2, 1)])
C4 = gen_group([(1, 2, 3, 0)])
b = [run("S3, Dv=<(01)>", S3, gen_group([(1, 0, 2)])),
     run("S3, Dv=1", S3, [identity(S3)]),
     run("D4, Dv=<r>", D4, gen_group([(1, 2, 3, 0)])),
     run("D4, Dv=<s>", D4, gen_group([(0, 3, 2, 1)])),
     run("C4, Dv=1", C4, [identity(C4)])]
check(any(b), "negative control never fired")
print("RESULT:", "PASS" if fails == 0 else f"{fails} FAILURES")
sys.exit(1 if fails else 0)
