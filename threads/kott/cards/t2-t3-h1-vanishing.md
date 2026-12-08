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
sources = [
    "kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4",
    "kott5#lemma-6-1-cohomology-of-t2-e-and-t3-e",
    "kott5#section-6-1-e-loc-e-glob-sequences-6-1-6-3-and",
]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be number fields with $D,E$ Galois over $F$, and for each place $v$ of $F$ choose $u(v)|w(v)|v$. Then
1. $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_v H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=0$;
2. the same with $\mathbb A_D^\times$ and with $\mathbb A_D^\times/D^\times$ in place of $D^\times$, and the $H^1$ vanish;
3. $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=0$;
4. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=0$, $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$ and $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

## Proof
(kott5 Lemma 6.1 p.49-50; definitions and (6.1) p.50; Lemma 6.3(1),(2),(4) and its proof p.51-52.) Throughout $G=\mathrm{Gal}(D/F)$, all cohomology is ordinary cohomology of the finite group $G$ (or of a subgroup), and $S$ in (4) is an **arbitrary** set of places of $F$ (as in kott5 Lemma 6.3), with $V_{E,S}$ the set of places of $E$ above $S$. For $v\in V_F$ put $H_v=G_{w(v)}$, the stabilizer of $w(v)$ under the action of $G$ on $V_E$ through $\mathrm{Gal}(E/F)$ (the decomposition group of $w(v)$), and $K_v=D^{H_v}$, so $H_v=\mathrm{Gal}(D/K_v)$ and $D/K_v$ is Galois. Since $u(v)|w(v)$, the decomposition group $G_{u(v)}$ fixes $w(v)$, so $G_{u(v)}\subset H_v$, and $G_{u(v)}\cong\mathrm{Gal}(D_{u(v)}/F_v)$.

**Step 0 (induced modules).** $T_{2,E}$ has character group $\mathbb Z[V_E]$ (convention `t2`), split over $E\subset D$, so for $R=D,\mathbb A_D$ we have $T_{2,E}(R)=\mathrm{Hom}(\mathbb Z[V_E],R^\times)=\prod_{w\in V_E}R^\times$ with $(\sigma x)_w=\sigma(x_{\sigma^{-1}w})$. Grouping $w$ by the place $v$ below, $T_{2,E}(R)=\prod_{v\in V_F}M_v(R)$ with $M_v(R)=\prod_{w|v}R^\times$, each factor $G$-stable. $G$ acts transitively on $\{w|v\}$ with stabilizer $H_v$, and for $\sigma\in H_v$ the $w(v)$-coordinate of $\sigma x$ is $\sigma(x_{w(v)})$; hence $M_v(R)\cong\mathrm{Ind}_{H_v}^G R^\times$ (co-induced = induced, $G$ finite). Because the standard cochain complex of a finite group commutes with arbitrary products, $H^i(G,\prod_vM_v)=\prod_vH^i(G,M_v)$, and Shapiro's lemma (restriction to $H_v$ followed by projection to the $w(v)$-coordinate) gives
$$H^i(G,T_{2,E}(R))\cong\prod_{v\in V_F}H^i(H_v,R^\times).\qquad(\ast)$$
The same holds for $R^\times$ replaced by any quotient $R^\times/R'^\times$ taken coordinatewise; in particular $T_{2,E}(\mathbb A_D)/T_{2,E}(D)=\prod_{w\in V_E}\mathbb A_D^\times/D^\times$ (this is how "$\mathbb A_D^\times/D^\times$ in place of $D^\times$" in (2) is read, matching kott5 Lemma 6.1(3)).

**(1).** $(\ast)$ with $R=D$; and $H^1(H_v,D^\times)=H^1(\mathrm{Gal}(D/K_v),D^\times)=0$ by Hilbert 90.

