+++
title = "Section 2.3 rigidification and special elements b"
pages = "20"
status = "verified"
+++

If $E$ is totally imaginary, the stabilizer in $T_{2,E}(\mathbb{A}_D)$ of any element of $\mathcal{H}(E/F)^+_D$ is
$$\mathcal{E}^{\mathrm{loc}}(E/F)^0_D\mathcal{E}^{\mathrm{glob}}(E/F)^0_DT_{2,F}(\mathbb{A}_F)\prod_{w\in V_E}\overline{E^\times(E^\times_\infty)^0}.$$
[...] Suppose that $\mathfrak a^+_C\in\mathcal{H}(C/F)^+$ and $\mathfrak a^+_D\in\mathcal{H}(D/F)^+$ and $\mathfrak a^+_E\in\mathcal{H}(E/F)^+$ satisfy $\eta_{C/D,*}\mathfrak a^+_C = {}^{t'}\inf_{C/D}\mathfrak a^+_D$ and $\eta_{D/E,*}\mathfrak a^+_D = {}^t\inf_{D/E}\mathfrak a^+_E$ with $t'\in T_{2,D}(\mathbb{A}_C)$ and $t\in T_{2,E}(\mathbb{A}_D)$. Then
$$\eta_{C/E,*}\mathfrak a^+_C = {}^{t\eta_{D/E}(t')}\inf_{C/E}\mathfrak a^+_E.$$
Now suppose that $\mathfrak a^+\in\mathcal{H}(E/F)^+_D$, that $T/F$ is a torus split by $E$, that $v$ is a place of $F$, that $\tau\in\mathrm{Aut}(\overline F_v/F_v)$ is a field theoretic automorphism of $\overline F_v$ fixing $F$ (but not necessarily continuous), and that $\mu\in X_*(T)(\overline F_v)$. Then there is a well defined element
$$\overline b_{\mathfrak a^+,v,\mu,\tau}\in T(\mathbb{A}_D)/T(D)T(D_v)\overline{T(F)T(F_\infty)_0}$$
with the following properties:
- If $D = E$ and $\boldsymbol\alpha\in\mathfrak a$, the image of $\mathfrak a^+$ in $\mathcal{H}(E/F)$, then there is a lift $b\in T(\mathbb{A}_D)$ of $\overline b_{\mathfrak a^+,v,\mu,\tau}$ such that
$$\mathrm{loc}_{\mathfrak a}\mathrm{cor}^{\mathrm{glob}}_{\boldsymbol\alpha}(({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})) = {}^b\mathrm{cor}^{\mathrm{loc}}_{\boldsymbol\alpha}(({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})).$$
- $\overline b_{\mathfrak a^+,v,\mu,\tau_1\tau_2} = \overline b_{\mathfrak a^+,v,{}^{\tau_2}\mu,\tau_1}\overline b_{\mathfrak a^+,v,\mu,\tau_2}$.
- If $\tau$ is continuous, then $\overline b_{\mathfrak a^+,v,\mu,\tau} = 1$.
- If if $\rho : E^{\mathrm{ab}}\hookrightarrow\overline F_v$ is $F$-linear, if $\tau$ fixes the image of $E$ in $\overline F_v$, and if $a_\rho\in\mathbb{A}_E^\times$ with $\rho\circ\mathrm{Art}_E(a_\rho) = \tau\circ\rho$, then
$$\overline b_{\mathfrak a^+,v,\mu,\tau} = \prod_{\eta\in\mathrm{Gal}(E/F)}\eta({}^{\rho^{-1}}\mu)(a_\rho)^{-1}.$$
