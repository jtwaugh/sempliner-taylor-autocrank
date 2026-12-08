+++
title = "The label-(1,1) piece of a rational Shimura variety is Deligne's canonical model"
lifecycle = "active"
deps = [
    "density-finite-orbit-points",
    "thm35-torus-and-independence",
    "galois-action-on-rsd",
    "rational-shimura-varieties",
    "label-transitivity",
    "phi-gytau-class",
    "lambda-hat-real-cocycle",
    "basic-compactifying-classes",
    "thm35-conjugation-isomorphisms",
]
conventions = [
    "rational_sh",
    "phi_gytau",
]
sources = [
    "shim2#corollary-4-4-density-of-points-with-finite",
    "shim2#theorem-4-3-rational-shimura-varieties",
    "shim2#introduction-rational-shimura-varieties-are",
    "shim2#section-2-4-canonical-classes-y-c-on-twists-and",
    "shim2#section-2-5-the-classes-phi-g-y-tau-and",
    "shim2#section-4-2-labels-the-action-on-labels-and",
    "shim2#theorem-3-5-reformulation-of-milne-s-theorem",
]

[[checks]]
id = "real_place_label"
kind = "falsification"
path = "checks/canonical_label_real_place.py"
runner = "py"
fresh_checker = false
description = "Archimedean half of (a),(c): for psi_inf = lambda-hat_G(mu), mu in Y, on GL2, GSp4, U(2,1) (mu=diag(z,z,1)) and H^x: the twist H has compact adjoint, mu^{-1} is basic for H with cH mu = c mu, the twisted product lambda-hat_H(mu^{-1}) lambda-hat_G(mu) is the trivial cocycle (so lambda-hat_G(Y - [Y]_G) = 1), and twisting back recovers sigma with mu compactifying (Y(C)_G = Y). Negative control: diag(z,1,1) on U(2,1) gives non-compact H^ad. Not tested: kappa half, adelic assembly, Thm 4.3, canonicity."

[[checks]]
id = "kappa_cubic"
kind = "falsification"
path = "checks/kappa_phi_cubic_example.py"
runner = "sage"
fresh_checker = false
description = "Kappa half of (c) on the intro's cubic quaternionic example: kappa(phi_{G,Y,tau}) = 0 exactly for tau fixing the reflex field (test REF), plus independence of rho and cocycle compatibility. Shared with phi-gytau-class."
+++

## Statement

(Intro p.6-7; §2.4-2.5 pp.22-25; §4.2-4.5 pp.53-68.) Let $(G,Y)$ be a Deligne Shimura datum, i.e. $Y$ is a compactifying $G(\mathbb R)$-class of minuscule cocharacters. Let $C=[Y]_G$ be its $G(\mathbb C)$-class and $E(G,Y)=E(C)\subset\mathbb C$ the field of definition of $C$ (the reflex field). Let $E/\mathbb Q$ be finite Galois and acceptable, $\mathfrak a^+\in\mathcal H(E/\mathbb Q)^+$, and fix $\mu\in Y$. Let $\psi\in Z^1_{\mathrm{alg}}(\mathcal E^{\mathrm{loc}}(E/\mathbb Q)_{\mathfrak a},G(\mathbb A_E))_{\mathrm{basic}}$ satisfy $\mathrm{res}^\infty\psi=1$ and $\mathrm{res}_{\mathbb C/\mathbb R}\psi=\widehat\lambda_G(\mu)=(\mu\,{}^c\mu,\mu(-1))$. Let $U\subset G(\mathbb A^\infty)$ be a sufficiently small open compact subgroup. Then:

(a) $(G,\psi,C,U)$ is an object of $\mathrm{RSD}(E,\mathfrak a;E(C))$ with ${}^\psi G(\mathbb A^\infty)=G(\mathbb A^\infty)$. Moreover $(1,1)\in\mathrm{Label}_{\mathfrak a}(G,\psi,C)$ and $(G,\psi,C)_{(1,1)}=(G,Y)$, i.e. $Y(C)_G=Y$.

(b) $\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}$ is the finite disjoint union, over $\mathrm{Label}/\!\sim$ (of cardinality $\#\ker^1(\mathbb Q,G)$), of the open and closed pieces $\mathrm{Sh}(G,\psi,C,U)_{(\phi,b)}=\mathrm{Sh}({}^\phi G,Y(C)_{{}^\phi G})_{bUb^{-1}}$. The $(1,1)$ piece is $\mathrm{Sh}(G,Y)_U$. In general $\mathrm{Sh}(G,\psi,C,U)$ is therefore *not* itself the canonical model of $\mathrm{Sh}(G,Y)_U$; only this piece is.

(c) For $\tau\in\mathrm{Aut}(\mathbb C/E(C))$, the class $\boldsymbol\phi_{G,Y,\tau}$ is trivial, $(\tau,1,1)\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$, and the isomorphism $\Phi(\tau):\tau\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}\to\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}$ of Thm 4.3 maps $\tau(\mathrm{Sh}_{(1,1)})$ onto $\mathrm{Sh}_{(1,1)}$, where it equals $\Phi_{E,\mathfrak a^+}(\tau,1,1)$ of Thm 3.5.

