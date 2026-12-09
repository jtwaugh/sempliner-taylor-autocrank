+++
title = "Reduction along a normal subgroup with compact quotient"
lifecycle = "active"
deps = []
conventions = [
    "shimura_datum",
    "sh_gf",
    "compactifying",
    "basic_cochar",
]
sources = [
    "shim2#lemma-3-3-reduction-along-a-normal-subgroup",
    "shim2#section-3-3-sufficiently-small-subgroups-and",
]

[[checks]]
id = "reduction_normal_subgroup_toy"
kind = "falsification"
path = "checks/reduction_normal_subgroup_toy.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

(Lemma 3.3.) Let $(G,Y)$ be a Shimura datum and $H\subset G$ a normal connected reductive subgroup such that $(G/H)(\mathbb R)$ is compact and every $\mu\in Y$ has trivial image in $G/H$. Write $i:H\hookrightarrow G$, $\pi:G\to Q:=G/H$. Then:

(1) $Y$ is a single $H(\mathbb R)$-conjugacy class, and $(H,Y)$ is a Shimura datum.

(2) $G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$ is finite for every open compact $U\subset G(\mathbb A^\infty)$.

Moreover there is an open compact subgroup $U_0\subset G(\mathbb A^\infty)$, sufficiently small in the sense of shim2 §3.3 (excerpt `shim2#section-3-3-sufficiently-small-subgroups-and`), such that every open compact $U\subset U_0$ ("$U$ sufficiently small") satisfies:

(3) $Q(\mathbb Q)\cap x\,\pi(U)\,x^{-1}=\{1\}$ for every $x\in Q(\mathbb A^\infty)$; in particular ($x=1$) $Q(\mathbb Q)\cap\mathrm{Im}(U\to Q(\mathbb A^\infty))=\{1\}$.

(4) With $U_h:=hUh^{-1}\cap H(\mathbb A^\infty)$ and $h$ running over representatives of $G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$, the maps $(aU_h,y)\mapsto(ahU,y)$ induce a bijection
$$\coprod_h H(\mathbb Q)\backslash\big(H(\mathbb A^\infty)/U_h\times Y\big)\xrightarrow{\ \sim\ }G(\mathbb Q)\backslash\big(G(\mathbb A^\infty)/U\times Y\big).$$

(5) The morphisms $\mathrm{Sh}(h^{-1},i):\mathrm{Sh}(H,Y)_{U_h}\to\mathrm{Sh}(G,Y)_U$ induce an isomorphism of complex varieties $\coprod_h\mathrm{Sh}(H,Y)_{U_h}\xrightarrow{\sim}\mathrm{Sh}(G,Y)_U$.

*Deviation from the source statement.* The pinned excerpt states (3)-(5) for every $U$ that is "sufficiently small" in the §3.3 sense. That sense constrains only the images of $U$ in $G^{\mathrm{ad}}$, and under it (3) is false. Example: $G=H\times T$ with $T$ the norm-one torus of $\mathbb Q(i)$, so $T(\mathbb R)$ is compact and $\mu$ is trivial on $T$. Take $U=U_H\times T(\widehat{\mathbb Z})$ with $U_H$ sufficiently small. Then $G^{\mathrm{ad}}=H^{\mathrm{ad}}$, so $U$ is §3.3-sufficiently small, but $T(\mathbb Q)\cap T(\widehat{\mathbb Z})=\{\pm1,\pm i\}$. This card therefore proves (3)-(5) for all $U$ inside a suitable $U_0$, which is the reading "sufficiently small, depending on $(G,H)$". Statements (1) and (2) are as in the source; (2) holds for all $U$. Downstream uses of (3)-(5) must take $U\subset U_0$. Such $U$ are cofinal. Any open compact $V$ contains an open subgroup that is normal in $V$ and lies in $U_0$: take $\bigcap_{v\in V}v(V\cap U_0)v^{-1}$, a finite intersection because $V\cap U_0$ has finite index in $V$.

## Proof

