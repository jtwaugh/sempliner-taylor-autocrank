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
    "shim2#section-2-3-twisted-product-psi-phi-preserves",
]

[[checks]]
id = "rsd_composition"
kind = "falsification"
path = "checks/rsd_composition_toy.py"
runner = "py"
fresh_checker = false
description = ""

[[checks]]
id = "rsd_composition_twisted"
kind = "falsification"
path = "checks/rsd_composition_twisted.py"
runner = "py"
fresh_checker = false
description = "Non-trivial inner-form twists, non-surjective f2: cocycle/equivariance/morphism condition/conj_g f/associativity for the composite."
+++

## Statement

Objects of $\mathrm{RSD}(E,\mathfrak a;L)$: $(G,\psi,C,U)$ with $\psi\in Z^1(\mathcal E^{\mathrm{loc}},G(\mathbb A_E))$ (adelic cocycle), $C$ a conjugacy class of minuscule cocharacters over $L$, with $\bar\kappa(\psi)=\lambda(C)$ and $\mathrm{res}_{\mathbb C/\mathbb R}\psi$ compactifying for $C$. A morphism $(\varphi,g,f):(G_1,\psi_1,C_1,U_1)\to(G_2,\psi_2,C_2,U_2)$ has $\varphi$ a global cocycle of $G_2$, $g\in G_2(\mathbb A_E)$, $f:G_1\to{}_\varphi G_2$ with $f\circ\psi_1=({}^{g^{-1}}\psi_2)\cdot\mathrm{loc}\,\varphi^{-1}$, $f(C_1)=C_2$, $f(U_1)\subset g^{-1}U_2g$. Then $\mathrm{conj}_g\circ f$ maps ${}_{\psi_1}G_1(\mathbb A)$ to ${}_{\psi_2}G_2(\mathbb A)$, and
$$(\varphi_2,g_2,f_2)\circ(\varphi_1,g_1,f_1)=(f_2(\varphi_1)\varphi_2,\ g_2f_2(g_1),\ f_2\circ f_1)$$
is a morphism; composition is associative with unit $(1,1,\mathrm{id})$, so $\mathrm{RSD}$ is a category.

## Proof

(Paper p.51; intro p.8; twisted products p.18-19; functoriality in $G$ p.3.) Let $m_i=(\varphi_i,g_i,f_i):(G_i,\psi_i,C_i,U_i)\to(G_{i+1},\psi_{i+1},C_{i+1},U_{i+1})$, $i=1,2$. Conventions: $\sigma$ ranges over the (local or global) gerb acting on points through $\mathrm{Gal}(E/\mathbb Q)$; ${}_\varphi G$ has the same underlying group as $G$ with action $\sigma*h=\mathrm{ad}\,\varphi(\sigma)(\sigma h)$; ${}^h\chi(\sigma)=h\chi(\sigma)\sigma(h)^{-1}$. "$f:G_1\to{}_\varphi G_2$ over $\mathbb Q$" means $f$ is a homomorphism with $f(\sigma h)=\sigma*f(h)=\varphi(\sigma)\,\sigma(f(h))\,\varphi(\sigma)^{-1}$; this holds for $E$-points and, by base change, for $\mathbb A_E$-points (with $\varphi$ replaced by $\mathrm{loc}\,\varphi$), which is how $f$ acts on adelic points below.

