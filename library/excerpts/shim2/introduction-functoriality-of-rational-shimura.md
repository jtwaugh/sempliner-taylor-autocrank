+++
title = "Introduction: functoriality of rational Shimura varieties (printed composition law)"
pages = "8"
status = "verified"
+++

By a *morphism* $(\phi,g,f):(G_1,\psi_1,C_1,U_1)\to(G_2,\psi_2,C_2,U_2)$ of rational Shimura data over $L$, we mean
- a cocycle $\phi\in Z^1_{\mathrm{alg}}(\mathcal{E}_3(E/\mathbb{Q})_{\mathfrak{a}^+},G_2(E))_{\mathrm{basic}}$,
- an element $g\in G_2(\mathbb{A}_E)$,
- and a morphism $f:G_1\to{}^{\phi}G_2$ defined over $\mathbb{Q}$,

such that $f\circ\psi_1={}^{g^{-1}}\psi_2\mathrm{loc}_{\mathfrak{a}}\phi^{-1}$ and $f(C_1)\subset C_2$ and $(\mathrm{conj}_g\circ f)(U_1)\subset U_2$. Given such a morphism we obtain a morphism a morphism of varieties over $E$:
$$\mathrm{Sh}(\phi,g,f):\mathrm{Sh}(G_1,\psi_1,C_1,U_1)\longrightarrow\mathrm{Sh}(G_2,\psi_2,C_2,U_2).$$
(The case $\phi\in Z^1(\mathrm{Gal}(E/\mathbb{Q}),Z(G)(E)$ and $f=1$ recovers the action of $\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$.) We have
$$\mathrm{Sh}(\phi_1,g_1,f_1)\circ\mathrm{Sh}(\phi_1,g_2,f_2)=\mathrm{Sh}(f_1(\phi_2)\phi_1,g_1f_1(g_2),f_1\circ f_2).$$
