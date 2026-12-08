+++
title = "Cocharacter and h-morphism formulations of Shimura data agree"
lifecycle = "active"
deps = []
conventions = [
    "shimura_datum",
    "h_mu",
    "compactifying",
]
sources = ["shim2#section-3-1-shimura-datum-via-cocharacters-and"]

[[checks]]
id = "real_groups"
kind = "falsification"
path = "checks/shimura_datum_real_groups.py"
runner = "py"
fresh_checker = false
description = ""

[[checks]]
id = "real_h_converse"
kind = "falsification"
path = "checks/mu_h_from_real_h.py"
runner = "py"
fresh_checker = false
description = "Start from real h on GL2, GSp4, U(2,1); extract mu_h, verify h_C=(mu_h,c-mu_h), basic, round trip; negative controls."
+++

## Statement

Let $G/\mathbb Q$ be reductive and $Y$ a $G(\mathbb R)$-conjugacy class of cocharacters $\mu:\mathbb G_{m,\mathbb C}\to G_{\mathbb C}$ which is *compactifying* (basic, and $\mathrm{ad}\,\mu(-1)$ is a Cartan involution of $G^{\mathrm{ad}}_{\mathbb R}$) and *minuscule* (weights of $\mathrm{ad}\circ\mu$ on $\mathrm{Lie}\,G^{\mathrm{ad}}_{\mathbb C}$ lie in $\{-1,0,1\}$). Identify $\mathbb S_{\mathbb C}=\mathbb G_m^2$ via $z\otimes w\mapsto(zw,\bar z w)$ and put $h_\mu(z)=\mu(z)\cdot{}^c\mu(\bar z)$. Then $\mu\mapsto h_\mu$ is a bijection from such $Y$ onto $G(\mathbb R)$-classes $X$ of $h:\mathbb S\to G_{\mathbb R}$ satisfying Deligne's axioms (characters of $\mathrm{ad}\circ h_{\mathbb C}$ in $\{(1,-1),(0,0),(-1,1)\}$; $\mathrm{ad}\,h(i)$ a Cartan involution of $G^{\mathrm{ad}}_{\mathbb R}$), with inverse $h\mapsto\mu_h=h_{\mathbb C}|_{\text{first factor}}$, and $\mathrm{ad}\,h_\mu(i)=\mathrm{ad}\,\mu(-1)$. No condition that $G^{\mathrm{ad}}$ has no $\mathbb Q$-factor with compact real points (NCF) is imposed.

## Proof

(Paper p.31-32, §3.1.) Throughout $G$ is connected reductive (convention `shimura_datum`), so $\ker(\mathrm{ad})=Z(G)$. Write ${}^c\mu(z)=c(\mu(\bar z))$ for $c$ complex conjugation on $G(\mathbb C)$. The real structure on $\mathbb S_{\mathbb C}=\mathbb G_m^2$ is the base-change one, acting on the second tensor factor: $z\otimes w\mapsto z\otimes\bar w$, i.e. $(zw,\bar zw)\mapsto(z\bar w,\bar z\bar w)$, i.e. $\rho(x,y)=(\bar y,\bar x)$. A morphism $f:\mathbb G_m^2\to G_{\mathbb C}$ descends to $\mathbb R$ iff $f\circ\rho=c\circ f$, and the descent is unique (a morphism of $\mathbb R$-schemes is determined by its base change to $\mathbb C$, by faithfully flat descent).

**(A) $\mu\mapsto h_\mu$.** Since $\mu$ is basic, $\mu\cdot{}^c\mu$ is central, so $\mu$ and ${}^c\mu$ commute and $h_{\mathbb C}(x,y)=\mu(x)\,{}^c\mu(y)$ is a homomorphism $\mathbb G_m^2\to G_{\mathbb C}$. It is $\rho$-equivariant: $h_{\mathbb C}(\bar y,\bar x)=\mu(\bar y)\,{}^c\mu(\bar x)=c({}^c\mu(y))\,c(\mu(x))=c(h_{\mathbb C}(x,y))$, using that the factors commute and $c({}^c\mu(y))=\mu(\bar y)$. Hence it descends to $h_\mu:\mathbb S\to G_{\mathbb R}$, and on $\mathbb S(\mathbb R)=\mathbb C^\times\ni z\leftrightarrow(z,\bar z)$ one gets $h_\mu(z)=\mu(z)\,{}^c\mu(\bar z)$. The characters of $\mathrm{ad}\circ h_{\mathbb C}$ are $(a,b)$ with $a$ a weight of $\mathrm{ad}\circ\mu$ and $b=-a$ (because $\mu\cdot{}^c\mu$ is central, $\mathrm{ad}\,{}^c\mu=(\mathrm{ad}\,\mu)^{-1}$); minuscule gives axiom (1). On $\mathbb G_m^2$, $z=i$ corresponds to $(i,-i)$, so $h(i)=\mu(i)\,{}^c\mu(-i)=\mu(-1)\cdot(\mu\,{}^c\mu)(-i)$, whence $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu(-1)$; the Cartan condition (2) transfers.

