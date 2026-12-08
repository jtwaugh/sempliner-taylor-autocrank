+++
title = "Basic and compactifying cocharacter classes and the compact-adjoint uniqueness lemma"
lifecycle = "active"
deps = []
conventions = [
    "basic_cochar",
    "compactifying",
]
sources = ["shim2#section-2-4-basic-and-compactifying"]

[[checks]]
id = "real_groups"
kind = "falsification"
path = "checks/shimura_datum_real_groups.py"
runner = "py"
fresh_checker = false
description = "Lemma 2.2 on H^x and U(3): mu through independently generated maximal R-tori (all Weyl permutations) is basic and explicitly G(R)-conjugate to the base mu; basic only on R-tori along an exp(sA) path; mu(S^1) real mod centre for basic mu; compact case compactifying <=> even adjoint weights for all diag(z^a,z^b,z^c), |a|,|b|,|c|<=2 on U(3); counterexample diag(z,z^-1) on H^x (basic, compactifying, non-central, non-minuscule). Also the mu<->h instances shared with mu-h-equivalence. Not tested: non-compact Lemma 2.2-type statements, other groups."
+++

## Statement

Let $G/\mathbb R$ be reductive, with complex conjugation $c$ and ${}^c\mu(z)=c(\mu(\bar z))$. Following §2.4 (p.22): $\mu\in X_*(G)(\mathbb C)$ is *basic* if $\mu\,{}^c\mu$ factors through $Z(G)$, and *compactifying* if it is basic and $\mathrm{ad}\,\mu(-1)\in G^{\mathrm{ad}}(\mathbb R)$ is a Cartan involution. Both properties are $G(\mathbb R)$-conjugation invariant.

(a) Every basic $\mu$ factors through a maximal torus of $G$ defined over $\mathbb R$.

(b) (Lemma 2.2.) Suppose $G^{\mathrm{ad}}(\mathbb R)$ is compact. Every $G$-conjugacy class $C\subset X_*(G)$ contains a unique $G(\mathbb R)$-conjugacy class $Y(C)_G$ consisting of those $\mu\in C(\mathbb C)$ which factor through a maximal torus defined over $\mathbb R$, and the elements of $Y(C)_G$ are basic. Combined with (a): $Y(C)_G$ is exactly the set of basic elements of $C$, so it is the unique basic $G(\mathbb R)$-class in $C$.

(c) Suppose $G^{\mathrm{ad}}(\mathbb R)$ is compact and $\mu$ is basic. Then $\mu$ is compactifying iff $\mathrm{ad}\,\mu(-1)=1$ in $G^{\mathrm{ad}}$, iff every weight of $\mathrm{ad}\circ\mu$ on $\mathrm{Lie}\,G^{\mathrm{ad}}_{\mathbb C}$ is even. In particular a *minuscule* compactifying $\mu$ is central. Without the minuscule hypothesis this fails: $\mu(z)=\mathrm{diag}(z,z^{-1})$ on $G=\mathbb H^\times$ is basic and compactifying but not central.

## Proof

Write $\bar\mu$ for the image of $\mu$ in $G^{\mathrm{ad}}$. Then $\mu$ is basic iff $\bar\mu\,{}^c\bar\mu=1$, i.e. ${}^c\bar\mu=\bar\mu^{-1}$.

(a) (The paper states this on p.22, citing [BW] §I.7.1; here is a direct argument.) For $|z|=1$ we have $\bar z=z^{-1}$, so $c(\bar\mu(z))={}^c\bar\mu(\bar z)=\bar\mu(\bar z)^{-1}=\bar\mu(z)$. Hence $\bar\mu(S^1)\subset G^{\mathrm{ad}}(\mathbb R)$. Since $S^1$ is Zariski dense in $\mathbb G_{m,\mathbb C}$, the Zariski closure $S$ of $\bar\mu(S^1)$ is defined over $\mathbb R$, and $S_{\mathbb C}=\mathrm{im}\,\bar\mu$ is a torus. So $S$ is an $\mathbb R$-torus. Its centralizer in $G^{\mathrm{ad}}$ is a connected reductive $\mathbb R$-group, so it contains a maximal torus $\bar T$ defined over $\mathbb R$. This $\bar T$ contains $S$ (since $S$ is central in its centralizer) and is maximal in $G^{\mathrm{ad}}$. Its preimage $T\subset G$ is a maximal torus defined over $\mathbb R$, because $Z(G)$ lies in every maximal torus. Since $\bar\mu$ factors through $\bar T$, $\mu$ factors through $T$.

