+++
title = "Lemma 6.1 cohomology of T2,E and T3,E"
pages = "49-50"
status = "verified"
+++

**Lemma 6.1.** *Suppose that $D\supset E\supset F$ are number fields with $D$ and $E$ Galois over $F$. For each place $v$ of $F$ choose places $u(v)|w(v)|v$ of $D$ and $E$ respectively.*
1. $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ *and* $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=(0)$.
2. $H^i(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},\mathbb A_D^\times)$ *and* $H^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))=(0)$.
3. $H^i(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D)/T_{2,E}(D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},\mathbb A_D^\times/D^\times)$ *and* $H^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D)/T_{2,E}(D))=(0)$.
4. $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=(0)$.

*Proof:* The first part is an application of Shapiro's lemma
$$H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F),\prod_{w\in V_{E,v}}D^\times)\cong\prod_{v\in V_F}H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$$
combined with Hilbert's theorem 90. The second and third parts are proved similarly using the vanishing of $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times/D^\times)$.

Consider the fourth part. As $D$ splits $T_{2,E}$ there is an exact sequence
$$(0)\longrightarrow D^\times\longrightarrow T_{2,E}(D)\longrightarrow T_{3,E}(D)\longrightarrow(0),$$
and so it suffices to show that
$$H^2(\mathrm{Gal}(D/F),D^\times)\longrightarrow H^2(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{w(v)},D^\times)$$
is injective. In fact it suffices to show that the composite with the map
$$\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{w(v)},D^\times)\longrightarrow\prod_{v\in V_F}H^2(\mathrm{Gal}(D/F)_{u(v)},D^\times_{u(w)})$$
is injective. However this injectivity follows from the fact that the Brauer group of $F$ (of which $H^2(\mathrm{Gal}(D/F),D^\times)$ is a subgroup) injects into the product of the Brauer groups of all completions of $F$. $\square$
