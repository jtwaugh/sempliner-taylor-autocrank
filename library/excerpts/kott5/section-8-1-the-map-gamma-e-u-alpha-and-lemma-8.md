+++
title = "Section 8.1 the map gamma E u alpha and Lemma 8.1"
pages = "76"
status = "draft"
+++

[p.76] 8.1. Technical lemmas. Suppose that $D\supset E\supset F$ are finite Galois extensions of a number field $F$, that $u$ is a place of $D$ and that $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathcal Z(D/F)$. We define
$$\gamma_{E,u,\boldsymbol\alpha}:W_{D/F,\boldsymbol\alpha}\longrightarrow\mathbb A_D^\times/D^\times,\qquad ae^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma)\longmapsto(N_{D/E}(a)/a^{[D:E]})\prod_{\eta\in\mathrm{Gal}(D/E)}(\alpha^{\mathrm{glob}}(\eta,\sigma)\beta(\eta)_{\eta u})/(\alpha^{\mathrm{glob}}(\sigma,\eta)\,{}^\sigma(\beta(\eta)_{\eta u}))$$
$$=\prod_{\eta\in\mathrm{Gal}(D/E)}e^{\mathrm{glob}}_{\boldsymbol\alpha}(\eta)(ae^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma))e^{\mathrm{glob}}_{\boldsymbol\alpha}(\eta\sigma)^{-1}/((ae^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma))e^{\mathrm{glob}}_{\boldsymbol\alpha}(\eta)e^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma\eta)^{-1})\ {}^{(1-\sigma)}\Big(\prod_{\eta\in\mathrm{Gal}(D/E)}\beta(\eta)_{\eta u}\Big).$$
Lemma 8.1. With the above notation and assumptions we have:
(1) If $a\in\mathbb A_D^\times/D^\times$ then $\gamma_{E,u,\boldsymbol\alpha}(a)=N_{D/E}(a)/a^{[D:E]}$.
(2) $\gamma_{E,u,\boldsymbol\alpha}(\sigma_1\sigma_2)=\gamma_{E,u,\boldsymbol\alpha}(\sigma_1)^{\sigma_2}\gamma_{E,u,\boldsymbol\alpha}(\sigma_2)$, i.e. $\gamma_{E,u,\boldsymbol\alpha}\in Z^1(W_{E/F,\boldsymbol\alpha},\mathbb A_D^\times/D^\times)$.
(3) $\gamma_{E,u,\boldsymbol\alpha}$ descends to a map $\overline\gamma_{E,u,\boldsymbol\alpha}:W_{D/F,\boldsymbol\alpha}/\Delta_D\to\mathbb A_D^\times/D^\times\Delta_D$.
(4) $\gamma_{E,u,\boldsymbol\alpha}(\mathrm{conj}_a(\sigma))=(N_{D/E}(a/{}^\sigma a)/(a/{}^\sigma a)^{[D:E]})\gamma_{E,u,\boldsymbol\alpha}(\sigma)$ for $a\in\mathbb A_D^\times/D^\times$.
(5) ${}^\sigma\gamma_{E,u,\boldsymbol\alpha}(\tau)=\gamma_{E,u,\boldsymbol\alpha}(e^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma)\tau e^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma)^{-1})^{(\sigma\tau\sigma^{-1}-1)}\gamma_{E,u,\boldsymbol\alpha}(e^{\mathrm{glob}}_{\boldsymbol\alpha}(\sigma))$.
(6) $\gamma_{E,\sigma u,\boldsymbol\alpha}={}^{\prod_{\eta\in\mathrm{Gal}(D/E)}(\beta(\eta)_{\eta\sigma u}/\beta(\eta)_{\eta u})}\gamma_{E,u,\boldsymbol\alpha}$ (left superscript as printed).
(7) $\gamma_{E,u,{}^\gamma\boldsymbol\alpha}(i_{\gamma^{\mathrm{glob}}}(\sigma))=\gamma_{E,u,\boldsymbol\alpha}(\sigma)\,{}^{(\sigma-1)}\Big(\prod_{\eta\in\mathrm{Gal}(D/E)}\gamma^{\mathrm{loc}}(\eta)_{\eta u}\Big)$.
(8) $\gamma_{E,u,{}^t\boldsymbol\alpha}\circ\mathfrak z_t={}^{\prod_{\eta\in\mathrm{Gal}(D/E)}t_{\eta u}/{}^\eta(t_u)}\gamma_{E,u,\boldsymbol\alpha}$ (left superscript as printed).
Proof [first part]: $\gamma_{E,u,\boldsymbol\alpha}(a)=(N_{D/E}(a\alpha^{\mathrm{glob}}(1,1)^{-1})/(a\alpha^{\mathrm{glob}}(1,1)^{-1})^{[D:E]})\prod_{\eta\in\mathrm{Gal}(D/E)}\alpha^{\mathrm{glob}}(\eta,1)/\alpha^{\mathrm{glob}}(1,\eta)=N_{D/E}(a)/a^{[D:E]}$. [Rest of proof: pp.76-77.]
