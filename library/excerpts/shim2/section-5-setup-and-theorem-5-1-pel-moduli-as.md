+++
title = "Section 5 setup and Theorem 5.1 (PEL moduli as rational Shimura varieties)"
pages = "78-79"
status = "verified"
+++

We will write $G_c={}^{(\mu_h{}^{c}\mu_h)^{-1},\mu_h^{-1}(-1)}G$, which is compact mod centre, and let $C$ be the $G_c$-conjugacy class of $\mu_h$. Then $Y(C)_G=[\mu_h]_{G(\mathbb{R})}$. [...]

Choose a finite Galois extension $E/\mathbb{Q}$ which is acceptable for $E$, and an element $\mathfrak{a}^+\in\mathcal{H}(E/\mathbb{Q})^+$. Also choose an infinite place $w_\infty$ of $E$ and a section $s:\{1,c_{w_\infty}\}\backslash\mathrm{Gal}(E/\mathbb{Q})\to\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q})_{\infty,\mathfrak{a}}$. Define $\psi_{w_\infty}\in Z^1_{\mathrm{alg}}(W_{E_{w_\infty}/\mathbb{R},\mathfrak{a}},G(E_{w_\infty}))$ by $\psi_{w_\infty}|_{E^\times_{w_\infty}}=\mathrm{wt}$ and $\psi_{w_\infty}(j_{w_\infty})=\mu_h(-1)$. Then define $\psi_\infty\in Z^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q})_{\infty,\mathfrak{a}},G(E_\infty))$ by
$$\psi_\infty(\sigma)=\prod_{\tau\in\{1,c_{w_\infty}\}\backslash\mathrm{Gal}(E/\mathbb{Q})}s(\tau)^{-1}\psi_{w_\infty}(s(\tau)\sigma s(\tau\sigma)^{-1})$$
and $\psi=(1,\psi_\infty)\in Z^1_{\mathrm{alg}}(\mathcal{E}^{\mathrm{loc}}(E/\mathbb{Q})_{\mathfrak{a}},G(\mathbb{A}_E))$. Then $(G,\psi,[\mu]_G,U)\in\mathrm{RSD}(E,\mathfrak{a};L(B,*,V,(\ ,\ ),h))$. Note that $(1,1)\in\mathrm{Label}_{\mathfrak{a}}(G,\psi,[\mu]_G)$. [...]

**Theorem 5.1.** *Suppose that $(B,*,V,(\ ,\ ),h)$ is PEL data of type A or C. Let $G/\mathbb{Q}$ be the reductive group defined above and $U\subset G(\mathbb{A}^\infty)$ be a sufficiently small open compact subgroup. Choose $E/\mathbb{Q}$ acceptable for $G$ and $\mathfrak{a}^+\in\mathcal{H}(E/\mathbb{Q})^+$. Let $(G,\psi,[\mu]_G,U)\in\mathrm{RSD}(E,\mathfrak{a};\mathbb{C})$ be as defined above. Then there is an isomorphism*
$$S(B,*,V,(\ ,\ ),h)_U\xrightarrow{\sim}\mathrm{Sh}(G,\psi,[\mu_h^{-1}],U)$$
*(of varieties over $\mathbb{C}$). If $(A,\lambda,i,\eta)$ maps to $y$ then there is an isomorphism of Hodge structures*
$$(H^1(A,\mathbb{Q}),\mathrm{Fil}^1\mathrm{Fil}^1H^1(A(\mathbb{C}),\mathbb{Q})\otimes_{\mathbb{Q}}\mathbb{C})\cong(\mathcal{W}_{r,y},\mathrm{Fil}^1\mathcal{W}_{r,y}\otimes_{\mathbb{Q}}\mathbb{C}).$$
