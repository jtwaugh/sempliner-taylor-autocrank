+++
title = "Section 3.2 group extensions and automorphisms"
pages = "26"
status = "verified"
+++

If $\alpha$ is a 2-cocycle and $\beta : G \to A$ is any function then
$${}^{\beta}\alpha(g_1,g_2) = \alpha(g_1,g_2)\beta(g_1g_2)\beta(g_1)^{-1}\,{}^{g_1}\beta(g_2)^{-1}$$
is another 2-cocycle. [...] where $\mathcal{E}_\alpha$ is the group with elements $a e_\alpha(g)$ with $a \in A$ and $g \in G$ with the multiplication rule
$$a_1 e_\alpha(g_1) a_2 e_\alpha(g_2) = a_1\,{}^{g_1}a_2\,\alpha(g_1,g_2) e_\alpha(g_1g_2).$$
There is an isomorphism of extensions
$$i_\beta : \mathcal{E}_\alpha \xrightarrow{\sim} \mathcal{E}_{{}^\beta\alpha},\qquad a e_\alpha(g) \mapsto a\beta(g) e_{{}^\beta\alpha}(g)$$
for any map $\beta : G \to A$. Thus the isomorphism class of the extension $\mathcal{E}_\alpha$ only depends on $[\alpha] \in H^2(G,A)$, but not canonically. If $a \in A$ we set $({}^a\beta)(g) = \beta(g)a/{}^ga$, and we have
$$i_{{}^a\beta} = \mathrm{conj}_a \circ i_\beta.$$
Any element $\beta \in Z^1(G,A)$ gives rise to an automorphism of extensions $i_\beta : \mathcal{E}_\alpha \to \mathcal{E}_\alpha$, and in fact this establishes an isomorphism between $Z^1(G,A)$ and the group of automorphisms of the extension $\mathcal{E}_\alpha$. The automorphism arises as conjugation by an element of $A$ if and only if $\beta$ is a coboundary. Thus, if $H^1(G,A) = (0)$, then every automorphism of the extension $\mathcal{E}_\alpha$ arises by conjugation by an element of $A$.