**(B) $h\mapsto\mu_h$: identification $h_{\mathbb C}=(\mu_h,{}^c\mu_h)$.** Let $h:\mathbb S\to G_{\mathbb R}$ be any morphism over $\mathbb R$ and put $\mu_h(x)=h_{\mathbb C}(x,1)$, $\nu(y)=h_{\mathbb C}(1,y)$. As $\mathbb G_m^2$ is commutative, $\mu_h,\nu$ commute and $h_{\mathbb C}(x,y)=\mu_h(x)\nu(y)$. Reality $h_{\mathbb C}\circ\rho=c\circ h_{\mathbb C}$ evaluated at $(x,1)$ gives $h_{\mathbb C}(1,\bar x)=c(h_{\mathbb C}(x,1))$, i.e. $\nu(\bar x)=c(\mu_h(x))$, i.e. $\nu(y)=c(\mu_h(\bar y))={}^c\mu_h(y)$. So $h_{\mathbb C}=(\mu_h,{}^c\mu_h)$ (in particular $\mu_h$ is the unique cocharacter with this property: it is determined by $h_{\mathbb C}$).

**(C) Properties of $\mu_h$ under Deligne's axioms.** $h|_{\mathbb G_m}=w_h$ has $w_h(t)=h_{\mathbb C}(t,t)=\mu_h(t)\,{}^c\mu_h(t)$. Axiom (1) says every character $(a,b)$ of $\mathrm{ad}\circ h_{\mathbb C}$ has $a+b=0$, so $\mathrm{ad}\,w_h=1$, hence $w_h$ is central since $G$ is connected reductive ($\ker\mathrm{ad}=Z(G)$). By (B), $\mu_h\,{}^c\mu_h=w_h$ is central: $\mu_h$ is basic. The weights of $\mathrm{ad}\circ\mu_h$ are the first coordinates $a\in\{-1,0,1\}$: minuscule. Compactifying: by (B) and the computation in (A) (which used only $h_{\mathbb C}=(\mu,{}^c\mu)$ and centrality of $\mu\,{}^c\mu$), $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu_h(-1)$, which is a Cartan involution by axiom (2). For $g\in G(\mathbb R)$, $\mu_{ghg^{-1}}=g\mu_hg^{-1}$, so $h\mapsto\mu_h$ carries a $G(\mathbb R)$-class $X$ to a $G(\mathbb R)$-conjugacy class $Y_X$ (basic, minuscule, compactifying).

**(D) Inverse bijections.** $\mu_{h_\mu}=\mu$: $h_{\mu,\mathbb C}(x,1)=\mu(x)\,{}^c\mu(1)=\mu(x)$. $h_{\mu_h}=h$: by (B) $h_{\mathbb C}=(\mu_h,{}^c\mu_h)$, which is exactly the base change of $h_{\mu_h}$ by construction (A), and descent is unique, so $h_{\mu_h}=h$. Both constructions are $G(\mathbb R)$-equivariant ($h_{g\mu g^{-1}}=g\,h_\mu g^{-1}$), so they are mutually inverse bijections on $G(\mathbb R)$-classes, with the stated property $\mathrm{ad}\,h_\mu(i)=\mathrm{ad}\,\mu(-1)$ from (A).

## Notes

Check `real_groups` (numpy) verifies on GL2 (modular curve), GSp4 (Siegel), PU(2,1), $\mathbb H^\times$ and the intro's $\mathrm{GL}_2(\mathbb R)\times\mathbb H^\times\times\mathbb H^\times$: minuscule, basic, compactifying (Killing-form sign test), Deligne axiom (1), $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu(-1)$, and the round trip $h\mapsto\mu_h\mapsto h_{\mu_h}=h$ (GL2, GSp4). Negative controls: split $\mathrm{diag}(z,1)$ of GL2 not basic; elliptic $\mu^2$ not minuscule; $\mathrm{diag}(z,1,1)$ on PU(2,1) basic+minuscule but not compactifying; a nontrivial $\mu$ on $\mathbb H^\times$ basic but not compactifying.
Convention trap found while writing the check: $h_\mu(z)=\mu(z){}^c\mu(\bar z)$ means ${}^c\mu(\bar z)=\sigma(\mu(z))$, i.e. $h_\mu(z)=\mu(z)\overline{\mu(z)}$ for split real forms; an earlier draft of the check using $\overline{\mu(\bar z)}$ failed, as it should.
Check `real_h_converse` (numpy, `checks/mu_h_from_real_h.py`) starts from a real $h$ given as a formula in $(a,b)=(\mathrm{Re}\,z,\mathrm{Im}\,z)$ (GL2, GSp4, and U(2,1) conjugated by a random element of $G(\mathbb R)$), extends it to $h_{\mathbb C}(x,y)$, and verifies the real-structure equivariance $h_{\mathbb C}(\bar y,\bar x)=\sigma h_{\mathbb C}(x,y)$, $h_{\mathbb C}(1,y)={}^c\mu_h(y)$, axiom (1) $\Rightarrow$ $w_h$ central, $\mu_h$ minuscule, $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu_h(-1)$, and $h_{\mu_h}=h$ at random complex $z$. Negative controls: $\mathrm{diag}(x,y)$ is not real (identification fails); real $h(z)=\mathrm{diag}(|z|^2,1)$ satisfies the identification but fails axiom (1), $w_h$ non-central, $\mu_h$ not basic; a spurious extra conjugate in ${}^c\mu$ breaks the round trip.
Note: the `## Statement` says "reductive"; the convention `shimura_datum` says connected reductive, which the proof uses (not editable here).
