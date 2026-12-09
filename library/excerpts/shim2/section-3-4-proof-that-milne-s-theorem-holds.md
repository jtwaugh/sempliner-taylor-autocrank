+++
title = "Section 3.4 proof that Milne's theorem holds without NCF"
pages = "41-44"
status = "draft"
+++

*(p.41)* Suppose that $(G,Y)$ is a Deligne Shimura datum. We have $G^{\mathrm{ad}}=G^{\mathrm{ad},nc}\times G^{\mathrm{ad},c}$, where $G^{\mathrm{ad},c}(\mathbb R)$ is compact, but if $H$ is any simple factor of $G^{\mathrm{ad},nc}/\mathbb Q$, then $H(\mathbb R)$ is not compact. We will write $G^{nc}$ (resp. $G^c$) for the connected component of the identity of $\ker(G\twoheadrightarrow G^{\mathrm{ad},c})$ (resp. $\ker(G\twoheadrightarrow G^{\mathrm{ad},nc})$) and $\overline G^{nc}$ (resp. $\overline G^c$) for $G/G^c$ (resp. $G/G^{nc}$). Thus
$$G^c\twoheadrightarrow\overline G^c\twoheadrightarrow G^{\mathrm{ad},c}\xrightarrow{\ \sim\ }G^{c,\mathrm{ad}}$$
and
$$G^{nc}\twoheadrightarrow\overline G^{nc}\twoheadrightarrow G^{\mathrm{ad},nc}\xrightarrow{\ \sim\ }G^{nc,\mathrm{ad}},$$
where the central maps have finite central kernels. We also have $Z(G^c)=Z(G)\cap G^c$ and $Z(G^{nc})=Z(G)\cap G^{nc}$. Moreover $G^c$ and $G^{nc}$ centralize each other. [...] We have an exact sequence
$$(0)\longrightarrow Z(G^c)\cap Z(G^{nc})\longrightarrow G^{nc}\times G^c\longrightarrow G\longrightarrow(0).$$
Note $(G/G^{nc})(\mathbb R)$ is compact and hence connected. Thus $G^c(\mathbb R)\twoheadrightarrow(G/G^{nc})(\mathbb R)$.

If $\mu\in Y$ then the composition of $\mu$ with $G\to G^{\mathrm{ad},c}$ takes $-1$ to $1$ and hence factors through the squaring map $\mathbb G_m\to\mathbb G_m$. As this composition is miniscule we see that it must actually be trivial, i.e. $\mu\in X_*(G^{nc})$ and $G^c$ centralizes $\mu$. By lemma 3.3 $(G^{nc},Y)$ is a NCF-Shimura datum. Write $i$ for the map $G^{nc}\hookrightarrow G$, so that $i:(G^{nc},Y)\to(G,Y)$. Further by lemma 3.3 we have
$$\mathrm{Sh}(G,Y)_U=\coprod_{h\in G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U}\mathrm{Sh}(G^{nc},Y)_{hUh^{-1}\cap G^{nc}(\mathbb A^\infty)},$$
where $G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$ is finite, and where $\mathrm{Sh}(h^{-1},i):\mathrm{Sh}(G^{nc},Y)_{hUh^{-1}\cap G^{nc}(\mathbb A^\infty)}\hookrightarrow\mathrm{Sh}(G,Y)_U$.

*(p.42)* If $h'=g\gamma hu$ with $g\in G^{nc}(\mathbb A^\infty)$, $\gamma\in G(\mathbb Q)$ and $u\in U$, then [the triangle formed by $\mathrm{Sh}(g,\mathrm{conj}_\gamma):\mathrm{Sh}(G^{nc},Y)_{hUh^{-1}\cap G^{nc}(\mathbb A^\infty)}\xrightarrow{\sim}\mathrm{Sh}(G^{nc},Y)_{h'U(h')^{-1}\cap G^{nc}(\mathbb A^\infty)}$, $\mathrm{Sh}(h^{-1},i)$ and $\mathrm{Sh}((h')^{-1},i)$ into $\mathrm{Sh}(G,Y)_U$] commutes.

