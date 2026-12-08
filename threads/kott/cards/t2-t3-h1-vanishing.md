+++
title = "Vanishing of first cohomology for the pro-tori and the local and global kernels"
lifecycle = "active"
deps = []
conventions = [
    "t2",
    "t3",
    "e_loc",
    "e_glob",
]
sources = ["kott5#section-6-2-definition-of-z-e-f-d-and-lemma-6-4"]
checks = []
+++

## Statement
Let $D\supset E\supset F$ be number fields with $D,E$ Galois over $F$, and for each place $v$ of $F$ choose $u(v)|w(v)|v$. Then
1. $H^i(\mathrm{Gal}(D/F),T_{2,E}(D))\cong\prod_v H^i(\mathrm{Gal}(D/F)_{w(v)},D^\times)$ and $H^1(\mathrm{Gal}(D/F),T_{2,E}(D))=0$;
2. the same with $\mathbb A_D^\times$ and with $\mathbb A_D^\times/D^\times$ in place of $D^\times$, and the $H^1$ vanish;
3. $H^1(\mathrm{Gal}(D/F),T_{3,E}(D))=0$;
4. $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=0$, $H^1(\mathrm{Gal}(D/F),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$ and $H^1(\mathrm{Gal}(D/E),\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

## Proof
(Source: kott5 Lemma 6.1 p.49-50, Lemma 6.3 p.51, sequences (6.1)-(6.3) p.50-51; the excerpt registration is pending, see Notes.) Write $G=\mathrm{Gal}(D/F)$ and $G_{w}$, $G_{u}$ for the decomposition groups of $w\in V_E$ and $u\in V_D$ in $G$; for $v\in V_F$, $G_{u(v)}=\mathrm{Gal}(D_{u(v)}/F_v)\subset G_{w(v)}$.

*Shapiro.* $T_{2,E}(R)=\prod_{w\in V_E}R^\times$ with $G$ permuting the factors (for $R=D,\mathbb A_D,\mathbb A_D^\times/D^\times$). Since $E/F$ is Galois, $G$ is transitive on $V_{E,v}$ (places of $E$ over $v$) with stabiliser $G_{w(v)}$, so $T_{2,E}(R)=\prod_{v\in V_F}\mathrm{Ind}_{G_{w(v)}}^{G}R^\times$ and Shapiro gives $H^i(G,T_{2,E}(R))\cong\prod_vH^i(G_{w(v)},R^\times)$, which is (1)-(2) for $i$ arbitrary.

*(1)-(2) $H^1$.* The stabiliser $G_{w(v)}=\mathrm{Gal}(D/F)_{w(v)}$ is $\mathrm{Gal}(D/K_v)$ for the decomposition field $K_v=D^{G_{w(v)}}$. Then $H^1(G_{w(v)},D^\times)=0$ and $H^1(G_{w(v)},\mathbb A_D^\times)=0$ (Hilbert 90, locally and for the restricted product), and $H^1(G_{w(v)},\mathbb A_D^\times/D^\times)=H^1(\mathrm{Gal}(D/K_v),C_D)=0$ by Tate's theorem (Cassels-Fröhlich, Ch. VII): $H^1(\mathrm{Gal}(L/K),C_L)=0$ for every finite Galois $L/K$. This uses $\mathrm{Gal}(D/F)_{w(v)}$; the printed $\mathrm{Gal}(D/E)_{w(v)}$ on p.49 is a typo (Gal(D/E) fixes every $w\in V_E$, so the subgroup as printed would not give Shapiro's lemma).

*(3) Hasse step.* $D$ splits $T_{2,E}$, so on $D$-points the sequence of tori stays exact (the obstruction lies in $H^1(D,\mathbb G_m)=0$), giving the exact sequence $0\to D^\times\xrightarrow{\Delta}T_{2,E}(D)\to T_{3,E}(D)\to0$ (kott5 §2.1 p.3 item (5); $\Delta$ is the diagonal, the kernel of $T_{2,E}\to T_{3,E}$). The long exact sequence reads $H^1(G,T_{2,E}(D))\to H^1(G,T_{3,E}(D))\xrightarrow{\partial}H^2(G,D^\times)\xrightarrow{j}H^2(G,T_{2,E}(D))$. By (1), $H^1(G,T_{2,E}(D))=0$, so by exactness $\ker\partial=\mathrm{im}(H^1(G,T_{2,E}(D))\to H^1(G,T_{3,E}(D)))=0$; equivalently $\mathrm{im}\,\partial=\ker j$. It remains to show $j$ injective. Under the Shapiro iso, the $w(v)$-component of $j(\alpha)$ is $\mathrm{res}_{G_{w(v)}}\alpha$. Restrict further to $G_{u(v)}\subset G_{w(v)}$ and use $D^\times\subset D_{u(v)}^\times$: the $v$-component lies in $H^2(G_{u(v)},D_{u(v)}^\times)=\mathrm{Br}(D_{u(v)}/F_v)\subset\mathrm{Br}(F_v)$ (inflation, injective). Restriction commutes with inflation to $F_v$, so the image of $\alpha$ in $\mathrm{Br}(F_v)$ is the $v$-component. If $j(\alpha)=0$ then $\alpha$'s image in $\mathrm{Br}(F)$ (inflation $H^2(G,D^\times)=\mathrm{Br}(D/F)\hookrightarrow\mathrm{Br}(F)$, injective) vanishes at every completion, hence vanishes by the Hasse-Brauer-Noether principle $\mathrm{Br}(F)\hookrightarrow\prod_v\mathrm{Br}(F_v)$; so $\alpha=0$ and $j$ is injective, $\partial=0$, and $H^1(G,T_{3,E}(D))=0$.

*(4) local kernel.* Let $S$ be a set of places of $F$ and $V_{E,S}=\bigcup_{v\in S}V_{E,v}$. Put $D_w=\prod_{u|w}D_u$, so $D_w^\times=\prod_{u|w}D_u^\times$ (second induction); $G_{w(v)}$ is transitive on $\{u|w(v)\}$ with stabiliser $G_{u(v)}$, so $\prod_{u|w(v)}D_u^\times=\mathrm{Ind}_{G_{u(v)}}^{G_{w(v)}}D_{u(v)}^\times$. Hence $\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}=\prod_{w\in V_{E,S}}D_w^\times=\prod_{v\in S}\mathrm{Ind}_{G_{w(v)}}^{G}\mathrm{Ind}_{G_{u(v)}}^{G_{w(v)}}D_{u(v)}^\times$ and by two Shapiro steps $H^1(G,\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S})=\prod_{v\in S}H^1(G_{u(v)},D_{u(v)}^\times)=0$ (local Hilbert 90 for $D_{u(v)}/F_v$).

