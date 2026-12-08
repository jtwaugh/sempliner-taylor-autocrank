+++
title = "Kottwitz maps kappa and the vanishing of kappa-bar after localization"
lifecycle = "active"
deps = [
    "cor-isomorphisms-tori",
    "inflation-comparison-maps",
    "place-lattice-coinvariants",
    "local-global-restriction",
]
conventions = [
    "kappa",
    "lambda_g",
    "zv0",
]
sources = ["kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps"]
checks = []
+++

## Statement
Suppose $E$ is totally complex and $G/F$ is (connected) reductive containing a maximal $F$-torus split by $E$. There are unique maps $\kappa:H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))\to(\mathbb Z[V_E]_0\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}$ and $\kappa:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),G(\mathbb A_E))\to(\mathbb Z[V_E]\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}$ which are functorial in $G$, equal $\mathrm{cor}^{-1}$ for tori, are compatible with $\inf_{D/E}$ via $u\mapsto u|_E$, and satisfy $\kappa\circ\mathrm{loc}=j\circ\kappa$ with $j:(\mathbb Z[V_E]_0\otimes\Lambda_G)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda_G)_\Gamma$. Consequently, with $\bar\kappa=\Sigma\circ\kappa:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}},G(\mathbb A_E))\to\Lambda_{G,\mathrm{Gal}(E/F)}$ ($\sum_w w\otimes x_w\mapsto\sum_w x_w$), $\bar\kappa\circ\mathrm{loc}=0$, and $\mathrm{im}(j)=\ker(\Sigma)$.

## Proof
(kott5 §1 p.4; §2.2 p.18; §7.2 p.73-74.) Existence/uniqueness and properties (1)-(4) are Kottwitz's ([K] §9, §11; locally via the decomposition $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}_S)\cong\bigoplus_{v\in S}H^1_{\mathrm{alg}}(W_{E_v'/F_v})$ and the local $\kappa$). The only new content is formal: $\Sigma\circ j=0$ because $\Sigma$ kills $\mathbb Z[V_E]_0\otimes\Lambda_G$ already before taking coinvariants, so $\bar\kappa\circ\mathrm{loc}=\Sigma\circ\kappa\circ\mathrm{loc}=\Sigma\circ j\circ\kappa=0$. Exactness $\mathrm{im}\,j=\ker\Sigma$: coinvariants are right exact and $0\to\mathbb Z[V_E]_0\otimes\Lambda\to\mathbb Z[V_E]\otimes\Lambda\to\Lambda\to0$ is exact.

## Notes
Paraphrase; the substantive inputs are Kottwitz's. Warning from the paper: this $\bar\kappa$ is not Kottwitz's $\bar\kappa$.
Notation slips: p.18 calls $\Lambda_G$ the 'arithmetic fundamental group' while p.24 defines it as the algebraic fundamental group $X_*(T)/X_*(T^{SC})$; p.18 writes $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_S,G(\mathbb A_E))$ with a stray $S$ (and p.73-74 states the $S$-version with $\mathbb A_{E,S}$). The hypothesis 'E totally complex' appears in §2.2 / §7.2 but not in the §1 statement.
