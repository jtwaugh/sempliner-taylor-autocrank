+++
title = "Kottwitz corestriction isomorphisms for tori and their compatibility with localization"
lifecycle = "active"
deps = [
    "cor-cocycle-twist",
    "zt-transport-and-loc-twist",
]
conventions = ["cor"]
sources = ["kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps"]
checks = []
+++

## Statement
Let $T/F$ be a torus split by $E$, $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathfrak a\in\mathcal H(E/F)$. The maps $\mathrm{cor}^{\mathrm{glob}}_{\boldsymbol\alpha}=\mathrm{cor}_{\alpha^{\mathrm{glob}}}:\mathbb Z[V_E]_0\otimes X_*(T)=\mathrm{Hom}(T_{3,E},T)\to Z^1_{\mathrm{alg}}(\mathcal E_3(E/F)_{\mathfrak a},T(E))$ and $\mathrm{cor}^{\mathrm{loc}}_{\boldsymbol\alpha}:\mathbb Z[V_E]\otimes X_*(T)\to Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{\mathfrak a},T(\mathbb A_E))$ induce bijections
$$\mathrm{cor}^{\mathrm{glob}}:(\mathbb Z[V_E]_0\otimes X_*(T))_{\mathrm{Gal}(E/F)}\xrightarrow{\sim}H^1_{\mathrm{alg}}(\mathcal E_3(E/F),T(E)),\quad\mathrm{cor}^{\mathrm{loc}}:(\mathbb Z[V_E]\otimes X_*(T))_{\mathrm{Gal}(E/F)}\xrightarrow{\sim}H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F),T(\mathbb A_E))$$
independent of $\boldsymbol\alpha$ and $\mathfrak a$, with $\mathrm{loc}\circ\mathrm{cor}^{\mathrm{glob}}=\mathrm{cor}^{\mathrm{loc}}$ on cohomology but $\mathrm{loc}_{\mathfrak a}\circ\mathrm{cor}^{\mathrm{glob}}_{\boldsymbol\alpha}\ne\mathrm{cor}^{\mathrm{loc}}_{\boldsymbol\alpha}$ in general on cocycles (they differ by the coboundary of $b=\prod_\eta\eta^{-1}\chi(\beta(\eta))^{-1}$).

## Proof
(kott5 §2.2 p.17-18; §7.2 p.73.) Bijectivity is Kottwitz's theorem ([K] formula (9.1) globally; the local case reduces to local Tate-Nakayama) and is quoted, not reproved. Independence of $\boldsymbol\alpha$ within the class and of $\mathfrak a$: changing the representative by $i_\beta$ changes $\mathrm{cor}$ by a coboundary ([[cor-cocycle-twist]](2)) and $z_t$ acts trivially on cohomology ([[zt-transport-and-loc-twist]]). The compatibility with loc is [[cor-cocycle-twist]](3) (Lemma 7.2): the two cocycles differ by the coboundary of $b$, which is trivial in cohomology but not on cocycles.

## Notes
Bijectivity is an external input (Kottwitz, Isocrystals with additional structure II, §9-11); the cocycle-level discrepancy (the reason §8 has to introduce $\bar b_{\mathfrak a^+,v,\mu,\tau}$) is verified in finite models via `cor_twist_and_loc.py`.
The element $b$ is only defined modulo choices; the rigidification $\mathfrak a^+$ is what makes a canonical choice possible (Lemma 8.12(1)).
