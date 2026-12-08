+++
title = "Algebraic cohomology is canonical although algebraic cocycles are not"
lifecycle = "active"
deps = ["ext-uniqueness"]
conventions = [
    "zalg",
    "nu",
    "ext_e",
]
sources = ["kott5#section-3-2-group-extensions-and-automorphisms"]
checks = []
+++

## Statement
Let $\mathcal E$ be an extension of $\Gamma$ by an abelian group $\mathcal E^0$ with $H^1(\Gamma,\mathcal E^0)=0$, let $G$ be a group with $\Gamma$-action (acted on by $\mathcal E$ through $\Gamma$), and let $Z^1_{\mathrm{alg}}(\mathcal E,G)\subset Z^1(\mathcal E,G)$ be the cocycles whose restriction to $\mathcal E^0$ lies in a fixed $G\rtimes\Gamma$-stable class $\mathcal N$ of homomorphisms $\mathcal E^0\to G$ (a pre-algebraicity condition, with ${}^{\nu(e)}\nu=\nu$). Then:
1. $Z^1_{\mathrm{alg}}$ is stable under the coboundary action of $G$, so $H^1_{\mathrm{alg}}(\mathcal E,G)=G\backslash Z^1_{\mathrm{alg}}(\mathcal E,G)$ is defined.
2. For conjugation $\mathrm{conj}_a$ by $a\in\mathcal E^0$, the induced map $\phi\mapsto\phi\circ\mathrm{conj}_a$ on $Z^1_{\mathrm{alg}}$ equals $\phi\mapsto{}^{\boldsymbol\nu_\phi(a)}\phi$ (coboundary action of $\phi(a)=\boldsymbol\nu_\phi(a)\in G$), hence is trivial on $H^1_{\mathrm{alg}}$.
3. Consequently $H^1_{\mathrm{alg}}(\mathcal E,G)$ depends on $\mathcal E$ only up to unique isomorphism (any two isomorphisms of extensions induce the same bijection), while $Z^1_{\mathrm{alg}}(\mathcal E,G)$ is only defined up to the non-trivial automorphisms $\phi\mapsto{}^{\boldsymbol\nu_\phi(a)}\phi$.

## Proof
(kott5 §1 p.1-2; §4 p.36-41 axiomatic set-up; §5.1 p.44 for the local Weil group.) (1) If $\phi|_{\mathcal E^0}=\nu\in\mathcal N$ then $({}^g\phi)|_{\mathcal E^0}={}^g\nu\in\mathcal N$ by $G$-stability. (2) For $e\in\mathcal E$: $\phi(aea^{-1})=\phi(a)\,{}^a\phi(e)\,{}^{ae}\phi(a^{-1})=\phi(a)\phi(e)\,{}^{e}\phi(a)^{-1}$ since $\mathcal E^0$ acts trivially on $G$, which is the coboundary action of $\phi(a)=\nu(a)$. (3) By [[ext-uniqueness]] (applied with $H^1(\Gamma,\mathcal E^0)=0$) any two isomorphisms of extensions differ by some $\mathrm{conj}_a$, which by (2) acts trivially on $H^1_{\mathrm{alg}}$; the maps on cocycles differ by ${}^{\nu(a)}(\cdot)$, which is non-trivial in general.

## Notes
Paraphrase of the introduction's claim ('It is easy to verify that despite the ambiguity in the definition of E(E/F), the pointed set H^1_alg is well defined up to unique isomorphism. However Z^1_alg is not.') with the two-line argument made explicit; the identity in (2) is the same computation that `cor_twist_and_loc.py` and `torsor_model.py` verify numerically in finite models (z_t for t in the stabilizer acts by ${}^{\nu(b)}$).
Doubt: the paper states the axioms in §4 with a general pre-algebraicity condition $\mathcal N$ with the extra condition ${}^{\nu(e)}\nu=\nu$; for non-basic $\nu$ the twist in (2) is by $\phi(a)=\nu(a)$, which is still a coboundary, so the conclusion does not need basicness.
