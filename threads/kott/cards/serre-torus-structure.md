+++
title = "Structure of the character lattice of the Serre torus"
lifecycle = "active"
deps = []
conventions = ["serre"]
sources = ["kott5#section-2-3-functorialities-of-b-and-taniyama"]
checks = [
    { id = "serre_torus", kind = "falsification", runner = "py", path = "checks/serre_torus.py" },
]
+++

## Statement
For $E/\mathbb Q$ finite Galois with complex conjugation $c\in G=\mathrm{Gal}(E\cap\mathbb C/\mathbb Q)$, let $X^*(S_{E,\mathbb C})=\{(\varphi,w)\in\mathrm{Map}(G,\mathbb Z)\times\mathbb Z:\varphi(\sigma c\tau)+\varphi(\sigma\tau)=w\ \forall\sigma,\tau\}$ be the CHARACTER group of the Serre torus. Then: (1) $\sigma(\varphi,w)=(\tau\mapsto\varphi(\sigma^{-1}\tau),w)$ and $X^*([\tau])(\varphi,w)=(\tau'\mapsto\varphi(\tau'\tau^{-1}),w)$ preserve $X^*(S_E)$ and $[\tau_1\tau_2]=[\tau_1][\tau_2]$; (2) for $\mu^{\mathrm{can}}$ with $X^*(\mu^{\mathrm{can}})(\varphi,w)=\varphi(1)$: ${}^\sigma\mu^{\mathrm{can}}=[\sigma^{-1}]\circ\mu^{\mathrm{can}}$ and $\mathrm{wt}=([c\tau]\mu^{\mathrm{can}})([\tau]\mu^{\mathrm{can}})$ for all $\tau$; (3) $N_{E/E_0}:S_{E,\mathbb C}\to S_{E_0,\mathbb C}$ is an isomorphism, $E_0$ the maximal CM (or totally real) subfield, i.e. the fixed field of $N=\langle cc':c'\sim c\rangle$.

## Proof
(kott5 §2.3 p.21; §9.1 p.99-100.) Substituting $x=\sigma\tau$ the condition says $\varphi(c'x)+\varphi(x)=w$ for every conjugate $c'=\sigma c\sigma^{-1}$; this set of conditions is stable under left translation (conjugates are permuted) and right translation, giving (1); contravariance gives $X^*([\tau_1\tau_2])=X^*([\tau_2])\circ X^*([\tau_1])$. (2) $\langle[\tau]\mu^{\mathrm{can}},(\varphi,w)\rangle=\varphi(\tau^{-1})$, so the wt identity is $\varphi(\tau^{-1}c)+\varphi(\tau^{-1})=w$, an instance of the condition with $c'=\tau^{-1}c\tau$; and $\langle{}^\sigma\mu^{\mathrm{can}},\chi\rangle=\langle\mu^{\mathrm{can}},\sigma^{-1}\chi\rangle=\varphi(\sigma)=\langle[\sigma^{-1}]\mu^{\mathrm{can}},\chi\rangle$. (3) From $\varphi(c'x)=w-\varphi(x)=\varphi(c''x)$ we get $\varphi(c'c''y)=\varphi(y)$, so $\varphi$ is $N$-invariant, i.e. pulled back from $G/N$, which is the condition defining $X^*(S_{E_0})$; $c$ is central in $G/N$, so $E_0$ is CM or totally real.

## Notes
Independently verified by `serre_torus.py` with exact rational linear algebra for: imaginary quadratic ($C_2$), $\mathbb Q(2^{1/3},\zeta_3)$ ($S_3$, $c$ a transposition, $E_0=\mathbb Q(\sqrt{-3})$, rank 2), cyclic quartic CM ($C_4$, rank 3), $\mathbb Q(2^{1/4},i)$ ($D_4$, $c$ a reflection, $E_0=\mathbb Q(\zeta_8)$, rank 3), CM octic $D_4$ with central $c$ (rank 5), totally real (rank 1). (My own first guess $E_0=\mathbb Q(i)$ for $\mathbb Q(2^{1/4},i)$ was wrong; the computation found $E_0=\mathbb Q(i,\sqrt2)$, which is indeed CM.)
ERRATUM (p.21, PNG verified): 'a torus $S_{E,\mathbb C}/\mathbb Q$, called the Serre torus, with cocharacter group $X^*(S_E)=\ldots$' — $X^*$ and the formula $X^*(\mu^{\mathrm{can}})(\varphi,w)=\varphi(1)\in X^*(\mathbb G_m)$ make sense only for the *character* group; §9.1 (p.99) says 'characterized by $X^*(S_E)$' correctly. Same character/cocharacter slip as for $T_{2,E}$ on p.7.
