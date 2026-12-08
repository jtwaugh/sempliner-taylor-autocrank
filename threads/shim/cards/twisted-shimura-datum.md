+++
title = "Twisting a Shimura datum by a conjugation class produces a Shimura datum"
lifecycle = "active"
deps = [
    "phi-gytau-class",
    "mu-h-equivalence",
]
conventions = [
    "twisted_y",
    "twisted_product",
]
sources = ["shim2#section-2-5-the-classes-phi-g-y-tau-and"]
checks = []
+++

## Statement

For $\varphi$ a cocycle in the class $\varphi_{G,Y,\tau}$, put ${}^{\tau,\varphi}Y:=Y(\tau[Y])_{{}_\varphi G}$, the $\,{}_\varphi G(\mathbb R)$-class of cocharacters of ${}_\varphi G_{\mathbb C}=G_{\mathbb C}$ in $\tau C$ singled out by $\mathrm{res}_{\mathbb C/\mathbb R}\mathrm{loc}\,\varphi=\hat\lambda(Y-\tau[Y])$. Then $({}_\varphi G,{}^{\tau,\varphi}Y)$ is a Shimura datum (compactifying, minuscule), with reflex field $\tau E(G,Y)$.

## Proof

(Paper p.25-26.) Minuscule is a property of the geometric class $\tau C$, preserved by $\tau$. The real structure of ${}_\varphi G$ is $G_{\mathbb R}$ twisted by $\mathrm{res}\,\mathrm{loc}\varphi$; condition (ii) of `phi-gytau-class` says this twist is by $\mu(-1)\,\mu'(-1)^{-1}$ ($\mu\in Y$, $\mu'\in\tau[Y]$), turning the Cartan involution $\mathrm{ad}\,\mu(-1)$ of $G_{\mathbb R}$ into $\mathrm{ad}\,\mu'(-1)$ of ${}_\varphi G_{\mathbb R}$, so $\mu'$ is compactifying there. The reflex field statement is immediate from $\tau C$.

## Notes

Not machine-checked beyond the real-group instances in `mu-h-equivalence`. Paraphrase of the paper's argument; the notation ${}^{\tau,\varphi}Y$ is the paper's.
