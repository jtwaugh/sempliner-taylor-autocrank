+++
title = "Theorem 3.2 (Milne, conjugation of NCF Shimura varieties)"
pages = "39-40"
status = "verified"
+++

**Theorem 3.2** (Milne). *Suppose that $(G,Y)$ is an NCF Deligne Shimura datum, that $E/\mathbb{Q}$ is a finite Galois extension, and that $\mu\in Y$ is an $E$-special point. Suppose also that $\tau\in\mathrm{Aut}(\mathbb{C})$ and choose $\alpha\in\widetilde{S}_{E,\mathbb{C}}(E)$ above $\tau|_{\mathbb{C}^{\mathrm{alg}}}$. Then there are unique morphisms*
$$\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U \xrightarrow{\sim} \mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)}$$
*such that*
$$\Phi(\tau,\mu,\alpha)({}^{\tau}[(1,\mu)]) = (1,{}^{\tau}\mu)$$
*and*
$$\Phi(\tau,\mu,\alpha)\circ{}^{\tau}\mathrm{Sh}(g,1) = \mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),1)\circ\Phi(\tau,\mu,\alpha)$$
*for all $g\in G(\mathbb{A}^\infty)$.*

*If $\mu_1$ and $\mu_2\in Y$ are two $E$-special points, then*
$$\Phi(\tau,\mu_2,\alpha)=\mathrm{Sh}(b_{E,\tau,\alpha,\mu_1,\mu_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}})\circ\Phi(\tau,\mu_1,\alpha).$$
*(Note that the right hand side is unchanged if $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$ is replaced by $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}\beta$ with $\beta\in{}^{\tau,\mu_2,\alpha}G(\mathbb{Q})$, and so the ambiguity in $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$ is unimportant.)*

From these assertions the following additional formulae are easily deduced:
(1) If $\gamma\in S_{E,\mathbb{C}}(E)$ then $\Phi(\tau,\mu,\alpha\gamma)=\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\,\widetilde{\mu})(\gamma)^{-1}})\Phi(\tau,\mu,\alpha)$.
(2) If $f:(G_1,Y_1)\to(G_2,Y_2)$ and $g\in G_2(\mathbb{A}^\infty)$ and $\mu_1\in Y_1$ is an $E$-special point, then $\Phi(\tau,f\circ\mu_1,\alpha)\circ{}^{\tau}\mathrm{Sh}(g,f)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f\circ\mu}}(g),{}^{\tau,\mu_1,\alpha}f)\circ\Phi(\tau,\mu_1,\alpha)$.
(3) $\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)=\Phi(\tau_1,{}^{\tau_2}\mu,\alpha_1)\circ{}^{\tau_1}\Phi(\tau_2,\mu,\alpha_2)$.
(4) If $G=T$ is a torus then $\Phi(\tau,\mu,\alpha)\circ\tau\circ\Pi_{T,\{\mu\}}=\Pi_{T,\{{}^{\tau}\mu\}}$.
