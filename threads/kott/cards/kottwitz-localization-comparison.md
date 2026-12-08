+++
title = "Kottwitz comparison for the restriction of localization (imported)"
kind = "definition"
lifecycle = "active"
deps = ["local-global-restriction"]
conventions = []
sources = ["kott5#section-7-1-algebraicity-conditions-n-s-and"]
checks = []
+++

## Definition

(Imported hypothesis, kott5 §7.1 p.70, case $D=E$; **not verified here**.) Let $E/F$ be a finite Galois extension of number fields, $G/F$ a linear algebraic group, $v$ a place of $F$, and $E'_v/F_v$ a finite Galois extension abstractly isomorphic to $E_w/F_v$ for $w|v$. Let
$$\mathrm{res}_{E'_v/F_v}\circ j^*\circ\mathrm{loc}:H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))\longrightarrow H^1_{\mathrm{alg}}(W_{E'_v/F_v},G(E'_v))$$
be the composite of [[local-global-restriction]] (with $D=E$; it is independent of $\mathfrak a$ there). We assume, as kott5 asserts without proof, that this composite coincides with the localization map defined by Kottwitz in [K] (R. Kottwitz, *B(G) for all local and global fields*), under the identifications of kott5's $H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))$ and $H^1_{\mathrm{alg}}(W_{E'_v/F_v},G(E'_v))$ with Kottwitz's global and local algebraic cohomology.

## Notes

Created 2026-12-08 by user decision. The clause "$\mathrm{res}_{E'_v/F_v}\circ\mathrm{loc}$ is Kottwitz's localization map" was removed from the Statement of [[local-global-restriction]] and isolated here as an explicit import, so its dependence is visible in the DAG.

Why it is imported: kott5 p.70 asserts the comparison in one sentence ("coincides with the localization map defined by Kottwitz in [K]") without proof. Checking it requires Kottwitz's construction in [K], which is not registered in `library/`. Downstream use: `loc-onto-ker-kappabar` (via [K] Prop. 15.1).

To discharge this import: register [K], excerpt its definition of the localization map and of the identifications with algebraic cohomology, and compare them with kott5's $\mathrm{loc}_{\mathfrak a}$ (§6.2 p.55) and $\mathrm{res}_u$ (§7.1 p.70) on cocycle representatives. Then convert this card to a `claim` with a proof.

Printed notation on p.70 uses $E^0_v$, $D^0_v$ where this card writes $E'_v$, $D'_v$. Related errata on that page are recorded in route `erratum-res-dprime`.
