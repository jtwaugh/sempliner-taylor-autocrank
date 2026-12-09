+++
title = "Kottwitz cartesian square and local injectivity for basic classes (imported)"
kind = "definition"
lifecycle = "active"
deps = [
    "kottwitz-kappa-import",
    "kottwitz-localization-comparison",
    "local-global-restriction",
]
conventions = [
    "kappa",
    "lambda_g",
    "zv0",
]
sources = [
    "kott5#section-7-2-kottwitz-maps-kappa-on-b-f-g",
]
checks = []
+++

## Definition
(Imported hypothesis, kott5 §7.1-7.2 pp.72-75; **not verified here**: it rests on R. Kottwitz, *B(G) for all local and global fields* [K], §§9, 11, Prop. 15.1, and on Kottwitz's local theory of $B(F_v,G)_{\mathrm{basic}}$; none of these is registered in `library/`.)

**Setting.** $F$ is a number field and $G/F$ a connected reductive group. Call a finite Galois extension $E/F$ *admissible* if $E$ is totally complex and $G$ contains a maximal $F$-torus split by $E$; for such $E$ put $\Gamma_E=\mathrm{Gal}(E/F)$ and use $\Lambda_G$, $\kappa$, $j$, $\Sigma$ as in [[kottwitz-kappa-import]]. For a place $v$ of $F$ and a place $\tilde v|v$ of $E$ write $\Gamma_{E,\tilde v}=\mathrm{Gal}(E_{\tilde v}/F_v)\subset\Gamma_E$. Following kott5 p.72, $B(F,G)_{\mathrm{basic}}=\varinjlim_EH^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))_{\mathrm{basic}}$ and $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}=\varinjlim_EH^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))_{\mathrm{basic}}$ (transition maps $\inf_{D/E}$, injective on cohomology, kott5 p.72), $B(F_v,G)_{\mathrm{basic}}$ is kott5's local analogue (p.15), and $\mathrm{loc}$, $\mathrm{res}_v$ are kott5's maps (p.72; at finite level [[local-global-restriction]]).

**Shapiro projection.** For $v\in V_F$, admissible $E$ and $\tilde v|v$, let $\pi_v:(\mathbb Z[V_E]\otimes\Lambda_G)_{\Gamma_E}\to\Lambda_{G,\Gamma_{E,\tilde v}}$ be induced by $w\otimes x\mapsto\sigma_wx$ if $w|v$, where $\sigma_w\in\Gamma_E$ is any element with $\sigma_ww=\tilde v$, and $w\otimes x\mapsto0$ if $w\nmid v$. (This is the "natural map" $(\mathbb Z[V_E]\otimes\Lambda_G)_{\Gamma_E}\to(\mathbb Z[V_{E,\{v\}}]\otimes\Lambda_G)_{\Gamma_E}\xrightarrow\sim\Lambda_{G,\mathrm{Gal}(E^0_v/F_v)}$ of kott5 p.74 (4), with $E^0_v=E_{\tilde v}$.)

We assume, as kott5 asserts by citing [K]:

**(B1) Colimit.** For admissible $E\subset D$ (both Galois over $F$) the maps $\rho_{D/E}:(\mathbb Z[V_D]_{(0)}\otimes\Lambda_G)_{\Gamma_D}\to(\mathbb Z[V_E]_{(0)}\otimes\Lambda_G)_{\Gamma_E}$ induced by $u\mapsto u|_E$ are isomorphisms and $\rho_{D/E}\circ\kappa_D\circ\inf_{D/E}=\kappa_E$, on both global and localized cohomology (kott5 p.74 (5)). Consequently, for each admissible $E$, $\kappa$ induces maps $\kappa:B(F,G)_{\mathrm{basic}}\to(\mathbb Z[V_E]_0\otimes\Lambda_G)_{\Gamma_E}$ and $\kappa:B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}\to(\mathbb Z[V_E]\otimes\Lambda_G)_{\Gamma_E}$, compatible with the $\rho_{D/E}$.

**(B2) Compatibilities.** With these maps: $\kappa\circ\mathrm{loc}=j\circ\kappa$ on $B(F,G)_{\mathrm{basic}}$ (kott5 p.74 (6); (K4) of [[kottwitz-kappa-import]]); and for every place $v$ there is $\kappa_v:B(F_v,G)_{\mathrm{basic}}\to\Lambda_{G,\Gamma_{E,\tilde v}}$ with $\kappa_v\circ\mathrm{res}_v=\pi_v\circ\kappa$ on $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$ (kott5 p.74 (4), the local $\kappa$ being Kottwitz's local map transported by the Shapiro decomposition).

**(B3) Local-global decomposition.** $(\mathrm{res}_v)_v:B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}\to\bigoplus_{v\in V_F}B(F_v,G)_{\mathrm{basic}}$ is a bijection (kott5 pp.72-73, $G$ connected; at finite level [[local-global-restriction]]).

