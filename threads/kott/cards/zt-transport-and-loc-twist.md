+++
title = "Transport of algebraic cocycles along the pro-torus action and the twist of the localization map"
lifecycle = "active"
deps = [
    "h-torsor-stabilizer",
    "ext-uniqueness",
    "halg-independent-of-extension",
]
conventions = [
    "z_t",
    "loc_a",
    "nu",
    "zalg",
]
sources = [
    "kott5#section-2-1-h-e-f-d-torsor-and-z-t-relations",
    "kott5#section-2-2-transport-maps-z-t-on-algebraic",
]
checks = [
    { id = "torsor_model_zt", kind = "falsification", runner = "py", path = "checks/torsor_model.py" },
    { id = "cor_twist_loc_twist", kind = "falsification", runner = "py", path = "checks/cor_twist_and_loc.py" },
]
+++

## Statement
For $\mathfrak a\in\mathcal H(E/F)_D$ and $t\in T_{2,E}(\mathbb A_D)$ there are canonical isomorphisms of extensions $\mathfrak z_t:\mathcal E^?(E/F)_{D,\mathfrak a}\xrightarrow{\sim}\mathcal E^?(E/F)_{D,{}^t\mathfrak a}$ (for each $?\in\{\mathrm{glob},\mathrm{loc},2,3,W,\ldots\}$) and induced bijections $z_t=((\mathfrak z_t)^{-1})^*$ on $Z^1_{\mathrm{alg}}$, such that:
1. $z_t$ preserves basic subsets, is functorial in $G$, $G(A_D)$-equivariant, $\boldsymbol\nu\circ z_t=\boldsymbol\nu$, $z_{t_1t_2}=z_{t_1}\circ z_{t_2}$, $z_t(\psi\phi)=z_t(\psi)z_t(\phi)$.
2. $\mathfrak z_t$ commutes with all maps of the diagram except: $\mathfrak z_t\circ\mathrm{loc}_{\mathfrak a}=\mathrm{conj}_t\circ\mathrm{loc}_{{}^t\mathfrak a}\circ\mathfrak z_t$ and $\mathrm{conj}_{t_w}\circ\mathfrak z_t\circ\iota^{\mathfrak a}_w=\iota^{{}^t\mathfrak a}_w\circ\mathfrak z_t$; on cocycles $(\mathrm{loc}_{{}^t\mathfrak a}\circ z_t)(\phi)={}^{\boldsymbol\nu_\phi(t)}(z_t\circ\mathrm{loc}_{\mathfrak a})(\phi)$.
3. For any $t\in T_{2,E}(\mathbb A_D)$ and $a\in T_{2,E}(\mathbb A_F)$, $b\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$, $c\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$: $z_{abct}(\phi)={}^{\boldsymbol\nu_\phi(b)}z_t(\phi)$ on $Z^1_{\mathrm{alg}}(\mathcal E_3)$, $Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{glob}})$ and $z_{abct}(\phi)={}^{\boldsymbol\nu_\phi(c^{-1})}z_t(\phi)$ on the other cocycle sets.
4. Hence the maps induced on $H^1_{\mathrm{alg}}$ depend only on $(\mathfrak a,{}^t\mathfrak a)$, $H^1_{\mathrm{alg}}(\mathcal E^?(E/F)_{D,\mathfrak a},G(A_D))$ (and its basic part) is canonically independent of $\mathfrak a$, and $\mathrm{loc}:H^1_{\mathrm{alg}}(\mathcal E_3)\to H^1_{\mathrm{alg}}(\mathcal E_2)$ is independent of $\mathfrak a$.

## Proof
(kott5 §2.1 p.11-12, §2.2 p.16, §6.2 p.55-56, §7.1 p.70-71.) Choose $\boldsymbol\alpha\in\mathfrak a$; then ${}^t\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},{}^t\beta)\in{}^t\mathfrak a$ has the same $\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}}$, so all the extensions (built from $\alpha^{\mathrm{glob}}$, $\alpha^{\mathrm{loc}}$ only) are literally equal and $\mathfrak z_t$ is the identity on representatives; it is well defined because changing $\boldsymbol\alpha$ by $\gamma\in\mathcal B$ changes both sides by the same canonical $i_\gamma$ ([[h-torsor-stabilizer]] gives uniqueness of $\gamma$). Only the maps involving $\beta$ change: $\mathrm{loc}_{\boldsymbol\alpha}=i_{\beta^{-1}}$ and ${}^t\beta^{-1}={}^{t^{-1}}(\beta^{-1})$, so by [[ext-uniqueness]](2) $\mathrm{loc}_{{}^t\boldsymbol\alpha}=\mathrm{conj}_{t^{-1}}\circ\mathrm{loc}_{\boldsymbol\alpha}$, giving (2) for extensions; on cocycles, the computation of [[halg-independent-of-extension]](2) turns $\mathrm{conj}_t$ into the coboundary action of $\boldsymbol\nu_\phi(t)$; similarly for $\iota_w$ via $\pi_w\circ\beta$. (3) If ${}^t\mathfrak a=\mathfrak a$ with $t=abc$ as stated then (stabilizer computation, additive form) the unique $\gamma$ with ${}^{t}\boldsymbol\alpha={}^\gamma\boldsymbol\alpha$ is $\gamma=({}^b1,{}^{c^{-1}}1)$, and $\mathfrak z_t=i_\gamma^{-1}$; since $i_{{}^b1}=\mathrm{conj}_b$, $z_t(\phi)=\phi\circ\mathrm{conj}_b={}^{\nu(b)}\phi$ on the glob side and ${}^{\nu(c^{-1})}\phi$ on the loc side; for general $t$ compose with $z_t$. (4) follows since cohomology classes are insensitive to coboundary twists.

## Notes
Independently verified in finite models: `cor_twist_and_loc.py` checks $\mathrm{loc}_{{}^t\mathfrak a}(\phi)={}^{\nu_\phi(t)}\mathrm{loc}_{\mathfrak a}(\phi)$ for random algebraic cocycles; `torsor_model.py` checks (3) exactly (unique $\gamma$, $z_t=\phi\circ i_\gamma$, glob side ${}^{\nu(b)}$, loc side ${}^{\nu(c^{-1})}$) and shows that the *printed* hypothesis is wrong.
ERRATUM (p.17, p.70, p.72 — three occurrences, verified on the PNG of p.17): '$a\in T_{2,E}(\mathbb A_F)$ and $b\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$ and $c\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$' — $c$ must lie in $\mathcal E^{\mathrm{loc}}(E/F)^0_D$ (cf. the stabilizer $\mathcal E^{\mathrm{loc}}\mathcal E^{\mathrm{glob}}T_{2,E}(\mathbb A_F)$). With $c\in\mathcal E^{\mathrm{glob}}$ the glob-side formula is false in the finite model (the twist becomes ${}^{\nu(bc)}$). Also the letter $a$ clashes with $\mathfrak a$ (cosmetic). p.70: '$t\in T_{2,E}(\mathbb A_E)$ with $\mathfrak a'={}^t\mathfrak a$' should read $\mathbb A_D$.
Sign/direction convention worth recording: $z_t(\phi)=\phi\circ\mathfrak z_t^{-1}$, and when ${}^t\mathfrak a=\mathfrak a$, $\mathfrak z_t=i_\gamma^{-1}$ where ${}^t\boldsymbol\alpha={}^\gamma\boldsymbol\alpha$.
