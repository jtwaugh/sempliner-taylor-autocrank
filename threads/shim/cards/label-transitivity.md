+++
title = "The extended group acts transitively on labels with the twisted rational points as stabilizers"
lifecycle = "active"
deps = [
    "gtilde-exact-sequence",
    "rsd-category-composition",
    "basic-compactifying-classes",
    "lambda-hat-real-cocycle",
]
conventions = [
    "label",
    "gtilde",
]
sources = ["shim2#section-4-2-labels-the-action-on-labels-and"]

[[checks]]
id = "gtilde_labels"
kind = "falsification"
path = "checks/gtilde_exact_sequence_toy.py"
runner = "py"
fresh_checker = false
description = "Finite places only (GL2(F3), Gamma=Z/2, trivial ker^1): action preserves labels (condition (2)), is an action, is transitive, stabilizer in G(E) x psiG(A) = {(d, b^-1 d b)}. Does not test condition (1) at infinity, nontrivial ker^1, or the count."

[[checks]]
id = "rsd_composition"
kind = "falsification"
path = "checks/rsd_composition_toy.py"
runner = "py"
fresh_checker = false
description = "Item (F) at finite places with inner f: Label(phi,g,f) maps labels to labels, Label(m2 o m1) = Label(m2) o Label(m1), equivariance along (f(gamma), g f(h) g^-1)."

[[checks]]
id = "label_ker1"
kind = "falsification"
path = "checks/label_ker1_toy.py"
runner = "py"
fresh_checker = false
description = "Grunwald-Wang-type toy (Gamma=(Z/8)^x acting on Z/8, three places with cyclic decomposition groups, Shapiro-induced local groups) with ker^1 = Z/2 computed independently: #(Label/~) = #ker^1, G(E) x G~ transitive while G(E) x psiG(A) is not, the zeta relating the two classes is nontrivial in ker^1, stabilizer (5), action axioms. Abelian G, finite places only; condition (1) at infinity and Lemma 2.1's component argument are not modelled."
+++

## Statement

(§4.2 and Lemma 4.2(1),(2),(3),(5), p.53-56.) Let $(G,\psi,C)$ be an object of $\mathrm{RSD}(E,\mathfrak a;\mathbb C)^-$, and write ${}^\psi G_{\mathbb R}$ for the twist of $G_{\mathbb R}$ by $\mathrm{res}_{\mathbb C/\mathbb R}\psi$; its adjoint group has compact real points. $\mathrm{Label}_{\mathfrak a}(G,\psi,C)$ is the set of pairs $(\phi,b)$ such that

1. $\phi\in Z^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q)_{\mathfrak a},G(E))_{\mathrm{basic}}$ with $\mathrm{loc}[\phi]=\widehat{\boldsymbol\lambda}_{{}^\psi G_{\mathbb R}}(Y(C)^{-1}_{{}^\psi G_{\mathbb R}})[\psi]$ in $H^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/\mathbb Q),G(\mathbb A_E))_{\mathrm{basic}}$ (a condition on classes; at $\infty$ the class of $\phi$ is that of $\psi$ twisted by $\widehat{\boldsymbol\lambda}(Y(C)^{-1})$);
2. $b\in G(\mathbb A_E^\infty)$ with $\mathrm{res}^\infty\mathrm{loc}_{\mathfrak a}\phi={}^b\,\mathrm{res}^\infty\psi$ (an identity of cocycles at the finite places only).

$G(E)\times\widetilde G_{E,\psi}(\mathbb A)$ acts on $\mathrm{Label}$ by $(\gamma,(\zeta,g))(\phi,b)=({}^\gamma\phi\,\zeta,\ \gamma b(g^\infty)^{-1})$. Elements $(1,(1,h))$ with $h\in{}^\psi G(\mathbb R)$ act trivially (since $h^\infty=1$), so the action factors through $G(E)\times\widetilde G_{E,\psi}(\mathbb A)/{}^\psi G(\mathbb R)$; on $\mathrm{Label}/\!\sim$ it descends further to $G(E)\times\widetilde G_{E,\psi}(\mathbb A^\infty)$ (see Notes). Write $\sim$ for the orbit relation of $G(E)\times{}^\psi G(\mathbb A^\infty)$. Then:

