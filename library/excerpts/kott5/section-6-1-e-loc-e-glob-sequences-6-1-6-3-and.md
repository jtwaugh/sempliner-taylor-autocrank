+++
title = "Section 6.1 E-loc, E-glob, sequences 6.1-6.3 and Lemma 6.3 parts 1, 2, 4"
pages = "50-52"
status = "verified"
+++

If $D\supset E\supset F$ are finite Galos extensions of $F$ and if $S$ is a set of places of $F$, then we will write
$$\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}D_w^\times\subset T_{2,E}(\mathbb A_D),$$
where we consider $D_w^\times\subset\mathbb A_D^\times$ inside the $w^{th}$-factor. [...]

We also define
$$\begin{aligned}\mathcal E^{\mathrm{glob}}(E/F)^0_D&=T_{2,E}(\mathbb A_D)\times_{T_{2,E}(\mathbb A_D)/T_{2,E}(D)}\mathbb A_D^\times/D^\times\\&=\{a\in T_{2,E}(\mathbb A_D):\ \pi_w(a)\bmod E^\times\text{ is independent of }w\}\\&\subset T_{2,E}(\mathbb A_D).\end{aligned}$$
It is preserved by $\mathrm{Gal}(D/F)$ and
$$(\mathcal E^{\mathrm{glob}}(E/F)^0_D)^{\mathrm{Gal}(D/E)}=\mathcal E^{\mathrm{glob}}(E/F)^0_E$$
which we are denoting simply $\mathcal E^{\mathrm{glob}}(E/F)^0$). Moreover we have short exact sequences
$$(6.1)\qquad(0)\longrightarrow\mathbb A_D^\times\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow T_{3,E}(D)\longrightarrow(0),$$
and
$$(6.2)\qquad(0)\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow T_{2,E}(\mathbb A_D)\times\mathbb A_D^\times/D^\times\longrightarrow T_{2,E}(\mathbb A_D)/T_{2,E}(D)\longrightarrow(0)$$
and
$$(6.3)\qquad(0)\longrightarrow T_{2,E}(D)\longrightarrow\mathcal E^{\mathrm{glob}}(E/F)^0_D\longrightarrow\mathbb A_D^\times/D^\times\longrightarrow(0)$$
[...]

**Lemma 6.3.** *Suppose that $D\supset E\supset F$ are finite Galos extensions of $F$ and that $S$ is a set of places of $F$. For each place $v$ of $F$ choose places $u(v)|w(v)|v$ of $D$ and $E$ respectively.*
1. $H^i(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})\cong\prod_{v\in S}H^i(\mathrm{Gal}(D/F)_{u(v)},D^\times_{u(v)})$.
2. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=(0)$.

[...]

4. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=(0)$ *and* $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=(0)$.

[...]

*Proof:* The first part is an application of Shapiro's lemma. The second and third parts follow easily. The fourth part follows from part 4 of lemma 6.1 and the long exact sequence associated to (6.1). [...]
