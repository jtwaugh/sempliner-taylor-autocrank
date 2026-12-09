+++
title = "Section 3.3 properties of Sh(g,f), torus uniformization and Hecke-orbit density"
pages = "38-39"
status = "draft"
+++

*(p.38)* If $G=T$ is a torus then we have an isomorphism
$$\Pi_{T,\{\mu\}}:T(\mathbb Q)\backslash T(\mathbb A^\infty)/U\xrightarrow{\ \sim\ }\mathrm{Sh}(T,\{\mu\})_U(\mathbb C),\qquad T(\mathbb Q)tU\longmapsto[(t,\mu)].$$
Note that

(1) If $f_1:(G_1,Y_1)\to(G_2,Y_2)$ and $f_2:(G_2,Y_2)\to(G_3,Y_3)$ and if $U_i\subset G_i(\mathbb A^\infty)$ is a sufficiently small open compact subgroup and if $g_i\in G_i(\mathbb A^\infty)$ (for $i=2,3$) satisfy $g_2f_1(U_1)g_2^{-1}\subset U_2$ and $g_3f_2(U_2)g_3^{-1}\subset U_3$, then
$$\mathrm{Sh}(g_3,f_2)\circ\mathrm{Sh}(g_2,f_1)=\mathrm{Sh}(g_3f_2(g_2),f_2\circ f_1).$$
In particular as $U$ varies over sufficiently small open compact subgroups of $G(\mathbb A^\infty)$ the filtered inverse system $\{\mathrm{Sh}(G,Y)_U\}$ (with transition maps $\mathrm{Sh}(1,1)$) has a left action of $G(\mathbb A^\infty)$, where $g$ acts by $\mathrm{Sh}(g,1)$.

(2) The maps $\mathrm{Sh}(g,1):\mathrm{Sh}(G,Y)_{U_1}\to\mathrm{Sh}(G,Y)_{U_2}$ are finite and faithfully flat of degree $[U_2Z(G)(\mathbb Q):gU_1g^{-1}Z(G)(\mathbb Q)]$. If $U_2$ is sufficiently small then this map is etale.

*(p.39)* (3) If $\gamma\in G(\mathbb Q)$ and $u\in U$ then $\mathrm{Sh}(u\gamma^{-1},\mathrm{conj}_\gamma)$ is the identity on $\mathrm{Sh}(G,Y)_U$. In particular if $z\in\overline{Z(G)(\mathbb Q)}$ then $\mathrm{Sh}(z,1)=1$.

(4) $U\rhd V$ then $\mathrm{Sh}(1,1):\mathrm{Sh}(G,Y)_V\to\mathrm{Sh}(G,Y)_U$ is Galois with group $U/V(Z(G)(\mathbb Q)\cap U)$, where $u\in U$ acts as $\mathrm{Sh}(u,1)$.

(5) If $x\in\varprojlim_V\mathrm{Sh}(G,Y)_V(\mathbb C)$ then the image of $G(\mathbb A^\infty)x$ is dense in $\mathrm{Sh}(G,Y)_U(\mathbb C)$, for any $U$.

This implies the following: If $T\subset G$ is a maximal torus defined over $\mathbb Q$ with $T^{\mathrm{ad}}(\mathbb R)$ is compact, if $i:T\hookrightarrow G$ denotes this embedding, and if $\mu\in Y$ factors through $T$ (such a $\mu$ always exists); then
$$\bigcup_{g\in G(\mathbb A^\infty)}\mathrm{Sh}(g,i)(\mathrm{Sh}(T,\{\mu\})_{g^{-1}Ug\cap T(\mathbb A^\infty)}(\mathbb C))$$
is dense in $\mathrm{Sh}(G,\mathbb C)_U(\mathbb C)$.

(6) The group of automorphisms of the variety $\mathrm{Sh}(G,Y)_U$ is finite.

(For most of this see sections 1.8 and 1.14 of [D1]. For the uniqueness of the quasi-projective algebraic structure on $\mathrm{Sh}(G,Y)_U$ see [B2]. Item (5) above follows from the density of $G(\mathbb Q)\mu$ in $Y$ for any $\mu\in Y$, or even from the density of $G(\mathbb Q)$ in $G(\mathbb R)$. Item (6) follows from lemma 2.6.3 of [Ma]. (See also lemma 2.2 of [Mi2].))
