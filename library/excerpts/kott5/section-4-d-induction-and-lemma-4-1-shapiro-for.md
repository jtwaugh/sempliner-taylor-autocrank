+++
title = "Section 4 (D) induction and Lemma 4.1 Shapiro for algebraic cohomology"
pages = "40-41"
status = "draft"
+++

(D) Suppose that $\Delta\subset\Gamma$ is a subgroup. If $X$ is a set with an action of $\Delta$ we will write $\mathrm{Ind}^\Gamma_\Delta X$ for the set of functions $\varphi:\Gamma\to X$ satisfying $\varphi(\tau\sigma)=\tau\varphi(\sigma)$ for all $\tau\in\Delta$ and $\sigma\in\Gamma$. It has an action of $\Gamma$ via $(\sigma\varphi)(\sigma')=\varphi(\sigma'\sigma)$. If $X$ is a group and $\Delta$ acts via group automorphisms, then $\mathrm{Ind}^\Gamma_\Delta X$ is a group via $(\varphi\varphi')(\sigma)=\varphi(\sigma)\varphi'(\sigma)$, and its $\Gamma$ action is via group automorphisms. The map $\epsilon:\mathrm{Ind}^\Gamma_\Delta X\twoheadrightarrow X$, $\varphi\mapsto\varphi(1)$ is $\Delta$-equivariant.

Suppose we have an extension $(0)\to\mathcal E^0\to\mathcal E\to\Delta\to(0)$ and a group $G$ with a $\Delta$-action and a set $\mathcal N$ with a $G\rtimes\Delta$-action, together with a $G\rtimes\Delta$-invariant map $\overline{\phantom{x}}:\mathcal N\to\mathrm{Hom}(\mathcal E^0,G)$ such that ${}^{\overline\nu(e)}\nu=\nu$ for all $e\in\mathcal E^0$ and $\nu\in\mathcal N$. Suppose moreover that we are given a second extension $(0)\to\mathrm{Ind}^\Gamma_\Delta\mathcal E^0\to\widetilde{\mathcal E}\to\Gamma\to(0)$ such that if $\widetilde{\mathcal E}|_\Delta$ denotes the preimage of $\Delta$ in $\widetilde{\mathcal E}$, then there is a map of extensions
$$\begin{array}{ccccccccc}(0)&\to&\mathrm{Ind}^\Gamma_\Delta\mathcal E^0&\to&\widetilde{\mathcal E}|_\Delta&\to&\Delta&\to&(0)\\&&\epsilon\downarrow&&\widetilde\epsilon\downarrow&&\|&&\\(0)&\to&\mathcal E^0&\to&\mathcal E&\to&\Delta&\to&(0).\end{array}$$
We will write $i$ for the natural inclusion $\widetilde{\mathcal E}|_\Delta\hookrightarrow\widetilde{\mathcal E}$. Note that if we think of $\mathcal N$ as a pre-algebraicity condition for $(\widetilde{\mathcal E}|_\Delta,G)$ with the new $\overline\nu$ equal to $\overline\nu\circ\epsilon$ for $\nu\in\mathcal N$, then $\widetilde\epsilon_*:Z^1_{\mathcal N}(\widetilde{\mathcal E}|_\Delta,G)\xrightarrow{\sim}Z^1_{\mathcal N}(\mathcal E,G)$ and $\widetilde\epsilon_*:H^1_{\mathcal N}(\widetilde{\mathcal E}|_\Delta,G)\xrightarrow{\sim}H^1_{\mathcal N}(\mathcal E,G)$, with inverse $\widetilde\epsilon^*$.

Note that $\mathrm{Ind}^\Gamma_\Delta\mathcal N$ has an action of $(\mathrm{Ind}^\Gamma_\Delta G)\rtimes\Gamma$, where $({}^\varphi\nu)(\sigma)={}^{\varphi(\sigma)}(\nu(\sigma))$ for $\varphi\in\mathrm{Ind}^\Gamma_\Delta G$ and $\nu\in\mathrm{Ind}^\Gamma_\Delta\mathcal N$. If $\nu\in\mathrm{Ind}^\Gamma_\Delta\mathcal N$ we define $\overline\nu\in\mathrm{Hom}(\mathrm{Ind}^\Gamma_\Delta\mathcal E^0,\mathrm{Ind}^\Gamma_\Delta G)$ by $\overline\nu(\varphi)(\sigma)=\overline{\nu(\sigma)}(\varphi(\sigma))$.

[p.41] It is easy to check that this makes $\mathrm{Ind}^\Gamma_\Delta\mathcal N$ a pre-algebraicity condition for $(\widetilde{\mathcal E},\mathrm{Ind}^\Gamma_\Delta G)$. Combining lemma 12.10 of [K] with the observation of the last paragraph we get the following result.

**Lemma 4.1.** *In the above situation the composite*
$$H^1_{\mathrm{Ind}^\Gamma_\Delta\mathcal N}(\widetilde{\mathcal E},\mathrm{Ind}^\Gamma_\Delta G)\xrightarrow{(i,\epsilon,\epsilon)^*}H^1_{\mathcal N}(\widetilde{\mathcal E}|_\Delta,G)\xrightarrow{\widetilde\epsilon_*}H^1_{\mathcal N}(\mathcal E,G)$$
*is an isomorphism.*
