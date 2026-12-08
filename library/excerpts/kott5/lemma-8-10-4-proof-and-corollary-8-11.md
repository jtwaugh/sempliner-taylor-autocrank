+++
title = "Lemma 8.10(4) proof and Corollary 8.11"
pages = "96"
status = "verified"
+++

For the fourth part we have
$$\overline b_{{}^t\mathfrak a^+,v,\mu,\tau}/\overline b_{\mathfrak a^+,v,\mu,\tau} = \prod_{\eta\in\mathrm{Gal}(E/F)}\widetilde\eta^{-1}({}^{\rho^{-1}}\mu)((t/{}^{\widetilde\eta}t)_{w(\tau\rho)}({}^{\widetilde\eta}t/t)_{w(\rho)}(t_{w(\rho)}/t_{w(\tau\rho)}))$$
$$= \prod_{\eta\in\mathrm{Gal}(E/F)}\widetilde\eta^{-1}({}^{\rho^{-1}}\mu)((\pi_{w(\rho)}/\pi_{w(\tau\rho)})({}^{\widetilde\eta}t)) = \prod_{\eta\in\mathrm{Gal}(E/F)}({}^{(\rho\eta)^{-1}}\mu)((\pi_{w(\rho\eta)}/\pi_{w(\tau\rho\eta)})(t))$$
$$= \prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\rho)}/t_{w(\tau\rho)}) = \prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\rho)})/\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)}) = \prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\rho)})/\prod_\rho({}^{\rho^{-1}\tau}\mu)(t_{w(\rho)}) = \prod_\rho({}^{\rho^{-1}}(\mu/{}^\tau\mu))(t_{w(\rho)}).$$
Corollary 8.11. Suppose that $D\supset E\supset F$ are finite Galois extensions of a number field $F$, that $T/F$ is a torus split by $E$, that $v$ is a place of $F$, that $\tau\in\mathrm{Aut}(\overline F_v/F)$ and that $\mu\in X_*(T)(\overline F_v)$. Suppose also that $\mathfrak a^+_E\in\mathcal{H}(E/F)^+$ and $\mathfrak a^+_D\in\mathcal{H}(D/F)^+$. Then we can find a $t\in T_{2,E}(\mathbb A_D)$ such that ${}^t\inf_{D/E}\mathfrak a^+_E = \eta_{D/E,*}\mathfrak a^+_D\in\mathcal{H}(E/F)^+_D$, in which case
$$\overline b_{\mathfrak a^+_E,v,\mu,\tau} = \overline b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)}/t_{w(\rho)})) = \overline b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu)(t_{w(\rho)})),$$
where $\rho$ runs over $F$-linear embeddings $E\hookrightarrow\overline F_v$.
