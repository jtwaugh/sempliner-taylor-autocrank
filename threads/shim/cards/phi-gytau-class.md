+++
title = "Existence and uniqueness of the twisting class attached to a Shimura datum and an automorphism of C"
lifecycle = "active"
deps = ["lambda-hat-real-cocycle"]
conventions = [
    "phi_gytau",
    "kottwitz_kappa",
    "lambda_hat_diff",
]
sources = [
    "shim2#section-2-5-the-classes-phi-g-y-tau-and",
    "kott5#lemma-7-3-loc-onto-ker-kappabar-with-finite",
    "kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps",
]

[[checks]]
id = "kappa_cubic"
kind = "falsification"
path = "checks/kappa_phi_cubic_example.py"
runner = "sage"
fresh_checker = false
description = ""
+++

## Statement

Let $(G,Y)$ be a Shimura datum (cocharacter form), $E$ a finite Galois extension of $\mathbb Q$ in $\mathbb C$ splitting $G$ and containing the reflex field, $\tau\in\mathrm{Aut}(\mathbb C)$. There is a unique class $\varphi_{G,Y,\tau}\in H^1_{\mathrm{alg}}(\mathcal E_3(E/\mathbb Q),G)$ (Kottwitz's algebraic cohomology of the global Galois gerb) such that (i) $\kappa(\varphi_{G,Y,\tau})=\rho^{-1}\lambda_G(Y)\otimes(w(\rho)-w(\tau\rho))\in(\Lambda_G\otimes\mathbb Z[V_{E,\infty}])_{\mathrm{Gal}(E/\mathbb Q)}$ for any embedding $\rho:E\hookrightarrow\mathbb C$ (independent of $\rho$), and (ii) $\mathrm{res}_{\mathbb C/\mathbb R}\,\mathrm{loc}\,\varphi=\hat\lambda_G(Y-\tau[Y])$, where $\tau[Y]$ is the class $Y(\tau C)$ of Lemma 2.2-type transported via $\tau$ on $C=G(\mathbb C)Y$; and $\mathrm{loc}\,\varphi$ is trivial at all finite places. Its twist ${}_\varphi G$ is a reductive group with ${}_\varphi G_{\mathbb A^\infty}\cong G_{\mathbb A^\infty}$.

## Proof

(Paper p.25-26, §2.5; also intro p.5.) Uniqueness: by Kottwitz's/[ST]'s cartesian square ((9), p.21; imported), an element of $H^1_{\mathrm{alg}}(\mathcal E_3,G)$ is determined by its image $\kappa$ in $(\Lambda_G\otimes\mathbb Z[V])_{\mathrm{Gal}}$ together with its localizations $\mathrm{loc}\in H^1(\mathcal E^{\mathrm{loc}},G(\mathbb A_E))$; (i) fixes $\kappa$ and (ii) plus finite-place triviality fix $\mathrm{loc}$. Existence: the pair (local classes, $\kappa$) must be compatible in $(\Lambda_G\otimes\mathbb Z[V])_{\mathrm{Gal}}\to\Lambda_{G,\mathrm{Gal}(\mathbb C/\mathbb R)}$; at $\infty$ the image of (i) is $\lambda(Y)-\lambda(\tau[Y])=\kappa_{\mathbb R}\hat\lambda_G(Y-\tau[Y])$ by `lambda-hat-real-cocycle`; at finite places it is $0$. The surjectivity statement of [ST] (kott5 Lemma 7.3: loc onto $\ker\bar\kappa$) then gives existence. All of the cohomological input is imported from [ST]/[Ko].

## Notes

Check `kappa_cubic` (Sage) works in the intro's example $G_i=\mathrm{Res}_{F/\mathbb Q}D_i^\times$, $F=\mathbb Q[x]/(x^3-4x+1)$ (verified totally real, Galois group $S_3$), $E$ = closure$\cdot\mathbb Q(i)$, $\mathrm{Gal}=S_3\times C_2$, computing in the honest $\mathbb Z$-coinvariants $(\mathbb Z[\mathrm{Hom}(F,E)]\otimes\mathbb Z[V_\infty])_{\mathrm{Gal}}$: (IND) the class in (i) is independent of all 12 $\rho$; (REF) it vanishes iff $\tau$ fixes $\tau_i(F)=E(G_i,X_i)$, giving exactly 3 values; (COC) $\kappa_Y(\tau_1\tau_2)=\kappa_{\tau_2Y}(\tau_1)+\kappa_Y(\tau_2)$; (INF) its image at $\infty$ equals $\lambda(Y)-\lambda(\tau[Y])$, i.e. (i) and (ii) are compatible. Negative control: replacing $w(\tau\rho)$ by $w(\tau^{-1}\rho)$ breaks COC (nonabelian $S_3$). Also the check confirms that the left action $\sigma\cdot w(\rho)=w(\rho\sigma^{-1})$ on places is the one making (i) well defined; the right action fails IND.
Convention: $\tau_\rho\in\mathrm{Gal}$ defined by $\rho\circ\tau_\rho=\tau\circ\rho$ (p.11).
Imported hypotheses ([ST] = kott5): Kottwitz map $\kappa$, cartesian square (9), loc onto $\ker\bar\kappa$.
