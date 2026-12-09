+++
title = "Section 3.1-3.2 special points, Lemma 3.1 and the Langlands cocycles"
pages = "32-34"
status = "draft"
+++

*(p.32)* In [D2], Deligne imposed a further condition on his Shimura data $(G,X)$:

(3) $G^{\mathrm{ad}}$ has no $\mathbb Q$ factors on which the projection of any (and hence every) $h\in X$ is trivial, or what amounts to the same thing: the projection of $\mu_h$ is trivial.

Most subsequent authors have continued to impose this assumption. In this paper we will not impose this condition on a Shimura datum. If a Shimura datum $(G,Y)$ does satisfy the additional condition that $G^{\mathrm{ad}}$ has no $\mathbb Q$ factor on which the projection of any $\mu$ is trivial, we will call $(G,Y)$ a *NCF-Shimura datum*. (Here 'NCF' stands for 'no compact factor'.)

An element $\mu\in Y$ is called *special* if it factors through a sub-torus $T\subset G$ which is defined over $\mathbb Q$. We will call it *$E$-special* if we may choose $T$ such that in addition $T$ is split by $E$.

**Lemma 3.1.** (1) *If $\mu\in Y$ is special it factors through a maximal torus defined over $\mathbb Q$.*
(2) *If $\mu\in Y$ is special and factors through a torus $T$ defined over $\mathbb Q$, then $T^{\mathrm{ad}}(\mathbb R)$ is compact, i.e. $c$ acts on $X_*(T^{\mathrm{ad}})$ by $-1$.*
(3) *If $T\subset G$ is a maximal torus defined over $\mathbb Q$ and if $T^{\mathrm{ad}}(\mathbb R)$ is compact then there is a $\mu\in Y$ which factors through $T$.*
*(p.33)* (4) *If $G$ contains a maximal torus $T$ defined over $\mathbb Q$ and split by $E$ with $T^{\mathrm{ad}}(\mathbb R)$ compact, then the $E$-special points in $Y$ are dense. In any case the special points in $Y$ are dense.*
(5) *If $\mu\in Y$ is special and $E/\mathbb Q$ is Galois, then $\mu$ is $E$-special if and only if $\mu$ is defined over $E$.*
(6) *If $E/\mathbb Q$ is finite Galois and if $\mu\in Y$ is $E$-special factoring through a torus $T\subset G$ defined over $\mathbb Q$ and split by $E$, then there is a commutative diagram*
$$\begin{array}{ccccc}R^1_{E,\mathbb C}&\longrightarrow&Z(G)\cap T&\subset&Z(G)\\\downarrow&&\downarrow&&\downarrow\\R_{E,\mathbb C}&\xrightarrow{\ \widetilde\mu\ }&T&\subset&G\\\downarrow&&\downarrow&&\downarrow\\S_{E,\mathbb C}&\xrightarrow{\ \mathrm{ad}\,\widetilde\mu\ }&T^{\mathrm{ad}}&\subset&G^{\mathrm{ad}}.\end{array}$$
*Moreover the the restriction $\widetilde\mu|_{R^1_{E,\mathbb C}}$ does not depend on $\mu$ or $T$. We will denote it $\widetilde\mu_{Y,E}$.*

*[Proof of Lemma 3.1 omitted.]*

*(p.34)* **3.2. Langlands' theory of conjugation of Shimura data.** Let $\mathfrak a^+\in\mathcal H(E/\mathbb Q)^+$. Also fix choices of $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ lifting $b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ and hence also of $\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ as in section 2.6.

Suppose that $\alpha\in\widetilde S_{E,\mathbb C}(E)$ and $\tau\in\mathrm{Aut}(\mathbb C)$ have the same image in $\mathrm{Gal}(\mathbb C^{\mathrm{alg}}/\mathbb Q)$. Suppose also that $\mu\in Y$ is $E$-special, and choose a torus $T\subset G$ defined over $\mathbb Q$ and split by $E$, through which $\mu$ factors. Then $\widetilde\mu:R_{E,\mathbb C}\to T$ over $\mathbb Q$.

We define
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha})\in Z^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q)_{\mathfrak a},G(E))_{\mathrm{basic}}$$
and
$$\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha})\in T(\mathbb A^\infty_E)\subset G(\mathbb A^\infty_E).$$
These depend on the the choice of $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$. If we change $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ by $h\gamma$ with $h\in\overline{R^1_{E,\mathbb C}(\mathbb Q)}$ and $\gamma\in R^1_{E,\mathbb C}(E)$, then $\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ changes to $\widetilde\mu_{Y,E}(h\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ changes to ${}^{\widetilde\mu_{Y,E}(\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$.

We have the following observations, which all follow from the corresponding results for $\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}}_{\mathbb C},\alpha}$ and $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}}_{\mathbb C},\alpha}$:

(1) $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak a}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}={}^{\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}}1$.

*[(2)-(5) omitted.]*

(6) If $\gamma\in S_{E,\mathbb C}(E)$ then $\gamma$ has a lift $\widetilde\gamma\in R_{E,\mathbb C}(E)$ (independent of $\mu$) such that
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}={}^{\widetilde\mu(\widetilde\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$$
and
$$\widetilde b_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}=\widetilde\mu(\widetilde\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}.$$
