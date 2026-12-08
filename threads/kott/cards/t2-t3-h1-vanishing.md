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
sources = ["kott5#lemma-6-1-definition-of-e-loc-0-and-e-glob-0"]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be number fields with $D,E$ Galois over $F$, and for each place $v$ of $F$ choose $u(v)|w(v)|v$. Then
1. $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_v H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=0$;
2. the same with $\mathbb A_D^\times$ and with $\mathbb A_D^\times/D^\times$ in place of $D^\times$, and the $H^1$ vanish;
3. $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=0$;
4. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=0$, $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$ and $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

## Proof
(kott5 Lemma 6.1 p.49-50; Lemma 6.3(1),(2),(4) p.51.) Write $G=\mathrm{Gal}(D/F)$, $H=\mathrm{Gal}(D/E)\subset G$, $C_D=\mathbb A_D^\times/D^\times$. For a place $w$ of $E$ let $G_w\subset G$ be its stabiliser (it contains $H$); put $G_{w(v)}=\mathrm{Gal}(D/F)_{w(v)}$. $G_w=\mathrm{Gal}(D/K_w)$ for the fixed field $K_w$ of $G_w$, so $D/K_w$ is finite Galois. For $S$ a set of places of $F$, $V_{E,S}$ is the set of places of $E$ above $S$, and $\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}D_w^\times\subset T_{2,E}(\mathbb A_D)$ (the $w$-th factor $D_w^\times\subset\mathbb A_D^\times$; $D_w=D\otimes_EE_w$, so $D_w^\times=\prod_{u|w}D_u^\times$).

**Standard inputs.** (I1) Hilbert 90: $H^1(\mathrm{Gal}(L'/L),L'^\times)=0$ for finite Galois $L'/L$ of fields (local or global). (I2) $H^1(\mathrm{Gal}(D/K),\mathbb A_D^\times)=0$ for every finite Galois $D/K$ ($H^i(\mathrm{Gal}(D/K),\mathbb A_D^\times)=\bigoplus_{x}H^i(\mathrm{Gal}(D/K)_x,D_x^\times)$ with $D_x$ the completion at a place above the place $x$ of $K$, and local Hilbert 90). (I3) Tate (global class field theory): $H^1(\mathrm{Gal}(D/K),C_D)=0$ for every finite Galois $D/K$. (I4) Hasse: $\mathrm{Br}(F)\to\prod_v\mathrm{Br}(F_v)$ is injective.

**(1),(2): Shapiro.** $G$ acts on $V_E$ through $\mathrm{Gal}(E/F)$ with orbits $V_{E,v}$ ($v\in V_F$) and stabiliser $G_{w(v)}$ of $w(v)$. For any $G$-module of the form $R=D^\times,\mathbb A_D^\times,C_D$ (a $G$-module via its action on $D$), $T_{2,E}(R)=\prod_{w\in V_E}R$ with $\sigma$ sending the $w$-factor to the $\sigma w$-factor by $\sigma$ (the convention $t2$), so $T_{2,E}(R)=\prod_{v}\prod_{w\in V_{E,v}}R=\prod_v\mathrm{CoInd}_{G_{w(v)}}^{G}R$ (finite orbits, so induced = coinduced). Cohomology commutes with products and Shapiro's lemma gives $H^i(G,T_{2,E}(R))\cong\prod_vH^i(G_{w(v)},R)$. For $T_{2,E}(\mathbb A_D)/T_{2,E}(D)=\prod_{w}C_D$ use $R=C_D$. This is the isomorphism of (1) and (2).

**Vanishing of $H^1$** reduces to $H^1(G_{w(v)},R)=0$ with $G_{w(v)}=\mathrm{Gal}(D/K_{w(v)})$: for $R=D^\times$ by (I1), for $R=\mathbb A_D^\times$ by (I2), and for $R=C_D$ by (I3) applied to $D/K_{w(v)}$. (Erratum: the printed proof, p.49, quotes vanishing for $\mathrm{Gal}(D/E)_{w(v)}$ here; Shapiro needs $G_{w(v)}=\mathrm{Gal}(D/F)_{w(v)}$, which is a priori larger than $\mathrm{Gal}(D/E)_{w(v)}$, and vanishing on a subgroup does not imply it on the bigger group. The correct statement is I3 for the field $K_{w(v)}$, true for every subgroup of $G$.)

**(3).** From $0\to D^\times\to T_{2,E}(D)\to T_{3,E}(D)\to0$ (diagonal embedding, $D$ splits $T_{2,E}$), and $H^1(G,T_{2,E}(D))=0$ by (1), we get $H^1(G,T_{3,E}(D))\hookrightarrow\ker\big(H^2(G,D^\times)\xrightarrow{\ \delta\ }H^2(G,T_{2,E}(D))\big)$, so we need $\delta$ injective. Under Shapiro, the $v$-component of $\delta$ is the restriction $\mathrm{res}:H^2(G,D^\times)\to H^2(G_{w(v)},D^\times)$ (the diagonal $D^\times\to\prod_{w\in V_{E,v}}D^\times$ followed by projection to the $w(v)$-factor is the identity). Compose further with restriction to $G_{u(v)}\subset G_{w(v)}$ (the stabiliser of $u(v)$; it fixes $w(v)$) and the inclusion $D^\times\subset D_{u(v)}^\times$: we reach $H^2(G_{u(v)},D_{u(v)}^\times)=\mathrm{Br}(D_{u(v)}/F_v)\subset\mathrm{Br}(F_v)$, since $G_{u(v)}=\mathrm{Gal}(D_{u(v)}/F_v)$ and $D_{u(v)}$ is the completion of $D$ at $u(v)$, an extension of $F_v$. By compatibility of restriction/inflation, this composite equals $H^2(G,D^\times)\xrightarrow{\inf}\mathrm{Br}(F)\to\mathrm{Br}(F_v)$. The inflation is injective by the inflation-restriction sequence, because $H^1(\mathrm{Gal}(\bar F/D),\bar F^\times)=0$ (I1). So the product over $v$ of the composites is injective by (I4), whence $\delta$ is injective and $H^1(G,T_{3,E}(D))=0$. (This is where the chosen $u(v)$ are used: injectivity of the product over $v$ of $\mathrm{res}^G_{G_{u(v)}}$ followed by $D^\times\subset D_{u(v)}^\times$.)

**(4), local kernel.** $G$ permutes the places $u$ of $D$ above $S$ with orbits indexed by $v\in S$ and stabiliser $G_{u(v)}$, and $\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}\prod_{u|w}D_u^\times=\prod_{u\in V_{D,S}}D_u^\times=\prod_{v\in S}\mathrm{CoInd}_{G_{u(v)}}^{G}D_{u(v)}^\times$ (second induction: $D_w^\times=\prod_{u|w}D_u^\times$). Shapiro gives $H^i(G,\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})\cong\prod_{v\in S}H^i(G_{u(v)},D_{u(v)}^\times)$ (Lemma 6.3(1)) and $H^1=0$ by local Hilbert 90 ($G_{u(v)}=\mathrm{Gal}(D_{u(v)}/F_v)$).

