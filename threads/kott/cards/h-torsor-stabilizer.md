+++
title = "The set H(E/F)_D is a homogeneous space for the adelic pro-torus with explicit stabilizer"
lifecycle = "active"
deps = [
    "ext-uniqueness",
    "t2-t3-h1-vanishing",
    "glob-loc-intersection",
]
conventions = [
    "zbh",
    "t2",
]
sources = [
    "kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4",
    "kott5#section-2-1-h-e-f-d-torsor-and-z-t-relations",
]
checks = [
    { id = "torsor_model", kind = "falsification", runner = "py", path = "checks/torsor_model.py" },
]
+++

## Statement
Let $\mathcal Z(E/F)_D$, $\mathcal B(E/F)_D$, $\mathcal H(E/F)_D=\mathcal Z/\mathcal B$ be as in §6.2 (triples $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)$ with $\alpha^{\mathrm{glob}}\in[\alpha^{\mathrm{glob}}_{E/F,D}]$, $\alpha^{\mathrm{loc}}\in[\alpha^{\mathrm{loc}}_{E/F,D}]$, $\beta\in C^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))$, ${}^\beta\alpha^{\mathrm{loc}}=\alpha^{\mathrm{glob}}$; $\mathcal B=C^1(\mathcal E^{\mathrm{glob},0}_D)\times C^1(\mathcal E^{\mathrm{loc},0}_D)$ acting by $({}^{\gamma^g}\alpha^{\mathrm{glob}},{}^{\gamma^l}\alpha^{\mathrm{loc}},\gamma^g\beta(\gamma^l)^{-1})$; $t\in T_{2,E}(\mathbb A_D)$ acting by $\beta\mapsto{}^t\beta$). Then
1. $T_{2,E}(\mathbb A_D)$ acts transitively on $\mathcal H(E/F)_D$;
2. the stabilizer in $\mathcal B\times T_{2,E}(\mathbb A_D)$ of any $\boldsymbol\alpha$ is $\{(({}^a1,{}^b1),bc/a): a\in\mathcal E^{\mathrm{glob},0}_D,\ b\in\mathcal E^{\mathrm{loc},0}_D,\ c\in T_{2,E}(\mathbb A_F)\}$; in particular the stabilizer in $T_{2,E}(\mathbb A_D)$ of $\mathfrak a\in\mathcal H(E/F)_D$ is $\mathcal E^{\mathrm{loc}}(E/F)^0_D\,\mathcal E^{\mathrm{glob}}(E/F)^0_D\,T_{2,E}(\mathbb A_F)$ (Cor. 6.6);
3. if $\boldsymbol\alpha,\boldsymbol\alpha_1$ are equivalent there is a unique $\gamma\in\mathcal B$ with $\boldsymbol\alpha_1={}^\gamma\boldsymbol\alpha$ (Cor. 6.5).

## Proof
(kott5 §2.1 p.9, §6.2 p.53-54.) (1) Given $\boldsymbol\alpha,\boldsymbol\alpha'$, choose $\gamma^g,\gamma^l$ moving $\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}}$ to $\alpha'^{\mathrm{glob}},\alpha'^{\mathrm{loc}}$ (same classes); then $\beta'$ and $\gamma^g\beta(\gamma^l)^{-1}$ both twist $\alpha'^{\mathrm{loc}}$ to $\alpha'^{\mathrm{glob}}$, so differ by a 1-cocycle in $Z^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))=B^1$ ([[t2-t3-h1-vanishing]]), i.e. by ${}^t1$. (2) $(\gamma,t)$ fixes $\boldsymbol\alpha$ iff $\gamma^g\in Z^1(\mathcal E^{\mathrm{glob},0})=B^1$, $\gamma^l\in Z^1(\mathcal E^{\mathrm{loc},0})=B^1$ (vanishing of $H^1$), say $\gamma^g={}^a1,\gamma^l={}^b1$, and ${}^t1\cdot{}^a1/{}^b1=1$, i.e. $ta/b\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}}=T_{2,E}(\mathbb A_F)$. (3) Two such $\gamma$ differ by a stabilizer element with $t=1$: $b/a=c^{-1}\in T_{2,E}(\mathbb A_F)$, so by [[glob-loc-intersection]](2) $a,b\in T_{2,E}(\mathbb A_F)$, whence ${}^a1={}^b1=1$.

## Notes
Independently tested in a finite model by `torsor_model.py` (G = C2, modules over $\mathbb F_3,\mathbb F_5$, $M=\mathbb F_p[C_2]^2$ or $^3$ with glob = diagonal, loc = first factor): transitivity, Stab = Gl + L + $M^G$ (including a model where $\mathcal H$ has several points), uniqueness of $\gamma$; negative controls: when glob = loc (Lemma 6.4 fails) $\gamma$ has $p$ solutions; when $H^1(G,M)$ is not absorbed, transitivity fails.
Typos on p.53 (excerpt verified against PNG): (i) the membership is printed as $\boldsymbol\alpha\in[\alpha^{\mathrm{loc}}_{E/F,D}]\times[\alpha^{\mathrm{glob}}_{E/F,D}]\times C^1(\ldots T_{2,E}(\mathbb A_D))\times C^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)$: the two classes are swapped relative to the names and there is a spurious fourth factor (a 3-tuple is meant); (ii) '$\mathcal B(E/F)_D\times T_{2,E}(\mathbb A_E)_D$' should be $T_{2,E}(\mathbb A_D)$; (iii) $\gamma^{\mathrm{loc}}$ valued in '$\mathcal E(E/F)^{\mathrm{loc}}_D$' means $\mathcal E^{\mathrm{loc}}(E/F)^0_D$.
Intuition: $\mathcal H(E/F)$ is like choosing decomposition groups above each place (p.3, p.11); the stabilizer is large, so a $t$ moving $\mathfrak a$ to $\mathfrak a'$ is far from unique — only cohomology is $t$-independent.
