+++
title = "Section 2.2 comparison maps inf_D/E,t"
pages = "17"
status = "verified"
+++

If $\mathfrak a_D\in\mathcal{H}(D/F)$ and $\mathfrak a_E\in\mathcal{H}(E/F)$ the we can find a $t\in T_{2,E}(\mathbb{A}_D)$ with $\eta_{D/E,*}\mathfrak a_D = {}^t\inf_{D/E}\mathfrak a_E$. Then we set
$$\inf_{D/E,t} : Z^1_{\mathrm{alg}}(\mathcal{E}^?(E/F)_{\mathfrak a_E},G(A_E))\xrightarrow{\inf_{D/E}}Z^1_{\mathrm{alg}}(\mathcal{E}^?(E/F)_{D,\inf_{D/E}\mathfrak a_E},G(A_D))\xrightarrow{z_t}Z^1_{\mathrm{alg}}(\mathcal{E}^?(E/F)_{D,\eta_{D/E,*}\mathfrak a_D},G(A_D))\xrightarrow{\eta^*_{D/E}}Z^1_{\mathrm{alg}}(\mathcal{E}^?(D/F)_{\mathfrak a_D},G(A_D)).$$
This map is functorial in $G$, preserves basic subsets, commutes with products, and passes to cohomology, where it is independent of $\mathfrak a_D$, $\mathfrak a_E$ and $t$ so we will denote it simply $\inf_{D/E}$. These maps are all injective even on the level of cohomology. They commute with all the maps in the above commutative diagram, except those between the top and second rows. We have
$$\mathrm{loc}_{\mathfrak a_D}(\inf_{D/E,t}(\phi)) = {}^{\boldsymbol\nu_\phi(t)}\inf_{D/E,t}(\mathrm{loc}_{\mathfrak a_E}\phi).$$
Note that $\inf_{E/E,t} = z_t$ and $\boldsymbol\nu_{\inf_{D/E,t}\phi} = \boldsymbol\nu_\phi\circ\eta_{D/E}$. If $a\in T_{2,E}(\mathbb{A}_F)$ and $b\in\mathcal{E}^{\mathrm{glob}}(E/F)^0_D$ and $c\in\mathcal{E}^{\mathrm{glob}}(E/F)^0_D$, then
$$\inf_{D/E,abct}(\phi) = {}^{\boldsymbol\nu_\phi(b)}\inf_{D/E,t}(\phi)$$
if $\phi\in Z^1_{\mathrm{alg}}(\mathcal{E}_3(E/F)_{\mathfrak a_E},G(E))$ or $Z^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{glob}}(E/F)_{\mathfrak a_E},G(\mathbb{A}_E))$, while
$$\inf_{D/E,abct}(\phi) = {}^{\boldsymbol\nu_\phi(c^{-1})}\inf_{D/E,t}(\phi)$$
if $\phi$ is in any of the other groups of cocycles $Z^1_{\mathrm{alg}}(\mathcal{E}^?(E/F)_{\mathfrak a_E},G(A_E))$. If $C\supset D$ is another finite Galois extension of $F$ and if $\mathfrak a_C\in\mathcal{H}(C/F)$ and if $t'\in T_{2,D}(\mathbb{A}_C)$ with $\eta_{C/D,*}\mathfrak a_C = {}^{t'}\inf_{C/D}\mathfrak a_D$, then
$$\inf_{C/D,t'}\circ\inf_{D/E,t} = \inf_{C/E,t\eta_{D/E}(t')}.$$
