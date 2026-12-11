+++
title = "Deduction of the cocycle, functoriality, special-point and torus properties from uniqueness of the conjugation isomorphism"
lifecycle = "active"
deps = []
conventions = [
    "shimura_datum",
    "sh_gf",
    "phi_conj",
]
sources = [
    "shim2#section-2-5-twisted-data-induced-morphisms-and",
    "shim2#section-3-1-3-2-special-points-lemma-3-1-and",
    "shim2#section-2-6-universal-property-of-r-e-c-and-the",
    "shim2#section-3-2-adjoint-twisting-data-and",
    "shim2#section-3-3-properties-of-sh-g-f-torus",
    "shim2#section-3-3-sufficiently-small-subgroups-and",
    "shim2#theorem-3-2-milne-conjugation-of-ncf-shimura",
]

[[checks]]
id = "milne_consequences_toy"
kind = "falsification"
path = "checks/milne_consequences_toy.py"
runner = "py"
fresh_checker = false
description = "Finite model of Sh(g,f): composition law, uniqueness from Hecke-orbit density (and its failure without it), the base-point condition in the (1)-type step, items 2 and 3; plus a cubic-torus check that tau(mu) stays in X_*(T) for T over Q (and fails for a non-rational torus)."
+++

## Statement

Notation is that of shim2 §3.2–3.3 (excerpts `section-3-2-adjoint-twisting-data-and`, `section-3-3-properties-of-sh-g-f-torus`, `section-3-3-sufficiently-small-subgroups-and`). In particular $\mathrm{Sh}(g,f)$ is the map $[(a,y)]\mapsto[(f(a)g^{-1},f(y))]$, and all maps below are families indexed by the level, compatible with the transition maps $\mathrm{Sh}(1,1)$. Fix a finite Galois $E/\mathbb Q$. For a Deligne Shimura datum $(G,Y)$, an $E$-special $\mu\in Y$, $\tau\in\mathrm{Aut}(\mathbb C)$ and $\alpha\in\widetilde S_{E,\mathbb C}(E)$ above $\tau|_{\mathbb C^{\mathrm{alg}}}$, write $b_\alpha=b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}$ when the rest is clear.

**Property $(\mathrm A)$ for $(G,Y,\mu,\tau,\alpha)$:** there is a family of morphisms
$$\Phi(\tau,\mu,\alpha):\tau\mathrm{Sh}(G,Y)_U\to\mathrm{Sh}({}^{\tau,\mu,\alpha}G,{}^{\tau,\mu,\alpha}Y)_{\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(U)},$$
one for each open compact $U\subset G(\mathbb A^\infty)$ and compatible with the transition maps, such that
- (base point) $\Phi(\tau,\mu,\alpha)({}^\tau[(1,\mu)])=[(1,{}^\tau\mu)]$ at every level;
- (Hecke) $\Phi(\tau,\mu,\alpha)\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}}(g),1)\circ\Phi(\tau,\mu,\alpha)$ for all $g\in G(\mathbb A^\infty)$.

**Claim.**

(U) *Uniqueness.* Let $(G',Y')$ be a Shimura datum and $\beta:G(\mathbb A^\infty)\to G'(\mathbb A^\infty)$ a homomorphism. Let $\Psi,\Psi'$ be two families of morphisms $\tau\mathrm{Sh}(G,Y)_U\to\mathrm{Sh}(G',Y')_{U'}$, indexed by pairs of open compact subgroups with $\beta(U)\subset U'$ and compatible with the transition maps $\mathrm{Sh}(1,1)$ on both sides. Suppose both satisfy $\Psi\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\beta(g),1)\circ\Psi$ for all $g$, and that they agree at ${}^\tau[(1,\mu)]$ at every level. Then $\Psi=\Psi'$. A family $\Psi_U$ with target level $\beta(U)$, as in (A), is treated as pair-indexed by setting $\Psi_{U,U'}:=\mathrm{Sh}(1,1)\circ\Psi_U$ for $\beta(U)\subset U'$. The hypotheses then reduce to those of (A), by [S1]. In particular a family as in (A) is unique.

Now assume (A) for every Deligne Shimura datum, every $E$-special point and every $(\tau,\alpha)$ as above. (It is enough to assume it for the data named below.) Then:

