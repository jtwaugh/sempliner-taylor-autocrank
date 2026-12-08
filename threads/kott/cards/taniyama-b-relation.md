+++
title = "The special elements recover Langlands' Taniyama cocycle"
lifecycle = "active"
deps = [
    "b-element-transport",
    "b-element-properties",
    "serre-torus-structure",
]
conventions = [
    "serre",
    "bbar",
]
sources = ["kott5#section-2-3-functorialities-of-b-and-taniyama"]
checks = []
+++

## Statement
Let $E/\mathbb Q$ be finite Galois (inside $\mathbb C$ via any embedding), $\widetilde S_{E,\mathbb C}$ Langlands' Taniyama group (an extension of $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$ by $S_{E,\mathbb C}$ with canonical section $\mathrm{sp}$ over $\mathbb A^\infty$), and $\mathfrak a^+\in\mathcal H(E/\mathbb Q)^+$. If $\alpha\in\widetilde S_{E,\mathbb C}(E)$ and $\tau\in\mathrm{Aut}(\mathbb C/\mathbb Q)$ have the same image in $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$, then $\alpha^{-1}\mathrm{sp}(\tau)\in S_{E,\mathbb C}(E)S_{E,\mathbb C}(\mathbb A^\infty)\subset S_{E,\mathbb C}(\mathbb A_E^\infty)$ lifts $\bar b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\tau}\in S_{E,\mathbb C}(\mathbb A^\infty_E)/S_{E,\mathbb C}(E)$ (equivalently, Lemma 9.3: $\bar b_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\tau}$ equals the image of $b_{E,\mathrm{Tan},\alpha}$).

## Proof
(kott5 §2.3 p.21-22; §9.3 Lemma 9.3 p.104, using §8.5 p.98 and §9.2.) Step 1: the class is independent of $\mathfrak a^+$: replacing $\mathfrak a^+$ by ${}^t\mathfrak a^+$ multiplies $\bar b$ by $\prod_\rho({}^{\rho^{-1}}(\mu^{\mathrm{can}}/{}^\tau\mu^{\mathrm{can}}))(t_{w(\rho)})$ ([[b-element-transport]]), which by Corollary 9.1 / Lemma 8.12 lies in $S_{E,\mathbb C}(\mathbb Q)S_{E,\mathbb C}(\mathbb R)$-closure that is killed in the quotient (using $\overline{S_{E,\mathbb C}(\mathbb Q)S_{E,\mathbb C}(\mathbb R)}=S_{E,\mathbb C}(\mathbb Q)S_{E,\mathbb C}(\mathbb R)$, discreteness of $S_{E,\mathbb C}(\mathbb Q)$ in $S_{E,\mathbb C}(\mathbb A^\infty)$ — [[serre-torus-structure]] context). Step 2: for the base point $\mathfrak a^+_0$ of §8.5 (built from $\alpha_0\in\mathcal Z(E/\mathbb Q)$ and Galois rigidification $\Gamma_{0,\rho_0}$ with $\Gamma_{0,\rho_0}\circ\theta_{\rho_0}=\iota^{\alpha_0}_{w(\infty)}\circ\tilde\Theta_0$), one may take $\Gamma_{0,\rho_0}(w_\eta)=e^{\mathrm{glob}}_{\alpha_0}(\eta^{\rho_0})$, and the explicit formula at the end of §8.5, $\bar b_{\mathfrak a_0^+,\infty,\mu,\tau}=\prod_\eta\eta({}^{\rho_0^{-1}}\mu)(\tilde\Gamma_{0,\rho_0}(\tau^{\rho_0})^{-1}e^{\mathrm{glob}}_{\alpha_0}(\eta(\tau^{\rho_0})^{-1})^{-1}e^{\mathrm{glob}}_{\alpha_0}(\eta))$, coincides with Langlands' cocycle formula (item (2) of §9.2) for $\alpha^{-1}\mathrm{sp}(\tau)$.

## Notes
Faithful paraphrase only — the deepest and least checked card. I did not re-derive the 6-line computation at the end of §8.5 (p.98) nor compare it symbol by symbol with §9.2(2); both depend on many conventions (Artin map normalised geometrically, p.23; $\tau^{\rho}$ defined by $\rho\circ\tau^\rho=\tau\rho$; Weil-group cocycle conventions of §3.4). The §9 results are 'not required for the statements of the main theorems in [ST]' (p.99); they compare with Langlands/Milne.
Note the §2.3 statement quantifies over '$\mathfrak a\in\mathcal H(E/\mathbb Q)$' but uses $\mathfrak a^+$: it should read $\mathfrak a^+\in\mathcal H(E/\mathbb Q)^+$ (p.22, PNG verified). Lemma 9.3's proof cites 'corollary 9.1' — there is a Lemma 9.1 but no Corollary 9.1 in the numbering I saw (Corollaries are 9.5, 9.6); probably Lemma 9.1 is meant.
A possible future check: implement $b_{E,\mathrm{Tan},\alpha}$ for $E$ imaginary quadratic, where $S_E=R_{E/\mathbb Q}\mathbb G_m$ and the Taniyama group is the Weil-group-type extension of $\mathrm{Gal}(E^{ab}/\mathbb Q)$, and test the $\mathfrak a^+$-independence numerically with ideles of small conductor.
