"""Falsification check for Lemma 4.2 (1),(2),(5) (card label-transitivity) in a finite toy with
NONTRIVIAL ker^1, so that the zeta-component of G~ is genuinely needed for transitivity and the orbit
count #(Label/~) = #ker^1 is non-vacuous.

Toy (Grunwald-Wang type): Gamma = Gal(E/Q) = (Z/8)^x = {1,3,5,7} ~ (Z/2)^2, acting on G(E) = M = Z/8 by
multiplication (G = Z(G) is a "torus"; written additively).  Places of Q (all finite): three places
v1,v2,v3 with decomposition groups the three cyclic subgroups D1={1,3}, D2={1,5}, D3={1,7}.  The local
adelic group at v is modelled by Shapiro's induced module G(E (x) Q_v) = Ind_D^Gamma M =
{f : Gamma -> M, f(d s) = d f(s)}, with (t f)(s) = f(s t), and loc(m) = (s -> s m), which is
Gamma-equivariant.  G(A_E) = prod_v Ind_{D_v} M.  A 1-cocycle phi satisfies phi(st) = phi(s) + s phi(t);
the coboundary action is ^b phi (s) = b + phi(s) - s b.

  Label = {(phi, b) : phi in Z^1(Gamma, M), b in G(A_E), loc phi = ^b psi}      (finite-place condition (2))
  G~(A) = {(zeta, g) : zeta in Z^1(Gamma, Z(G)(E)) = Z^1(Gamma, M), g in G(A_E), loc zeta + ^g psi = psi}
  action (gamma, (zeta, g)) (phi, b) = (^gamma phi + zeta, gamma + b - g);  ~ = orbits of G(E) x psiG(A).
Tests, for several adelic psi = ^{b0} loc(phi0) (b0 random, so psi is not diagonal):
 K1    ker^1(Gamma, M) computed independently (global classes whose restrictions to every D_i are
       coboundaries) has order 2  (teeth: the toy really has nontrivial ker^1);
 CNT   #(Label/~) = #ker^1 (Lemma 4.2(1)), orbits computed by union-find over generators;
 TRN   G(E) x G~(A) acts transitively on Label (Lemma 4.2(2)), whereas G(E) x psiG(A) does NOT (so
       the zeta-component is what absorbs ker^1), and the zeta relating two inequivalent labels has
       nontrivial class in ker^1;
 L23   the map ker(H^1(Gamma,Z(G)) -> H^1(Gamma, G(A_E))) -> ker(H^1(Gamma,G) -> H^1(Gamma,G(A_E))) is
       onto (trivially here since Z(G) = G; recorded, not a test of Lemma 2.1);
 STB   stabilizer in G(E) x psiG(A) of a label (phi,b) = {(d, b^{-1} d b) : d in phiG(Q)} (Lemma 4.2(5));
 ACT   the formula is an action and preserves Label.
Not modelled: the archimedean place and condition (1) of the Label definition (loc[phi] =
lambda-hat(Y(C)^{-1})[psi] at infinity), Lemma 2.1's connected-component argument, non-abelian G,
and functoriality Label(phi,g,f).
"""
import itertools
import random
import sys
from collections import Counter

N = 8
GAM = [1, 3, 5, 7]
rng = random.Random(8)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)


def gm(s, t):
    return (s * t) % N


DS = [[1, 3], [1, 5], [1, 7]]
idx = {s: i for i, s in enumerate(GAM)}

# global cocycles / coboundaries
def is_coc(phi, act, add, grp):
    return all(phi[idx[gm(s, t)]] == add(phi[idx[s]], act(s, phi[idx[t]])) for s in grp for t in grp)

act_M = lambda s, m: (s * m) % N
add_M = lambda a, b: (a + b) % N
ZM = [phi for phi in itertools.product(range(N), repeat=4) if phi[0] == 0 and is_coc(phi, act_M, add_M, GAM)]
BM = {tuple((b - s * b) % N for s in GAM) for b in range(N)}
assert BM <= set(ZM)

# --- K1: ker^1 via restriction to the cyclic subgroups D_i (independent of the Ind model)
def res_trivial(phi, D):
    return any(all(phi[idx[s]] == (b - s * b) % N for s in D) for b in range(N))

H1 = {}
for phi in ZM:
    key = min(tuple((p + c) % N for p, c in zip(phi, cb)) for cb in BM)
    H1.setdefault(key, phi)
ker1 = [k for k, phi in H1.items() if all(res_trivial(phi, D) for D in DS)]
print(f"|Z^1|={len(ZM)} |B^1|={len(BM)} |H^1(Gamma,M)|={len(H1)} |ker^1|={len(ker1)}")
check("K1: ker^1 nontrivial (order 2)", len(ker1) == 2)

# --- Ind model
IND = []
for D in DS:
    els = [f for f in itertools.product(range(N), repeat=4)
           if all(f[idx[gm(d, s)]] == (d * f[idx[s]]) % N for d in D for s in GAM)]
    IND.append(els)
assert all(len(e) == N * N for e in IND)

def tact(t, f):  # (t f)(s) = f(s t)
    return tuple(f[idx[gm(s, t)]] for s in GAM)

def loc1(m):
    return tuple((s * m) % N for s in GAM)

def fadd(f, g):
    return tuple((a + b) % N for a, b in zip(f, g))

def fneg(f):
    return tuple((-a) % N for a in f)