1. For $\gamma\in S_{E,\mathbb C}(E)$: $\Phi(\tau,\mu,\alpha\gamma)=\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\,\widetilde\mu)(\gamma)^{-1}})\circ\Phi(\tau,\mu,\alpha)$. Here $\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\,\widetilde\mu)(\gamma)^{-1}})$ fixes the base point $[(1,{}^\tau\mu)]$.
2. Let $f:(G_1,Y_1)\to(G_2,Y_2)$ be a morphism of Deligne Shimura data, $g\in G_2(\mathbb A^\infty)$, and $\mu_1\in Y_1$ an $E$-special point. Then $f\circ\mu_1$ is $E$-special and
$$\Phi(\tau,f\circ\mu_1,\alpha)\circ{}^\tau\mathrm{Sh}(g,f)=\mathrm{Sh}(\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f\circ\mu_1}}(g),{}^{\tau,\mu_1,\alpha}f)\circ\Phi(\tau,\mu_1,\alpha).$$
3. For $\alpha_i$ above $\tau_i$ ($i=1,2$): $\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)=\Phi(\tau_1,{}^{\tau_2}\mu,\alpha_1)\circ{}^{\tau_1}\Phi(\tau_2,\mu,\alpha_2)$. Here $\Phi(\tau_1,{}^{\tau_2}\mu,\alpha_1)$ is the map of (A) for the datum ${}^{\tau_2,\mu,\alpha_2}(G,Y)$ and its $E$-special point ${}^{\tau_2}\mu$.
4. If $G=T$ is a torus: $\Phi(\tau,\mu,\alpha)\circ\tau\circ\Pi_{T,\{\mu\}}=\Pi_{T,\{{}^\tau\mu\}}$.

Property (B) (change of special point) is not used.

## Proof

**Inputs.** All are from shim2; the excerpts are named in brackets.

- [S1] (p.38 (1)) $\mathrm{Sh}(g_1,f_1)\circ\mathrm{Sh}(g_2,f_2)=\mathrm{Sh}(g_1f_1(g_2),f_1f_2)$. Hence:
  - $\mathrm{Sh}(g,f)=\mathrm{Sh}(g,1)\circ\mathrm{Sh}(1,f)$;
  - $\mathrm{Sh}(1,f)\circ\mathrm{Sh}(g,1)=\mathrm{Sh}(f(g),1)\circ\mathrm{Sh}(1,f)$;
  - for $h\in G(\mathbb A^\infty)$ and any level $U$, $\mathrm{Sh}(h^{-1},1):\mathrm{Sh}_{hUh^{-1}}\to\mathrm{Sh}_U$ sends $[(1,y)]$ to $[(h,y)]$.
  These hold at every level, not only for sufficiently small ones. For arbitrary $U$, $\mathrm{Sh}(G,Y)_U=\mathrm{Sh}(G,Y)_V/U$ with $V\lhd U$ sufficiently small (p.38), so $\mathrm{Sh}(G,Y)_U(\mathbb C)=G(\mathbb Q)\backslash(G(\mathbb A^\infty)/U\times Y)$. $\mathrm{Sh}(g,f)$ at arbitrary levels is constructed as follows. Given $U_1,U_2$ with $gf(U_1)g^{-1}\subset U_2$, choose sufficiently small $V_2\lhd U_2$ and then a sufficiently small $V_1\lhd U_1$ with $gf(V_1)g^{-1}\subset V_2$. Such $V_1$ exists: $W:=\{u\in U_1:gf(u)g^{-1}\in V_2\}$ is an open subgroup of the compact group $U_1$, so it has finite index and its normal core $W^\circ:=\bigcap_{u\in U_1}uWu^{-1}$ is a finite intersection, hence an open normal subgroup of $U_1$. Take a sufficiently small open $V_0\lhd U_1$ (p.38) and put $V_1:=V_0\cap W^\circ$. It is open and normal in $U_1$. It is sufficiently small because the definition (p.38) is inherited by open subgroups: $(V_1)^{\mathrm{ad}}_v\subset(V_0)^{\mathrm{ad}}_v$ for every $v$. By the small-level composition law, $\mathrm{Sh}(g,f)_{V_1,V_2}\circ\mathrm{Sh}(u_1,1)=\mathrm{Sh}(gf(u_1)g^{-1},1)\circ\mathrm{Sh}(g,f)_{V_1,V_2}$ for $u_1\in U_1$, with $gf(u_1)g^{-1}\in U_2$. So it descends to the finite (categorical) quotients $\mathrm{Sh}_{V_1}/U_1\to\mathrm{Sh}_{V_2}/U_2$. On $\mathbb C$-points it is given by the same formula, which also shows independence of $(V_1,V_2)$. Morphisms from a reduced variety to a separated one are determined by their $\mathbb C$-points, so the composition law follows at all levels from the point formula.
