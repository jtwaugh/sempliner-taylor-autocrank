+++
title = "Lemma 9.3 (b-bar at mu-can equals the Taniyama element), its proof, Lemma 9.4 and Corollary 9.6(4),(5)"
pages = "104,105"
status = "draft"
+++

**Lemma 9.3.** If $\alpha\in\widetilde S_{E,\mathbb C}(E)$ and $\tau\in\mathrm{Aut}(\mathbb C)$ have the same image in $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$, then
$$\bar b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\tau}\in S_{E,\mathbb C}(\mathbb A^\infty_E)/S_{E,\mathbb C}(E)=R_{E,\mathbb C}(\mathbb A^\infty_E)/R_{E,\mathbb C}(E)R^1_{E,\mathbb C}(\mathbb A^\infty_E)$$
equals the image of $b_{E,\mathrm{Tan},\alpha}$.

*Proof:* Replacing $\mathfrak a^+$ by ${}^t\mathfrak a^+$ leaves $\bar b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\tau}$ unchanged. (Use corollary 9.1 [sic: Lemma 9.1], lemma 8.12 and note that $\overline{S_{E,\mathbb C}(\mathbb Q)S_{E,\mathbb C}(\mathbb R)}=S_{E,\mathbb C}(\mathbb Q)S_{E,\mathbb C}(\mathbb R)$.) Thus it suffices to prove the assertion with $\mathfrak a^+=\mathfrak a^+_0$, the class defined in section 8.5. In this case we may take $\Gamma_{0,\rho_0}(w^{\rho_0}_\eta)=e^{\mathrm{glob}}_{\boldsymbol\alpha_0}(\eta^{\rho_0})$, and the result then follows from comparing the formula at the end of section 8.5 with the formula in item (2) of section 9.2. $\square$

**Lemma 9.4.** Suppose that $D\supset E$ are finite Galois extensions of $\mathbb Q$. (1) $\overline{R_{E,\mathbb C}(\mathbb Q)}R_{E,\mathbb C}(D)=\overline{R^1_{E,\mathbb C}(\mathbb Q)}R_{E,\mathbb C}(D)$. (2) $(\overline{R_{E,\mathbb C}(\mathbb Q)}R_{E,\mathbb C}(D))\cap R^1_{E,\mathbb C}(\mathbb A^\infty_D)=\overline{R^1_{E,\mathbb C}(\mathbb Q)}R^1_{E,\mathbb C}(D)$. (Here the closures are taken in $R_{E,\mathbb C}(\mathbb A^\infty_D)$.)
*Proof:* For the first part suppose that $\gamma_i\in R_{E,\mathbb C}(\mathbb Q)$ tend to $h\in\overline{R_{E,\mathbb C}(\mathbb Q)}$. As $S_{E,\mathbb C}(\mathbb Q)\subset S_{E,\mathbb C}(\mathbb A^\infty)$ is discrete, we may suppose that all the $\gamma_i$ have the same image $\delta\in S_{E,\mathbb C}(\mathbb Q)$. Then $h=(\lim_i\gamma_1^{-1}\gamma_i)\gamma_1\in\overline{R^1_{E,\mathbb C}(\mathbb Q)}R_{E,\mathbb C}(\mathbb Q)$. [...] $\square$

**Corollary 9.6.** [...] (4) Suppose that $D\supset E$ are finite Galois extensions of $\mathbb Q$, that $\mathfrak a^+_E\in\mathcal H(E/\mathbb Q)^+$, that $\mathfrak a^+_D\in\mathcal H(D/\mathbb Q)^+$ and that $t\in T_{2,E}(\mathbb A_D)$ with $\eta_{D/E,*}\mathfrak a^+_D={}^t\inf_{D/E}\mathfrak a^+_E$. Suppose also that $\alpha_D\in\widetilde S_{D,\mathbb C}(D)$ and $\alpha_E\in\widetilde S_{E,\mathbb C}(E)$ have the same image in $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$, so that $\alpha_E^{-1}\widetilde N_{D/E}(\alpha_D)\in S_{E,\mathbb C}(D)$. Then
$$b_{\mathfrak a^+_E,\infty,\mu^{\mathrm{can}}_E,\alpha_E}=(\alpha_E^{-1}\widetilde N_{D/E}(\alpha_D))\,N_{D/E}(b_{\mathfrak a^+_D,\infty,\mu^{\mathrm{can}}_D,\alpha_D})\prod_{\rho:E\hookrightarrow\mathbb C}{}^{\rho^{-1}}({}^{\bar\alpha_E}\mu^{\mathrm{can}}_E/\mu^{\mathrm{can}}_E)(t_{w(\rho)})\in R_{E,\mathbb C}(\mathbb A^\infty_D)/\overline{R^1_{E,\mathbb C}(\mathbb Q)}R_{E,\mathbb C}(D).$$
(5) If $\mathfrak a_0^+$ is as in section 8.5 and if $\tau\in\mathrm{Aut}(\mathbb C)$, then there is an element $\alpha_0(\tau)\in\widetilde S_{E,\mathbb C}(E)$ such that $\tau$ and $\alpha_0(\tau)$ have the same image in $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$ and
$$b_{\mathfrak a^+_0,\infty,\mu^{\mathrm{can}},\alpha_0(\tau)}=\prod_{\eta\in\mathrm{Gal}(E/\mathbb Q)}\eta({}^{\rho^{-1}}\mu^{\mathrm{can}})\Big(\widetilde{\widetilde\Gamma_{0,\rho_0}(\tau^\rho)}^{-1}e^{\mathrm{glob}}_{\boldsymbol\alpha_0}(\eta(\tau^\rho)^{-1})^{-1}e^{\mathrm{glob}}_{\boldsymbol\alpha_0}(\eta)\Big),$$
where $\widetilde{\widetilde\Gamma_{0,\rho_0}(\tau^\rho)}$ is any lift of $\widetilde\Gamma_{0,\rho_0}(\tau^\rho)$ to $W_{E/\mathbb Q,\mathfrak a}$.
[Proof of (4), p.106: "follows from comment 5 before lemma 9.2, lemma 9.1, corollary 8.11 and part 1 of lemma 8.10."]
