+++
title = "Section 3.2 adjoint twisting data and identities for twisted Shimura data"
pages = "35-37"
status = "draft"
+++

*(p.35, after the choice of $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$.)* We will write
$$\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}=\mathrm{ad}\,\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}\in Z^1(\mathrm{Gal}(E/\mathbb Q),G^{\mathrm{ad}}(E)),$$
and
$$b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}=\mathrm{ad}\,\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}\in G^{\mathrm{ad}}(\mathbb A^\infty_E).$$
As the notation suggests these do not depend on the choice of $\mathfrak a^+$ or $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$. (This follows from the properties listed above.) If $\gamma\in S_{E,\mathbb C}(E)$ then
$$\phi^{\mathrm{ad}}_{E,\tau,\alpha\gamma^{-1},\mu}={}^{(\mathrm{ad}\,\widetilde\mu)(\gamma)}\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}$$
and
$$b^{\mathrm{ad}}_{E,\tau,\alpha\gamma^{-1},\mu}=(\mathrm{ad}\,\widetilde\mu)(\gamma)\,b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}.$$
*[Comparison with Langlands [L] section 6 and the $D\supset E$ inflation formulae omitted.]*

Following Langlands we will set
$${}^{\tau,\mu,\alpha}(G,Y)=({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)={}^{(\tau,\phi_{E,\mathfrak a^+,\tau,\alpha,\mu},b_{E,\mathfrak a^+,\tau,\alpha,\mu})}(G,Y),$$
so that
$$\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}:G\times\mathbb A^\infty\xrightarrow{\ \sim\ }{}^{\tau,\mu,\alpha}G\times\mathbb A^\infty$$
and ${}^\tau\mu\in{}^{\tau,\mu,\alpha}Y$. Note that
$${}^{\tau,\mu,\alpha}(G,Y)=({}^{\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}G,{}^{\tau,\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}Y),$$
*(p.36)* and so ${}^{\tau,\mu,\alpha}(G,Y)$ does not depend on the choice of $\mathfrak a^+$. [...] If $\gamma\in S_{E,\mathbb C}(E)$, then there is a canonical identification
$$\mathrm{conj}_{(\mathrm{ad}\,\widetilde\mu)(\gamma)}:{}^{\tau,\mu,\alpha}(G,Y)\xrightarrow{\ \sim\ }{}^{\tau,\mu,\alpha\gamma^{-1}}(G,Y)$$
and
$$b^{\mathrm{ad}}_{E,\tau,\alpha\gamma^{-1},\mu}=(\mathrm{ad}\,\widetilde\mu)(\gamma)\,b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}.$$
*[$D\supset E$ comparison omitted.]*

As
$$\phi^{\mathrm{ad}}_{E,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=\phi^{\mathrm{ad}}_{E,\tau_1,\alpha_1,{}^{\tau_2}\mu}\,\phi^{\mathrm{ad}}_{E,\tau_2,\alpha_2,\mu},$$
we see that
$${}^{\tau_1\tau_2,\mu,\alpha_1\alpha_2}(G,Y)={}^{\tau_1,{}^{\tau_2}\mu,\alpha_1}({}^{\tau_2,\mu,\alpha_2}(G,Y)).$$
Similarly
$$b^{\mathrm{ad}}_{E,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=b^{\mathrm{ad}}_{E,\tau_1,\alpha_1,{}^{\tau_2}\mu}\,b^{\mathrm{ad}}_{E,\tau_2,\alpha_2,\mu}.$$
If $f:(G_1,Y_1)\to(G_2,Y_2)$ is a morphism of Shimura data and $\mu_1\in Y_1$ is special, then we get a morphism
$${}^{\tau,\mu_1,\alpha}f:{}^{\tau,\mu_1,\alpha}(G_1,Y_1)\longrightarrow{}^{\tau,f(\mu_1),\alpha}(G_2,Y_2).$$
Moreover
$$\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f(\mu_1)}}\circ f={}^{\tau,\mu_1,\alpha}f\circ\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1}}.$$
If $\mu_1,\mu_2\in Y$ are both $E$-special then we set
$$\phi_{E,\tau,\alpha,\mu_1,\mu_2}=\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu_2}\widetilde\phi^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu_1}\in Z^1(\mathrm{Gal}(E/\mathbb Q),{}^{\tau,\mu_1,\alpha}G(E))$$
and
$$b_{E,\tau,\alpha,\mu_1,\mu_2}=\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu_2}\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu_1}\in G(\mathbb A^\infty_E).$$
As the notation suggests, these do not depend on the choices of $\mathfrak a^+$ and $\widetilde b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha}$.

(1) $\mathrm{ad}\,b_{E,\tau,\alpha,\mu_1,\mu_2}=b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}(b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1})^{-1}\in G^{\mathrm{ad}}(\mathbb A^\infty_E)$ and $\phi_{E,\tau,\alpha,\mu_1,\mu_2}\longmapsto\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu_2}(\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1})^{-1}\in Z^1(\mathrm{Gal}(E/\mathbb Q),{}^{\tau,\mu_1,\alpha}G^{\mathrm{ad}}(E))$.

*(p.37)* (2) $\phi_{E,\tau,\alpha,\mu_1,\mu_2}(\sigma)=b_{E,\tau,\alpha,\mu_1,\mu_2}\,\mathrm{conj}_{\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1}(\sigma)}({}^\sigma b_{E,\tau,\alpha,\mu_1,\mu_2})^{-1}$.

(3) If $\widetilde\gamma\in R_{E,\mathbb C}(E)$ maps to $\gamma\in S_{E,\mathbb C}(E)$ then $b_{E,\tau,\alpha\gamma,\mu_1,\mu_2}=\widetilde\mu_2(\widetilde\gamma)^{-1}b_{E,\tau,\alpha,\mu_1,\mu_2}\widetilde\mu_1(\widetilde\gamma)$ and $\phi_{E,\tau,\alpha\gamma,\mu_1,\mu_2}=\mathrm{conj}_{\widetilde\mu_1(\widetilde\gamma)}({}^{\widetilde\mu_1(\widetilde\gamma)^{-1}\widetilde\mu_2(\widetilde\gamma)}\phi_{E,\tau,\alpha,\mu_1,\mu_2})$.

(4) *[$D\supset E$ inflation formulae omitted.]*

(5) $[\phi_{E,\tau,\alpha,\mu_1,\mu_2}]\in H^1(\mathrm{Gal}(E/\mathbb Q),{}^{\tau,\mu_1,\alpha}G)$ is trivial, so that
$$\phi_{E,\tau,\alpha,\mu_1,\mu_2}(\sigma)=\gamma_{E,\tau,\alpha,\mu_1,\mu_2}\,\mathrm{conj}_{\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1}(\sigma)}({}^\sigma\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2})$$
for some $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}\in G(E)$ well defined up to right multiplication by an element of ${}^{\tau,\mu_1,\alpha}G(\mathbb Q)$. We see that
$$\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu_2}={}^{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu_2}$$
and
$$\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}}:{}^{\tau,\mu_1,\alpha}G\xrightarrow{\ \sim\ }{}^{\tau,\mu_2,\alpha}G,$$
and
$$b_{E,\tau,\alpha,\mu_1,\mu_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2}\in{}^{\tau,\mu_2,\alpha}G(\mathbb A^\infty).$$
Moreover
$$\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}}({}^{\tau,\mu_1,\alpha}Y)={}^{\tau,\mu_2,\alpha}Y.$$
