"""Falsification check #2 for rsd-category-composition: genuinely non-trivial twists and a
non-surjective f2.

Toy: Gamma = Z/2 acting on H = GL2(F3) by theta (transpose-inverse), 'adelic = global' (loc = id).
G1 = G2 = H, G3 = H x H (theta componentwise).  f1 = Ad k1 : H -> phi1 H (phi1 an arbitrary cocycle
with Ad k1 equivariant); f2 : H -> phi2 (H x H), f2(h) = (Ad k2 h, 1), phi2 = (x, y) with Ad k2 : H -> xH equivariant, and y an ARBITRARY cocycle of the second factor, so the target inner form is
genuinely twisted in a place f2 does not see, and f2 is not surjective.
Checks (all for random data):
  T1 f2(phi1) is a cocycle of phi2 G3 and f2(phi1) phi2 is a cocycle of G3 (twisted product);
  T2 f2 o f1 is Gamma-equivariant G1 -> (f2(phi1)phi2) G3  (i.e. defined over Q);
  T3 the composite triple satisfies f o psi1 = (^{g^{-1}} psi3) phi^{-1};
  T4 conj_g o f maps psi1 G1 (twisted fixed points) into psi2 G2 (twisted fixed points), also for the composite;
  T5 associativity with a third morphism H x H -> H x H (f3 = Ad(k) on both factors, k=(k,k)) and unit;
  NEG reversed phi-order (phi2 f2(phi1)) fails the cocycle test or morphism test in some trial.
"""
import os, random, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toy_cocycles import H, I, mul, inv, theta, conj, is_cocycle

rng = random.Random(11)
fails = []
def check(n, c):
    if not c: fails.append(n)

def m2(a, b): return (mul(a[0], b[0]), mul(a[1], b[1]))
def i2(a): return (inv(a[0]), inv(a[1]))
def th2(a): return (theta(a[0]), theta(a[1]))
I2 = (I, I)
COC = [x for x in H if is_cocycle(x, theta)]
CENTRAL = [x for x in COC if all(mul(x, h) == mul(h, x) for h in H)]

def tw1(x):  return lambda h: mul(mul(x, theta(h)), inv(x))
def tw2(x):  return lambda h: m2(m2(x, th2(h)), i2(x))
def cob1(g, c): return mul(mul(g, c), inv(theta(g)))
def cob2(g, c): return m2(m2(g, c), i2(th2(g)))
def coc2(x): return m2(x, th2(x)) == I2

K2=[None]
def f2(h): return (conj(K2[0], h), I)

def mk_m1():
    while True:
        x = rng.choice(COC); k = rng.choice(H)
        t = tw1(x)
        if all(conj(k, theta(y)) == t(conj(k, y)) for y in H):
            return x, k

neg = Counter()
for trial in range(60):
    # morphism m1: (H,psi1)->(H,psi2),  phi1=x1 cocycle of H, f1 = Ad k1, g1 in H
    psi1 = rng.choice(COC)
    x1, k1 = mk_m1(); g1 = rng.choice(H)
    fpsi1 = conj(k1, psi1)
    psi2 = cob1(g1, mul(fpsi1, x1))              # forced by f psi1 = (^{g^-1} psi2) x1^{-1}
    check("psi2 cocycle", is_cocycle(psi2, theta))
    # morphism m2: (H,psi2)->(HxH,psi3), phi2=(x2,y2), f2(h)=(h,1), g2 in HxH
    x2, K2[0] = mk_m1(); y2 = rng.choice(COC); phi2 = (x2, y2)
    g2 = (rng.choice(H), rng.choice(H))
    psi3 = cob2(g2, m2(f2(psi2), phi2))
    check("psi3 cocycle", coc2(psi3))
    t2 = tw2(phi2)
    # f2 equivariant into phi2 (HxH)
    check("f2 equivariant", all(f2(theta(h)) == t2(f2(h)) for h in H))
    # --- T1
    f2phi1 = f2(x1)
    # cocycle of phi2 G3: z * t2(z) = 1
    check("T1 f2(phi1) cocycle of phi2 G3", m2(f2phi1, t2(f2phi1)) == I2)
    comp_phi = m2(f2phi1, phi2)
    check("T1 f2(phi1)phi2 cocycle of G3", coc2(comp_phi))
    # inner-form action identity: Ad f2(phi1) o t2 = tw2(comp_phi)
    tc = tw2(comp_phi)
    check("T1 twist of twist", all(m2(m2(f2phi1, t2(a)), i2(f2phi1)) == tc(a) for a in [(rng.choice(H), rng.choice(H)) for _ in range(10)]))
    # --- T2
    fc = lambda h: f2(conj(k1, h))
    check("T2 f2f1 equivariant", all(fc(theta(h)) == tc(fc(h)) for h in H))
    # --- T3
    g = m2(g2, f2(g1))
    lhs = fc(psi1)
    rhs = m2(cob2(i2(g), psi3), i2(comp_phi))
    check("T3 composite morphism condition", lhs == rhs)
    if not (lhs == rhs): pass
    # --- T4
    act1 = tw1(psi1); act2 = tw1(psi2); act3 = tw2(psi3)
    for y in [h for h in H if act1(h) == h]:
        z = conj(g1, conj(k1, y))
        check("T4 conj_g1 f1 lands in psi2 G2", act2(z) == z)
        w = m2(m2(g, fc(y)), i2(g))
        check("T4 composite conj_g f lands in psi3 G3", act3(w) == w)
    # --- T5: third morphism f3 = Ad(k,k) on HxH with phi3 = (u,v) cocycle, equivariance needed
    for _ in range(30):
        u = rng.choice(COC); v = rng.choice(COC); k = rng.choice(H)
        phi3 = (u, v)
        t3 = tw2(phi3)
        kk = (k, k)
        if all(m2(m2(kk, th2(a)), i2(kk)) == t3(m2(m2(kk, a), i2(kk))) for a in [(rng.choice(H), rng.choice(H)) for _ in range(6)]):
            break
    else:
        continue
    f3 = lambda a: m2(m2(kk, a), i2(kk))
    g3 = (rng.choice(H), rng.choice(H))
    # triples as (phi, g, f-callable); composition (phi2,g2,f2)o(phi1,g1,f1)=(f2(phi1)phi2, g2 f2(g1), f2f1)
    # associativity on cocycle and g parts (f parts compose as functions)
    # (m3 o m2) o m1 vs m3 o (m2 o m1), where m1,m2 as above (phi1=x1 in H, phi2 in HxH) -- m3's source is HxH
    # phi parts: m3(m2 o m1): f3(f2(x1)phi2... ) both ways
    left = m2(f3(comp_phi), phi3)                                   # m3 o (m2 o m1)
    right = m2(f3(f2phi1), m2(f3(phi2), phi3))                      # (m3 o m2) o m1: (f3f2)(phi1) * (f3(phi2)phi3)
    check("T5 assoc phi", left == right)
    gl = m2(g3, f3(g)); gr = m2(m2(g3, f3(g2)), f3(f2(g1)))
    check("T5 assoc g", gl == gr)
    # --- NEG
    bad = m2(phi2, f2phi1)
    if not (coc2(bad)) or fc(psi1) != m2(cob2(i2(g), psi3), i2(bad)):
        neg["phi-order"] += 1

print("negative controls rejected:", dict(neg), "of 60")
check("NEG phi-order rejected somewhere", neg["phi-order"] > 0)
if fails:
    print("FAILED:", Counter(fails)); sys.exit(1)
print("OK: twisted-product composition with non-trivial inner form, non-surjective non-central f2.")
