+++
title = "Section 7.1 algebraicity conditions N_S and local decomposition of E-loc cohomology"
pages = "68-70"
status = "draft"
+++

7.1. **Algebraic cohomology.** We will be concerned with the following algebraicity conditions:
(1) For the algebraic cohomology of $\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a}$ we will use the algebraicity conditions
$$\mathcal N_S=\{(\nu_w)_{w\in S_E}:\ \nu_w\in X_*(G)(D_w)\text{ and }\nu_w=1\text{ for all but finitely many }w\}$$
and
$$\mathcal N_{S,\mathrm{basic}}=\{(\nu_w)\in\mathcal N_S:\ \nu_w\text{ factors through }Z(G)\ \forall w\in S_E\}.$$
(2) For the algebraic cohomology of $\mathcal E_2(E/F)_{D,\mathfrak a}$ we will use the algebraicity conditions
$$\mathcal N=\{\nu\in\mathrm{Hom}(T_{2,E},G)(\mathbb A_D):\ \nu\text{ is }G(\mathbb A_D)\text{-conjugate to an element of }\mathrm{Hom}(T_{2,E},G)(D)\}$$
and $\mathcal N_{\mathrm{basic}}=\mathrm{Hom}(T_{2,E},Z(G))(D)$.
(3) For the algebraic cohomology of $W_{E_w/F_v,D_u,\mathfrak a}$ we will use the algebraicity conditions $\mathcal N_S=X_*(G)(D_u)$ and $\mathcal N_{S,\mathrm{basic}}=X_*(Z(G))(D_u)$.
[(4) $\mathcal E^{\mathrm{glob}}$: same as (2). (5) $\mathcal E_3$: $\mathcal N=\mathrm{Hom}(T_{3,E},G)(D)$.]
[...] (1) For $\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a}$ we will use $A_D=\mathbb A_{D,S}$. [...] (3) For $W_{E_w/F_v,D_u,\mathfrak a}$ we will use $A_D=D_u$. [...]

[p.69] We have a canonical isomorphism $H^1_{\mathrm{alg}}(W_{E_w/F_v,D_u,\mathfrak a},G(D_u))\cong H^1_{\mathrm{alg}}(W_{E_w/F_v,D_u},G(D_u))$ preserving basic subsets and products.

**Lemma 7.1.** *In each case $\nu$ is determined by $\overline\nu$.*

[...] If $S'\supset S$ then there are natural maps
$$Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))\longrightarrow Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S',\mathfrak a},G(\mathbb A_{D,S'}))\xrightarrow{\mathrm{res}_S}Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))$$
with composite the identity. The first arises from functoriality B of section 4 and the natural maps $\mathcal E^{\mathrm{loc}}(E/F)_{D,S',\mathfrak a}\twoheadrightarrow\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a}$ and $G(\mathbb A_{D,S})\hookrightarrow G(\mathbb A_{D,S'})$ and $\mathcal N_S\hookrightarrow\mathcal N_{S'}$. The second arises from functoriality C of section 4 and the maps $\mathcal E^{\mathrm{loc}}(E/F)_{D,S',\mathfrak a}\twoheadrightarrow\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a}$ and $G(\mathbb A_{D,S'})\twoheadrightarrow G(\mathbb A_{D,S})$ and $\mathcal N_{S'}\twoheadrightarrow\mathcal N_S$. These maps are functorial in $G$, preserve basic subsets, commute with products and pass to cohomology. They give rise to isomorphisms
$$Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))\xrightarrow{\sim}{\prod_{v\in S}}'Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v))$$
and
$$H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))\xrightarrow{\sim}{\prod_{v\in S}}'H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v))$$
[p.70] where the product is restricted with respect to the subsets (defined for almost all $v$) $Z^1(\mathrm{Gal}(D/F),G(\mathcal O_{D,v}))$ and $H^1(\mathrm{Gal}(D/F),G(\mathcal O_{D,v}))$ respectively. These isomorphisms preserve basic subsets. If $G$ is connected, the right hand side of the second of these isomorphisms becomes simply $\oplus_{v\in S}H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v))$. (See the corollary to theorem 6.8 of [PR].)

If $u|w|v\in S$ are place of $D$, $E$ and $F$ respectively, then we get a map
$$\mathrm{res}_u:Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))\longrightarrow Z^1_{X_*(G)(D_w)}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a}|_{\mathrm{Gal}(D/F)_u},G(\mathbb A_{D,S}))\longrightarrow Z^1_{\mathrm{alg}}(W_{E_w/F_v,D_u,\mathfrak a},G(D_u)),$$
the first map coming from functoriality B and the second functoriality C of section 4. This map is functorial in $G$, preserves basic subsets, commutes with products and passes to cohomology. It follows from lemma 4.1 that
$$\mathrm{res}_u:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v)\xrightarrow{\sim}H^1_{\mathrm{alg}}(W_{E_w/F_v,D_u,\mathfrak a},G(D_u)),$$
and similarly for basic subsets.

Note that $\mathrm{res}_{\sigma u}=\sigma_*\circ\mathrm{res}_u$. We deduce that if $D^0_v/E^0_v/F_v$ are finite extensions abstractly isomorphic to $D_u/E_w/F_v$ for any, and hence all, $u|w|v\in S$, then we obtain a natural map
$$\mathrm{res}_{D^0_v/F_v}:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S},G(\mathbb A_{D,S}))\longrightarrow H^1_{\mathrm{alg}}(W_{E^0_v/F_v,D_u},G(D^0_v)),$$
defined as $\tau_*\circ\mathrm{res}_u$ for any $u|w|v$ and any $\tau:D_u\xrightarrow{\sim}D^0_v$ over $F_v$. (The point being that $\mathrm{res}_{D^0_u/F_v}$ does not depend on the choice of $u$ or $\tau$.) This is functorial in $G$, preserves basic subsets, commutes with products and is an isomorphism if $S=\{v\}$. If $G$ is connected, then
$$H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S},G(\mathbb A_{D,S}))\xrightarrow{\sim}\bigoplus_{v\in S}H^1_{\mathrm{alg}}(W_{E^0_v/F_v,D^0_v},G(D^0_v)).$$
The composite
$$\mathrm{res}_{E^0_v/F_v}\circ\mathrm{loc}:H^1_{\mathrm{alg}}(\mathcal E_3(E/F),G(E))\longrightarrow H^1_{\mathrm{alg}}(W_{E^0_v/F_v},G(E^0_v))$$
coincides with the localization map defined by Kottwitz in [K].
