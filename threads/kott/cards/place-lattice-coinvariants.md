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
(kott5 Lemma 6.2, p.50; proof for the full set $V_D$ only.) Write $H=\mathrm{Gal}(D/E)$, $H_u$ for the decomposition group of $u\in V_D$ in $H$, and $\varepsilon\colon\mathbb Z[V_D]\otimes A\to A$ for the augmentation $u\otimes a\mapsto a$.

(1) Coinvariants of the first term. $H$ acts on each fibre $\{u:u|_E=w\}$ transitively, so $\mathbb Z[V_D]=\bigoplus_{w\in V_E}\mathbb Z[H/H_{u(w)}]$ with $u(w)$ a chosen place over $w$. Since $A$ is trivial, $\mathbb Z[H/H_{u(w)}]\otimes A=\mathrm{Ind}_{H_{u(w)}}^H A$, and Shapiro's lemma gives $(\mathrm{Ind}_{H_{u(w)}}^H A)_H=A_{H_{u(w)}}=A$. Hence $(\mathbb Z[V_D]\otimes A)_H\cong\bigoplus_w A=\mathbb Z[V_E]\otimes A$, the isomorphism induced by $u\mapsto u|_E$. Since $A$ is trivial, $\varepsilon$ factors through coinvariants, and under this isomorphism it is the degree map $\mathbb Z[V_E]\otimes A\to A$.

(2) Exactness. Let $M=\mathbb Z[V_D]_0$. The sequence $0\to M\to\mathbb Z[V_D]\xrightarrow{\deg}\mathbb Z\to0$ is exact and split over $\mathbb Z$ (send $1$ to any fixed $u_0\in V_D$), so it stays exact after $\otimes A$: $0\to M\otimes A\to\mathbb Z[V_D]\otimes A\xrightarrow{\varepsilon}A\to0$ is exact. The same splitting argument applies to $\mathbb Z[V_E]$, so $\ker(\mathbb Z[V_E]\otimes A\to A)=\mathbb Z[V_E]_0\otimes A$.

(3) Long exact sequence. Applying $H_*(H,-)$ (all maps $H$-equivariant) gives
$H_1(H,\mathbb Z[V_D]\otimes A)\xrightarrow{\varepsilon_*}H_1(H,A)\xrightarrow{\delta}(M\otimes A)_H\xrightarrow{j}(\mathbb Z[V_D]\otimes A)_H\xrightarrow{\varepsilon_*}A\to0$.
By Shapiro, $H_1(H,\mathbb Z[V_D]\otimes A)=\bigoplus_w H_1(H_{u(w)},A)$, and $\varepsilon_*$ on this summand is corestriction, i.e. induced by the inclusion $H_{u(w)}\subseteq H$. For trivial $A$ the universal coefficient theorem gives $H_1(G,A)\cong H_1(G,\mathbb Z)\otimes A=G^{\mathrm{ab}}\otimes A$ naturally in $G$ (the Tor term $\mathrm{Tor}(H_0(G,\mathbb Z),A)=\mathrm{Tor}(\mathbb Z,A)$ vanishes), so $\varepsilon_*$ is $\bigoplus_w H_{u(w)}^{\mathrm{ab}}\otimes A\to H^{\mathrm{ab}}\otimes A$ and $\delta$ identifies $\mathrm{coker}(\varepsilon_*)$ with $\ker j$.

(4) Chebotarev. For each $\sigma\in H$ there is an unramified place $u$ of $D$ with Frobenius $\sigma$, so $\sigma\in H_u$. Say $u$ lies over $w$; the places over $w$ are $hu(w)$ for $h\in H$, with decomposition groups $hH_{u(w)}h^{-1}$. So $\sigma=h\tau h^{-1}$ with $\tau\in H_{u(w)}$, and since $H^{\mathrm{ab}}$ is abelian the image of $\sigma$ in $H^{\mathrm{ab}}$ equals that of $\tau\in H_{u(w)}^{\mathrm{ab}}$. Thus the images of the chosen $H_{u(w)}^{\mathrm{ab}}$ generate $H^{\mathrm{ab}}$, and by right-exactness of $\otimes A$, $\varepsilon_*$ is onto. Hence $\mathrm{coker}(\varepsilon_*)=0$, so $\delta=0$ and $j$ is injective.

(5) Conclusion. $j$ is injective with image $\ker(\varepsilon_*\colon(\mathbb Z[V_D]\otimes A)_H\to A)$, which under (1) is $\ker(\mathbb Z[V_E]\otimes A\to A)=\mathbb Z[V_E]_0\otimes A$ by (2). So $(M\otimes A)_H\xrightarrow{\sim}\mathbb Z[V_E]_0\otimes A$, and the first isomorphism is (1).

