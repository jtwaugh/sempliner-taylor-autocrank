+++
title = "Theorem 4.3 (rational Shimura varieties)"
pages = "57-58"
status = "verified"
+++

**Theorem 4.3.** *We have the following objects:*
(I) *For any finite totally imaginary Galois extension $E/\mathbb{Q}$, any $\mathfrak{a}^+\in\mathcal{H}(E/\mathbb{Q})^+$, and any field $L$ of characteristic 0; we may associate a functor $\mathrm{Sh}_{E,\mathfrak{a}^+;L}=\mathrm{Sh}:\mathrm{RSD}(E,\mathfrak{a};L)\to\mathrm{QProj}_L$.*
(II) *To an embedding of fields $\tau:L\hookrightarrow L'$ we may associate a natural isomorphism $\Phi_{E,\mathfrak{a}^+}(\tau)=\Phi(\tau):\tau\circ\mathrm{Sh}_{E,\mathfrak{a}^+;L}\xrightarrow{\sim}\mathrm{Sh}_{E,\mathfrak{a}^+;L'}\circ\mathrm{RSD}(\tau)$.*
(III) *If $D\supset E$ is another finite Galois extension of $\mathbb{Q}$, if $\mathfrak{a}^+_D\in\mathcal{H}(D/\mathbb{Q})^+$ and if $t\in T_{2,E}(\mathbb{A}_D)$ with $\eta_{D/E,*}\mathfrak{a}^+_D={}^{t}\inf_{D/E}\mathfrak{a}^+$, there is a natural isomorphism $\alpha_t:\mathrm{Sh}_{E,\mathfrak{a}^+;L}\xrightarrow{\sim}\mathrm{Sh}_{D,\mathfrak{a}^+_D,L}\circ\inf_{D/E,t}$.*
(IV) *If $(G,\psi,C,U)$ is an object of $\mathrm{RSD}(E,\mathfrak{a};\mathbb{C})$ with $U$ sufficiently small and if $(\phi,h)\in\mathrm{Label}_{E,\mathfrak{a}}(G,\psi,C)$, then $\mathrm{Sh}_{E,\mathfrak{a}^+;\mathbb{C}}(G,\psi,C,U)$ is smooth and we may associate an isomorphism of complex manifolds*
$$\pi_{E,\mathfrak{a}^+;(\phi,h)}=\pi_{(\phi,h)}:{}^{\phi}G(E)^{\mathbb{Q}}_{\mathbb{R}}\backslash(\widetilde{G}_\psi(\mathbb{A}^\infty)/U\times Y(C)_{{}^{\phi}G})\xrightarrow{\sim}\mathrm{Sh}_{E,\mathfrak{a}^+;\mathbb{C}}(G,\psi,C,U)(\mathbb{C}).$$
*These objects satisfy the following properties.*
(1) *$\mathrm{Sh}(G,\psi,C,U)$ is normal, and if $U$ is sufficiently small, then it is smooth.*
(2) *If $U$ is sufficiently small then the group of automorphisms of the variety $\mathrm{Sh}(G,\psi,C,U)$ is finite.*
(3) *If $\phi\in Z^1_{\mathrm{alg}}(\mathcal{E}_3(E/\mathbb{Q})_{\mathfrak{a}},G(E))_{\mathrm{basic}}$, then $\mathrm{Sh}(\phi,1,1):\mathrm{Sh}({}^{\phi}G,\psi\mathrm{loc}_{\mathfrak{a}}\phi^{-1},C,U)\xrightarrow{\sim}\mathrm{Sh}(G,\psi,C,U)$. (This expresses the independence of the choice of 'base point' $G$.)*
(4) *If $z\in Z(G)(E)$ and $u\in U$ and $h\in{}^{\psi}G(\mathbb{R})$, then $\mathrm{Sh}({}^{z}1,z^{-1}uh,1):\mathrm{Sh}(G,\psi,C,U)\to\mathrm{Sh}(G,\psi,C,U)$ is the identity. In particular $\widetilde{G}_\psi(\mathbb{A}^\infty)$ acts on the inverse system $\{\mathrm{Sh}(G,\psi,C)_U\}_U$.*
(5) *$\mathrm{Sh}(1,g,1):\mathrm{Sh}(G,\psi,C,U)\to\mathrm{Sh}(G,\psi,C,V)$ is a faithfully flat, finite morphism of degree $[V\overline{Z(G)(\mathbb{Q})}:gUg^{-1}\overline{Z(G)(\mathbb{Q})}]$. If $V$ is sufficiently small then it is etale.*
(6) *If $U\lhd V$, then $\mathrm{Sh}(1,1,1):\mathrm{Sh}(G,\psi,C,U)\to\mathrm{Sh}(G,\psi,C,V)$ is Galois with group $V\overline{Z(G)(\mathbb{Q})}/U\overline{Z(G)(\mathbb{Q})}\cong V/U(\overline{Z(G)(\mathbb{Q})}\cap V)$ acting via $v\mapsto\mathrm{Sh}(1,v,1)$.*
(7) *$\Phi(1)=\mathrm{Id}$ and $\Phi(\tau'\circ\tau)=\Phi(\tau')\circ{}^{\tau'}\Phi(\tau)$.*
(8) *$\alpha_t\circ\Phi_{E,\mathfrak{a}^+}(\tau)=\Phi_{D,\mathfrak{a}^+_D}(\tau)\circ\alpha_t$.*
(9) *If $D'\supset D$ is another finite Galois extension of $\mathbb{Q}$, if $\mathfrak{a}^+_{D'}\in\mathcal{H}(D'/\mathbb{Q})^+$ and if $t'\in T_{2,D}(\mathbb{A}_{D'})$ with $\eta_{D'/D,*}\mathfrak{a}^+_{D'}={}^{t'}\inf_{D'/D}\mathfrak{a}^+_D$; then $\eta_{D'/E,*}\mathfrak{a}^+_{D'}={}^{t\eta_{D/E}(t')}\inf_{D'/E}\mathfrak{a}^+$ and $\alpha_{t\eta_{D/E}(t')}=\alpha_{t'}\circ\alpha_t$.*
(10) *If $\widetilde{g}_1,\widetilde{g}_2\in\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$, then $\mathrm{Sh}(\widetilde{g}_1)\circ\pi_{(\phi,b)}([(\widetilde{g}_2U,\mu)])=\pi_{(\phi,b)}([(\widetilde{g}_2\widetilde{g}_1^{-1}(\widetilde{g}_1U\widetilde{g}_1^{-1}),\mu)])$.*
(11) *$\pi_{({}^{\gamma}\phi,\gamma bh^{-1})}([(h\widetilde{g}U,\mathrm{conj}_\gamma(\mu))])=\pi_{(\phi,b)}([(\widetilde{g}U,\mu)])$.*
(12) *If $\widetilde{g}_1,\widetilde{g}_2\in\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$, then $\pi_{\widetilde{g}_1(\phi,b)}([(\widetilde{g}_1\widetilde{g}_2U,\mu)])=\pi_{(\phi,b)}([(\widetilde{g}_2U,\mu)])$.*
(13) *$\mathrm{Sh}(\phi,g,f)\circ\pi_{(\phi_1,b_1)}([(\zeta,k)],\mu)=\pi_{(f(\zeta^{-1}\phi_1)\phi,f(b_1k)g^{-1})}(1,f\circ\mu)$. [...]*
(14) *If $G=T$ is a torus and $\tau\in\mathrm{Aut}(\mathbb{C})$, then $\Phi(\tau)(\tau\circ\pi_{(\phi,b)})(\widetilde{g},\mu)=\pi_{(\phi_\tau\phi,b_\tau b)}(\widetilde{g},{}^{\tau}\mu)$, for any $(\tau,\phi_\tau,b_\tau)\in\mathrm{Conj}_{\mathfrak{a}}(T,\{\mu\})$ for which $b_\tau$ lifts $\overline{b}_{\mathfrak{a}^+,\infty,\mu,\tau}\in T(\mathbb{A}^\infty_E)/\overline{T(\mathbb{Q})}T(E)$. Such a pair $(\phi_\tau,b_\tau)$ always exists.*
(15) *$\alpha_t\circ\pi_{E,\mathfrak{a}^+;\rho,(\phi,b)}=\pi_{D,\mathfrak{a}^+_D;\rho,\inf_{D/E,t}(\phi,b)}\circ(\inf_{D/E,t}\times1)$.*