[Functoriality square for $f:(G_1,Y_1)\to(G_2,Y_2)$, noting $f:G_1^{nc}\to G_2^{nc}$, omitted.]

Our next aim is to extend theorem 3.2 to this setting. So suppose that $(G,Y)$ is a Shimura datum and that $\mu\in Y$ is an $E$-special point. Suppose also that $\tau\in\mathrm{Aut}(\mathbb C)$ and $\alpha\in\widetilde S_{E,\mathbb C}(E)$ lies above $\tau|_{\mathbb C^{\mathrm{alg}}}$.

Note that $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ as defined for $G$ equal those defined for $G^{nc}$. Thus we will denote them with the same symbol. Hence $\overline G^c=\overline{{}^{\tau,\mu,\alpha}G}^c$ and ${}^{\tau,\mu,\alpha}(G^{nc})=({}^{\tau,\mu,\alpha}G)^{nc}$. We claim that the images of $G(\mathbb Q)$ and ${}^{\tau,\mu,\alpha}G(\mathbb Q)$ in $\overline G^c(\mathbb Q)$ are equal, from which it follows that
$$\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(G(\mathbb Q)G^{nc}(\mathbb A^\infty))={}^{\tau,\mu,\alpha}G(\mathbb Q)\,{}^{\tau,\mu,\alpha}G^{nc}(\mathbb A^\infty),$$
and hence that $\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}$ gives a bijection
$$G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U\xrightarrow{\ \sim\ }{}^{\tau,\mu,\alpha}G(\mathbb Q)\,{}^{\tau,\mu,\alpha}G^{nc}(\mathbb A^\infty)\backslash{}^{\tau,\mu,\alpha}G(\mathbb A^\infty)/\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U).$$
To prove the claim suppose that $\gamma\in G(\mathbb Q)$. Then we have $\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\circ\mu}\in G^{nc}(E)$ satisfying
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mathrm{conj}_{\gamma^{-1}}\circ\mu}(\sigma)\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}(\sigma)^{-1}=\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\circ\mu}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}(\sigma){}^\sigma\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\circ\mu}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}(\sigma)^{-1}$$
i.e.
$$\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}=\mathrm{conj}_{\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}(\sigma)}({}^\sigma(\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu})).$$
Hence $\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\in{}^{\tau,\mu,\alpha}G(\mathbb Q)$ and has the same image in $\overline G^c(E)$ as $\gamma$. Thus the image of $G(\mathbb Q)$ in $\overline G^c(\mathbb Q)$ is contained in the image of ${}^{\tau,\mu,\alpha}G(\mathbb Q)$ in $\overline G^c(\mathbb Q)$. Using the identification ${}^{\tau^{-1},{}^\tau\mu,\alpha^{-1}}({}^{\tau,\mu,\alpha}G)=G$ we get the reverse inclusion.