(b) Here we follow the paper's proof on p.22. *Existence.* Every $\mu\in C(\mathbb C)$ lies in some maximal torus, so it is $G(\mathbb C)$-conjugate into $X_*(T)$ for any maximal $\mathbb R$-torus $T$. *Uniqueness.* Since $G^{\mathrm{ad}}(\mathbb R)$ is compact, all maximal $\mathbb R$-tori are fundamental, hence $G(\mathbb R)$-conjugate (p.22). So if $\mu,\mu'\in C$ factor through maximal $\mathbb R$-tori, we may assume, after a $G(\mathbb R)$-conjugation, that both factor through the same $T$. Two elements of $X_*(T)$ that are $G(\mathbb C)$-conjugate are conjugate under $W_T(\mathbb C)$. For compact $G^{\mathrm{ad}}(\mathbb R)$ we have $W_T(\mathbb C)=W_{T,\mathbb R}$, the image of $N_G(T)(\mathbb R)$ (p.22, citing [H] Thm 11.36 together with $G(\mathbb R)\twoheadrightarrow G^{\mathrm{ad}}(\mathbb R)$). So $\mu,\mu'$ are $N_G(T)(\mathbb R)$-conjugate. *Basic.* $T^{\mathrm{ad}}=\bar T$ is a maximal torus of the compact group $G^{\mathrm{ad}}$, so it is anisotropic and $c$ acts by $-1$ on $X_*(\bar T)$. Hence ${}^c\bar\mu=\bar\mu^{-1}$, i.e. $\mu$ is basic. *Invariance.* For $g\in G(\mathbb R)$, ${}^c(\mathrm{conj}_g\mu)=\mathrm{conj}_g({}^c\mu)$, so basicness is preserved; and $\mathrm{ad}(g\mu(-1)g^{-1})$ is a Cartan involution iff $\mathrm{ad}\,\mu(-1)$ is (conjugate by $\mathrm{ad}\,g\in G^{\mathrm{ad}}(\mathbb R)$). *Combination with (a).* Every basic element of $C$ factors through a maximal $\mathbb R$-torus by (a), so it lies in $Y(C)_G$. Conversely, the elements of $Y(C)_G$ are basic.

(c) By (a), $\theta:=\mathrm{ad}\,\mu(-1)=\bar\mu(-1)$ lies in $G^{\mathrm{ad}}(\mathbb R)$, because $-1\in S^1$. Let $\mathfrak g=\mathrm{Lie}\,G^{\mathrm{ad}}(\mathbb R)$ and let $B$ be its Killing form. Compactness of $G^{\mathrm{ad}}(\mathbb R)$ makes $B$ negative definite on $\mathfrak g$. A Cartan involution $\theta$ requires $-B(X,\theta X)$ to be positive definite. If $\theta X=-X$ with $X\ne0$, then $-B(X,\theta X)=B(X,X)<0$, which is impossible. So the $(-1)$-eigenspace of $\theta$ is $0$, i.e. $\mathrm{Ad}\,\theta=1$ on $\mathfrak g$. Since $G^{\mathrm{ad}}$ is adjoint, $\mathrm{Ad}$ is faithful, so $\theta=1$. Conversely, $\theta=1$ is a Cartan involution of the compact form, so the conditions are equivalent. Now $\mathrm{Ad}\,\mu(-1)$ acts by $(-1)^k$ on the weight-$k$ space of $\mathrm{ad}\circ\mu$, so $\theta=1$ iff all weights are even. If moreover $\mu$ is minuscule (weights in $\{-1,0,1\}$), then all weights are $0$, so $\bar\mu$ is trivial and $\mu$ is central. Counterexample without minuscule: on $\mathbb H^\times$ (with $\mathbb H^\times_{\mathbb C}=\mathrm{GL}_2$), $\mu=\mathrm{diag}(z,z^{-1})$ factors through the diagonal $\mathbb R$-torus, so it is basic by (b). Also $\mu(-1)=-I$ is central, so $\theta=1$ and $\mu$ is compactifying. But its adjoint weights are $\pm2,0$, so $\mu$ is not central.

## Notes

Revision after the FAIL referee report. The earlier version claimed "compact $G^{\mathrm{ad}}(\mathbb R)$: compactifying $\Rightarrow$ central", which is false; the counterexample is now in (c) and in the check. The earlier version also strengthened Lemma 2.2 to "unique basic class" without citing (a). Statement (b) is now verbatim to p.22, and the "unique basic class" form is derived from (a), which is proved here and also stated, with a citation, on p.22. The dependency on `mu-h-equivalence` was unused and has been removed. The check is still shared with that card.
Check `real_groups` (Lemma 2.2 section): (A) $\mathrm{diag}(z,z^{-1})$ on $\mathbb H^\times$ is basic, compactifying, non-minuscule and non-central. (B) On $\mathbb H^\times$ and $U(3)$, maximal $\mathbb R$-tori are generated independently as centralizers of random regular $X\in\mathrm{Lie}\,G(\mathbb R)$. Every $\mu\in X_*(T)\cap C$ (all Weyl permutations) is basic, and an explicit $h\in G(\mathbb R)$ with $h\mu_0h^{-1}=\mu$ is found. (C) Along $g(s)=\exp(sA)$ with $A$ Hermitian, $g\mu_0g^{-1}$ is basic only at $s=0$. (D) The step "$\bar\mu(S^1)\subset G^{\mathrm{ad}}(\mathbb R)$" holds numerically. (E) For all $\mathrm{diag}(z^a,z^b,z^c)$ on $U(3)$ with $|a|,|b|,|c|\le2$: compactifying $\iff$ even adjoint weights, and minuscule plus compactifying $\Rightarrow$ central. There are 9 non-central compactifying classes.
Downstream use: (b) gives $Y(C)_{G'}$ for the compact-adjoint inner forms $G'={}^{\widehat\lambda_G(Y)}G$ on p.23-24, and hence the class $\widehat{\boldsymbol\lambda}_G(Y-C)$ and $Y(C)_{{}^\phi G}$.
