+++
title = "Section 4.1: rational Shimura data RSD(E,a;L) and composition of morphisms"
pages = "51"
status = "verified"
+++

We now turn to the definition of $\mathrm{RSD}(E,\mathfrak{a};L)$. An object of $\mathrm{RSD}(E,\mathfrak{a};L)$ will be a 4-tuple $(G,\psi,C,U)$ where
(1) $G$ is a reductive group over $\mathbb{Q}$;
(2) $\psi\in Z^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q})_{\mathfrak{a}},G(\mathbb{A}_E))_{\mathrm{basic}}$ with ${}^{\mathrm{res}_{\mathbb{C}/\mathbb{R}}\psi}G^{\mathrm{ad}}(\mathbb{R})$ compact;
(3) $C$ is a $G$-conjugacy class, defined over $L$, of miniscule cocharacacters of $G$ such that $E$ is acceptable for $(G,\psi,C)$ and $\overline{\kappa}(\psi)=\lambda(C)\in\Lambda_{G,\mathrm{Gal}(E/\mathbb{Q})}$;
(4) and $U$ is an open compact subgroup of ${}^{\psi}G(\mathbb{A}^\infty)$.

By a *morphism* $(\phi,g,f):(G_1,\psi_1,C_1,U_1)\to(G_2,\psi_2,C_2,U_2)$ in $\mathrm{RSD}(E,\mathfrak{a};L)$, we will mean
- a cocycle $\phi\in Z^1_{\mathrm{alg}}(\mathcal{E}_3(E/\mathbb{Q})_{\mathfrak{a}},G_2(E))_{\mathrm{basic}}$,
- an element $g\in G_2(\mathbb{A}_E)$,
- a morphism $f:G_1\to{}^{\phi}G_2$ defined over $\mathbb{Q}$;

such that
- $f\circ\psi_1=({}^{g^{-1}}\psi_2)\mathrm{loc}_{\mathfrak{a}}\phi^{-1}$ (so that $\mathrm{conj}_g\circ f:{}^{\psi_1}G_1\to{}^{\psi_2}G_2$ over $\mathbb{A}$),
- $f(C_1)\subset C_2$,
- and $(\mathrm{conj}_g\circ f)(U_1)\subset U_2$.

We define the composite of such morphisms by
$$(\phi_2,g_2,f_2)\circ(\phi_1,g_1,f_1)=(f_2(\phi_1)\phi_2,g_2f_2(g_1),f_2\circ f_1)$$
and set $\mathrm{Id}_{(G,\psi,C)}=(1,1,1)$.

If $\tau:L\to L'$ is a map of fields then we define a functor $\mathrm{RSD}(\tau):\mathrm{RSD}(E,\mathfrak{a};L)\to\mathrm{RSD}(E,\mathfrak{a};L')$ by ${}^{\tau}(G,\psi,C,U)=(G,\psi,{}^{\tau}C,U)$ and ${}^{\tau}(\phi,g,f)=(\phi,g,f)$. This functor is fully faithful. Note that $\mathrm{RSD}(\tau'\circ\tau)=\mathrm{RSD}(\tau')\circ\mathrm{RSD}(\tau)$.
