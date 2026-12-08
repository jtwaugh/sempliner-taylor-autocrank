+++
title = "Conjugation isomorphisms indexed by conjugation data, with Hecke and twisting equivariance"
lifecycle = "active"
deps = [
    "milne-without-ncf",
    "conjugation-data-groupoid",
    "twisted-shimura-datum",
]
conventions = [
    "phi_conj",
    "sh_gf",
    "conj_data",
]
sources = [
    "shim2#theorem-3-5-reformulation-of-milne-s-theorem",
    "kott5#section-2-3-functorialities-of-b-and-taniyama",
]

[[checks]]
id = "thm35_toy"
kind = "falsification"
path = "checks/thm35_toy_cocycle_relation.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

(Thm 3.5, parts (1)-(3).) For every $(\tau,\varphi,b)\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$ and $\mathfrak a^+$ there is an isomorphism $\Phi_{E,\mathfrak a^+}(\tau,\varphi,b):\tau\mathrm{Sh}(G,Y)_U\to\mathrm{Sh}({}_\varphi G,{}^{\tau,\varphi}Y)_{bUb^{-1}}$ (compatible in $U$) such that (1) $\Phi\circ\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(bgb^{-1},1)\circ\Phi$ for $g\in G(\mathbb A^\infty)$; (2) $\Phi$ is functorial for morphisms $f:(G,Y)\to(G',Y')$; (3) $\Phi(\tau,{}^\delta\varphi,\delta bh)=\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi(\tau,\varphi,b)\circ\tau\mathrm{Sh}(h,1)$ for $\delta\in G(E)$, $h\in G(\mathbb A^\infty)$. Here $\mathrm{Sh}(g,f)[(h,x)]=[(f(h)g^{-1},f(x))]$.

## Proof

(Paper p.45-49.) Fix a base point $(\tilde\varphi,\tilde b)$ for which Milne's $\Phi(\tau,\mu,\alpha)$ (Thm 3.4, `milne-without-ncf`) is available, with $\tilde b=\tilde b_{E,\mathfrak a^+,\ldots}$ built from the special elements $b_{\mathfrak a,v,\mu,\tau}$ of [ST] (imported). By transitivity (`conjugation-data-groupoid`) write $(\varphi,b)=({}^\delta\tilde\varphi,\delta\tilde bh)$ and *define* $\Phi$ by the formula (3). Well-definedness: two choices differ by an element of the stabilizer $\{(\delta,\tilde b^{-1}\delta\tilde b)\}$, and $\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\mathrm{Sh}(\tilde b^{-1}\delta\tilde b\ldots)$ cancels by $\mathrm{Sh}(u\gamma^{-1},\mathrm{conj}_\gamma)=\mathrm{id}$ (p.38) and property (1) of Milne's map. (1) follows from Milne's Hecke equivariance; (2) from functoriality of Milne's map and of the $b$-elements.

## Notes

Check `thm35_toy` models the $\tau=1$, zero-dimensional shadow: $\mathrm{Sh}=G(\mathbb Q)\backslash G(\mathbb A)/U$ with base point $\Phi(1,1)=\mathrm{id}$, defines $\Phi$ exactly by (3), and verifies independence of $\delta$, constancy on double cosets, injectivity, (1) and (3) (levels $U$ trivial and central). It does not test anything about Milne's theorem or $\tau\ne1$.
Errata (p.45, proof): "$\delta\tilde b_{K,\mathfrak a^+,\ldots}$" should read $\tilde b_{E,\mathfrak a^+,\ldots}$.
Imported: properties of $b_{\mathfrak a,v,\mu,\tau}$ ([ST], kott5 §2.3).
