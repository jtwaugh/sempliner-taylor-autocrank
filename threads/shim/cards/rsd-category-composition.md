+++
title = "Morphisms of rational Shimura data compose via a twisted product"
lifecycle = "active"
deps = []
conventions = [
    "rsd",
    "rsd_morphism",
    "twisted_product",
]
sources = [
    "shim2#section-4-1-rational-shimura-data-rsd-e-a-l-and",
    "shim2#introduction-functoriality-of-rational-shimura",
]

[[checks]]
id = "rsd_composition"
kind = "falsification"
path = "checks/rsd_composition_toy.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

Objects of $\mathrm{RSD}(E,\mathfrak a;L)$: $(G,\psi,C,U)$ with $\psi\in Z^1(\mathcal E^{\mathrm{loc}},G(\mathbb A_E))$ (adelic cocycle), $C$ a conjugacy class of minuscule cocharacters over $L$, with $\bar\kappa(\psi)=\lambda(C)$ and $\mathrm{res}_{\mathbb C/\mathbb R}\psi$ compactifying for $C$. A morphism $(\varphi,g,f):(G_1,\psi_1,C_1,U_1)\to(G_2,\psi_2,C_2,U_2)$ has $\varphi$ a global cocycle of $G_2$, $g\in G_2(\mathbb A_E)$, $f:G_1\to{}_\varphi G_2$ with $f\circ\psi_1=({}^{g^{-1}}\psi_2)\cdot\mathrm{loc}\,\varphi^{-1}$, $f(C_1)=C_2$, $f(U_1)\subset g^{-1}U_2g$. Then $\mathrm{conj}_g\circ f$ maps ${}_{\psi_1}G_1(\mathbb A)$ to ${}_{\psi_2}G_2(\mathbb A)$, and
$$(\varphi_2,g_2,f_2)\circ(\varphi_1,g_1,f_1)=(f_2(\varphi_1)\varphi_2,\ g_2f_2(g_1),\ f_2\circ f_1)$$
is a morphism; composition is associative with unit $(1,1,\mathrm{id})$, so $\mathrm{RSD}$ is a category.

## Proof

(Paper p.51; intro p.8.) Apply $f_2$ to the condition for $m_1$: $f_2f_1\psi_1=f_2({}^{g_1^{-1}}\psi_2)\,f_2(\mathrm{loc}\varphi_1)^{-1}$, and $f_2\psi_2=({}^{g_2^{-1}}\psi_3)\mathrm{loc}\varphi_2^{-1}$. Since $f_2$ is equivariant into ${}_{\varphi_2}G_3$, $f_2({}^{g_1^{-1}}\psi_2)={}^{f_2(g_1)^{-1}}(f_2\psi_2)$ for the $\varphi_2$-twisted action; combining, $f_2f_1\psi_1={}^{(g_2f_2(g_1))^{-1}}\psi_3\cdot\mathrm{loc}(f_2(\varphi_1)\varphi_2)^{-1}$, where $f_2(\varphi_1)\varphi_2$ is a cocycle of $G_3$ by the twisted-product rule. Associativity: $f_3(f_2(\varphi_1)\varphi_2)\varphi_3=(f_3f_2)(\varphi_1)\cdot f_3(\varphi_2)\varphi_3$ and similarly for $g$.

## Notes

Check `rsd_composition` (finite toy, $f=\mathrm{Ad}\,k$) verifies the morphism condition for generated morphisms, that $\mathrm{conj}_g\circ f$ preserves twisted adelic points, closure of composition, associativity and unit, and functoriality/equivariance of the Label map (shared with `label-transitivity`). Negative controls rejected: $g$-factors in the other order (39/40 trials), $\varphi$-factors reversed (7/40, failing only when the twisted elements do not commute), and the intro's literal formula (33/40).
Errata (p.8, intro): the composition law is printed "$\mathrm{Sh}(\varphi_1,g_1,f_1)\circ\mathrm{Sh}(\varphi_1,g_2,f_2)=\mathrm{Sh}(f_1(\varphi_2)\varphi_1,g_1f_1(g_2),f_1\circ f_2)$"; the second $\varphi_1$ should be $\varphi_2$ (p.51 is correct). Sign of the morphism condition is the same on p.8 and p.51.
Errata (p.60): "$\mathrm{Sh}(1,f_2)\circ\mathrm{Sh}(1,f_1)=\mathrm{Sh}(1,f_1f_2)$" should be $f_2f_1$, and "$(g_2f(g_1))^{-1}$" should be $(g_2f_2(g_1))^{-1}$.
