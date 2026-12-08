+++
title = "Defining properties of the special elements b attached to rigidified classes"
lifecycle = "active"
deps = [
    "rigidified-h-plus-torsor",
    "cor-cocycle-twist",
    "cor-isomorphisms-tori",
]
conventions = [
    "bbar",
    "rho_mu",
    "pi_w",
]
sources = [
    "kott5#section-2-3-rigidification-and-special-elements",
    "kott5#section-2-3-functorialities-of-b-and-taniyama",
]
checks = []
+++

## Statement
For $\mathfrak a^+\in\mathcal H(E/F)^+_D$, $T/F$ a torus split by $E$, a place $v$, $\tau\in\mathrm{Aut}(\overline F_v/F)$ and $\mu\in X_*(T)(\overline F_v)$ there is a well-defined $\bar b_{\mathfrak a^+,v,\mu,\tau}\in T(\mathbb A_D)/T(D)T(D_v)\overline{T(F)T(F_\infty)_0}$, given for $\boldsymbol\alpha\in\mathfrak a$ and any $F$-linear $\rho:E\hookrightarrow\overline F_v$ by $\prod_{\eta\in\mathrm{Gal}(E/F)}\tilde\eta^{-1}({}^{\rho^{-1}}\mu)\big((\beta(\tilde\eta)_{w(\tau\rho)}/\beta(\tilde\eta)_{w(\rho)})\,g_{\mathfrak a^+,v,\rho}(\tau)\big)$, such that: (1) if $D=E$ some lift $b$ satisfies $\mathrm{loc}_{\mathfrak a}\mathrm{cor}^{\mathrm{glob}}_{\boldsymbol\alpha}(({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)}))={}^b\mathrm{cor}^{\mathrm{loc}}_{\boldsymbol\alpha}(\ldots)$; (2) $\bar b_{\mathfrak a^+,v,\mu,\tau_1\tau_2}=\bar b_{\mathfrak a^+,v,{}^{\tau_2}\mu,\tau_1}\bar b_{\mathfrak a^+,v,\mu,\tau_2}$; (3) $\bar b=1$ for continuous $\tau$; (4) if $\tau$ fixes $\rho(E)$ and $\rho\circ\mathrm{Art}_E(a_\rho)=\tau\circ\rho$ then $\bar b=\prod_{\eta\in\mathrm{Gal}(E/F)}\eta({}^{\rho^{-1}}\mu)(a_\rho)^{-1}$; (5) functoriality in $\mu$ ($\bar b_{\chi\circ\mu}=\chi(\bar b_\mu)$), invariance under $\inf_{C/D}$ and $\eta_{D/E,*}$; (6) ${}^\sigma\bar b=\bar b\prod_\rho({}^{\rho^{-1}}({}^\tau\mu/\mu))(\beta(\sigma)_{w(\rho)})$ for $\sigma\in\mathrm{Gal}(D/F)$.

## Proof
(kott5 §2.3 p.20-21; §8.4 p.93-97, Lemmas 8.10, 8.12.) Well-definedness (p.94-95): independent of the lift of $g_{\mathfrak a^+,v,\rho}(\tau)$ since $N_{E/F}(T(E)T(E_\infty)^0)\subset T(F)T(F_\infty)^0$; of $\boldsymbol\alpha\in\mathfrak a$ since we quotient by $T(D)T(D_v)$; of the lifts $\tilde\eta$ via Lemma 6.9 and Lemma 8.8(5); of $\rho$ via Lemma 8.8(1). (1) = Lemma 8.12(1), from [[cor-cocycle-twist]](3) since $g_{\mathfrak a^+,v,\rho}(\tau)\in\mathbb A_E^\times/E^\times\Delta_EE_v^\times$ contributes an element of $T(\mathbb A_F)/T(F)T(F_\infty)^0$. (2) = Lemma 8.12(4): split $w(\tau_1\tau_2\rho)/w(\rho)$ through $w(\tau_2\rho)$, use the cocycle rule for $g$ and reindex with $\rho\mapsto\tau_2\rho$, $\mu\mapsto{}^{\tau_2}\mu$. (3), (4) from the definition and Lemma 8.9. (5) Lemma 8.10(1)-(3). (6) Lemma 8.12(5): ${}^\sigma\beta(\tilde\eta)$-reindexing using $\beta(\tilde\eta\sigma)=\beta(\tilde\eta)\,{}^{\tilde\eta}\beta(\sigma)$ modulo the relevant subgroup.

## Notes
Paraphrase. Not independently verified: the auxiliary elements $g_{\mathfrak a^+,v,\rho}(\tau)$ (Lemmas 8.8, 8.9) and the well-definedness computations. The purely combinatorial reindexing steps in (2) and (6) are checked in the finite model `b_transport.py` (cocycle rule for the correction term; the 8.12(5) reindexing).
Errata: Lemma 8.12(2) (p.97) writes $\prod_{\eta\in\mathrm{Gal}(E/\mathbb Q)}$ where $\mathrm{Gal}(E/F)$ is meant (cf. p.20). In §2.3 (p.20) the target group is written with $\overline{T(F)T(F_\infty)_0}$ and the domain of $\tau$ as $\mathrm{Aut}(\overline F_v/F_v)$ (see [[rigidified-h-plus-torsor]] notes). In the property (4) the hypothesis is '$\rho:E^{\mathrm{ab}}\hookrightarrow\overline F_v$' on p.20 but '$\tilde\rho:D\hookrightarrow\overline F_v$' with $\tau|_{E^{ab}}$ in Lemma 8.12(2).
Intuition: $\bar b$ measures the failure of $\mathrm{loc}\circ\mathrm{cor}^{\mathrm{glob}}=\mathrm{cor}^{\mathrm{loc}}$ on cocycles for the specific 'Shimura-type' cocharacters $({}^{\rho^{-1}}\mu)\circ(\pi_{w(\rho)}/\pi_{w(\tau\rho)})$, normalized canonically using the rigidification; it encodes the action of $\mathrm{Aut}(\mathbb C)$ on CM points in [ST].
