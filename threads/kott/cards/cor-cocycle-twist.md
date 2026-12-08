+++
title = "Corestriction cocycles and their behaviour under change of 2-cocycle"
lifecycle = "active"
deps = ["ext-uniqueness"]
conventions = [
    "cor",
    "twist_beta",
    "loc_a",
]
sources = ["kott5#section-4e-corestriction-cocycle-and-twist"]
checks = [
    { id = "cor_twist_and_loc", kind = "falsification", runner = "py", path = "checks/cor_twist_and_loc.py" },
]
+++

## Statement
Let $\Gamma$ be finite, $\alpha\in Z^2(\Gamma,\mathcal E^0)$, $G$ an abelian group with $\Gamma$-action, and $\nu:\mathcal E^0\to G$ a homomorphism. Define $\mathrm{cor}_\alpha\nu$ on $\mathcal E_\alpha$ by $(\mathrm{cor}_\alpha\nu)(e_\alpha(\sigma))=\prod_{\eta\in\Gamma}\eta^{-1}\nu(\alpha(\eta,\sigma))$ and on $\mathcal E^0$ by $\prod_{\eta}{}^{\eta^{-1}}\nu$ (where $({}^{\eta^{-1}}\nu)(x)=\eta^{-1}\nu(\eta x)$). Then:
1. $\mathrm{cor}_\alpha\nu\in Z^1(\mathcal E_\alpha,G)$.
2. For $\beta:\Gamma\to\mathcal E^0$: $\ i_\beta^*(\mathrm{cor}_{{}^\beta\alpha}\nu)={}^{b}\mathrm{cor}_\alpha\nu$ with $b=\prod_{\eta\in\Gamma}\eta^{-1}\nu(\beta(\eta))^{-1}$, where ${}^b\phi(e)=b\,\phi(e)\,{}^{e}b^{-1}$.
3. (Lemma 7.2) If $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathfrak a\in\mathcal H(E/F)$, $T/F$ a torus split by $E$ and $\chi:T_{3,E}\to T$, then $\mathrm{loc}_{\mathfrak a}\mathrm{cor}_{\alpha^{\mathrm{glob}}}(\chi)={}^b\mathrm{cor}_{\alpha^{\mathrm{loc}}}(\chi)$ with $b=\prod_{\eta}\eta^{-1}\chi(\beta(\eta))^{-1}$.

## Proof
(kott5 §4(E) p.42; Lemma 7.2 p.73.) (1) is the specialisation of the general corestriction $\mathrm{cor}_{\mathcal R}$ to $\Delta=\{1\}$, $\mathcal R=\{e_\alpha(\sigma)\}$; for $e=e_\alpha(\sigma)$, $s=e_\alpha(\eta)$ one has $s e\, e_\alpha(\eta\sigma)^{-1}=\alpha(\eta,\sigma)\alpha(1,1)^{-1}$-type elements of $\mathcal E^0$, giving the displayed product. (2) is the computation printed on p.42: both sides have the same restriction to $\mathcal E^0$, and on $e_\alpha(\sigma)$ expand $\mathrm{cor}_{{}^\beta\alpha}\nu(\beta(\sigma)e(\sigma))$ using ${}^\beta\alpha(\eta,\sigma)=\alpha(\eta,\sigma)\beta(\eta\sigma)\beta(\eta)^{-1}\,{}^\eta\beta(\sigma)^{-1}$ and reindex $\eta\sigma\to\eta$ to get $\mathrm{cor}_\alpha\nu(e(\sigma))\cdot{}^\sigma\!\prod\eta^{-1}\nu(\beta(\eta))/\prod\eta^{-1}\nu(\beta(\eta))$, i.e. the coboundary action of $b$. (3) $\mathrm{loc}_{\boldsymbol\alpha}=i_{\beta^{-1}}:\mathcal E_{\alpha^{\mathrm{glob}}}\to\mathcal E_{\alpha^{\mathrm{loc}}}$ (pushed out to $T_{2,E}(\mathbb A_E)$), and $\mathrm{loc}_{\mathfrak a}$ on cocycles is $(\mathrm{loc}^*)^{-1}=i_\beta^*$; apply (2) with $\alpha=\alpha^{\mathrm{loc}}$ and ${}^\beta\alpha^{\mathrm{loc}}=\alpha^{\mathrm{glob}}$.

## Notes
Independently verified on finite models by `cor_twist_and_loc.py` (S3 acting on $\mathbb F_3[3\text{ pts}]$ with sign / permutation targets, $V_4$ over $\mathbb F_2$; $\nu$ random, NOT equivariant). It checks (1) the cocycle property (negative control: restricting by $\prod\eta^{-1}\circ\nu$ without the inner $\eta$ is not a cocycle), (2) the twist identity with the printed sign of $b$ (opposite sign fails), (3) Lemma 7.2 in the abstract shape, and the related rule $\mathrm{loc}_{{}^t\mathfrak a}(\phi)={}^{\nu_\phi(t)}\mathrm{loc}_{\mathfrak a}(\phi)$.
Remark: the restriction of $\mathrm{cor}_\alpha\nu$ to $\mathcal E^0$ is $\prod_r{}^{r^{-1}}\nu$ (Galois conjugates of $\nu$), matching the paper's $(\prod_{r\in\mathcal R}{}^{r^{-1}}\nu,\tilde\phi)$; this is why $\mathrm{cor}^{\mathrm{glob}}$ is defined on $\mathbb Z[V_E]_0\otimes X_*(T)$ and induces maps on coinvariants.