- (0) The formula preserves $\mathrm{Label}$ and is an action. $({}^\phi G,Y(C)_{{}^\phi G})$ is a Deligne Shimura datum, with $Y(C)_{{}^\phi G}$ the class of p.24. $\mathrm{Label}/\!\sim$ is in bijection with $\{\boldsymbol\phi\in H^1_{\mathrm{alg}}(\mathcal E_3,G(E))_{\mathrm{basic}}:\mathrm{loc}\,\boldsymbol\phi=\widehat{\boldsymbol\lambda}(Y(C)^{-1})[\psi]\}$ via $(\phi,b)\mapsto[\phi]$.
- (1) $\mathrm{Label}\neq\emptyset$, and $\#(\mathrm{Label}/\!\sim)=\#\ker^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(E))=\#\ker^1(\mathbb Q,{}^\phi G)<\infty$.
- (2) $G(E)\times\widetilde G_{E,\psi}(\mathbb A)$ acts transitively on $\mathrm{Label}$.
- (3) For $(\phi,b)\in\mathrm{Label}$, the map $\ker\big(H^1(\mathrm{Gal}(E/\mathbb Q),Z(G)(E))\to H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(\mathbb A_E))\oplus H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))\big)\to\ker\big(H^1(\mathrm{Gal}(E/\mathbb Q),G(E))\to H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(\mathbb A_E))\big)$ is surjective. (Here the second $H^1$ is for ${}^\phi G$.)
- (5) The stabilizer of $(\phi,b)$ in $G(E)\times{}^\psi G(\mathbb A^\infty)$ is $\{(\delta,b^{-1}\delta b):\delta\in{}^\phi G(\mathbb Q)\}$.
- (F) A morphism $(\varphi,g,f):(G_1,\psi_1,C_1)\to(G_2,\psi_2,C_2)$ induces $\mathrm{Label}(\varphi,g,f)(\phi_1,b_1)=((f\circ\phi_1)\varphi,\ f(b_1)g^{-1})$, a map of label sets. It is equivariant along $G_1(E)\times{}^{\psi_1}G_1(\mathbb A^\infty)\to G_2(E)\times{}^{\psi_2}G_2(\mathbb A^\infty)$, $(\gamma,h)\mapsto(f(\gamma),gf(h)g^{-1})$, so it descends to $\mathrm{Label}/\!\sim$. Equivariance is not claimed for $\widetilde G$.

## Proof

Throughout, products of a central cocycle with any cocycle are cocycles, and central multiplication commutes with the twisting bijections. For $(\zeta,g)\in\widetilde G(\mathbb A)$ the defining relation rearranges to $\psi\zeta={}^{g^{-1}}\psi$ (card `gtilde-exact-sequence`).