Notation. $G^{\mathrm{der}}=G_1\cdots G_r$ is the almost-direct product of its $\mathbb Q$-simple normal subgroups, and $Z:=Z(G)^\circ$; so $\mathfrak g=\bigoplus_j\mathfrak g_j\oplus\mathfrak z$. Facts used: [B] Borel's finiteness of class numbers, i.e. $\mathcal G(\mathbb Q)\backslash\mathcal G(\mathbb A^\infty)/K$ is finite for a linear algebraic $\mathbb Q$-group $\mathcal G$ and open compact $K$ (Platonov–Rapinchuk Thm 5.1, the reference shim2 cites). [Cpt] A connected reductive $\mathbb R$-group with no nontrivial $\mathbb R$-split torus (i.e. $\mathbb R$-anisotropic) has compact and connected group of real points. Compactness is standard. For connectedness, $\mathcal G(\mathbb R)$ is then a compact real form of $\mathcal G(\mathbb C)$, and the polar decomposition $\mathcal G(\mathbb C)\cong\mathcal G(\mathbb R)\times i\,\mathrm{Lie}\,\mathcal G(\mathbb R)$ gives $\pi_0\mathcal G(\mathbb R)=\pi_0\mathcal G(\mathbb C)=1$. Conversely, compact real points force anisotropy, since $\mathbb G_m(\mathbb R)=\mathbb R^\times$ is not compact. [§3.3] From shim2 §3.3 (p.38): for sufficiently small $U$, $\mathrm{Sh}(G,Y)_U$ is a smooth quasi-projective variety whose analytification is the complex manifold $G(\mathbb Q)\backslash(G(\mathbb A^\infty)/U\times Y)$; $\mathrm{Sh}(g,f)$ is the algebraic map inducing $[(a,y)]\mapsto[(f(a)g^{-1},f(y))]$; sufficiently small $U$ exist inside any open compact group. Definition (§3.3): $U$ is sufficiently small if there is no integer $m>1$ such that $G(\mathbb Q)^{\mathrm{ad}}$ and every $U^{\mathrm{ad}}_v$ (the image of $U$ in $G^{\mathrm{ad}}(\mathbb Q_v)$, $v$ finite) contain an element of exact order $m$. The notation $G(\mathbb Q)^{\mathrm{ad}}$ can be read either as $G^{\mathrm{ad}}(\mathbb Q)$ or as the image of $G(\mathbb Q)$ in it; the arguments below work for both readings. An open compact subgroup $U'\subset U$ of a sufficiently small $U$ is sufficiently small, since $U'^{\mathrm{ad}}_v\subset U^{\mathrm{ad}}_v$. [GAGA] A morphism of finite-type $\mathbb C$-schemes is an isomorphism if its analytification is (SGA1 XII, Prop. 3.1).

**Step 0: a commuting complement $H'$.** Since $H^{\mathrm{der}}$ is characteristic in $H$, it is a connected normal semisimple subgroup of $G$, so $H^{\mathrm{der}}=\prod_{j\in I}G_j$ for some subset $I$. The torus $Z(H)^\circ$ is normal in the connected group $G$, so by rigidity of tori $G$ acts trivially on it and $Z(H)^\circ\subset Z$. By complete reducibility of the Galois module $X^*(Z)_{\mathbb Q}$, there is a subtorus $Z'\subset Z$ with $Z=Z(H)^\circ Z'$ and $Z(H)^\circ\cap Z'$ finite. Put $H':=\prod_{j\notin I}G_j\cdot Z'$. This is a connected normal subgroup with $\mathrm{Lie}\,H\oplus\mathrm{Lie}\,H'=\mathfrak g$, because $\mathrm{Lie}\,H=\bigoplus_{j\in I}\mathfrak g_j\oplus\mathrm{Lie}\,Z(H)^\circ$. Hence $G=HH'$, $H\cap H'$ is finite, and $[\mathrm{Lie}\,H,\mathrm{Lie}\,H']=0$, so the connected groups $H,H'$ commute (characteristic $0$). Consequences: (a) $\pi|_{H'}:H'\to Q$ is an isogeny. (b) $Z(H)$ centralizes $HH'=G$, so $Z(H)=H\cap Z(G)$. Thus $H\to G^{\mathrm{ad}}$ induces a closed embedding $H^{\mathrm{ad}}\hookrightarrow G^{\mathrm{ad}}$, and $G^{\mathrm{ad}}=\prod_jG_j^{\mathrm{ad}}=H^{\mathrm{ad}}\times H'^{\mathrm{ad}}$ with $H^{\mathrm{ad}}=\prod_{j\in I}G_j^{\mathrm{ad}}$.

**(1).** Since $Q(\mathbb R)$ is compact, $Q_{\mathbb R}$ is anisotropic [Cpt]. A split $\mathbb R$-torus in $H'$ would map with finite kernel onto a split torus of the same dimension in $Q$, so by (a) $H'_{\mathbb R}$ is anisotropic too. By [Cpt], $H'(\mathbb R)$ and $Q(\mathbb R)$ are compact and connected. The differential of $\pi|_{H'}$ is an isomorphism, so $\pi(H'(\mathbb R))$ is an open, hence also closed, subgroup of the connected group $Q(\mathbb R)$. Therefore $\pi(H'(\mathbb R))=Q(\mathbb R)$.