(d) Hence $\mathrm{Sh}_{(1,1)}$ descends to an open and closed subscheme $\mathrm{Sh}_{E(C)}(G,\psi,C,U)_{(1,1)}$ of $\mathrm{Sh}_{E(C)}(G,\psi,C,U)$, with descent datum $\{\Phi_{E,\mathfrak a^+}(\tau,1,1)\}_{\tau\in\mathrm{Aut}(\mathbb C/E(C))}$. As $U$ varies, with the Hecke action of $G(\mathbb A^\infty)$, this is Deligne's canonical model of $\mathrm{Sh}(G,Y)$ over $E(G,Y)$.

## Proof

*(a) RSD conditions* (p.7, p.50-51). $\psi$ is basic: it is trivial at finite places, and at $\infty$ its $\boldsymbol\nu$ is $\mu\,{}^c\mu$, which is central because compactifying classes are basic. The twist $H$ of $G_{\mathbb R}$ by $\widehat\lambda_G(\mu)$ has real structure $c_H=\mathrm{conj}_{\mu(-1)}\circ c$, so $H^{\mathrm{ad}}(\mathbb R)=G^{\mathrm{ad}}(\mathbb C)^{\mathrm{conj}_{\mu(-1)}\circ c=1}$ is compact by the definition of compactifying (p.22). $C$ is minuscule and defined over $E(C)$. $\bar\kappa_G(\psi)$ is the image of the sum of the local invariants, and only $\infty$ contributes: $\kappa_{\mathbb R}(\widehat\lambda_G(\mu))=\lambda_G(\mu)=\lambda(C)$ (`lambda-hat-real-cocycle`). $E$ is acceptable by hypothesis. Since $\mathrm{res}^\infty\psi=1$, ${}^\psi G(\mathbb A^\infty)=G(\mathbb A^\infty)\supset U$.

*Key real computation.* Because $\mu\,{}^c\mu$ is central, ${}^c\mu(z)\in\mu(z)^{-1}Z(G)(\mathbb C)$ commutes with every $\mu(w)$. Hence ${}^{c_H}\mu(z)=\mu(-1)\,{}^c\mu(z)\,\mu(-1)^{-1}={}^c\mu(z)$. In particular $\mu$ and $\mu^{-1}$ are basic for $H$. By `basic-compactifying-classes` (a), $\mu^{-1}$ factors through a maximal $\mathbb R$-torus of $H$. By Lemma 2.2 (`basic-compactifying-classes` (b), $H^{\mathrm{ad}}(\mathbb R)$ compact), $Y(C)^{-1}_H=H(\mathbb R)\cdot\mu^{-1}$. Now
$$\widehat\lambda_H(\mu^{-1})=\big(\mu^{-1}\,{}^{c_H}\mu^{-1},\ \mu(-1)^{-1}\big)=\big((\mu\,{}^c\mu)^{-1},\ \mu(-1)^{-1}\big),$$
and its twisted product with $\mathrm{res}_{\mathbb C/\mathbb R}\psi=(\mu\,{}^c\mu,\mu(-1))$ is the trivial cocycle $(1,1)$. Hence (p.24) $\widehat{\boldsymbol\lambda}_G(Y-C)=\widehat{\boldsymbol\lambda}_H(Y(C)^{-1}_H)\,\widehat{\boldsymbol\lambda}_G(Y)$ is trivial. Twisting $H$ by $\widehat\lambda_H(\mu^{-1})$ gives the real structure $\mathrm{conj}_{\mu(-1)^{-1}}\circ c_H=c$, i.e. $G_{\mathbb R}$ itself. By p.24, the canonical class on this twist is $(Y(C)^{-1}_H)^{-1}$ transported, namely $G(\mathbb R)\cdot\mu=Y$.

*Label $(1,1)$* (p.53). Condition (2): $\mathrm{res}^\infty\mathrm{loc}\,1=1={}^1\mathrm{res}^\infty\psi$. Condition (1): $\mathrm{loc}[1]$ is trivial. It equals $\widehat{\boldsymbol\lambda}_H(Y(C)^{-1}_H)[\psi]$ because that class is trivial at finite places (where $\psi$ is trivial) and at $\infty$ by the key computation. The canonical class of the label is $Y(C)_{{}^1G}=Y$, as computed. So $(G,\psi,C)_{(1,1)}=(G,Y)$.

