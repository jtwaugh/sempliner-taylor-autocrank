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

**Conventions.** Write $C_D:=\mathbb A_D^\times/D^\times$ and $[x]$ for the class of $x\in\mathbb A_D^\times$. For $w\in V_E$ put $D_w:=D\otimes_E E_w\cong\prod_{v\mid w}D_v$ and $D_w^\times=\prod_{v\mid w}D_v^\times\subset\mathbb A_D^\times$ (components $1$ outside the places $v$ of $D$ above $w$). $T_{2,E}(\mathbb A_D)$ is the restricted product $\prod'_wD_w^\times$, $\pi_w(x)=x_w$ is the $w$-component, and $\mathrm{Gal}(D/F)$ acts by $\sigma((x_w)_w)=(\sigma x_{\sigma^{-1}w})_w$, where $\sigma$ acts on $\mathbb A_D^\times$ componentwise and maps $D_v$ isomorphically onto $D_{\sigma v}$; hence $\sigma(D_{\sigma^{-1}w}^\times)=D_w^\times$, and $\sigma(D^\times)=D^\times$. Thus $\mathcal E^{\mathrm{loc},0}=\prod_wD_w^\times$ and $\mathcal E^{\mathrm{glob},0}=\{x:[x_w]\text{ independent of }w\}$. Both are subgroups: $x\mapsto([x_w]-[x_{w_0}])_w$ is a homomorphism into $C_D^{V_E}$ (for $\mathcal E^{\mathrm{glob},0}$), and $\mathcal E^{\mathrm{loc},0}$ is a product of subgroups.

**Lemma A.** If $d\in D^\times$ and $d_v=1$ for all but finitely many places $v$ of $D$, then $d=1$. Indeed $d_v=1$ means $v(d-1)>0$, and a nonzero element of $D$ has only finitely many places with positive valuation, so $d-1=0$.

Since $D_w^\times$ and $D_{w_1}^\times D_{w_2}^\times$ have components $1$ outside the finitely many places above $w$ (resp. $w_1,w_2$), Lemma A gives
$$D^\times\cap D_w^\times=\{1\},\qquad D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}\quad(w_1\ne w_2).\tag{A}$$

**(1).** Let $a\in D_{w_1}^\times$, $b\in D_{w_2}^\times$ with $[a]=[b]$. Then $ab^{-1}\in D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ by (A), so $a=b$. The components of $b$ at places above $w_1$ are $1$, so $a$ has all components $1$ there; the components of $a$ elsewhere are $1$ too. Hence $a=1$: the images of $D_{w_1}^\times$ and $D_{w_2}^\times$ in $C_D$ meet trivially.

Now let $x\in\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}$. Then $x_w\in D_w^\times$ for all $w$ and $[x_w]=c$ is independent of $w$. Since $V_E$ is infinite, pick $w_1\neq w_2$; then $c=[x_{w_1}]=[x_{w_2}]$ lies in both images, so $c=1$. Thus $x_w\in D^\times\cap D_w^\times=\{1\}$ by (A) for every $w$, so $x=1$. Hence $\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}=\{1\}$.

**(2).** Galois-stability (needed here): both $\mathcal E^{\mathrm{loc},0}$ and $\mathcal E^{\mathrm{glob},0}$ are $\mathrm{Gal}(D/F)$-stable. For $x\in\mathcal E^{\mathrm{loc},0}$, $(\sigma x)_w=\sigma(x_{\sigma^{-1}w})\in\sigma(D_{\sigma^{-1}w}^\times)=D_w^\times$. For $x\in\mathcal E^{\mathrm{glob},0}$ with common class $c$, $[(\sigma x)_w]=[\sigma(x_{\sigma^{-1}w})]=\sigma(c)$ (because $\sigma(D^\times)=D^\times$ induces an action on $C_D$), which is independent of $w$.

Now let $t\in\mathcal E^{\mathrm{glob},0}$, $s\in\mathcal E^{\mathrm{loc},0}$ with $g:=st\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}$. Fix $\sigma\in\mathrm{Gal}(D/F)$. Applying $\sigma$ (a group automorphism of $T_{2,E}(\mathbb A_D)$) to $st=g$ and using $\sigma g=g$ gives $\sigma(s)\sigma(t)=st$, i.e.
$$\frac{\sigma(t)}{t}=\frac{s}{\sigma(s)}.$$
By Galois-stability, $\sigma(t)\in\mathcal E^{\mathrm{glob},0}$, so $\sigma(t)/t\in\mathcal E^{\mathrm{glob},0}$; likewise $s/\sigma(s)\in\mathcal E^{\mathrm{loc},0}$. So this common element lies in $\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}=\{1\}$ by (1). Hence $\sigma(t)=t$ and $\sigma(s)=s$. As $\sigma$ was arbitrary, $s,t\in T_{2,E}(\mathbb A_D)^{\mathrm{Gal}(D/F)}=T_{2,E}(\mathbb A_F)$. $\blacksquare$

No Hilbert 90 is needed: the argument uses only (1) and the Galois-stability of the two subgroups.

## Notes
Faithful paraphrase; I filled in a slightly more explicit justification of $D^\times\cap D_{w_1}^\times D_{w_2}^\times=\{1\}$ (inside $\mathbb A_D^\times$ a global unit equal to 1 at all places outside $w_1,w_2$ is 1). Not checked computationally on the adelic side; the *abstract role* of (2) (uniqueness of $\gamma$ in Corollary 6.5) is tested in `torsor_model.py`, which shows that when the analogue of (2) fails (glob = loc kernel) $\gamma$ is no longer unique.

Revision (gap repair): the proof of (2) now uses the direct argument $\sigma(t)/t=s/\sigma(s)\in\mathcal E^{\mathrm{glob},0}\cap\mathcal E^{\mathrm{loc},0}=\{1\}$, with Galois-stability of both subgroups proved in the Proof; the earlier detour through $\mathbb A_F^\times/F^\times$ and Hilbert 90 is removed. Statement unchanged.
