+++
title = "The Nakayama map on 2-cocycles and the Akizuki-Witt relations"
lifecycle = "active"
deps = []
conventions = ["e_alpha"]
sources = ["kott5#section-3-2-nakayama-map-and-akizuki-witt"]
checks = [
    { id = "nakayama_akizuki_witt", kind = "falsification", runner = "py", path = "checks/nakayama_akizuki_witt.py" },
]
+++

## Statement
Let $H\lhd G$ be finite groups, $A$ a $G$-module and $s:G/H\to G$ a set-theoretic section. Write $A$ additively, $s_i=s(\bar g_i)$, $s_{12}=s(\bar g_1\bar g_2)$ and $x=s_1s_2s_{12}^{-1}\in H$. Define
$$(\mathrm{nak}_s\alpha)(\bar g_1,\bar g_2)=\sum_{h\in H}\Big(\alpha(h,x)+{}^h\alpha(s_1,s_2)-{}^h\alpha(x,s_{12})\Big)$$
(this is the product formula of kott5 p.27 written additively). Let $N_H:A\to A^H$, $a\mapsto\sum_{h\in H}{}^ha$, and let $\iota:A^H\hookrightarrow A$ be the inclusion. Then:

1. $\mathrm{nak}_s$ is a homomorphism $Z^2(G,A)\to Z^2(G/H,A^H)$ that maps $B^2(G,A)$ into $B^2(G/H,A^H)$. The induced map $\mathrm{nak}^G_{G/H}:H^2(G,A)\to H^2(G/H,A^H)$ is independent of $s$.
2. $\inf^G_{G/H}\circ\mathrm{nak}^G_{G/H}=N_{H,*}:H^2(G,A)\to H^2(G,A^H)$.
3. (Akizuki-Witt) $\iota_*\circ\inf^G_{G/H}\circ\mathrm{nak}^G_{G/H}=\#H:H^2(G,A)\to H^2(G,A)$.

## Proof
Throughout, $M:=A^H$. Since $H\lhd G$, $M$ is a $G$-submodule on which $H$ acts trivially, i.e. a $G/H$-module, and $N_H$ is $G$-equivariant: $N_H({}^ga)=\sum_h{}^{hg}a=\sum_h{}^{g(g^{-1}hg)}a={}^gN_H(a)$. Hence $\omega:=N_H\circ\alpha\in Z^2(G,M)$ for $\alpha\in Z^2(G,A)$. Put $c(g)=\sum_{h\in H}\alpha(h,g)\in A$ for $g\in G$, so that
$$\mathrm{nak}_s\alpha(\bar g_1,\bar g_2)=\omega(s_1,s_2)-\omega(x,s_{12})+c(x).\qquad(1)$$
All identities below come from the cocycle identity ${}^a\alpha(b,e)-\alpha(ab,e)+\alpha(a,be)-\alpha(a,b)=0$, summed over $h\in H$ and reindexed using $H\lhd G$.

*(i) Auxiliary identities.* For $k,m\in H$ and $g\in G$:
- (a) ${}^mc(k)=c(k)$, so $c(k)\in M$. Sum the identity at $(m,h,k)$ over $h$; then $\sum_h\alpha(m,hk)=\sum_h\alpha(m,h)$ because $hk$ runs over $H$.
- (b) $c(kg)=c(g)+c(k)-\omega(k,g)$. Sum the identity at $(h,k,g)$ over $h$, using $\sum_h\alpha(hk,g)=c(g)$.
- (c) ${}^gc(k)=\omega(g,k)+c(gkg^{-1})-\omega(gkg^{-1},g)$. Summing at $(g,h,k)$ gives ${}^gc(k)=\sum_h\alpha(gh,k)=\sum_h\alpha(hg,k)$, using $gH=Hg$. Summing at $(h,g,k)$ gives $\sum_h\alpha(hg,k)=\omega(g,k)+c(gk)-c(g)$. Finally apply (b) to $gk=(gkg^{-1})g$.

In particular (b) with $g\in H$ says $c|_H:H\to M$ satisfies $c(k_1k_2)=c(k_1)+c(k_2)-\omega(k_1,k_2)$.

*(ii) Values in $M$.* By (1), $\omega$ is $M$-valued, and $c(x)\in M$ by (a).

