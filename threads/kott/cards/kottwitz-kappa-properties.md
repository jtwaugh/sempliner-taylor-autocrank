+++
title = "Kottwitz maps kappa and the vanishing of kappa-bar after localization"
lifecycle = "active"
deps = [
    "kottwitz-kappa-import",
]
conventions = [
    "kappa",
    "lambda_g",
    "zv0",
]
sources = ["kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps"]
checks = [
    { id = "kappa_bar_exactness", kind = "falsification", runner = "py", path = "checks/kappa_bar_exactness.py" },
]
+++

## Statement
Let $E/F$, $G$, $\Gamma=\mathrm{Gal}(E/F)$, $\Lambda_G$, the Kottwitz maps $\kappa$, and $j,\Sigma$ be as in [[kottwitz-kappa-import]] (so $E$ is totally complex and $G$ contains a maximal $F$-torus split by $E$). Put $\bar\kappa=\Sigma\circ\kappa:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))\to\Lambda_{G,\Gamma}$. Then:
1. $\bar\kappa\circ\mathrm{loc}=0$ on $H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))$;
2. the sequence $(\mathbb Z[V_E]_0\otimes\Lambda_G)_\Gamma\xrightarrow{j}(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma\xrightarrow{\Sigma}\Lambda_{G,\Gamma}\to0$ is exact; in particular $\mathrm{im}(j)=\ker(\Sigma)$, so every $\lambda\in(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma$ with $\Sigma\lambda=0$ lifts along $j$.

## Proof
Write $\Lambda=\Lambda_G$; by [[kottwitz-kappa-import]] the $\mathrm{Gal}(\overline F/F)$-action on $\Lambda$ factors through $\Gamma$, and $\Gamma$ acts on $\mathbb Z[V_E]$ by permuting places.

*Equivariance.* The augmentation $\deg:\mathbb Z[V_E]\to\mathbb Z$, $\sum m_ww\mapsto\sum m_w$, is $\Gamma$-equivariant for the trivial action on $\mathbb Z$, since $\sigma$ permutes $V_E$; its kernel is $\mathbb Z[V_E]_0$, a $\Gamma$-submodule. Tensoring with $\Lambda$ (diagonal action) gives $\Gamma$-equivariant maps $\iota:\mathbb Z[V_E]_0\otimes\Lambda\to\mathbb Z[V_E]\otimes\Lambda$ and $\deg\otimes\mathrm{id}:\mathbb Z[V_E]\otimes\Lambda\to\mathbb Z\otimes\Lambda=\Lambda$, the latter being $\sum_ww\otimes x_w\mapsto\sum_wx_w$; indeed $\sigma(w\otimes x)=\sigma w\otimes\sigma x\mapsto\sigma x$. Hence both induce maps on $\Gamma$-coinvariants, which are $j$ and $\Sigma$.

*Exactness before coinvariants.* $0\to\mathbb Z[V_E]_0\to\mathbb Z[V_E]\xrightarrow{\deg}\mathbb Z\to0$ is exact and, $\mathbb Z$ being free, split as abelian groups (by $1\mapsto w_0$ for any fixed $w_0$). A split exact sequence stays exact after $-\otimes_{\mathbb Z}\Lambda$, so $0\to\mathbb Z[V_E]_0\otimes\Lambda\xrightarrow{\iota}\mathbb Z[V_E]\otimes\Lambda\xrightarrow{\deg\otimes\mathrm{id}}\Lambda\to0$ is an exact sequence of $\Gamma$-modules (no flatness of $\Lambda$ is needed; $\Lambda$ may have torsion).

*(2).* The coinvariants functor $M\mapsto M_\Gamma=\mathbb Z\otimes_{\mathbb Z[\Gamma]}M$ is right exact, so applying it gives the exact sequence $(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\xrightarrow{j}(\mathbb Z[V_E]\otimes\Lambda)_\Gamma\xrightarrow{\Sigma}\Lambda_\Gamma\to0$. ($j$ need not be injective; it is not claimed.)

*(1).* By (K4) of [[kottwitz-kappa-import]], $\kappa\circ\mathrm{loc}=j\circ\kappa$. Since $(\deg\otimes\mathrm{id})\circ\iota=0$ already before coinvariants, $\Sigma\circ j=0$. Hence $\bar\kappa\circ\mathrm{loc}=\Sigma\circ\kappa\circ\mathrm{loc}=\Sigma\circ j\circ\kappa=0$.

*Check.* `checks/kappa_bar_exactness.py` verifies $\Sigma\circ\iota=0$, equivariance of $\Sigma$, and $\mathrm{coker}(j_\Gamma)\cong\Lambda_\Gamma$ (equivalent to (2) by the Hopfian property, since $\Sigma$ induces a surjection $\mathrm{coker}(j)\to\Lambda_\Gamma$) for $S_3$ and $D_4$ acting on finite place-set models with fixed points and on $\Lambda$ with sign/permutation/rotation actions, including torsion $\Lambda$ ($\mathbb Z/2,\mathbb Z/3$, $(\mathbb Z/2)^2$).

## Notes
Paraphrase; the substantive inputs are Kottwitz's. Warning from the paper: this $\bar\kappa$ is not Kottwitz's $\bar\kappa$.
Notation slips: p.18 calls $\Lambda_G$ the 'arithmetic fundamental group' while p.24 defines it as the algebraic fundamental group $X_*(T)/X_*(T^{SC})$; p.18 writes $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_S,G(\mathbb A_E))$ with a stray $S$ (and p.73-74 states the $S$-version with $\mathbb A_{E,S}$). The hypothesis 'E totally complex' appears in §2.2 / §7.2 but not in the §1 statement.

2026-12-08 revision after blind-referee GAP on cc4905b: the Kottwitz inputs (existence/uniqueness of kappa, (1)-(4), identification of kott5's cohomology and loc with Kottwitz's) moved to the imported definition card [[kottwitz-kappa-import]], which depends on [[kottwitz-localization-comparison]]. This card now states and proves only the formal consequences; the hypotheses "E totally complex" and "split maximal torus" enter only through the import.