*(p.43)* Now define
$$\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\xrightarrow{\ \sim\ }\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)}$$
to be the disjoint union over $h\in G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$ of the maps $\Phi(\tau,\mu,\alpha)$:
$$\tau\mathrm{Sh}(G^{nc},Y)_{hUh^{-1}\cap G^{nc}(\mathbb A^\infty)}\xrightarrow{\ \sim\ }\mathrm{Sh}({}^{\tau,\mu,\alpha}G^{nc},{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(h)\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(h)^{-1}\cap{}^{\tau,\mu,\alpha}G^{nc}(\mathbb A^\infty)}.$$
From the claim above we see that $\Phi(\tau,\mu,\alpha)$ is an isomorphism. We must check it is independent of the choice of coset representatives $h$. For this suppose that $h'=g\gamma hu$ with $g\in G^{nc}(\mathbb A^\infty)$ and $\gamma\in G(\mathbb Q)$ and $u\in U$. Then
$$\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(h')=(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g\gamma)\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1})(\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu})\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(h)\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(u),$$
with $\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\in{}^{\tau,\mu,\alpha}G(\mathbb Q)$ and $\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g\gamma)\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1}\in{}^{\tau,\mu,\alpha}G^{nc}(\mathbb A^\infty)$. Thus what we must show is that
$$\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,\mathrm{conj}_\gamma)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g\gamma)\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1},\mathrm{conj}_{\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}})\circ\Phi(\tau,\mu,\alpha).$$
However
$$\begin{aligned}\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,\mathrm{conj}_\gamma)&=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),\mathrm{conj}_\gamma)\circ\Phi(\tau,\mathrm{conj}_{\gamma^{-1}}\mu,\alpha)\\&=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),\mathrm{conj}_\gamma)\circ\mathrm{Sh}(b_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}})\circ\Phi(\tau,\mu,\alpha).\end{aligned}$$
Thus we are reduced to checking that
$$\mathrm{Sh}(\gamma b_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1},\mathrm{conj}_{\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}})=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(\gamma)\gamma^{-1}_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}\gamma^{-1},\mathrm{conj}_{\gamma\gamma_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}}).$$
This is clear because
$$\gamma b_{E,\tau,\alpha,\mu,\mathrm{conj}_{\gamma^{-1}}\mu}=\gamma\,\mathrm{conj}_{\gamma^{-1}}(\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu})\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}\gamma\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu}=\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(\gamma).$$
We certainly have
$$\Phi(\tau,\mu,\alpha)(\mu,1)=({}^\tau\mu,1).$$
If $gU_1g^{-1}\subset U_2$, we claim that
$$\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),1)\circ\Phi(\tau,\mu,\alpha),$$
as maps ${}^\tau\mathrm{Sh}(G,Y)_{U_1}\to\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U_2)}$. *(p.44)* However both sides when restricted to $\mathrm{Sh}(G,Y)_{hU_1h^{-1}\cap G^{nc}(\mathbb A^\infty)}$ are just $\Phi(\tau,\mu,\alpha)$ taking
$${}^\tau\mathrm{Sh}(G^{nc},Y)_{hU_1h^{-1}\cap G^{nc}(\mathbb A^\infty)}\longrightarrow\mathrm{Sh}({}^{\tau,\mu,\alpha}G^{nc},{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}hg^{-1}(U_2)\cap{}^{\tau,\mu,\alpha}G^{nc}(\mathbb A^\infty)}.$$
Now suppose that $\mu_1$ and $\mu_2$ are special in $Y$ and defined over $E$. We claim that
$$\Phi(\tau,\mu_2,\alpha)=\mathrm{Sh}(b_{E,\tau,\alpha,\mu_1,\mu_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}})\circ\Phi(\tau,\mu_1,\alpha)$$
as maps ${}^\tau\mathrm{Sh}(G,Y)_U\longrightarrow\mathrm{Sh}({}^{\tau,\mu_2,\alpha}G,{}^{\tau,\mu_2,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}}U}$. To verify this, we must show that if $h\in G(\mathbb A^\infty)$, then
$$\Phi(\tau,\mu_2,\alpha)=\mathrm{Sh}(b_{E,\tau,\alpha,b_1,b_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2},1)\circ\mathrm{Sh}(1,\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}})\circ\Phi(\tau,\mu_1,\alpha)$$
as maps from ${}^\tau\mathrm{Sh}(G^{nc},Y)_{hUh^{-1}\cap G^{nc}(\mathbb A^\infty)}$ to
$$\mathrm{Sh}({}^{\tau,\mu_2,\alpha}G^{nc},{}^{\tau,\mu_2,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}}(h)\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}}(U)\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}}(h)^{-1}\cap{}^{\tau,\mu_2,\alpha}G^{nc}(\mathbb A^\infty)}.$$
However this equality is part of theorem 3.2.

Thus Milne's theorem 3.2 remains true without the NCF hypothesis. As noted immediately after the statement of that theorem, this allows us to conclude: [Theorem 3.4, see excerpt `theorem-3-4-milne-s-theorem-without-the-ncf`.]
