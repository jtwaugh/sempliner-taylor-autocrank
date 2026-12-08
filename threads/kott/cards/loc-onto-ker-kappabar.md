+++
title = "Localization maps B(F,G) basic onto the kernel of kappa-bar with finite fibres"
lifecycle = "active"
deps = [
    "kottwitz-kappa-properties",
    "kernel-of-loc-is-ker1",
    "local-global-restriction",
    "kottwitz-localization-comparison",
]
conventions = [
    "kappa",
    "ker1",
]
sources = ["kott5#lemma-7-3-loc-onto-ker-kappabar-with-finite"]
checks = []
+++

## Statement
With $B(F,G)_{\mathrm{basic}}=\varinjlim_EH^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))_{\mathrm{basic}}$ and $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}=\varinjlim_EH^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))_{\mathrm{basic}}$, the map $\mathrm{loc}:B(F,G)_{\mathrm{basic}}\to\ker\bar\kappa\subset B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$ is surjective with finite fibres (Lemma 7.3).

## Proof
(kott5 Lemma 7.3, p.75.) Surjectivity: given $\boldsymbol\psi$ with $\bar\kappa(\boldsymbol\psi)=0$, lift $\kappa(\boldsymbol\psi)$ to $\lambda\in(\Lambda_G\otimes\mathbb Z[V_E]_0)_\Gamma$ ([[kottwitz-kappa-properties]], right exactness). The image of $\lambda$ in $\prod_{v|\infty}\Lambda_{G,\mathrm{Gal}(E_{\tilde v}/F_v)}$ equals that of $\kappa(\mathrm{res}_\infty\boldsymbol\psi)$, so by Kottwitz's cartesian square (Prop. 15.1 of [K], p.74) there is $\boldsymbol\phi\in B(F,G)_{\mathrm{basic}}$ with $\mathrm{res}_\infty\mathrm{loc}\boldsymbol\phi=\mathrm{res}_\infty\boldsymbol\psi$ and $\kappa(\boldsymbol\phi)=\lambda$. Then $\kappa\,\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\kappa\,\mathrm{res}^\infty\boldsymbol\psi$, and since at finite places $\kappa:B(F_v,G)_{\mathrm{basic}}\to\Lambda_{G,\Gamma_v}$ is injective (Kottwitz), $\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\mathrm{res}^\infty\boldsymbol\psi$; with the archimedean equality and [[local-global-restriction]] (B^loc is the restricted product of the local B's), $\mathrm{loc}\boldsymbol\phi=\boldsymbol\psi$. Finite fibres: if $\mathrm{loc}\boldsymbol\phi=\mathrm{loc}\boldsymbol\phi'$ then $\boldsymbol\phi'\boldsymbol\phi^{-1}\in B(F,{}^\phi G)_{\mathrm{basic}}$ has trivial $\boldsymbol\nu$, hence lies in $H^1(\mathrm{Gal}(\overline F/F),{}^\phi G)$ and in fact in $\ker^1$ ([[kernel-of-loc-is-ker1]]), which is finite for reductive groups.

## Notes
Faithful paraphrase with one step made explicit (injectivity of $\kappa$ on $B(F_v,G)_{\mathrm{basic}}$ for finite $v$, which the printed proof uses silently).
Typos in the printed proof (p.75, verified on PNG): '$\bar\kappa(\boldsymbol\psi)=1$' (should be $=0$ / trivial — multiplicative vs additive); '$\boldsymbol\phi\in B^(F,G)_{\mathrm{basic}}$' (stray parenthesis); '$\kappa\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\kappa\mathrm{res}^\infty\boldsymbol\psi$, so that $\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\kappa\mathrm{res}^\infty\boldsymbol\psi$' — the second $\kappa$ is spurious. Also the finite-fibre argument identifies $\boldsymbol\phi'\boldsymbol\phi^{-1}$ (a 'product' of classes) as a class for the inner form ${}^\phi G$ via the bijection of p.16; that is legitimate but the reader must use the twisting bijection, not a group structure.
