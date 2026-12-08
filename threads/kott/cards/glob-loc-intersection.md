+++
title = "The global and local kernels meet trivially inside the adelic pro-torus"
lifecycle = "active"
deps = []
conventions = [
    "e_loc",
    "e_glob",
]
sources = ["kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4"]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be finite Galois. (1) For places $w_1\ne w_2$ of $E$ the images of $D_{w_1}^\times$ and $D_{w_2}^\times$ in $\mathbb A_D^\times/D^\times$ meet trivially; hence $\mathcal E^{\mathrm{glob}}(E/F)^0_D\cap\mathcal E^{\mathrm{loc}}(E/F)^0_D=\{1\}$ in $T_{2,E}(\mathbb A_D)$. (2) If $t\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$, $s\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$ and $st\in T_{2,E}(\mathbb A_F)$ ($=T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}$), then $s,t\in T_{2,E}(\mathbb A_F)$.

## Proof
(kott5 Lemma 6.4, p.53-54.) **Setup.** Points of $T_{2,E}(\mathbb A_D)$ are tuples $x=(x_w)_{w\in V_E}$ with $x_w\in\mathbb A_D^\times$. For a place $w$ of $E$ put $D_w=D\otimes_EE_w=\prod_{v\mid w}D_v$, so $D_w^\times\subset\mathbb A_D^\times$ is the subgroup of ideles with component $1$ at every place $v$ of $D$ not above $w$. Then $\mathcal E^{\mathrm{loc}}(E/F)^0_D=\{x: x_w\in D_w^\times\ \forall w\}$ and $\mathcal E^{\mathrm{glob}}(E/F)^0_D=\{x:$ the classes $\bar x_w\in\mathbb A_D^\times/D^\times$ are independent of $w\}$. $\mathrm{Gal}(D/F)$ acts by $\sigma(x)_w=\sigma(x_{\sigma^{-1}w})$, where $\sigma$ permutes the places of $D$ (and of $E$, $E/F$ being Galois) by $\sigma(D_v)=D_{\sigma v}$.

**Stability.** (i) $\sigma(D_{\sigma^{-1}w})=D_w$: $\sigma$ maps the places of $D$ above $\sigma^{-1}w$ bijectively onto those above $w$. Hence if $x\in\mathcal E^{\mathrm{loc},0}$ then $\sigma(x)_w=\sigma(x_{\sigma^{-1}w})\in\sigma(D_{\sigma^{-1}w}^\times)=D_w^\times$, so $\mathcal E^{\mathrm{loc},0}$ is $\mathrm{Gal}(D/F)$-stable. (ii) $\sigma$ preserves $D^\times$, so acts on $\mathbb A_D^\times/D^\times$; if $x\in\mathcal E^{\mathrm{glob},0}$ with common class $\bar a$, then the class of $\sigma(x)_w$ is $\sigma(\bar x_{\sigma^{-1}w})=\sigma(\bar a)$, independent of $w$. So $\mathcal E^{\mathrm{glob},0}$ is stable. Both are subgroups.

**(1)** Let $w_1\ne w_2$ and $t_i\in D_{w_i}^\times$ with the same class mod $D^\times$. Then $d=t_1/t_2\in D^\times$ has component $1$ at every place $v$ of $D$ not above $w_1$ or $w_2$. Such $v$ exists (e.g. above a third place of $E$), and $d$ is the diagonal image of an element of $D$, so $d=1$. Thus $t_1=t_2$; as $t_1$ is $1$ away from $w_1$ and $t_2$ is $1$ away from $w_2$ (the places above $w_1,w_2$ are disjoint), $t_1=t_2=1$. So the images meet trivially. Now let $x\in\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}$. Fix $w$ and pick $w'\ne w$. The common class $\bar a=\bar x_w=\bar x_{w'}$ lies in the images of $D_w^\times$ and $D_{w'}^\times$, hence is trivial. So $x_w\in D^\times\cap D_w^\times$; an element of $D^\times$ lying in $D_w^\times$ is $1$ at some place $v$ of $D$ not above $w$, hence equals $1$. Thus $x_w=1$ for all $w$, i.e. $x=1$.

**(2)** Let $t,s$ be as stated and $\sigma\in\mathrm{Gal}(D/F)$. Since $st\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}$, $\sigma(s)\sigma(t)=st$, so $\sigma(t)/t=s/\sigma(s)$. By stability the left side lies in $\mathcal E^{\mathrm{glob},0}$ and the right side in $\mathcal E^{\mathrm{loc},0}$; by (1) both equal $1$. Hence $\sigma t=t$ and $\sigma s=s$ for all $\sigma$, i.e. $s,t\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}=T_{2,E}(\mathbb A_F)$. (No Hilbert 90 is needed.)

## Notes
Faithful paraphrase; I filled in a slightly more explicit justification of $D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ (inside $\mathbb A_D^\times$ a global unit equal to 1 at all places outside $w_1,w_2$ is 1). Not checked computationally on the adelic side; the *abstract role* of (2) (uniqueness of $\gamma$ in Corollary 6.5) is tested in `torsor_model.py`, which shows that when the analogue of (2) fails (glob = loc kernel) $\gamma$ is no longer unique.