**(4), global kernel.** $\mathcal E^{\mathrm{glob}}(E/F)^0_D$ is the preimage of $T_{3,E}(D)=T_{2,E}(D)/D^\times\subset T_{3,E}(\mathbb A_D)=T_{2,E}(\mathbb A_D)/\mathbb A_D^\times$ under $T_{2,E}(\mathbb A_D)\to T_{3,E}(\mathbb A_D)$, giving the $G$-equivariant exact sequence (6.1) $0\to\mathbb A_D^\times\to\mathcal E^{\mathrm{glob}}(E/F)^0_D\to T_{3,E}(D)\to0$ (diagonal embedding as kernel). Its long exact sequence reads $H^1(G,\mathbb A_D^\times)\to H^1(G,\mathcal E^{\mathrm{glob}}(E/F)^0_D)\to H^1(G,T_{3,E}(D))$; the left term vanishes by (I2) and the right by item (3), so the middle vanishes.
For $H$: $H$ acts trivially on $V_E$, hence $T_{2,E}(D)=\prod_{w\in V_E}D^\times$ with $H$ acting coordinatewise, and (6.1) is $H$-equivariant. $H^1(H,\mathbb A_D^\times)=0$ by (I2) for $D/E$. $H^1(H,T_{2,E}(D))=\prod_wH^1(H,D^\times)=0$ by (I1), and $H^2(H,D^\times)\to H^2(H,T_{2,E}(D))=\prod_{w\in V_E}H^2(H,D^\times)$ is diagonal, hence injective (its composite with a coordinate projection is the identity; $V_E\neq\emptyset$). As in (3) this gives $H^1(H,T_{3,E}(D))=0$, and then (6.1) gives $H^1(H,\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$. $\square$

## Notes
Faithful paraphrase (not independently checked; the inputs are Hilbert 90, Tate's $H^1(\mathbb A^\times/D^\times)=0$ and the Hasse principle for Brauer groups). Load-bearing for: transitivity of the $T_{2,E}(\mathbb A_D)$-action on $\mathcal H(E/F)_D$ (needs $H^1(T_{2,E}(\mathbb A_D))=0$), the stabilizer computation (needs $H^1$ of the local and global kernels), and uniqueness of the extensions up to inner automorphism.
Erratum (notation): p.7 says $T_{2,E}$ (resp. $T_{3,E}$) has *cocharacter* group $\mathbb Z[V_E]$ (resp. $\mathbb Z[V_E]_0$). Everything else (p.2-3 'character group', $\pi_w$ 'the character corresponding to $w$', $T_{2,E}(\mathbb A_D)\cong\prod_{w}\mathbb A_D^\times$, $\mathrm{Hom}(T_{3,E},T)=\mathbb Z[V_E]_0\otimes X_*(T)$, contravariance of $\iota^0,\eta^0$) requires *character* group. Logged as a route entry.
I did not re-read the proof of Lemma 6.3(4) in detail (it is only sketched by reference to the exact sequences).
Source typo (logged in routes.toml as `typo-h1-vanishing-gal-d-e-w`): p.49 proof of Lemma 6.1(2),(3) cites vanishing of $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times/D^\times)$; the correct groups are $\mathrm{Gal}(D/F)_{w(v)}$. Also p.50 writes $D^\times_{u(w)}$ for $D^\times_{u(v)}$, and the defining formula of $\mathcal E^{\mathrm{glob}}$ writes "mod $E^\times$" where $D^\times$ is meant.
Numbering: the card's items (1)-(2) combine source Lemma 6.1(1)-(3), item (3) is 6.1(4), item (4) is Lemma 6.3(1),(2),(4). Statement untouched; $S$ is the arbitrary set of places of $F$ from Lemma 6.3, $u(v)$ is used in (3) and in the local kernel.
