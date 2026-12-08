+++
title = "Classes with trivial algebraic part are ordinary Galois cohomology and the kernel of localization is ker1"
lifecycle = "active"
deps = [
    "zt-transport-and-loc-twist",
    "local-global-restriction",
]
conventions = [
    "ker1",
    "nu",
]
sources = ["kott5#section-2-2-kernel-of-loc-is-ker1"]
checks = []
+++

## Statement
(1) An algebraic cocycle $\phi$ with $\boldsymbol\nu_\phi=1$ factors through $\mathrm{Gal}(D/F)$, and this identifies $\{[\phi]\in H^1_{\mathrm{alg}}(\mathcal E_3(E/F)_D,G(D)):\boldsymbol\nu_\phi=1\}$ with $H^1(\mathrm{Gal}(D/F),G(D))$. (2) For $D\supset E\supset F$ finite Galois over a number field $F$, the kernel (fibre over the neutral class) of $\mathrm{loc}:H^1_{\mathrm{alg}}(\mathcal E_3(E/F)_D,G(D))\to H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_D,G(\mathbb A_D))$ is exactly $\ker^1(\mathrm{Gal}(D/F),G(D))$.

## Proof
(kott5 §2.2 p.15 statement; used in Lemma 7.3 p.75.) (1) If $\phi|_{T_{3,E}(D)}=\boldsymbol\nu_\phi=1$ then $\phi$ is a cocycle on $\mathcal E_3/T_{3,E}(D)=\mathrm{Gal}(D/F)$ with values in $G(D)$ (the action factors through Gal), and coboundaries match. (2) If $\mathrm{loc}[\phi]$ is neutral then $\boldsymbol\nu_{\mathrm{loc}\phi}=\boldsymbol\nu_\phi$ (as a map from $T_{2,E}$, restricting to $T_{3,E}$ through the projection) is $G(\mathbb A_D)$-conjugate to $1$, so $\boldsymbol\nu_\phi=1$ (Lemma 7.1: $\boldsymbol\nu$ determined by the cocycle and rational points dense) and $[\phi]\in H^1(\mathrm{Gal}(D/F),G(D))$ by (1); its localization, read through $\mathcal E^{\mathrm{loc}}=\prod$ of local extensions and [[local-global-restriction]], is the family of restrictions to the decomposition groups, so neutrality means $[\phi]\in\ker^1$. Conversely classes in $\ker^1$ have $\boldsymbol\nu=1$ and trivial local restrictions.

## Notes
The paper states (2) without proof in §2.2 (p.15); I reconstructed the argument above, so this card is a plausible reconstruction, not a transcription. The point that the localization of an inflated class is computed by restriction to decomposition groups needs the compatibility of $\mathrm{loc}$ and $\mathrm{res}_u$ with inflation from $\mathrm{Gal}(D/F)$ (the diagram on p.14) — a referee should check that the extension $\mathcal E^{\mathrm{loc}}_D|_{\mathrm{Gal}(D/F)_u}$ pushed to $D_u^\times$ restricted along $\nu=1$ cocycles really is the plain restriction. ($\ker^1$ is finite for reductive $G$ and vanishes for semisimple simply connected or adjoint $G$, p.15.)
This is the 'kernel of $\nu$ is ordinary Galois cohomology' statement: the algebraic cohomology differs from Galois cohomology exactly by the algebraic part $\boldsymbol\nu$.
