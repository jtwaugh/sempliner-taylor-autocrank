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
(kott5 Lemma 6.4, p.53-54.) (1) If $t_i\in D_{w_i}^\times$ have the same image mod $D^\times$ then $t_1/t_2\in D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ (an element of $D^\times$ whose components at all places of $D$ outside those above $w_1,w_2$ equal $1$ is $1$), so $t_1=t_2=1$. Hence an element of $\mathcal E^{\mathrm{loc},0}$ (components in $D_w^\times$ at the $w$-copy) whose components all agree mod $D^\times$ is trivial. (2) Write $\bar t$ for the common image of the $t_w$ in $\mathbb A_D^\times/D^\times$; Galois invariance of $st$ gives ${}^\sigma t_{\sigma^{-1}w}\equiv t_w$ mod $D_w^\times$, so by (1) ${}^\sigma\bar t=\bar t$, i.e. $\bar t\in\mathbb A_F^\times/F^\times$; write $t_w=t_0t'_w$ with $t_0\in\mathbb A_F^\times$, $t'_w\in D^\times$; then ${}^\sigma(t'_w)/(t'_w)=(s_w)/{}^\sigma(s_w)\in\prod_wD^\times\cap\prod_wD_w^\times$, which is trivial, so both are invariant.

## Notes
Faithful paraphrase; I filled in a slightly more explicit justification of $D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ (inside $\mathbb A_D^\times$ a global unit equal to 1 at all places outside $w_1,w_2$ is 1). Not checked computationally on the adelic side; the *abstract role* of (2) (uniqueness of $\gamma$ in Corollary 6.5) is tested in `torsor_model.py`, which shows that when the analogue of (2) fails (glob = loc kernel) $\gamma$ is no longer unique.