**Step 1: $f_2(\varphi_1)\varphi_2$ is a global cocycle of $G_3$.** Since $f_2$ is a homomorphism satisfying $f_2(\sigma h)=\sigma*f_2(h)$ for the $\varphi_2$-twisted action, $f_2(\varphi_1(\sigma\tau))=f_2(\varphi_1(\sigma)\,\sigma\varphi_1(\tau))=f_2(\varphi_1(\sigma))\cdot\sigma*f_2(\varphi_1(\tau))$, i.e. $f_2(\varphi_1)$ is a cocycle of ${}_{\varphi_2}G_3$. By the twisted-product rule (p.19; excerpt `shim2#section-2-3-twisted-product-psi-phi-preserves`), $f_2(\varphi_1)\varphi_2$ is a cocycle of $G_3$: directly, $(f_2(\varphi_1)\varphi_2)(\sigma\tau)=f_2\varphi_1(\sigma)\cdot\varphi_2(\sigma)\,\sigma(f_2\varphi_1(\tau))\,\varphi_2(\sigma)^{-1}\cdot\varphi_2(\sigma)\,\sigma(\varphi_2(\tau))=(f_2(\varphi_1)\varphi_2)(\sigma)\cdot\sigma\big((f_2(\varphi_1)\varphi_2)(\tau)\big)$. If one also imposes the source's conditions $\varphi_i\in Z^1_{\rm alg}(\mathcal E_3,G_{i+1}(E))_{\rm basic}$ (the Statement does not require them, but the source does): $f_2:G_2\to{}_{\varphi_2}G_3$ is a $\mathbb Q$-homomorphism, and the sets $Z^1_{\rm alg}(\cdot)_{\rm basic}$ are functorial in the group for such homomorphisms (p.3 (1); no assumption that $f_2$ maps $Z(G_2)$ into $Z(G_3)$ is made or needed), so $f_2(\varphi_1)\in Z^1_{\rm alg}(\mathcal E_3,({}_{\varphi_2}G_3)(E))_{\rm basic}$, and by p.19 $\psi\phi\in Z^1_{\rm alg}(\ldots,G(A_E))_{\rm basic}$ for $\psi\in Z^1_{\rm alg}(\ldots,({}_\phi G)(A_E))_{\rm basic}$, applied with $\psi=f_2(\varphi_1)$, $\phi=\varphi_2$ (and $\mathbb Q$-version in the same way), so $f_2(\varphi_1)\varphi_2\in Z^1_{\rm alg}(\mathcal E_3,G_3(E))_{\rm basic}$. This step rests on the source's functoriality assertion on p.3 and p.19 for arbitrary $\mathbb Q$-homomorphisms; I take it as stated by the paper, not reproved.

**Step 2: $f_2\circ f_1$ is defined over $\mathbb Q$ into the right inner form.** For cocycles $\chi$ of $\,{}_{\varphi_2}G_3$, the iterated twist ${}_{\chi}({}_{\varphi_2}G_3)$ has action $\sigma\bullet h=\mathrm{ad}\,\chi(\sigma)\,\mathrm{ad}\,\varphi_2(\sigma)(\sigma h)=\mathrm{ad}(\chi\varphi_2)(\sigma)(\sigma h)$, so literally ${}_\chi({}_{\varphi_2}G_3)={}_{\chi\varphi_2}G_3$ (same group, same action; this is the identification $\iota_{\psi\phi}\iota_\phi^{-1}\iota_\psi^{-1}$ of p.19 being the identity on the underlying group). Take $\chi=f_2(\varphi_1)$. For $h\in G_2$: $f_2(\sigma*_{\varphi_1}h)=f_2(\varphi_1(\sigma))\,f_2(\sigma h)\,f_2(\varphi_1(\sigma))^{-1}=f_2(\varphi_1(\sigma))\,(\sigma*f_2(h))\,f_2(\varphi_1(\sigma))^{-1}=\sigma\bullet f_2(h)$. Hence $f_2:{}_{\varphi_1}G_2\to{}_{f_2(\varphi_1)\varphi_2}G_3$ is equivariant, and with $f_1(\sigma h)=\sigma*_{\varphi_1}f_1(h)$ we get $f_2f_1(\sigma h)=\sigma\bullet f_2f_1(h)$: $f_2\circ f_1:G_1\to{}_{f_2(\varphi_1)\varphi_2}G_3$ is a homomorphism defined over $\mathbb Q$.