*(0) Labels are preserved.* Let $(\phi,b)\in\mathrm{Label}$, $\gamma\in G(E)$ and $(\zeta,g)\in\widetilde G(\mathbb A)$. Since $\zeta$ is central, ${}^\gamma\phi\,\zeta$ is a basic algebraic cocycle. Condition (2): $\mathrm{loc}({}^\gamma\phi\,\zeta)={}^\gamma({}^b\psi)\zeta={}^{\gamma b}(\psi\zeta)={}^{\gamma b}({}^{g^{-1}}\psi)={}^{\gamma b g^{-1}}\psi$ at finite places. Condition (1): it suffices that $\mathrm{loc}\,\zeta$ is trivial in $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(\mathbb A_E))$, since then $[\mathrm{loc}(\phi\zeta)]=[\mathrm{loc}\,\phi]$. Item 3 of `gtilde-exact-sequence` gives $[\mathrm{loc}\,\zeta]=1$ in $H^1({}^\psi G(\mathbb A_E))$. By Lemma 4.1 (p.53: $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))\hookrightarrow H^1(\mathrm{Gal}(\mathbb C/\mathbb R),{}^\psi G(\mathbb C))$ because ${}^\psi G^{\mathrm{ad}}(\mathbb R)$ is compact, hence connected by p.21 citing [PR] Prop. 7.6), this means $\zeta$ is trivial in $H^1({}^\psi G(\mathbb A_E^\infty))$ and in $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))$. At finite places $\mathrm{conj}_b:{}^\psi G\cong{}^\phi G$, so $\zeta$ is trivial in $H^1({}^\phi G(\mathbb A_E^\infty))$. At $\infty$, $\zeta_\infty=z\sigma(z)^{-1}$ with $z\in Z(G)(\mathbb C)$, so $\phi_\infty\zeta_\infty={}^z\phi_\infty$. *Action.* ${}^{\gamma_2}({}^{\gamma_1}\phi\,\zeta_1)\zeta_2={}^{\gamma_2\gamma_1}\phi\,\zeta_2\zeta_1$ and $\gamma_2\gamma_1b(g_2g_1)^{-1,\infty}$ match the product in $G(E)\times\widetilde G$, and $g\in{}^\psi G(\mathbb R)$ has $g^\infty=1$. *Shimura datum.* ${}^\psi G_{\mathbb R}$ has compact adjoint, so by `basic-compactifying-classes`(b) $Y':=Y(C)_{{}^\psi G_{\mathbb R}}$ is its unique basic class in $C$. The real place of $\phi$ lies in $\widehat{\boldsymbol\lambda}_{{}^\psi G}(Y'^{-1})[\psi]$, so ${}^\phi G_{\mathbb R}$ is the twist of ${}^\psi G_{\mathbb R}$ by $\widehat\lambda(\mu^{-1})$ for some $\mu\in Y'$, i.e. its real structure is $\mathrm{Ad}\,\mu(-1)\circ c'$, where $c'$ is the real structure of ${}^\psi G$. The canonical class (p.23-24) is the class of $\mu$. It is compactifying: $\mathrm{conj}_{\mu(-1)}$ composed with the new real structure is $\mathrm{Ad}\,\mu(1)\circ c'=c'$, whose adjoint fixed points form the compact group ${}^\psi G^{\mathrm{ad}}(\mathbb R)$. It is minuscule because $C$ is. *Bijection with classes.* The map is well defined: ${}^\gamma\phi$ has the class of $\phi$, and ${}^\psi G(\mathbb A^\infty)$ only moves $b$. It is surjective: if $\mathrm{loc}[\phi]=\widehat{\boldsymbol\lambda}(Y(C)^{-1})[\psi]$, then at finite places $\mathrm{loc}\,\phi$ and $\psi$ are cohomologous, so some $b$ satisfies (2). It is injective: if $[\phi']=[\phi]$, write $\phi'={}^\gamma\phi$. Then $b'$ and $\gamma b$ both satisfy (2) for $\phi'$, so $h:=b'^{-1}\gamma b$ fixes $\mathrm{res}^\infty\psi$, i.e. $h\in{}^\psi G(\mathbb A^\infty)$, and $(\gamma,h)(\phi,b)=(\phi',b')$.

*(1)* (p.55.) We have $\bar\kappa(\psi)=\lambda(C)$ and $\kappa(\widehat{\boldsymbol\lambda}(Y(C)^{-1}))=\lambda(C)^{-1}$ (p.24), so $\bar\kappa(\widehat{\boldsymbol\lambda}(Y(C)^{-1})[\psi])=0$. By Kottwitz [K2] Prop. 15.1 (loc maps onto $\ker\bar\kappa$; imported) and acceptability condition (3) (p.50), there is a $\phi$ with that localization. Surjectivity in (0) then gives a label. For the count, the fibre of $\mathrm{loc}$ through $[\phi]$ corresponds under the twisting bijection $[x\phi]\leftrightarrow[x]$ to $\ker(H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(E))\to H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(\mathbb A_E)))$. The differences $x=\phi'\phi^{-1}$ are trivial on the kernel of the gerb, because $\boldsymbol\nu$ is fixed by the local class, so they are inflated from Galois cocycles; inflation is injective on $H^1$ (globally and locally), so the fibre is $\ker^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(E))$. Then $\ker^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(E))=\ker^1(\mathbb Q,{}^\phi G)$ because $E$ is acceptable (inflation is a bijection, p.56). This set is finite (p.13, citing [PR] Thms 6.6, 6.19, 6.22, and [BS] Thm 7.1).

