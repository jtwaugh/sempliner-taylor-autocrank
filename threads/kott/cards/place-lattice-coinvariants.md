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
(kott5 Lemma 6.2, p.50.) Write $H=\mathrm{Gal}(D/E)$ and $H_u=\mathrm{Gal}(D/E)_u$ for the decomposition group of a place $u$ of $D$ (this is $\mathrm{Gal}(D_u/E_w)$ for $w=u|_E$). First: $\mathbb Z[V_D]=\bigoplus_{w\in V_E}\mathbb Z[H/H_{u(w)}]$ as an $H$-module (the $H$-orbits of $V_D$ are the fibres over $V_E$), and the coinvariants of a transitive permutation module are $\mathbb Z$ via $u\mapsto u|_E$; tensoring with $A$ (coinvariants commute with $-\otimes A$ for trivial $A$) gives $(\mathbb Z[V_D]\otimes A)_H\cong\mathbb Z[V_E]\otimes A$.

Second: the degree sequence $0\to\mathbb Z[V_D]_0\to\mathbb Z[V_D]\to\mathbb Z\to0$ splits over $\mathbb Z$ ($\mathbb Z$ is free; split by $1\mapsto$ any place), so it stays exact after $-\otimes A$: $0\to\mathbb Z[V_D]_0\otimes A\to\mathbb Z[V_D]\otimes A\to A\to0$, an exact sequence of $H$-modules ($A$ trivial, degree map $H$-equivariant). Apply $H_*(H,-)$:
$$H_1(H,\mathbb Z[V_D]\otimes A)\xrightarrow{\ \alpha\ }H_1(H,A)\to(\mathbb Z[V_D]_0\otimes A)_H\to(\mathbb Z[V_D]\otimes A)_H\to A\to 0.$$
By Shapiro, $H_1(H,\mathbb Z[V_D]\otimes A)=\bigoplus_w H_1(H_{u(w)},A)$, and for trivial $A$ the universal coefficient theorem gives $H_1(G,A)=G^{\mathrm{ab}}\otimes A\oplus\mathrm{Tor}(H_0(G,\mathbb Z),A)=G^{\mathrm{ab}}\otimes A$ for any group $G$ (as $H_0(G,\mathbb Z)=\mathbb Z$ is free). So $\alpha$ is $\bigoplus_w H_{u(w)}^{\mathrm{ab}}\otimes A\to H^{\mathrm{ab}}\otimes A$, induced by inclusions, and the kernel of $(\mathbb Z[V_D]_0\otimes A)_H\to(\mathbb Z[V_D]\otimes A)_H$ is $\mathrm{coker}\,\alpha$. By Chebotarev every element of $H$ is a Frobenius element, i.e. lies in some $H_u$, and $H_u$ is conjugate in $H$ to $H_{u(w)}$ for $u|_E=w$; since conjugation acts trivially on $H^{\mathrm{ab}}$, the images of the $H_{u(w)}^{\mathrm{ab}}$ cover $H^{\mathrm{ab}}$. Hence $\alpha$ is onto (right exactness of $\otimes A$), the kernel vanishes, and the map is injective. Its image is the kernel of $(\mathbb Z[V_D]\otimes A)_H\to A$, which under the first isomorphism is the degree map $\mathbb Z[V_E]\otimes A\to A$ (degree is preserved by $u\mapsto u|_E$), i.e. $\mathbb Z[V_E]_0\otimes A$ (again by the split sequence for $E$). This proves both isomorphisms; the proof uses only that $D/E$ is Galois.

## Notes
STATEMENT CHANGE APPLIED 2026-12-08 with user approval (the "More precisely" sentence was deleted). Original proposal ( the referee flagged the "More precisely" clause as false for the empty set and with the wrong target). Recommended replacement: delete the sentence beginning "More precisely, for any ..." entirely, leaving only the two displayed isomorphisms (this is exactly kott5 Lemma 6.2, and the Proof above no longer uses the clause). Alternative, if a general-S remark is wanted, replace it by: "More generally, for any nonempty $\mathrm{Gal}(D/F)$-stable set $S$ of places of $D$ with image $S_E\subset V_E$ and chosen $u(w)\in S$ over each $w\in S_E$, the kernel of $(\mathbb Z[S]_0\otimes A)_{\mathrm{Gal}(D/E)}\to\mathbb Z[S_E]_0\otimes A$ is $\mathrm{coker}\big(\bigoplus_{w\in S_E}\mathrm{Gal}(D_{u(w)}/E_w)^{\mathrm{ab}}\otimes A\to\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A\big)$, which vanishes for $S=V_D$ by Chebotarev." (Nonemptiness is needed so the degree map onto $A$ is surjective; for $S=\emptyset$ the kernel is $0$ but the cokernel is $H^{\mathrm{ab}}\otimes A$.) Until the user approves the statement edit the GAP on this card cannot fully close.
The paper's proof is two lines and leaves the use of Chebotarev implicit ('the surjectivity of ...'). Independently tested by `coinvariants_place_lattices.py`: on finite place-set models (S3 with $H=A_3$ and $H=S_3$, $V_4$, $D_4$ with $H=C_4$) it computes $(\mathbb Z[V_D]_0)_H$ by integer Smith normal form and finds torsion exactly of the predicted order $|H^{\mathrm{ab}}/\langle H\cap D_u\rangle|$; the isomorphism holds precisely when the decomposition groups generate $H^{\mathrm{ab}}$ (e.g. all cyclic subgroups present, the Chebotarev shadow) and fails (torsion $\mathbb Z/3$, $\mathbb Z/2$, $\mathbb Z/4$) for place sets missing them. So the statement is genuinely about the full place set, not any $\mathrm{Gal}$-stable subset; note Lemma 7.4/the definition of $B(F,G)_{S,\mathrm{basic}}$ uses $\mathbb Z[V_{E,S}]_0$ for finite $S$, where only the first (degree-free) isomorphism should be invoked.
The same computation shows the right-exactness used in Lemma 7.3: $(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda)_\Gamma\to\Lambda_\Gamma\to0$ is exact (coinvariants are right exact).
