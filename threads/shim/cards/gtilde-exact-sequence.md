+++
title = "The extended adelic group of a rational Shimura datum and its exact sequence"
lifecycle = "active"
deps = []
conventions = [
    "gtilde",
    "rsd",
]
sources = ["shim2#section-4-1-the-group-g-tilde-e-psi-and-its"]

[[checks]]
id = "gtilde_labels"
kind = "falsification"
path = "checks/gtilde_exact_sequence_toy.py"
runner = "py"
fresh_checker = false
description = "Finite-places-only toy (GL2(F3), Gamma=Z/2, inert place + split pair, no archimedean place, no quotient): G~(A) is a group, Z(G)(E) embeds, ker zeta = psiG(A), image = ker(Z^1 -> H^1(psiG(A_E))), counting. Does NOT test the quotient by closure(Z(G)(Q) psiG(R)), the archimedean condition, or (since Z(G)(E)=Z(G)(Q) there) the nontrivial zeta-part of the Z(G)(E)-embedding; see gtilde_quotient."

[[checks]]
id = "gtilde_quotient"
kind = "falsification"
path = "checks/gtilde_quotient_toy.py"
runner = "py"
fresh_checker = false
description = "Toy with an archimedean place and Z(G)(E) != Z(G)(Q) (G(E)=GL2(F3) x Z/4, Gamma=Z/2, places f, split pair, inf): group axioms incl. identity/inverses, injective homomorphism Z(G)(E) -> G~(A), ker zeta = psiG(A), image = ker(Z^1 -> H^1(Gamma, psiG(A_E))) computed independently over all places, N = Z(G)(Q) psiG(R) normal inside ker zeta, |G~/N| = |psiG(A^inf)/Z(G)(Q)| * |image|. Teeth: the Z(G)(E)-quotient is ill-defined for zeta; a finite-adelic definition gives a strictly larger image for some psi. Not modelled: closures (finite), gerb/basic structure, Lemma 4.1."
+++

## Statement

(Paper p.52; also intro p.7-8.) Let $(G,\psi,C)$ be an object of $\mathrm{RSD}(E,\mathfrak a;L)^-$. Then $\psi\in Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/\mathbb Q)_{\mathfrak a},G(\mathbb A_E))_{\mathrm{basic}}$. Write $\sigma*x=\psi(\sigma)\,\sigma(x)\,\psi(\sigma)^{-1}$ for the $\psi$-twisted action on $G(\mathbb A_E)$ and ${}^\psi G(\mathbb A)=\{g\in G(\mathbb A_E):{}^g\psi=\psi\}$, where ${}^g\psi(\sigma)=g\psi(\sigma)\sigma(g)^{-1}$. Set
$$\widetilde G_{E,\psi}(\mathbb A)=\{(\zeta,g)\in Z^1(\mathrm{Gal}(E/\mathbb Q),Z(G)(E))\times G(\mathbb A_E):\ (\mathrm{loc}_{\mathfrak a}\zeta)\,{}^g\psi=\psi\}$$
with componentwise product $(\zeta_2,g_2)(\zeta_1,g_1)=(\zeta_2\zeta_1,g_2g_1)$. Then:

1. $\widetilde G_{E,\psi}(\mathbb A)$ is a group, with identity $(1,1)$ and inverse $(\zeta^{-1},g^{-1})$.
2. $g\mapsto(1,g)$ and $z\mapsto({}^z1,z^{-1})$, with ${}^z1(\sigma)=z\,\sigma(z)^{-1}$, are injective homomorphisms ${}^\psi G(\mathbb A)\hookrightarrow\widetilde G_{E,\psi}(\mathbb A)$ and $Z(G)(E)\hookrightarrow\widetilde G_{E,\psi}(\mathbb A)$.
3. $\boldsymbol\zeta:(\zeta,g)\mapsto\zeta$ is a homomorphism with kernel ${}^\psi G(\mathbb A)$ and image $\ker\big(Z^1(\mathrm{Gal}(E/\mathbb Q),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))\big)$, where $\mathbb A_E$ includes the archimedean places.
4. $N:=\overline{Z(G)(\mathbb Q)\,{}^\psi G(\mathbb R)}$ is a closed normal subgroup contained in $\ker\boldsymbol\zeta$. With $\widetilde G_{E,\psi}(\mathbb A^\infty):=\widetilde G_{E,\psi}(\mathbb A)/N$ there is a short exact sequence
$$(0)\to{}^\psi G(\mathbb A^\infty)/\overline{Z(G)(\mathbb Q)}\to\widetilde G_{E,\psi}(\mathbb A^\infty)\xrightarrow{\boldsymbol\zeta}\ker\big(Z^1(\mathrm{Gal}(E/\mathbb Q),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))\big)\to(0).$$

