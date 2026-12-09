+++
title = "Localization maps B(F,G) basic onto the kernel of kappa-bar with finite fibres"
lifecycle = "active"
deps = [
    "kottwitz-kappa-properties",
    "kottwitz-cartesian-square-import",
    "kottwitz-kappa-import",
]
conventions = [
    "kappa",
    "lambda_g",
    "zv0",
]
sources = [
    "kott5#lemma-7-3-loc-onto-ker-kappabar-with-finite",
    "kott5#section-7-2-kottwitz-maps-kappa-on-b-f-g",
]

[[checks]]
id = "loc_fibres_kerj"
kind = "falsification"
path = "checks/loc_fibres_kerj.py"
runner = "py"
fresh_checker = false
description = "Finite models (C2, S3, V4, D4 on place-sets, Lambda with sign/permutation/rotation actions and torsion): Shapiro projection pi_v well defined and beta = pi_v o j; ker(j_Gamma) finite and killed by |Gamma|; negative controls with ker j != 0"
+++

## Statement
Let $F$ be a number field and $G/F$ a connected reductive group. Let $B(F,G)_{\mathrm{basic}}$, $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$, $\mathrm{loc}$, admissible fields $E$ and the maps $\kappa$ be as in [[kottwitz-cartesian-square-import]], and for admissible $E$ put $\bar\kappa=\Sigma\circ\kappa:B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}\to\Lambda_{G,\Gamma_E}$ ($\Sigma$ as in [[kottwitz-kappa-import]]); $\ker\bar\kappa$ does not depend on the admissible $E$. Then $\mathrm{loc}(B(F,G)_{\mathrm{basic}})\subset\ker\bar\kappa$, and $\mathrm{loc}:B(F,G)_{\mathrm{basic}}\to\ker\bar\kappa$ is surjective with finite fibres (kott5 Lemma 7.3).

## Proof
Fix an admissible $E$ (one exists; see [[kottwitz-cartesian-square-import]], Notes), write $\Gamma=\Gamma_E$, $\Lambda=\Lambda_G$, and let all $\kappa$'s take values at level $E$ via (B1). The colimit over $E$ is absorbed by (B1): every statement below concerns elements of $B(F,G)_{\mathrm{basic}}$, $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$, $B(F_v,G)_{\mathrm{basic}}$ and their images in fixed level-$E$ groups, so no choice of a representing level is needed.

*Independence of $E$.* For admissible $E\subset D$, $\Sigma_E\circ\rho_{D/E}=\bar\rho\circ\Sigma_D$, where $\bar\rho:\Lambda_{\Gamma_D}\to\Lambda_{\Gamma_E}$ is induced by the identity of $\Lambda$ (on generators, $u\otimes x\mapsto u|_E\otimes x\mapsto x$). Since $\Gamma_D$ acts on $\Lambda$ through $\Gamma_E$ and $\Gamma_D\to\Gamma_E$ is onto, $\bar\rho$ is an isomorphism; with (B1) this gives $\bar\kappa_E=\bar\rho\circ\bar\kappa_D$, so $\ker\bar\kappa_E=\ker\bar\kappa_D$. Any two admissible fields lie in a common admissible one (their compositum is Galois over $F$, totally complex, and splits any maximal $F$-torus that either of them splits), so $\ker\bar\kappa$ is independent of $E$.

*Image in $\ker\bar\kappa$.* By (B2), $\kappa\circ\mathrm{loc}=j\circ\kappa$, and $\Sigma\circ j=0$ ([[kottwitz-kappa-properties]] (1), whose proof gives $\Sigma\circ j=0$ already before coinvariants). So $\bar\kappa\circ\mathrm{loc}=\Sigma\circ j\circ\kappa=0$.