**(B4) Cartesian square** ([K] Prop. 15.1, as stated on kott5 pp.74-75). For admissible $E$ let $\beta:(\mathbb Z[V_E]_0\otimes\Lambda_G)_{\Gamma_E}\to\prod_{v|\infty}\Lambda_{G,\Gamma_{E,\tilde v}}$, $\sum_ww\otimes\lambda_w\mapsto\big(\sum_{\sigma\in\Gamma_{E,\tilde v}\backslash\Gamma_E}\sigma\lambda_{\sigma^{-1}\tilde v}\big)_{v|\infty}$. Then the square with top row $(\mathrm{res}_v\circ\mathrm{loc})_{v|\infty}:B(F,G)_{\mathrm{basic}}\to\prod_{v|\infty}B(F_v,G)_{\mathrm{basic}}$, vertical maps $\kappa$ and $\prod_{v|\infty}\kappa_v$, and bottom row $\beta$, commutes and is cartesian: for every $\lambda$ and $(x_v)_{v|\infty}$ with $\kappa_v(x_v)=\beta(\lambda)_v$ for all $v|\infty$ there is exactly one $\boldsymbol\phi\in B(F,G)_{\mathrm{basic}}$ with $\kappa(\boldsymbol\phi)=\lambda$ and $\mathrm{res}_v\mathrm{loc}\boldsymbol\phi=x_v$ ($v|\infty$). Moreover (kott5 p.75) the fibres of $\kappa:B(F,G)_{\mathrm{basic}}\to(\mathbb Z[V_E]_0\otimes\Lambda_G)_{\Gamma_E}$ are finite.

**(B5) Local injectivity at finite places.** For every finite place $v$ of $F$, $\kappa_v:B(F_v,G)_{\mathrm{basic}}\to\Lambda_{G,\Gamma_{E,\tilde v}}$ is injective. (Kottwitz's theorem that $\kappa_G:B(F_v,G)_{\mathrm{basic}}\to\pi_1(G)_{\mathrm{Gal}(\overline F_v/F_v)}$ is bijective for $p$-adic $F_v$ and connected reductive $G$, together with $\pi_1(G)_{\mathrm{Gal}(\overline F_v/F_v)}=\Lambda_{G,\Gamma_{E,\tilde v}}$, since the action on $\Lambda_G$ factors through $\Gamma_E$ and the image of $\mathrm{Gal}(\overline F_v/F_v)$ is $\Gamma_{E,\tilde v}$; this uses the identification of kott5's $B(F_v,G)$ and $\kappa_v$ with Kottwitz's, cf. [[kottwitz-localization-comparison]].)

## Notes
Created 2026-12-08 after the blind-referee GAP on `loc-onto-ker-kappabar` (7133445), which flagged that Kottwitz Prop. 15.1, local injectivity, the colimit over $E$, and the Shapiro compatibilities were used without a registered source or import. Like [[kottwitz-kappa-import]] and [[kottwitz-localization-comparison]], this card isolates the dependence on [K] in the DAG.
(B1) direction: kott5 p.74 (5) (PNG verified) gives the transition maps via $u\mapsto u|_E$ and calls them isomorphisms; (B1) is the colimit-level form of (K3) of [[kottwitz-kappa-import]], which was corrected on 2026-12-08 to this form (it previously used the transfer $w\mapsto\sum_{u|w}u$).
(B5) is not stated in kott5; the printed proof of Lemma 7.3 uses it silently ("so that $\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\mathrm{res}^\infty\boldsymbol\psi$"). Reference from memory, unverified: Kottwitz, *Isocrystals with additional structure*, Compositio 56 (1985), Prop. 5.6 ($B(G)_{\mathrm{basic}}\cong X^*(Z(\widehat G)^\Gamma)$), and Compositio 109 (1997), §7 ($X^*(Z(\widehat G)^\Gamma)\cong\pi_1(G)_\Gamma$).
Admissible $E$ are cofinal among finite Galois $E/F$: given $E_1$, take the compositum with the splitting field of a maximal $F$-torus and an imaginary quadratic field.
To discharge: register [K], excerpt Prop. 15.1 and §§9, 11, and the local result behind (B5).
