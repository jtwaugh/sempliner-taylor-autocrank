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
+++

## Statement

Let $G/\mathbb Q$ be reductive and $Y$ a $G(\mathbb R)$-conjugacy class of cocharacters $\mu:\mathbb G_{m,\mathbb C}\to G_{\mathbb C}$ which is *compactifying* (basic, and $\mathrm{ad}\,\mu(-1)$ is a Cartan involution of $G^{\mathrm{ad}}_{\mathbb R}$) and *minuscule* (weights of $\mathrm{ad}\circ\mu$ on $\mathrm{Lie}\,G^{\mathrm{ad}}_{\mathbb C}$ lie in $\{-1,0,1\}$). Identify $\mathbb S_{\mathbb C}=\mathbb G_m^2$ via $z\otimes w\mapsto(zw,\bar z w)$ and put $h_\mu(z)=\mu(z)\cdot{}^c\mu(\bar z)$. Then $\mu\mapsto h_\mu$ is a bijection from such $Y$ onto $G(\mathbb R)$-classes $X$ of $h:\mathbb S\to G_{\mathbb R}$ satisfying Deligne's axioms (characters of $\mathrm{ad}\circ h_{\mathbb C}$ in $\{(1,-1),(0,0),(-1,1)\}$; $\mathrm{ad}\,h(i)$ a Cartan involution of $G^{\mathrm{ad}}_{\mathbb R}$), with inverse $h\mapsto\mu_h=h_{\mathbb C}|_{\text{first factor}}$, and $\mathrm{ad}\,h_\mu(i)=\mathrm{ad}\,\mu(-1)$. No condition that $G^{\mathrm{ad}}$ has no $\mathbb Q$-factor with compact real points (NCF) is imposed.

## Proof

(Paper p.31-32, §3.1.) Since $\mu$ is basic, $\mu$ and ${}^c\mu$ commute (their product is central), so $(\mu,{}^c\mu)$ defines $h_{\mathbb C}:\mathbb G_m^2\to G_{\mathbb C}$; it is fixed by complex conjugation (which swaps the two factors of $\mathbb S_{\mathbb C}$ and maps $\mu$ to ${}^c\mu$), hence descends to $h_\mu:\mathbb S\to G_{\mathbb R}$. The characters of $\mathrm{ad}\circ h_{\mathbb C}$ are $(a,b)$ with $a$ a weight of $\mu$ and $b=-a$ because $\mu\cdot{}^c\mu$ is central; minuscule gives axiom (1). On $\mathbb G_m^2$, $i\mapsto(i,-i)$, so $h(i)=\mu(i){}^c\mu(-i)=\mu(-1)\cdot(\mu{}^c\mu)(-i)$, whence $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu(-1)$; the Cartan condition transfers. Conversely Deligne's axioms for $h$ make $\mu_h$ minuscule, basic (since $w_h$ central follows from axiom (1)) and compactifying. Equivariance under $G(\mathbb R)$ is clear.

## Notes

Check `real_groups` (numpy) verifies on GL2 (modular curve), GSp4 (Siegel), PU(2,1), $\mathbb H^\times$ and the intro's $\mathrm{GL}_2(\mathbb R)\times\mathbb H^\times\times\mathbb H^\times$: minuscule, basic, compactifying (Killing-form sign test), Deligne axiom (1), $\mathrm{ad}\,h(i)=\mathrm{ad}\,\mu(-1)$, and the round trip $h\mapsto\mu_h\mapsto h_{\mu_h}=h$ (GL2, GSp4). Negative controls: split $\mathrm{diag}(z,1)$ of GL2 not basic; elliptic $\mu^2$ not minuscule; $\mathrm{diag}(z,1,1)$ on PU(2,1) basic+minuscule but not compactifying; a nontrivial $\mu$ on $\mathbb H^\times$ basic but not compactifying.
Convention trap found while writing the check: $h_\mu(z)=\mu(z){}^c\mu(\bar z)$ means ${}^c\mu(\bar z)=\sigma(\mu(z))$, i.e. $h_\mu(z)=\mu(z)\overline{\mu(z)}$ for split real forms; an earlier draft of the check using $\overline{\mu(\bar z)}$ failed, as it should.
