+++
title = "Coinvariants of place lattices under a relative Galois group"
lifecycle = "active"
deps = []
conventions = [
    "zv0",
    "iota_eta",
]
sources = ["kott5#lemma-6-2-coinvariants-of-place-lattices"]
checks = [
    { id = "coinvariants_place_lattices", kind = "falsification", runner = "py", path = "checks/coinvariants_place_lattices.py" },
]
+++

## Statement
Let $D\supset E\supset F$ be finite Galois extensions of a number field $F$ and $A$ a finitely generated abelian group with trivial $\mathrm{Gal}(D/E)$-action. The map $u\mapsto u|_E$ induces isomorphisms
$$(\mathbb Z[V_D]\otimes A)_{\mathrm{Gal}(D/E)}\xrightarrow{\sim}\mathbb Z[V_E]\otimes A,\qquad(\mathbb Z[V_D]_0\otimes A)_{\mathrm{Gal}(D/E)}\xrightarrow{\sim}\mathbb Z[V_E]_0\otimes A.$$

## Proof
(kott5 Lemma 6.2, p.50.) Write $H=\mathrm{Gal}(D/E)$ and, for $u\in V_D$, $H_u=\mathrm{Gal}(D_u/E_{u|_E})\le H$ for its decomposition group in $H$. For each $w\in V_E$ fix $u(w)\in V_D$ above $w$; $H$ acts transitively on the places of $D$ above $w$ with stabiliser $H_{u(w)}$, so as $H$-modules $\mathbb Z[V_D]\otimes A=\bigoplus_{w\in V_E}\mathbb Z[H/H_{u(w)}]\otimes A$ with $H$ acting trivially on $A$.

First isomorphism. The coinvariants of $\mathbb Z[H/K]\otimes A$ are $A$, via $hK\otimes a\mapsto a$ (the relations $hx-x$ identify all cosets and nothing else). Summing over $w$, $(\mathbb Z[V_D]\otimes A)_H\to\mathbb Z[V_E]\otimes A$, $u\otimes a\mapsto u|_E\otimes a$, is an isomorphism.

Second isomorphism. The sequence $0\to\mathbb Z[V_D]_0\to\mathbb Z[V_D]\xrightarrow{\deg}\mathbb Z\to0$ is exact ($V_D\neq\emptyset$ makes $\deg$ onto) and splits over $\mathbb Z$ (the target is free), so tensoring with $A$ keeps it exact: $0\to\mathbb Z[V_D]_0\otimes A\to\mathbb Z[V_D]\otimes A\to A\to0$, an exact sequence of $H$-modules. The long exact sequence of $H_*(H,-)$ gives
$$H_1(H,\mathbb Z[V_D]\otimes A)\xrightarrow{\ \alpha\ }H_1(H,A)\to(\mathbb Z[V_D]_0\otimes A)_H\xrightarrow{\ \beta\ }(\mathbb Z[V_D]\otimes A)_H\to A\to0.$$
By Shapiro's lemma ($\mathbb Z[H/K]\otimes A=\mathrm{Ind}_K^H A$), $H_1(H,\mathbb Z[V_D]\otimes A)=\bigoplus_{w}H_1(H_{u(w)},A)$, and $\alpha$ is the sum of corestrictions. For a group $G$ acting trivially on $A$, the universal coefficient theorem gives $H_1(G,A)=H_1(G,\mathbb Z)\otimes A\oplus\mathrm{Tor}(H_0(G,\mathbb Z),A)=G^{\mathrm{ab}}\otimes A$ (as $H_0(G,\mathbb Z)=\mathbb Z$ is free), naturally in $G$; so $\alpha$ is $\bigoplus_w H_{u(w)}^{\mathrm{ab}}\otimes A\to H^{\mathrm{ab}}\otimes A$ induced by the inclusions, and $\ker\beta=\mathrm{coker}\,\alpha$. By Chebotarev every $h\in H$ is the Frobenius of some unramified place $u$ of $D$, so $h\in H_u$ and $H_u$ is conjugate in $H$ to $H_{u(u|_E)}$; since conjugate subgroups have the same image in $H^{\mathrm{ab}}$, the images of the $H_{u(w)}$ generate $H^{\mathrm{ab}}$. Hence $\bigoplus_w H_{u(w)}^{\mathrm{ab}}\to H^{\mathrm{ab}}$ is onto, and so is $\alpha$ (tensoring is right exact), whence $\beta$ is injective. Composing $\beta$ with the first isomorphism, $(\mathbb Z[V_D]_0\otimes A)_H$ maps isomorphically onto $\ker(\mathbb Z[V_E]\otimes A\xrightarrow{\deg}A)$, which is $\mathbb Z[V_E]_0\otimes A$ by the same split exact sequence for $V_E$. This map is $u\mapsto u|_E$, as claimed.