*(b)* This is the definition on p.60: $\mathrm{Sh}(G,\psi,C,U)_{\mathbb C}=\coprod_{[(\phi,b)]\in\mathrm{Label}/\sim}\mathrm{Sh}(G,\psi,C,U)_{(\phi,b)}$, a finite union. By Lemma 4.2(1) (`label-transitivity`, used with $\phi=1$) the number of pieces is $\#\ker^1(\mathbb Q,G)$, which can exceed $1$.

*(c) Triviality of $\boldsymbol\phi_{G,Y,\tau}$* (p.25). $\boldsymbol\phi_{G,Y,\tau}$ is the unique class satisfying two conditions (`phi-gytau-class`). We check that the trivial class satisfies both.
- $\kappa$-condition. Write $\tau\circ\rho=\rho\circ\sigma$ with $\sigma\in\mathrm{Gal}(E/\mathbb Q)$, and let $x={}^{\rho^{-1}}\lambda_G(Y)\in\Lambda_G(E)$. Then $\rho(\sigma x)=\tau(\rho x)=\lambda_G(\tau Y)=\lambda_G(\tau C)=\lambda_G(C)=\rho(x)$, so $\sigma x=x$. In $(\Lambda_G(E)\otimes\mathbb Z[V_{E,\infty}])_{\mathrm{Gal}(E/\mathbb Q)}$, diagonal invariance gives $x\otimes v(\rho\sigma)\equiv\sigma^{\pm1}x\otimes v(\rho)=x\otimes v(\rho)$, the sign depending on the convention for the action on places. So $\kappa={}^{\rho^{-1}}\lambda_G(Y)\otimes(v(\rho)-v(\tau\rho))=0=\kappa(1)$. (Tested in the cubic example by `kappa_cubic`, test REF.)
- Real condition. ${}^\tau[Y]_G=\tau C=C$, so the required class $\widehat{\boldsymbol\lambda}_G(Y-{}^\tau[Y]_G)=\widehat{\boldsymbol\lambda}_G(Y-C)$ is trivial by the key computation. (Tested by `real_place_label`.)

By uniqueness, $\boldsymbol\phi_{G,Y,\tau}=[1]$. Since $\mathrm{res}^\infty\mathrm{loc}\,1={}^11$, we get $(\tau,1,1)\in\mathrm{Conj}_{E,\mathfrak a}(G,Y)$, with ${}^{\tau,1}Y=Y(\tau C)_{{}^1G}=Y(C)_G=Y$.

*Stability of the $(1,1)$ piece* (p.61). On the piece of a label $(\phi_1,b_1)$, $\Phi(\tau)$ is defined as $\Phi_{E,\mathfrak a^+}(\tau,\phi,b):\tau\mathrm{Sh}_{(\phi_1,b_1)}\to\mathrm{Sh}(G,\psi,\tau C,U)_{(\phi\phi_1,bb_1)}$ for any $(\tau,\phi,b)\in\mathrm{Conj}({}^{\phi_1}G,Y(C)_{{}^{\phi_1}G})$, and p.61 shows this is independent of the choice. For $(\phi_1,b_1)=(1,1)$ we may take $(\tau,1,1)$. So $\Phi(\tau)$ maps $\tau\mathrm{Sh}_{(1,1)}=\tau\mathrm{Sh}(G,Y)_U$ to $\mathrm{Sh}(G,\psi,C,U)_{(1,1)}=\mathrm{Sh}(G,Y)_U$, and equals $\Phi_{E,\mathfrak a^+}(\tau,1,1)$ there. Thm 3.5 applies because $U$ is sufficiently small.

*(d) Descent.* By Thm 4.3(I),(II) for $L=E(C)$ (`rational-shimura-varieties`), there are $X=\mathrm{Sh}_{E(C)}(G,\psi,C,U)$ and $\Phi(\iota):\iota X\xrightarrow{\sim}\mathrm{Sh}_{\mathbb C}(G,\psi,C,U)$ for $\iota:E(C)\subset\mathbb C$. For $\tau\in\mathrm{Aut}(\mathbb C/E(C))$, Thm 4.3(7) gives $\Phi(\tau)\circ\tau\Phi(\iota)=\Phi(\tau\iota)=\Phi(\iota)$. So under $\Phi(\iota)$ the tautological descent datum of $\iota X$ is $\{\Phi(\tau)\}$. Effectivity is supplied in §4.5 (p.67). The automorphism group of $\mathrm{Sh}_{\mathbb C}(G,\psi,C,U)$ is finite (Thm 4.3(2)), and points with finite orbit under $\{\Phi(\tau)\circ\tau:\tau\in\mathrm{Aut}(\mathbb C/E(C))\}\subset\{\Phi(\tau)\circ\tau:\tau\in\mathrm{Stab}_{\mathrm{Aut}(\mathbb C)}(C)\}$ are Zariski dense (`density-finite-orbit-points`, case $L=\mathbb C$). So [Mi2] Cor. 1.2 applies; it is imported. In characteristic $0$, a union of connected components of $X_{\mathbb C}$ that is stable under the descent datum is the base change of a unique open and closed subscheme of $X$. By (c) this applies to the $(1,1)$ piece, and the descended descent datum is $\{\Phi_{E,\mathfrak a^+}(\tau,1,1)\}$.

