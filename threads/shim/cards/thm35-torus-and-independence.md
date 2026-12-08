+++
title = "Torus formula, independence of auxiliary choices, and compatibility with Milne"
lifecycle = "active"
deps = ["thm35-conjugation-isomorphisms"]
conventions = ["phi_conj"]
sources = [
    "shim2#theorem-3-5-reformulation-of-milne-s-theorem",
    "kott5#section-2-3-functorialities-of-b-and-taniyama",
    "kott5#section-2-2-transport-maps-z-t-on-algebraic",
]
checks = []
+++

## Statement

(Thm 3.5(5)-(7).) (5) For $G=T$ a torus and $Y=\{\mu\}$, $\varphi_{T,\mu,\tau}$ is represented by the corestriction cocycle and $\Phi(\tau,\varphi,b)$ on $\tau\mathrm{Sh}(T,\mu)=T(\mathbb Q)\backslash T(\mathbb A^\infty)/U$ is $[t]\mapsto[t\,b^{-1}\cdots]$ given by the explicit $b_{\mathfrak a,\infty,\mu,\tau}$ formula; in particular, for $\tau$ fixing the reflex field it recovers Shimura-Taniyama reciprocity $\tau[t]=[t\cdot r_\mu(a)]$ with $\tau|_{E^{ab}}=\mathrm{Art}(a)$. (6) $\Phi_{E,\mathfrak a^+}$ is independent of $(E,\mathfrak a^+)$ under the inflation/transport maps. (7) $\Phi_{E,\mathfrak a^+}(\tau,\varphi,b)$ agrees with Milne's $\Phi(\tau,\mu,\alpha)$ for the corresponding data.

## Proof

(Paper p.45-49.) (5) is the definition of the base point for tori together with property (4) of $\bar b$ ([ST] kott5 §2.3: for continuous $\tau$/fixing $\rho(E)$, $\bar b=\prod_\eta\eta({}^{\rho^{-1}}\mu)(a_\rho)^{-1}$). (6) uses the invariance of $\bar b$ under $\inf$ and $\eta_*$ and of $\varphi_{G,Y,\tau}$ under inflation. (7) holds by construction at the base point and then everywhere by (3).

## Notes

Paraphrase; the explicit torus formula is reproduced only schematically here - see the verified Thm 3.5 excerpt. Depends on imported [ST] facts. Not machine-checked.
