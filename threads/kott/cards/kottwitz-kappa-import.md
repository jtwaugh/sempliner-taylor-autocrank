+++
title = "Kottwitz maps kappa for global and localized algebraic cohomology (imported)"
kind = "definition"
lifecycle = "active"
deps = [
    "kottwitz-localization-comparison",
    "cor-isomorphisms-tori",
    "inflation-comparison-maps",
    "local-global-restriction",
]
conventions = [
    "kappa",
    "lambda_g",
    "zv0",
]
sources = [
    "kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps",
    "kott5#section-5-2-local-kottwitz-map-kappa",
    "kott5#section-7-2-kottwitz-maps-kappa-on-b-f-g",
]
checks = []
+++

## Definition

(Imported hypothesis, kott5 §1 p.4, §2.2 p.18, §7.2 p.73-74; **not verified here**: it rests on R. Kottwitz, *B(G) for all local and global fields* [K] §9, §11, which is not registered in `library/`.)

Let $E/F$ be a finite Galois extension of number fields with $E$ totally complex, $\Gamma=\mathrm{Gal}(E/F)$, and $G/F$ a connected reductive group containing a maximal $F$-torus $T$ split by $E$. Then $\Lambda_G=X_*(T)/X_*(T^{\mathrm{SC}})$ (convention `lambda_g`), and its Galois action factors through $\Gamma$ because $\mathrm{Gal}(\overline F/E)$ acts trivially on $X_*(T)$. Let $\Gamma$ act diagonally on $\mathbb Z[V_E]\otimes\Lambda_G$ and $\mathbb Z[V_E]_0\otimes\Lambda_G$ (convention `zv0`), and put
$$j:(\mathbb Z[V_E]_0\otimes\Lambda_G)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma,\qquad \Sigma:(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma\to\Lambda_{G,\Gamma},\ \textstyle\sum_ww\otimes x_w\mapsto\sum_wx_w,$$
induced by the inclusion and by the ($\Gamma$-equivariant) augmentation.

We assume, as kott5 asserts by citing [K], that under kott5's identifications of $H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))$ and $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))$ with Kottwitz's global and localized algebraic cohomology there are unique maps
$$\kappa:H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))\to(\mathbb Z[V_E]_0\otimes\Lambda_G)_\Gamma,\qquad \kappa:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))\to(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma$$
such that: (K1) they are functorial in $G$; (K2) for $G=T'$ a torus split by $E$ they are the inverses of the bijections $\mathrm{cor}$ of [[cor-isomorphisms-tori]]; (K3) for $D\supset E$ finite Galois over $F$ (so $D$ is again totally complex and splits $T$), the maps $\rho_{D/E}:(\mathbb Z[V_D]\otimes\Lambda_G)_{\mathrm{Gal}(D/F)}\to(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma$ and $\rho_{D/E}:(\mathbb Z[V_D]_0\otimes\Lambda_G)_{\mathrm{Gal}(D/F)}\to(\mathbb Z[V_E]_0\otimes\Lambda_G)_\Gamma$ induced by $\mathbb Z[V_D]\to\mathbb Z[V_E]$, $u\mapsto u|_E$, are isomorphisms, and $\rho_{D/E}\circ\kappa_D\circ\inf_{D/E}=\kappa_E$, with $\inf_{D/E}$ as in [[inflation-comparison-maps]] (kott5 p.74 (5)); (K4) $\kappa\circ\mathrm{loc}=j\circ\kappa$, where $\mathrm{loc}$ is the localization map of [[local-global-restriction]], identified with Kottwitz's by [[kottwitz-localization-comparison]]. Locally, $\kappa$ on $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}_S)\cong\bigoplus_{v\in S}H^1_{\mathrm{alg}}(W_{E'_v/F_v},G(E'_v))$ is assembled from the local Kottwitz maps via Shapiro, $(\mathbb Z[V_{E,S}]\otimes\Lambda_G)_\Gamma\cong\bigoplus_{v\in S}\Lambda_{G,\mathrm{Gal}(E_w/F_v)}$ ($w|v$ fixed).

## Notes

Created 2026-12-08 after a blind-referee GAP on `kottwitz-kappa-properties` (cc4905b): the existence/uniqueness of $\kappa$ and properties (1)-(4) are Kottwitz's and were presented there as a proved claim. Isolated here, like [[kottwitz-localization-comparison]], so the dependence on [K] is visible in the DAG.
To discharge: register [K], excerpt §9, §11 and Prop. 15.1, and check (K2)-(K4) against kott5's cocycle models.
Direction of (K3), resolved 2026-12-08: kott5 p.74 (5) (§7.2, PNG verified) states that $\kappa\circ\inf_{D/E}$ "equals the composite of the natural isomorphisms $(\mathbb Z[V_{D,S}]\otimes\Lambda_G)_{\mathrm{Gal}(D/F)}\xrightarrow\sim(\mathbb Z[V_{E,S}]\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}$ [and the $\mathbb Z[V]_0$ analogue] (induced by $u\mapsto u|_E$) with $\kappa$", i.e. $\rho_{D/E}\circ\kappa_D\circ\inf_{D/E}=\kappa_E$; (K3) now says exactly this. The earlier reading $\kappa_D\circ\inf_{D/E}=r_{D/E}\circ\kappa_E$ with the transfer $r_{D/E}:w\mapsto\sum_{u|w}u$ was wrong: $\rho_{D/E}\circ r_{D/E}$ is multiplication by the number of places of $D$ above $w$ on the $w$-component, so $r_{D/E}\ne\rho_{D/E}^{-1}$ in general (flagged by the blind referee of [[loc-onto-ker-kappabar]] at 5c6ec0c). [[kottwitz-kappa-properties]] does not use (K3); [[kottwitz-cartesian-square-import]] (B1) restates it at colimit level.
