+++
title = "Milne's conjugation theorem holds without the no-compact-factor hypothesis"
lifecycle = "active"
deps = [
    "reduction-normal-subgroup",
    "milne-conjugation-ncf-import",
    "milne-consequences-deduction",
]
conventions = ["shimura_datum", "sh_gf", "phi_conj"]
sources = [
    "shim2#theorem-3-4-milne-s-theorem-without-the-ncf",
    "shim2#section-3-4-proof-that-milne-s-theorem-holds",
    "shim2#section-3-2-adjoint-twisting-data-and",
    "shim2#section-3-3-properties-of-sh-g-f-torus",
    "shim2#section-3-1-3-2-special-points-lemma-3-1-and",
    "shim2#section-2-5-twisted-data-induced-morphisms-and",
    "shim2#section-3-3-sufficiently-small-subgroups-and",
]

[[checks]]
id = "milne_without_ncf_identities"
kind = "sanity"
path = "checks/milne_without_ncf_identities.py"
runner = "py"
fresh_checker = false
description = "Random GL3(F7) test of the group-element identities to which the p.41-44 gluing reduces (representative independence, Hecke equivariance and change of special point on components), via the Sh(g,f) composition calculus."
+++

## Statement

(shim2 Thm 3.4.) Let $(G,Y)$ be a Deligne Shimura datum, **not necessarily NCF**. Let $E/\mathbb Q$ be finite Galois, $\mu\in Y$ an $E$-special point, $\tau\in\mathrm{Aut}(\mathbb C)$, and $\alpha\in\widetilde S_{E,\mathbb C}(E)$ above $\tau|_{\mathbb C^{\mathrm{alg}}}$. Notation is as in shim2 §3.2–3.3; see `milne-conjugation-ncf-import` and `milne-consequences-deduction`.

(A) There is a unique family of morphisms, one for each open compact $U\subset G(\mathbb A^\infty)$ and compatible with the transition maps,
$$\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\to\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)}$$
such that $\Phi(\tau,\mu,\alpha)({}^\tau[(1,\mu)])=[(1,{}^\tau\mu)]$ and $\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),1)\circ\Phi(\tau,\mu,\alpha)$ for all $g\in G(\mathbb A^\infty)$. Each $\Phi(\tau,\mu,\alpha)$ is an isomorphism.

(B) $=$ Thm 3.4(5). If $\mu_1,\mu_2\in Y$ are $E$-special, then $\Phi(\tau,\mu_2,\alpha)=\mathrm{Sh}(b_{E,\tau,\alpha,\mu_1,\mu_2}\gamma^{-1}_{E,\tau,\alpha,\mu_1,\mu_2},\mathrm{conj}_{\gamma_{E,\tau,\alpha,\mu_1,\mu_2}})\circ\Phi(\tau,\mu_1,\alpha)$.

Consequently, items 1–4 of `milne-consequences-deduction` hold for all Deligne Shimura data. These are Thm 3.4(1)–(4): dependence on $\alpha$, functoriality, the cocycle rule and the torus formula.

## Proof

Throughout, $\Phi^{nc}$ denotes the maps of `milne-conjugation-ncf-import` (A) for NCF data. "Lemma 3.3" is `reduction-normal-subgroup`, and its parts (3)–(5) are used only for levels $U\subset U_0$, with $U_0=U_0(G,H)$ as defined there. We write $\iota_h:=\mathrm{Sh}(h^{-1},i)$ for the component maps of Lemma 3.3(5).

**Step 0: the subgroup $G^{nc}$ (p.41).** Write $G^{\mathrm{ad}}=G^{\mathrm{ad},nc}\times G^{\mathrm{ad},c}$, where $G^{\mathrm{ad},c}$ is the product of the $\mathbb Q$-simple factors with compact real points. Let $G^{nc}:=\ker(G\to G^{\mathrm{ad},c})^\circ$. This is a connected normal reductive subgroup containing $Z(G)^\circ$. Set $\overline G^c:=G/G^{nc}$. It is semisimple and isogenous to $G^{\mathrm{ad},c}$, so it is $\mathbb R$-anisotropic and $\overline G^c(\mathbb R)$ is compact.

