+++
title = "Section 3.2 p.34: the Langlands data phi-tilde and b-tilde attached to an E-special point, observations (1)-(6)"
pages = "34"
status = "draft"
+++

**3.2. Langlands' theory of conjugation of Shimura data.** Let $\mathfrak a^+\in\mathcal H(E/\mathbb Q)^+$. Also fix choices of $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ lifting $b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ and hence also of $\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ as in section 2.6.

Suppose that $\alpha\in\widetilde S_{E,\mathbb C}(E)$ and $\tau\in\mathrm{Aut}(\mathbb C)$ have the same image in $\mathrm{Gal}(\mathbb C^{\mathrm{alg}}/\mathbb Q)$. Suppose also that $\mu\in Y$ is $E$-special, and choose a torus $T\subset G$ defined over $\mathbb Q$ and split by $E$, through which $\mu$ factors. Then $\widetilde\mu:R_{E,\mathbb C}\to T$ over $\mathbb Q$.

We define
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha})\in Z^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q)_{\mathfrak a},G(E))_{\mathrm{basic}}$$
and
$$\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha})\in T(\mathbb A^\infty_E)\subset G(\mathbb A^\infty_E).$$
These depend on the the choice of $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$. If we change $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$ by $h\gamma$ with $h\in\overline{R^1_{E,\mathbb C}(\mathbb Q)}$ and $\gamma\in R^1_{E,\mathbb C}(E)$, then $\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ changes to $\widetilde\mu_{Y,E}(h\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ changes to ${}^{\widetilde\mu_{Y,E}(\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$.

We have the following observations, which all follow from the corresponding results for $\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}}_{\mathbb C},\alpha}$ and $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}}_{\mathbb C},\alpha}$:

(1) $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak a}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}={}^{\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}}1$.

(2) $\boldsymbol\nu_{\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}}=\prod_{\rho:E\hookrightarrow\mathbb C}({}^{\rho^{-1}}(\mu/{}^\tau\mu))\circ\pi_{v(\rho)}$, which by lemmas 2.3 is valued in $Z(G)$.

(3) $[\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}]=\boldsymbol\phi_{G,Y,\tau}\in H^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q),G(E))_{\mathrm{basic}}$. (This is seen by reduction to the case $G=R_{E,\mathbb C}$ and using the results listed in section 2.5.)

(4) $(\tau,\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu},\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu})\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$.

(5) Given $\tau_1,\tau_2\in\mathrm{Aut}(\mathbb C)$ and $\alpha_i\in\widetilde S_{E,\mathbb C}(E)$ having the same image in $\mathrm{Gal}(\mathbb C^{\mathrm{alg}}/\mathbb Q)$ as $\tau_i$, there exists $\beta\in Z(G)(E)$, independent of $\mu\in Y$ $E$-special, such that
$$\beta\widetilde b_{E,\mathfrak a^+,\tau_1\tau_2,\alpha_1\alpha_2,\mu}\equiv\widetilde b_{E,\mathfrak a^+,\tau_1,\alpha_1,{}^{\tau_2}\mu}\widetilde b_{E,\mathfrak a^+,\tau_2,\alpha_2,\mu}\bmod\overline{Z(G)(\mathbb Q)}$$
and
$${}^\beta\widetilde\phi_{E,\mathfrak a^+,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=\widetilde\phi_{E,\mathfrak a^+,\tau_1,\alpha_1,{}^{\tau_2}\mu}\phi_{E,\mathfrak a^+,\tau_2,\alpha_2,\mu}.$$

(6) If $\gamma\in S_{E,\mathbb C}(E)$ then $\gamma$ has a lift $\widetilde\gamma\in R_{E,\mathbb C}(E)$ (independent of $\mu$) such that
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}={}^{\widetilde\mu(\widetilde\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$$
and
$$\widetilde b_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}=\widetilde\mu(\widetilde\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}.$$

*(p.35)* Following Langlands we will set
$${}^{\tau,\mu,\alpha}(G,Y)=({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)={}^{(\tau,\phi_{E,\mathfrak a^+,\tau,\alpha,\mu},b_{E,\mathfrak a^+,\tau,\alpha,\mu})}(G,Y),$$
so that $\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}:G\times\mathbb A^\infty\xrightarrow{\sim}{}^{\tau,\mu,\alpha}G\times\mathbb A^\infty$ and ${}^\tau\mu\in{}^{\tau,\mu,\alpha}Y$. Note that ${}^{\tau,\mu,\alpha}(G,Y)=({}^{\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}G,{}^{\tau,\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}Y)$ [where $\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}=\mathrm{ad}\,\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}=\mathrm{ad}\,\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ do not depend on the choice of $\mathfrak a^+$ or $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$], and so ${}^{\tau,\mu,\alpha}(G,Y)$ does not depend on the choice of $\mathfrak a^+$.
