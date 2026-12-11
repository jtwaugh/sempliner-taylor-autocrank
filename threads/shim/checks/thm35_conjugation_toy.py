"""Self-contained tau = 1 finite shadow of shim2 Theorem 3.5 (1)-(3) and of the well-definedness
argument of its proof (pp.45-47), as organised in the card `thm35-conjugation-isomorphisms`.

Model
-----
* Gamma = Gal(E/Q) = Z/2 = {1,c}; a 1-cocycle is its value x at c, with x * theta(x) = 1.
* "G(E)" = H^n, H = GL2(F3), theta = transpose-inverse applied componentwise (n = 1 for G, and the
  morphism f = (id, theta): H -> H^2 is used as a Gamma-equivariant morphism to a bigger group).
* "G(A_E^infty)" = (H^n)^2, a SPLIT pair of places swapped by c: Theta(y1, y2) = (theta y2, theta y1).
  loc = diagonal; every global cocycle is locally a coboundary (shadow of res^infty loc phi = ^b 1).
  G(Q) = (H^n)^theta, G(A^infty) = ((H^n)^2)^Theta.  Sh(G)_U := G(Q) \\ G(A^infty) / U.
* Twist by x: theta_x(y) = x theta(y) x^{-1}; _xG(Q) = fixed points of theta_x, _xG(A) = fixed points of
  Theta_x = diag(x) Theta(.) diag(x)^{-1}.  Coordinates as in the card: conj_d = conjugation by d.
* Sh(g,f)[y] = [f(y) g^{-1}]  (convention sh_gf), composition rule (C) is then automatic.
* tau = 1.  Then phi_{G,Y,1} is the TRIVIAL class, so every (phi,b) in Conj(G,Y)_1 is (^d 1, diag(d) h)
  with d in G(E), h in G(A^infty) [transitivity], and Milne's base map for the base point (1,1) is
  Phi(1,mu,alpha) = id (Thm 3.4: it fixes [(1,mu)] and is Hecke-equivariant with b^ad = 1).
  A second "special point" is modelled by a second base point (x~', b~') = (^g 1, b~') with the
  Milne map Phi' := Sh(b~' g^{-1}, conj_g) o id, which is what (M4) prescribes.
  (The nontrivial class of H^1(Z/2, GL2(F3)) cannot occur for tau = 1; it is exercised by the check of
  `conjugation-data-groupoid`.)

Tests (exhaustive over G(E) x choices unless stated; several levels U, including non-central ones):
  W    Step 3: Phi(x,b) := Sh(1,conj_d) o Sh(h,1) is independent of the parametrisation (d,h) — all
       parametrisations of each (x,b) give the same map on Sh_U; non-central stabiliser elements occur.
  B    Step 6: defining Phi via the second base point (x~',b~') (with (M4)) gives the same map.
  I    Phi(x,b) is a bijection Sh(G)_U -> Sh(_xG)_{bUb^{-1}}.
  P1   (1): Phi(x,b) o Sh(g,1) = Sh(b g b^{-1},1) o Phi(x,b).
  P3   (3): Phi(^{d'}x, d' b h') = Sh(1,conj_{d'}) o Phi(x,b) o Sh(h',1).
  P2   (2): Sh(1,f) o Phi(x,b) = Phi(f o x, f(b)) o Sh(1,f) for f = theta, f = conj_k o theta (k in G(Q)),
       and f = (id,theta): H -> H^2.
  NEG1 (1) with b^{-1} g b in place of b g b^{-1} fails somewhere.
  NEG2 (3) with Sh(h',1) applied on the wrong side fails somewhere.
  NEG3 (M4) with the wrong order Sh(g^{-1} b~', conj_g) breaks B somewhere.
"""
import itertools
import random
import sys
from collections import Counter

P = 3
rng = random.Random(20261210)
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)


# ---- GL2(F3)
def mmul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P,
            (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P)