- [S2] (p.39 (5)) For any $U$ and any point $x$ of the tower, the image of $G(\mathbb A^\infty)x$ is dense in $\mathrm{Sh}(G,Y)_U(\mathbb C)$ in the analytic topology. $\mathrm{Sh}(G,Y)_U$ is a normal (so reduced) quasi-projective variety (p.38).
- [S3] (p.35–36) $\mathrm{conj}_{b_\alpha}:G\times\mathbb A^\infty\xrightarrow\sim{}^{\tau,\mu,\alpha}G\times\mathbb A^\infty$, and ${}^\tau\mu\in{}^{\tau,\mu,\alpha}Y$.
- [S4] (p.36) For $\gamma\in S_{E,\mathbb C}(E)$, $\mathrm{conj}_{(\mathrm{ad}\widetilde\mu)(\gamma)}:{}^{\tau,\mu,\alpha}(G,Y)\xrightarrow\sim{}^{\tau,\mu,\alpha\gamma^{-1}}(G,Y)$ is an isomorphism of Shimura data, and $b^{\mathrm{ad}}_{E,\tau,\alpha\gamma^{-1},\mu}=(\mathrm{ad}\widetilde\mu)(\gamma)\,b^{\mathrm{ad}}_{E,\tau,\alpha,\mu}$.
- [S5] (p.36) ${}^{\tau_1\tau_2,\mu,\alpha_1\alpha_2}(G,Y)={}^{\tau_1,{}^{\tau_2}\mu,\alpha_1}({}^{\tau_2,\mu,\alpha_2}(G,Y))$ and $b^{\mathrm{ad}}_{E,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=b^{\mathrm{ad}}_{E,\tau_1,\alpha_1,{}^{\tau_2}\mu}\,b^{\mathrm{ad}}_{E,\tau_2,\alpha_2,\mu}$.
- [S6] (p.36, and §2.5 p.25–26) For $f$ as in 2, there is a morphism ${}^{\tau,\mu_1,\alpha}f:{}^{\tau,\mu_1,\alpha}(G_1,Y_1)\to{}^{\tau,f(\mu_1),\alpha}(G_2,Y_2)$ with $\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,f(\mu_1)}}\circ f={}^{\tau,\mu_1,\alpha}f\circ\mathrm{conj}_{b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_1}}$. Here ${}^{\tau,\mu_1,\alpha}f$ is ${}^{(\tau,\widetilde\phi_{\mu_1},\widetilde b_{\mu_1})}f$, and its target is ${}^{f(\tau,\widetilde\phi_{\mu_1},\widetilde b_{\mu_1})}(G_2,Y_2)={}^{\tau,f\circ\mu_1,\alpha}(G_2,Y_2)$. The reason: $f\circ\widetilde\mu_1:R_{E,\mathbb C}\to f(T_1)$ satisfies $(f\circ\widetilde\mu_1)\circ\mu^{\mathrm{can}}=f\circ\mu_1$, so by the universal property (p.26, excerpt `section-2-6-universal-property-of-r-e-c-and-the`), $\widetilde{f\circ\mu_1}=f\circ\widetilde\mu_1$ when $\widetilde{f\circ\mu_1}$ is computed using the torus $f(T_1)$, which is a $\mathbb Q$-torus split by $E$. This is legitimate because the composite $R_{E,\mathbb C}\xrightarrow{\widetilde\mu}T\subset G$ used on p.34 does not depend on the chosen torus $T$. Indeed, if $\mu$ factors through two such tori $T,T'$, it factors through $T'':=(T\cap T')^0$. This is a $\mathbb Q$-torus, split by $E$ as a subtorus of a split torus. By uniqueness in the universal property, $\widetilde\mu_T$ and $\widetilde\mu_{T'}$ both equal $R_{E,\mathbb C}\xrightarrow{\widetilde\mu_{T''}}T''\subset T,T'$. Hence $\widetilde\phi_{f\circ\mu_1}=f\circ\widetilde\phi_{\mu_1}$ and $\widetilde b_{f\circ\mu_1}=f(\widetilde b_{\mu_1})$, by the definitions on p.34. By §2.5 (p.25: "$f:({}^\phi G_1,{}^{\tau,\phi}Y_1)\to({}^{f\circ\phi}G_2,{}^{\tau,f\circ\phi}Y_2)$"), ${}^{(\tau,\phi,b)}f$ is $f$ itself on the underlying groups over $E$, and ${}^{\tau,\phi}Y$ is the $\phi G(\mathbb R)$-class inside the geometric conjugacy class $\tau[Y]_G$. So ${}^{\tau,\mu_1,\alpha}f\circ{}^\tau\mu_1=f\circ\tau(\mu_1)=\tau(f\circ\mu_1)={}^\tau(f\circ\mu_1)$, because $f$ is defined over $\mathbb Q$.
- [S7] (p.32–34, excerpt `section-3-1-3-2-special-points-lemma-3-1-and`) By definition (p.32), $\mu$ factors through a $\mathbb Q$-torus $T\subset G$ split by $E$. Then $\widetilde\mu:R_{E,\mathbb C}\to T$, and $\mathrm{ad}\widetilde\mu:S_{E,\mathbb C}\to T^{\mathrm{ad}}\subset G^{\mathrm{ad}}$, where $T^{\mathrm{ad}}$ is the image of $T$ in $G^{\mathrm{ad}}$. By the definition on p.34, $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\widetilde\phi_{\mathfrak a^+,\infty,\mu^{\mathrm{can}},\alpha})$ and $\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}=\widetilde\mu(\cdots)\in T(\mathbb A^\infty_E)$, so the twisting cocycle $\phi^{\mathrm{ad}}_{E,\tau,\alpha,\mu}$ takes values in $T^{\mathrm{ad}}(E)$. By p.34 (6), $\gamma\in S_{E,\mathbb C}(E)$ has a lift $\widetilde\gamma\in R_{E,\mathbb C}(E)$ with $\widetilde b_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}=\widetilde\mu(\widetilde\gamma)\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}$. Hence $(\mathrm{ad}\widetilde\mu)(\gamma)=\mathrm{ad}(\widetilde\mu(\widetilde\gamma))$ with $\widetilde\mu(\widetilde\gamma)\in T(E)$. So $T$, being commutative, is still a $\mathbb Q$-subtorus of ${}^{\tau,\mu,\alpha}G$, split by $E$, and ${}^\tau\mu=\tau\circ\mu\in X_*(T)$. Hence ${}^\tau\mu$ is $E$-special in ${}^{\tau,\mu,\alpha}(G,Y)$. Also ${}^{\tau,\mu,\alpha}(G,Y)$ is again a Deligne Shimura datum (§2.5).
- [S8] (p.25, excerpt `section-2-5-twisted-data-induced-morphisms-and`; p.38) For a torus, ${}^{\tau,\phi}(T,\{\mu\})=(T,\{{}^\tau\mu\})$ and $\Pi_{T,\{\mu\}}(T(\mathbb Q)tU)=[(t,\mu)]$.

