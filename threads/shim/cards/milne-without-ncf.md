+++
title = "Milne's conjugation theorem holds without the no-compact-factor hypothesis"
lifecycle = "active"
deps = [
    "milne-conjugation-ncf",
    "reduction-normal-subgroup",
]
conventions = ["shimura_datum"]
sources = ["shim2#theorem-3-4-milne-s-theorem-without-the-ncf"]
checks = []
+++

## Statement

(Thm 3.4.) The conclusion of Thm 3.2 (`milne-conjugation-ncf`) holds for every Deligne Shimura datum $(G,Y)$, dropping NCF: for $E$-special $\mu\in Y$, $\tau\in\mathrm{Aut}(\mathbb C)$, $\alpha\in\widetilde S_{E,\mathbb C,\tau}$, there is a unique $\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\xrightarrow{\sim}\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}}(U)}$ with $\Phi(\mu,1)=({}^\tau\mu,1)$ and Hecke equivariance, satisfying (1)-(5) (dependence on $\alpha$, functoriality, cocycle rule, torus formula, change of special point).

## Proof

(Paper p.40-44.) Choose an NCF datum $(G',Y')$ containing $(G,Y)$-data along normal subgroups with compact quotient (e.g. split off the compact $\mathbb Q$-factors of $G^{\mathrm{ad}}$ and replace them by a torus through which the special point factors), so that Lemma 3.3 (`reduction-normal-subgroup`) expresses $\mathrm{Sh}(G,Y)_U$ and $\mathrm{Sh}(G',Y')$ as disjoint unions of a common $\mathrm{Sh}(H,Y)$. Define $\Phi$ for $(G,Y)$ componentwise from Milne's $\Phi$ for the NCF datum and the torus formula; uniqueness holds because each component contains the special point's Hecke translates, and the properties (1)-(5) transfer through the decomposition (5) of Lemma 3.3.

## Notes

Paraphrase of the reduction strategy; the specific auxiliary construction on p.40-44 was not re-verified line by line. Not machine-checked.
Possible notational slip: Thm 3.4(1) (p.44) writes $\mathrm{conj}_{\widetilde\mu(\gamma)^{-1}}$ where Thm 3.2(1) (p.40) has $\mathrm{conj}_{(\mathrm{ad}\,\widetilde\mu)(\gamma)^{-1}}$, and Thm 3.4 writes $\Phi(\mu,1)=({}^\tau\mu,1)$ without the ${}^\tau[\cdot]$ of Thm 3.2; harmless (conjugation by a lift equals conjugation by the adjoint image).