## Proof

*Preliminaries.* Since $\psi$ is basic, its restriction to the kernel of $\mathcal E^{\mathrm{loc}}\to\mathrm{Gal}(E/\mathbb Q)$ is central. That kernel also acts trivially on $G(\mathbb A_E)$. So $\sigma*x$ depends only on the image of $\sigma$ in $\mathrm{Gal}(E/\mathbb Q)$ and defines a $\mathrm{Gal}(E/\mathbb Q)$-action, and ${}^\psi G(\mathbb A)$ is its fixed-point group ($\psi(\sigma)=g\psi(\sigma)\sigma(g)^{-1}\iff\sigma*g=g$). On the centre the twisted action agrees with the untwisted one. Hence $\mathrm{loc}_{\mathfrak a}\zeta$ (the image of $\zeta$ under $Z(G)(E)\to Z(G)(\mathbb A_E)$, inflated to $\mathcal E^{\mathrm{loc}}$) is a $1$-cocycle for $*$ as well, and $(\mathrm{loc}\zeta)\,{}^g\psi$ is again a cocycle because $\mathrm{loc}\zeta$ is central. For $(\zeta,g)\in\widetilde G$, the defining identity $\psi=\zeta\,g\psi\sigma(g)^{-1}$ rearranges (invert $g\psi(\sigma)\sigma(g)^{-1}=\zeta(\sigma)^{-1}\psi(\sigma)$ and conjugate by $\psi(\sigma)$) to
$$\sigma*g=\zeta(\sigma)\,g.\qquad(\dagger)$$

*1.* Let $(\zeta_i,g_i)\in\widetilde G$. Using centrality of $\zeta_1$,
$$(\zeta_2\zeta_1)\,g_2g_1\psi\,\sigma(g_1)^{-1}\sigma(g_2)^{-1}=\zeta_2\,g_2\big(\zeta_1g_1\psi\sigma(g_1)^{-1}\big)\sigma(g_2)^{-1}=\zeta_2\,g_2\psi\sigma(g_2)^{-1}=\psi.$$
Also $\zeta_2\zeta_1\in Z^1$ because $Z(G)(E)$ is abelian. The identity $(1,1)$ clearly lies in $\widetilde G$. For inverses: from $g\psi\sigma(g)^{-1}=\zeta^{-1}\psi$ we get $\psi=g^{-1}\zeta^{-1}\psi\sigma(g)=\zeta^{-1}\,{}^{g^{-1}}\psi$, so $(\zeta^{-1},g^{-1})\in\widetilde G$.

*2.* The pair $(1,g)$ lies in $\widetilde G$ iff ${}^g\psi=\psi$; the map is clearly an injective homomorphism. For $z\in Z(G)(E)$, ${}^z1$ is a coboundary, so it lies in $Z^1$, and $({}^z1)\,z^{-1}\psi(\sigma)\sigma(z)=z\sigma(z)^{-1}z^{-1}\psi(\sigma)\sigma(z)=\psi(\sigma)$ by centrality. The map is a homomorphism because $Z(G)(E)$ is abelian, and it is injective because $z^{-1}=1$ forces $z=1$.

*3.* $\boldsymbol\zeta$ is a homomorphism by the componentwise product, and $\ker\boldsymbol\zeta=\{(1,g):{}^g\psi=\psi\}={}^\psi G(\mathbb A)$. *Image (twisted-coboundary computation).* Here $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))$ is nonabelian cohomology of $G(\mathbb A_E)$ (all places, archimedean included) with the $*$-action. For $x\in G(\mathbb A_E)$ the $*$-coboundary is $\partial x(\sigma)=x\,(\sigma*x)^{-1}=x\,\psi(\sigma)\sigma(x)^{-1}\psi(\sigma)^{-1}$. Then $(\zeta,x)\in\widetilde G$ iff $\zeta^{-1}=x\psi\sigma(x)^{-1}\psi^{-1}=\partial x$, using centrality of $\zeta$. So $\zeta$ lies in the image iff $\mathrm{loc}\,\zeta^{-1}$ is a $*$-coboundary. Moreover, if $\zeta^{-1}=\partial x$ then by centrality $\zeta=x^{-1}\zeta x=x^{-1}(\sigma*x)=\partial(x^{-1})$. So this is equivalent to $[\mathrm{loc}\,\zeta]=1$ in $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))$. Since $\partial x$ involves every place, the archimedean place enters this condition.

