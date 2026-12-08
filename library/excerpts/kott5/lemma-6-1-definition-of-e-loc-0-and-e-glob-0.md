+++
title = "Lemma 6.1, definition of E^loc,0 and E^glob,0 with (6.1)-(6.3), and Lemma 6.3(1)-(4)"
pages = "49-51"
status = "verified"
+++

Lemma 6.1. Suppose that $D\supset E\supset F$ are number fields with $D$ and $E$ Galois over $F$. For each place $v$ of $F$ choose places $u(v)|w(v)|v$ of $D$ and $E$ respectively.
(1) $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=(0)$.
(2) $H^i(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))=(0)$.
(3) $H^i(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D)/T_{2,E}(D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},\mathbb A_D^\times/D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D)/T_{2,E}(D))=(0)$.
(4) $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=(0)$.

Proof: The first part is an application of Shapiro's lemma
$$H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^i\Big(\mathrm{Gal}(D/F),\prod_{w\in V_{E,v}}D^\times\Big)\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$$
combined with Hilbert's theorem 90. The second and third parts are proved similarly using the vanishing of $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times/D^\times)$.
Consider the fourth part. As $D$ splits $T_{2,E}$ there is an exact sequence
$$(0)\longrightarrow D^\times\longrightarrow T_{2,E}(D)\longrightarrow T_{3,E}(D)\longrightarrow(0),$$
and so it suffices to show that
$$H^2(\mathrm{Gal}(D/F),D^\times)\longrightarrow H^2(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{w(v)},D^\times)$$
is injective. In fact it suffices to show that the composite with the map
$$\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{w(v)},D^\times)\longrightarrow\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{u(v)},D^\times_{u(w)})$$
is injective. However this injectivity follows from the fact that the Brauer group of $F$ (of which $H^2(\mathrm{Gal}(D/F),D^\times)$ is a subgroup) injects into the product of the Brauer groups of all completions of $F$. $\square$

If $D\supset E\supset F$ are finite Galois extensions of $F$ and if $S$ is a set of places of $F$, then we will write
$$\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}D_w^\times\subset T_{2,E}(\mathbb A_D),$$
where we consider $D_w^\times\subset\mathbb A_D^\times$ inside the $w^{th}$-factor. We also define
$$\mathcal E^{\mathrm{glob}}(E/F)^0_D=T_{2,E}(\mathbb A_D)\times_{T_{2,E}(\mathbb A_D)/T_{2,E}(D)}\mathbb A_D^\times/D^\times=\{a\in T_{2,E}(\mathbb A_D):\pi_w(a)\bmod E^\times\text{ is independent of }w\}\subset T_{2,E}(\mathbb A_D).$$
It is preserved by $\mathrm{Gal}(D/F)$ and $(\mathcal E^{\mathrm{glob}}(E/F)^0_D)^{\mathrm{Gal}(D/E)}=\mathcal E^{\mathrm{glob}}(E/F)^0_E$. Moreover we have short exact sequences
(6.1) $(0)\longrightarrow\mathbb A_D^\times\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow T_{3,E}(D)\longrightarrow(0)$,
and
(6.2) $(0)\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow T_{2,E}(\mathbb A_D)\times\mathbb A_D^\times/D^\times\longrightarrow T_{2,E}(\mathbb A_D)/T_{2,E}(D)\longrightarrow(0)$
and
(6.3) $(0)\longrightarrow T_{2,E}(D)\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow\mathbb A_D^\times/D^\times\longrightarrow(0)$.

Lemma 6.3. Suppose that $D\supset E\supset F$ are finite Galois extensions of $F$ and that $S$ is a set of places of $F$. For each place $v$ of $F$ choose places $u(v)|w(v)|v$ of $D$ and $E$ respectively.
(1) $H^i(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})\cong\prod_{v\in S}H^i(\mathrm{Gal}(D/F)_{u(v)},D^\times_{u(v)})$.
(2) $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=(0)$.
(4) $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=(0)$ and $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=(0)$.