## Notes
The paper's proof is two lines and leaves the use of Chebotarev implicit ('the surjectivity of ...'). Independently tested by `coinvariants_place_lattices.py`: on finite place-set models (S3 with $H=A_3$ and $H=S_3$, $V_4$, $D_4$ with $H=C_4$) it computes $(\mathbb Z[V_D]_0)_H$ by integer Smith normal form and finds torsion exactly of the predicted order $|H^{\mathrm{ab}}/\langle H\cap D_u\rangle|$; the isomorphism holds precisely when the decomposition groups generate $H^{\mathrm{ab}}$ (e.g. all cyclic subgroups present, the Chebotarev shadow) and fails (torsion $\mathbb Z/3$, $\mathbb Z/2$, $\mathbb Z/4$) for place sets missing them. So the statement is genuinely about the full place set, not any $\mathrm{Gal}$-stable subset; note Lemma 7.4/the definition of $B(F,G)_{S,\mathrm{basic}}$ uses $\mathbb Z[V_{E,S}]_0$ for finite $S$, where only the first (degree-free) isomorphism should be invoked.
The same computation shows the right-exactness used in Lemma 7.3: $(\mathbb Z[V_E]_0\otimes\Lambda)_\Gamma\to(\mathbb Z[V_E]\otimes\Lambda)_\Gamma\to\Lambda_\Gamma\to0$ is exact (coinvariants are right exact).

**Proposed statement change (NOT applied: `## Statement` is locked and needs user approval plus `autocrank lock-statement --unlock`).** The GAP cannot fully close until the user approves one of these.
- *Recommended:* delete the sentence beginning "More precisely, for any $\mathrm{Gal}(D/F)$-stable set of places" from `## Statement`. kott5 Lemma 6.2 does not state it. As written it is false for the empty set: then $\mathbb Z[S]_0=0$ but $\mathrm{coker}(0\to\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A)=\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A$ is nonzero in general. It also has the wrong target: it should be $\mathbb Z[S_E]_0\otimes A$, not $\mathbb Z[V_E]_0\otimes A$.
- *Alternative (only if the general-set statement is wanted):* "Let $S\subseteq V_D$ be a nonempty $\mathrm{Gal}(D/F)$-stable set of places and $S_E\subseteq V_E$ the set of $w$ with a place of $S$ above $w$. Choose $u(w)\in S$ above each $w\in S_E$. Then $(\mathbb Z[S]_0\otimes A)_{\mathrm{Gal}(D/E)}\to\mathbb Z[S_E]_0\otimes A$ (induced by $u\mapsto u|_E$) is surjective with kernel $\mathrm{coker}\big(\bigoplus_{w\in S_E}\mathrm{Gal}(D_{u(w)}/E_w)^{\mathrm{ab}}\otimes A\to\mathrm{Gal}(D/E)^{\mathrm{ab}}\otimes A\big)$. This is $0$ for $S=V_D$ by Chebotarev." Nonemptiness is needed so that the degree map $\mathbb Z[S_E]\otimes A\to A$ is onto. The proof above only uses $S=V_D$, so it stays valid under either option.

Proof status: the Proof section now (a) states the exactness of $0\to M\otimes A\to\mathbb Z[V_D]\otimes A\to A\to0$ and why it holds (split over $\mathbb Z$); (b) gives $H_1(G,A)=G^{\mathrm{ab}}\otimes A$ via universal coefficients, since $\mathrm{Tor}(\mathbb Z,A)=0$; (c) makes the Chebotarev step precise (conjugate decomposition groups have the same image in $H^{\mathrm{ab}}$).

Check script: `coinvariants_place_lattices.py` now also tests $A=\mathbb Z/m$ for $m=2,3,4$. The kernel of $(\mathbb Z[V_D]_0\otimes\mathbb Z/m)_H$ has order $\prod\gcd(t_i,m)$ over torsion invariants $t_i$, and this is compared with $\gcd(|K|,m)$, where $K=\mathrm{coker}(\bigoplus_u H_u^{\mathrm{ab}}\to H^{\mathrm{ab}})$. The comparison assumes $K$ is cyclic, which holds for all test cases. The empty-set negative control is not implemented.

STATEMENT CHANGE APPLIED 2026-12-08 with user approval: the "More precisely" sentence was deleted from the Statement.