*(iii) Key identity.* Define $\beta:G\to M$ by $\beta(ks(\bar g))=\omega(k,s(\bar g))-c(k)$ for $k\in H$. Then
$$\inf(\mathrm{nak}_s\alpha)=\omega+\delta\beta\quad\text{in }C^2(G,M),\qquad(\star)$$
where $\delta\beta(g_1,g_2)={}^{g_1}\beta(g_2)-\beta(g_1g_2)+\beta(g_1)$. To see this, write $g_i=k_is_i$, $k_2'=s_1k_2s_1^{-1}\in H$ and $K=k_1k_2'x$, so that $g_1g_2=Ks_{12}$, and note ${}^{g_1}={}^{s_1}$ on $M$. Expand $\beta(g_1),\beta(g_2),\beta(g_1g_2)$. Rewrite $c(K)-c(k_1)$ by (b) on $H$, and ${}^{s_1}c(k_2)$ by (c); the terms $c(k_2')$ cancel. What remains is the identity
$$\omega(k_1s_1,k_2s_2)+{}^{s_1}\omega(k_2,s_2)-\omega(s_1,k_2)+\omega(k_2',s_1)-\omega(K,s_{12})-\omega(k_2',x)-\omega(k_1,k_2'x)+\omega(k_1,s_1)=\omega(s_1,s_2)-\omega(x,s_{12}).$$
It follows from the cocycle identity for $\omega$ at the five triples $(k_1,s_1,k_2s_2)$, $(s_1,k_2,s_2)$, $(k_2',s_1,s_2)$, $(k_1,k_2'x,s_{12})$ and $(k_2',x,s_{12})$, applied in this order, using $s_1k_2=k_2's_1$, $s_1s_2=xs_{12}$, and that $H$ acts trivially on $M$.

*(iv) Statement 1.* $\mathrm{nak}_s$ is additive in $\alpha$. Inflation $C^n(G/H,M)\to C^n(G,M)$ is injective and commutes with $\delta$. By $(\star)$, $\inf(\delta\,\mathrm{nak}_s\alpha)=\delta\omega+\delta\delta\beta=0$, so $\mathrm{nak}_s\alpha\in Z^2(G/H,M)$. *Coboundaries.* Let $\alpha=\delta\gamma$ with $\gamma:G\to A$. Then $c(k)=N_H\gamma(k)$ for $k\in H$, by reindexing $hk$, and $\omega=\delta\eta$ with $\eta=N_H\circ\gamma$. Substituting into (1), and using that $x$ acts trivially on $M$ and $s_1s_2=xs_{12}$, gives $\mathrm{nak}_s(\delta\gamma)=\delta\bar\eta$ with $\bar\eta(\bar g)=\eta(s(\bar g))$. *Independence of $s$.* Let $s'$ be another section, $\beta$ as in (iii) for $s$, and $\theta(\bar g)=\beta(s'(\bar g))$. Apply $(\star)$ for $s$ and for $s'$ at $g_i=s'_i$. For $s'$ the corresponding $\beta'$ vanishes on the image of $s'$, because $\omega(1,g)=\omega(1,1)=c(1)$. Subtracting gives $\mathrm{nak}_s\alpha-\mathrm{nak}_{s'}\alpha=\delta\theta+R$. With $s'_{12}=ts_{12}$ ($t\in H$) and $s'_1s'_2=x's'_{12}$,
$$R=\omega(t,s_{12})-\omega(x't,s_{12})+\omega(x',ts_{12})-\omega(x',t),$$
after expanding $c(x't)$ by (b). This is the cocycle identity for $\omega$ at $(x',t,s_{12})$ (with $x'$ acting trivially), so $R=0$.

*(v) Statement 2.* By $(\star)$, $[\inf\mathrm{nak}_s\alpha]=[\omega]=N_{H,*}[\alpha]$ in $H^2(G,M)$.

*(vi) Statement 3.* $\iota_*\circ\inf=\inf\circ\,\iota_*$, so by (v) the left side is $(\iota\circ N_H)_*$, induced by the $G$-module endomorphism $\phi_A:a\mapsto\sum_{h\in H}{}^ha$ of $A$. ($\phi_A$ is $G$-equivariant because $H\lhd G$.) The pointwise maps $a\mapsto{}^ha$ are *not* $G$-module maps for non-central $h$, so one cannot argue factor by factor. Instead: $\phi_A$ is natural in the $G$-module $A$. Hence $\{\phi_{A,*}\}$ is an endomorphism of the universal $\delta$-functor $H^\bullet(G,-)$, since naturality gives compatibility with connecting maps. Multiplication by $\#H$ is another such endomorphism. In degree $0$ they agree: for $a\in A^G$, $\phi_A(a)=\#H\cdot a$. By universality (effaceability of $H^n(G,-)$ for $n\ge1$, e.g. by coinduced modules), an endomorphism of $H^\bullet(G,-)$ is determined by its degree-$0$ part. So $\phi_{A,*}=\#H$ on $H^n(G,A)$ for all $n$, in particular $n=2$. $\square$

## Notes
Revision after the FAIL referee report. The earlier proof of Akizuki-Witt wrote $\iota\circ N_H=\prod_hh_*$ with each $h_*$ "the inner action, hence the identity". This is invalid for non-central $h$: $a\mapsto{}^ha$ is not a $G$-module map, so it induces nothing on $H^2(G,A)$. Only the sum is $G$-equivariant, and only because $H\lhd G$. The true statement about inner automorphisms concerns the conjugation pair $(x\mapsto h^{-1}xh,\ a\mapsto{}^ha)$, which is not pointwise multiplication. The proof now uses the universal $\delta$-functor argument in (vi). Statements 1-2 are proved by the explicit cochain identity $(\star)$, and the check verifies $(\star)$, the section-change formula and the coboundary formula exactly, not just up to coboundaries.
Erratum (minor, kott5 p.27-28): the Akizuki-Witt identity is printed as "$\inf^G_{G/H}\circ\mathrm{nak}^G_{G/H}=\#H:H^2(G,A)\to H^2(G,A)$". But $\inf\circ\mathrm{nak}$ lands in $H^2(G,A^H)$, so the inclusion $A^H\subset A$ must be composed. See route `erratum-p27-akizuki-witt-inclusion`.
Transfer description (moved here from the statement; quoted, not proved or tested). On p.27 the paper also states that if $0\to A\to\mathcal E\to G\to0$ has class $[\alpha]$, then $0\to A^H\to\mathrm{tr}_{\mathcal E|_H/A,*}(\mathcal E/[\mathcal E|_H,\mathcal E|_H])\to G/H\to0$ has class $\mathrm{nak}^G_{G/H}[\alpha]$, where $\mathrm{tr}_{\mathcal E|_H/A}:\mathcal E|_H/[\mathcal E|_H,\mathcal E|_H]\to A^H$ is the transfer. The verified excerpt `kott5#section-3-2-nakayama-map-and-akizuki-witt` elides this sentence, and nothing downstream of this card depends on it. Where used in kott5: the construction of $W_{E^{\mathrm{ab}}/F}=W_{\overline F/F}/\overline{[W_{\overline F/E},W_{\overline F/E}]}$ (§3.3-3.4) via transfer.
Check `nakayama_akizuki_witt.py`. Cases where $p\mid\#H$: $\mathbb Z/4\supset\mathbb Z/2$, $\mathbb Z/8\supset\mathbb Z/4$, $S_3\supset A_3$ over $\mathbb F_3$ (trivial and sign), $D_4\supset C_4$, $D_4\supset Z(D_4)$ (two modules), $Q_8\supset Z(Q_8)$. Coprime cases, where $\#H$ is invertible mod $p$ and the scalar is really tested: $\mathbb Z/6\supset\mathbb Z/3$ over $\mathbb F_2$, $S_3\supset A_3$ over $\mathbb F_2$ (trivial and $\mathbb F_2[S_3/C_2]$), and $A_4\supset V_4$ over $\mathbb F_3$ (non-central $H$). In the coprime cases the check asserts that a nontrivial $[\alpha]$ occurs, that its nak class is then nontrivial, and that $\inf\circ\mathrm{nak}$ is cohomologous neither to $0$ nor to $(\#H+1)\alpha$. Nontrivial nak classes are also asserted, not just printed, for $\mathbb Z/4$, $\mathbb Z/8$, $\mathbb Z/6$, $S_3/\mathbb F_2$ and $A_4$. The negative control (dropping the ${}^h$ twists) still breaks the statement for $D_4\supset Z(D_4)$ on $\mathbb F_2[D_4/\langle s\rangle]$ and for $S_3\supset A_3$ on $\mathbb F_2[S_3/C_2]$.
Typo (harmless): p.27 says the push-out $f_*\mathcal E=(A'\rtimes\mathcal E)/A$ is an extension "of $A'$ by $G$"; it is an extension of $G$ by $A'$.
