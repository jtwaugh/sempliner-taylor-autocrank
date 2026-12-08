+++
title = "Vanishing of first cohomology for the pro-tori and the local and global kernels"
lifecycle = "active"
deps = []
conventions = [
    "t2",
    "t3",
    "e_loc",
    "e_glob",
]
sources = ["kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4"]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be number fields with $D,E$ Galois over $F$, and for each place $v$ of $F$ choose $u(v)|w(v)|v$. Then
1. $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_v H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=0$;
2. the same with $\mathbb A_D^\times$ and with $\mathbb A_D^\times/D^\times$ in place of $D^\times$, and the $H^1$ vanish;
3. $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=0$;
4. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=0$, $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$ and $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

## Proof
(kott5 Lemma 6.1 p.49-50; Lemma 6.3(2),(4) p.51.) Since $T_{2,E}$ has character group the permutation module $\mathbb Z[V_E]=\bigoplus_v\mathrm{Ind}_{\mathrm{Gal}(E/F)_{w(v)}}^{\mathrm{Gal}(E/F)}\mathbb Z$, $T_{2,E}(R)=\prod_v\mathrm{Ind}(R^\times)$ and Shapiro's lemma gives (1)-(2); $H^1$ vanishes by Hilbert 90 for $D^\times$, $\mathbb A_D^\times$ and by $H^1(\mathrm{Gal}(D/E)_w,\mathbb A_D^\times/D^\times)=0$ (global class field theory). For (3) use $0\to D^\times\to T_{2,E}(D)\to T_{3,E}(D)\to0$: it suffices that $H^2(\mathrm{Gal}(D/F),D^\times)\to\prod_vH^2(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ is injective, which follows (after composing to the completions) from injectivity of $\mathrm{Br}(F)\to\prod_v\mathrm{Br}(F_v)$ (Hasse principle). (4) $\mathcal E^{\mathrm{loc},0}_{D,S}=\prod_{w\in V_{E,S}}D_w^\times$ is again induced, so Shapiro + local Hilbert 90; for $\mathcal E^{\mathrm{glob},0}_D$ use the exact sequences (6.1)-(6.3) and the previous vanishing.

## Notes
Faithful paraphrase (not independently checked; the inputs are Hilbert 90, Tate's $H^1(\mathbb A^\times/D^\times)=0$ and the Hasse principle for Brauer groups). Load-bearing for: transitivity of the $T_{2,E}(\mathbb A_D)$-action on $\mathcal H(E/F)_D$ (needs $H^1(T_{2,E}(\mathbb A_D))=0$), the stabilizer computation (needs $H^1$ of the local and global kernels), and uniqueness of the extensions up to inner automorphism.
Erratum (notation): p.7 says $T_{2,E}$ (resp. $T_{3,E}$) has *cocharacter* group $\mathbb Z[V_E]$ (resp. $\mathbb Z[V_E]_0$). Everything else (p.2-3 'character group', $\pi_w$ 'the character corresponding to $w$', $T_{2,E}(\mathbb A_D)\cong\prod_{w}\mathbb A_D^\times$, $\mathrm{Hom}(T_{3,E},T)=\mathbb Z[V_E]_0\otimes X_*(T)$, contravariance of $\iota^0,\eta^0$) requires *character* group. Logged as a route entry.
I did not re-read the proof of Lemma 6.3(4) in detail (it is only sketched by reference to the exact sequences).