For $\mu\in Y$, let $\mu_c$ be the composite $\mathbb G_m\to G\to G^{\mathrm{ad},c}$. Since $\mu$ is compactifying and $G^{\mathrm{ad}}=G^{\mathrm{ad},nc}\times G^{\mathrm{ad},c}$ over $\mathbb Q$, the factor $\theta:=\mathrm{conj}_{\mu_c(-1)}$ is a Cartan involution of the real group $G^{\mathrm{ad},c}_{\mathbb R}$. That group has compact real points, so the identity is also a Cartan involution of it. Cartan involutions are conjugate under $G^{\mathrm{ad},c}(\mathbb R)$, so $\theta=\mathrm{id}$, and $\mu_c(-1)=1$ because $G^{\mathrm{ad},c}$ has trivial centre. (This is the paper's "takes $-1$ to $1$".) Then $\mu_c$ is twice a cocharacter, so every weight of $\mathrm{ad}\circ\mu_c$ is even. Minuscule means these weights lie in $\{-1,0,1\}$, so they are $0$, and $\mu_c$ is central in an adjoint group, hence trivial. So $\mu$ lands in $\ker(G\to G^{\mathrm{ad},c})$. Being connected, $\mu$ lands in $G^{nc}$ and has trivial image in $\overline G^c$.

So $H:=G^{nc}$ satisfies the hypotheses of Lemma 3.3. By Lemma 3.3(1), $(G^{nc},Y)$ is a Shimura datum. It is NCF. First, $(G^{nc})^{\mathrm{ad}}=G^{\mathrm{ad},nc}$: the image of $\ker(G\to G^{\mathrm{ad},c})$ in $G^{\mathrm{ad}}$ is $G^{\mathrm{ad},nc}$, and $G^{nc}$ has finite index in that kernel, so the image of $G^{nc}$ is a connected finite-index subgroup of the connected group $G^{\mathrm{ad},nc}$, hence all of it; the kernel $G^{nc}\cap Z(G)$ is central in $G^{nc}$, and $G^{\mathrm{ad},nc}$ is adjoint. Second, if $\mu$ were trivial on a $\mathbb Q$-simple factor $F$ of $G^{\mathrm{ad},nc}$, the Cartan-involution condition would force $F(\mathbb R)$ to be compact, contrary to the definition. Also $\mu$ is $E$-special in $G^{nc}$, through the $\mathbb Q$-torus $(T\cap G^{nc})^\circ$, which is split by $E$ and contains the image of $\mu$.

**Step 1: transport to the twisted datum (p.42).** $\widetilde\mu$ factors through $(T\cap G^{nc})^\circ$. Indeed, the composite $R_{E,\mathbb C}\xrightarrow{\widetilde\mu}G$ does not depend on the choice of $\mathbb Q$-torus split by $E$ through which $\mu$ factors (`milne-consequences-deduction` [S6]: compare via the intersection of two such tori and use uniqueness in the universal property of p.26), so we may compute it with the torus $(T\cap G^{nc})^\circ$. Hence $\widetilde\phi:=\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde b:=\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$ are the same for $G$ and for $G^{nc}$. They take values in $G^{nc}$. Put $G':={}^{\tau,\mu,\alpha}G$ and $b:=b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}=\mathrm{ad}\,\widetilde b$.

Since $G^{nc}$ is normal, conjugation by $h\in G^{nc}$ acts on $G/G^{nc}$ as conjugation by the image of $h$, which is trivial. Let $H':={}^{\tau,\mu,\alpha}(G^{nc})$, the inner twist of $G^{nc}$ by the same $G^{nc}$-valued cocycle. It is a connected normal reductive $\mathbb Q$-subgroup of $G'$, and $G'/H'=\overline G^c$, since the inner twist does not change the quotient. (We use $H'$, and do not need to identify it with $(G')^{nc}$.) **Lemma 3.3 applies to $(G',H')$.** $(G',{}^{\tau,\mu,\alpha}Y)$ is a Shimura datum (§2.5); $(G'/H')(\mathbb R)=\overline G^c(\mathbb R)$ is compact; and ${}^\tau\mu\in{}^{\tau,\mu,\alpha}Y$ (p.35) factors through $(T\cap G^{nc})^\circ\subset H'$, so it has trivial image in $G'/H'$. **The $Y$'s match.** Write ${}^{\tau,\mu,\alpha}Y_{G^{nc}}$ for the $Y$ of the twisted NCF datum, i.e. the codomain datum of $\Phi^{nc}$. It is an $H'(\mathbb R)$-class containing ${}^\tau\mu$ (p.35 applied to $G^{nc}$). By Lemma 3.3(1) for $(G',H')$, ${}^{\tau,\mu,\alpha}Y$ is also a single $H'(\mathbb R)$-class containing ${}^\tau\mu$, so the two are equal. $\mathrm{conj}_b$ maps $G(\mathbb A^\infty)\to G'(\mathbb A^\infty)$ isomorphically [§3.2] and $G^{nc}(\mathbb A^\infty)$ onto $H'(\mathbb A^\infty)$ (as $\widetilde b\in G^{nc}(\mathbb A_E^\infty)$). It induces the identity on $\overline G^c(\mathbb A^\infty)$, since $\widetilde b\in G^{nc}(\mathbb A^\infty_E)$.

*Claim:* $G(\mathbb Q)$ and $G'(\mathbb Q)$ have the same image in $\overline G^c(\mathbb Q)$. Let $\gamma\in G(\mathbb Q)$ and $\mu':=\mathrm{conj}_{\gamma^{-1}}\circ\mu$, which is $E$-special in $G^{nc}$. Then $\widetilde\phi_{\mu'}=\mathrm{conj}_{\gamma^{-1}}\widetilde\phi$, because $\widetilde{\mu'}=\mathrm{conj}_{\gamma^{-1}}\circ\widetilde\mu$ and $\gamma$ is rational. By shim2 p.37 (5) applied to $G^{nc}$, there is $\gamma_*:=\gamma_{E,\tau,\alpha,\mu,\mu'}\in G^{nc}(E)$ with $\widetilde\phi_{\mu'}(\sigma)\widetilde\phi(\sigma)^{-1}=\gamma_*\widetilde\phi(\sigma){}^\sigma\gamma_*^{-1}\widetilde\phi(\sigma)^{-1}$. Substituting gives $\gamma\gamma_*=\mathrm{conj}_{\phi^{\mathrm{ad}}(\sigma)}({}^\sigma(\gamma\gamma_*))$ for all $\sigma$, i.e. $\gamma\gamma_*\in G'(\mathbb Q)$. Its image in $\overline G^c$ equals that of $\gamma$. *Reverse inclusion.* First, ${}^{1,\mu,1}(G,Y)=(G,Y)$ with trivial twist and $b^{\mathrm{ad}}_{E,1,1,\mu}=1$. Indeed, the p.36 product formulas with $\tau_1=\tau_2=1$, $\alpha_1=\alpha_2=1$ give $\phi^{\mathrm{ad}}_{E,1,1,\mu}(\sigma)=\phi^{\mathrm{ad}}_{E,1,1,\mu}(\sigma)^2$ and $b^{\mathrm{ad}}_{E,1,1,\mu}=(b^{\mathrm{ad}}_{E,1,1,\mu})^2$, so both are trivial. Applying the same product formulas with $(\tau_1,\alpha_1)=(\tau^{-1},\alpha^{-1})$ and $(\tau_2,\alpha_2)=(\tau,\alpha)$ gives ${}^{\tau^{-1},{}^\tau\mu,\alpha^{-1}}(G')=(G,Y)$, as an inner twist by a $G^{nc}$-valued cocycle, hence compatibly with the identification $\overline{G'}^c=\overline G^c$. Now ${}^\tau\mu$ is $E$-special in $G'$ and lies in $H'$ (via $T$, as above). So the forward argument, applied to $(G',H',{}^\tau\mu,\tau^{-1},\alpha^{-1})$ with $H'$ in the role of $G^{nc}$, shows that the image of $G'(\mathbb Q)$ lies in the image of $G(\mathbb Q)$. That argument uses only that the cocycles are valued in the normal subgroup with quotient $\overline G^c$, and p.37 (5) for that subgroup. (Check identity (g) verifies the substitution step.)

Now take $\gamma\in G(\mathbb Q)$ and $\delta\in G'(\mathbb Q)$ with the same image in $\overline G^c$. Then $\mathrm{conj}_b(\gamma)\delta^{-1}\in\ker(G'\to\overline G^c)(\mathbb A^\infty)=H'(\mathbb A^\infty)$. So $\mathrm{conj}_b(G(\mathbb Q)G^{nc}(\mathbb A^\infty))\subset G'(\mathbb Q)H'(\mathbb A^\infty)$, and symmetrically we get equality. Hence $h\mapsto\mathrm{conj}_b(h)$ induces a bijection
$$G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U\xrightarrow\sim G'(\mathbb Q)H'(\mathbb A^\infty)\backslash G'(\mathbb A^\infty)/\mathrm{conj}_b(U),$$
and $\mathrm{conj}_b(hUh^{-1}\cap G^{nc}(\mathbb A^\infty))=\mathrm{conj}_b(h)\mathrm{conj}_b(U)\mathrm{conj}_b(h)^{-1}\cap H'(\mathbb A^\infty)$.

