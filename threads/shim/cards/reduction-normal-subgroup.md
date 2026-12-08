+++
title = "Reduction along a normal subgroup with compact quotient"
lifecycle = "active"
deps = ["milne-conjugation-ncf"]
conventions = [
    "shimura_datum",
    "sh_gf",
]
sources = ["shim2#lemma-3-3-reduction-along-a-normal-subgroup"]
checks = []
+++

## Statement

(Lemma 3.3.) Let $(G,Y)$ be a Shimura datum and $H\subset G$ a normal connected reductive subgroup with $(G/H)(\mathbb R)$ compact and every $\mu\in Y$ trivial in $G/H$; $U$ sufficiently small. Then (1) $Y$ is a single $H(\mathbb R)$-class, so $(H,Y)$ is a Shimura datum; (2) $G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$ is finite; (3) $(G/H)(\mathbb Q)\cap\mathrm{Im}(U\to(G/H)(\mathbb A^\infty))=\{1\}$; (4),(5) $\mathrm{Sh}(G,Y)_U=\coprod_{h}\mathrm{Sh}(H,Y)_{hUh^{-1}\cap H(\mathbb A^\infty)}$ over $h\in G(\mathbb Q)H(\mathbb A^\infty)\backslash G(\mathbb A^\infty)/U$, embedded via $\mathrm{Sh}(h^{-1},i)$.

## Proof

(Paper p.40.) (1): $G(\mathbb R)=H(\mathbb R)\cdot(\text{compact})$ and the $\mu$ are trivial on $G/H$, so the centralizer argument gives one $H(\mathbb R)$-orbit. (2): $(G/H)(\mathbb Q)\backslash(G/H)(\mathbb A^\infty)/\bar U$ is finite since $(G/H)(\mathbb R)$ is compact (finiteness of class numbers). (3): $(G/H)(\mathbb Q)$ is discrete in $(G/H)(\mathbb A^\infty)$ when $(G/H)(\mathbb R)$ is compact, so meets a small $U$ trivially. (4)-(5) follow by decomposing along the finite set in (2) and using (3) to see that the stabilizers are exactly $H(\mathbb Q)$.

## Notes

Paraphrase of the paper's argument. Not machine-checked.