*Canonical model.* (i) Hecke action. For $g\in G(\mathbb A^\infty)={}^\psi G(\mathbb A^\infty)$, $\mathrm{Sh}(1,g,1)$ is defined over $E(C)$. On pieces it maps $(\phi_1,b_1)\mapsto(\phi_1,b_1g^{-1})\sim(\phi_1,b_1)$, and on the $(1,1)$ piece it is $\mathrm{Sh}(g,1)$ (p.61). So the descended pieces form a $G(\mathbb A^\infty)$-equivariant model over $E(G,Y)$ of the tower $\{\mathrm{Sh}(G,Y)_U\}$. (ii) Reciprocity at special points. Let $i:T\hookrightarrow G$ be a $\mathbb Q$-torus with $\mu_T\in Y$ factoring through $T$, and let $\tau\in\mathrm{Aut}(\mathbb C/E(T,\mu_T))\subset\mathrm{Aut}(\mathbb C/E(G,Y))$. The argument of (c) for the torus datum $(T,\{\mu_T\})$, where $\tau\mu_T=\mu_T$, gives $(\tau,1,1)\in\mathrm{Conj}(T,\{\mu_T\})$. Thm 3.5(2) with $f=i$ gives $\mathrm{Sh}(1,i)\circ\Phi_T(\tau,1,1)=\Phi_G(\tau,1,1)\circ\tau\mathrm{Sh}(1,i)$. By Thm 3.5(5) (`thm35-torus-and-independence` (5)), $\Phi_T(\tau,1,1)$ is Shimura-Taniyama reciprocity for $\tau$ fixing $E(T,\mu_T)$. So the special points of the descended model are defined over $E(T,\mu_T)^{\mathrm{ab}}$, and $\mathrm{Aut}(\mathbb C/E(T,\mu_T))$ acts on them by the reciprocity law. (iii) Deligne's uniqueness of canonical models (imported, [De]; Milne) identifies the model. Existence is not needed, since the model has been constructed. $\square$

## Notes

Revision after the FAIL referee report. The earlier statement asserted that $\mathrm{Sh}(G,\psi,C,U)$ over $E(C)$ *is* the canonical model. By p.7 a rational Shimura variety is a finite union of copies of the canonical model, and only the label-$(1,1)$ piece $\mathrm{Sh}(G,\psi,C,U)_{(1,1)}\cong\mathrm{Sh}(G,Y(C)_G)_U$ is canonical. The earlier proof checked only the $\kappa$-half of the triviality of $\boldsymbol\phi_{G,Y,\tau}$. It also omitted the real condition, the identity $Y(C)_G=Y$, and the stability of the $(1,1)$ piece, and it cited the wrong pages (§4.5 is pp.67-68, not pp.58-60). All of these are now in the proof. Effectivity is placed here and in §4.5 (via Cor 4.4 for $L=\mathbb C$), not in `density-finite-orbit-points`.
p.7 says all pieces are "isomorphic copies" of one canonical model. For $\phi\in\ker^1(\mathbb Q,G)$ the twist ${}^\phi G$ is isomorphic to $G$ over $\mathbb Q$, since its image in $H^1(\mathbb Q,G^{\mathrm{ad}})$ is locally trivial and hence trivial. The levels $bUb^{-1}$ do differ, though, so only the tower-level statement is literally an isomorphism. This card claims canonicity only for the $(1,1)$ piece.
Imported: Milne's descent criterion [Mi2] Cor. 1.2; Deligne's uniqueness of canonical models; the normalisation of the reciprocity law in `thm35-torus-and-independence` (5); the existence of $\psi$ with the prescribed local components (assembly of the adelic gerb cocycle). Route `gap-intro-descent` records that the intro (p.6) omits effectivity.
Excerpts for p.7 and p.24 were added (`shim2#introduction-rational-shimura-varieties-are`, `shim2#section-2-4-canonical-classes-y-c-on-twists-and`), transcribed from the rendered pages. They are still in draft status.
