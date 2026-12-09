+++
title = "Milne's conjugation theorem for Shimura varieties without compact factors (imported)"
kind = "definition"
lifecycle = "active"
deps = []
conventions = [
    "shimura_datum",
    "sh_gf",
    "phi_conj",
]
sources = ["shim2#theorem-3-2-milne-conjugation-of-ncf-shimura"]
checks = []
+++

## Definition

(Imported hypothesis, shim2 Thm 3.2, p.39-40; **not verified here**. It rests on J. Milne's proof of Langlands' conjugation conjecture [Mi1], which is not registered in `library/`. shim2 introduces it with "As best we understand the main theorem of [Mi1] ..., it asserts the following".) The twisted datum ${}^{\tau,\mu,\alpha}(G,Y)$, the elements $b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}\in G^{\mathrm{ad}}(\mathbb A^\infty_E)$, $b_{E,\tau,\alpha,\mu_1,\mu_2}\in G(\mathbb A^\infty_E)$, $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}\in G(E)$, the map ${}^{\tau,\mu_1,\alpha}f$ and the Taniyama groups $S_{E,\mathbb C}(E)\subset\widetilde S_{E,\mathbb C}(E)$ are those of shim2 §3.3 (p.35-37); $\mathrm{Sh}(g,f)$ is as in convention `sh_gf`.

Let $(G,Y)$ be an NCF Deligne Shimura datum, $E/\mathbb Q$ a finite Galois extension, $\mu\in Y$ an $E$-special point, $\tau\in\mathrm{Aut}(\mathbb C)$, and $\alpha\in\widetilde S_{E,\mathbb C}(E)$ above $\tau|_{\mathbb C^{\mathrm{alg}}}$. We assume:

(A) There are unique morphisms (isomorphisms, compatible in $U$)
$$\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\xrightarrow{\sim}\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)}$$
such that $\Phi(\tau,\mu,\alpha)({}^\tau[(1,\mu)])=(1,{}^\tau\mu)$ and $\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),1)\circ\Phi(\tau,\mu,\alpha)$ for all $g\in G(\mathbb A^\infty)$.

(B) If $\mu_1,\mu_2\in Y$ are $E$-special, then $\Phi(\tau,\mu_2,\alpha)=\mathrm{Sh}(b_{E,\tau,\alpha,\mu_1,\mu_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}})\circ\Phi(\tau,\mu_1,\alpha)$. (The right side is unchanged on replacing $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$ by $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}\beta$ with $\beta\in{}^{\tau,\mu_2,\alpha}G(\mathbb Q)$.)

We also assume the following formulae, which shim2 says are "easily deduced" from (A) and (B) but does not deduce:

1. If $\gamma\in S_{E,\mathbb C}(E)$, then $\Phi(\tau,\mu,\alpha\gamma)=\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\,\widetilde\mu)(\gamma)^{-1}})\circ\Phi(\tau,\mu,\alpha)$.
2. If $f:(G_1,Y_1)\to(G_2,Y_2)$ is a morphism of NCF Shimura data, $g\in G_2(\mathbb A^\infty)$ and $\mu_1\in Y_1$ is $E$-special, then $\Phi(\tau,f\circ\mu_1,\alpha)\circ{}^\tau\mathrm{Sh}(g,f)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f\circ\mu_1}}(g),{}^{\tau,\mu_1,\alpha}f)\circ\Phi(\tau,\mu_1,\alpha)$.
3. $\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)=\Phi(\tau_1,{}^{\tau_2}\mu,\alpha_1)\circ{}^{\tau_1}\Phi(\tau_2,\mu,\alpha_2)$.
4. If $G=T$ is a torus, then $\Phi(\tau,\mu,\alpha)\circ\tau\circ\Pi_{T,\{\mu\}}=\Pi_{T,\{{}^\tau\mu\}}$.

## Notes

