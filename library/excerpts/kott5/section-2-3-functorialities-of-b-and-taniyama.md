+++
title = "Section 2.3 functorialities of b and Taniyama relation"
pages = "21,22"
status = "verified"
+++

- If $\mathfrak a^+\in\mathcal{H}(E/F)^+_D$ and $t\in T_{2,E}(\mathbb{A}_D)$, then
$$\overline b_{{}^t\mathfrak a^+,v,\mu,\tau} = \overline b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})(t) = \overline b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}(\mu/{}^\tau\mu))(t_{w(\rho)})$$
where $\rho$ runs over $F$-linear embeddings $\rho : E\hookrightarrow\overline F_v$.
- Suppose that $\mathfrak a^+_E\in\mathcal{H}(E/F)^+$ and $\mathfrak a^+_D\in\mathcal{H}(D/F)^+$. Then we can find a $t\in T_{2,E}(\mathbb{A}_D)$ such that ${}^t\inf_{D/E}\mathfrak a^+_E = \eta_{D/E,*}\mathfrak a^+_D\in\mathcal{H}(E/F)^+_D$, in which case
$$\overline b_{\mathfrak a^+_E,v,\mu,\tau} = \overline b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)}/t_{w(\rho)})) = \overline b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu)(t_{w(\rho)})),$$
where $\rho$ runs over $F$-linear embeddings $E\hookrightarrow\overline F_v$.
[...] Then there is a torus $S_{E,\mathbb C}/\mathbb Q$, called the Serre torus, with cocharacter group
$$X^*(S_E) = \{(\varphi,w)\in\mathrm{Map}(\mathrm{Gal}((E\cap\mathbb C)/\mathbb Q),\mathbb Z)\times\mathbb Z : \varphi(\sigma c\tau)+\varphi(\sigma\tau) = w\ \forall\sigma,\tau\in\mathrm{Gal}((E\cap\mathbb C)/\mathbb Q)\},$$
with a left action of $\mathrm{Gal}(\mathbb C^{\mathrm{alg}}/\mathbb Q)$ given by $\sigma(\varphi,w) = (\tau\mapsto\varphi(\sigma^{-1}\tau),w)$. The torus $S_{E,\mathbb C}$ has an action of $\mathrm{Gal}(E\cap\mathbb C/\mathbb Q)$ defined over $\mathbb Q$ and characterized by $X^*([\tau])(\varphi,w) = (\tau'\mapsto\varphi(\tau'\tau^{-1}),w)$. There is also a canonical cocharacter $\mu^{\mathrm{can}}\in X_*(S_{E,\mathbb C})(\mathbb C)$ defined by $X^*(\mu^{\mathrm{can}})(\varphi,w) = \varphi(1)\in\mathbb Z\cong X^*(\mathbb G_m)$.
[p.22] If $\alpha\in\widetilde S_{E,\mathbb C}(E)$ and $\tau\in\mathrm{Aut}(\mathbb C/\mathbb Q)$ have the same image in $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$ and if $\mathfrak a\in\mathcal{H}(E/\mathbb Q)$, then $\alpha^{-1}\mathrm{sp}(\tau)\in S_{E,\mathbb C}(E)S_{E,\mathbb C}(\mathbb A^\infty)\subset S_{E,\mathbb C}(\mathbb A^\infty_E)$ lifts $\overline b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\tau}\in S_{E,\mathbb C}(\mathbb A^\infty_E)/S_{E,\mathbb C}(E)$.
