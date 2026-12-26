# Boundary arms and simultaneous contacts

Use [the boxes, half-annuli and comparison (3)](collars.md). For $1\le s<t$ let $H(s,t)$ be the existence of an open crossing of $A(s,t)$ between its two radial walls. Write $H(0,t)$ for an arm from the center of the floor to radius $t$ in $B_t$. Paths always use the physical bonds.

## 1. A fixed-ratio continuum estimate

Use the [preprint of Averous, Duminil-Copin, He, Lammers and Manolescu, Theorem 1.2](https://arxiv.org/pdf/2610.08507#page=4). The free FK loops in $t^{-1}B_{20t}$ converge to nested $\mathrm{CLE}_4$ in the fixed half-box. The rectangular graph has the ordinary medial boundary, and these approximations converge in the Carathéodory sense. The loops are defined with closed exterior bonds as in §1.2 there.

For large integers $K$, we claim
$$
     \limsup_{s\to\infty}
     \phi^0_{B_{20Ks}}\big(H(s,Ks)\big)\le K^{-1+o(1)}
                   \qquad(K\to\infty).                          \tag{4}
$$
Scale by $t=Ks$. A cluster witnessing the crossing has an outer medial contour which reaches within Euclidean distance $2/K$ of the origin and goes out to distance at least $1-O(1/t)$. Indeed from the near vertex one can go vertically down to just outside the graph, meeting the contour on this segment. A far vertex lies inside the contour. This remains true if we take the outermost contour enclosing the cluster. Convergence of loop collections therefore bounds the limsup by the probability of a continuum loop coming within $3/K$ and reaching distance $1/2$. For instance couple to within a deterministic tolerance smaller than $1/(2K)$, with failure probability tending to zero. The Camia–Newman metric used in the theorem supplies a matching loop for this direction of comparison. Neither multiplicities nor convergence of contacts are needed.

In the limit we can take a loop of the first, nonnested generation. Any enclosing parent meets the enlarged tests by the same separation from the origin and the far point. Map the half-box to the upper half-plane, sending the floor midpoint to zero. The map extends conformally there by reflection. On the compact part of the closure at distance at least $1/2$ from zero the absolute value of its image is bounded below by a positive constant, allowing infinity. Thus we need a nonnested loop meeting both semicircles of radii $C/K$ and 1 after fixed rescaling.

For the latter probability $v(C/K)$ use [Sheffield–Werner](https://annals.math.princeton.edu/wp-content/uploads/annals-v176-n3-p08-p.pdf), Corollary 4.3, equation (2) on p. 1860 and Proposition 6.8. The first gives the exponent $\beta$ for their pinned-loop probability $u$, the second the finite positive limiting ratio $v/u$ and the third $\kappa=8/(1+\beta)$. Here $\kappa=4$, so $\beta=1$. This proves (4).

## 2. Iterating without any convergence rate

For every $0<\eta<1$, in the buffered laws of (3), uniformly over admissible conditioning,
$$
             \Pr(H(s,t))\le C_\eta
                \left(\frac{1\vee s}{t}\right)^{1-\eta}.         \tag{5}
$$
Use the box version for $s=0$ and also when there is no inner artificial wall. The bound holds with clipping by a perpendicular free side.

Choose $K$ so large, and then $s_0=s_0(K)$ so large, that (4) and (3) give cost at most $(1024 K)^{-1+\eta}$ for every test $H(b,Kb)$ with $b\ge s_0$, even conditional on the outside of its buffer. This is possible since the density constant in (3) is independent of $K$. Inside a required crossing take all complete test intervals starting at $b=\max(s,s_0)$ and then multiplying $b$ successively by $1024K$, with $Kb\le t$. Their buffers are disjoint. The number of tests is at least $\log(t/(1\vee s))/\log(1024K)-O_{K,s_0}(1)$. Applying their conditional bounds successively proves (5).

## 3. Second moment and a matching one-arm exponent

Return to $Z$ from [(2)](turns.md). Each eligible contact at $x$ requires a boundary arm to distance of order $m$. Use (5) with $t=\lfloor m/100\rfloor$ centered on one incident free side. Its buffer misses the wired bottom. This bounds the single probability by $C_\eta m^{-1+\eta}$.

For two distinct such vertices $x,y$ put $d=\|x-y\|_\infty$. Each requires its own arm to radius $\lfloor d/100\rfloor$, and the first also needs a crossing of the half-annulus from $100d$ to $\lfloor m/100\rfloor$ if these radii are increasing. The first two buffers are mutually disjoint and both miss the buffer for the third test. Thus, with a larger constant covering bounded distances or the absent last test, the probability of both contacts is at most
$$
          C_\eta d^{-2+2\eta}(d/m)^{1-\eta}.
$$
For each $x$ there are $O(1)$ eligible boundary vertices per integer distance, except if the opposite side contributes a whole interval at $d=m$. In this exception there are at most $O(m)$ vertices, each costing $O_\eta(m^{-2+2\eta})$. The same-vertex terms include corner multiplicities at most four. Hence
$$
    \mathbb E Z^2\le C_\eta
       \left(m^\eta+m^\eta\sum_{d=1}^m d^{-1+\eta}+m^{2\eta}\right)
        \le C'_\eta m^{2\eta}.
$$
Use $\mathbb E Z\ge1$ and Cauchy–Schwarz to conclude
$$
                       \Pr(Z>0)\ge c_\eta m^{-2\eta}.            \tag{6}
$$

There is also a direct half-plane consequence. Let $\pi^+_1(t)$ be the probability of $H(0,t)$ in the infinite free half-plane. Then
$$
                  c/t\le \pi^+_1(t)\le C_\eta t^{-1+\eta}.       \tag{7}
$$
The upper bound follows from (5) by conditioning on the exterior. For the lower bound take $m=100t$. Since $\mathbb E Z\ge1$, some one of the $O(t)$ possible locations is connected to the bottom with probability at least $c/t$. Its necessary arm to radius $t$ is dominated, up to a constant by (3), by an arm in a free half-box and hence in the free half-plane. This proves the claimed exponent and the constant-factor lower bound. The corresponding constant-factor upper bound in [Duminil-Copin, Manolescu and Tassion, Question 1](https://arxiv.org/pdf/2007.14707#page=9) remains open in this argument.
