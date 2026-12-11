+++
title = "Lemma 9.1: Galois norms of degree-zero Serre-torus characters vanish; the correction character is trivial"
pages = "100,101"
status = "draft"
+++

**Lemma 9.1.** (1) Suppose that $\chi\in\mathbb Z[V_{E,\infty}]_0\otimes X_*(S_{E,\mathbb C})(E)\subset X^*(T_{3,E})\otimes X_*(S_{E,\mathbb C})(E)$. Then
$$\prod_{\eta\in\mathrm{Gal}(E/\mathbb Q)}{}^\eta\chi=1.$$
(2) $\prod_{\rho:E\hookrightarrow\mathbb C}{}^{\rho^{-1}}({}^\tau\mu^{\mathrm{can}}/\mu^{\mathrm{can}})\circ\pi_{w(\rho)}:T_{2,E}\longrightarrow S_{E,\mathbb C}$ is trivial.

*Proof:* To prove the first part of the lemma we may replace $E$ with $E\cap\mathbb C$. By linearity we only need to consider the case $\chi=[\tau]\mu^{\mathrm{can}}(\pi_{v_1}/\pi_{v_2})$. As $[\tau]$ is rationally defined we are further reduced to the case $\chi=\mu^{\mathrm{can}}(\pi_{v_1}/\pi_{v_2})$. Thought of as an element of $\mathrm{Hom}(T_{2,E\cap\mathbb C},S_{E,\mathbb C})(E\cap\mathbb C)$ we have
$$\prod_{\eta}{}^\eta(\mu^{\mathrm{can}}\circ\pi_v)=\prod_\eta({}^\eta\mu^{\mathrm{can}})\circ\pi_{\eta v}=\prod_{\eta\in\mathrm{Gal}(E\cap\mathbb C/\mathbb Q)/\mathrm{Gal}((E\cap\mathbb C)_v/\mathbb R)}({}^\eta\mu^{\mathrm{can}}\,{}^{\eta c_v}\mu^{\mathrm{can}})\circ\pi_{\eta v}=\prod_{\eta}({}^\eta\mathrm{wt})\circ\pi_{\eta v}=\mathrm{wt}\circ\prod_{w|\infty}\pi_w.$$
As this does not depend on $v$, the first part of the lemma follows.
For the second part note that this character can be rewritten
$$\prod_{\rho}{}^{\rho^{-1}}({}^\tau\mu^{\mathrm{can}}/\mu^{\mathrm{can}})\circ\pi_{w(\rho)}=\prod_{\eta}{}^{\eta\rho_1^{-1}}({}^\tau\mu^{\mathrm{can}}/\mu^{\mathrm{can}})\circ\pi_{w(\rho_1\eta^{-1})}=\prod_\eta{}^{\eta\rho_1^{-1}}({}^\tau\mu^{\mathrm{can}}/\mu^{\mathrm{can}})\circ\pi_{\eta w(\rho_1)}=\prod_\eta{}^\eta\big({}^{\rho_1^{-1}}({}^\tau\mu^{\mathrm{can}}/\mu^{\mathrm{can}})\circ\pi_{w(\rho_1)}\big)$$
$$=\prod_\eta{}^\eta({}^{\rho_1^{-1}\tau}\mu^{\mathrm{can}}\circ\pi_{w(\rho_1)})\Big/\prod_\eta{}^\eta({}^{\rho_1^{-1}}\mu^{\mathrm{can}}\circ\pi_{w(\rho_1)})=\prod_\eta{}^{\eta}({}^{\tau^{\rho_1}\rho_1^{-1}}\mu^{\mathrm{can}}\circ\pi_{\tau^{\rho_1}w(\tau\rho_1)})\Big/\prod_\eta{}^\eta({}^{\rho_1^{-1}}\mu^{\mathrm{can}}\circ\pi_{w(\rho_1)})$$
$$=\prod_\eta{}^{\eta\tau^{\rho_1}}({}^{\rho_1^{-1}}\mu^{\mathrm{can}}\circ\pi_{w(\tau\rho_1)})\Big/\prod_\eta{}^\eta({}^{\rho_1^{-1}}\mu^{\mathrm{can}}\circ\pi_{w(\rho_1)})=\prod_\eta{}^\eta\big({}^{\rho_1^{-1}}\mu^{\mathrm{can}}\circ(\pi_{w(\tau\rho_1)}/\pi_{w(\rho_1)})\big)=1,$$
by the first part. $\square$
