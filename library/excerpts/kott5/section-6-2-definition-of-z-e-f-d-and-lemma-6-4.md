+++
title = "Section 6.2 definition of Z(E/F)_D and Lemma 6.4"
pages = "53"
status = "verified"
+++

We will write $\mathcal{Z}(E/F)_D$ for the group of 3-tuples
$$\boldsymbol\alpha = (\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta) \in [\alpha^{\mathrm{loc}}_{E/F,D}]\times[\alpha^{\mathrm{glob}}_{E/F,D}]\times C^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb{A}_D))\times C^1(\mathrm{Gal}(D/E),\mathcal{E}^{\mathrm{glob}}(E/F)^0_D)$$
such that ${}^\beta\alpha^{\mathrm{loc}} = \alpha^{\mathrm{glob}} \in Z^2(\mathrm{Gal}(D/F),T_{2,E}(\mathbb{A}_D))$. We will also write $\mathcal{B}(E/F)_D$ for the abelian group consisting of pairs $\gamma = (\gamma^{\mathrm{glob}},\gamma^{\mathrm{loc}})$ where $\gamma^{\mathrm{glob}} : \mathrm{Gal}(D/F)\to\mathcal{E}^{\mathrm{glob}}(E/F)^0_D$ and $\gamma^{\mathrm{loc}} : \mathrm{Gal}(D/F)\to\mathcal{E}(E/F)^{\mathrm{loc}}_D$; with pointwise multiplication. Then $\mathcal{B}(E/F)_D$ acts on $\mathcal{Z}(E/F)_D$ via
$${}^{(\gamma^{\mathrm{glob}},\gamma^{\mathrm{loc}})}(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta) = ({}^{\gamma^{\mathrm{glob}}}\alpha^{\mathrm{glob}},{}^{\gamma^{\mathrm{loc}}}\alpha^{\mathrm{loc}},\gamma^{\mathrm{glob}}\beta(\gamma^{\mathrm{loc}})^{-1}).$$
We write $\mathcal{H}(E/F)_D$ for the set of orbits of $\mathcal{B}(E/F)_D$ on $\mathcal{Z}(E/F)_D$. [...] Moreover $T_{2,E}(\mathbb{A}_D)$ acts on $\mathcal{Z}(E/F)_D$ via ${}^t(\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},\beta) = (\alpha^{\mathrm{glob}},\alpha^{\mathrm{loc}},{}^t\beta)$. This action commutes with the action of $\mathcal{B}(E/F)_D$, and the induced action of $\mathcal{B}(E/F)_D\times T_{2,E}(\mathbb{A}_E)_D$ is transitive (because $H^1(\mathrm{Gal}(D/F),T_{2,E}(\mathbb{A}_D)) = (0)$). The stabilizer in $\mathcal{B}(E/F)_D\times T_{2,E}(\mathbb{A}_D)$ of any $\boldsymbol\alpha$ is the group of $(({}^a1,{}^b1),bc/a)$ with $a\in\mathcal{E}^{\mathrm{glob}}(E/F)^0_D$ and $b\in\mathcal{E}^{\mathrm{loc}}(E/F)^0_D$ and $c\in T_{2,E}(\mathbb{A}_F)$.

Lemma 6.4. (1) If $w_1\neq w_2$ are places of $E$, then the intersection of the images of $D^\times_{w_1}$ and $D^\times_{w_2}$ in $\mathbb{A}_D^\times/D^\times$ is trivial. Thus $\mathcal{E}^{\mathrm{glob}}(E/F)^0_D\cap\mathcal{E}^{\mathrm{loc}}(E/F)^0_D = \{1\}$. (2) If $t\in\mathcal{E}^{\mathrm{glob}}(E/F)^0_D$ and $s\in\mathcal{E}^{\mathrm{loc}}(E/F)^0_D$ and $st\in T_{2,E}(\mathbb{A}_F)$, then $s$ and $t\in T_{2,E}(\mathbb{A}_F)$.
