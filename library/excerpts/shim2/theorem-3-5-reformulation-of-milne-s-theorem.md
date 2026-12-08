+++
title = "Theorem 3.5 (reformulation of Milne's theorem via conjugation data)"
pages = "45"
status = "verified"
+++

**Theorem 3.5.** *Suppose that $E/\mathbb{Q}$ is a finite Galois extension and that $\mathfrak{a}^+\in\mathcal{H}(E/\mathbb{Q})^+$. If $(G,Y)$ is a Shimura datum with $E$ acceptable for $G$, if $(\tau,\phi,b)\in\mathrm{Conj}_{E,\mathfrak{a}}(G,Y)$ and if $U$ is a sufficiently small open compact subgroup of $G(\mathbb{A}^\infty)$, then there is an isomorphism*
$$\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b):{}^{\tau}\mathrm{Sh}(G,Y)_U\xrightarrow{\sim}\mathrm{Sh}^{(\tau,\phi,b)}(G,Y)_{bUb^{-1}}$$
*with the following properties.*
(1) *$\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)\circ{}^{\tau}\mathrm{Sh}(g,1)=\mathrm{Sh}(bgb^{-1},1)\circ\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)$.*
(2) *$\mathrm{Sh}(1,f)\circ\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)=\Phi_{E,\mathfrak{a}^+}(\tau,f\circ\phi,f(b))\circ{}^{\tau}\mathrm{Sh}(1,f)$.*
(3) *If $\delta\in G(E)$ and $h\in G(\mathbb{A}^\infty)$, then $\Phi_{E,\mathfrak{a}^+}(\tau,{}^{\delta}\phi,\delta bh)=\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)\circ{}^{\tau}\mathrm{Sh}(h,1)$.*
(4) *If $(\tau_1,\phi_1,b_1)\in\mathrm{Conj}_{E,\mathfrak{a}^+}{}^{(\tau_2,c_2,b_2)}(G,Y)$ and $(\tau_2,\phi_2,b_2)\in\mathrm{Conj}_{E,\mathfrak{a}^+}(G,Y)$, then*
$$\Phi_{E,\mathfrak{a}^+}(\tau_1\tau_2,\phi_1\phi_2,b_1b_2)=\Phi_{E,\mathfrak{a}^+}(\tau_1,\phi_1,b_1)\circ{}^{\tau_1}\Phi_{E,\mathfrak{a}^+}(\tau_2,\phi_2,b_2).$$
(5) *Suppose that $G=T$ is a torus, that $\mu\in X_*(T)(\mathbb{C})$ and that $(\tau,\phi,b)\in\mathrm{Conj}_{E,\mathfrak{a}}(T,\{\mu\})$. Then*
$$b^{-1}\overline{b}_{\mathfrak{a}^+,\infty,\mu,\tau}\in T(\mathbb{A}^\infty)/\overline{T(\mathbb{Q})}\subset T(\mathbb{A}^\infty_E)/\overline{T(\mathbb{Q})}T(E).$$
*Moreover*
$$\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)\circ\tau\circ\Pi_{T,\{\mu\}}=\mathrm{Sh}(b\overline{b}^{-1}_{\mathfrak{a}^+,\infty,\mu,\tau},1)\circ\Pi_{T,\{{}^{\tau}\mu\}}.$$
*In the special case that $\tau$ fixes the image of $E$ in $\mathbb{C}$, then $\Pi^{-1}_{T,\{{}^{\tau}\mu\}}\circ\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b)\circ\tau\circ\Pi_{T,\{\mu\}}$ equals multiplication by*
$$b^{-1}\prod_{\rho:E\hookrightarrow\mathbb{C}}({}^{\rho^{-1}}\mu)(\mathrm{Art}_E^{-1}\tau^{\widetilde{\rho}})^{-1},$$
*where $\widetilde{\rho}$ is any extension of $\rho$ to $E^{\mathrm{ab}}$.*
(6) *Suppose that $D\supset E$ is another finite Galois extension of $\mathbb{Q}$, that $\mathfrak{a}^+_D\in\mathcal{H}(D/\mathbb{Q})^+$ and that $t\in T_{2,E}(\mathbb{A}_D)$ with ${}^{t}\inf_{D/E}\mathfrak{a}^+=\eta_{D/E,*}\mathfrak{a}^+_D$. Then*
$$\Phi_{D,\mathfrak{a}^+_D}(\inf_{D/E,t}(\tau,\phi,b))=\Phi_{E,\mathfrak{a}^+}(\tau,\phi,b).$$
(7) *If $\mu\in Y$ is an $E$-special point and if $\alpha\in\widetilde{S}_{E,\mathbb{C}}(E)$ lifts $\tau|_{\mathbb{C}^{\mathrm{alg}}}$, then*
$$\Phi_{E,\mathfrak{a}^+}(\tau,\widetilde{\phi}_{E,\mathfrak{a}^+,\tau,\alpha,\mu},\widetilde{b}_{E,\mathfrak{a}^+,\tau,\alpha,\mu})=\Phi(\tau,\mu,\alpha).$$
