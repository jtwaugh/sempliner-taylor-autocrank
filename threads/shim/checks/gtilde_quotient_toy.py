"""Falsification check for the p.52 statement on G~_{E,psi}(A) (card gtilde-exact-sequence) in a finite
toy WITH an archimedean place, the quotient by Z(G)(Q) psiG(R), and a centre on which Galois acts
nontrivially (so that Z(G)(E) != Z(G)(Q)).

Toy: Gamma = Gal(E/Q) = Z/2 = {1,c}.  G(E) = H = GL2(F3) x Z/4, c acting by theta = (trivial or
transpose-inverse on GL2(F3)) x (inversion on Z/4).  Centre Z(G)(E) = {+-I} x Z/4 (order 8), with
Z(G)(Q) = Z(G)(E)^theta of order 4, and ^z1 = z theta(z)^{-1} = (1, 2) != 1 for z = (I, 1).  With the
trivial action on GL2(F3), (-I, 0) is a non-trivial central class at a place where psi is trivial but
a twisted coboundary where psi_v = diag(1,-1), which gives NEG2 teeth.  Places of Q: one inert finite place f, a split pair (s1,s2) swapped
by c, and one "archimedean" place inf (decomposition group Gamma, local group H).  So
G(A_E) = H^4 indexed (f, s1, s2, inf) with Theta(f,s1,s2,inf) = (th f, th s2, th s1, th inf); loc = diagonal.
A 1-cocycle is its value at c.  psi is a random adelic cocycle; the psi-twisted action is
k -> psi Theta(k) psi^{-1};  psiG(A) = its fixed points, psiG(A^inf) = fixed points of the finite part,
psiG(R) = fixed points at inf.

  G~(A) = {(zeta, g) : zeta in Z^1(Gamma, Z(G)(E)), g in H^4, (loc zeta) . ^g psi = psi}
          with ^g psi = g psi Theta(g)^{-1}  (computed place by place: G~ = U_zeta {zeta} x prod_v S_v(zeta)).
Tests (for both actions and 6-7 psi each, including psi = (diag(1,-1), 1, 1, 1)):
 GRP   identity, closure under componentwise product, inverses (zeta^{-1}, g^{-1}) (sampled);
 EMB   z -> (^z1, z^{-1}) is an injective homomorphism Z(G)(E) -> G~(A);  g -> (1,g) identifies psiG(A)
       with ker(zeta);
 IMG   image(zeta) = ker(Z^1(Gamma,Z(G)(E)) -> H^1(Gamma, psiG(A_E))), the latter computed independently as
       {zeta : diag(zeta) = k (psi Theta(k) psi^{-1})^{-1} for some k in H^4} (twisted coboundary, all places
       INCLUDING inf);
 QUO   N := Z(G)(Q) psiG(R) (embedded as (1, z^{-1} h_inf)) is a normal subgroup of G~(A) contained in
       ker(zeta) (normality sampled); Z(G)(Q) -> psiG(A^inf) is injective; and
       |G~(A)/N| = |psiG(A^inf)/Z(G)(Q)| * |image|  (exactness of the p.52 sequence, by counting);
 NEG1  the retracted quotient by Z(G)(E) is ill-defined for zeta: some z in Z(G)(E) has zeta(^z1, z^{-1})
       = ^z1 != 1;
 NEG2  the archimedean place matters: for some psi, ker(Z^1 -> H^1(psiG(A_E^inf))) is strictly larger
       than ker(Z^1 -> H^1(psiG(A_E))), so a finite-adelic definition gives the wrong image.
Not modelled: closures (finite toy), the Weil-group/gerb structure (psi is a plain Gamma-cocycle,
"basic" is automatic), Lemma 4.1 (needs connectedness of psiG^ad(R)).
"""
import itertools
import random
import sys
from collections import Counter

P = 3
rng = random.Random(5)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)
        print("  FAIL:", name)


