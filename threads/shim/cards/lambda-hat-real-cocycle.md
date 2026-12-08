+++
title = "The real cocycle attached to a basic cocharacter and its Kottwitz invariant"
lifecycle = "active"
deps = ["basic-compactifying-classes"]
conventions = [
    "lambda_hat",
    "lambda_g",
    "kottwitz_kappa",
]
sources = [
    "shim2#section-2-4-the-real-cocycle-lambda-hat-of-a",
    "kott5#section-2-2-cor-isomorphisms-and-kottwitz-maps",
]

[[checks]]
id = "real_groups"
kind = "falsification"
path = "checks/shimura_datum_real_groups.py"
runner = "py"
fresh_checker = false
description = ""
+++

## Statement

For basic $\mu$ the pair $\hat\lambda_G(\mu)=(\nu,J)=(\mu\,{}^c\mu,\ \mu(-1))$ defines a cocycle of the real Weil group $W_{\mathbb C/\mathbb R}$ (equivalently of $\mathcal E^{\mathrm{loc}}(\mathbb C/\mathbb R)$) valued in $G(\mathbb C)$: $\nu$ is central and $J\cdot{}^cJ=\nu(-1)$. Its class depends only on the $G(\mathbb R)$-class $Y$ of $\mu$, $\hat\lambda_G(Y-Y')$ denotes the class of $\hat\lambda_G(\mu)\hat\lambda_G(\mu')^{-1}$ for basic $\mu,\mu'$ with common central part, and $\kappa_{\mathbb R}(\hat\lambda_G(\mu))=\lambda_G(\mu)$, the image of $\mu$ in $\Lambda_G=\pi_1(G)$ (coinvariants).

## Proof

(Paper p.23, §2.4.) ${}^cJ=({}^c\mu)(-1)$ and $\mu,{}^c\mu$ commute, so $J\,{}^cJ=(\mu{}^c\mu)(-1)=\nu(-1)$. Conjugating $\mu$ by $g\in G(\mathbb R)$ changes the cocycle by the coboundary of $g$. The Kottwitz identity is imported from Kottwitz's description of $H^1(\mathcal E^{\mathrm{loc}}(\mathbb C/\mathbb R),G)$ (cited [Ko], [ST]); it is not re-derived here.

## Notes

Check `real_groups` verifies $J\cdot{}^cJ=\nu(-1)$ numerically for every basic test case (including PU(2,1), where ${}^c$ is the unitary real structure). The $\kappa$ identity is an imported hypothesis ([ST]/kott5 §2.2 Kottwitz maps).