def mdet(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def minv(a):
    di = pow(mdet(a), P - 2, P)
    return ((a[3] * di) % P, (-a[1] * di) % P, (-a[2] * di) % P, (a[0] * di) % P)


def mtheta(a):
    return minv((a[0], a[2], a[1], a[3]))


MI = (1, 0, 0, 1)
H = [m for m in itertools.product(range(P), repeat=4) if mdet(m) != 0]
assert len(H) == 48


# ---- elements of G(E) = H^n are tuples of n matrices; adelic elements are pairs of those
def mul(a, b):
    return tuple(mmul(x, y) for x, y in zip(a, b))


def inv(a):
    return tuple(minv(x) for x in a)


def theta(a):
    return tuple(mtheta(x) for x in a)


def amul(a, b):
    return (mul(a[0], b[0]), mul(a[1], b[1]))


def ainv(a):
    return (inv(a[0]), inv(a[1]))


def Theta(a):
    return (theta(a[1]), theta(a[0]))


def diag(x):
    return (x, x)


def ident(n):
    return tuple(MI for _ in range(n))


class Group:
    """G(E) = H^n with its Gamma-action twisted by the cocycle x (x = identity: untwisted)."""

    def __init__(self, n, x=None):
        self.n = n
        self.x = x if x is not None else ident(n)
        self.E = None
        self.GQ = None
        self.GA = None

    def act(self, y):           # theta_x on G(E)
        return mul(mul(self.x, theta(y)), inv(self.x))

    def aact(self, y):          # Theta_x on G(A_E)
        return amul(amul(diag(self.x), Theta(y)), ainv(diag(self.x)))

    def elements(self):
        if self.E is None:
            self.E = [tuple(t) for t in itertools.product(H, repeat=self.n)]
        return self.E

    def rational(self):         # _xG(Q)
        if self.GQ is None:
            self.GQ = [y for y in self.elements() if self.act(y) == y]
        return self.GQ

    def adelic(self):           # _xG(A^infty) = {(y, theta_x-ish)}: enumerate honestly for n = 1 only
        if self.GA is None:
            assert self.n == 1
            self.GA = [y for y in itertools.product(self.elements(), repeat=2) if self.aact(y) == y]
        return self.GA

    def is_cocycle(self, x):
        return mul(x, self.act(x)) == ident(self.n)

    def cob(self, d):           # ^d 1 for the action of this group
        return mul(d, inv(self.act(d)))

    def key(self, y, U):        # canonical representative of _xG(Q) y U
        return min(amul(amul(diag(q), y), u) for q in self.rational() for u in U)


# ---- the base group G (n = 1) and its adelic points
G = Group(1)
GQ = G.rational()
GA = G.adelic()
assert len(GQ) == 8 and len(GA) == 48
I1 = ident(1)


def twist(x):
    return Group(1, x)


def Sh_apply(g, f, y):
    """Sh(g,f)[y] = [f(y) g^{-1}] on representatives (f acts on adelic points componentwise)."""
    return amul((f(y[0]), f(y[1])), ainv(g))


def conj_map(d):
    return lambda y: mul(mul(d, y), inv(d))


IDA = (I1, I1)
# levels: U must be a subgroup of G(A^infty); generate cyclic ones from elements of G(A)
def cyclic(a):
    out, cur = [], a
    while True:
        out.append(cur)
        cur = amul(cur, a)
        if cur == a:
            return out


U_triv = [IDA]
U_cent = cyclic(diag(((2, 0, 0, 2),)))                       # central {+-1}
noncentral = [a for a in GA if a[0] not in [(1, 0, 0, 1), (2, 0, 0, 2)]]
U_nc1 = cyclic(rng.choice(noncentral))
U_nc2 = cyclic(rng.choice(noncentral))
LEVELS = [U_triv, U_cent, U_nc1, U_nc2]


def conjU(b, U):
    return [amul(amul(b, u), ainv(b)) for u in U]


def Phi_from(d, h, y):
    """Step 2 with base point (1,1) and Milne map id: Sh(1,conj_d) o id o Sh(h,1) on a representative."""
    return Sh_apply(IDA, conj_map(d), Sh_apply(h, lambda t: t, y))


def params(x, b):
    """all (d,h) with (x,b) = (^d 1, diag(d) h), h in G(A)."""
    out = []
    for d in H:
        if G.cob((d,)) == x:
            h = amul(ainv(diag((d,))), b)
            if G.aact(h) == h:
                out.append(((d,), h))
    return out


def conj_data(nsample):
    data = []
    for _ in range(nsample):
        d = (rng.choice(H),)
        h = rng.choice(GA)
        data.append((G.cob(d), amul(diag(d), h)))
    return data


# ---------------- W: independence of (d,h); non-central stabiliser elements occur
noncentral_stab = 0
for (x, b) in conj_data(10):
    Gx = twist(x)
    prs = params(x, b)
    check("W: at least two parametrisations", len(prs) >= 2)
    for U in LEVELS:
        Ut = conjU(b, U)
        for y in rng.sample(GA, 12):
            keys = {Gx.key(Phi_from(d, h, y), Ut) for (d, h) in prs}
            check("W: Phi independent of (d,h)", len(keys) == 1)
    # the stabiliser elements relating two parametrisations: gamma = d'^{-1} d in _1G(Q) = G(Q)
    for (d, h), (d2, h2) in itertools.combinations(prs, 2):
        gam = mul(inv(d2), d)
        check("W: gamma in G(Q)", gam in GQ)
        if gam[0] not in [(1, 0, 0, 1), (2, 0, 0, 2)]:
            noncentral_stab += 1
check("W: non-central stabiliser elements occur", noncentral_stab > 0)
print("W: non-central stabiliser pairs seen:", noncentral_stab)

# ---------------- B: independence of the base point (Step 6) and NEG3
neg3 = 0
for _ in range(6):
    g0 = (rng.choice(H),)                       # gamma_{mu,mu'}: second base point x~' = ^{g0} 1
    xb = G.cob(g0)
    bb = amul(diag(g0), rng.choice(GA))          # b~' with loc = ^{b~'} 1
    Gxb = twist(xb)
    # Milne map for the second base point: Phi' = Sh(b~' g0^{-1}, conj_{g0}) o id   [(M4) with b~ = 1]
    def Phi_prime(y, bad=False):
        gg = amul(ainv(diag(g0)), bb) if bad else amul(bb, ainv(diag(g0)))
        return Sh_apply(gg, conj_map(g0), y)
    for (x, b) in conj_data(4):
        Gx = twist(x)
        # parametrise (x,b) = (^{d'} x~', d' b~' h') with h' in G(A)
        prs2 = []
        for d in H:
            if mul(mul((d,), xb), inv(theta((d,)))) == x:          # ^{d} x~' (coboundary action of G)
                h = amul(ainv(amul(diag((d,)), bb)), b)
                if G.aact(h) == h:
                    prs2.append(((d,), h))
        check("B: parametrisation w.r.t. second base point exists", len(prs2) >= 1)
        d, h = params(x, b)[0]
        for U in (U_triv, U_nc1):
            Ut = conjU(b, U)
            for y in rng.sample(GA, 8):
                ref = Gx.key(Phi_from(d, h, y), Ut)
                for (d2, h2) in prs2:
                    val = Sh_apply(IDA, conj_map(d2), Phi_prime(Sh_apply(h2, lambda t: t, y)))
                    check("B: Phi independent of the base point (Step 6)", Gx.key(val, Ut) == ref)
                    bad = Sh_apply(IDA, conj_map(d2), Phi_prime(Sh_apply(h2, lambda t: t, y), bad=True))
                    if Gx.key(bad, Ut) != ref:
                        neg3 += 1
check("NEG3: wrong order in (M4) breaks base-point independence somewhere", neg3 > 0)

# ---------------- I, P1, P3, NEG1, NEG2
neg1 = neg2 = 0
for (x, b) in conj_data(8):
    Gx = twist(x)
    d, h = params(x, b)[0]
    for U in LEVELS:
        Ut = conjU(b, U)
        src = {G.key(y, U) for y in GA}
        img = {Gx.key(Phi_from(d, h, y), Ut) for y in GA}
        tgt = {Gx.key(amul(amul(diag(d), y), ainv(diag(d))), Ut) for y in GA}   # _xG(A) = d G(A) d^{-1}
        check("I: Phi is injective on Sh_U", len(img) == len(src))
        check("I: Phi is onto Sh(_xG)_{bUb^-1}", img == tgt)
        for _ in range(10):
            y = rng.choice(GA); g = rng.choice(GA)
            Uf = conjU(amul(b, g), U)             # final level b g U g^{-1} b^{-1}
            lhs = Phi_from(d, h, Sh_apply(g, lambda t: t, y))
            bgb = amul(amul(b, g), ainv(b))
            rhs = Sh_apply(bgb, lambda t: t, Phi_from(d, h, y))
            check("P1: Hecke equivariance", Gx.key(lhs, Uf) == Gx.key(rhs, Uf))
            wrong = Sh_apply(amul(amul(ainv(b), g), b), lambda t: t, Phi_from(d, h, y))
            Uw = conjU(amul(amul(ainv(b), g), b), Ut)
            if Gx.key(lhs, Uf) != Gx.key(wrong, Uw) or Uf != Uw:
                neg1 += 1
            # P3
            d2 = (rng.choice(H),); h2 = rng.choice(GA)
            x_new = mul(mul(d2, x), inv(theta(d2)))   # ^{d2} x, coboundary action of G
            b_new = amul(amul(diag(d2), b), h2)
            check("P3: (^{d2}x, d2 b h2) is a conjugation datum",
                  amul(b_new, ainv(Theta(b_new))) == diag(x_new))
            Gn = twist(x_new)
            dn, hn = params(x_new, b_new)[0]
            Un = conjU(b_new, U)
            lhs = Phi_from(dn, hn, y)
            rhs = Sh_apply(IDA, conj_map(d2), Phi_from(d, h, Sh_apply(h2, lambda t: t, y)))
            check("P3: twisting equivariance", Gn.key(lhs, Un) == Gn.key(rhs, Un))
            wrong = Sh_apply(h2, lambda t: t, Sh_apply(IDA, conj_map(d2), Phi_from(d, h, y)))
            if Gn.key(wrong, Un) != Gn.key(lhs, Un):
                neg2 += 1
check("NEG1: wrong conjugation in (1) fails somewhere", neg1 > 0)
check("NEG2: Sh(h',1) on the wrong side of (3) fails somewhere", neg2 > 0)
print("NEG1 hits:", neg1, " NEG2 hits:", neg2, " NEG3 hits:", neg3)

# ---------------- P2: functoriality for f = theta, f = conj_k o theta (k in G(Q)), f = (id,theta)
k0 = rng.choice([q for q in GQ if q[0] not in [(1, 0, 0, 1), (2, 0, 0, 2)]])
morphisms = {
    "theta": (1, lambda y: theta(y)),
    "conj_k o theta": (1, lambda y: mul(mul(k0, theta(y)), inv(k0))),
    "(id,theta): H -> H^2": (2, lambda y: (y[0], mtheta(y[0]))),
}
for name, (n2, f) in morphisms.items():
    G2 = Group(n2)
    # Gamma-equivariance of f (a morphism of Gamma-groups)
    check(f"P2[{name}]: f is Gamma-equivariant", all(f(theta(y)) == G2.act(f(y)) for y in G.elements()))
    check(f"P2[{name}]: f is a homomorphism", all(f(mul(y, z)) == mul(f(y), f(z))
                                                  for y in rng.sample(G.elements(), 10) for z in G.elements()))
    for (x, b) in conj_data(4):
        Gx = twist(x)
        d, h = params(x, b)[0]
        fx = f(x); fb = (f(b[0]), f(b[1]))
        G2x = Group(n2, fx)
        check(f"P2[{name}]: (f o x, f(b)) is a conjugation datum", amul(fb, ainv(Theta(fb))) == diag(fx)
              and G2.is_cocycle(fx))
        # parametrise (f o x, f(b)) = (^{f(d)} 1, diag(f(d)) f(h))
        fd, fh = f(d), (f(h[0]), f(h[1]))
        check(f"P2[{name}]: f(h) rational", G2.aact(fh) == fh)
        for U in (U_triv, U_nc1):
            U2 = [(f(u[0]), f(u[1])) for u in U]              # U' = f(U)
            Ut2 = conjU(fb, U2)
            for y in rng.sample(GA, 8):
                # LHS: Sh(1, f_tw) o Phi(x,b);  RHS: Phi(f o x, f(b)) o Sh(1,f)
                lhs_rep = Phi_from(d, h, y)
                lhs = (f(lhs_rep[0]), f(lhs_rep[1]))
                fy = (f(y[0]), f(y[1]))
                rhs = Sh_apply((ident(n2), ident(n2)), conj_map(fd), Sh_apply(fh, lambda t: t, fy))
                check(f"P2[{name}]: functoriality", G2x.key(lhs, Ut2) == G2x.key(rhs, Ut2))

if fails:
    print("FAILED:", Counter(fails))
    sys.exit(1)
print("OK: W, B, I, P1, P2, P3 hold in the tau=1 shadow; negative controls NEG1-NEG3 fire.")
