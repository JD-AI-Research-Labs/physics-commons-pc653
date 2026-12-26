# From (8) to continuous-time heat-bath dynamics

All comparisons below are at $q=4$ and $\beta=\log 3$. The model and Edwards–Sokal parameter match [Gheissari–Lubetzky (GL), §§2.1–2.2](https://arxiv.org/pdf/1607.02182#page=7), since $p=1-e^{-\beta}=2/3$.

## 1. Rectangles

By [(8)](crossing.md) and monotonicity in the wiring, for any $\varepsilon>0$ the lower bound in [GL, Theorem 3.1, equation (3.1)](https://arxiv.org/pdf/1607.02182#page=14) holds with
$$
                          a_n=c_\varepsilon n^{-\varepsilon}.
$$
Indeed their FK test is a physical crossing along the long axis in aspect ratio three. The bound is uniform for rounded sizes, with a decrease of $c_\varepsilon$ for bounded sizes. Fix a positive lower bound on the ratio of shorter to longer side, small enough to include the blocks below. The theorem gives a uniform inverse spectral gap bound for rectangles of long dimension at most $n$ and arbitrary fixed Potts boundary data,
$$
            (c\,c_\varepsilon n^{-\varepsilon})^{-2\log_{3/2} n}
$$
up to a fixed factor for initial sizes. In particular the coefficient multiplying $\varepsilon(\log n)^2$ in its logarithm is independent of $\varepsilon$. This independence also follows directly from the recursion at the end of their §3.1. The factor at each iteration is at most $C/a_n$, and after two iterations the larger side has decreased by a fixed factor.

## 2. Torus

Use the two further block comparisons of [GL, §3.3](https://arxiv.org/pdf/1607.02182#page=18). We spell out the dependence on crossing costs. Use overlapping strips of width about $3n/4$ on a periodic coordinate, leaving disjoint omitted strips of width about $n/4$ opposite each other. A block resampling on the torus thus has a cylindrical domain, and splitting the periodic coordinate of a cylinder the same way gives rectangular domains. The overlaps contain two strips of width comparable to $n$.

In the block coupling of GL Lemma 3.3 one requires a separating dual crossing in each overlap under the fully wired upper FK sample of the first block. On the cylinder being split into rectangles these are ordinary transverse crossings, with the two exterior fixed sides at their ends. In the torus step the separating curves run around the periodic direction in the cylinder being sampled. For these winding barriers one can use dual crossings of buffered rectangles whose sizes are fixed fractions of $n$, arranged in a ring. For example take a row of overlapping longitudinal rectangles and transverse crossings in all overlaps. The resulting connected path in the periodic lift connects the same transverse crossing to its translate, hence gives a winding barrier. The buffered costs have constant lower bounds by interior RSW, also in cylindrical geometry by conditioning outside each local planar box. In each case FKG for decreasing events yields a lower bound $c\,a_n^2$ with the constant in $a_n$ chosen also for the aspect ratios used here. On a planar block with fully wired boundary its dual is free, so physical crossings in the inner dual face array between the two rows next to the fixed sides provide the required cuts. The boundary spins themselves are held fixed on those sides.

As in GL §3.1, one exposes the components from the two changing boundaries up to these cuts. Boundary sites with a common prescribed color are already identified, and connections between different prescribed colors are forbidden. This leaves the same conditional coloring law between the cuts for the two copies. The domination by the fully wired sample uses the decreasing compatibility event of the Edwards–Sokal representation. A second block update can then coalesce the two copies. The two-block gap comparison of GL §2 therefore costs at most $C/a_n^2$ at each of these two additional levels. In particular these levels add only $O_\varepsilon(\log n)$ to the logarithm of the inverse gap.

For the requested rate-one-per-site clocks we obtain
$$
      \log(\operatorname{gap}_n^{-1})
        \le \frac{2\varepsilon}{\log(3/2)}(\log n)^2
                  +O_\varepsilon(\log n).
$$
A convention changing total update rate by a factor $n^2$ affects only the remainder. For the stationary law $\mu$, $\min\mu\ge 4^{-n^2}3^{-2n^2}$. Reversible $L^2$ contraction thus gives $t_{\rm mix}(1/4)\le C n^2\operatorname{gap}_n^{-1}$ by starting at any single state. Since $\varepsilon$ is arbitrary,
$$
                  t_{\rm mix}(n)\le\exp\!\left(o((\log n)^2)\right).   \tag{9}
$$
The argument gives no fixed polynomial exponent. Even the direct use of (8) pays for an increasingly rare free crossing at each step of the rectangular recursion.
