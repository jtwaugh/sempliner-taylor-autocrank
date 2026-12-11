+++
title = "Transport rule for the special elements under change of rigidified class"
lifecycle = "active"
deps = [
    "b-element-properties",
    "rigidified-h-plus-torsor",
    "g-element-properties",
]
conventions = [
    "bbar",
    "rho_mu",
    "t2",
    "twist_beta",
]
sources = [
    "kott5#section-2-3-functorialities-of-b-and-taniyama",
    "kott5#lemma-8-10-4-proof-and-corollary-8-11",
    "kott5#section-8-3-8-4-auxiliary-elements-g-and",
]

[[checks]]
id = "b_transport"
kind = "falsification"
path = "checks/b_transport.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement
Notation and standing hypotheses as in [[b-element-properties]] and [[g-element-properties]]: $D\supset E\supset F$ finite Galois over the number field $F$, $v$ a place of $F$, $T/F$ a torus split by $E$, $\mu\in X_*(T)(\overline F_v)$, $\tau\in\mathrm{Aut}(\overline F_v/F)$, $\rho$ running over the $F$-linear embeddings $E\hookrightarrow\overline F_v$, and $\bar b_{\mathfrak a^+,v,\mu,\tau}\in Q_D(T)=T(\mathbb A_D)/T(D)T(D_v)\overline{T(F)T(F_\infty)^0}$ for $\mathfrak a^+\in\mathcal H(E/F)^+_D$.

(1) (Lemma 8.10(4).) For $\mathfrak a^+\in\mathcal H(E/F)^+_D$ and $t\in T_{2,E}(\mathbb A_D)$, in $Q_D(T)$:
$$\bar b_{{}^t\mathfrak a^+,v,\mu,\tau}=\bar b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})(t)=\bar b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}(\mu/{}^\tau\mu))(t_{w(\rho)}).$$

(2) (Cor. 8.11.) For $\mathfrak a^+_E\in\mathcal H(E/F)^+_E$ and $\mathfrak a^+_D\in\mathcal H(D/F)^+_D$ there is $t\in T_{2,E}(\mathbb A_D)$ with ${}^t\inf_{D/E}\mathfrak a^+_E=\eta_{D/E,*}\mathfrak a^+_D$ in $\mathcal H(E/F)^+_D$. For any such $t$ the following equality holds in $Q_D(T)$, where $\bar b_{\mathfrak a^+_E,v,\mu,\tau}\in Q_E(T)$ is replaced by its image under the natural map $Q_E(T)\to Q_D(T)$ (as in [[b-element-properties]] (5b)):
$$\bar b_{\mathfrak a^+_E,v,\mu,\tau}=\bar b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)}/t_{w(\rho)})=\bar b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu))(t_{w(\rho)}).$$

## Proof
(kott5 Lemma 8.10(4) and Cor. 8.11, p.95-96; summary p.5-6, p.21.) Write $\mathfrak a^+=(\mathfrak a,\{[\Gamma_{\widetilde\rho}]\})$, fix $\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathfrak a$ and an auxiliary $\rho$, and recall the defining formula of [[b-element-properties]] (1): $\bar b_{\mathfrak a^+,v,\mu,\tau}=\prod_{\eta\in\mathrm{Gal}(E/F)}\widetilde\eta^{-1}\big[({}^{\rho^{-1}}\mu)\big(X^\rho_{\boldsymbol\alpha}(\widetilde\eta)\,g\big)\big]$ with $X^\rho_{\boldsymbol\alpha}(\widetilde\eta)=\beta(\widetilde\eta)_{w(\tau\rho)}/\beta(\widetilde\eta)_{w(\rho)}$, $\widetilde\eta\in\mathrm{Gal}(D/F)$ any lift of $\eta$, and $g$ any lift to $\mathbb A_D^\times$ of $\bar g_{\mathfrak a^+,v,\rho}(\tau)$; the result is independent of all these choices ([[b-element-properties]] (1)).

**(1).** Both inputs change as follows when $\mathfrak a^+$ is replaced by ${}^t\mathfrak a^+$ (the action of [[rigidified-h-plus-torsor]], ${}^t\boldsymbol\alpha=(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},{}^t\beta)$):
- $\beta$ is replaced by ${}^t\beta$, i.e. $\beta(\widetilde\eta)\mapsto\beta(\widetilde\eta)\,t/{}^{\widetilde\eta}t$ (convention `twist_beta`), so $X^\rho(\widetilde\eta)\mapsto X^\rho(\widetilde\eta)\cdot(t/{}^{\widetilde\eta}t)_{w(\tau\rho)}\,({}^{\widetilde\eta}t/t)_{w(\rho)}$;
- $\bar g_{\mathfrak a^+,v,\rho}(\tau)\mapsto\bar g_{{}^t\mathfrak a^+,v,\rho}(\tau)=(t_{w(\rho)}/t_{w(\tau\rho)})\,\bar g_{\mathfrak a^+,v,\rho}(\tau)$, which is [[g-element-properties]] (2) (kott5 Lemma 8.8(2)) together with (4) there (dependence on $\rho=\widetilde\rho|_E$ only); so a lift $g$ may be replaced by $g\cdot t_{w(\rho)}/t_{w(\tau\rho)}$.

