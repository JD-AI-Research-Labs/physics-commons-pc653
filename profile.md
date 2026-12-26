# Boundary arms at all radii and a logarithmic subsequence

Use [the critical square-lattice model](turns.md) and [the half-box notation](collars.md). Let $P$ denote the critical free half-plane FK law. For the physical arm events of [arms §1](arms.md) write
$$
          p(s,t)=P(H(s,t)),\qquad p(t)=p(0,t)=\pi_1^+(t).
$$
Take $p(t,t)=1$. Define
$$
             Q_j=2^j p(2^j),\qquad S_j=\sum_{i=0}^j Q_i .
$$
For the vertical crossing probability $b_j$ of a free rectangle of height $2^j$ and width comparable to $2^j$, we prove
$$
                        b_j\ge c(Q_j/S_j)^2.                       \tag{N1}
$$
This gives $b_j\ge c/(j+1)^2$ infinitely often. Constants can depend on fixed lower and upper aspect bounds. In addition to [the lower bound in (7)](arms.md), we use the comparison [(3)](collars.md), FKG, finite energy, and interior RSW as recorded in [collars §1](collars.md) from [Duminil-Copin, Manolescu and Tassion, (1.2)](https://arxiv.org/pdf/2007.14707#page=6). In applying (3) under $P$ one conditions on the exterior first, or works in arbitrarily large free half-boxes and passes to the limit.

## 1. Uniform changes of radii

For dyadic radii $0\le s\le t$, allowing zero as the inner radius, we claim
$$
 p(s,t)\le M p(s,4t),\qquad p(s,t)\le M p(s/4,t)\ \ (s\ge4).      \tag{N2}
$$
Here and below the outer radius is at least one. For every fixed $L$ and $1\le t/s\le L$ an interior vertical crossing from height $s/2$ to height $t$ in a suitably narrow buffered rectangle gives $p(s,t)\ge c(L)$. Bounded radii are covered by finite energy.

Fix a small $\rho>0$. Assume $t\ge8(1\vee s)$ and $t\ge C_0/\rho$ for a large fixed $C_0$. A witnessing path for $H(s,t)$ has a portion between radii $t/2$ and $t$ in that half-annulus. If this portion stays below height $\rho t$, it must cross a horizontal distance $t/2$ along one of the two sides. As in [crossing §1](crossing.md), uniformly under conditioning outside that half-annulus this has probability at most $C\exp(-c/\rho)$. Use order $1/\rho$ disjoint dual barriers from the floor, with their windows a fixed fraction of $t$ away from either radial wall. Thus the joint probability of this low passage with $H(s,t/4)$ is bounded by $C\exp(-c/\rho)p(s,t/4)$.

Otherwise some witness visits a disk of radius $\rho t/100$ centered in $A(t/2,t)$ at height at least $\rho t$, out of a deterministic list of size $O(\rho^{-2})$. Lattice rounding is absorbed by taking $C_0$ large. In one such disk the probability of receiving a connection from radius $s$ is at least a constant times $\rho^2$ times the probability of the high alternative. Use the initial segment inside $B_t$ before it reaches the disk, with starting point the floor origin if $s=0$. Require an open circuit around the disk inside the concentric disk of radius $\rho t/10$ and a path from inside the smaller disk up to height $4t$. The starting points of the original connection are all outside the circuit. As in [crossing §2](crossing.md) the added chain of buffered crossings needs only $O(1+\log(1/\rho))$ tests with uniform positive probabilities. Its initial width is a small fraction of $\rho t$ and it can double after each step of order this width, with transverse crossings in the overlaps. All additional events are increasing. FKG gives
$$
        p(s,t)\le C\rho^{-A}p(s,4t)
                         +Ce^{-c/\rho} p(s,t/4).                 \tag{N3}
$$

For the second comparison in (N2), take $t\ge8s$ and $s\ge C_0/\rho$. Use the portion between $s$ and $2s$. A low passage below height $\rho s$ costs $Ce^{-c/\rho}p(4s,t)$, by the same windows and the outside test. At a high passage use the part from the selected disk **to radius $t$**. Connect the surrounding circuit instead to the square of radius $s/32$ about $(0,s/8)$, inside the new inner radius $s/4$. The same logarithmic number of crossings suffices. For example climb vertically by doubling scales to height $3s$, cross to the central axis there, and descend to height $s/8$. The joint event supplies a path across the required annulus by taking a last exit from the inner ball. Hence
$$
        p(s,t)\le C\rho^{-A}p(s/4,t)
                         +Ce^{-c/\rho}p(4s,t).                  \tag{N4}
$$
The constants $C,c,A$ in (N3)–(N4) can be taken independent of $\rho$.

The small scales in (N2) need a bound at most polynomial in $1/\rho$.

* For $t<8(1\vee s)$ use the bounded-ratio estimate with $L=32$ and finite energy if $s=0$. For $t<C_0/\rho$, use $p(4t)\ge c/(4t)$ from (7). Reaching from the origin implies reaching from any intermediate inner radius.
* For $4\le s<C_0/\rho$ but $t\ge 8s$, pick a vertex on radius $s$ from which a connection to radius $t$ has probability at least $p(s,t)/(C s)$. Force a fixed number of vertical bonds upward from the vertex to get an open segment reaching height at least 100. From there one can reach the square about $(0,s/8)$ at polynomial cost in $s$. For instance start a buffered chain with a square of fixed size on that segment, force its bonds open and double widths to height $3s$ as above. FKG applies. For $s$ below a fixed absolute constant force a bounded route to the origin instead. This proves the second comparison at these radii with a polynomial loss, uniform even for unbounded $t$.

Take $M=C'\rho^{-A'}$ large enough to dominate the base-case bounds and twice the leading coefficients in (N3)–(N4). Choose $\rho$ so small that $Ce^{-c/\rho}M\le1/2$. Induct on the dyadic ratio $t/(1\vee s)$. In (N3) the first inequality of (N2) at $(s,t/4)$ gives $p(s,t/4)\le M p(s,t)$. In (N4) the second one at $(4s,t)$ gives $p(4s,t)\le M p(s,t)$. Both ratios are strictly smaller where these steps are used, including $s=0$ in (N3). Each remainder is at most half the left hand side. This proves (N2). For $s=1,2$ connecting the whole inner ball to the origin by finite energy also gives $p(s,t)\le C p(0,t)$.

