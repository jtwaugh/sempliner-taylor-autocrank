# Proposal: resolving the §5 sign of μ_h (route `pel-sign-mu-h`)

Status: **parked** (2026-12-08). Card: `pel-moduli-comparison`. Check: `checks/pel_sign_consistency.py`.

## The problem

shim2 §5 gives two incompatible cocharacter classes:

| Place | Class |
|---|---|
| p.78 set-up: "$(G,\psi,[\mu]_G,U)\in\mathrm{RSD}$", "$C$ the $G_c$-conjugacy class of $\mu_h$" | $[\mu_h]$ |
| Thm 5.1 (p.78–79), Cor 5.4 (p.82): $\mathrm{Sh}(G,\psi,[\mu_h^{-1}],U)$ | $[\mu_h^{-1}]$ |

The RSD object condition (p.51) is $\bar\kappa(\psi)=\lambda(C)$ in $\Lambda_{G,\mathrm{Gal}(E/\mathbb Q)}$, so at most one of the two can be right for a given $\psi$.

## Evidence

From the text cache (`library/cache/shim2.pages.txt`). **Not yet checked against rendered pages.**

1. **p.76.** "$\mathrm{wt}(z)$ acts by $z$ on $V$", and $\mu_h(z)$ acts by $z$ on $V_1$ and by $1$ on $V_c$. Since ${}^c\mu_h$ acts by $1$ on $V_1$ and by $z$ on $V_c$, we get $\mu_h\,{}^c\mu_h=\mathrm{wt}$.
2. **p.78.** $\psi_{w_\infty}|_{E^\times_{w_\infty}}=\mathrm{wt}$ and $\psi_{w_\infty}(j)=\mu_h(-1)$. Hence $\mathrm{res}_{\mathbb C/\mathbb R}\psi=\hat\lambda_G(\mu_h)$ and $\bar\kappa(\psi)=\lambda(\mu_h)$ (using $\kappa\circ\hat\lambda=\lambda$, p.23).
3. **Check.** For $\mathrm{GSp}_4$, $\Lambda_G=\mathbb Z$ via $\nu$, with $\lambda(\mu_h)=1$ and $\lambda(\mu_h^{-1})=-1$. Only $C=[\mu_h]$ satisfies the RSD condition. So the conflict is real.
4. **pp.80–81, the moduli side.** The comparison runs through $V^\vee\cong H^1(A,\mathbb Q)$, and the paper writes $h_{H,\mathbb C}=(\mu^{-1},{}^c\mu^{-1})$. Thm 5.1 also matches Hodge structures on $H^1$. Cohomology naturally produces $[\mu_h^{-1}]$, so Thm 5.1 and Cor 5.4 agree with their own (cohomological) convention.
5. **The sign enters $\psi$ in one place only.** Since $\mu_h(-1)=\mu_h^{-1}(-1)$, the only sign-carrying datum in $\psi$ is "$\psi|_{E^\times}=\mathrm{wt}$".
6. **Weak hint from p.78.** $G_c={}^{(\mu_h{}^c\mu_h)^{-1},\,\mu_h^{-1}(-1)}G$ is the twist by exactly $\hat\lambda_G(\mu_h^{-1})$. This only suggests intent: $\hat\lambda(\mu_h)$ and $\hat\lambda(\mu_h^{-1})$ agree in $G^{\mathrm{ad}}$, so they define the same group $G_c$.

### External comparison (negative result)

`leanprover-community/riemann-hypothesis` (`Lib/Shimura/{Uniformisation,ThetaModuli,IntegralModel,HeckeTower}`) formalizes PEL moduli for GU(1, n−1). It works with homology throughout:

- the lattice is $E^n\cap x\hat{\mathcal O}^n$, i.e. $H_1$;
- $(E\otimes\mathbb R)^n$ is $\mathrm{Lie}\,A$, with complex structure $i\cdot J$ at $v_0$;
- the signature condition is $\Phi_{v_0}(\beta)J>0$ and $\Phi_v(\beta)>0$ for $v\ne v_0$.

It has no $\mu_h$, $\psi$, $\kappa$ or classes $C$, so it cannot decide the question.

## Proposed fixes

### (A) Recommended: correct the p.78 set-up

Replace $\psi_{w_\infty}|_{E^\times_{w_\infty}}=\mathrm{wt}$ by $\mathrm{wt}^{-1}$. Then $\mathrm{res}\,\psi=\hat\lambda_G(\mu_h^{-1})$ and $\bar\kappa(\psi)=\lambda(\mu_h^{-1})$. Correspondingly:

- "$C$ the $G_c$-conjugacy class of $\mu_h$" becomes "of $\mu_h^{-1}$";
- "$(G,\psi,[\mu]_G,U)$" becomes "$(G,\psi,[\mu_h^{-1}]_G,U)$";
- $Y(C)_G$ is adjusted to match.

This keeps Thm 5.1, Cor 5.4, the $H^1$ moduli of pp.80–81 and the $G_c$ formula as printed. Only the set-up text changes.

To verify: Label $(1,1)$ still lies in $\mathrm{Label}_{\mathfrak a}(G,\psi,C)$. With $\mathrm{loc}[\phi]=\hat\lambda_{\psi G}(Y(C)^{-1})[\psi]$, this needs $\hat\lambda(\mu_h)\cdot\hat\lambda(\mu_h^{-1})$ to be trivial. That holds heuristically, because $\mu_h$ commutes with ${}^c\mu_h$; it still needs checking with the twisted-product conventions.

### (B) Alternative: correct the theorems

Keep $\psi=\hat\lambda_G(\mu_h)$ and print $[\mu_h]$ in Thm 5.1 and Cor 5.4. The moduli comparison of pp.80–81 must then be redone with homology ($V\cong H_1$) instead of $V^\vee\cong H^1$, and the Hodge-structure statement in Thm 5.1 changes. This option touches the stated results and their proofs.

## Work needed before un-parking

1. Render and visually read pp.76–81 (`autocrank source render-page shim2 76-81 --dpi 180`), and confirm the definition of wt, the formula for $G_c$ and $h_{H,\mathbb C}=(\mu^{-1},{}^c\mu^{-1})$. The superscripts here are exactly what `pdftotext` garbles.
2. Extend `pel_sign_consistency.py`:
   - assert that fix (A) satisfies the RSD condition, i.e. $\bar\kappa(\hat\lambda(\mu_h^{-1}))=\lambda(\mu_h^{-1})=-1$;
   - add a GU(1, n−1) case;
   - check Label $(1,1)$ under fix (A).
3. Re-read Lemma 5.3 (p.81, the bijection $\mathrm{LAD}\leftrightarrow\mathrm{Sh}(G,\psi,C,U)(\mathbb C)$) to see which $C$ its proof actually uses.
4. Alternatively, ask the authors.

Revisit when: pp.76–81 have been visually confirmed, or the authors clarify.