The $t$-dependent factors inside the $\eta$-th bracket multiply to $(t/{}^{\widetilde\eta}t)_{w(\tau\rho)}\,({}^{\widetilde\eta}t/t)_{w(\rho)}\,t_{w(\rho)}/t_{w(\tau\rho)}=({}^{\widetilde\eta}t)_{w(\rho)}/({}^{\widetilde\eta}t)_{w(\tau\rho)}=(\pi_{w(\rho)}/\pi_{w(\tau\rho)})({}^{\widetilde\eta}t)$. Since ${}^{\rho^{-1}}\mu$ is a homomorphism, $\bar b_{{}^t\mathfrak a^+}=\bar b_{\mathfrak a^+}\cdot c$ with $c=\prod_\eta\widetilde\eta^{-1}\big[({}^{\rho^{-1}}\mu)\big((\pi_{w(\rho)}/\pi_{w(\tau\rho)})({}^{\widetilde\eta}t)\big)\big]$. Now $({}^{\widetilde\eta}t)_w=\widetilde\eta(t_{\eta^{-1}w})$ (convention `t2`), $\widetilde\eta^{-1}[\lambda(\widetilde\eta x)]=(\eta^{-1}\lambda)(x)$ for $\lambda\in X_*(T)(E)$, $\eta^{-1}({}^{\rho^{-1}}\mu)={}^{(\rho\eta)^{-1}}\mu$ and $w(\rho\eta)=\eta^{-1}w(\rho)$, $w(\tau\rho\eta)=\eta^{-1}w(\tau\rho)$ (convention `rho_mu`). Hence the $\eta$-th factor is $({}^{(\rho\eta)^{-1}}\mu)(t_{w(\rho\eta)}/t_{w(\tau\rho\eta)})$, independent of the lift $\widetilde\eta$, and as $E/F$ is Galois $\rho\eta$ runs over all $F$-linear embeddings $E\hookrightarrow\overline F_v$ exactly once: $c=\prod_{\rho'}({}^{\rho'^{-1}}\mu)(t_{w(\rho')}/t_{w(\tau\rho')})$, the first form. Second form: in $\prod_{\rho'}({}^{\rho'^{-1}}\mu)(t_{w(\tau\rho')})$ substitute $\rho''=\tau\rho'$ (again $F$-linear, since $\tau$ fixes $F$; a bijection on embeddings); as $\rho'^{-1}=\rho''^{-1}\circ\tau$ on $\rho'(E)$, ${}^{\rho'^{-1}}\mu={}^{\rho''^{-1}}({}^\tau\mu)$, so the product equals $\prod_{\rho''}({}^{\rho''^{-1}}({}^\tau\mu))(t_{w(\rho'')})$ and $c=\prod_\rho({}^{\rho^{-1}}(\mu/{}^\tau\mu))(t_{w(\rho)})$ since ${}^{\rho^{-1}}$ is a homomorphism on $X_*(T)$.

**(2).** $\inf_{D/E}\mathfrak a^+_E$ and $\eta_{D/E,*}\mathfrak a^+_D$ both lie in $\mathcal H(E/F)^+_D$ ([[rigidified-h-plus-torsor]] (4)), on which $T_{2,E}(\mathbb A_D)$ acts transitively ([[rigidified-h-plus-torsor]] (2)); this gives $t$. Then, in $Q_D(T)$,
$$\bar b_{\mathfrak a^+_D}\overset{(5c)}{=}\bar b_{\eta_{D/E,*}\mathfrak a^+_D}=\bar b_{{}^t\inf_{D/E}\mathfrak a^+_E}\overset{(1)}{=}\bar b_{\inf_{D/E}\mathfrak a^+_E}\cdot c(t)\overset{(5b)}{=}\bar b_{\mathfrak a^+_E}\cdot c(t),$$
with $c(t)=\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\rho)}/t_{w(\tau\rho)})$, using [[b-element-properties]] (5c) (with $C=D$) and (5b) (the last equality is where $\bar b_{\mathfrak a^+_E}$ is read in $Q_D(T)$ through $Q_E(T)\to Q_D(T)$). Inverting $c(t)$ gives the first displayed form of (2), and the second form is $c(t)^{-1}=\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu))(t_{w(\rho)})$ by the second form of (1).

## Notes
Independently checked in a finite model by `b_transport.py` (G = S3, D4, C4 with various decomposition groups; $X_*(T)=\mathbb Z[G]$, coefficients $\mathbb Z[G]$, exact integer arithmetic): every equality in the printed chain of 8.10(4) holds, the result is independent of the auxiliary $\rho$, both expressions in Cor. 8.11 equal $c(t)^{-1}$, the p.6 introduction's version ($\bar b_{\mathfrak a_D}=\bar b_{\mathfrak a_E}\prod(\rho^{-1}\mu)(t_{w(\rho)}/t_{w(\tau\rho)})$) agrees, the correction term satisfies the same cocycle rule as $\bar b$ (8.12(4)) and vanishes for continuous $\tau$ (consistent with 8.12(3)); a negative control with the wrong convention $w(\rho\eta)=\eta w(\rho)$ is detected.
So: NO sign error found in the $t$-transport formulas (I initially suspected one between p.6 and p.21; it disappears once one notices that p.21/Cor 8.11 express $\bar b_{\mathfrak a_E}$ in terms of $\bar b_{\mathfrak a_D}$ while p.6 does the reverse). The input $\bar g_{{}^t\mathfrak a^+,v,\rho}(\tau)=(t_{w(\rho)}/t_{w(\tau\rho)})\,\bar g_{\mathfrak a^+,v,\rho}(\tau)$ (Lemma 8.8(2)) is now imported from [[g-element-properties]] (2),(4) rather than asserted (2026-12-10 blind-referee GAP fix; the referee's finite model confirmed that inverting this factor breaks the identity, so the sign is load-bearing). Statement (2) now says explicitly that the equality is one of images in $Q_D(T)$.
