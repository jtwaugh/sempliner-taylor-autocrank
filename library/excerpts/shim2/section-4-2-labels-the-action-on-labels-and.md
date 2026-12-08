+++
title = "Section 4.2: labels, the action on labels and Lemma 4.2"
pages = "53-54"
status = "verified"
+++

If $(G,\psi,C)$ is a an object of $\mathrm{RSD}(E,\mathfrak{a};\mathbb{C})^-$, we define $\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ to be the set of pairs $(\phi,b)$ where
(1) $\phi\in Z^1_{\mathrm{alg}}(\mathcal{E}_3(E/\mathbb{Q})_{\mathfrak{a}},G(E))_{\mathrm{basic}}$ with $\mathrm{loc}[\phi]=\widehat{\boldsymbol{\lambda}}_{{}^{\mathrm{res}_{\mathbb{C}/\mathbb{R}}\psi}G}(Y(C)^{-1}_{{}^{\mathrm{res}_{\mathbb{C}/\mathbb{R}}\psi}G})[\psi]\in H^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q}),G(\mathbb{A}_E))_{\mathrm{basic}}$,
(2) and $b\in G(\mathbb{A}^\infty_E)$ with $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak{a}}\phi={}^{b}\mathrm{res}^\infty\psi\in Z^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q})_{\mathfrak{a}},G(\mathbb{A}^\infty_E))_{\mathrm{basic}}$.

Note that $\boldsymbol{\nu}_\phi=\boldsymbol{\nu}_\psi\boldsymbol{\nu}^{-1}_{Y(C)}$. We set $(G,\psi,C)_{(\phi,b)}=({}^{\phi}G,Y(C)_{{}^{\phi}G})$, a Deligne Shimura datum. Note that $\mathrm{conj}_b:{}^{\psi}G(\mathbb{A}^\infty)\xrightarrow{\sim}{}^{\phi}G(\mathbb{A}^\infty)$.

[p. 54] There is an action of $G(E)\times\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$ on $\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ via
$$(\gamma,(\zeta,g))(\phi,b)=({}^{\gamma}\phi\zeta,\gamma b(g^\infty)^{-1}).$$
[...] We call two elements of $\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ *equivalent* if one is a translate of the other by an element of $G(E)\times({}^{\psi}G)(\mathbb{A}^\infty)$.

**Lemma 4.2.** (1) *$\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)\neq\emptyset$, and for $(\phi,b)\in\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ we have $\#(\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)/\sim)=\#\ker^1(\mathrm{Gal}(E/\mathbb{Q}),{}^{\phi}G(E))=\#\ker^1(\mathbb{Q},{}^{\phi}G)$, which in particular is finite.*
(2) *The action of $G(E)\times\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$ on $\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ is transitive.*
(3) *The map from $\ker(H^1(\mathrm{Gal}(E/\mathbb{Q}),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),{}^{\phi}G(\mathbb{A}_E))\oplus H^1(\mathrm{Gal}(\mathbb{C}/\mathbb{R}),Z(G)(\mathbb{C})))$ to $\ker(H^1(\mathrm{Gal}(E/\mathbb{Q}),G(E))\to H^1(\mathrm{Gal}(E/\mathbb{Q}),{}^{\phi}G(\mathbb{A}_E)))$ is surjective.*
(4) *The stabilizer in $G(E)\times\widetilde{G}_{E,\psi}(\mathbb{A}^\infty)$ of $(\phi,b)\in\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ is $(1\times i_{(\phi,b)})({}^{\phi}G)(E)^{\mathbb{Q}}_{\mathbb{R}})$.*
(5) *The stabilizer in $G(E)\times{}^{\psi}G(\mathbb{A}^\infty)$ of $(\phi,b)\in\mathrm{Label}_{\mathfrak{a}}(G,\psi,C)$ is $(1\times\mathrm{conj}_b^{-1})({}^{\phi}G(\mathbb{Q}))$.*
