+++
title = "The set of cocycle triples Z(E/F)_D is non-empty"
lifecycle = "active"
deps = []
conventions = [
    "zbh",
    "twist_beta",
    "t2",
    "e_glob",
    "e_loc",
]
sources = [
    "kott5#lemma-6-3-5-global-class-and-equality-of-images",
    "kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4",
]
checks = [
    { id = "z_nonempty_model", kind = "falsification", runner = "py", path = "checks/z_nonempty_model.py" },
]
+++

## Statement

Let $D\supset E\supset F$ be finite Galois extensions of a number field $F$, and let $\mathcal Z(E/F)_D$, $\mathcal H(E/F)_D=\mathcal Z(E/F)_D/\mathcal B(E/F)_D$ be as in convention `zbh` (kott5 §6.2 p.53). Then $\mathcal Z(E/F)_D\neq\emptyset$; consequently $\mathcal H(E/F)_D\neq\emptyset$. More precisely, for **every** pair of cocycle representatives $\alpha^{\mathrm{glob}}\in[\alpha^{\mathrm{glob}}_{E/F,D}]$, $\alpha^{\mathrm{loc}}\in[\alpha^{\mathrm{loc}}_{E/F,D}]$ there is $\beta\in C^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))$ with $(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathcal Z(E/F)_D$. In particular (taking $D=E$) $\mathcal H(E/F)_E\neq\emptyset$.

## Proof

Write $G=\mathrm{Gal}(D/F)$, $T=T_{2,E}(\mathbb A_D)$, $\mathcal E^g=\mathcal E^{\mathrm{glob}}(E/F)^0_D$, $\mathcal E^l=\mathcal E^{\mathrm{loc}}(E/F)^0_D$; these are $G$-stable subgroups of $T$ and all groups are abelian, written multiplicatively. As in convention `zbh`, $[\alpha^{\mathrm{glob}}_{E/F,D}]\in H^2(G,\mathcal E^g)$ and $[\alpha^{\mathrm{loc}}_{E/F,D}]\in H^2(G,\mathcal E^l)$, and the defining identity ${}^\beta\alpha^{\mathrm{loc}}=\alpha^{\mathrm{glob}}$ of $\mathcal Z$ is read in $Z^2(G,T)$ after pushing both cocycles forward along the inclusions $\mathcal E^g,\mathcal E^l\subset T$. (Reading of the source: kott5 p.53 prints the membership as $[\alpha^{\mathrm{loc}}_{E/F,D}]\times[\alpha^{\mathrm{glob}}_{E/F,D}]\times C^1(\ldots,T_{2,E}(\mathbb A_D))\times C^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)$ — the two classes swapped relative to the names $\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}}$ and a spurious fourth factor — while the text calls its elements 3-tuples $(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)$; convention `zbh` follows the 3-tuple reading, as does [[h-torsor-stabilizer]]. Under the literal 4-factor reading the extra factor $C^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)$ is unconstrained and non-empty, so non-emptiness is unaffected.)

**Input** (kott5 Lemma 6.3(5), last sentence; excerpt `lemma-6-3-5-global-class-and-equality-of-images`): $[\alpha^{\mathrm{loc}}_{E/F,D}]$ and $[\alpha^{\mathrm{glob}}_{E/F,D}]$ have the same image in $H^2(G,T)$.

Each of the two classes is a cohomology class, hence a non-empty set of cocycles; fix arbitrary representatives $\alpha^{\mathrm{glob}}\in Z^2(G,\mathcal E^g)$ and $\alpha^{\mathrm{loc}}\in Z^2(G,\mathcal E^l)$. The image in $H^2(G,T)$ of the class of a cocycle is the class of its pushforward, so by the Input the pushforwards satisfy: $\alpha^{\mathrm{glob}}/\alpha^{\mathrm{loc}}$ is a 2-coboundary in $Z^2(G,T)$. By the definition of 2-coboundaries of the abelian $G$-module $T$, there is $\beta_0\in C^1(G,T)$ with
$$\frac{\alpha^{\mathrm{glob}}(g_1,g_2)}{\alpha^{\mathrm{loc}}(g_1,g_2)}=\frac{g_1\beta_0(g_2)\,\beta_0(g_1)}{\beta_0(g_1g_2)}\qquad(g_1,g_2\in G).$$
Put $\beta=\beta_0^{-1}\in C^1(G,T)$ (a group under pointwise multiplication). Then by convention `twist_beta`,
$${}^\beta\alpha^{\mathrm{loc}}(g_1,g_2)=\alpha^{\mathrm{loc}}(g_1,g_2)\,\beta(g_1g_2)\,\beta(g_1)^{-1}\,(g_1\beta(g_2))^{-1}=\alpha^{\mathrm{loc}}(g_1,g_2)\,\frac{g_1\beta_0(g_2)\,\beta_0(g_1)}{\beta_0(g_1g_2)}=\alpha^{\mathrm{glob}}(g_1,g_2).$$
Hence $(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta)\in\mathcal Z(E/F)_D$, so $\mathcal Z(E/F)_D\neq\emptyset$, and its $\mathcal B(E/F)_D$-orbit is an element of $\mathcal H(E/F)_D$. The hypotheses on $D\supset E\supset F$ include $D=E$, which gives the last assertion. $\square$

## Notes
This is the existence input left implicit in kott5 (§2.1/§6.2 treat $\mathcal H(E/F)_D$ as a torsor without stating non-emptiness separately; Lemma 6.3(5) is exactly what makes it non-empty). It is used by [[g-element-properties]] (4) to pick $\mathfrak a_1^+\in\mathcal H(E/F)^+_E$, together with [[rigidified-h-plus-torsor]] (1)/(2) (complete rigidification data exist for each $\mathfrak a$, so $\mathcal H^+_E\to\mathcal H_E$ is surjective onto a non-empty set).
Excerpt `lemma-6-3-5-global-class-and-equality-of-images` is still `draft`; the cited sentence ("Moreover ... have the same image in $H^2(\mathrm{Gal}(D/F),T_{2,E}(\mathbb A_D))$") should be PNG-verified at sign-off.
Check `z_nonempty_model.py` (revised after blind-referee GAP on 5e5117a, which found the first model degenerate): $G=C_p$ ($p=2,3$), $M=\mathbb F_p\oplus\mathbb F_p[G]^2$, glob/loc = distinct $G$-fixed lines with nontrivial classes in their own $H^2$; same-image decided independently via Tate periodicity; covers equal nonzero image, equal zero image (both killed by norms), and a different-image negative control.
