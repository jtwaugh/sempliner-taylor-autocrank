+++
title = "Decomposition-group maps theta_u, theta_rho and the embedding of Gal(E^ab D/F) into W_{E^ab/F,D}/Delta_E"
pages = "33,34,59,60,78"
status = "draft"
+++

[p.33] If $u$ is a place of $\overline F$ then there is a continuous homomorphism
$$\theta_u:W_{\overline F_u/F_u}\longrightarrow W_{\overline F/F}$$
such that
- $\varphi_{\overline F/F}\circ\theta_u$ equals the composite of $\varphi_{\overline F_u/F_u}$ with the inverse of the canonical map $\mathrm{Gal}(\overline F/F)_u\xrightarrow\sim\mathrm{Gal}(\overline F_u/F_u)$;
- and, for $E$ a finite intermediate field, $\theta_u\circ r_{E_u}$ equals the composite of $r_E$ with the canonical map $E_u^\times\to\mathbb A_E^\times/E^\times$.

The map $\theta_u$ is determined up to conjugation by an element of $W_{\overline F/\overline F}$. [...]
If $v$ is a place of $F$ and if $\rho:\overline F\to\overline F_v$ is $F$-linear, then we define
$$\theta_\rho=\theta_{u(\overline F,\rho)}\circ\rho^*:W_{\overline F_v/F_v}\longrightarrow W_{\overline F/F}$$
(where $\rho^*:W_{\overline F_v/F_v}\xrightarrow\sim W_{\overline F_{u(\overline F,\rho)}/F_v}$). [...]

[p.34] We get an induced map
$$\theta_\rho:W_{(\rho(E)F_v)^{\mathrm{ab}}/F_v}\longrightarrow W_{E^{\mathrm{ab}}/F},$$
defined up to conjugation by an element of $\Delta_E$. Up to this ambiguity, it only depends $\rho|_{E^{\mathrm{ab}}}$.

[p.59, §6.3] Fix an $F$-linear embedding $\rho:E\hookrightarrow\overline F_v$. We define
$$W_{(EF_v)^{\mathrm{ab}}/F_v,\rho,D}=(D^\times_{w(\rho)}\rtimes(W_{(EF_v)^{\mathrm{ab}}/F_v}\times_{\mathrm{Gal}(E/F)}\mathrm{Gal}(D/F)))/E^\times_{w(\rho)}$$
where:
- $W_{(EF_v)^{\mathrm{ab}}/F_v}\twoheadrightarrow\mathrm{Gal}(E/F)_{w(\rho)}$ is the composition of $W_{(EF_v)^{\mathrm{ab}}/F_v}\twoheadrightarrow\mathrm{Gal}(EF_v/F_v)$ with the inverse of the isomorphism $\mathrm{Gal}(E/F)_{w(\rho)}\xrightarrow\sim\mathrm{Gal}((EF_v)/F_v)$ induced by $\rho$.
- $W_{(EF_v)^{\mathrm{ab}}/F_v}\times_{\mathrm{Gal}(E/F)_{w(\rho)}}\mathrm{Gal}(D/F)_{w(\rho)}$ acts on $D^\times_{w(\rho)}$ via its projection to $\mathrm{Gal}(D/F)_{w(\rho)}\subset\mathrm{Gal}(D/F)$.
- The map $E^\times_{w(\rho)}\to D^\times_{w(\rho)}\rtimes(W_{(EF_v)^{\mathrm{ab}}/F_v}\times_{\mathrm{Gal}(E/F)_{w(\rho)}}\mathrm{Gal}(D/F)_{w(\rho)})$ sends $a$ to $(a^{-1},(r_{EF_v}(\rho(a)),1))$.

It fits into an exact sequence $(0)\to D^\times_{w(\rho)}\to W_{(EF_v)^{\mathrm{ab}}/F_v,\rho,D}\to\mathrm{Gal}(D/F)_{w(\rho)}\to(0)$ [...]

[p.60] If $\rho:E^{\mathrm{ab}}\hookrightarrow\overline F_v$ is $F$-linear, then there is a natural map
$$\theta_\rho:W_{(EF_v)^{\mathrm{ab}}/F_v,\rho|_E,D}\longrightarrow W_{E^{\mathrm{ab}}/F,D}=(\mathbb A_D^\times/D^\times\rtimes W_{E^{\mathrm{ab}}/F}|_{\mathrm{Gal}(D/F)})/(\mathbb A_E^\times/E^\times),\qquad[(a,(\tau_1,\tau_2))]\longmapsto[(a,(\theta_\rho(\tau_1),\tau_2))],$$
which is canonical up to composition with conjugation with an element of $\Delta_E$.

[p.78, Lemma 8.2(3)] (In the last term we think of
$$\sigma\in\mathrm{Gal}(E^{\mathrm{ab}}D/F)\hookrightarrow\mathrm{Gal}(E^{\mathrm{ab}}/F)\times_{\mathrm{Gal}(E/F)}\mathrm{Gal}(D/F)\hookrightarrow W_{E^{\mathrm{ab}}/F,D}/\Delta_E.)$$
