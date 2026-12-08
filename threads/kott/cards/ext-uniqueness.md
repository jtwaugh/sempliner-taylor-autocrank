+++
title = "Group extensions with vanishing H1 are unique up to inner automorphism"
lifecycle = "active"
deps = []
conventions = [
    "e_alpha",
    "twist_beta",
    "ext_e",
]
sources = ["kott5#section-3-2-group-extensions-and-automorphisms"]
checks = [
    { id = "ext_automorphisms", kind = "falsification", runner = "py", path = "checks/ext_automorphisms.py" },
]
+++

## Statement
Let $G$ be a finite group and $A$ a $G$-module (written multiplicatively). For $\alpha\in Z^2(G,A)$ let $\mathcal E_\alpha$ be the group of symbols $a\,e_\alpha(g)$ with $a_1e_\alpha(g_1)a_2e_\alpha(g_2)=a_1\,{}^{g_1}a_2\,\alpha(g_1,g_2)e_\alpha(g_1g_2)$, an extension $0\to A\to\mathcal E_\alpha\to G\to0$ (with $A\ni a\mapsto a\alpha(1,1)^{-1}e_\alpha(1)$). Then:
1. For any map $\beta:G\to A$, ${}^\beta\alpha(g_1,g_2)=\alpha(g_1,g_2)\beta(g_1g_2)\beta(g_1)^{-1}\,{}^{g_1}\beta(g_2)^{-1}$ is a 2-cocycle and $i_\beta:a e_\alpha(g)\mapsto a\beta(g)e_{{}^\beta\alpha}(g)$ is an isomorphism of extensions $\mathcal E_\alpha\xrightarrow{\sim}\mathcal E_{{}^\beta\alpha}$.
2. With $({}^a\beta)(g)=\beta(g)a/{}^ga$ one has $i_{{}^a\beta}=\mathrm{conj}_a\circ i_\beta$.
3. $\beta\mapsto i_\beta$ is an isomorphism $Z^1(G,A)\xrightarrow{\sim}\mathrm{Aut}(\mathcal E_\alpha)$ (automorphisms of extensions), and $i_\beta$ is conjugation by an element of $A$ iff $\beta\in B^1(G,A)$.
4. Consequently, if $H^1(G,A)=0$, any two extensions with the same class in $H^2(G,A)$ are isomorphic by an isomorphism of extensions that is unique up to composition with conjugation by an element of $A$.

## Proof
(kott5 §3.2, p.26.) (1) Direct computation: ${}^\beta\alpha$ differs from $\alpha$ by the coboundary of the 1-cochain $\beta$, and $i_\beta$ respects the multiplication rule because the defect is exactly that coboundary. (2) $\mathrm{conj}_a(i_\beta(e(g)))=a\beta(g)e(g)a^{-1}=\beta(g)a\,({}^ga)^{-1}e(g)$. (3) An automorphism of extensions is the identity on $A$ and on $G$, hence of the form $e(g)\mapsto\beta(g)e(g)$; it is a homomorphism $\mathcal E_\alpha\to\mathcal E_\alpha$ iff ${}^\beta\alpha=\alpha$ iff $\beta$ is a 1-cocycle; by (2) with $\beta=1$, the inner automorphisms $\mathrm{conj}_a$ are exactly $i_{{}^a1}$, i.e. $i_\beta$ with $\beta$ a coboundary. (4) Two extensions with the same class are $\mathcal E_\alpha$ and $\mathcal E_{{}^\beta\alpha}$; isomorphisms between them form a torsor under $\mathrm{Aut}(\mathcal E_\alpha)\cong Z^1=B^1$, i.e. under conjugation by $A$. This is the mechanism behind the statement on p.1 that $\mathcal E(E/F)$ is 'unique up to an isomorphism, which is itself unique up to composition with conjugation by an element of $\mathcal E(E/F)^0$', applied with $H^1(\mathrm{Gal}(E/F),\mathcal E(E/F)^0)=0$ (Hilbert 90 / Lemma 6.1, 6.3).

## Notes
Faithful paraphrase of §3.2 plus routine verification; independently checked by `ext_automorphisms.py`, which builds $\mathcal E_\alpha$ for random cocycles over S3 (on $\mathbb F_3$ trivial and sign), $V_4$ on $\mathbb F_2^2$ and $C_2$ on $\mathbb F_2[C_2]$, verifies associativity, the identity element $\alpha(1,1)^{-1}e(1)$, that $i_\beta$ is an isomorphism, the rule $i_{{}^a\beta}=\mathrm{conj}_a\circ i_\beta$ (with a sign-flip negative control in odd characteristic), and counts automorphisms by brute force over all $\beta$ ($|\mathrm{Aut}|=|Z^1|$, inner $=|B^1|$).
Intuition: the non-canonicity of $\mathcal E(E/F)$ is exactly $Z^1/B^1$-free, so the only ambiguity left is inner conjugation by the kernel, which acts trivially on cohomology but NOT on cocycles; that is the whole problem the paper addresses.
