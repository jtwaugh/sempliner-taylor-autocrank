+++
title = "Section 5.3 the real case: W_{C/R} cocycles and lambda-hat"
pages = "47-48"
status = "draft"
+++

5.3. **The real case.** Now suppose that $F=\mathbb{R}$. Choose a representative $\alpha^0_{\mathbb{C}/\mathbb{R}}$ for $[\alpha_{\mathbb{C}/\mathbb{R}}]$ defined by
$$\alpha^0_{\mathbb{C}/\mathbb{R}}(\sigma_1,\sigma_2)=\begin{cases}-1 & \text{if }\sigma_1=\sigma_2=c\\ 1&\text{otherwise.}\end{cases}$$
Then
$$W_{\mathbb{C}/\mathbb{R},\alpha^0_{\mathbb{C}/\mathbb{R}}}\cong\langle\mathbb{C}^\times,j:\ j^2=-1\text{ and }jzj^{-1}={}^cz\rangle,$$
with $e(1)=1$ and $e(c)=j$. Thus an element of $Z^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R},\alpha^0_{\mathbb{C}/\mathbb{R}}},G(\mathbb{C}))$ is a pair $(\nu,J)$ where $\nu\in X_*(G)$ and $J\in G(\mathbb{C})$ satisfy
$$\nu=J{}^c\nu J^{-1}$$
and
$$J{}^cJ=\nu(-1).$$
Moreover $[(\nu,J)]=[(\nu',J')]\in H^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R}},G(\mathbb{C}))$ if there exists $g\in G(\mathbb{C})$ such that
$$\nu'=g\nu g^{-1}$$
and
$$J'=gJ{}^cg^{-1}.$$
If $\mu\in X_*(G)$ and the image of $\mu$ commutes with that of ${}^c\mu$, then we obtain an element $\widehat\lambda_G(\mu)\in Z^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R},\alpha^0_{\mathbb{C}/\mathbb{R}}},G(\mathbb{C}))$ defined by
$$\widehat\lambda_G(\mu)=(\mu{}^c\mu,\mu(-1)).$$
Note that $\kappa(\widehat\lambda_G(\mu))$ equals the image of $\mu$ in $\Lambda_{G,\mathrm{Gal}(\mathbb{C}/\mathbb{R})}$. (To see this note that it suffices to treat the case that $G=T$ is a torus, in which case $\widehat\lambda_G(\mu)=\mathrm{cor}_{\alpha^0_{\mathbb{C}/\mathbb{R}}}\mu$.) If $\mu{}^c\mu$ factors through $Z(G)$, then $\widehat\lambda_G(\mu)\in Z^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R},\alpha^0_{\mathbb{C}/\mathbb{R}}},G(\mathbb{C}))_{\mathrm{basic}}$. This induces maps
$$\widehat{\boldsymbol\lambda}_G:G(\mathbb{R})\backslash\{\mu\in X_*(G):\ \text{the images of }\mu\text{ and }{}^c\mu\text{ commute}\}\longrightarrow H^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R}},G(\mathbb{C}))$$
and
$$\widehat{\boldsymbol\lambda}_G:G(\mathbb{R})\backslash\{\mu\in X_*(G):\ {}^c\mu=\mu^{-1}\in X_*(G^{\mathrm{ad}})\}\twoheadrightarrow H^1_{\mathrm{alg}}(W_{\mathbb{C}/\mathbb{R}},G(\mathbb{C}))_{\mathrm{basic}}.$$