def mm(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P,
            (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P)


def mdet(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def minv(a):
    di = pow(mdet(a), P - 2, P)
    return ((a[3] * di) % P, (-a[1] * di) % P, (-a[2] * di) % P, (a[0] * di) % P)


# G(E) = GL2(F3) x Z/4 ; elements (m, c)
def mul(a, b):
    return (mm(a[0], b[0]), (a[1] + b[1]) % 4)


def inv(a):
    return (minv(a[0]), (-a[1]) % 4)


M1 = (1, 0, 0, 1)
MAT = [m for m in itertools.product(range(P), repeat=4) if mdet(m) != 0]
H = [(m, c) for m in MAT for c in range(4)]
I = (M1, 0)
Z = [(m, c) for (m, c) in H if all(mm(m, x) == mm(x, m) for x in MAT)]
assert len(Z) == 8
ACTIONS = {
    "trivial on GL2(F3), inversion on Z/4": lambda a: (a[0], (-a[1]) % 4),
    "transpose-inverse on GL2(F3), inversion on Z/4": lambda a: (minv((a[0][0], a[0][2], a[0][1], a[0][3])), (-a[1]) % 4),
}


def m4(a, b):
    return tuple(mul(x, y) for x, y in zip(a, b))


def i4(a):
    return tuple(inv(x) for x in a)


def T4(a):
    return (th(a[0]), th(a[2]), th(a[1]), th(a[3]))


def d4(x):
    return (x, x, x, x)


def cob4(g, w):
    return m4(m4(g, w), i4(T4(g)))


def rand_psi(COC, th):
    y = rng.choice(H)
    return (rng.choice(COC), y, inv(th(y)), rng.choice(COC))


def solutions(z, psi):
    """per-place solution sets S_v(z) = {g_v : z g psi theta(g)^{-1} = psi at v}."""
    f = [g for g in H if mul(z, mul(mul(g, psi[0]), inv(th(g)))) == psi[0]]
    oo = [g for g in H if mul(z, mul(mul(g, psi[3]), inv(th(g)))) == psi[3]]
    sp = []
    for g1 in H:
        # first split equation determines g2: z g1 psi1 th(g2)^{-1} = psi1
        thg2 = mul(inv(psi[1]), mul(z, mul(g1, psi[1])))
        g2 = th(thg2)  # th is an involution
        if mul(z, mul(mul(g2, psi[2]), inv(th(g1)))) == psi[2]:
            sp.append((g1, g2))
    return f, sp, oo


def twisted_cob_exists(z, psi, places):
    """is diag(z) = k (psi Theta(k) psi^{-1})^{-1} solvable at the given places?"""
    ok = True
    for v in places:
        if v in ("f", "inf"):
            w = psi[0] if v == "f" else psi[3]
            ok &= any(mul(k, inv(mul(mul(w, th(k)), inv(w)))) == z for k in H)
        else:  # split pair, honest double loop over (k1,k2) would be 480^2; use the k1 loop with k2 free
            found = False
            for k1 in H:
                # need z = k1 (psi1 th(k2) psi1^{-1})^{-1}  and  z = k2 (psi2 th(k1) psi2^{-1})^{-1}
                # second equation determines k2
                k2 = mul(z, mul(mul(psi[2], th(k1)), inv(psi[2])))
                if mul(k1, inv(mul(mul(psi[1], th(k2)), inv(psi[1])))) == z:
                    found = True
                    break
            ok &= found
    return ok


neg2 = 0
for act_name, th in ACTIONS.items():
    print("== action:", act_name)
    ZQ = [z for z in Z if th(z) == z]
    ZCOC = [z for z in Z if mul(z, th(z)) == I]
    COC = [x for x in H if mul(x, th(x)) == I]
    zc = (M1, 1)
    check("NEG1: ^z1 != 1 for some z in Z(G)(E) (Z(G)(E) != Z(G)(Q))", mul(zc, inv(th(zc))) != I)
    D2 = ((1, 0, 0, P - 1), 0)
    psis = [(I, I, I, I)]
    if D2 in COC:
        psis.append((D2, I, I, I))
    psis += [(I, I, I, x) for x in rng.sample(COC, 2)] + [rand_psi(COC, th) for _ in range(3)]
    for t, psi in enumerate(psis):
        assert m4(psi, T4(psi)) == d4(I), "psi must be a cocycle"
        S = {z: solutions(z, psi) for z in ZCOC}
        tw = lambda k: m4(m4(psi, T4(k)), i4(psi))
        # psiG(A) per place
        fixf = [g for g in H if mul(mul(psi[0], th(g)), inv(psi[0])) == g]
        fixoo = [g for g in H if mul(mul(psi[3], th(g)), inv(psi[3])) == g]
        fixsp = [(g1, g2) for (g1, g2) in S[I][1]]
        # KER: S_v(1) are exactly the twisted fixed points
        check("EMB: ker zeta = psiG(A) at f", sorted(S[I][0]) == sorted(fixf))
        check("EMB: ker zeta = psiG(A) at inf", sorted(S[I][2]) == sorted(fixoo))
        fixsp_indep = []
        for a in H:
            b = mul(mul(psi[2], th(a)), inv(psi[2]))
            if mul(mul(psi[1], th(b)), inv(psi[1])) == a:
                fixsp_indep.append((a, b))
        check("EMB: ker zeta = psiG(A) at split pair", sorted(fixsp) == sorted(fixsp_indep))
        image = [z for z in ZCOC if all(S[z][i] for i in range(3))]
        size = {z: len(S[z][0]) * len(S[z][1]) * len(S[z][2]) for z in ZCOC}
        Gt_size = sum(size.values())

        def rand_elt(z=None):
            z = z if z is not None else rng.choice(image)
            f = rng.choice(S[z][0]); s1, s2 = rng.choice(S[z][1]); oo = rng.choice(S[z][2])
            return z, (f, s1, s2, oo)

        def member(z, g):
            return z in ZCOC and m4(d4(z), cob4(g, psi)) == psi

        # GRP
        check("GRP: identity", member(I, d4(I)))
        for _ in range(300):
            (za, ga), (zb, gb) = rand_elt(), rand_elt()
            check("GRP: closed", member(mul(za, zb), m4(ga, gb)))
            check("GRP: inverse", member(inv(za), i4(ga)))
        # EMB of Z(G)(E)
        for z in Z:
            check("EMB: Z(G)(E) -> G~", member(mul(z, inv(th(z))), d4(inv(z))))
            for w in Z:
                check("EMB: homomorphism",
                      (mul(mul(z, w), inv(th(mul(z, w)))), d4(inv(mul(z, w))))
                      == (mul(mul(z, inv(th(z))), mul(w, inv(th(w)))), m4(d4(inv(z)), d4(inv(w)))))
        check("EMB: injective", len({(mul(z, inv(th(z))), d4(inv(z))) for z in Z}) == len(Z))
        # IMG
        kerH1 = [z for z in ZCOC if twisted_cob_exists(z, psi, ("f", "sp", "inf"))]
        kerH1_fin = [z for z in ZCOC if twisted_cob_exists(z, psi, ("f", "sp"))]
        check("IMG: image(zeta) = ker(Z^1 -> H^1(psiG(A_E)))", sorted(image) == sorted(kerH1))
        if len(kerH1_fin) > len(kerH1):
            neg2 += 1
        # QUO
        psiGAinf = len(fixf) * len(fixsp)
        N = {m4(d4(inv(z)), (I, I, I, h)) for z in ZQ for h in fixoo}
        check("QUO: N inside ker zeta", all(member(I, n) for n in N))
        check("QUO: Z(G)(Q) -> psiG(A^inf) injective", len({(inv(z),) * 3 for z in ZQ}) == len(ZQ)
              and all(inv(z) in fixf for z in ZQ))
        for _ in range(200):
            za, ga = rand_elt()
            n = rng.choice(sorted(N))
            check("QUO: N normal", m4(m4(ga, n), i4(ga)) in N)
        check("QUO: |G~/N| = |psiG(A^inf)/Z(Q)| * |image|",
              Gt_size * len(ZQ) == len(N) * psiGAinf * len(image))
        print(f"psi#{t}: |G~(A)|={Gt_size} |N|={len(N)} |psiG(A^inf)|={psiGAinf} "
              f"image={len(image)}/{len(ZCOC)} finite-adelic kernel={len(kerH1_fin)}")

check("NEG2: archimedean condition changes the image for some psi", neg2 > 0)
if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: p.52 group, embeddings, image and quotient exact sequence confirmed in the toy; "
      "Z(G)(E)-quotient and finite-adelic image refuted.")
