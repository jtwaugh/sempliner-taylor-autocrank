+++
title = "Pushforward rules for the auxiliary elements g along eta"
lifecycle = "active"
deps = [
    "g-element-properties",
    "rigidified-h-plus-torsor",
]
conventions = [
    "hplus",
    "iota_eta",
    "e_glob",
    "e2",
    "loc_a",
    "t2",
    "rho_mu",
]
sources = [
    "kott5#section-8-3-8-4-auxiliary-elements-g-and",
    "kott5#section-2-3-p-12-inf-and-eta-identities-on-h",
]
checks = []
+++

## Statement
Notation as in [[g-element-properties]]; for an $F$-linear $\widetilde\rho:D\hookrightarrow\overline F_v$, $u(\widetilde\rho)\in V_D$ is the induced place, and $\eta_{D/E}:T_{2,D}\to T_{2,E}$ is $\eta^0_{D/E}$ (convention `iota_eta`), so that $\eta_{D/E}(t)_w=\prod_{\zeta\in\mathrm{Gal}(D/E)}t_{\zeta u}$ for any $u|w$. Let $\rho:E\hookrightarrow\overline F_v$ be $F$-linear and $\tau\in\mathrm{Aut}(\overline F_v/F)$.
(kott5 Lemma 8.8(6).) If $\mathfrak a^+\in\mathcal H(D/F)^+_D$, $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathfrak a$ and $\widetilde\rho:D\hookrightarrow\overline F_v$ extends $\rho$, then in $\mathbb A_D^\times/D^\times\Delta_ED_v^\times$
$$\bar g_{\eta_{D/E,*}\mathfrak a^+,v,\rho}(\tau)=N_{D/E}\big(\bar g_{\mathfrak a^+,v,\widetilde\rho}(\tau)\big)\prod_{\zeta\in\mathrm{Gal}(D/E)}\beta(\zeta)_{\zeta u(\widetilde\rho)}/\beta(\zeta)_{\zeta u(\tau\widetilde\rho)}=\prod_{\zeta\in\mathrm{Gal}(D/E)}\bar g_{\mathfrak a^+,v,\widetilde\rho\zeta^{-1}}(\tau).$$

(Here $N_{D/E}$ and the products are well defined on the quotients because $N_{D/E}\Delta_D\subset\Delta_E$ and $N_{D/E}(D^\times D_v^\times)\subset E^\times E_v^\times$.)