*(3) and Lemma 2.1* (p.13, for the group ${}^\phi G$; its hypothesis that every component of ${}^\phi G^{\mathrm{ad}}(\mathbb R)$ meets ${}^\phi G^{\mathrm{ad}}(\mathbb Q)_E$ is acceptability condition (4), p.50). Lemma 2.1 has $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\phi G(\mathbb A_E^\infty))$ in the source kernel where (3) has ${}^\phi G(\mathbb A_E)$; the two kernels agree because a class trivial in $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))$ is trivial in $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),{}^\phi G(\mathbb C))$. Let $x\in\ker^1$. By the Hasse principle for adjoint groups, $x$ lifts to a central class $\boldsymbol\zeta$ that is locally trivial in ${}^\phi G$. The image of $\boldsymbol\zeta$ in $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))$ lies in $\ker(H^1(Z)\to H^1({}^\phi G_{\mathbb R}))={}^\phi G^{\mathrm{ad}}(\mathbb R)/\mathrm{im}\,{}^\phi G(\mathbb R)$. Choose $\gamma\in{}^\phi G^{\mathrm{ad}}(\mathbb Q)_E$ in the corresponding component, and let $o(\gamma)=[\sigma\mapsto\tilde\gamma\,{}^\sigma\tilde\gamma^{-1}]$ be its lifting obstruction. Then $o(\gamma)$ maps to $0$ in $H^1({}^\phi G(E))$, so $\boldsymbol\zeta\,o(\gamma)^{-1}$ still maps to $x$ and is trivial in $H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))$.

*(2) Transitivity* (p.55). Let $(\phi_1,b_1),(\phi_2,b_2)\in\mathrm{Label}$. Then $x=[\phi_2\phi_1^{-1}]\in\ker^1(\mathrm{Gal}(E/\mathbb Q),{}^{\phi_1}G(E))$, because both localize to the same class at every place. By (3), $x$ is the image of a central $\zeta$ that is trivial in $H^1({}^{\phi_1}G(\mathbb A_E^\infty))\oplus H^1(\mathrm{Gal}(\mathbb C/\mathbb R),Z(G)(\mathbb C))$. By the twisting bijection, $[\phi_2]=[\zeta\phi_1]$, so $\phi_2={}^\gamma(\zeta\phi_1)$ for some $\gamma\in G(E)$; since $\zeta$ is central, ${}^\gamma(\zeta\phi_1)(\sigma)=\gamma\zeta(\sigma)\phi_1(\sigma)\sigma(\gamma)^{-1}=({}^\gamma\phi_1\,\zeta)(\sigma)$, i.e. $\phi_2={}^\gamma\phi_1\,\zeta$. At finite places $\mathrm{conj}_{b_1}^{-1}:{}^{\phi_1}G(\mathbb A_E^\infty)\to{}^\psi G(\mathbb A_E^\infty)$ intertwines the twisted Galois actions and fixes central elements, so it carries a trivialisation $\zeta=y^{-1}(\sigma*_{\phi_1}y)$ to $\zeta=y'^{-1}(\sigma*_\psi y')$ with $y'=b_1^{-1}yb_1$. At $\infty$, a coboundary $z\sigma(z)^{-1}$ with $z\in Z(G)(\mathbb C)$ is also a coboundary for the $\psi$-twisted action (this is the easy direction; Lemma 4.1 is not needed here). Since $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))$ is the product of its finite-adelic and archimedean parts, $\mathrm{loc}\,\zeta$ is trivial in $H^1(\mathrm{Gal}(E/\mathbb Q),{}^\psi G(\mathbb A_E))$. By item 3 of `gtilde-exact-sequence` there is $g$ with $(\zeta,g)\in\widetilde G(\mathbb A)$. Then $(\gamma,(\zeta,g))(\phi_1,b_1)=(\phi_2,b')$ is a label, and by the injectivity argument in (0) it is moved to $(\phi_2,b_2)$ by some $(1,h)$ with $h\in{}^\psi G(\mathbb A^\infty)\subset\widetilde G$.

*(5)* $(\gamma,h)$ fixes $(\phi,b)$ iff ${}^\gamma\phi=\phi$ and $\gamma bh^{-1}=b$. The first condition says $\gamma$ is fixed by the $\phi$-twisted action, i.e. $\gamma\in{}^\phi G(\mathbb Q)$. The second says $h=b^{-1}\gamma b$, which lies in ${}^\psi G(\mathbb A^\infty)$ because $\mathrm{conj}_b^{-1}:{}^\phi G(\mathbb A^\infty)\to{}^\psi G(\mathbb A^\infty)$.