**Step 2: definition (p.43), for small levels.** Let $U\subset U_0(G,G^{nc})$ with $\mathrm{conj}_b(U)\subset U_0(G',H')$. Such $U$ are cofinal: by the cofinality remark in Lemma 3.3, every open compact subgroup contains an open subgroup of this kind that is normal in it. Fix representatives $h$ of $G(\mathbb Q)G^{nc}(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$. Write $U_h:=hUh^{-1}\cap G^{nc}(\mathbb A^\infty)$ and $\iota_h:=\mathrm{Sh}(h^{-1},i)$, and similarly $\iota'_{h'}:=\mathrm{Sh}(h'^{-1},i')$ on the $G'$ side. The component levels $U_h$, and likewise $\mathrm{conj}_b(U_h)$ for $H'$, are sufficiently small in the §3.3 sense. This is shown in the proof of Lemma 3.3(5): $(U_h)^{\mathrm{ad}}_v$ lies in a conjugate of $U^{\mathrm{ad}}_v$, and $H^{\mathrm{ad}}\subset G^{\mathrm{ad}}$. So the p.38 composition law applies to all the maps below. Lemma 3.3(5) for $(G,G^{nc},U)$ gives $\coprod_h\iota_h:\coprod_h\mathrm{Sh}(G^{nc},Y)_{U_h}\xrightarrow\sim\mathrm{Sh}(G,Y)_U$. Base change by $\tau$ preserves this. By Step 1, Lemma 3.3(5) for $(G',H',\mathrm{conj}_bU)$ with representatives $\mathrm{conj}_b(h)$ gives $\coprod_h\iota'_{\mathrm{conj}_b h}:\coprod_h\mathrm{Sh}(H',{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_b(U_h)}\xrightarrow\sim\mathrm{Sh}(G',{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_bU}$. Define
$$\Phi(\tau,\mu,\alpha)\circ{}^\tau\iota_h:=\iota'_{\mathrm{conj}_b(h)}\circ\Phi^{nc}(\tau,\mu,\alpha)_{U_h}\quad\text{on }\tau\mathrm{Sh}(G^{nc},Y)_{U_h}.$$
Each $\Phi^{nc}_{U_h}$ is an isomorphism onto $\mathrm{Sh}(H',\cdot)_{\mathrm{conj}_b(U_h)}$, so $\Phi(\tau,\mu,\alpha)$ is an isomorphism.

**Step 3: independence of representatives (p.42–43).** Let $h'=g\gamma hu$ with $g\in G^{nc}(\mathbb A^\infty)$, $\gamma\in G(\mathbb Q)$, $u\in U$. Then $\iota_{h'}\circ\mathrm{Sh}(g,\mathrm{conj}_\gamma)=\iota_h$, by the composition law (shim2 p.38 (1)) and $\mathrm{Sh}(u\gamma^{-1},\mathrm{conj}_\gamma)=1$ (p.39 (3)). The element identity is $h'^{-1}g=u^{-1}h^{-1}\gamma^{-1}$. With $\gamma_*$ as in Step 1, put $\delta:=\gamma\gamma_*\in G'(\mathbb Q)$ and $g':=\mathrm{conj}_b(g\gamma)\gamma_*^{-1}\gamma^{-1}$. Then $g'\in H'(\mathbb A^\infty)$, since its image in $\overline G^c$ is trivial, and $\mathrm{conj}_b(h')=g'\delta\,\mathrm{conj}_b(h)\mathrm{conj}_b(u)$. So by the same identity on the $G'$ side, $\iota'_{\mathrm{conj}_bh'}\circ\mathrm{Sh}(g',\mathrm{conj}_\delta)=\iota'_{\mathrm{conj}_bh}$. It therefore suffices to show
$$\Phi^{nc}(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,\mathrm{conj}_\gamma)=\mathrm{Sh}(g',\mathrm{conj}_\delta)\circ\Phi^{nc}(\tau,\mu,\alpha).$$
Here $\mathrm{conj}_\gamma$ is an automorphism of the NCF datum $(G^{nc},Y)$ with $\mathrm{conj}_\gamma\circ\mu'=\mu$. By `milne-conjugation-ncf-import` item 2, an imported hypothesis for NCF data (`milne-consequences-deduction` item 2 would also do). With $f=\mathrm{conj}_\gamma$ and $\mu_1=\mu'$, and ${}^{\tau,\mu',\alpha}f=\mathrm{conj}_\gamma$ on underlying groups [§2.5], it gives $\Phi^{nc}(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,\mathrm{conj}_\gamma)=\mathrm{Sh}(\mathrm{conj}_b(g),\mathrm{conj}_\gamma)\circ\Phi^{nc}(\tau,\mu',\alpha)$. By import (B) with $(\mu_1,\mu_2)=(\mu,\mu')$, $\Phi^{nc}(\tau,\mu',\alpha)=\mathrm{Sh}(b'\gamma_*^{-1},\mathrm{conj}_{\gamma_*})\circ\Phi^{nc}(\tau,\mu,\alpha)$, where $b':=b_{E,\tau,\alpha,\mu,\mu'}=\mathrm{conj}_{\gamma^{-1}}(\widetilde b)\widetilde b^{-1}$. Composing, the first entry is $\mathrm{conj}_b(g)\gamma b'\gamma_*^{-1}\gamma^{-1}$, and the automorphism is $\mathrm{conj}_{\gamma\gamma_*}$. Finally $\gamma b'=\widetilde b\gamma\widetilde b^{-1}=\mathrm{conj}_b(\gamma)$, so the first entry equals $g'$. (Check identities (a)–(c).)

**Step 4: base point and Hecke equivariance (p.43–44).** By Step 3 we may take $h=1$ as the representative of its class. Then $\Phi({}^\tau[(1,\mu)])=\iota'_1(\Phi^{nc}({}^\tau[(1,\mu)]))=[(1,{}^\tau\mu)]$, at every small level.

Let $gU_1g^{-1}\subset U_2$, with both levels small. For a representative $h$ for $U_1$, set $h_2:=hg^{-1}$. Then $\mathrm{Sh}(g,1)\circ\iota_h=\iota_{h_2}\circ\mathrm{Sh}(1,1)$, where $\mathrm{Sh}(1,1):\mathrm{Sh}(G^{nc})_{hU_1h^{-1}\cap G^{nc}}\to\mathrm{Sh}(G^{nc})_{h_2U_2h_2^{-1}\cap G^{nc}}$ is the transition map. By Step 3 we may compute $\Phi_{U_2}$ using the representative $h_2$. Using level-compatibility of $\Phi^{nc}$:
$$\Phi_{U_2}\circ{}^\tau\mathrm{Sh}(g,1)\circ{}^\tau\iota_h=\iota'_{\mathrm{conj}_b(h_2)}\circ\mathrm{Sh}(1,1)\circ\Phi^{nc},$$
$$\mathrm{Sh}(\mathrm{conj}_bg,1)\circ\Phi_{U_1}\circ{}^\tau\iota_h=\mathrm{Sh}(\mathrm{conj}_b(g)\mathrm{conj}_b(h)^{-1},i')\circ\Phi^{nc}=\iota'_{\mathrm{conj}_b(h_2)}\circ\mathrm{Sh}(1,1)\circ\Phi^{nc}.$$
So the two sides agree on every component (check identity (d)).

**Step 5: all levels.** For an arbitrary open compact $U$, choose a small $V\lhd U$ as in Step 2. Then $\mathrm{Sh}(G,Y)_U=\mathrm{Sh}(G,Y)_V/U$ (p.38), and base change along $\tau$ commutes with this finite quotient. By Step 4, $\Phi_V$ intertwines the action of $u\in U$, namely ${}^\tau\mathrm{Sh}(u,1)$, with that of $\mathrm{Sh}(\mathrm{conj}_b u,1)$. So it descends to an isomorphism $\Phi_U:\tau\mathrm{Sh}(G,Y)_U\to\mathrm{Sh}(G',\cdot)_{\mathrm{conj}_bV}/\mathrm{conj}_bU=\mathrm{Sh}(G',\cdot)_{\mathrm{conj}_bU}$. This is independent of $V$ (compare two choices through $V\cap V'$, using level-compatibility). The base-point property passes to the quotient, since $\mathrm{Sh}(1,1):\mathrm{Sh}_V\to\mathrm{Sh}_U$ maps $[(1,\mu)]$ to $[(1,\mu)]$. For Hecke at arbitrary $(U_1,U_2)$ with $gU_1g^{-1}\subset U_2$, choose small $V_2\lhd U_2$, then small $V_1\lhd U_1$ with $gV_1g^{-1}\subset V_2$. The small-level relation $\Phi_{V_2}\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_bg,1)\circ\Phi_{V_1}$ (Step 4) is compatible with the quotient maps $\mathrm{Sh}(1,1):\mathrm{Sh}_{V_i}\to\mathrm{Sh}_{U_i}$ on both sides. Those maps are surjective quotient maps (categorical quotients), so the relation descends to $(U_1,U_2)$. Level-compatibility is the case $g=1$.

**Step 6: uniqueness.** This is `milne-consequences-deduction` (U), with $\beta=\mathrm{conj}_b$.

**Step 7: (B), Thm 3.4(5) (p.44).** Let $\mu_1,\mu_2$ be $E$-special, $b_j:=b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_j}$, $b:=b_{E,\tau,\alpha,\mu_1,\mu_2}$ and $\gamma_*:=\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$. Compute these for $G^{nc}$. They are valid for $G$, because the $\widetilde\phi,\widetilde b$ agree, so the defining relation of p.37 (5) holds in $G$ too. The right side of (B) is insensitive to the choice of $\gamma_*$ (p.37 (5) and p.39 (3)). It suffices to check at small levels on each component $\tau\mathrm{Sh}(G^{nc},Y)_{U_h}$, because both sides descend as in Step 5. There, using import (B) for $G^{nc}$:
$$\Phi(\tau,\mu_2,\alpha)\circ{}^\tau\iota_h=\iota'_{\mathrm{conj}_{b_2}h}\circ\mathrm{Sh}(b\gamma_*^{-1},\mathrm{conj}_{\gamma_*})\circ\Phi^{nc}(\tau,\mu_1,\alpha),$$
$$\mathrm{Sh}(b\gamma_*^{-1},\mathrm{conj}_{\gamma_*})\circ\Phi(\tau,\mu_1,\alpha)\circ{}^\tau\iota_h=\mathrm{Sh}(b\gamma_*^{-1},\mathrm{conj}_{\gamma_*})\circ\iota'_{\mathrm{conj}_{b_1}h}\circ\Phi^{nc}(\tau,\mu_1,\alpha).$$
By the composition law the outer maps are $\mathrm{Sh}(\mathrm{conj}_{b_2}(h)^{-1}b\gamma_*^{-1},i'\mathrm{conj}_{\gamma_*})$ and $\mathrm{Sh}(b\,\mathrm{conj}_{b_1}(h)^{-1}\gamma_*^{-1},\mathrm{conj}_{\gamma_*}i')$. Since $i'$ commutes with $\mathrm{conj}_{\gamma_*}$, these are equal if $\mathrm{conj}_b\circ\mathrm{conj}_{b_1}=\mathrm{conj}_{b_2}$ on $G(\mathbb A^\infty)$. That holds because $\mathrm{ad}\,b=b_2b_1^{-1}$ (p.36 (1)); see check identity (e).

**Step 8: Thm 3.4(1)–(4).** Steps 2–6 give (A) for every Deligne Shimura datum: the twisted data ${}^{\tau,\mu,\alpha}(G,Y)$, tori, and arbitrary sources and targets of morphisms are all Deligne data. So `milne-consequences-deduction` applies and yields items 1–4. $\square$

## Notes

**Revision of 2026-12-09.** The previous proof sketch ("an auxiliary NCF datum $(G',Y')$ … transfer (1)–(5) through Lemma 3.3") did not match the paper. It has been replaced by the p.41–44 argument, which runs on $H=G^{nc}$ inside $G$ and needs no auxiliary datum. The paper proves only (A) and (B) for non-NCF data. It then obtains (1)–(4) "as noted immediately after the statement of that theorem", i.e. by the step now carded as [[milne-consequences-deduction]].

**Statement change.** The statement was unlocked and is now explicit. (A) and (B) are written out; the old statement had "(1)–(5)" as a parenthetical. The base point is written ${}^\tau[(1,\mu)]\mapsto[(1,{}^\tau\mu)]$, as in Thm 3.2, where Thm 3.4 prints the shorthand "$(\mu,1)\mapsto({}^\tau\mu,1)$". Items (1)–(4) are given by reference to the deduction card, which has the $f\circ\mu_1$ and $(\mathrm{ad}\widetilde\mu)(\gamma)$ typo fixes. The mathematical content is the paper's.

**Level restriction.** Lemma 3.3(3)–(5) are now proved only for $U\subset U_0$, because the paper's §3.3 "sufficiently small" does not give (3). Steps 2–4 therefore work at such levels, for both $G$ and the twisted $G'$, and Step 5 descends to all $U$. In the paper this is silent: p.41 applies Lemma 3.3 for "sufficiently small" $U$.

**Paper errata noticed.**
- p.44 writes $b_{E,\tau,\alpha,b_1,b_2}$ for $b_{E,\tau,\alpha,\mu_1,\mu_2}$.
- p.43–44 writes $\mathrm{Sh}(G,Y)_{hU_1h^{-1}\cap G^{nc}(\mathbb A^\infty)}$ for $\mathrm{Sh}(G^{nc},Y)_{\dots}$.
- In the Hecke step, the level $\mathrm{conj}_{b}hg^{-1}(U_2)$ should be read as the conjugate of $U_2$ by $\mathrm{conj}_b(hg^{-1})$.
- p.37 (5) prints $\widetilde\phi_{\mu_2}={}^\gamma\widetilde\phi_{\mu_2}$, presumably for ${}^\gamma\widetilde\phi_{\mu_1}$.
- Thm 3.2's remark (p.39) gives the ambiguity of $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$ as ${}^{\tau,\mu_2,\alpha}G(\mathbb Q)$, but p.37 (5) and a direct computation give ${}^{\tau,\mu_1,\alpha}G(\mathbb Q)$.

**Inputs still imported.** Milne's theorem for NCF data, in the form of `milne-conjugation-ncf-import` (A) and (B); the §3.2/§2.5 identities for twisted data (draft excerpts); and §3.3 facts (density, quotients). Step 3 uses item 2 of the import, for the NCF datum $(G^{nc},Y)$; it is the only one of the import's items 1–4 used here. (The deduction card's item 2 would give the same identity from (A) alone.)

**Referee round 1 (GAP, 2c89b37)** found six gaps; all are addressed in this version.
- (1) The reverse inclusion is now argued via triviality of the $(1,1)$-twist, from the p.36 product formulas.
- (2) Lemma 3.3 is applied to $(G',H')$ with $H':={}^{\tau,\mu,\alpha}G^{nc}$, and its hypotheses are checked; the two $Y$'s are shown to be equal.
- (3) Smallness of $U_h$ is cited from Lemma 3.3's proof.
- (4) Step 3 now uses import item 2 directly.
- (5) "iff" is changed to "if".
- (6) The descent in Step 5 is spelled out.
- Check identity (g) adds the twisted-cocycle substitution.

**Re-check after upstream revision (2026-12-09).** `milne-consequences-deduction` was revised (pair-indexed item 2, torus-independence of $\widetilde\mu$ in [S6], explicit $V_1$ in [S1]) and re-PASSed. Its (U) and items 1–4 are unchanged in content, so Steps 6 and 8 still fit. Small edits made here, all from the previous PASS's non-blocking remarks: Step 0 now proves $(G^{nc})^{\mathrm{ad}}=G^{\mathrm{ad},nc}$; Step 1 drops the undefined $G^c$ and uses normality of $G^{nc}$ only, and justifies "$\widetilde\phi,\widetilde b$ are the same for $G$ and $G^{nc}$" by the torus-independence of $\widetilde\mu$ (deduction card [S6]); the Notes line on which import item Step 3 uses was corrected.

**Referee round (PASS, 1be5316).** No blocking issues. Minor remarks:
- Step 1 cites an internal step [S6] of an upstream card plus the p.26 excerpt, which is not inlined.
- Smallness of the $U_h$ in Step 2 leans on the upstream Lemma 3.3 proof and on a conjugation-invariant reading of the §3.3 definition.
- The import card's (B) parenthetical gives the $\gamma$-ambiguity group as ${}^{\tau,\mu_2,\alpha}G(\mathbb Q)$; it should be ${}^{\tau,\mu_1,\alpha}G(\mathbb Q)$ (already logged under errata above). This card uses the correct version.
- Check identities (c, first assert) and (f) are trivially true; (a), (b), (d), (e), (g) are substantive, with a negative control.
The cited excerpts are still `draft` and need human verification.