**Step 3: the cocycle condition.** Using, in this order, the condition for $m_1$, the fact that $f_2$ is a homomorphism, the $\varphi_2$-equivariance $f_2(\sigma g_1)=\mathrm{loc}\varphi_2(\sigma)\,\sigma(f_2g_1)\,\mathrm{loc}\varphi_2(\sigma)^{-1}$ and the condition for $m_2$, $f_2\psi_2(\sigma)=g_2^{-1}\psi_3(\sigma)\sigma(g_2)\,\mathrm{loc}\varphi_2(\sigma)^{-1}$:
$$f_2f_1\psi_1(\sigma)=f_2\big(g_1^{-1}\psi_2(\sigma)\sigma(g_1)\,\mathrm{loc}\varphi_1(\sigma)^{-1}\big)=f_2(g_1)^{-1}\,\big[g_2^{-1}\psi_3(\sigma)\sigma(g_2)\varphi_2^{-1}\big]\,\big[\varphi_2\,\sigma(f_2g_1)\,\varphi_2^{-1}\big]\,f_2(\varphi_1(\sigma))^{-1}$$
(all $\varphi$'s evaluated at $\sigma$ and localized), and the $\varphi_2^{-1}\varphi_2$ cancel, giving $(g_2f_2g_1)^{-1}\psi_3(\sigma)\,\sigma(g_2f_2g_1)\,\varphi_2(\sigma)^{-1}f_2(\varphi_1(\sigma))^{-1}={}^{(g_2f_2(g_1))^{-1}}\psi_3(\sigma)\cdot\mathrm{loc}\big(f_2(\varphi_1)\varphi_2\big)(\sigma)^{-1}$, as $\mathrm{loc}$ commutes with $f_2$ and products. This is the required condition for $(f_2(\varphi_1)\varphi_2,\,g_2f_2(g_1),\,f_2f_1)$.

**Step 4: $\mathrm{conj}_g\circ f$ maps ${}_{\psi_1}G_1(\mathbb A)$ into ${}_{\psi_2}G_2(\mathbb A)$ (Statement's parenthetical, for any morphism).** ${}_\psi G(\mathbb A)$ is the set of $h\in G(\mathbb A_E)$ with $h=\psi(\sigma)\sigma(h)\psi(\sigma)^{-1}$ for all $\sigma$ (Galois descent for $\mathbb A\otimes E$). Let $h\in{}_{\psi_1}G_1(\mathbb A)$, $y=f(h)$, $\chi={}^{g^{-1}}\psi_2$, so $f\psi_1=\chi\,\mathrm{loc}\varphi^{-1}$. Then $y=f(\psi_1(\sigma))f(\sigma h)f(\psi_1(\sigma))^{-1}=\chi\varphi^{-1}\cdot\varphi\,\sigma(y)\varphi^{-1}\cdot\varphi\chi^{-1}=\chi(\sigma)\sigma(y)\chi(\sigma)^{-1}$. With $\chi(\sigma)=g^{-1}\psi_2(\sigma)\sigma(g)$ this gives $gyg^{-1}=\psi_2(\sigma)\,\sigma(gyg^{-1})\,\psi_2(\sigma)^{-1}$, i.e. $gf(h)g^{-1}\in{}_{\psi_2}G_2(\mathbb A)$. (The identity ${}^h_{\rm tw}(\chi\phi^{-1})=({}^h\chi)\phi^{-1}$ used silently in the short version of this argument is not needed: Step 3 does the bookkeeping explicitly.)

**Step 5: the $C$- and $U$-conditions.** *$C$:* $f_i$ are homomorphisms of the underlying $\overline{\mathbb Q}$-groups, so $f_i\circ\mu$ is a cocharacter of $G_{i+1}$ for $\mu\in C_i$, and the $G_{i+1}(\overline{\mathbb Q})$-conjugacy classes of ${}_\varphi G_{i+1}$ and $G_{i+1}$ coincide (same group over $\overline{\mathbb Q}$, only the Galois action changes by $\mathrm{ad}\,\varphi(\sigma)$, which preserves classes), so "$f_i(C_i)$" is unambiguous. If $f(C)$ means the set $\{f\circ\mu:\mu\in C\}$, then $(f_2f_1)(C_1)=f_2(f_1(C_1))=f_2(C_2)=C_3$ (equality version of the Statement), and likewise with $\subset$ (the source's version): $f_2f_1(C_1)\subset f_2(C_2)\subset C_3$. If it means the $G_{i+1}$-class generated by $f\circ\mu$, take $\mu\in C_1$; $f_1\mu=\mathrm{ad}(h)\mu_2$ with $\mu_2\in C_2$, $h\in G_2(\overline{\mathbb Q})$, so $f_2f_1\mu=\mathrm{ad}(f_2h)(f_2\mu_2)$ lies in the class of $f_2\mu_2\in C_3$. *$U$:* $f_1(U_1)\subset g_1^{-1}U_2g_1$ and $f_2(U_2)\subset g_2^{-1}U_3g_2$ give $f_2f_1(U_1)\subset f_2(g_1)^{-1}f_2(U_2)f_2(g_1)\subset f_2(g_1)^{-1}g_2^{-1}U_3g_2f_2(g_1)=(g_2f_2(g_1))^{-1}U_3(g_2f_2(g_1))$ (finite-adele components; $f_2$ is a homomorphism). Conditions on the objects ($\bar\kappa(\psi)=\lambda(C)$, minuscule, compactness) concern only the objects $(G_i,\psi_i,C_i,U_i)$ and are not touched by morphisms; they are used nowhere here, which is intended. With Steps 1-5, $m_2\circ m_1$ is a morphism $(G_1,\psi_1,C_1,U_1)\to(G_3,\psi_3,C_3,U_3)$.

**Step 6: unit and associativity.** The identity $(1,1,\mathrm{id}):(G,\psi,C,U)\to(G,\psi,C,U)$ is a morphism: $1$ is a cocycle (also basic/alg, the neutral element) with ${}_1G=G$; $g=1$; $\mathrm{id}:G\to{}_1G$ is defined over $\mathbb Q$; $\mathrm{id}\circ\psi=({}^{1}\psi)\,\mathrm{loc}(1)^{-1}=\psi$; $\mathrm{id}(C)=C$; $\mathrm{id}(U)=U\subset 1^{-1}U1$. Two-sided unit: $(\varphi,g,f)\circ(1,1,\mathrm{id})=(f(1)\varphi,\,g f(1),\,f)=(\varphi,g,f)$ and $(1,1,\mathrm{id})\circ(\varphi,g,f)=(\mathrm{id}(\varphi)\cdot1,\,1\cdot\mathrm{id}(g),\,f)=(\varphi,g,f)$. Associativity for $m_3=(\varphi_3,g_3,f_3)$: $\varphi$-part $m_3\circ(m_2\circ m_1)$: $f_3(f_2(\varphi_1)\varphi_2)\varphi_3=f_3f_2(\varphi_1)\cdot f_3(\varphi_2)\varphi_3$ ($f_3$ is a homomorphism), which is the $\varphi$-part of $(m_3\circ m_2)\circ m_1=((f_3(\varphi_2)\varphi_3),g_3f_3(g_2),f_3f_2)\circ m_1$; $g$-part: $g_3f_3(g_2f_2(g_1))=g_3f_3(g_2)\,(f_3f_2)(g_1)$; $f$-part: $(f_3f_2)f_1=f_3(f_2f_1)$. So $\mathrm{RSD}(E,\mathfrak a;L)$ is a category. $\square$

## Notes

Check `rsd_composition` (finite toy, $f=\mathrm{Ad}\,k$) verifies the morphism condition for generated morphisms, that $\mathrm{conj}_g\circ f$ preserves twisted adelic points, closure of composition, associativity and unit, and functoriality/equivariance of the Label map (shared with `label-transitivity`). Negative controls rejected: $g$-factors in the other order (39/40 trials), $\varphi$-factors reversed (7/40, failing only when the twisted elements do not commute), and the intro's literal formula (33/40).
Errata (p.8, intro): the composition law is printed "$\mathrm{Sh}(\varphi_1,g_1,f_1)\circ\mathrm{Sh}(\varphi_1,g_2,f_2)=\mathrm{Sh}(f_1(\varphi_2)\varphi_1,g_1f_1(g_2),f_1\circ f_2)$"; the second $\varphi_1$ should be $\varphi_2$ (p.51 is correct). Sign of the morphism condition is the same on p.8 and p.51.
Errata (p.60): "$\mathrm{Sh}(1,f_2)\circ\mathrm{Sh}(1,f_1)=\mathrm{Sh}(1,f_1f_2)$" should be $f_2f_1$, and "$(g_2f(g_1))^{-1}$" should be $(g_2f_2(g_1))^{-1}$.

Revision (gap-fix): proof rewritten in six steps (cocycle/basic closure, equivariance into the iterated inner form, explicit morphism-condition computation, conj_g f on twisted adelic points, C/U conditions, unit/associativity). Added excerpt `shim2#section-2-3-twisted-product-psi-phi-preserves` (p.19, read from rendered page) and second falsification script `rsd_composition_twisted.py` (nontrivial inner-form twist, non-surjective f2, non-commuting twisted elements; negative control phi-order rejected in 4/60 trials). The first toy only had coboundary twists.
Statement vs source (for the user, Statement NOT edited): the Statement writes $f(C_1)=C_2$ where the source (p.8, p.51) has $f(C_1)\subset C_2$; it also writes $f(U_1)\subset g^{-1}U_2g$ (equivalent to the source's $(\mathrm{conj}_g\circ f)(U_1)\subset U_2$), omits alg/basic for $\varphi$, acceptability of $E$, and "$G^{\rm ad}(\mathbb R)$ compact" in the object. The proof covers both the equality and inclusion readings of the $C$ condition, and the basic/alg condition via the source's functoriality (p.3, p.19), so nothing here depends on the discrepancy. Suggested faithful replacement for "$f(C_1)=C_2$": "$f(C_1)\subset C_2$".
Possible typo p.19: "$\boldsymbol\nu_{\psi\phi}=\boldsymbol\nu_\psi\boldsymbol\nu_\psi$" (probably $\boldsymbol\nu_\psi\boldsymbol\nu_\phi$); not used.

