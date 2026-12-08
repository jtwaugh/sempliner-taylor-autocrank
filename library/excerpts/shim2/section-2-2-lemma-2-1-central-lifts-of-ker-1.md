+++
title = "Section 2.2 Lemma 2.1 central lifts of ker^1 classes"
pages = "12-13"
status = "draft"
+++

[p. 12] For any Galois extension $E/F$ (not necessarily finite, but $F$ still a number field) we write $\ker^1(\mathrm{Gal}(E/F),G(E))$ for
$$\ker\Big(H^1(\mathrm{Gal}(E/F),G(E))\to\prod_{v\in V_F}H^1(\mathrm{Gal}(E_w/F_v),G(E_w))\Big).$$
[p. 13] We will sometimes write $\ker^1(F,G)$ for $\ker^1(\mathrm{Gal}(\overline F/F),G(\overline F))$. If $G$ is reductive then $\ker^1(\mathrm{Gal}(E/F),G(E))$ is finite. It vanishes if $G$ is semi-simple and either adjoint or simply connected. (See for instance theorems 6.6, 6.19 and 6.22 of [PR].)

**Lemma 2.1.** *Suppose that $G/\mathbb{Q}$ is a reductive group and $E/\mathbb{Q}$ is a finite totally imaginary Galois extension such that each connected component of $G^{\mathrm{ad}}(\mathbb{R})$ contains a point of $G^{\mathrm{ad}}(\mathbb{Q})_E$. Then*
$$\ker\big(H^1(\mathrm{Gal}(E/\mathbb{Q}),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),G(\mathbb{A}_E^\infty))\oplus H^1(\mathrm{Gal}(\mathbb{C}/\mathbb{R}),Z(G)(\mathbb{C}))\big)$$
$$\downarrow$$
$$\ker\big(H^1(\mathrm{Gal}(E/\mathbb{Q}),G(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),G(\mathbb{A}_E))\big)$$
*is surjective.*

*Proof:* By the Hasse principle for adjoint semi-simple groups we see that any element of $\ker(H^1(\mathrm{Gal}(E/\mathbb{Q}),G(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),G(\mathbb{A}_E)))$ can be lifted to an element of $\boldsymbol\zeta\in\ker(H^1(\mathrm{Gal}(E/\mathbb{Q}),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),G(\mathbb{A}_E)))$. Then we have
$$G^{\mathrm{ad}}(\mathbb{R})/G(\mathbb{R})=\pi_0(G^{\mathrm{ad}}(\mathbb{R}))/\pi_0(G(\mathbb{R}))=\ker(H^1(\mathrm{Gal}(\mathbb{C}/\mathbb{R}),Z(G)(\mathbb{C}))\to H^1(\mathrm{Gal}(\mathbb{C}/\mathbb{R}),G(\mathbb{C}))).$$
(The first equality follows from the open mapping theorem.) Choose $\gamma\in G^{\mathrm{ad}}(\mathbb{Q})_E$ lying in a connected component of $G^{\mathrm{ad}}(\mathbb{R})$ which maps to the image of the restriction of $\boldsymbol\zeta$. Let $o(\gamma)\in\ker(H^1(\mathrm{Gal}(E/\mathbb{Q}),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),G(E)))$ denote the obstruction to lifting $\gamma$ to $G(\mathbb{Q})$. (If $\widetilde\gamma$ denote a lift of $\gamma$ to $G(E)$ and let $o(\gamma)$ is represented by the cocycle $\sigma\mapsto\widetilde\gamma\,{}^\sigma\widetilde\gamma^{-1}$.) Then $\boldsymbol\zeta o(\gamma)^{-1}$ has the same image as $\boldsymbol\zeta$ in $H^1(\mathrm{Gal}(E/\mathbb{Q}),G(E))$ but maps to $0$ in $H^1(\mathrm{Gal}(\mathbb{C}/\mathbb{R}),Z(G)(\mathbb{C}))$. The lemma follows. $\square$