*4.* *Centrality and normality.* Elements $({}^z1,z^{-1})$ are central in $\widetilde G$. For $(\zeta,g)\in\widetilde G$ and $h\in{}^\psi G(\mathbb A)$, $(\dagger)$ gives $\sigma*(ghg^{-1})=(\sigma*g)(\sigma*h)(\sigma*g)^{-1}=\zeta g\,h\,g^{-1}\zeta^{-1}=ghg^{-1}$. So conjugation by $g$ preserves ${}^\psi G(\mathbb A)$, and it preserves the archimedean factor ${}^\psi G(\mathbb R)$ because it acts place by place. Hence $Z(G)(\mathbb Q)\,{}^\psi G(\mathbb R)$ is a normal subgroup. Here $Z(G)(\mathbb Q)=Z(G)(E)^{\mathrm{Gal}}$ embeds as $\{(1,z^{-1})\}$, since ${}^z1=1$. Its closure $N$ is normal because conjugation is continuous. Give $Z^1$ (a set of maps from a finite group to a discrete group) the discrete topology and $\widetilde G$ the subspace topology of $Z^1\times G(\mathbb A_E)$. Then $\boldsymbol\zeta$ is continuous and $\ker\boldsymbol\zeta={}^\psi G(\mathbb A)$ is open and closed in $\widetilde G$; in particular closures of subsets of ${}^\psi G(\mathbb A)$ taken in $\widetilde G$ or in ${}^\psi G(\mathbb A)$ agree. Since $Z(G)(\mathbb Q)\,{}^\psi G(\mathbb R)\subset{}^\psi G(\mathbb A)=\ker\boldsymbol\zeta$, also $N\subset\ker\boldsymbol\zeta$. *Exactness.* So $\boldsymbol\zeta$ descends to a surjection $\widetilde G/N\to\mathrm{im}\,\boldsymbol\zeta$ with kernel ${}^\psi G(\mathbb A)/N$. Since $\mathbb A_E=\mathbb A_E^\infty\times E_\infty$ stably under Galois, ${}^\psi G(\mathbb A)={}^\psi G(\mathbb A^\infty)\times{}^\psi G(\mathbb R)$. The projection $p:{}^\psi G(\mathbb A)\to{}^\psi G(\mathbb A^\infty)$ is open, surjective and has kernel ${}^\psi G(\mathbb R)$. For a subgroup $S$ we have $\overline{p^{-1}(S)}=p^{-1}(\overline S)$. Taking $S$ the image of $Z(G)(\mathbb Q)$ gives ${}^\psi G(\mathbb A)/N\cong{}^\psi G(\mathbb A^\infty)/\overline{Z(G)(\mathbb Q)}$.

## Notes

Revision after the FAIL referee report. The earlier version had three faults. It used a finite-adelic definition of $\widetilde G$, which drops the archimedean condition and gives the image $\ker(Z^1\to H^1({}^\psi G(\mathbb A_E^\infty)))$, which is wrong. It quotiented by $Z(G)(E)$, on which $\boldsymbol\zeta$ is not constant because $\boldsymbol\zeta({}^z1,z^{-1})={}^z1\ne1$ for $z\notin Z(G)(\mathbb Q)$. It also dropped the closure. The statement now follows the verified p.52 excerpt. The dependency on `rsd-category-composition` was unused and has been removed. The remark that $\widetilde G\subset\mathrm{Aut}_{\mathrm{RSD}^-}(G,\psi,C)$ (p.52) is not part of this card.
Check `gtilde_quotient` exercises items 1-4 with an archimedean place and $Z(G)(E)\ne Z(G)(\mathbb Q)$, using $G(E)=\mathrm{GL}_2(\mathbb F_3)\times\mathbb Z/4$ with $c$ acting by inversion on $\mathbb Z/4$. It verifies that $|\widetilde G/N|=|{}^\psi G(\mathbb A^\infty)/Z(G)(\mathbb Q)|\cdot|\mathrm{im}|$. It also checks two failure modes of the earlier version: the $Z(G)(E)$-quotient is ill-defined for $\boldsymbol\zeta$, and dropping the archimedean place strictly enlarges the image for $\psi=(\mathrm{diag}(1,-1),1,1,1)$. Check `gtilde_labels` covers only finite places and no quotient (see its description). Closures are invisible in a finite toy.
Errata (p.53, Lemma 4.1): "$H^1(\mathrm{Gal}(E/F),\ldots)$" should be $\mathrm{Gal}(E/\mathbb Q)$. Errata (intro): p.7 calls $\widetilde G_{E,\psi}(\mathbb A)$ "the abelian group", but it contains ${}^\psi G(\mathbb A)$. p.8 writes the right-hand term of the sequence with $H^1(\mathrm{Gal}(E/\mathbb Q),Z(G)(E))$, whereas p.52 has $Z^1$. With $H^1$ the sequence is not exact in the middle, since $({}^z1,z^{-1})$ for $z\notin Z(G)(\mathbb Q)$ would map to $0$ without lying in ${}^\psi G(\mathbb A^\infty)$. See route `erratum-p7-p8-gtilde`.
