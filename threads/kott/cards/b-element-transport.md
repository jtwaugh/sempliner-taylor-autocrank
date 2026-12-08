+++
title = "Transport rule for the special elements under change of rigidified class"
lifecycle = "active"
deps = [
    "b-element-properties",
    "rigidified-h-plus-torsor",
]
conventions = [
    "bbar",
    "rho_mu",
    "t2",
]
sources = [
    "kott5#section-2-3-functorialities-of-b-and-taniyama",
    "kott5#lemma-8-10-4-proof-and-corollary-8-11",
]
checks = [
    { id = "b_transport", kind = "falsification", runner = "py", path = "checks/b_transport.py" },
]
+++

## Statement
(1) For $\mathfrak a^+\in\mathcal H(E/F)^+_D$ and $t\in T_{2,E}(\mathbb A_D)$:
$$\bar b_{{}^t\mathfrak a^+,v,\mu,\tau}=\bar b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})(t)=\bar b_{\mathfrak a^+,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}(\mu/{}^\tau\mu))(t_{w(\rho)}),$$
$\rho$ running over $F$-linear $E\hookrightarrow\overline F_v$. (2) (Cor. 8.11) For $\mathfrak a^+_E\in\mathcal H(E/F)^+$, $\mathfrak a^+_D\in\mathcal H(D/F)^+$ there is $t\in T_{2,E}(\mathbb A_D)$ with ${}^t\inf_{D/E}\mathfrak a^+_E=\eta_{D/E,*}\mathfrak a^+_D$, and then
$$\bar b_{\mathfrak a^+_E,v,\mu,\tau}=\bar b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)}/t_{w(\rho)})=\bar b_{\mathfrak a^+_D,v,\mu,\tau}\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu))(t_{w(\rho)}).$$

## Proof
(kott5 Lemma 8.10(4) and Cor. 8.11, p.95-96; summary p.5-6, p.21.) (1) Replace $\beta$ by ${}^t\beta$, $\beta(\tilde\eta)\mapsto\beta(\tilde\eta)\,t/{}^{\tilde\eta}t$, and $g_{\mathfrak a^+,v,\rho}(\tau)\mapsto g\cdot t_{w(\rho)}/t_{w(\tau\rho)}$; the $t$-terms combine to $\prod_\eta\tilde\eta^{-1}({}^{\rho^{-1}}\mu)((\pi_{w(\rho)}/\pi_{w(\tau\rho)})({}^{\tilde\eta}t))$. Using $({}^{\eta}t)_w={}^\eta(t_{\eta^{-1}w})$ and $w(\rho\eta)=\eta^{-1}w(\rho)$ this is $\prod_\eta({}^{(\rho\eta)^{-1}}\mu)((\pi_{w(\rho\eta)}/\pi_{w(\tau\rho\eta)})(t))$, and $\rho\eta$ runs over all embeddings. The second form: reindex $\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\tau\rho)})$ by $\rho'=\tau\rho$, ${}^{\rho^{-1}}\mu={}^{\rho'^{-1}}({}^\tau\mu)$. (2) Existence of $t$: transitivity on $\mathcal H(E/F)^+_D$ ([[rigidified-h-plus-torsor]]). Then $\bar b_{\mathfrak a^+_D}=\bar b_{\eta_*\mathfrak a^+_D}=\bar b_{{}^t\inf\mathfrak a^+_E}=\bar b_{\inf\mathfrak a^+_E}\cdot c(t)=\bar b_{\mathfrak a^+_E}\cdot c(t)$ with $c(t)=\prod_\rho({}^{\rho^{-1}}\mu)(t_{w(\rho)}/t_{w(\tau\rho)})$ by [[b-element-properties]](5) and (1); invert.

## Notes
Independently checked in a finite model by `b_transport.py` (G = S3, D4, C4 with various decomposition groups; $X_*(T)=\mathbb Z[G]$, coefficients $\mathbb Z[G]$, exact integer arithmetic): every equality in the printed chain of 8.10(4) holds, the result is independent of the auxiliary $\rho$, both expressions in Cor. 8.11 equal $c(t)^{-1}$, the p.6 introduction's version ($\bar b_{\mathfrak a_D}=\bar b_{\mathfrak a_E}\prod(\rho^{-1}\mu)(t_{w(\rho)}/t_{w(\tau\rho)})$) agrees, the correction term satisfies the same cocycle rule as $\bar b$ (8.12(4)) and vanishes for continuous $\tau$ (consistent with 8.12(3)); a negative control with the wrong convention $w(\rho\eta)=\eta w(\rho)$ is detected.
So: NO sign error found in the $t$-transport formulas (I initially suspected one between p.6 and p.21; it disappears once one notices that p.21/Cor 8.11 express $\bar b_{\mathfrak a_E}$ in terms of $\bar b_{\mathfrak a_D}$ while p.6 does the reverse). Not checked: the input $g_{{}^t\mathfrak a^+,v,\rho}(\tau)=g_{\mathfrak a^+,v,\rho}(\tau)\,t_{w(\rho)}/t_{w(\tau\rho)}$ (from Lemma 8.8) used in the first line of the proof.