Created 2026-12-09. It supersedes the Untested `claim` card [[milne-conjugation-ncf]], whose "proof" was only "Not proved here". The autocrank pre-edit hook forbids changing that card's kind in place. As with `kott/kottwitz-kappa-import` and `kott/kottwitz-localization-comparison`, an import should be a definition card and should not block the frontier. The statement was re-checked against the verified excerpt and the rendered p.39-40 PNGs. Changes from the old paraphrase: (A)/(B) are separated from (1)-(4); (B) and (1)-(4) are written out in full; the §3.3 notation is cited; "unique morphisms" is kept. Paper item (2) says only "$f:(G_1,Y_1)\to(G_2,Y_2)$". The "NCF" in item 2 above is implicit there because Thm 3.2 is stated for NCF data. The paper remarks (p.40) that the composition law (3) needs $\Phi$ to depend on $\alpha$ and not only on $\tau$.

**On the "easily deduced" (1)-(4).** The deduction is not written anywhere in shim2. The intended route is through uniqueness in (A). Two maps out of $\tau\mathrm{Sh}(G,Y)_U$ that agree on ${}^\tau[(1,\mu)]$ and have the same Hecke twist are equal, because the $G(\mathbb A^\infty)$-orbit of a point is dense (shim2 §3.3 (5), p.39). The deduction then uses the following §3.3 identities (p.36), stated there without excerpt:
- for (3): ${}^{\tau_1\tau_2,\mu,\alpha_1\alpha_2}(G,Y)={}^{\tau_1,{}^{\tau_2}\mu,\alpha_1}({}^{\tau_2,\mu,\alpha_2}(G,Y))$ and $b^{\mathrm{ad}}_{E,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=b^{\mathrm{ad}}_{E,\tau_1,\alpha_1,{}^{\tau_2}\mu}\,b^{\mathrm{ad}}_{E,\tau_2,\alpha_2,\mu}$;
- for (1): $\mathrm{conj}_{(\mathrm{ad}\widetilde\mu)(\gamma)}:{}^{\tau,\mu,\alpha}(G,Y)\xrightarrow\sim{}^{\tau,\mu,\alpha\gamma^{-1}}(G,Y)$ and $b^{\mathrm{ad}}_{E,\tau,\alpha\gamma^{-1},\mu}=(\mathrm{ad}\widetilde\mu)(\gamma)\,b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}$;
- for (2): $\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f(\mu_1)}}\circ f={}^{\tau,\mu_1,\alpha}f\circ\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1}}$;
- for (4): $T^{\mathrm{ad}}=1$, so $b^{\mathrm{ad}}=1$ and ${}^{\tau,\mu,\alpha}T=T$.

The Hecke-twist bookkeeping is formal: $\mathrm{Sh}(g_1,f_1)\circ\mathrm{Sh}(g_2,f_2)=\mathrm{Sh}(g_1f_1(g_2),f_1f_2)$ gives $\mathrm{Sh}(1,\mathrm{conj}_c)\circ\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_c(g),1)\circ\mathrm{Sh}(1,\mathrm{conj}_c)$, so the twists compose in the order the identities above require. For (1) one still has to check that $\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\widetilde\mu)(\gamma)^{-1}})$ fixes the base point $(1,{}^\tau\mu)$, i.e. that $(\mathrm{ad}\widetilde\mu)(\gamma)$ centralizes ${}^\tau\mu$ in the twisted group. This was not checked here.

**Downstream reliance.** [[milne-without-ncf]] (Thm 3.4, p.44) gets its (1)-(4) for non-NCF data from this deduction, not from items 1-4 here: "As noted immediately after the statement of that theorem, this allows us to conclude". The paper proves only (A) and (B) for non-NCF data (p.41-44), then re-runs the "easily deduced" step. So the deduction (A)+(B)+§3.3 identities ⇒ (1)-(4), for an arbitrary Deligne datum, is load-bearing and is not carded. It is a candidate for its own claim card. [[thm35-cocycle-relation]], [[thm35-conjugation-isomorphisms]] and [[thm35-torus-and-independence]] cite Thm 3.4(1)-(4) directly.

No check is bound. In the cheap toy models (zero-dimensional $\Gamma\backslash H/U$, or a torus with $b^{\mathrm{ad}}=1$), (1)-(4) reduce to $\mathrm{conj}_{b_1b_2}=\mathrm{conj}_{b_1}\circ\mathrm{conj}_{b_2}$ or to identities. A check there would be vacuous. The real content is in the §3.3 Taniyama-group identities.
