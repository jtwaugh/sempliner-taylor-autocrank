+++
title = "Section 2.5 twisted data, induced morphisms and conjugation data"
pages = "25-26"
status = "draft"
+++

*(p.25)* If $\phi\in\boldsymbol\phi_{G,Y,\tau}$, then $Y({}^\tau[Y]_G)_{{}^\phi G}$ is a compactifying conjugacy class of cocharacters of ${}^\phi G$ over $\mathbb C$, which we will denote ${}^{\tau,\phi}Y$. Note that if $G=T$ is a torus then $({}^\phi T,{}^{\tau,\phi}\{\mu\})=(T,\{{}^\tau\mu\})$.

When $G_i/\mathbb Q$ are reductive groups and $Y_i$ are a compactifying $G_i(\mathbb R)$-conjugacy class of cocharacters of $G_i$ over $\mathbb C$, we will write $f:(G_1,Y_1)\to(G_2,Y_2)$ to mean that $f:G_1\to G_2$ is a morphism of algebraic groups over $\mathbb Q$ with $fY_1\subset Y_2$. In this case, $f\circ\boldsymbol\phi_{G_1,Y_1,\tau}=\boldsymbol\phi_{G_2,Y_2,\tau}$ and, if $\phi\in\boldsymbol\phi_{G_1,Y_1,\tau}$, then
$$f:({}^\phi G_1,{}^{\tau,\phi}Y_1)\to({}^{f\circ\phi}G_2,{}^{\tau,f\circ\phi}Y_2).$$
If $G/\mathbb Q$ is reductive and if $Y$ is a compactifying $G(\mathbb R)$-conjugacy class of cocharacters of $G$ over $\mathbb C$, we will write $\mathrm{Conj}_{E,\mathfrak a}(G,Y)$ for the set of triples $(\tau,\phi,b)$, where
- $\tau\in\mathrm{Aut}(\mathbb C)$;
- $\phi\in\boldsymbol\phi_{G,Y,\tau}$;
- $b\in G(\mathbb A^\infty_E)$ satisfies $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak a}\phi={}^b1$.

We will call this the set of *conjugation data* for $(G,Y)$. We will sometimes write ${}^{(\tau,\phi,b)}(G,Y)=({}^\phi G,{}^{\tau,\phi}Y)$. We have
$$\mathrm{conj}_b:G\times\mathbb A^\infty\xrightarrow{\ \sim\ }{}^\phi G\times\mathbb A^\infty.$$
*(p.26)* *[Inflation omitted.]* If $(\tau_1,\phi_1,b_1)\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$ and $(\tau_2,\phi_2,b_2)\in\mathrm{Conj}_{E,\mathfrak a}({}^{\tau_1,\phi_1,b_1}(G,Y))$, then $(\tau_2\tau_1,\phi_2\phi_1,b_2b_1)\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$, and we have
$${}^{(\tau_2,\phi_2,b_2)}({}^{(\tau_1,\phi_1,b_1)}(G,Y))={}^{(\tau_2\tau_1,\phi_2\phi_1,b_2b_1)}(G,Y).$$
If $(\tau,\phi,b)\in\mathrm{Conj}_{E,\mathfrak a}(G_1,Y_1)$ and $f:(G_1,Y_1)\to(G_2,Y_2)$ then $f(\tau,\phi,b)=(\tau,f\circ\phi,f(b))\in\mathrm{Conj}_{E,\mathfrak a}(G_2,Y_2)$ and $f$ induces a map
$${}^{(\tau,\phi,b)}f:{}^{(\tau,\phi,b)}(G_1,Y_1)\longrightarrow{}^{f(\tau,\phi,b)}(G_2,Y_2).$$
Moreover
$$\mathrm{conj}_{f(b)}\circ f={}^{(\tau,\phi,b)}f\circ\mathrm{conj}_b.$$