**(2).** $(\ast)$ with $R=\mathbb A_D$ and with the quotient $\mathbb A_D^\times/D^\times=C_D$. For vanishing of $H^1$ we need, for each $v$, $H^1(\mathrm{Gal}(D/K_v),\mathbb A_D^\times)=0$ and $H^1(\mathrm{Gal}(D/K_v),C_D)=0$. Both hold for every finite Galois extension $D/K$ of number fields: the first is idelic Hilbert 90 ($H^1(\mathrm{Gal}(D/K),\mathbb A_D^\times)=\bigoplus_{v'}H^1(\mathrm{Gal}(D_{u'}/K_{v'}),D_{u'}^\times)=0$ by Shapiro for $\prod_{u'|v'}D_{u'}^\times$, the vanishing of $H^1$ of unramified units, and local Hilbert 90; Cassels–Fröhlich Ch. VII §7), the second is Tate's theorem $H^1(\mathrm{Gal}(D/K),C_D)=0$ from global class field theory (Cassels–Fröhlich Ch. VII §9). Note it is the decomposition field $K_v$, i.e. the group $\mathrm{Gal}(D/F)_{w(v)}$, that is needed here: the source proof (p.49) prints $\mathrm{Gal}(D/E)_{w(v)}$, which is a typo, since vanishing of $H^1$ on the subgroup $\mathrm{Gal}(D/E)$ does not by itself give vanishing on $H_v$ (inflation–restriction only gives $H^1(H_v/\mathrm{Gal}(D/E),M^{\mathrm{Gal}(D/E)})\hookrightarrow H^1(H_v,M)$). The statement of the general theorems covers $K=K_v$ directly.

**(3).** The degree map $\mathbb Z[V_E]\to\mathbb Z$ has kernel $\mathbb Z[V_E]_0$ (character group of $T_{3,E}$) and free cokernel, so $\mathbb Z[V_E]_0$ is a direct summand as an abelian group and applying $\mathrm{Hom}(-,D^\times)$ gives the exact sequence of $G$-modules
$$0\to D^\times\xrightarrow{\Delta}T_{2,E}(D)\to T_{3,E}(D)\to0,\qquad\Delta(x)=(x)_{w\in V_E}.$$
Its long exact sequence gives $H^1(G,T_{2,E}(D))\to H^1(G,T_{3,E}(D))\to H^2(G,D^\times)\xrightarrow{\Delta_*}H^2(G,T_{2,E}(D))$; the first group is $0$ by (1), so $H^1(G,T_{3,E}(D))=\ker\Delta_*$ and it suffices to show $\Delta_*$ injective. Under $(\ast)$, the $v$-component of $\Delta_*$ is $\mathrm{pr}_{w(v)}\circ\Delta=\mathrm{id}$ after restriction, i.e. it is $\mathrm{res}^G_{H_v}:H^2(G,D^\times)\to H^2(H_v,D^\times)$. Now compose with the map that **uses $u(v)$**: restrict further to $G_{u(v)}\subset H_v$ and push forward along the $G_{u(v)}$-equivariant inclusion $D^\times\hookrightarrow D_{u(v)}^\times$:
$$H^2(H_v,D^\times)\to H^2(G_{u(v)},D^\times_{u(v)})=H^2(\mathrm{Gal}(D_{u(v)}/F_v),D_{u(v)}^\times)=\mathrm{Br}(D_{u(v)}/F_v)\subset\mathrm{Br}(F_v).$$
(The completion of $F$ at $v$ is $F_v$ and $D_{u(v)}/F_v$ is Galois with group $G_{u(v)}$, so the target is a relative Brauer group of $F_v$.) It suffices that the composite $\beta:H^2(G,D^\times)\to\prod_v\mathrm{Br}(D_{u(v)}/F_v)$ is injective. Inflation $H^2(\mathrm{Gal}(D/F),D^\times)\to\mathrm{Br}(F)$ is injective (inflation–restriction in degree 2, using $H^1(\mathrm{Gal}(\bar F/D),\bar F^\times)=0$), and likewise $\mathrm{Br}(D_{u(v)}/F_v)\hookrightarrow\mathrm{Br}(F_v)$. Choosing an embedding $\bar F\hookrightarrow\bar F_v$ extending $D\hookrightarrow D_{u(v)}$, the square (inflation, then $\mathrm{Br}(F)\to\mathrm{Br}(F_v)$) $=$ (the $v$-component of $\beta$, then inflation) commutes by functoriality of restriction/inflation. Hence if $\beta(x)=0$ then $\inf(x)\in\mathrm{Br}(F)$ vanishes in every $\mathrm{Br}(F_v)$, so $\inf(x)=0$ by the Albert–Brauer–Hasse–Noether theorem ($\mathrm{Br}(F)\hookrightarrow\bigoplus_v\mathrm{Br}(F_v)$), so $x=0$. Thus $\Delta_*$ is injective and $H^1(G,T_{3,E}(D))=0$.

**(4), local kernel.** By definition (kott5 p.50) $\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}D_w^\times\subset T_{2,E}(\mathbb A_D)$, with $D_w=D\otimes_EE_w$ and $D_w^\times\subset\mathbb A_D^\times$ (ideles supported above $w$) placed in the $w$-th factor. Since $\sigma\in G$ maps places of $D$ above $w$ to places above $\sigma w$, $\sigma(D_w^\times)=D_{\sigma w}^\times$ and the subgroup is $G$-stable. Grouping by $v\in S$: $\prod_{w|v}D_w^\times\cong\mathrm{Ind}_{H_v}^GD_{w(v)}^\times$ exactly as in Step 0. **Second induction:** $D_{w(v)}^\times=\prod_{u|w(v)}D_u^\times$ as an $H_v$-module; $H_v$ acts transitively on the places $u|w(v)$ (any $\sigma\in G$ with $\sigma u(v)=u$, $u|w(v)$, fixes $w(v)$, so lies in $H_v$; and $G$ is transitive on places of $D$ above $v$), with stabilizer $G_{u(v)}$. Hence $D_{w(v)}^\times\cong\mathrm{Ind}_{G_{u(v)}}^{H_v}D_{u(v)}^\times$, and by transitivity of induction and Shapiro twice,
$$H^i(G,\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})\cong\prod_{v\in S}H^i(G_{u(v)},D_{u(v)}^\times)=\prod_{v\in S}H^i(\mathrm{Gal}(D_{u(v)}/F_v),D_{u(v)}^\times)$$
(kott5 Lemma 6.3(1)). For $i=1$ each factor vanishes by local Hilbert 90 (including archimedean $v$). So $H^1(G,\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=0$.

**(4), global kernel.** $\mathcal E^{\mathrm{glob}}(E/F)^0_D=\{a\in T_{2,E}(\mathbb A_D):\ \pi_w(a)\bmod D^\times\text{ independent of }w\}$, the fibre product $T_{2,E}(\mathbb A_D)\times_{T_{2,E}(\mathbb A_D)/T_{2,E}(D)}\mathbb A_D^\times/D^\times$ (diagonal map on the right factor); it is $G$-stable since the diagonal is. The sequence (6.1),
$$0\to\mathbb A_D^\times\xrightarrow{\Delta}\mathcal E^{\mathrm{glob}}(E/F)^0_D\xrightarrow{p}T_{3,E}(D)\to0,$$
is exact and $G$-equivariant: for $a\in\mathcal E^{\mathrm{glob}}$ choose $c\in\mathbb A_D^\times$ with $a_w=c\,d_w$, $d_w\in D^\times$ for all $w$, and let $p(a)$ be the image of $(d_w)_w\in T_{2,E}(D)$ in $T_{3,E}(D)=T_{2,E}(D)/\Delta(D^\times)$ (from (3)). Changing $c$ to $ce$, $e\in D^\times$, changes $(d_w)$ by $\Delta(e^{-1})$, so $p$ is well defined, and it is clearly a $G$-equivariant homomorphism. $p(a)=0$ iff $(d_w)=\Delta(d)$ iff $a=\Delta(cd)$, so $\ker p=\Delta(\mathbb A_D^\times)$; $p$ is surjective since $T_{2,E}(D)\subset\mathcal E^{\mathrm{glob}}$ (take $c=1$); $\Delta$ is injective, and on the constant tuples $G$ acts by its natural action on $\mathbb A_D^\times$. The long exact sequence for any subgroup $\Gamma\subset G$ gives
$$H^1(\Gamma,\mathbb A_D^\times)\to H^1(\Gamma,\mathcal E^{\mathrm{glob}}(E/F)^0_D)\to H^1(\Gamma,T_{3,E}(D)).$$
For $\Gamma=G$: the left term is $0$ by idelic Hilbert 90 for $D/F$ (as in (2)), the right term is $0$ by (3); hence $H^1(G,\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

For $\Gamma=\mathrm{Gal}(D/E)$: the left term is $0$ by idelic Hilbert 90 for the Galois extension $D/E$. For the right term, $\mathrm{Gal}(D/E)$ acts trivially on $V_E$, so as a $\mathrm{Gal}(D/E)$-module $T_{3,E}(D)=\mathrm{Hom}(\mathbb Z[V_E]_0,D^\times)$ with action only on the values. $\mathbb Z[V_E]_0$ is free abelian with basis $\{w-w_0:w\ne w_0\}$ for a fixed $w_0\in V_E$, so $T_{3,E}(D)\cong\prod_{w\ne w_0}D^\times$ as $\mathrm{Gal}(D/E)$-modules and $H^1(\mathrm{Gal}(D/E),T_{3,E}(D))=\prod H^1(\mathrm{Gal}(D/E),D^\times)=0$ by Hilbert 90. Hence $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$. $\square$

## Notes
Proof rewritten to close referee gaps (a)-(g): decomposition-field correction for Shapiro, explicit Hasse/Brauer step using $u(v)$, $S$ arbitrary, second induction $D_w^\times=\prod_{u|w}D_u^\times$, explicit (6.1) with its maps and long exact sequence, and the $\mathrm{Gal}(D/E)$ case via freeness of $\mathbb Z[V_E]_0$. External inputs: (idelic/local) Hilbert 90, Tate's $H^1(\mathrm{Gal}(D/K),C_D)=0$, Albert–Brauer–Hasse–Noether, injectivity of inflation into Brauer groups.
Source typo (p.49, proof of Lemma 6.1): "the vanishing of $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times/D^\times)$" should read $\mathrm{Gal}(D/F)_{w(v)}$ (the group Shapiro produces). Logged as route `erratum-lemma61-decomposition-group`. Also p.49 writes $D^\times_{u(w)}$ for $D^\times_{u(v)}$.
Source typo (p.50): the second description of $\mathcal E^{\mathrm{glob}}(E/F)^0_D$ says "$\pi_w(a)\bmod E^\times$"; the fibre-product definition on the line above gives $\bmod D^\times$ (for $D=E$ they agree). The proof uses $\bmod D^\times$, matching convention `e_glob`.
Statement reading: item (2) "$\mathbb A_D^\times/D^\times$ in place of $D^\times$" means $T_{2,E}(\mathbb A_D)/T_{2,E}(D)=\prod_w\mathbb A_D^\times/D^\times$ as in kott5 Lemma 6.1(3); $S$ in item (4) is an arbitrary set of places of $F$ (kott5 Lemma 6.3). If a referee finds the Statement too terse on these points, proposal (not applied): add "for any set $S$ of places of $F$" and write $T_{2,E}(\mathbb A_D)/T_{2,E}(D)$ explicitly.
Load-bearing for: transitivity of the $T_{2,E}(\mathbb A_D)$-action on $\mathcal H(E/F)_D$ (needs $H^1(T_{2,E}(\mathbb A_D))=0$), the stabilizer computation (needs $H^1$ of the local and global kernels), and uniqueness of the extensions up to inner automorphism.
Erratum (notation): p.7 says $T_{2,E}$ (resp. $T_{3,E}$) has *cocharacter* group $\mathbb Z[V_E]$ (resp. $\mathbb Z[V_E]_0$). Everything else (p.2-3 'character group', $\pi_w$ 'the character corresponding to $w$', $T_{2,E}(\mathbb A_D)\cong\prod_{w}\mathbb A_D^\times$, $\mathrm{Hom}(T_{3,E},T)=\mathbb Z[V_E]_0\otimes X_*(T)$, contravariance of $\iota^0,\eta^0$) requires *character* group. Logged as a route entry.
