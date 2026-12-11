+++
title = "Theorem 3.5 proof p.47: properties (1) and (2) for the base point and their propagation along (3)"
pages = "47"
status = "draft"
+++

Properties (1) and (2) are true for
$$(\tau,\phi,b)=(\tau,\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu},\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu}),$$
because we can take $\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,f\circ\mu}=f\circ\widetilde\phi_{E,\mathfrak a^+,\tau,\alpha,\mu}$ and $\widetilde b_{E,\mathfrak a^+,\tau,\alpha,f\circ\mu}=f(\widetilde b_{E,\mathfrak a^+,\tau,\alpha,\mu})$. To check that they remain true for all $(\tau,\phi,b)$, it suffices to check that if they are true $(\tau,\phi,b)$ then they are also true for $(\tau,{}^\delta\phi,\delta bh)$. However we have
$$\begin{array}{rl}&\Phi_{E,\mathfrak a^+}(\tau,{}^\delta\phi,\delta bh)\circ{}^\tau\mathrm{Sh}(g,1)\\=&\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi_{E,\mathfrak a^+}(\tau,\phi,b)\circ{}^\tau\mathrm{Sh}(hg,1)\\=&\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\mathrm{Sh}(bhgh^{-1}b^{-1},1)\circ\Phi_{E,\mathfrak a^+}(\tau,\phi,b)\circ{}^\tau\mathrm{Sh}(h,1)\\=&\mathrm{Sh}(\mathrm{conj}_{\delta bh}(g),1)\circ\Phi_{E,\mathfrak a^+}(\tau,{}^\delta\phi,\delta bh)\end{array}$$
and
$$\begin{array}{rl}&\Phi_{E,\mathfrak a^+}(\tau,f\circ{}^\delta\phi,f(\delta bh))\circ{}^\tau\mathrm{Sh}(1,f)\\=&\mathrm{Sh}(1,\mathrm{conj}_{f(\delta)})\circ\Phi_{E,\mathfrak a^+}(\tau,f\circ\phi,f(b)b)\circ{}^\tau\mathrm{Sh}(f(h),1)\circ{}^\tau\mathrm{Sh}(1,f)\\=&\mathrm{Sh}(1,\mathrm{conj}_{f(\delta)})\circ\Phi_{E,\mathfrak a^+}(\tau,f\circ\phi,f(b)b)\circ{}^\tau\mathrm{Sh}(1,f)\circ{}^\tau\mathrm{Sh}(h,1)\\=&\mathrm{Sh}(1,\mathrm{conj}_{f(\delta)})\circ\mathrm{Sh}(1,f)\circ\Phi_{E,\mathfrak a^+}(\tau,\phi,b)\circ{}^\tau\mathrm{Sh}(h,1)\\=&\mathrm{Sh}(1,f)\circ\mathrm{Sh}(1,\mathrm{conj}_\delta)\circ\Phi_{E,\mathfrak a^+}(\tau,\phi,b)\circ{}^\tau\mathrm{Sh}(h,1)\\=&\mathrm{Sh}(1,f)\circ\Phi_{E,\mathfrak a^+}(\tau,{}^\delta\phi,\delta bh).\end{array}$$
[The printed "$f(b)b$" in the second and third lines is a typo for $f(b)$.]
