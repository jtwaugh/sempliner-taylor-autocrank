+++
title = "Section 4 algebraic cocycles Z^1_N and functoriality (A)"
pages = "37-38"
status = "draft"
+++

(1) An extension $(0)\longrightarrow\mathcal{E}^0\longrightarrow\mathcal{E}\longrightarrow\Gamma\longrightarrow(0)$ where $\mathcal{E}^0$ is an abelian group and $\Gamma$ is a group. Note that $\mathcal{E}^0$ has a $\Gamma$-action by conjugation.
(2) A group $G$ with an action of $\Gamma$. Note that the conjugation action of $G$ and the $\Gamma$-action on $G$, piece together to give a $G\rtimes\Gamma$ action on $G$. This, together with the $\Gamma$ action on $\mathcal{E}^0$, gives a $G\rtimes\Gamma$-action on $\mathrm{Hom}(\mathcal{E}^0,G)$.
(3) A set $\mathcal{N}$ with an action of $G\rtimes\Gamma$.
(4) A $G\rtimes\Gamma$-equivariant map $\mathcal{N}\longrightarrow\mathrm{Hom}(\mathcal{E}^0,G)$, $\nu\longmapsto\overline\nu$, such that if $e\in\mathcal{E}^0$ and $\nu\in\mathcal{N}$, then ${}^{\overline\nu(e)}\nu=\nu$.

We define pointed sets
$$Z^1_{\mathcal{N}}(\mathcal{E},G)=\{(\nu,\phi)\in\mathcal{N}\times Z^1(\mathcal{E},G):\ \phi|_{\mathcal{E}^0}=\overline\nu\text{ and }{}^{\phi(e)^{-1}}\nu={}^e\nu\ \forall e\in\mathcal{E}\}.$$
[...] The group $G$ acts on $Z^1_{\mathcal{N}}(\mathcal{E},G)$ by ${}^g(\nu,\phi)=({}^g\nu,{}^g\phi)$. We define $H^1_{\mathcal{N}}(\mathcal{E},G)$ to be the quotient of $Z^1_{\mathcal{N}}(\mathcal{E},G)$ by $G$.

(A) Suppose first that we have a $\Gamma$-equivariant map $h:G_1\to G_2$, pre-algebraicity conditions $\mathcal{N}_i$ for $(\mathcal{E},G_i)$ and a $\Gamma$-equivariant map $n:\mathcal{N}_1\to\mathcal{N}_2$ such that $n({}^g\nu)={}^{h(g)}n(\nu)$ and $\overline{n(\nu)}=h\circ\overline\nu$ for all $\nu\in\mathcal{N}$ and $g\in G_1$. Then we obtain a natural map
$$h_*=(h,n)_*:Z^1_{\mathcal{N}_1}(\mathcal{E},G_1)\longrightarrow Z^1_{\mathcal{N}_2}(\mathcal{E},G_2),\qquad(\nu,\phi)\longmapsto(n(\nu),h\circ\phi),$$
which induces a map $h_*=(h,n)_*:H^1_{\mathcal{N}_1}(\mathcal{E},G_1)\longrightarrow H^1_{\mathcal{N}_2}(\mathcal{E},G_2)$.
