+++
title = "Rational Shimura varieties exist as functors with Galois descent data and label uniformizations"
lifecycle = "active"
deps = [
    "thm35-cocycle-relation",
    "thm35-torus-and-independence",
    "rsd-category-composition",
    "label-transitivity",
]
conventions = [
    "rational_sh",
    "label",
    "rsd",
]
sources = ["shim2#theorem-4-3-rational-shimura-varieties"]
checks = []
+++

## Statement

(Thm 4.3.) For $L\subset\mathbb C$ there are functors $\mathrm{Sh}:\mathrm{RSD}(E,\mathfrak a;L)\to$ (schemes over $L$ with $\tilde G$-action), natural isomorphisms $\Phi(\tau):\tau\mathrm{Sh}\Rightarrow\mathrm{Sh}\circ\mathrm{RSD}(\tau)$ for $\tau\in\mathrm{Aut}(\mathbb C/L)$ with $\Phi(\tau'\tau)=\Phi(\tau')\circ\tau'\Phi(\tau)$, Hecke actions $\alpha_t$, and for each label $(\varphi,b)$ a uniformization $\pi_{(\varphi,b)}:\mathrm{Sh}({}_\varphi G,Y_\varphi)_{bUb^{-1}}\to\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}$, open and closed, compatible with the action of $G(E)\times\tilde G$ via $\mathrm{Sh}(1,\mathrm{conj}_\gamma)$, $\mathrm{Sh}(h,1)$, and with $\Phi(\tau)$ via $\Phi(\tau,\varphi',b')$ of Thm 3.5; these properties characterize the data uniquely.

## Proof

(Paper p.57-60.) For $L=\mathbb C$: $\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}:=\big(\coprod_{(\varphi,b)}\mathrm{Sh}({}_\varphi G,Y_\varphi)_{bUb^{-1}}\big)/(G(E)\times{}_\psi G(\mathbb A))$, which by `label-transitivity` is a disjoint union over $\mathrm{Label}/\!\sim$ of Deligne Shimura varieties, glued by the maps (3) of Thm 3.5; well-definedness uses the stabilizer computation. Morphisms act via $\mathrm{Label}(\varphi,g,f)$ and Thm 3.5(2). $\Phi(\tau)$ is assembled from $\Phi(\tau,\varphi',b')$ and the cocycle relation (`thm35-cocycle-relation`) gives $\Phi(\tau'\tau)=\Phi(\tau')\circ\tau'\Phi(\tau)$. For general $L$ descend using the descent datum $\{\Phi(\tau)\}_{\tau\in\mathrm{Aut}(\mathbb C/L)}$; effectivity (quasi-projective, finite-orbit points dense) is Cor 4.4 plus Milne [Mi2, Cor 1.2].

## Notes

Paraphrase of the structure of the proof; the analytic/descent input is imported. The combinatorial core (gluing, stabilizers, cocycle relation, functoriality) is exercised by the toy checks bound to the dependency cards, not here.
Errata (p.60): composition of $\mathrm{Sh}(1,f)$ printed with $f_1f_2$ for $f_2f_1$ and $f$ for $f_2$ (see `rsd-category-composition`).