## Proof
(Transcription of kott5 pp.90-91 with the identities used named; not re-derived independently.)
**First equality.** Use the identifications (kott5 p.90; p.12 excerpt)
$$W_{E/F,D,\eta_*\mathfrak a}\cong(\mathbb A_D^\times/D^\times\rtimes W_{D/F,\mathfrak a})/(\mathbb A_D^\times/D^\times),\quad\mathcal E^{\mathrm{glob}}(E/F)_{D,\eta_*\mathfrak a}\cong(\mathcal E^{\mathrm{glob}}(E/F)^0_D\rtimes\mathcal E^{\mathrm{glob}}(D/F)_{\mathfrak a})/\mathcal E^{\mathrm{glob}}(D/F)^0,$$
$$\mathcal E_2(E/F)_{D,\eta_*\mathfrak a}\cong(T_{2,E}(\mathbb A_D)\rtimes\mathcal E_2(D/F)_{\mathfrak a})/T_{2,D}(\mathbb A_D).$$
These are pushouts along $\eta_{D/E}$, and they commute with $\mathrm{loc}$. Extend $\widetilde\rho$ to $\widehat\rho:D^{\mathrm{ab}}\hookrightarrow\overline F_v$ and put $x=\tau^{\widehat\rho}$. By [[rigidified-h-plus-torsor]] (4), the datum of $\eta_*\mathfrak a^+$ at $\widehat\rho|_{E^{\mathrm{ab}}D}$ is $\eta_{D/E,\widehat\rho,*}[\Gamma_{\widehat\rho}]$. By kott5 Lemma 8.2(10) (p.78), its value at $x$ is the class of $(\gamma_{E,u(\widehat\rho),\boldsymbol\alpha}(Y),Y)$, where $Y$ lifts $\Gamma_{\widehat\rho}(x)$. Write $Y=k\,e^{\mathrm{glob}}_{\boldsymbol\alpha}(x)$. Expanding $\gamma_{E,u,\boldsymbol\alpha}$ on $e^{\mathrm{glob}}_{\boldsymbol\alpha}(x)$ (kott5 p.90) gives the class of
$$\Big(N_{D/E}(k)\prod_{\zeta\in\mathrm{Gal}(D/E)}\alpha^{\mathrm{glob}}(\zeta,x)\beta(\zeta)_{\zeta u}\big/\alpha^{\mathrm{glob}}(x,\zeta)\,x(\beta(\zeta)_{\zeta u}),\ e^{\mathrm{glob}}_{\boldsymbol\alpha}(x)\Big),\qquad u=u(\widehat\rho).$$
Apply $\mathrm{loc}_{\eta_*\mathfrak a}$ (which multiplies by $\eta_{D/E}(\beta(x))^{-1}$ and replaces $e^{\mathrm{glob}}$ by $e^{\mathrm{loc}}$), invert, multiply on the right by $e^{\mathrm{loc}}_{\eta_*\boldsymbol\alpha}(x)=[(1,e^{\mathrm{loc}}_{\boldsymbol\alpha}(x))]$, and take the $w(\tau\rho)$-component. Then use [[g-element-properties]] (H), i.e. $(Y^{-1}e^{\mathrm{glob}}_{\boldsymbol\alpha}(x))_{u(\tau\widetilde\rho)}=(x^{-1}\beta(x))^{-1}_{u(\tau\widetilde\rho)}\,\bar g_{\mathfrak a^+,v,\widetilde\rho}(\tau)$. The result is $N_{D/E}\bar g_{\mathfrak a^+,v,\widetilde\rho}(\tau)$ times $x^{-1}$ applied to
$$\prod_{\zeta}\frac{\beta(x)_{\zeta u}\,\alpha^{\mathrm{glob}}(x,\zeta)\,x(\beta(\zeta)_{\zeta u})}{\beta(\zeta)_{\zeta u}\,\alpha^{\mathrm{glob}}(\zeta,x)\,\zeta(\beta(x)_{u})}.$$
kott5 p.91 rewrites this product using ${}^\beta\alpha^{\mathrm{loc}}=\alpha^{\mathrm{glob}}$ in the form $\beta(x\zeta)\alpha^{\mathrm{loc}}(x,\zeta)=\beta(x)\,x(\beta(\zeta))\,\alpha^{\mathrm{glob}}(x,\zeta)$ (and the same with $\zeta x$), and reindexes $\zeta\mapsto x\zeta x^{-1}$ ($\mathrm{Gal}(D/E)$ is normal). It becomes $\prod_\zeta\alpha^{\mathrm{loc}}$-terms at places above $v$, which lie in $D_v^\times$, times $x\big(\prod_\zeta\beta(\zeta)_{\zeta u}/\beta(\zeta)_{\zeta u(\tau\widetilde\rho)}\big)$. Applying $x^{-1}$ gives the first equality.
**Second equality.** By [[g-element-properties]] (1) with $\sigma=\zeta^{-1}$ (extended to $E^{\mathrm{ab}}D$), $\bar g_{\widetilde\rho\zeta^{-1}}=\zeta(\bar g_{\widetilde\rho})\,\beta(\zeta)_{w(\widetilde\rho\zeta^{-1})}/\beta(\zeta)_{w(\tau\widetilde\rho\zeta^{-1})}$, where now $w(\cdot)$ means the place of $D$. These places are $\zeta u(\widetilde\rho)$ and $\zeta u(\tau\widetilde\rho)$. Take the product over $\zeta$.

## Notes
Split out of [[b-element-properties]] on 2026-12-08 (after its referee GAP at 2a87933); used only for the $\eta_{D/E,*}$-invariance of $\bar b$ (kott5 Lemma 8.10(3), case $C=D$). kott5 Lemma 8.8(7) ($\mathfrak a^+\in\mathcal H(D/F)^+_C$) is omitted: it needs the level-$C$ map $\eta_{D/E,*}$ on $\mathcal H^+$, whose well-definedness is open in [[rigidified-eta-composition]].
The statement of 8.8(6) on p.88 writes $\rho$ both for the embedding of $E$ and for an extension to $D$ ($u(\rho)$); here $\widetilde\rho:D\hookrightarrow\overline F_v$ is explicit. On p.90 the last displayed product has $\bar g_{\boldsymbol\alpha^+,\ldots}$ for $\bar g_{\mathfrak a^+,\ldots}$.
The proof of (1) is a transcription; the cancellation on p.91 was not re-derived line by line. A finite-model check is the cheapest next step.
