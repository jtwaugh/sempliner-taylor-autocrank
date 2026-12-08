+++
title = "Conjugation data form a groupoid acted on simply transitively up to the twisted rational points"
lifecycle = "active"
deps = [
    "phi-gytau-class",
    "twisted-shimura-datum",
]
conventions = [
    "conj_data",
    "twisted_product",
]
sources = ["shim2#section-2-5-the-classes-phi-g-y-tau-and"]

[[checks]]
id = "thm35_toy"
kind = "falsification"
path = "checks/thm35_toy_cocycle_relation.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

For $(G,Y)$ and $\tau$, let $\mathrm{Conj}_{E,\mathfrak a}(G,Y)_\tau$ be the set of pairs $(\varphi,b)$ with $\varphi\in Z^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q)_{\mathfrak a},G(E))$ a cocycle in $\varphi_{G,Y,\tau}$ and $b\in G(\mathbb A^\infty_E)$ with $\mathrm{res}^\infty\mathrm{loc}\,\varphi={}^b1$. Then (1) $G(E)\times G(\mathbb A^\infty)$ acts transitively by $(\gamma,h)(\varphi,b)=({}^\gamma\varphi,\gamma b h^{-1})$, with stabilizer of $(\varphi,b)$ equal to the image of ${}_\varphi G(\mathbb Q)\ni\delta\mapsto(\delta,b^{-1}\delta b)$; (2) if $(\varphi_1,b_1)\in\mathrm{Conj}({}_{\varphi_2}G,{}^{\tau_2,\varphi_2}Y)_{\tau_1}$ and $(\varphi_2,b_2)\in\mathrm{Conj}(G,Y)_{\tau_2}$ then $(\tau_1\tau_2,\varphi_1\varphi_2,b_1b_2)\in\mathrm{Conj}(G,Y)$ (twisted product $(\varphi_1\varphi_2)(\sigma)=\varphi_1(\sigma)\varphi_2(\sigma)$), and ${}_{\varphi_1\varphi_2}G={}_{\varphi_1}({}_{\varphi_2}G)$; this composition is associative.

## Proof

(Paper p.25-26; twisted products p.18-19.) (2): $\varphi_1$ is a cocycle for the $\varphi_2$-twisted action $\sigma*g=\varphi_2(\sigma)\sigma(g)\varphi_2(\sigma)^{-1}$, so $\varphi_1\varphi_2(\sigma\sigma')=\varphi_1(\sigma)\,\varphi_2(\sigma)\sigma(\varphi_1(\sigma'))\varphi_2(\sigma)^{-1}\varphi_2(\sigma)\sigma(\varphi_2(\sigma'))$ is a cocycle; locally $\varphi_1\varphi_2={}^{b_1}1\cdot{}^{b_2}1$ in the twisted sense equals ${}^{b_1b_2}1$. The class is $\varphi_{G,Y,\tau_1\tau_2}$ by uniqueness in `phi-gytau-class` and additivity of $\kappa$ (this is the COC identity there). (1): two pairs over the same class differ by $\gamma$ globally; then $b'^{-1}\gamma b$ fixes ${}^{\cdot}1$ under the twisted local action, i.e. lies in $G(\mathbb A^\infty)$. Stabilizer: ${}^\gamma\varphi=\varphi$ iff $\gamma\in{}_\varphi G(\mathbb Q)$, and then $h=b^{-1}\gamma b$.

## Notes

Check `thm35_toy` (finite shadow with $\Gamma=\mathbb Z/2$, $G(E)=\mathrm{GL}_2(\mathbb F_3)$ with transpose-inverse, one inert place and one split pair) verifies closure, ${}_{\varphi_1\varphi_2}G={}_{\varphi_1}({}_{\varphi_2}G)$ as $\Gamma$-groups, transitivity (orbit count $2304=|G(E)||G(\mathbb A)|/|\mathrm{Stab}|$) and the stabilizer formula. Negative control: $(\varphi_2\varphi_1,b_2b_1)$ fails.
Index conventions: p.26 writes the composite as $(\tau_2\tau_1,\varphi_2\varphi_1,b_2b_1)$ with the $1$-data applied first; Thm 3.5(4) p.45 uses $(\tau_1\tau_2,\varphi_1\varphi_2,b_1b_2)$ with the $2$-data applied first. Both are internally consistent; this card uses the Thm 3.5 convention.
