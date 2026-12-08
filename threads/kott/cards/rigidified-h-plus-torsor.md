+++
title = "Complete rigidification data form a homogeneous space over the adelic pro-torus"
lifecycle = "active"
deps = [
    "h-torsor-stabilizer",
    "inflation-comparison-maps",
]
conventions = [
    "hplus",
    "weil_a",
]
sources = ["kott5#section-2-3-rigidification-and-special-elements"]
checks = []
+++

## Statement
Let $\mathcal H(E/F)^+_D$ be the set of pairs $\mathfrak a^+=(\mathfrak a,\{[\Gamma_{\tilde\rho}]\})$, $\mathfrak a\in\mathcal H(E/F)_D$ with complete rigidification data. Then: (1) for each $\mathfrak a$ complete rigidification data exist and are determined by their values at one $\tilde\rho_v$ per place $v$ (Lemma 8.4(1)); (2) $T_{2,E}(\mathbb A_D)$ acts by ${}^t(\mathfrak a,\{[\Gamma]\})=({}^t\mathfrak a,\{{}^t[\Gamma]\})$, two complete rigidifications of the same $\mathfrak a$ differ by some $t\in T_{2,E}(\mathbb A_F)$ (Lemma 8.4(3)), hence the action on $\mathcal H(E/F)^+_D$ is transitive and $\mathcal H(E/F)^+_D\to\mathcal H(E/F)_D$ is equivariant and surjective; (3) if ${}^t\mathfrak a^+=\mathfrak a^+$ then $t=abef$ with $a\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$, $b\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$, $e\in T_{2,F}(\mathbb A_F)$, $f\in T_{2,E}(\mathbb A_F)\cap\prod_w\{d\in\Delta_D:{}^\sigma d/d\in\Delta_E\ \forall\sigma\}$ (and $f\in T_{2,E}(\mathbb A_F)\cap\prod_w\Delta_E$ if $E$ is totally imaginary) (Lemma 8.5); (4) maps $\inf_{C/D}$, $\eta_{D/E,*}$ exist on $\mathcal H^+$, are compatible with those on $\mathcal H$ and with the $T_2$-actions, and compose: if $\eta_{C/D,*}\mathfrak a^+_C={}^{t'}\inf_{C/D}\mathfrak a^+_D$ and $\eta_{D/E,*}\mathfrak a^+_D={}^t\inf_{D/E}\mathfrak a^+_E$ then $\eta_{C/E,*}\mathfrak a^+_C={}^{t\eta_{D/E}(t')}\inf_{C/E}\mathfrak a^+_E$ (Cor. 8.7).

## Proof
(kott5 §1 p.5, §2.3 p.19-20, §8.2 Lemma 8.2-Cor 8.7 p.77-88.) (1)-(2): Lemma 8.4; transitivity follows from transitivity on $\mathcal H$ ([[h-torsor-stabilizer]]) plus (8.4(3)) that the fibre over $\mathfrak a$ is a single $T_{2,E}(\mathbb A_F)$-orbit, constructed place by place by choosing $t_v\in(\mathbb A_D^\times/D^\times)^{\mathrm{Gal}(D/F)_{w(\tilde\rho_v)}}$ and spreading by Galois equivariance. (3): from Cor 8.3(2): $t\in$ Stab$(\mathfrak a)=\mathcal E^{\mathrm{loc}}\mathcal E^{\mathrm{glob}}T_{2,E}(\mathbb A_F)$, and preserving $[\Gamma]$ forces the $T_{2,E}(\mathbb A_F)$-component $c$ to have $c_w=e_wf_w$ with $e_w\in\mathbb A_F^\times$, $f_w\in\Delta_D$, using triviality of $D_w^\times\cap\Delta_D$ in $\mathbb A_D^\times/D^\times$; then make $e,f$ Galois-equivariant. (4): $\eta_*$ on $\mathcal H^+$ is defined via a choice $\mathfrak a_1^+$ and $t_1$ and shown well defined using (3) and $N_{D/E}\Delta_D=\Delta_E$ (p.86-87); the composition rule is formal (Lemma 8.6, Lemma 6.7).

## Notes
Paraphrase of a long technical section; I did NOT verify Lemmas 8.1-8.3 (the existence of rigidification data adapted to $\rho$, compatibility with $\theta_\rho$ and $\iota^{\mathfrak a}_w$). Here $\Delta_E=\overline{E^\times(E_\infty^\times)^0}$ (the kernel of the Artin map), as I read it.
Possible gap / imprecision: §2.3 (p.20, PNG verified) asserts that for $E$ totally imaginary the stabilizer *is* $\mathcal E^{\mathrm{loc}}\mathcal E^{\mathrm{glob}}T_{2,F}(\mathbb A_F)\prod_{w}\overline{E^\times(E^\times_\infty)^0}$, whereas Lemma 8.5 (p.86) only proves the inclusion 'stabilizer $\subset$ ...' and with $f\in T_{2,E}(\mathbb A_F)\cap\prod_w\Delta_E$ (Galois-invariant families), not the full product $\prod_w\Delta_E$. The full product is not Galois-stable as a set of invariant elements, so the §2.3 formula should probably read $T_{2,E}(\mathbb A_F)\cap\prod_w\Delta_E$, and equality needs the (easy?) reverse inclusion. Logged as a route.
p.20: '$\tau\in\mathrm{Aut}(\overline F_v/F_v)$ ... fixing $F$ (but not necessarily continuous)' conflicts with §8.4 '$\tau\in\mathrm{Aut}(\overline F_v/F)$'; the latter is meant (otherwise 'continuous' is automatic for the relevant cases).
