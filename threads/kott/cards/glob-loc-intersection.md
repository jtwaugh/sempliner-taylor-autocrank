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
(kott5 Lemma 6.4, p.53-54.)

**Setup and conventions.** As in the conventions `e_loc`, `e_glob`: $T_{2,E}(\mathbb A_D)=\prod_{w\in V_E}\mathbb A_D^\times$ (component $x_w=\pi_w(x)$), with $\sigma\in\mathrm{Gal}(D/F)$ acting by $\sigma((x_w)_w)=(\sigma x_{\sigma^{-1}w})_w$, where $\sigma$ acts on $\mathbb A_D=D\otimes_F\mathbb A_F$ through the first factor and on $V_E$ through $\sigma|_E\in\mathrm{Gal}(E/F)$. For $w\in V_E$ put $D_w:=D\otimes_E E_w=\prod_{u\in V_D,\,u\mid w}D_u$, and embed $D_w^\times\hookrightarrow\mathbb A_D^\times$ by taking component $1$ at every place $u\nmid w$. Then $\mathcal E^{\mathrm{loc}}(E/F)^0_D=\{x:\ x_w\in D_w^\times\ \forall w\}$ and $\mathcal E^{\mathrm{glob}}(E/F)^0_D=\{x:\ x_w D^\times\in\mathbb A_D^\times/D^\times \text{ independent of } w\}$, where $D^\times\subset\mathbb A_D^\times$ diagonally.

**(1)** Let $w_1\neq w_2$, $a\in D_{w_1}^\times$, $b\in D_{w_2}^\times$ with $aD^\times=bD^\times$, i.e. $d:=a/b\in D^\times$. The sets of places of $D$ above $w_1$ and above $w_2$ are finite, and $D$ has infinitely many places, so there is a place $u_0$ of $D$ above neither; at $u_0$ both $a$ and $b$ have component $1$, so the image of $d$ in $D_{u_0}$ is $1$. Since $D\to D_{u_0}$ is injective, $d=1$, i.e. $a=b$. Now $a=b$ has component $1$ at every place not above $w_1$ (as $a\in D_{w_1}^\times$) and at every place not above $w_2$ (as $b\in D_{w_2}^\times$); every place of $D$ is of one of these two kinds since $w_1\ne w_2$, so $a=b=1$. Thus the images of $D_{w_1}^\times$ and $D_{w_2}^\times$ in $\mathbb A_D^\times/D^\times$ meet only in $1$; more precisely, $D_{w_1}^\times\cap D^\times D_{w_2}^\times=\{1\}$ inside $\mathbb A_D^\times$.

Now let $x\in\mathcal E^{\mathrm{glob}}(E/F)^0_D\cap\mathcal E^{\mathrm{loc}}(E/F)^0_D$ and fix $w\in V_E$. Choose $w'\in V_E$, $w'\ne w$ ($V_E$ is infinite). Then $x_w\in D_w^\times$, $x_{w'}\in D_{w'}^\times$ and $x_wD^\times=x_{w'}D^\times$ (glob condition), so by the previous paragraph $x_w=x_{w'}=1$. (Equivalently: $x_w\in D_w^\times\cap D^\times D_{w'}^\times=\{1\}$.) As $w$ was arbitrary, $x=1$.

**Galois stability.** Both subgroups are $\mathrm{Gal}(D/F)$-stable. For $\sigma\in\mathrm{Gal}(D/F)$ and $u\in V_D$, $\sigma$ maps $D_u$ isomorphically onto $D_{\sigma u}$, and $u\mid w$ iff $\sigma u\mid\sigma w$; hence $\sigma(D_{w'}^\times)=D_{\sigma w'}^\times$ inside $\mathbb A_D^\times$ (components $1$ off the places above $w'$ go to components $1$ off the places above $\sigma w'$), in particular $\sigma(D_{\sigma^{-1}w}^\times)=D_w^\times$. So if $x\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$, the $w$-component $\sigma x_{\sigma^{-1}w}$ of $\sigma x$ lies in $\sigma(D_{\sigma^{-1}w}^\times)=D_w^\times$, i.e. $\sigma x\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$. If $x\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$ with $x_wD^\times=cD^\times$ for all $w$, then, as $\sigma(D^\times)=D^\times$, the $w$-component of $\sigma x$ satisfies $\sigma x_{\sigma^{-1}w}D^\times=\sigma(c)D^\times$ for all $w$, independent of $w$; so $\sigma x\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$.

**(2)** Let $t\in\mathcal E^{\mathrm{glob}}(E/F)^0_D$, $s\in\mathcal E^{\mathrm{loc}}(E/F)^0_D$ with $st\in T_{2,E}(\mathbb A_F)=T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}$. For $\sigma\in\mathrm{Gal}(D/F)$, $\sigma$ acts by a group automorphism of the abelian group $T_{2,E}(\mathbb A_D)$, so $\sigma(s)\sigma(t)=\sigma(st)=st$, i.e. $\sigma(t)\,t^{-1}=s\,\sigma(s)^{-1}$. By Galois stability and since both are subgroups, the left side lies in $\mathcal E^{\mathrm{glob}}(E/F)^0_D$ and the right side in $\mathcal E^{\mathrm{loc}}(E/F)^0_D$; by (1) their intersection is $\{1\}$, so $\sigma(t)=t$ and $\sigma(s)=s$. As $\sigma$ was arbitrary, $s,t\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}=T_{2,E}(\mathbb A_F)$. (This replaces kott5's detour through $\bar t\in(\mathbb A_D^\times/D^\times)^{\mathrm{Gal}}$ and a lift to $\mathbb A_F^\times$, which would need Hilbert 90 $H^1(\mathrm{Gal}(D/F),D^\times)=0$; the direct argument needs no cohomology.)

## Notes
Faithful paraphrase; I filled in a slightly more explicit justification of $D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ (inside $\mathbb A_D^\times$ a global unit equal to 1 at all places outside $w_1,w_2$ is 1). Not checked computationally on the adelic side; the *abstract role* of (2) (uniqueness of $\gamma$ in Corollary 6.5) is tested in `torsor_model.py`, which shows that when the analogue of (2) fails (glob = loc kernel) $\gamma$ is no longer unique.

Repair after referee GAP (gaps a-d): Part (2) now uses the direct argument $\sigma(t)/t=s/\sigma(s)\in\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}=\{1\}$ instead of the source's lift through $\mathbb A_F^\times/F^\times$ (which silently uses Hilbert 90); Galois stability of both kernels is proved explicitly; indices follow $\sigma((x_w))=(\sigma x_{\sigma^{-1}w})$; $D_w:=D\otimes_E E_w$ is defined and the last step of (1) spelled out. No computational check bound: the content is a short adelic argument with no finite model that would add real evidence.
