+++
title = "Pushforward of rigidified classes over a larger field and its composition law"
lifecycle = "active"
deps = [
    "rigidified-h-plus-torsor",
    "inflation-comparison-maps",
]
conventions = [
    "hplus",
]
sources = [
    "kott5#section-2-3-rigidification-and-special-elements",
    "kott5#section-8-2-galois-rigidifications-lemma-8-2",
]
checks = []
+++

## Statement
Let $C\supset D\supset E\supset F$ be finite Galois extensions of a number field $F$. (a) (kott5 p.86-87) For $\mathfrak a^+\in\mathcal H(D/F)^+_C$ choose $\mathfrak a_1^+\in\mathcal H(D/F)^+=\mathcal H(D/F)^+_D$ and $t_1\in T_{2,D}(\mathbb A_C)$ with $\mathfrak a^+={}^{t_1}\inf_{C/D}\mathfrak a_1^+$ ([[rigidified-h-plus-torsor]](2)); then
$$\eta_{D/E,*}\mathfrak a^+:={}^{\eta_{D/E}(t_1)}\inf_{C/D}\eta_{D/E,*}\mathfrak a^+_1\in\mathcal H(E/F)^+_C$$
does not depend on the choices. (b) (Lemma 8.6) For $B\supset C$ finite Galois: $\eta_{D/E,*}{}^t\mathfrak a^+={}^{\eta_{D/E}(t)}\eta_{D/E,*}\mathfrak a^+$ ($\mathfrak a^+\in\mathcal H(D/F)^+_C$, $t\in T_{2,D}(\mathbb A_C)$); $\eta_{D/E,*}\eta_{C/D,*}\mathfrak a^+=\eta_{C/E,*}\mathfrak a^+$ ($\mathfrak a^+\in\mathcal H(C/F)^+_B$); $\eta_{D/E,*}\inf_{B/C}\mathfrak a^+=\inf_{B/C}\eta_{D/E,*}\mathfrak a^+$ ($\mathfrak a^+\in\mathcal H(D/F)^+_C$). (c) (Cor. 8.7) If $\mathfrak a^+_C\in\mathcal H(C/F)^+$, $\mathfrak a^+_D\in\mathcal H(D/F)^+$, $\mathfrak a^+_E\in\mathcal H(E/F)^+$ satisfy $\eta_{C/D,*}\mathfrak a^+_C={}^{t'}\inf_{C/D}\mathfrak a^+_D$ and $\eta_{D/E,*}\mathfrak a^+_D={}^t\inf_{D/E}\mathfrak a^+_E$ with $t'\in T_{2,D}(\mathbb A_C)$, $t\in T_{2,E}(\mathbb A_D)$, then $\eta_{C/E,*}\mathfrak a^+_C={}^{t\,\eta_{D/E}(t')}\inf_{C/E}\mathfrak a^+_E$.

## Proof
(kott5 p.86-87.) (a) If also $\mathfrak a^+={}^{t_2}\inf_{C/D}\mathfrak a_2^+$, write $\mathfrak a_2^+={}^s\mathfrak a_1^+$ ($s\in T_{2,D}(\mathbb A_D)$). Then $u=t_2st_1^{-1}$ fixes $\mathfrak a^+$, and using the $D$-level equivariance of $\eta_{D/E,*}$ and of $\inf_{C/D}$ ([[rigidified-h-plus-torsor]](4)) one gets ${}^{\eta_{D/E}(t_2)}\inf_{C/D}\eta_{D/E,*}\mathfrak a_2^+={}^{\eta_{D/E}(u)}\big({}^{\eta_{D/E}(t_1)}\inf_{C/D}\eta_{D/E,*}\mathfrak a_1^+\big)$. It remains to show $\eta_{D/E}(\mathrm{Stab}(\mathfrak a^+))\subset\mathrm{Stab}$ of elements of $\mathcal H(E/F)^+_C$. By [[rigidified-h-plus-torsor]](3) (with $(D,C)$ in place of $(E,D)$, resp. $(E,C)$), the two stabilizers are $\mathcal E^{\mathrm{loc}}(\cdot/F)^0_C\mathcal E^{\mathrm{glob}}(\cdot/F)^0_C\{c\}$; $\eta_{D/E}$ maps $\mathcal E^{\mathrm{loc}}(D/F)^0_C\to\mathcal E^{\mathrm{loc}}(E/F)^0_C$ and $\mathcal E^{\mathrm{glob}}(D/F)^0_C\to\mathcal E^{\mathrm{glob}}(E/F)^0_C$ (kott5 §2.1 p.8), and for the $c$-factor kott5 argues via $N_{D/E}\Delta_D=\Delta_E$. (b) formal from (a) and the $D$-level facts. (c) formal from (b).

## Notes
Split off from [[rigidified-h-plus-torsor]] on 2026-12-08 after a blind-referee GAP: part (a) well-definedness needs that $\eta_{D/E}$ carries the $c$-factor condition of the $(D,C)$-stabilizer ($\bar c_u\in C_u^\times X_{D,C}$) into the $(E,C)$-condition ($\bar c'_w\in C_w^\times X_{E,C}$). kott5 p.87 checks only $({}^\tau-1)N_{D/E}f_{u(w)}\in N_{D/E}\Delta_D=\Delta_E$ for $\tau\in\mathrm{Gal}(C/D)$, whereas the condition requires all $\sigma\in\mathrm{Gal}(C/F)$, and the $C_u^\times$-factor (non-invariant decompositions $c_u=d_ux_u$) is not handled.
Partial progress: if $c\in T_{2,D}(\mathbb A_F)$ then $c_u\in(\mathbb A_C^\times)^{\mathrm{Gal}(C/D)}=\mathbb A_D^\times$, $\eta_{D/E}(c)_w=\prod_{u|w}c_u^{[D_u:E_w]}=N_{D/E}(c_{u_0})$, and for $\sigma\in\mathrm{Gal}(C/F)$, ${}^\sigma N_{D/E}(x)=N_{D/E}({}^\sigma x)$ (as $\mathrm{Gal}(D/E)\lhd\mathrm{Gal}(D/F)$), so $N_{D/E}$ maps $\{x\in\mathbb A_D^\times/D^\times:{}^\sigma x/x\in\Delta_D\}$ into $X_{E,C}$ using only $N_{D/E}\Delta_D\subset\Delta_E$ (continuity + $N(D_\infty^\times)^0\subset(E_\infty^\times)^0$). The missing step is to choose the decomposition $c_{u_0}=d\,x$ with $x\in\mathbb A_D^\times/D^\times$; this needs control of $C_u^\times\cap\Delta_D$, which is nontrivial at archimedean $u$ (e.g. $\mathbb R_{>0}$, all of $\mathbb C^\times$). Also kott5 p.85 asserts $D_w^\times\cap\Delta_D$ trivial, false at archimedean places for the same reason.
Not used by b-element-* or taniyama cards (they need only the $D$-level maps of [[rigidified-h-plus-torsor]](4)).
