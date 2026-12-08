+++
title = "Local components of adelic algebraic cohomology and choice-free restriction maps"
lifecycle = "active"
deps = [
    "zt-transport-and-loc-twist",
    "t2-t3-h1-vanishing",
]
conventions = [
    "e_loc",
    "weil_a",
    "zalg",
]
sources = []
checks = []
+++

## Statement
For finite Galois $D\supset E\supset F$, $\mathfrak a\in\mathcal H(E/F)_D$ and a linear algebraic group $G$: the restriction maps induce isomorphisms $Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,S,\mathfrak a},G(\mathbb A_{D,S}))\cong\prod'_{v\in S}Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v))$ and on $H^1_{\mathrm{alg}}$ (restricted products w.r.t. $Z^1$/$H^1(\mathrm{Gal}(D/F),G(\mathcal O_{D,v}))$; direct sum if $G$ connected), and $\mathrm{res}_u:H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/F)_{D,\{v\},\mathfrak a},G(D_v))\xrightarrow{\sim}H^1_{\mathrm{alg}}(W_{E_w/F_v,D_u,\mathfrak a},G(D_u))$ for $u|w|v$, all preserving basic subsets. Moreover $\mathrm{res}_{\sigma u}=\sigma_*\circ\mathrm{res}_u$, so for any $D'_v/E'_v/F_v$ abstractly isomorphic to $D_u/E_w/F_v$ there is a choice-free map $\mathrm{res}_{D'_v/F_v}=\tau_*\circ\mathrm{res}_u$ (independent of $u$ and of $\tau:D_u\xrightarrow{\sim}D'_v$), and $\mathrm{res}_{E'_v/F_v}\circ\mathrm{loc}$ is Kottwitz's localization map.

## Proof
(kott5 §2.2 p.13-15; §7.1 p.69-70.) The product decomposition comes from $\mathcal E^{\mathrm{loc},0}_{D,S}=\prod_{w\in V_{E,S}}D_w^\times$ and the class $[\alpha^{\mathrm{loc}}_{E/F,D,S}]$ being the product of local classes (Lemma 6.3(3)); cocycles are determined place by place, with integrality at almost all places (restricted product; for connected $G$, Lang's theorem makes unramified $H^1$ trivial — corollary to Thm 6.8 of Platonov-Rapinchuk). The isomorphism $\mathrm{res}_u$ is Lemma 4.1 (Shapiro for algebraic cohomology, from Kottwitz [K] 12.10) applied to $\mathcal E^{\mathrm{loc}}_{D,\{v\}}$ being induced from $\mathrm{Gal}(D/F)_u$. Independence of choices: different $u$ are Galois conjugate and $\mathrm{res}_{\sigma u}=\sigma_*\mathrm{res}_u$; different $\tau$ differ by $\mathrm{Gal}(D_u/F_v)$, which acts trivially on cohomology (inner); compatibility with Kottwitz's localization is by construction.

## Notes
Faithful paraphrase at the level of structure; I did not re-verify Lemma 4.1 or the identification with Kottwitz's localization. p.15 typo: the map is named $\mathrm{res}_{E_v^0/\mathbb Q_v}$ though the base is $F_v$.
This is the 'local-global compatibility' backbone: adelic algebraic cohomology is the restricted product of local Kottwitz sets, choice-free after passing to cohomology.
