+++
title = "PEL moduli spaces are rational Shimura varieties"
lifecycle = "active"
deps = [
    "rational-shimura-varieties",
    "density-finite-orbit-points",
    "lambda-hat-real-cocycle",
]
conventions = [
    "rsd",
    "acceptable",
    "lambda_hat",
]
sources = [
    "shim2#section-5-setup-and-theorem-5-1-pel-moduli-as",
    "shim2#corollary-5-4-biholomorphic-bijection-with-pel",
]

[[checks]]
id = "pel_sign"
kind = "sanity"
path = "checks/pel_sign_consistency.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

(Thm 5.1, Cor 5.4.) Let $(B,*,V,\langle,\rangle,h)$ be PEL data, $G$ the similitude group (acceptable for $G$ in the sense of p.78), $\mu_h$ the cocharacter acting by $z$ on $V_1$, and $\psi\in Z^1(\mathcal E^{\mathrm{loc}},G(\mathbb A_E))$ with $\psi$ trivial at finite places and $\mathrm{res}_{\mathbb C/\mathbb R}\psi=\hat\lambda_G(\mu_h)$. Then the PEL moduli problem of level $U$ over $E(C)$ is represented by (a disjoint union of copies of / an open and closed part of) the rational Shimura variety $\mathrm{Sh}(G,\psi,C,U)$, compatibly with Hecke operators and with $\Phi(\tau)$; over $\mathbb C$ there is a biholomorphic bijection with the analytic PEL moduli (Cor 5.4). The paper prints $C=[\mu_h^{-1}]$ in Thm 5.1 and Cor 5.4 but $C=[\mu_h]$ on p.78.

## Proof

(Paper p.78-82.) Over $\mathbb C$ each component of the moduli space is the Deligne uniformization by a label $(\varphi,b)$ (inner forms of $G$ arising from the Hasse principle failure, counted by $\ker^1$); the Galois action on moduli $A\mapsto\tau A$ is matched with $\Phi(\tau)$ via Thm 3.5(5) on CM points and density (Cor 4.4).

## Notes

Sanity check `pel_sign`: for $\mathrm{GSp}_4$, $\Lambda_G=\mathbb Z$ via the similitude, $\lambda(\mu_h)=1$, $\lambda(\mu_h^{-1})=-1$. With $\mathrm{res}\psi=\hat\lambda_G(\mu_h)$ (p.78) we have $\bar\kappa(\psi)=1$, so the RSD condition $\bar\kappa(\psi)=\lambda(C)$ holds for $C=[\mu_h]$ and FAILS for $C=[\mu_h^{-1}]$. So the printed $\mathrm{Sh}(G,\psi,[\mu_h^{-1}],U)$ in Thm 5.1 (p.78) and Cor 5.4 (p.82) is inconsistent with the set-up on p.78 ("$(G,\psi,[\mu]_G,U)\in\mathrm{RSD}$", "$C$ the $G_c$-class of $\mu_h$"). Possible source: the dual convention $h_{H,\mathbb C}=(\mu^{-1},{}^c\mu^{-1})$ on p.81 (moduli of $H_1$ vs $V^\vee$). Unresolved which side to fix.
Other errata: p.78 "acceptable for $E$" should be "for $G$"; p.79 duplicated "$\mathrm{Fil}^1\mathrm{Fil}^1$" and inconsistent $\mathrm{Fil}^0$/$\mathrm{Fil}^1$; p.80 broken reference "lemma 4.2 of [?]".
Update 2026-12-08 (route `pel-sign-mu-h` parked): p.76 defines wt(z)=z on V, so wt = $\mu_h{}^c\mu_h$ and the check's reading $\mathrm{res}\,\psi=\hat\lambda_G(\mu_h)$ is right. Leading fix (A): p.78 should read $\psi|_{E^\times}=\mathrm{wt}^{-1}$ (so $C=[\mu_h^{-1}]$), consistent with the $H^1\cong V^\vee$ moduli of p.80-81 and the $G_c$ formula. See `notes/pel-sign-mu-h-proposal.md`. Not yet visually confirmed.
