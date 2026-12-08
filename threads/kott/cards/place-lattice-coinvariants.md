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
More precisely, for any $\mathrm{Gal}(D/F)$-stable set of places, the kernel of the second map is $\mathrm{coker}\big(\bigoplus_{w}\mathrm{Gal}(D_{u(w)}/E_w)^{\mathrm{ab}}\otimes A\to\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A\big)$, which vanishes for $V_D$ because every element of $\mathrm{Gal}(D/E)$ lies in some decomposition group.

## Proof
(kott5 Lemma 6.2, p.50.) First: $\mathbb Z[V_D]=\bigoplus_{w\in V_E}\mathbb Z[\mathrm{Gal}(D/E)/\mathrm{Gal}(D/E)_{u(w)}]$ as a $\mathrm{Gal}(D/E)$-module and the coinvariants of a transitive permutation module are $\mathbb Z$. Second: apply $H_*(H,-)$, $H=\mathrm{Gal}(D/E)$, to $0\to\mathbb Z[V_D]_0\otimes A\to\mathbb Z[V_D]\otimes A\to A\to0$; one gets $H_1(H,\mathbb Z[V_D]\otimes A)\to H_1(H,A)\to(\mathbb Z[V_D]_0\otimes A)_H\to(\mathbb Z[V_D]\otimes A)_H\to A\to 0$. By Shapiro $H_1(H,\mathbb Z[V_D]\otimes A)=\bigoplus_w H_1(H_{u(w)},A)$ and $H_1(H,A)=H^{\mathrm{ab}}\otimes A$ (A trivial), so the kernel of the middle map is the stated cokernel; by Chebotarev every element of $H$ is a Frobenius, i.e. lies in some $H_{u}$, so the map is onto and the kernel vanishes; the image is $\ker(\mathbb Z[V_E]\otimes A\to A)=\mathbb Z[V_E]_0\otimes A$.

## Notes
The paper's proof is two lines and leaves the use of Chebotarev implicit ('the surjectivity of ...'). Independently tested by `coinvariants_place_lattices.py`: on finite place-set models (S3 with $H=A_3$ and $H=S_3$, $V_4$, $D_4$ with $H=C_4$) it computes $(\mathbb Z[V_D]_0)_H$ by integer Smith normal form and finds torsion exactly of the predicted order $|H^{\mathrm{ab}}/\langle H\cap D_u\rangle|$; the isomorphism holds precisely when the decomposition groups generate $H^{\mathrm{ab}}$ (e.g. all cyclic subgroups present, the Chebotarev shadow) and fails (torsion $\mathbb Z/3$, $\mathbb Z/2$, $\mathbb Z/4$) for place sets missing them. So the statement is genuinely about the full place set, not any $\mathrm{Gal}$-stable subset; note Lemma 7.4/the definition of $B(F,G)_{S,\mathrm{basic}}$ uses $\mathbb Z[V_{E,S}]_0$ for finite $S$, where only the first (degree-free) isomorphism should be invoked.
The same computation shows the right-exactness used in Lemma 7.3: $(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda)_\Gamma\to\Lambda_\Gamma\to0$ is exact (coinvariants are right exact).
