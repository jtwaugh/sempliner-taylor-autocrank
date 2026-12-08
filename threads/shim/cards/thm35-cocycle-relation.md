+++
title = "The conjugation isomorphisms satisfy the cocycle relation"
lifecycle = "active"
deps = ["thm35-conjugation-isomorphisms"]
conventions = [
    "phi_conj",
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

(Thm 3.5(4).) For $(\tau_2,\varphi_2,b_2)\in\mathrm{Conj}(G,Y)$ and $(\tau_1,\varphi_1,b_1)\in\mathrm{Conj}({}_{\varphi_2}G,{}^{\tau_2,\varphi_2}Y)$,
$$\Phi(\tau_1\tau_2,\varphi_1\varphi_2,b_1b_2)=\Phi(\tau_1,\varphi_1,b_1)\circ\tau_1\Phi(\tau_2,\varphi_2,b_2).$$

## Proof

(Paper p.45, proof p.48.) By (3) of `thm35-conjugation-isomorphisms` both sides transform identically under the transitive action of $G(E)\times G(\mathbb A^\infty)$ on the pairs, so it suffices to check one pair of base points, where it reduces to Milne's cocycle relation $\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)=\Phi(\tau_1,\ldots)\circ\tau_1\Phi(\tau_2,\ldots)$ together with the cocycle property $\bar b_{\mu,\tau_1\tau_2}=\bar b_{{}^{\tau_2}\mu,\tau_1}\bar b_{\mu,\tau_2}$ of the $b$-elements ([ST], kott5 §2.3, imported).

## Notes

Check `thm35_toy` verifies the relation (with $\tau_1=\tau_2=1$) on 192 random instances with $(\varphi_1,b_1)$ drawn from $\mathrm{Conj}({}_{\varphi_2}G)$ under the twisted action; the variants $b_2b_1$ and $\varphi_2\varphi_1$ are rejected in every/most instances, so the order in the statement is forced.
Errata: p.45 Thm 3.5(4) prints "$\mathrm{Conj}^{(\tau_2,c_2,b_2)}_{E,\mathfrak a^+}$" - $c_2$ should be $\varphi_2$. p.48 proof of (4) writes triples with first entry $\tau$ instead of $\tau_1$/$\tau_2$.