Now let $\mu\in Y$ and $g\in G(\mathbb R)$. Choose $h'\in H'(\mathbb R)$ with $\pi(h')=\pi(g)$. Then $gh'^{-1}\in\ker(\pi)(\mathbb R)=H(\mathbb R)$. The image of $\mu$ lies in $(\ker\pi)_{\mathbb C}=H_{\mathbb C}$ because $\pi\circ\mu$ is trivial, and $H'$ centralizes $H$, so $\mathrm{conj}_{h'}\circ\mu=\mu$. Hence $\mathrm{conj}_g\circ\mu=\mathrm{conj}_{gh'^{-1}}\circ\mu\in H(\mathbb R)\cdot\mu$. So $Y=G(\mathbb R)\cdot\mu=H(\mathbb R)\cdot\mu$ is a single $H(\mathbb R)$-class of cocharacters of $H_{\mathbb C}$.

$(H,Y)$ is a Shimura datum in the sense of convention `shimura_datum` (together with `compactifying` and `basic_cochar`). First, $H$ is connected reductive over $\mathbb Q$. Minuscule: the weights of $\mathrm{ad}\circ\mu$ on $\mathrm{Lie}\,H_{\mathbb C}\subset\mathrm{Lie}\,G_{\mathbb C}$ lie among those on $\mathrm{Lie}\,G_{\mathbb C}$, so in $\{-1,0,1\}$. Basic: $\mu\cdot{}^c\mu$ factors through $Z(G)$ and through $H_{\mathbb C}$, because $H$ is defined over $\mathbb Q$ and so ${}^c\mu$ also lands in $H_{\mathbb C}$. Hence it factors through $Z(G)\cap H=Z(H)$ by (b). Cartan involution: $\mu(-1)\in H(\mathbb C)$, so under $G^{\mathrm{ad}}=H^{\mathrm{ad}}\times H'^{\mathrm{ad}}$ (defined over $\mathbb Q$) the involution $\mathrm{conj}_{\mu(-1)}\circ c$ is the product of $\mathrm{conj}_{\mu(-1)}\circ c$ on $H^{\mathrm{ad}}(\mathbb C)$ and $c$ on $H'^{\mathrm{ad}}(\mathbb C)$. Its fixed group is the product of the corresponding fixed groups. That product is compact since $(G,Y)$ is compactifying, so its closed factor on $H^{\mathrm{ad}}(\mathbb C)$ is compact. Thus $\mu$ is compactifying for $H$.

**(2).** $H(\mathbb A^\infty)$ is normal in $G(\mathbb A^\infty)$, so $G(\mathbb Q)H(\mathbb A^\infty)$ is a subgroup. The set $G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$ is the image of $G(\mathbb Q)\backslash G(\mathbb A^\infty)/U$ under the natural surjection, and that set is finite by [B]. This needs neither surjectivity of $G(\mathbb A^\infty)\to Q(\mathbb A^\infty)$ nor control of $\pi(G(\mathbb Q))\subset Q(\mathbb Q)$.

**Choice of $U_0$.** Fix a faithful representation $\rho:Q\hookrightarrow\mathrm{GL}_n$ over $\mathbb Q$ and a prime $\ell\ge3$, and put $K_\ell:=\rho^{-1}(1+\ell M_n(\mathbb Z_\ell))$. This is an open compact subgroup of $Q(\mathbb Q_\ell)$, and it is torsion-free because $1+\ell M_n(\mathbb Z_\ell)$ is torsion-free for odd $\ell$ (Minkowski–Serre). Let $U_1$ be a sufficiently small open compact subgroup of $G(\mathbb A^\infty)$ [§3.3], and set $U_0:=U_1\cap\pi_\ell^{-1}(K_\ell)$, where $\pi_\ell:G(\mathbb A^\infty)\to Q(\mathbb Q_\ell)$ is the $\ell$-component of $\pi$. $U_0$ is open (preimage of an open set) and compact (closed in $U_1$). It is sufficiently small, since subgroups of sufficiently small groups are. Fix an open compact $U\subset U_0$.

**(3).** $Q(\mathbb Q)$ is discrete in $Q(\mathbb A)=Q(\mathbb R)\times Q(\mathbb A^\infty)$. For $x\in Q(\mathbb A^\infty)$, the set $C:=x\pi(U)x^{-1}$ is compact, so $Q(\mathbb Q)\cap(Q(\mathbb R)\times C)$ is discrete and compact, hence finite. Here we use that $Q(\mathbb R)$ is compact. So $F:=Q(\mathbb Q)\cap C$ is a finite group, and each $\gamma\in F$ has finite order. Its $\ell$-component lies in $x_\ell\pi_\ell(U)x_\ell^{-1}\subset x_\ell K_\ell x_\ell^{-1}$, which is torsion-free. So $\gamma=1$ in $Q(\mathbb Q_\ell)$, and hence $\gamma=1$, since $Q(\mathbb Q)\to Q(\mathbb Q_\ell)$ is injective. The bound holds uniformly in $x$ because torsion-freeness is invariant under conjugation.

**(4).** Write $C_U:=G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$. The map $G(\mathbb A^\infty)/U\times Y\to C_U$, $(gU,y)\mapsto[g]$, is $G(\mathbb Q)$-invariant, so the target of (4) is the disjoint union of the fibres $\mathcal F_h$ over $[h]$. Fix $h$ and define $\phi_h(aU_h,y):=G(\mathbb Q)(ahU,y)$ for $a\in H(\mathbb A^\infty)$. It is well defined: if $a'=au$ with $u\in U_h$, then $a'h=ah(h^{-1}uh)$ and $h^{-1}uh\in U$. It lands in $\mathcal F_h$ and is $H(\mathbb Q)$-invariant, because $\gamma\in H(\mathbb Q)\subset G(\mathbb Q)$ acts compatibly and $Y$ is stable under $H(\mathbb Q)$ by (1).

*Surjective onto $\mathcal F_h$:* a point over $[h]$ has the form $(\gamma ahu\,U,y)=(\gamma ah\,U,y)$ with $\gamma\in G(\mathbb Q)$, $a\in H(\mathbb A^\infty)$, $u\in U$. It is $G(\mathbb Q)$-equivalent to $(ahU,\gamma^{-1}y)=\phi_h(aU_h,\gamma^{-1}y)$.

*Injective:* suppose $\gamma\in G(\mathbb Q)$ satisfies $\gamma ahU=a'hU$ and $\gamma y=y'$, with $a,a'\in H(\mathbb A^\infty)$. Then $\gamma ahu=a'h$ for some $u\in U$. Applying $\pi$ (which kills $a,a'$) gives $\pi(\gamma)=\pi(h)\pi(u)^{-1}\pi(h)^{-1}\in Q(\mathbb Q)\cap\pi(h)\pi(U)\pi(h)^{-1}=\{1\}$ by (3) with $x=\pi(h)$. So $\gamma\in G(\mathbb Q)\cap\ker\pi=H(\mathbb Q)$, and $\gamma a\cdot h u h^{-1}=a'$ with $huh^{-1}=a^{-1}\gamma^{-1}a'\in H(\mathbb A^\infty)$, i.e. $huh^{-1}\in U_h$. Hence $(a'U_h,y')=\gamma\cdot(aU_h,y)$ in $H(\mathbb Q)\backslash(H(\mathbb A^\infty)/U_h\times Y)$. So $\phi_h$ is a bijection onto $\mathcal F_h$, and (4) follows. (The uniform form of (3), for $x=\pi(h)$ and not only $x=1$, is what this step uses. The bound check exhibits finite toy cases where (3) at $x=1$ alone does not give injectivity.)

**(5).** First, $U_h$ is sufficiently small for $H$ in the §3.3 sense. By (b), the map $H\to G\to G^{\mathrm{ad}}$ factors as $H\to H^{\mathrm{ad}}\hookrightarrow G^{\mathrm{ad}}$, so we may regard $H^{\mathrm{ad}}\subset G^{\mathrm{ad}}$. Under either reading, $H(\mathbb Q)^{\mathrm{ad}}\subset G(\mathbb Q)^{\mathrm{ad}}$: we have $H^{\mathrm{ad}}(\mathbb Q)\subset G^{\mathrm{ad}}(\mathbb Q)$, and the image of $H(\mathbb Q)$ lies in the image of $G(\mathbb Q)$. Fix a finite place $v$ and let $p_v:G(\mathbb A^\infty)\to G(\mathbb Q_v)$ be the projection; $U$ need not be a product. Since $U_h\subset hUh^{-1}$, we get $p_v(U_h)\subset h_vp_v(U)h_v^{-1}$. Applying $G(\mathbb Q_v)\to G^{\mathrm{ad}}(\mathbb Q_v)$ gives $(U_h)^{\mathrm{ad}}_v\subset h_v^{\mathrm{ad}}U^{\mathrm{ad}}_v(h_v^{\mathrm{ad}})^{-1}$, and the right-hand group contains an element of exact order $m$ iff $U^{\mathrm{ad}}_v$ does. So if some $m>1$ had an element of exact order $m$ in $H(\mathbb Q)^{\mathrm{ad}}$ and in every $(U_h)^{\mathrm{ad}}_v$, the same $m$ would have one in $G(\mathbb Q)^{\mathrm{ad}}$ and in every $U^{\mathrm{ad}}_v$. That contradicts $U\subset U_0$ being sufficiently small. Hence $\mathrm{Sh}(H,Y)_{U_h}$ is a smooth variety with analytification $H(\mathbb Q)\backslash(H(\mathbb A^\infty)/U_h\times Y)$. Also $h^{-1}i(U_h)h=h^{-1}(hUh^{-1}\cap H(\mathbb A^\infty))h\subset U$, so $\mathrm{Sh}(h^{-1},i)$ is defined. On complex points it is $[(a,y)]\mapsto[(a h,y)]$, which is exactly $\phi_h$.

So $\Phi:=\coprod_h\mathrm{Sh}(h^{-1},i)$ is a morphism of smooth complex varieties whose analytification is the holomorphic bijection of (4). Both sides have dimension $\dim_{\mathbb C}Y$ at every point, being locally $Y$ modulo a group acting freely. An injective holomorphic map between equidimensional complex manifolds is biholomorphic onto its open image (Osgood), so $\Phi^{\mathrm{an}}$ is a biholomorphism. By [GAGA], $\Phi$ is an isomorphism of varieties. This proves (5).

The proof uses no form of Milne's conjugation theorem.

## Notes

**Revision of 2026-12-09, after the GAP verdict on the old sketch.**

- The dependency on Milne's conjugation theorem was dropped (first `milne-conjugation-ncf`, then its relinked replacement `milne-conjugation-ncf-import`). The lemma uses only structure theory, Borel finiteness, and the §3.3 facts about $\mathrm{Sh}_U$ and $\mathrm{Sh}(g,f)$.
- The statement was made precise; the mathematical content is unchanged.
  - "$U$ sufficiently small" now means $U\subset U_0$ for an explicit $U_0$.
  - (3) is now stated in the conjugation-uniform form that (4) actually needs.
  - (4) is spelled out as the set bijection of the excerpt.
  - (5) is stated as an isomorphism of complex varieties, matching the §3.3 setting.
  - (2) holds for every $U$.
- **Caveat on the paper's wording.** shim2 §3.3 (p.38) defines "sufficiently small" through $G^{\mathrm{ad}}$ only. That definition does **not** imply (3). Counterexample: let $G=H\times T$, where $T$ is the norm-one torus of $\mathbb Q(i)$, so $T(\mathbb R)=U(1)$ is compact and $\mu$ is trivial on $T$. Let $U=U_H\times T(\widehat{\mathbb Z})$ with $U_H$ sufficiently small. Then $G^{\mathrm{ad}}=H^{\mathrm{ad}}$, so $U$ is sufficiently small in the §3.3 sense, yet $T(\mathbb Q)\cap T(\widehat{\mathbb Z})=\{\pm1,\pm i\}\ne\{1\}$. In this example (4) and (5) still hold, because those central torsion elements act trivially. Only (3) fails. So the paper's "sufficiently small" in Lemma 3.3 should be read as "small enough, depending on $(G,H)$", which is what the revised statement says.
- **Differences from the paper's proof (p.40):**
  - The paper's $H'$ is the preimage of $(G/H)^{\mathrm{ad}}$. Here $H'$ is a connected complement isogenous to $G/H$.
  - Surjectivity $H'(\mathbb R)\to(G/H)(\mathbb R)$ is proved via connectedness of the compact real form.
  - (2) is exactly the paper's citation of [PR, Thm 5.1].
  - The paper leaves (4) and (5) to the reader.
- **Old referee gaps and how they are addressed:**
  - (1): the explicit $H'$ and the surjectivity on real points; the minuscule, basic and compactifying checks for $H$.
  - (2): no surjectivity is needed.
  - (4): uniform smallness via a torsion-free $K_\ell$, using that torsion-freeness is conjugation-invariant.
  - (5): Osgood plus SGA1 XII.
- **Check:** `checks/reduction_normal_subgroup_toy.py` is a finite-group toy of (4).