# adelic objects: tuple over places; a cocycle Gamma -> Ind is a tuple over GAM of Ind elements
def loc_coc(phi):  # phi: Gamma -> M  ->  per place: s -> loc(phi(s))
    return tuple(tuple(loc1(phi[idx[s]]) for s in GAM) for _ in DS)

def cob(b, psi):   # ^b psi (s) = b + psi(s) - s b, per place
    return tuple(tuple(fadd(fadd(b[v], psi[v][idx[s]]), fneg(tact(s, b[v]))) for s in GAM) for v in range(3))

def add_coc(x, y):
    return tuple(tuple(fadd(x[v][i], y[v][i]) for i in range(4)) for v in range(3))

def gcob(gam, phi):  # global ^gamma phi
    return tuple((gam + phi[idx[s]] - s * gam) % N for s in GAM)

FIX = [[f for f in IND[v] if all(tact(s, f) == f for s in GAM)] for v in range(3)]
psiGA = list(itertools.product(*FIX))       # abelian: psiG(A) = G(A_E)^Gamma
MQ = [m for m in range(N) if all((s * m) % N == m for s in GAM)]

for trial in range(4):
    phi0 = rng.choice(ZM)
    b0 = tuple(rng.choice(IND[v]) for v in range(3))
    psi = cob(b0, loc_coc(phi0))
    # labels: per place solve loc phi = ^b psi
    def bsols(target):
        return [[b for b in IND[v] if tuple(fadd(fadd(b, psi[v][i]), fneg(tact(GAM[i], b))) for i in range(4))
                 == target[v]] for v in range(3)]
    labels = []
    for phi in ZM:
        S = bsols(loc_coc(phi))
        for b in itertools.product(*S):
            labels.append((phi, b))
    lab_set = set(labels)
    # G~: zeta in Z^1(M), g with loc zeta + ^g psi = psi
    Gt = []
    for z in ZM:
        lz = loc_coc(z)
        S = [[g for g in IND[v] if tuple(fadd(lz[v][i], fadd(fadd(g, psi[v][i]), fneg(tact(GAM[i], g))))
                                         for i in range(4)) == psi[v]] for v in range(3)]
        for g in itertools.product(*S):
            Gt.append((z, g))

    def act(gam, zg, lab):
        (z, g), (phi, b) = zg, lab
        newphi = tuple((x + y) % N for x, y in zip(gcob(gam, phi), z))
        newb = tuple(fadd(fadd(loc1(gam), b[v]), fneg(g[v])) for v in range(3))
        return (newphi, newb)

    zero_z = tuple([0] * 4)
    # ACT
    for _ in range(200):
        lab = rng.choice(labels); gam = rng.randrange(N); zg = rng.choice(Gt)
        new = act(gam, zg, lab)
        check("ACT: preserves labels", new in lab_set)
        gam2 = rng.randrange(N); zg2 = rng.choice(Gt)
        prod = (tuple((a + b) % N for a, b in zip(zg2[0], zg[0])), tuple(fadd(x, y) for x, y in zip(zg2[1], zg[1])))
        check("ACT: is an action", act((gam + gam2) % N, prod, lab) == act(gam2, zg2, new))
    # orbits of G(E) x psiG(A) by union-find
    parent = {l: l for l in labels}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    zero_b = tuple(tuple([0] * 4) for _ in range(3))
    gens = [(1, (zero_z, zero_b))]   # G(E) = Z/8 is generated by 1
    gens += [(0, (zero_z, h)) for h in psiGA]
    for l in labels:
        for gam, zg in gens:
            a, b = find(l), find(act(gam, zg, l))
            if a != b:
                parent[a] = b
    classes = {find(l) for l in labels}
    check("CNT: #(Label/~) = #ker^1 (Lemma 4.2(1))", len(classes) == len(ker1))
    # TRN
    base = labels[0]
    orbit = {act(gam, zg, base) for gam in range(N) for zg in Gt}
    check("TRN: G(E) x G~ transitive (Lemma 4.2(2))", orbit == lab_set)
    check("TRN: G(E) x psiG(A) alone not transitive", len(classes) > 1)
    other = next(l for l in labels if find(l) != find(base))
    zs = [zg[0] for gam in range(N) for zg in Gt if act(gam, zg, base) == other]
    def h1key(phi):
        return min(tuple((p + c) % N for p, c in zip(phi, cb)) for cb in BM)
    check("TRN: relating zeta has nontrivial class in ker^1",
          zs and all(h1key(z) in ker1 and h1key(z) != h1key(zero_z) for z in zs))
    # STB
    phi, b = base
    stab = [(gam, h) for gam in range(N) for h in psiGA if act(gam, (zero_z, h), base) == base]
    expected = [(d, tuple(loc1(d) for _ in range(3))) for d in MQ]   # b^{-1} d b = loc d (abelian)
    check("STB: stabilizer = (1 x conj_b^-1)(phiG(Q)) (Lemma 4.2(5))", sorted(stab) == sorted(expected))
    print(f"psi#{trial}: |Label|={len(labels)} |G~(A)|={len(Gt)} |psiG(A)|={len(psiGA)} "
          f"classes={len(classes)} orbit(G(E)xG~)={len(orbit)} |stab|={len(stab)}")

if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: with ker^1 = Z/2, Label/~ has 2 classes, G(E) x G~ is transitive while G(E) x psiG(A) is not, "
      "stabilizers as in Lemma 4.2(5).")
