+++
title = "Section 3.2 Nakayama map and Akizuki-Witt"
pages = "27"
status = "verified"
+++

If $H \lhd G$ are finite groups, if $s : G/H \to G$ is a set theoretic section to the projection map, and if $A$ is a $G$-module, then there is a homomorphism
$$\mathrm{nak}_s : Z^2(G,A) \longrightarrow Z^2(G/H, A^H)$$
defined by
$$(\mathrm{nak}_s\alpha)(\bar g_1,\bar g_2) = \prod_{h\in H}\alpha(h, s(\bar g_1)s(\bar g_2)s(\bar g_1\bar g_2)^{-1})\,{}^h\alpha(s(\bar g_1),s(\bar g_2))/{}^h\alpha(s(\bar g_1)s(\bar g_2)s(\bar g_1\bar g_2)^{-1}, s(\bar g_1\bar g_2)).$$
It induces a homomorphism $\mathrm{nak}^G_{G/H} : H^2(G,A) \to H^2(G/H,A^H)$ which is independent of the choice of $s$. [...] We have
$$\inf^G_{G/H}\circ\mathrm{nak}^G_{G/H} = N_{H,*} : H^2(G,A) \longrightarrow H^2(G,A^H)$$
and
$$\inf^G_{G/H}\circ\mathrm{nak}^G_{G/H} = \#H : H^2(G,A) \longrightarrow H^2(G,A)$$
(the Akizuki-Witt theorem).