## 2. Joining and landing

We have, whenever $0\le s<r<t$,
$$
                    p(s,t)\asymp p(s,r)p(r,t).                  \tag{N5}
$$
First take dyadic sizes. For the upper bound split at $r/64$ and $64r$ leaving disjoint buffers as in (3). A test that would have bounded or reversed scale ratio may be omitted, since its original factor is bounded below by the bounded-ratio estimate or finite energy. For $r$ bounded one can just use $p(s,t)\le p(r,t)$ and $p(s,r)\ge c$. For the other cases, condition on the exterior of each buffer and use (3) followed by enlargement to the free half-plane. The inner test uses the box buffer of outer radius $r/4$, even if $s>0$. The outer test has buffer starting at $4r$. The changes of radii cost a constant by (N2).

For the reverse bound suppose first $r\ge8(1\vee s)$, $t\ge8r$, $r\ge C_0/\rho$. By the above choice of $\rho$, the low alternatives in the proofs of (N3) at $(s,r)$ and (N4) at $(r,t)$ have probability at most half of the respective arm probabilities. We have two deterministic disks of radius $\rho r/100$, each at height at least $\rho r$, near radii in $[r/2,r]$ and $[r,2r]$ respectively. The first receives a path from $s$ and the second one from $t$, each with probability at least a constant times the corresponding arm probability. Demand both, two surrounding circuits and an open connected set visiting both disks and reaching height $4r$. The last event is ensured by a chain of interior crossings from each disk to a common horizontal crossing at height about $4r$ with both vertical chains continuing past it. These tests are buffered and their number is bounded in terms of $\rho$ alone. The common connected set necessarily hits both circuits, even if the disks overlap. FKG gives the lower bound. For bounded $r$ force open the inner ball. If either ratio is bounded use (N2) a bounded number of times to extend just the other arm. Monotonicity and (N2) now give (N5) for all intermediate integer scales by rounding the radii, using the bounded-ratio bounds when two rounded radii would coincide.

One consequence used below is that in a free rectangle a floor site a fixed fraction of its height from either end of the floor has probability at least $c p(n)$ to reach an interior target square of prescribed small proportional size near the center, where $n$ is the height. To see it, choose a fixed small dyadic fraction $t$ of $n$ with $B_{20t}$ available at the site, rounding $t$ down to a power of two if needed. By the same high alternative there is a path to a deterministic disk separated from the floor by order $t$ with probability at least $c p(t)$ under $P$. The path to this disk is confined to $B_t$, so (3) transfers its lower bound to the embedded free half-box and then to the whole rectangle. Add the surrounding circuit and a buffered corridor to the interior target. This last assertion is uniform over the chosen floor sites. An upper bound $C p(n)$ for reaching any fixed positive fraction of $n$ follows from (3) and (N2).

## 3. Counting contacts from both free sides

Let $Z'$ count sites in the middle half of the bottom side reaching a fixed small central square in the free rectangle of height $n=2^j$. By §2, $\mathbb E Z'\ge c n p(n)$. For two distinct sites let $d$ be their distance truncated above at $n$. Applying (3) to disjoint buffers as in [arms §3](arms.md) bounds their joint probability by
$$
                C p(d)^2 p(d,n)\le C' p(d)p(n)
$$
using (N2) and (N5). In detail use two inner tests to radius $\lfloor d/100\rfloor$ and a common test from radius $100d$ to $\lfloor n/100\rfloor$ centered at the first site. Omit the inner tests at bounded $d$, and the outer test when $n/d$ is bounded, enlarging the constant. Any clipping by a vertical free side is allowed in (3). The diagonal costs at most $Cp(n)$ per site. Thus $\mathbb E[(Z')^2]\le C n p(n) S_j$, since each dyadic shell contributes at most $C Q_i$ to the sum over separations, including $O(n)$ possible sites with truncated distance $n$. Cauchy–Schwarz gives $\Pr(Z'>0)\ge c Q_j/S_j$. Repeat at the top and require an interior circuit enclosing the target and staying clear of both sides. By FKG this proves (N1).

## 4. Consequences and the unresolved point

Since $S_j\ge c(j+1)$ there are infinitely many $j$ with $Q_j/S_j\ge 1/(2j)$. Otherwise the product of $(1-Q_j/S_j)^{-1}$ from a fixed index to $j$ gives $S_j=O(\sqrt j)$. Thus $b_j\ge c/j^2$ infinitely often. Also (N1) and the [vanishing free crossing (8)](crossing.md) imply $Q_j/S_j\to0$.

If $Q_j\ge c Q_i$ held for all $i\le j$, we would have $b_j\ge c'/(j+1)^2$ at every scale. The proof of (N1) applies to intermediate heights as well by (N2) and dyadic rounding. This would give $t_{\rm mix}(n)\le\exp(O(\log n\,\log\log n))$ by the [same block recursion](mixing.md). By (N5) the extra condition is equivalent to
$$
                         p(r,n)\ge c\,r/n \qquad(1\le r<n).       \tag{N6}
$$
This **uniform lower bound is not established** by the present argument.