*(F)* (p.55-56.) Basicness: $\boldsymbol\nu_{f\circ\phi_1}=(f\circ\boldsymbol\nu_{\psi_1})(f\circ\boldsymbol\nu_{Y(C_1)})^{-1}=\boldsymbol\nu_{\psi_2}\boldsymbol\nu_\varphi^{-1}\boldsymbol\nu_{Y(C_2)}^{-1}$ is central. Finite places: using $f\circ\psi_1=({}^{g^{-1}}\psi_2)\,\mathrm{loc}\,\varphi^{-1}$ (`rsd-category-composition`) and $({}^xc)\varphi={}^x(c\varphi)$ for twisted products, $\mathrm{loc}((f\circ\phi_1)\varphi)={}^{f(b_1)}((f\circ\psi_1)\varphi)={}^{f(b_1)g^{-1}}\psi_2$. At $\infty$, $f$ carries $Y(C_1)_{{}^{\phi_1}G_1}$ to $Y(C_2)_{{}^{(f\circ\phi_1)\varphi}G_2}$ (p.56). Equivariance: $f({}^\gamma\phi_1)={}^{f(\gamma)}(f\circ\phi_1)$ and $f(\gamma b_1h^{-1})g^{-1}=f(\gamma)\,(f(b_1)g^{-1})\,(gf(h)g^{-1})^{-1}$.

## Notes

Revision after the FAIL referee report. The earlier version had three faults. It stated the Label condition as an all-place cocycle identity with $b\in G(\mathbb A_E)$; it now follows p.53, with a class condition (1) twisted at $\infty$ and a cocycle identity (2) at finite places only. It asserted existence of labels as an "iff"; the paper states $\mathrm{Label}\ne\emptyset$ unconditionally for RSD objects. It claimed equivariance for $\widetilde G$; this is now restricted to $G(E)\times{}^\psi G(\mathbb A^\infty)$. The dependency on `conjugation-data-groupoid` was replaced by a direct stabilizer computation. Lemma 4.2(4) (stabilizer in $G(E)\times\widetilde G$, via $i_{(\phi,b)}$) is not covered by this card.
Imprecision (p.54): the paper lets $G(E)\times\widetilde G_{E,\psi}(\mathbb A^\infty)$ act on Label itself. But the elements $(1,(1,z))$, $z\in Z(G)(\mathbb Q)$, which are trivial in $\widetilde G(\mathbb A^\infty)$, send $(\phi,b)\mapsto(\phi,bz^{-1})\ne(\phi,b)$. So the action on Label is that of $G(E)\times\widetilde G(\mathbb A)$, which factors through ${}^\psi G(\mathbb R)$. Only on $\mathrm{Label}/\!\sim$ does it descend to $\widetilde G(\mathbb A^\infty)$, since $(\phi,bz^{-1})$ is the translate of $(\phi,b)$ by $(1,z)\in G(E)\times{}^\psi G(\mathbb A^\infty)$. Transitivity and (5) are unaffected; Lemma 4.2(4) and Thm 4.3(4) should be read at this level. See route `imprecision-p54-label-action`. Note also that the paper's proof of Lemma 4.2 (p.55) treats the count in (1) as immediate from the bijection $\mathrm{Label}/\!\sim\ \leftrightarrow$ classes (p.54); the twisting argument above fills this in.
Checks. `label_ker1` is a Grunwald-Wang-type toy with $\ker^1=\mathbb Z/2$, so $\mathrm{Label}/\!\sim$ has two classes. In it $G(E)\times\widetilde G$ is transitive, $G(E)\times{}^\psi G(\mathbb A)$ is not, the $\zeta$ relating the two classes is nontrivial in $\ker^1$, and (5) holds. `gtilde_labels` tests the action, transitivity and (5) when $\ker^1$ is trivial. `rsd_composition` tests (F), including functoriality and equivariance for inner $f$. None of the checks models the archimedean condition (1), Lemma 2.1's component argument, or non-abelian $G$ together with nontrivial $\ker^1$.
Notation: p.54 writes $(G,\psi,C)_{(\phi,b)}=({}^\phi G,Y(C)_{{}^\phi G})$.
