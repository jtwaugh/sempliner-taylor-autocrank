+++
title = "Comparison maps between cocycle sets for a tower of Galois extensions"
lifecycle = "active"
deps = [
    "zt-transport-and-loc-twist",
    "h-torsor-stabilizer",
]
conventions = [
    "inf_t",
    "iota_eta",
]
sources = ["kott5#section-2-2-comparison-maps-inf-d-e-t"]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be finite Galois, $\mathfrak a_E\in\mathcal H(E/F)$, $\mathfrak a_D\in\mathcal H(D/F)$. Then there is $t\in T_{2,E}(\mathbb A_D)$ with $\eta_{D/E,*}\mathfrak a_D={}^t\inf_{D/E}\mathfrak a_E$, and
$$\inf_{D/E,t}=\eta_{D/E}^*\circ z_t\circ\inf_{D/E}:Z^1_{\mathrm{alg}}(\mathcal E^?(E/F)_{\mathfrak a_E},G(A_E))\to Z^1_{\mathrm{alg}}(\mathcal E^?(D/F)_{\mathfrak a_D},G(A_D))$$
satisfies: it is functorial in $G$, preserves basic subsets and products; on cohomology it is independent of $\mathfrak a_D,\mathfrak a_E,t$ and injective; $\mathrm{loc}_{\mathfrak a_D}(\inf_{D/E,t}\phi)={}^{\boldsymbol\nu_\phi(t)}\inf_{D/E,t}(\mathrm{loc}_{\mathfrak a_E}\phi)$; $\inf_{E/E,t}=z_t$; $\boldsymbol\nu_{\inf_{D/E,t}\phi}=\boldsymbol\nu_\phi\circ\eta_{D/E}$; and for $C\supset D$, $\mathfrak a_C$, $t'\in T_{2,D}(\mathbb A_C)$ with $\eta_{C/D,*}\mathfrak a_C={}^{t'}\inf_{C/D}\mathfrak a_D$: $\inf_{C/D,t'}\circ\inf_{D/E,t}=\inf_{C/E,\,t\,\eta_{D/E}(t')}$.

## Proof
(kott5 §2.2 p.16-17; §7.1 p.71-72; §6.2 Lemma 6.7.) Existence of $t$: $\eta_{D/E,*}\mathfrak a_D$ and $\inf_{D/E}\mathfrak a_E$ both lie in $\mathcal H(E/F)_D$, on which $T_{2,E}(\mathbb A_D)$ acts transitively ([[h-torsor-stabilizer]]). Each of the three maps is functorial, basic-preserving and $G(A_D)$-equivariant ($\inf_{D/E}$ from functoriality B/C of §4 along $\mathcal E^?(E/F)_{D,\mathfrak a}|_{\mathrm{Gal}(D/F)}\to\ldots$; $\eta^*$ by functoriality B along $\mathcal E^?(D/F)_{\mathfrak a}\to\mathcal E^?(E/F)_{\eta_*\mathfrak a}$). Independence of $t$ in cohomology: two choices differ by the stabilizer, on which $z$ acts by coboundaries ([[zt-transport-and-loc-twist]](3),(4)); independence of $\mathfrak a$'s: change $\mathfrak a$ by $s$ and absorb into $t$ using $z_t\circ\eta^*=\eta^*\circ z_{\eta(t)}$, $z_t\circ\inf=\inf\circ z_t$. Injectivity: inflation is injective on $H^1$-type sets here, $z_t$ is bijective, and $\eta^*$ is injective 'from its definition' (p.72). The loc rule comes from $\inf$ and $\eta^*$ commuting with loc and the $z_t$-twist rule. Composition: $\inf$'s compose, $\eta$'s compose, they commute, and the $t$'s compose by Lemma 6.7: $\eta_{C/E,*}\mathfrak a_C={}^{t\eta_{D/E}(t')}\inf_{C/E}\mathfrak a_E$.

## Notes
Faithful paraphrase; the injectivity of $\eta^*_{D/E}$ on cohomology is asserted 'from its definition' and I have not verified it independently — this is the step I would ask the referee to scrutinise (it presumably uses that $\eta^*$ is induced by a map of extensions which is an isomorphism on the quotient $\mathrm{Gal}(D/F)$ and the kernel map $\eta$ is compatible with $\iota$, $\eta\circ\iota=[D:E]$).
Same erratum as [[zt-transport-and-loc-twist]]: on p.17 and p.72 '$c\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$' should be $\mathcal E^{\mathrm{loc}}$.
Order of composition check: $\eta_{C/E,*}\mathfrak a_C=\eta_{D/E,*}({}^{t'}\inf_{C/D}\mathfrak a_D)={}^{\eta_{D/E}(t')}\inf_{C/D}\eta_{D/E,*}\mathfrak a_D={}^{\eta_{D/E}(t')t}\inf_{C/E}\mathfrak a_E$, consistent with Lemma 6.7/Cor. 8.7 and p.20 (verified on PNG: $t'\in T_{2,D}(\mathbb A_C)$, $t\in T_{2,E}(\mathbb A_D)$).
