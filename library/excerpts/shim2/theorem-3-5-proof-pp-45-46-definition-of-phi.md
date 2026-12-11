+++
title = "Theorem 3.5 proof pp.45-46: definition of Phi via a Langlands base point and its independence of the choices"
pages = "45-46"
status = "draft"
+++

*Proof [of Theorem 3.5]:* Suppose that $T\subset G$ is a maximal torus defined over $\mathbb Q$ such that $T^{\mathrm{ad}}(\mathbb R)$ is compact and $T$ is split by $E$. Then we may choose $\mu\in Y$ that factors through $T$. It will be $E$-special. Choosing $\alpha$ as in part (7) of the theorem, we may find $\delta\in G(E)$ and $h\in G(\mathbb A^\infty)$ such that
$$(\tau,\phi,b)=(\tau,{}^\delta\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu},\delta\widetilde b_{K,\mathfrak a^+,\tau,\alpha,\mu}h).$$
*(p.46)* Then we are forced to set
$$\Phi_{E,\mathfrak a^+}(\tau,\phi,b)=\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(h,1).$$
We must check that this is a good definition.

If we replace $\widetilde b_{K,\mathfrak a^+,\tau,\alpha,\mu}$ by $\widetilde\mu_{Y,E}(\gamma z)\widetilde b_{K,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ by ${}^{\widetilde\mu_{Y,E}(\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$, with $\gamma\in R^1_{E,\mathbb C}(E)$ and $z\in\overline{R^1_{E,\mathbb C}(\mathbb Q)}$; then $\delta$ is replaced by $\delta\widetilde\mu_{Y,E}(\gamma)^{-1}$ and $h$ is replaced by $h\widetilde\mu_{Y,E}(z)^{-1}$. But $\mathrm{Sh}(1,\mathrm{conj}_{\delta\widetilde\mu_{Y,E}(\gamma)^{-1}})=\mathrm{Sh}(1,\mathrm{conj}_\delta)$ and $\mathrm{Sh}(h\widetilde\mu_{Y,E}(z)^{-1},1)=\mathrm{Sh}(h,1)$, and so the definition is independent of the choice of $\widetilde b_{K,\mathfrak a^+,\tau,\alpha,\mu}$.

If $\widetilde\gamma\in{}^{\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}}G(\mathbb Q)$ then
$$\begin{array}{rl}&\mathrm{Sh}(1,\mathrm{conj}_{\delta\widetilde\gamma})\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(b^{-1}\widetilde\gamma^{-1}bh,1)\\=&\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\mathrm{Sh}(\widetilde\gamma,1)\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(b^{-1}\widetilde\gamma^{-1}bh,1)\\=&\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(h,1),\end{array}$$
and so the definition is independent of the choice of $\delta$ and $h$.

If we replace $\alpha$ by $\alpha\gamma^{-1}$ with $\gamma\in S_{E,\mathbb C}(E)$, then there is a lift $\widetilde\gamma\in R_{E,\mathbb C}(E)$ of $\gamma$ such that $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}={}^{\widetilde\mu(\widetilde\gamma)}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde b_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}=\widetilde\mu(\widetilde\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and so
$$(\tau,\phi,b)=(\tau,{}^{\delta\widetilde\mu(\widetilde\gamma)^{-1}}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu},\delta\widetilde\mu(\widetilde\gamma)^{-1}\widetilde b_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}h).$$
Then, because $\Phi(\tau,\mu,\alpha\gamma^{-1})=\mathrm{Sh}(1,\mathrm{conj}_{\widetilde\gamma})\circ\Phi(\tau,\mu,\alpha)$, we see that
$$\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(h,1)=\mathrm{Sh}(1,\mathrm{conj}_{\delta\widetilde\mu(\widetilde\gamma)^{-1}})\circ\Phi(\tau,\mu,\alpha\gamma^{-1})\circ{}^\tau\mathrm{Sh}(h,1),$$
and our definition is independent of the choice of $\alpha$.

Finally if we replace $\mu$ by $\mu'$, then
$$(\tau,\phi,b)=(\tau,{}^{\delta\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}}\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu'},(\delta\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'})\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu'}(\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu'}\gamma_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}h)).$$
We must check that
$$\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(h,1)=\mathrm{Sh}(1,\mathrm{conj}_{\delta\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}})\circ\Phi(\tau,\mu',\alpha)\circ{}^\tau\mathrm{Sh}(\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu'}\gamma_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}h,1),$$
or that
$$\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu}\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu'},1)=\mathrm{Sh}(1,\mathrm{conj}_{\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}})\circ\mathrm{Sh}(b_{E,\tau,\alpha,\mu,\mu'}\gamma^{-1}_{E,\tau,\alpha,\mu,\mu'},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu,\mu'}})\circ\Phi(\tau,\mu,\alpha),$$
or even that
$$\mathrm{Sh}(\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu'}\widetilde b^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu},1)\circ\Phi(\tau,\mu,\alpha)=\mathrm{Sh}(\gamma^{-1}_{E,\mathfrak a^+,\tau,\alpha,\mu,\mu'}b_{E,\tau,\alpha,\mu,\mu'},1)\circ\Phi(\tau,\mu,\alpha),$$
which is true.

Having checked that our definition is good we must check the desired properties. Property (7) is part of the definition, while property (3) follows easily from the definition.
