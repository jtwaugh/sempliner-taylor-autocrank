+++
title = "Section 3.1: Shimura datum via cocharacters and equivalence with Deligne's h-formulation"
pages = "31-32"
status = "verified"
+++

By a *(Deligne) Shimura datum* we shall mean a pair $(G,Y)$, where $G/\mathbb{Q}$ is a reductive group and $Y\subset X_*(G)(\mathbb{C})$ is a compactifying $G(\mathbb{R})$-conjugacy class of miniscule cocharacters. [...]

Write $\mathbb{S}$ for the restriction of scalars from $\mathbb{C}$ to $\mathbb{R}$ of $\mathbb{G}_m$ and identify $\mathbb{S}_{\mathbb{C}}\cong\mathbb{G}_m\times\mathbb{G}_m$ so that $z\otimes w\in\mathbb{S}(\mathbb{C})=(\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C})^\times$ corresponds to $(zw,\bar{z}w)$. There is a natural inclusion $\mathbb{G}_m\hookrightarrow\mathbb{S}$. Deligne defined a Shimura datum to be a pair $(G,X)$, where $G/\mathbb{Q}$ is a reductive algebraic group and $X$ is a $G(\mathbb{R})$-conjugacy class of morphisms $h:\mathbb{S}\to G_{\mathbb{R}}$ of algebraic groups over $\mathbb{R}$ satisfying the following axioms:
(1) if $h\in X$ then the adjoint action of $\mathbb{S}\times_{\mathbb{R}}\mathbb{C}\cong\mathbb{G}_m\times\mathbb{G}_m$ on $(\mathrm{Lie}\,G)_{\mathbb{C}}$ has all its characters in the set $\{(1,-1),(0,0),(-1,1)\}$;
(2) if $h\in X$ then $\mathrm{ad}\,h(i)$ is a Cartan involution for the adjoint group $G^{\mathrm{ad}}$.
If $h\in X$ then $h_{\mathbb{C}}:\mathbb{S}_{\mathbb{C}}\cong\mathbb{G}_m^2\to G_{\mathbb{C}}$ has the form $(\mu_h,{}^{c}\mu_h)$ for a unique cocharacter $\mu_h:\mathbb{G}_m\to G_{\mathbb{C}}$. We define $Y_X=\{\mu_h:h\in X\}$.

It is easily seen to be a basic $G(\mathbb{R})$-conjugacy class of miniscule cocharacters of $G$. (Note that $h|_{\mathbb{G}_m}=\mu_h{}^{c}\mu_h$, and that if $h\in X$, then $\mathrm{ad}\,h|_{\mathbb{G}_m}=1$.) It is moreover compactifying because $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu_h(i){}^{c}\mu_h(-i)=\mathrm{ad}\,\mu_h(-1)\mathrm{ad}\,(\mu_h{}^{c}\mu_h)(-i)=\mathrm{ad}\,\mu_h(-1)$. Conversely if $(G,Y)$ is a Shimura datum in our sense and if $\mu\in Y$, then $\mu$ and $\mu^c$ commute (as $\mu^c$ is a central character times $\mu^{-1}$) and so $(\mu,{}^{c}\mu):\mathbb{G}_m^2\to G_{/\mathbb{C}}$ descends to a homomorphism $h_\mu:\mathbb{S}\to G_{/\mathbb{R}}$. Note that $\mathrm{ad}\,h_\mu(i)=\mathrm{ad}\,(\mu(i)({}^{c}\mu)(-i))=\mathrm{ad}\,\mu(-1)\mathrm{ad}\,(\mu^c\mu)(-i)=\mathrm{ad}\,\mu(-1)$. Thus $(G,\{h_\mu:\mu\in Y\})$ is a Shimura datum in Deligne's sense. These two constructions are easily seem to be inverse to one another. By definition, $E(G,Y_X)$ coincides with the usual reflex field of $(G,X)$.
