+++
title = "Section 2.2 cor isomorphisms and Kottwitz maps kappa"
pages = "18"
status = "verified"
+++

They induce maps
$$\mathrm{cor}^{\mathrm{glob}} : (\mathbb{Z}[V_E]_0\otimes X_*(T))_{\mathrm{Gal}(E/F)}\xrightarrow{\sim}H^1_{\mathrm{alg}}(\mathcal{E}_3(E/F),T(E))$$
and
$$\mathrm{cor}^{\mathrm{loc}} : (\mathbb{Z}[V_E]\otimes X_*(T))_{\mathrm{Gal}(E/F)}\xrightarrow{\sim}H^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/F),T(\mathbb{A}_E)),$$
which are independent of $\boldsymbol\alpha$ and $\mathfrak a$ and, which Kottwitz showed, are isomorphisms. They satisfy $\mathrm{loc}_{\mathfrak a}\circ\mathrm{cor}^{\mathrm{glob}} = \mathrm{cor}^{\mathrm{loc}}$. (However it is not true that $\mathrm{loc}_{\mathfrak a}\circ\mathrm{cor}^{\mathrm{glob}}_{\boldsymbol\alpha} = \mathrm{cor}^{\mathrm{loc}}_{\boldsymbol\alpha}$ on the level of cocycles.)
Suppose that $E$ is totally complex and that $G/F$ is a reductive group which contains a maximal torus (over $F$), which splits over $E$. Write $\Lambda_G$ for the arithmetic fundamental group of $G$. Then Kottwitz also showed that there are unique maps
$$\kappa : H^1_{\mathrm{alg}}(\mathcal{E}_3(E/F),G(E))\longrightarrow(\mathbb{Z}[V_E]_0\otimes_{\mathbb{Z}}\Lambda_G)_{\mathrm{Gal}(E/F)}$$
and
$$\kappa : H^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/F),G(\mathbb{A}_E))\longrightarrow(\mathbb{Z}[V_E]\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}$$
with the following properties: (1) They are functorial in $G$. (2) If $G = T$ is a torus then they equal $\mathrm{cor}^{-1}$. (3) $\kappa\circ\inf_{D/E}$ equals the composite of the natural isomorphisms [...] (induced by the maps $\mathbb{Z}[V_D]\to\mathbb{Z}[V_E]$ sending $u\mapsto u|_E$) with $\kappa$. (4) $\kappa\circ\mathrm{loc}$ equals the composition of the natural map $(\mathbb{Z}[V_E]_0\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}\to(\mathbb{Z}[V_E]\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}$ with $\kappa$.
We will denote by $\overline\kappa$ the composite
$$H^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/F)_S,G(\mathbb{A}_E))\xrightarrow{\kappa}(\mathbb{Z}[V_E]\otimes\Lambda_G)_{\mathrm{Gal}(E/F)}\twoheadrightarrow\Lambda_{G,\mathrm{Gal}(E/F)}$$
induced by $\sum_w w\otimes x_w\mapsto\sum_w x_w$. Note that $\overline\kappa\circ\mathrm{loc} = 0$.
