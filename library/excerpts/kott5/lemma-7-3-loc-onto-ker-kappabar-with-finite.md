+++
title = "Lemma 7.3 loc onto ker kappabar with finite fibres"
pages = "75"
status = "verified"
+++

Lemma 7.3. $\mathrm{loc} : B(F,G)_{\mathrm{basic}}\to\ker\overline\kappa\subset B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$ is surjective with finite fibres.
Proof: For the surjectivity, if $\overline\kappa(\boldsymbol\psi) = 1$, then we may then lift $\kappa(\boldsymbol\psi)\in(\Lambda_G\otimes\mathbb{Z}[V_E])_{\mathrm{Gal}(E/F)}$ to an element $\lambda\in(\Lambda_G\otimes\mathbb{Z}[V_E]_0)_{\mathrm{Gal}(E/F)}$. The image of $\lambda$ in $\prod_{v|\infty}\Lambda_{G,\mathrm{Gal}(E_{\tilde v}/F_v)}$ equals the image of $\kappa(\boldsymbol\psi)$ and hence the image of $\mathrm{res}_\infty\boldsymbol\psi$. Thus we can find $\boldsymbol\phi\in B^(F,G)_{\mathrm{basic}}$ with $\mathrm{res}_\infty\mathrm{loc}\boldsymbol\phi = \mathrm{res}_\infty\boldsymbol\psi$ and $\kappa(\boldsymbol\phi) = \lambda$. This implies that $\kappa\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi = \kappa\mathrm{res}^\infty\boldsymbol\psi$, so that $\mathrm{res}^\infty\mathrm{loc}\boldsymbol\phi = \kappa\mathrm{res}^\infty\boldsymbol\psi$. Thus $\mathrm{loc}\boldsymbol\phi = \boldsymbol\psi$.
If $\boldsymbol\phi,\boldsymbol\phi'\in B(F,G)_{\mathrm{basic}}$ have the same image in $B^{\mathrm{loc}}(F,G)_{\mathrm{basic}}$, then $\boldsymbol\phi'\boldsymbol\phi^{-1}\in B(F,{}^\phi G)_{\mathrm{basic}}$ has $\boldsymbol\nu_{\phi'\phi^{-1}} = 1$ and so $\boldsymbol\phi'\boldsymbol\phi^{-1}\in H^1(\mathrm{Gal}(\overline F/F),{}^\phi G)$. In fact $\boldsymbol\phi'\boldsymbol\phi^{-1}\in\ker^1(\mathrm{Gal}(\overline F/F),{}^\phi G)$, which is finite.
