+++
title = "Section 2.5: the classes phi_{G,Y,tau} and conjugation data"
pages = "25-26"
status = "verified"
+++

Suppose moreover that $Y$ is a compactifying $G(\mathbb{R})$-conjugacy class of cocharacters of $G$ defined over $\mathbb{C}$, and that $\tau\in\mathrm{Aut}(\mathbb{C})$. Then there is a unique class $\boldsymbol{\phi}_{G,Y,\tau}\in H^1_{\mathrm{alg}}(\mathcal{E}_3(E/\mathbb{Q}),G(E))_{\mathrm{basic}}$ such that
- $\kappa_G(\boldsymbol{\phi}_{G,Y,\tau})={}^{\rho^{-1}}\lambda_G(Y)\otimes(v(\rho)-v(\tau\rho))$; where $\rho:E\hookrightarrow\mathbb{C}$, and $v(\rho)$ denotes the corresponding infinite place of $E$ (this is independent of the choice of $\rho$), and ${}^{\rho^{-1}}\lambda_G(Y)$ denotes the unique element of $\Lambda_G(E)$ mapping to $\lambda_G(Y)$ under $\rho$;
- and $\mathrm{res}_{\mathbb{C}/\mathbb{R}}\mathrm{loc}\,\boldsymbol{\phi}_{G,Y,\tau}=\widehat{\boldsymbol{\lambda}}_G(Y-{}^{\tau}[Y]_G)$, where $[Y]_G$ is the unique $G$-conjugacy class of cocharacters containing $Y$.

We see that $\mathrm{res}^\infty\mathrm{loc}\,\boldsymbol{\phi}_{G,Y,\tau}=1$.

If $\phi\in\boldsymbol{\phi}_{G,Y,\tau}$, then $Y({}^{\tau}[Y]_G)_{{}^{\phi}G}$ is a compactifying conjugacy class of cocharacters of ${}^{\phi}G$ over $\mathbb{C}$, which we will denote ${}^{\tau,\phi}Y$. Note that if $G=T$ is a torus then $({}^{\phi}T,{}^{\tau,\phi}\{\mu\})=(T,\{{}^{\tau}\mu\})$.

[...] If $G/\mathbb{Q}$ is reductive and if $Y$ is a compactifying $G(\mathbb{R})$-conjugacy class of cocharacters of $G$ over $\mathbb{C}$, we will write $\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)$ for the set of triples $(\tau,\phi,b)$, where
- $\tau\in\mathrm{Aut}(\mathbb{C})$;
- $\phi\in\boldsymbol{\phi}_{G,Y,\tau}$;
- $b\in G(\mathbb{A}^\infty_E)$ satisfies $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak{a}}\phi={}^{b}1$.

We will call this the set of *conjugation data* for $(G,Y)$. We will sometimes write ${}^{(\tau,\phi,b)}(G,Y)=({}^{\phi}G,{}^{\tau,\phi}Y)$. We have $\mathrm{conj}_b:G\times\mathbb{A}^\infty\xrightarrow{\sim}{}^{\phi}G\times\mathbb{A}^\infty$.

[p. 26] If $(\tau_1,\phi_1,b_1)\in\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)$ and $(\tau_2,\phi_2,b_2)\in\mathrm{Conj}_{E,\mathfrak{a}}{}^{\tau_1,\phi_1,b_1}(G,Y)$, then
$$(\tau_2\tau_1,\phi_2\phi_1,b_2b_1)\in\mathrm{Conj}_{E,\mathfrak{a}}(G,Y),$$
and we have ${}^{(\tau_2,\phi_2,b_2)}({}^{(\tau_1,\phi_1,b_1)}(G,Y))={}^{(\tau_2\tau_1,\phi_2\phi_1,b_2b_1)}(G,Y)$.

If we fix $\tau\in\mathrm{Aut}(\mathbb{C})$ we will write $\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)_\tau$ for the subset of $\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)$ consisting of those triples with first element $\tau$. The group $G(E)\times G(\mathbb{A}^\infty)$ acts transitively on $\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)_\tau$ via
$$(\gamma,h)(\tau,\phi,b)=(\tau,{}^{\gamma}\phi,\gamma bh^{-1}).$$
The stabilizer of $(\tau,\phi,b)$ is identified with ${}^{\phi}G(\mathbb{Q})$ via $\delta\mapsto(\delta,b^{-1}\delta b)$.