*(4) global kernel.* (6.1) is a sequence of $G$-modules $0\to\mathbb A_D^\times\to\mathcal E^{\mathrm{glob}}(E/F)^0_D\to T_{3,E}(D)\to0$. Its long exact sequence with $H^1(G,\mathbb A_D^\times)=0$ (item (2)) and $H^1(G,T_{3,E}(D))=0$ (item (3)) gives $H^1(G,\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

*(4) the $\mathrm{Gal}(D/E)$ case.* Let $H=\mathrm{Gal}(D/E)$. $H$ fixes each $w\in V_E$, so as $H$-modules $T_{2,E}(D)=\prod_{w\in V_E}D^\times$ with componentwise action, and $H^1(H,T_{2,E}(D))=\prod_wH^1(H,D^\times)=0$ by Hilbert 90 for $D/E$. The diagonal $\Delta:D^\times\to T_{2,E}(D)$ is $H$-equivariant and has the $H$-equivariant retraction $\mathrm{pr}_{w_0}$ (projection to any fixed factor), so $H^2(H,D^\times)\to H^2(H,T_{2,E}(D))$ is split injective, and the argument of (3) gives $H^1(H,T_{3,E}(D))=0$ (no Hasse step needed over $E$). Restricting (6.1) to $H$ and using $H^1(H,\mathbb A_D^\times)=0$ (restricted product of local Hilbert 90 for $D_u/E_w$) gives $H^1(H,\mathcal E^{\mathrm{glob}}(E/F)^0_D)=0$.

## Notes
Faithful paraphrase (not independently checked; the inputs are Hilbert 90, Tate's $H^1(\mathbb A^\times/D^\times)=0$ and the Hasse principle for Brauer groups). Load-bearing for: transitivity of the $T_{2,E}(\mathbb A_D)$-action on $\mathcal H(E/F)_D$ (needs $H^1(T_{2,E}(\mathbb A_D))=0$), the stabilizer computation (needs $H^1$ of the local and global kernels), and uniqueness of the extensions up to inner automorphism.
Erratum (notation): p.7 says $T_{2,E}$ (resp. $T_{3,E}$) has *cocharacter* group $\mathbb Z[V_E]$ (resp. $\mathbb Z[V_E]_0$). Everything else (p.2-3 'character group', $\pi_w$ 'the character corresponding to $w$', $T_{2,E}(\mathbb A_D)\cong\prod_{w}\mathbb A_D^\times$, $\mathrm{Hom}(T_{3,E},T)=\mathbb Z[V_E]_0\otimes X_*(T)$, contravariance of $\iota^0,\eta^0$) requires *character* group. Logged as a route entry.
Source typos (kott5, logged per AGENTS rule 10): (i) p.49 says $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times)$ and $H^1(\mathrm{Gal}(D/E)_{w(v)},\mathbb A_D^\times/D^\times)$; the Shapiro stabiliser is $\mathrm{Gal}(D/F)_{w(v)}$, and the vanishing holds for it (decomposition field + Tate, see Proof). (ii) p.50 displays $D^\times_{u(w)}$ in $\prod_v H^2(\mathrm{Gal}(D/F)_{u(v)},D^\times_{u(w)})$; the intended index is $u(v)$, as used in the Proof. (iii) Statement item 4 uses $\mathcal E^{\mathrm{loc}}(E/F)^0_{D,S}$ with $S$ undefined; the Proof reads $S$ as a set of places of $F$, $V_{E,S}=\bigcup_{v\in S}V_{E,v}$ (kott5 p.50). Proposal, not applied: state "$S$ a set of places of $F$" in the Statement (this would change the hashed Statement and needs the lock workflow).
Open (gap g): the verified excerpts for kott5 Lemma 6.1 (pp.49-50) and Lemma 6.3 with (6.1)-(6.3) (pp.50-51) were transcribed visually from `render-page` PNGs but the registration via `autocrank source add-excerpt` was refused by a sandbox safety check on the heredoc; the card's `sources` and `autocrank link` are therefore not yet updated. Register them with the commands in `autocrank source add-excerpt kott5 ... --pages "49-50"` and `--pages "50-51"`, then link.
Route: the Proof's $\mathrm{Gal}(D/E)$ step uses that $H=\mathrm{Gal}(D/E)$ fixes each $w\in V_E$, so the diagonal $D^\times\to T_{2,E}(D)$ is split injective on $H^2$; no Hasse input is needed there.