Base change along $\tau$ is an isomorphism of schemes over $\mathrm{Spec}\,\tau$. It commutes with composition and with disjoint unions, and ${}^{\tau_1}({}^{\tau_2}X)=(\tau_1\tau_2)X$ canonically, compatibly with ${}^{\tau_1}({}^{\tau_2}x)={}^{\tau_1\tau_2}x$ on $\mathbb C$-points. The bijection $x\mapsto{}^\tau x$ from $X(\mathbb C)$ to $(\tau X)(\mathbb C)$ carries Zariski-closed sets to Zariski-closed sets.

**(U).** Fix $(U,U')$ with $\beta(U)\subset U'$, and $h\in G(\mathbb A^\infty)$. By [S1], ${}^\tau[(h,\mu)]_U={}^\tau\mathrm{Sh}(h^{-1},1)({}^\tau[(1,\mu)]_{hUh^{-1}})$. Using the Hecke relation at the pair $(hUh^{-1},\beta(h)U'\beta(h)^{-1})$, we get
$$\Psi_{U,U'}({}^\tau[(h,\mu)])=\mathrm{Sh}(\beta(h)^{-1},1)\big(\Psi_{hUh^{-1},\beta(h)U'\beta(h)^{-1}}({}^\tau[(1,\mu)])\big),$$
and likewise for $\Psi'$. The right-hand sides agree by the base-point hypothesis at that level. Thus $\Psi_{U,U'}$ and $\Psi'_{U,U'}$ agree on $S:=\{{}^\tau[(h,\mu)]_U:h\in G(\mathbb A^\infty)\}$. By [S2], $\{[(h,\mu)]_U\}$ is dense in $\mathrm{Sh}(G,Y)_U(\mathbb C)$ in the analytic topology, hence Zariski dense. By the remark on base change, $S$ is Zariski dense in $\tau\mathrm{Sh}(G,Y)_U$. The source is reduced and the target is separated, so the locus where two morphisms agree is closed, and it contains the dense set $S$. Hence $\Psi_{U,U'}=\Psi'_{U,U'}$. ($\tau$ is not continuous for the analytic topology, which is why we pass through Zariski density.)

**1.** Put $c:=(\mathrm{ad}\widetilde\mu)(\gamma)\in T^{\mathrm{ad}}(E)$. Since $S_{E,\mathbb C}(E)$ is a group, $\gamma^{-1}\in S_{E,\mathbb C}(E)$. Apply [S4] (p.36) to $\alpha$ and $\gamma^{-1}$; here $\alpha\cdot(\gamma^{-1})^{-1}=\alpha\gamma$. As $\mathrm{ad}\widetilde\mu$ is a homomorphism, $(\mathrm{ad}\widetilde\mu)(\gamma^{-1})=c^{-1}$. So [S4] gives an isomorphism of Shimura data $f_c:=\mathrm{conj}_{c^{-1}}:{}^{\tau,\mu,\alpha}(G,Y)\xrightarrow\sim{}^{\tau,\mu,\alpha\gamma}(G,Y)$ and $b_{\alpha\gamma}=c^{-1}b_\alpha$, i.e. $\mathrm{conj}_{c^{-1}}\circ\mathrm{conj}_{b_\alpha}=\mathrm{conj}_{b_{\alpha\gamma}}$. (The p.36 identity is stated for every $\gamma\in S_{E,\mathbb C}(E)$ and every admissible $\alpha$. So it already includes the fact that $\alpha\gamma^{-1}$ lies above $\tau$; likewise p.34 (6) defines $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha\gamma^{-1},\mu}$ under the p.34 hypothesis that the index has the same image as $\tau$. Applied to $\gamma^{-1}$, this shows that $\alpha\gamma$ lies above $\tau$, so $\Phi(\tau,\mu,\alpha\gamma)$ is defined.) By p.34 (6) applied to $\gamma^{-1}$, there is a lift $\widetilde\gamma'\in R_{E,\mathbb C}(E)$ of $\gamma^{-1}$, and $c^{-1}=\mathrm{ad}(\widetilde\mu(\widetilde\gamma'))$ with $\widetilde\mu(\widetilde\gamma')\in T(E)$.

Let $\Psi:=\mathrm{Sh}(1,f_c)\circ\Phi(\tau,\mu,\alpha)$. At level $U$ it lands in level $\mathrm{conj}_{c^{-1}}(\mathrm{conj}_{b_\alpha}U)=\mathrm{conj}_{b_{\alpha\gamma}}(U)$.

*Hecke:* by [S1], $\Psi\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(1,f_c)\mathrm{Sh}(\mathrm{conj}_{b_\alpha}g,1)\Phi=\mathrm{Sh}(\mathrm{conj}_{c^{-1}}\mathrm{conj}_{b_\alpha}g,1)\mathrm{Sh}(1,f_c)\Phi=\mathrm{Sh}(\mathrm{conj}_{b_{\alpha\gamma}}g,1)\Psi$.

*Base point (the step left open in `milne-conjugation-ncf-import`):* $\Psi({}^\tau[(1,\mu)])=\mathrm{Sh}(1,f_c)[(1,{}^\tau\mu)]=[(1,\mathrm{conj}_{c^{-1}}\circ{}^\tau\mu)]$. As shown above, $c^{-1}=\mathrm{ad}(\widetilde\mu(\widetilde\gamma'))$ with $\widetilde\mu(\widetilde\gamma')\in T(E)$. By [S7], ${}^\tau\mu\in X_*(T)$, and $T$ is commutative. So $\mathrm{conj}_{c^{-1}}$ fixes ${}^\tau\mu$, and $\Psi({}^\tau[(1,\mu)])=[(1,{}^\tau\mu)]$. Here the $E$-structures of ${}^{\tau,\mu,\alpha}G$ and $G$ coincide, so $\mathrm{conj}_{c^{-1}}$ acts on cocharacters over $\mathbb C$ by conjugation in $G(\mathbb C)$. (Any lift of $c$ to $G(\mathbb C)$ lies in $T(\mathbb C)Z(G)(\mathbb C)$ and also centralizes ${}^\tau\mu$.)

By (U) with $\beta=\mathrm{conj}_{b_{\alpha\gamma}}$, compared with $\Psi'=\Phi(\tau,\mu,\alpha\gamma)$ from (A), we get $\Psi=\Phi(\tau,\mu,\alpha\gamma)$.

**2.** $\mu_2:=f\circ\mu_1$ factors through the $\mathbb Q$-torus $f(T_1)$, which is split by $E$, so $\mu_2$ is $E$-special. Write $b_i=b^{\mathrm{ad}}_{E,\tau,\alpha,\mu_i}$, $f'={}^{\tau,\mu_1,\alpha}f$ and $\Phi_i=\Phi(\tau,\mu_i,\alpha)$. By [S1], ${}^\tau\mathrm{Sh}(g,f)={}^\tau\mathrm{Sh}(g,1)\circ{}^\tau\mathrm{Sh}(1,f)$ and $\mathrm{Sh}(\mathrm{conj}_{b_2}g,f')=\mathrm{Sh}(\mathrm{conj}_{b_2}g,1)\circ\mathrm{Sh}(1,f')$. Since $\Phi_2\circ{}^\tau\mathrm{Sh}(g,1)=\mathrm{Sh}(\mathrm{conj}_{b_2}g,1)\circ\Phi_2$, it suffices to treat $g=1$, i.e. to show $L:=\Phi_2\circ{}^\tau\mathrm{Sh}(1,f)$ equals $R:=\mathrm{Sh}(1,f')\circ\Phi_1$. Both are level-compatible families out of $\tau\mathrm{Sh}(G_1,Y_1)$. Uniqueness in (A) for $G_2$ does not apply directly, since the source is $G_1$'s variety, so we use (U) with $\beta:=\mathrm{conj}_{b_2}\circ f=f'\circ\mathrm{conj}_{b_1}$ [S6].

*Pair indexing.* Let $U\subset G_1(\mathbb A^\infty)$ and $U'\subset{}^{\tau,\mu_2,\alpha}G_2(\mathbb A^\infty)$ be open compact with $\beta(U)\subset U'$. Put $U_2:=\mathrm{conj}_{b_2}^{-1}(U')$. This is open compact, since $\mathrm{conj}_{b_2}$ is an isomorphism of topological groups [S3], and $f(U)\subset U_2$. Define $L_{U,U'}:=(\Phi_2)_{U_2}\circ{}^\tau\mathrm{Sh}(1,f)_{U,U_2}$, which lands at level $\mathrm{conj}_{b_2}(U_2)=U'$. Define $R_{U,U'}:=\mathrm{Sh}(1,f')_{\mathrm{conj}_{b_1}U,U'}\circ(\Phi_1)_U$, which makes sense since $f'(\mathrm{conj}_{b_1}U)=\beta(U)\subset U'$. Both families are compatible with the transition maps $\mathrm{Sh}(1,1)$ on both sides. This follows from [S1] ($\mathrm{Sh}(1,1)\circ\mathrm{Sh}(1,f)=\mathrm{Sh}(1,f)\circ\mathrm{Sh}(1,1)=\mathrm{Sh}(1,f)$ at the relevant levels) and from the level compatibility of $\Phi_1,\Phi_2$. Note that $\mathrm{conj}_{b_2}$ carries the transition between levels $U_2\subset\widetilde U_2$ to the transition between $\mathrm{conj}_{b_2}U_2\subset\mathrm{conj}_{b_2}\widetilde U_2$. The Hecke identities below hold at each pair $(U,U')$, with the levels shifted as in (U).

*Base point:* $L({}^\tau[(1,\mu_1)])=\Phi_2({}^\tau[(1,\mu_2)])=[(1,{}^\tau\mu_2)]$ and $R({}^\tau[(1,\mu_1)])=[(1,f'\circ{}^\tau\mu_1)]=[(1,{}^\tau\mu_2)]$ by [S6].

*Hecke, for $h\in G_1(\mathbb A^\infty)$:*
- $L\circ{}^\tau\mathrm{Sh}(h,1)=\Phi_2\circ{}^\tau\mathrm{Sh}(f(h),1)\circ{}^\tau\mathrm{Sh}(1,f)=\mathrm{Sh}(\mathrm{conj}_{b_2}f(h),1)\circ L$;
- $R\circ{}^\tau\mathrm{Sh}(h,1)=\mathrm{Sh}(1,f')\mathrm{Sh}(\mathrm{conj}_{b_1}h,1)\Phi_1=\mathrm{Sh}(f'\mathrm{conj}_{b_1}h,1)\circ R$.

These twists are equal by [S6]. (U) gives $L=R$.

**3.** Write $(G',Y')={}^{\tau_2,\mu,\alpha_2}(G,Y)$, $\mu'={}^{\tau_2}\mu$ ($E$-special in $(G',Y')$ by [S7]), $b_2=b^{\mathrm{ad}}_{E,\tau_2,\alpha_2,\mu}$, $b_1'=b^{\mathrm{ad}}_{E,\tau_1,\alpha_1,\mu'}$ and $b_{12}=b^{\mathrm{ad}}_{E,\tau_1\tau_2,\alpha_1\alpha_2,\mu}=b'_1b_2$ [S5]. Then $\alpha_1\alpha_2$ lies above $\tau_1\tau_2$. Let $\Psi:=\Phi(\tau_1,\mu',\alpha_1)\circ{}^{\tau_1}\Phi(\tau_2,\mu,\alpha_2)$. It maps
$$(\tau_1\tau_2)\mathrm{Sh}(G,Y)_U\to\tau_1\mathrm{Sh}(G',Y')_{\mathrm{conj}_{b_2}U}\to\mathrm{Sh}({}^{\tau_1,\mu',\alpha_1}(G',Y'))_{\mathrm{conj}_{b_1'}\mathrm{conj}_{b_2}U}=\mathrm{Sh}({}^{\tau_1\tau_2,\mu,\alpha_1\alpha_2}(G,Y))_{\mathrm{conj}_{b_{12}}U}$$
by [S5].

*Base point:* ${}^{\tau_1\tau_2}[(1,\mu)]={}^{\tau_1}({}^{\tau_2}[(1,\mu)])\mapsto{}^{\tau_1}[(1,\mu')]\mapsto[(1,{}^{\tau_1}\mu')]=[(1,{}^{\tau_1\tau_2}\mu)]$.

*Hecke:*
$$\Psi\circ{}^{\tau_1\tau_2}\mathrm{Sh}(g,1)=\Phi(\tau_1,\mu',\alpha_1)\circ{}^{\tau_1}\big(\mathrm{Sh}(\mathrm{conj}_{b_2}g,1)\circ\Phi(\tau_2,\mu,\alpha_2)\big)=\mathrm{Sh}(\mathrm{conj}_{b_1'}\mathrm{conj}_{b_2}g,1)\circ\Psi=\mathrm{Sh}(\mathrm{conj}_{b_{12}}g,1)\circ\Psi.$$
(U) gives $\Psi=\Phi(\tau_1\tau_2,\mu,\alpha_1\alpha_2)$.

**4.** $T^{\mathrm{ad}}=1$, so $b^{\mathrm{ad}}=1$, and ${}^{\tau,\mu,\alpha}(T,\{\mu\})=(T,\{{}^\tau\mu\})$ [S8]. For $t\in T(\mathbb A^\infty)$, [S1] gives $[(t,\mu)]_U=\mathrm{Sh}(t^{-1},1)[(1,\mu)]_{tUt^{-1}}$, and $tUt^{-1}=U$. Hence
$$\Phi(\tau,\mu,\alpha)(\tau(\Pi_{T,\{\mu\}}(tU)))=\Phi\big({}^\tau\mathrm{Sh}(t^{-1},1)\,{}^\tau[(1,\mu)]\big)=\mathrm{Sh}(t^{-1},1)[(1,{}^\tau\mu)]=[(t,{}^\tau\mu)]=\Pi_{T,\{{}^\tau\mu\}}(tU).$$
This uses only the base-point and Hecke properties of (A). $\square$

## Notes

**Purpose.** This card makes explicit the "easily deduced" step of shim2 p.40, which shim2 reruns for non-NCF data on p.44 ("As noted immediately after the statement of that theorem, this allows us to conclude"). Applied to NCF data it reproves items 1–4 of `milne-conjugation-ncf-import` from its (A). [[milne-without-ncf]] uses it, with (A) for arbitrary Deligne data, to obtain Thm 3.4(1)–(4).

**The base-point question is settled, affirmatively.** $\mathrm{Sh}(1,\mathrm{conj}_{(\mathrm{ad}\widetilde\mu)(\gamma)^{-1}})$ fixes $[(1,{}^\tau\mu)]$. The reason is that $(\mathrm{ad}\widetilde\mu)(\gamma)$ is the image of $\widetilde\mu(\widetilde\gamma)\in T(E)$ (p.34 (6)), and ${}^\tau\mu=\tau\circ\mu$ is again a cocharacter of the $\mathbb Q$-torus $T$. The check's part A(iii) shows the step really needs this: in a finite model, when $c$ moves the base point, $\mathrm{Sh}(1,\mathrm{conj}_c)\circ\Phi$ is *not* the normalized map.

**Observations.**
- (B) is not needed for (1)–(4).
- For (2), uniqueness in (A) for $G_2$ cannot be quoted directly, since the maps start on $G_1$'s variety. The general (U) is needed. This is the density argument behind uniqueness in (A).
- Zariski density is used, not analytic density, because $\tau$ is discontinuous.

**Source notation.**
- shim2 Thm 3.2(2)/3.4(2) write $b^{\mathrm{ad}}_{E,\tau,\alpha,f\circ\mu}$; read $f\circ\mu_1$.
- Thm 3.4(1) writes $\mathrm{conj}_{\widetilde\mu(\gamma)^{-1}}$ for $\mathrm{conj}_{(\mathrm{ad}\widetilde\mu)(\gamma)^{-1}}$.
- p.37 (5) prints $\widetilde\phi_{\mu_2}={}^{\gamma}\widetilde\phi_{\mu_2}$; presumably ${}^{\gamma}\widetilde\phi_{\mu_1}$ is meant. This is not used here.
- The p.39 remark that $\gamma_{E,\tau,\alpha,\mu_1,\mu_2}$ is ambiguous up to right multiplication by ${}^{\tau,\mu_2,\alpha}G(\mathbb Q)$ conflicts with p.37 (5), which says ${}^{\tau,\mu_1,\alpha}G(\mathbb Q)$. The right-multiplication computation $\mathrm{Sh}(b\gamma^{-1},\mathrm{conj}_\gamma)\mathrm{Sh}(\beta^{-1},\mathrm{conj}_\beta)=\mathrm{Sh}(b\beta^{-1}\gamma^{-1},\mathrm{conj}_{\gamma\beta})$, together with p.39 (3), supports p.37: $\beta\in{}^{\tau,\mu_1,\alpha}G(\mathbb Q)$.

**Referee round 1 (GAP, 3bdfed4) and the fixes.**
- (a)/(b): the inputs [S6]–[S8] now cite new draft excerpts. p.32–34 cover special points, Lemma 3.1(6), the definition of $\widetilde\phi,\widetilde b$ via $\widetilde\mu$, and §3.2(6). p.25–26 cover ${}^{\tau,\phi}Y$, the induced $f$ and $\mathrm{Conj}$.
- (c): [S1] is extended to all levels via $\mathrm{Sh}_U=\mathrm{Sh}_V/U$ and the point formula.
- (d): (U) now says how singly indexed families are treated as pair-indexed.
- (e): the check now covers items 2 and 3 in the finite model. It also tests the torus claim on a non-split cubic torus, with a falsification for a non-rational torus.

**Referee round 2 (GAP, a88b35b; the two-round limit is reached).** CHECK_AUDIT and EXCERPT_COVERAGE passed. PROOF_AUDIT found three gaps; all were addressed after the round, and this version is **not** re-refereed.
- (1) The identification ${}^{\tau,\mu_1,\alpha}f=f$, with target ${}^{\tau,f\mu_1,\alpha}$, is now argued via the universal property of $R_{E,\mathbb C}$ (new p.26 excerpt).
- (2) The descent of $\mathrm{Sh}(g,f)$ to arbitrary levels is now spelled out.
- (3) $S_{E,\mathbb C}$ as the kernel is now cited.

**Referee round 3 (GAP, 933accd).** CHECK_AUDIT passed. PROOF_AUDIT and EXCERPT_COVERAGE failed. The referee confirmed that the core deductions of items 1–4 are correct and listed four gaps, all fixed after the round:
- (1) The fact that $\alpha\gamma$ lies above $\tau$ was cited to unexcerpted §2.6/p.40 text about the kernel to $\mathrm{Gal}(E^{\mathrm{ab}}\cap\mathbb C/\mathbb Q)$. That text also clashes with p.34's "same image in $\mathrm{Gal}(\mathbb C^{\mathrm{alg}}/\mathbb Q)$". Item 1 now applies p.36 [S4] to $\gamma^{-1}$, and the lift $\widetilde\gamma'$ of $\gamma^{-1}$ comes from p.34 (6). Containment is implicit in the p.36/p.34 (6) statements, so the kernel citation is dropped.
- (2) Item 2 now makes $L,R$ pair-indexed explicitly, via $U_2:=\mathrm{conj}_{b_2}^{-1}(U')$.
- (3) [S6] now shows that $\widetilde\mu$, as a map to $G$, is independent of the torus, via $(T\cap T')^0$.
- (4) [S1] now constructs $V_1$ explicitly: the normal core of the preimage, intersected with a sufficiently small $V_0\lhd U_1$. It also notes that being sufficiently small passes to open subgroups.
- Check: Part B is now seeded (`np.random.seed(1)`). The referee also noted that the check does not cover item 4, multiple levels or the density step; this is not addressed.

**Referee round 4 (PASS, db96334).** The referee raised no blocking issues and noted these minor points:
- "$\alpha\gamma$ above $\tau$" and "$\alpha_1\alpha_2$ above $\tau_1\tau_2$" are inferred from the paper's statements, not from the definition of $S\subset\widetilde S$.
- [S6] drops the tilde notation used on p.35.
- In (U), the hypothesis of compatibility with transition maps is redundant.
- Items iv/v of the toy check use a transport that does not depend on $\mu$, and normal levels only.
The cited excerpts are still `draft` and need human verification.
