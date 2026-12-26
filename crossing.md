# Crossing the free rectangle

Let the side lengths of a rectangle be between $a n$ and $b n$ for fixed $0<a<b<\infty$. Write $p_n$ for the vertical crossing probability under free boundary conditions. Then, uniformly in the allowed aspect ratios,
$$
                        p_n\to0,\qquad
                  \log(1/p_n)=o(\log n).                         \tag{8}
$$

The first conclusion follows directly from [the loop convergence used in (4)](arms.md). A crossing cluster would have a contour of diameter bounded below after rescaling, approaching within $O(1/n)$ of the boundary. In any limiting rectangle the locally finite loop collection has only finitely many loops above half this diameter, each compactly contained in the open rectangle. Convergence of collections therefore makes this crossing increasingly unlikely. Passing to subsequences of side lengths divided by $n$ gives uniformity. This argument uses the full bounded-domain topology in Theorem 1.2 of the cited preprint.

For the other direction, say that a probability has *subpower cost* when for every $\eta>0$ it is at least $c_\eta n^{-\eta}$. Constants may depend on $a,b$. Such bounds persist under fixed products and division by polylogarithms.

## 1. Starting on the floor

In the square of [turns](turns.md) take $m=\lfloor an/10\rfloor$ and let $t=\lfloor m/100\rfloor$. Cover the eligible part of each free side by $O(1)$ intervals of radius $\lfloor t/10\rfloor$, centered at eligible vertices. By [(6)](arms.md) one interval has subpower cost to connect to the wired bottom. This requires an actual open path from that interval to radius $t$ about its center inside the half-box, clipped at any adjacent free side. Rotate or reflect, use [(3)](collars.md) and extend past the corner as there. In a free $B_{20t}$ a path from $[-t/10,t/10]\times\{0\}$ to radius $t$ thus has subpower cost. Embed this half-box at the middle of the bottom side of our rectangle. The same lower bound holds by domain monotonicity.

Let $s=\lfloor t/\log n\rfloor$. A path as above staying below height $s$ must travel out horizontally to $x=t$ or $x=-t$ in local coordinates. In either direction put $\lfloor c t/s\rfloor$ disjoint buffered windows along the floor between distances $t/4$ and $3t/4$ from the center. For $c$ small each window admits a dual crossing from the floor through height $2s$ at uniformly positive conditional probability by [collars §2](collars.md), even after fixing all other windows. Such a crossing blocks the corresponding low passage. The cost of the latter passage is therefore at most $2\exp(-c't/s)=O(n^{-c'})$, negligible compared to a probability with subpower cost.

Thus reaching height $s$ inside $B_t$ has subpower cost. Cover the segment of that height by $O(t/s)$ patches of radius $s/100$. Some deterministic patch has subpower cost to receive an arm from the free floor. We keep only this increasing event, allowing any such connection.

## 2. Joining in the interior

Require an open circuit around this patch in a square annulus of radii $s/50$ and $s/25$. It meets every arm to the patch from the floor. In the interior of the rectangle connect the circuit to a central horizontal crossing by $O(\log(n/s)+1)$ buffered rectangles of bounded aspect ratio. For example start a vertical path inside the inner square and extend upward along the patch centerline. At each doubling of height use strips of width proportional to the lower height, with a transverse crossing in the overlap. Stop the doublings at a small fixed fraction of the smaller side length. The remaining distance to a strip about the mid-height costs only a bounded number of crossings. Require the central horizontal crossing to extend past the vertical strips from either end. All of these tests have interior buffers of fixed proportional size, as the patch locations stay in the middle half of the width.

Take the same requirements from the top. FKG and interior RSW give a lower bound equal to the product of the two patch probabilities times at least $c^{O(1+\log(n/s))}$ for some fixed $0<c<1$. Since $\log(n/s)=O(\log\log n)$, the product has subpower cost. The connections force an actual vertical crossing and prove (8). The lower bound extends by stochastic domination to every wiring.