## Notes
The paper's proof is two lines and leaves the use of Chebotarev implicit ('the surjectivity of ...'). Independently tested by `coinvariants_place_lattices.py`: on finite place-set models (S3 with $H=A_3$ and $H=S_3$, $V_4$, $D_4$ with $H=C_4$) it computes $(\mathbb Z[V_D]_0)_H$ by integer Smith normal form and finds torsion exactly of the predicted order $|H^{\mathrm{ab}}/\langle H\cap D_u\rangle|$; the isomorphism holds precisely when the decomposition groups generate $H^{\mathrm{ab}}$ (e.g. all cyclic subgroups present, the Chebotarev shadow) and fails (torsion $\mathbb Z/3$, $\mathbb Z/2$, $\mathbb Z/4$) for place sets missing them. So the statement is genuinely about the full place set, not any $\mathrm{Gal}$-stable subset; note Lemma 7.4/the definition of $B(F,G)_{S,\mathrm{basic}}$ uses $\mathbb Z[V_{E,S}]_0$ for finite $S$, where only the first (degree-free) isomorphism should be invoked.
The same computation shows the right-exactness used in Lemma 7.3: $(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda)_\Gamma\to\Lambda_\Gamma\to0$ is exact (coinvariants are right exact).

**Statement change (APPLIED 2026-12-08 with user approval: the "More precisely" sentence was deleted; the Statement now matches kott5 Lemma 6.2).** Original proposal: The final sentence "More precisely, for any $\mathrm{Gal}(D/F)$-stable set of places, ..." is false for the empty set ($\mathbb Z[\emptyset]_0=0$, so the kernel is $0$, while $\mathrm{coker}(0\to H^{\mathrm{ab}}\otimes A)=H^{\mathrm{ab}}\otimes A$ can be nonzero), leaves the target implicit, and is not part of kott5 Lemma 6.2. Recommended: delete that sentence, leaving the Statement as the two displayed isomorphisms only. Alternative (if the refinement is wanted): replace it with "More precisely, for any nonempty $\mathrm{Gal}(D/F)$-stable set $S$ of places of $D$, with image $S_E\subseteq V_E$, the kernel of $(\mathbb Z[S]_0\otimes A)_{\mathrm{Gal}(D/E)}\to\mathbb Z[S_E]_0\otimes A$ is $\mathrm{coker}\big(\bigoplus_{w\in S_E}\mathrm{Gal}(D_{u(w)}/E_w)^{\mathrm{ab}}\otimes A\to\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A\big)$ and the map is onto; for $S=V_D$ the cokernel vanishes because every element of $\mathrm{Gal}(D/E)$ lies in some decomposition group." The current Proof proves only the two isomorphisms (it does not use the refinement); under the alternative it proves the refinement verbatim with $V_D,V_E$ replaced by $S,S_E$ (nonemptiness gives exactness of $0\to\mathbb Z[S]_0\to\mathbb Z[S]\to\mathbb Z\to0$).
Hypothesis bookkeeping (referee): only $D/E$ Galois is used, and finite generation of $A$ is unnecessary.
The check script also tests $A=\mathbb Z/n$ (computing $(\mathbb Z[V_D]_0\otimes\mathbb Z/n)_H$ directly by SNF) and the empty-set negative control for the refinement.
