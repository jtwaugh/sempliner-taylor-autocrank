+++
title = "Milne's conjugation theorem for Shimura varieties without compact factors (imported)"
lifecycle = "superseded"
deps = []
conventions = ["shimura_datum"]
sources = ["shim2#theorem-3-2-milne-conjugation-of-ncf-shimura"]
checks = []
+++

## Statement

(Imported, [Mi], stated as Thm 3.2.) Let $(G,Y)$ be an NCF Deligne Shimura datum, $E/\mathbb Q$ finite Galois, $\mu\in Y$ an $E$-special point, $\tau\in\mathrm{Aut}(\mathbb C)$ and $\alpha\in\widetilde S_{E,\mathbb C}(E)$ above $\tau|_{\mathbb C^{\mathrm{alg}}}$ (Taniyama group). Then there is a unique isomorphism $\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\xrightarrow{\sim}\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)}$ with $\Phi({}^\tau[(1,\mu)])=(1,{}^\tau\mu)$ and $\Phi\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}}(g),1)\circ\Phi$; changing the special point changes $\Phi$ by $\mathrm{Sh}(b\gamma^{-1},\mathrm{conj}_\gamma)$; and (1) dependence on $\alpha\gamma$, (2) functoriality in $f$, (3) the cocycle rule $\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)=\Phi(\tau_1,{}^{\tau_2}\mu,\alpha_1)\circ{}^{\tau_1}\Phi(\tau_2,\mu,\alpha_2)$, (4) the torus formula $\Phi\circ\tau\circ\Pi_{T,\{\mu\}}=\Pi_{T,\{{}^\tau\mu\}}$ follow.

## Proof

Not proved here: Milne's theorem (Langlands' conjugation conjecture), cited on p.39-40, with (1)-(4) "easily deduced" in the paper. Recorded as the imported hypothesis on which Thm 3.4/3.5 rest.

## Notes

Imported hypothesis; faithful paraphrase of the verified excerpt. Not machine-checked.
Superseded 2026-12-09 by the imported definition card [[milne-conjugation-ncf-import]], because the pre-edit hook does not allow a claim to be changed to a definition in place. Dependents were relinked there.