*Lemma S (bottom row of the cartesian square).* For $v|\infty$, $\beta(\lambda)_v=\pi_v(j\lambda)$ for all $\lambda\in(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma$, with $\beta$, $\pi_v$ as in [[kottwitz-cartesian-square-import]]. Indeed, the places $w|v$ are exactly the $\sigma^{-1}\tilde v$ with $\sigma$ running over $\Gamma_{E,\tilde v}\backslash\Gamma$, each once, and for $w=\sigma^{-1}\tilde v$ one may take $\sigma_w=\sigma$. Hence for $\lambda=\sum_ww\otimes\lambda_w$, $\pi_v(j\lambda)=\sum_{w|v}\sigma_w\lambda_w=\sum_{\sigma\in\Gamma_{E,\tilde v}\backslash\Gamma}\sigma\lambda_{\sigma^{-1}\tilde v}=\beta(\lambda)_v$. (The value of $\pi_v$ does not depend on the choice of $\sigma_w$ in $\Gamma_{E,\tilde v}\sigma_w$, since $\Gamma_{E,\tilde v}$ acts trivially on $\Lambda_{\Gamma_{E,\tilde v}}$, and $\pi_v$ kills $\tau(w\otimes x)-w\otimes x$ because $\sigma_{\tau w}\in\Gamma_{E,\tilde v}\sigma_w\tau^{-1}$. Both facts and Lemma S are tested in `checks/loc_fibres_kerj.py`.)

*Surjectivity.* Let $\boldsymbol\psi\in B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$ with $\bar\kappa(\boldsymbol\psi)=0$, i.e. $\Sigma(\kappa\boldsymbol\psi)=0$. By [[kottwitz-kappa-properties]] (2) ($\operatorname{im}j=\ker\Sigma$) there is $\lambda\in(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma$ with $j\lambda=\kappa\boldsymbol\psi$. For $v|\infty$ put $x_v=\mathrm{res}_v\boldsymbol\psi\in B(F_v,G)_{\mathrm{basic}}$. By (B2) and Lemma S, $\kappa_v(x_v)=\pi_v(\kappa\boldsymbol\psi)=\pi_v(j\lambda)=\beta(\lambda)_v$. By the cartesian square (B4) there is $\boldsymbol\phi\in B(F,G)_{\mathrm{basic}}$ with $\kappa\boldsymbol\phi=\lambda$ and $\mathrm{res}_v\mathrm{loc}\boldsymbol\phi=\mathrm{res}_v\boldsymbol\psi$ for all $v|\infty$. For finite $v$, (B2) applied to $\mathrm{loc}\boldsymbol\phi$ and to $\boldsymbol\psi$ gives
$$\kappa_v(\mathrm{res}_v\mathrm{loc}\boldsymbol\phi)=\pi_v(\kappa\,\mathrm{loc}\boldsymbol\phi)=\pi_v(j\kappa\boldsymbol\phi)=\pi_v(j\lambda)=\pi_v(\kappa\boldsymbol\psi)=\kappa_v(\mathrm{res}_v\boldsymbol\psi),$$
so $\mathrm{res}_v\mathrm{loc}\boldsymbol\phi=\mathrm{res}_v\boldsymbol\psi$ by injectivity of $\kappa_v$ (B5). Thus $\mathrm{res}_v\mathrm{loc}\boldsymbol\phi=\mathrm{res}_v\boldsymbol\psi$ for every place $v$, and $\mathrm{loc}\boldsymbol\phi=\boldsymbol\psi$ by the bijectivity of $(\mathrm{res}_v)_v$ (B3).

*Lemma K ($\ker j$ is finite).* Tensoring the $\Gamma$-equivariant sequence $0\to\mathbb Z[V_E]_0\to\mathbb Z[V_E]\xrightarrow{\deg}\mathbb Z\to0$, which is split over $\mathbb Z$, with $\Lambda$ gives an exact sequence of $\Gamma$-modules $0\to\mathbb Z[V_E]_0\otimes\Lambda\to\mathbb Z[V_E]\otimes\Lambda\to\Lambda\to0$ (as in [[kottwitz-kappa-properties]]). Its long exact sequence in group homology contains $H_1(\Gamma,\Lambda)\xrightarrow{\partial}(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\xrightarrow{j}(\mathbb Z[V_E]\otimes\Lambda)_\Gamma$, so $\ker j=\operatorname{im}\partial$ is a quotient of $H_1(\Gamma,\Lambda)$. Since $\Gamma$ is finite, $\mathbb Z$ has a resolution by finitely generated free $\mathbb Z[\Gamma]$-modules, so $H_1(\Gamma,\Lambda)$ is a finitely generated abelian group ($\Lambda$ is finitely generated). It is also killed by $|\Gamma|$, because $\mathrm{cor}\circ\mathrm{res}:H_1(\Gamma,\Lambda)\to H_1(1,\Lambda)=0\to H_1(\Gamma,\Lambda)$ is multiplication by $|\Gamma|$. A finitely generated torsion abelian group is finite, so $\ker j$ is finite.

*Finite fibres.* Let $\boldsymbol\phi_0,\boldsymbol\phi\in B(F,G)_{\mathrm{basic}}$ with $\mathrm{loc}\boldsymbol\phi=\mathrm{loc}\boldsymbol\phi_0$. By (B2), $j(\kappa\boldsymbol\phi)=\kappa(\mathrm{loc}\boldsymbol\phi)=\kappa(\mathrm{loc}\boldsymbol\phi_0)=j(\kappa\boldsymbol\phi_0)$, so $\kappa\boldsymbol\phi\in\kappa\boldsymbol\phi_0+\ker j$, a finite set by Lemma K. By (B4) each fibre of $\kappa$ on $B(F,G)_{\mathrm{basic}}$ is finite. Hence the fibre $\mathrm{loc}^{-1}(\mathrm{loc}\boldsymbol\phi_0)$ lies in a finite union of finite sets, so it is finite.

## Notes
Faithful to kott5 Lemma 7.3 for surjectivity. Injectivity of $\kappa$ on $B(F_v,G)_{\mathrm{basic}}$ for finite $v$, used silently in the printed proof, is made explicit as (B5) of [[kottwitz-cartesian-square-import]].
Typos in the printed proof (p.75, verified on PNG): '$\bar\kappa(\boldsymbol\psi)=1$' (should be $=0$ / trivial — multiplicative vs additive); '$\boldsymbol\phi\in B^(F,G)_{\mathrm{basic}}$' (stray parenthesis); '$\kappa\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\kappa\mathrm{res}^\infty\boldsymbol\psi$, so that $\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi=\kappa\mathrm{res}^\infty\boldsymbol\psi$' — the second $\kappa$ is spurious.
2026-12-08 revision after blind-referee GAP on 7133445: (i) the hypotheses ($F$ a number field, $G$ connected reductive, admissible $E$) are now in the Statement; (ii) Kottwitz's inputs (colimit compatibility of $\kappa$, $\kappa\circ\mathrm{loc}=j\circ\kappa$, Shapiro compatibility $\kappa_v\circ\mathrm{res}_v=\pi_v\circ\kappa$, $B^{\mathrm{loc}}=\bigoplus_vB(F_v,-)$, Prop. 15.1, local injectivity) are isolated in [[kottwitz-cartesian-square-import]], with a new excerpt for kott5 §7.2 pp.72-75; (iii) **the finite-fibre argument deviates from the printed one.** kott5 twists by $\boldsymbol\phi$ to the inner form ${}^\phi G$ and uses finiteness of $\ker^1(F,{}^\phi G)$. That needs the twisting bijection for $\mathcal E_3$-cocycles (p.15-16), equality of $\boldsymbol\nu$, and [[kernel-of-loc-is-ker1]] for the twisted group in the colimit, none of which are carded. The present argument uses only the finiteness of the $\kappa$-fibres (stated by kott5 p.75 as a consequence of Prop. 15.1) and the finiteness of $\ker j$ (Lemma K). The deps `kernel-of-loc-is-ker1`, `local-global-restriction`, `kottwitz-localization-comparison` were dropped from this card; the last two enter through the import card.
