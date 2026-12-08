+++
title = "Conjugating a rational Shimura variety only conjugates the cocharacter class"
lifecycle = "active"
deps = ["rational-shimura-varieties"]
conventions = [
    "rational_sh",
    "rsd",
]
sources = [
    "shim2#theorem-4-3-rational-shimura-varieties",
    "shim2#section-4-1-rational-shimura-data-rsd-e-a-l-and",
]
checks = []
+++

## Statement

For $\tau\in\mathrm{Aut}(\mathbb C)$, $\mathrm{RSD}(\tau)(G,\psi,C,U)=(G,\psi,\tau C,U)$ and $\mathrm{RSD}(\tau)$ is the identity on morphisms; hence $\Phi(\tau)$ gives a canonical isomorphism $\tau\,\mathrm{Sh}(G,\psi,C,U)\cong\mathrm{Sh}(G,\psi,\tau C,U)$. In particular, $\mathrm{Sh}(G,\psi,C,U)$ descends to the field of definition $E(C)$ of $C$.

## Proof

(Paper p.51, p.57.) $\tau C$ still satisfies $\bar\kappa(\psi)=\lambda(\tau C)$ since $\lambda$ factors through Galois coinvariants; the compactifying condition at $\infty$ concerns $\mathrm{res}_{\mathbb C/\mathbb R}\psi$ and $\tau[C]$ via Lemma 2.2-type uniqueness. Descent to $E(C)$: for $\tau$ fixing $E(C)$, $\Phi(\tau):\tau\mathrm{Sh}\to\mathrm{Sh}$ is a descent datum by the cocycle identity of Thm 4.3; effectivity as in Thm 4.3.

## Notes

This is the conceptual payoff: the global Galois twisting ${}_\varphi G$ of Thm 3.5 is absorbed into the label bookkeeping, leaving only $C\mapsto\tau C$. The intro claim (p.6) that $\Phi(\tau,1,1)$ for $\tau$ fixing $E(G,Y)$ gives the canonical model requires effectivity of descent, handled only in §4.5 (gap in the intro's exposition, not in the paper).
