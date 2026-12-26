# Two-sided estimate for free crossings

In the setting of [the arm profile](profile.md), for $n=2^j$ we have
$$
          b_j\asymp (Q_j/S_j)^2,\qquad
          Q_j=n p(n),\quad S_j=\sum_{i=0}^j 2^i p(2^i).          \tag{C1}
$$
This includes any aspect ratio in a fixed compact subinterval of $(0,\infty)$. For intermediate heights use $j=\lfloor\log_2 n\rfloor$ on the right. We give the upper bound. The lower bound is (N1), with the same argument at intermediate heights by (N2). We use free boundary conditions throughout except in explicit comparisons.

## 1. The leftmost path

Enlarge the rectangle by adding $2n$ columns on **each** side, leaving its top and bottom at heights $n$ and zero. By domain monotonicity it suffices to bound the probability of a connection in this larger rectangle between the old bottom interval $I$ and the old top interval $J$. Call this event $E$. Use a fan from an auxiliary point below the rectangle to $I$, and a similar fan from above to $J$. These additional arcs are available for drawing paths only. They induce no wiring in the law.

On $E$ choose the leftmost simple open path between the auxiliary points. Denote its part inside the rectangle by $\gamma$, beginning at $x\in I$ and ending at $y\in J$. Conditional on this choice the edges strictly on the right have the ordinary conditional FK law with the vertices of $\gamma$ identified, possibly averaged over information on the left. Here sides are taken with the fan edges at the ends included in the separating curve. In particular every bottom vertex strictly to the right of $x$ and every top vertex strictly to the right of $y$ is on $\gamma$ or on its right, even if the path returns to either side.

To spell out the exploration, continue the auxiliary ends to the boundary of a slightly larger box in which all the original vertices are interior. Take the extreme left boundary of the union of open paths, removing excursions returning to a single vertex. Equivalently a candidate simple open path is leftmost exactly when there is no open detour on its left between two different vertices of the path (the auxiliary ends count as vertices). A detour can replace the intervening segment. Conversely a path going strictly to the left gives such a detour between successive visits to the candidate. A leftmost path exists by repeatedly replacing left detours, strictly decreasing the left region in this finite graph. Thus the event of choosing a given path tests only its own bonds and bonds on its left. The locations of the floor and top vertices follow by access from the exterior on the indicated side of the chosen fan edges. The right edge set includes chords with endpoints on the path if they lie to its right. When one conditions on the entire left and the open path, all interactions with that side pass through the already connected path vertices. This proves the claimed law by the spatial Markov property.

## 2. A comparison for a nearby point

Take a bottom point $z$ at distance $d$ to the right of $x$, $1\le d\le n/100$. We claim
$$
          \Pr(z\leftrightarrow\gamma\mid\gamma)\ge c p(d).       \tag{C2}
$$
The event on the left may use only the right bonds up to its first contact with the path. If $z$ is on the path the assertion holds directly. Otherwise compare with the law in the entire enlarged rectangle with just the bottom interval $[x-2d,x]$ wired (using horizontal coordinates). This whole interval is on the path or its left. In the comparison law condition on all bonds off the right edge set. The induced identifications on the right are confined to vertices of $\gamma$ and so are dominated by wiring $\gamma$ together. Moreover a physical connection from $z$ to that wired interval must first hit $\gamma$ using only right bonds up to that hit. This proves domination of the required comparison probability even for pockets cut off from the bulk by returns to the floor.

The comparison probability is at least $c p(d)$. For large $d$ take a window of width $\lfloor d/4\rfloor$ centred above $x-d$ with the horizontal buffers of [collars §1](collars.md). Its wired floor is connected with constant probability to a vertical crossing extending to height comparable to $d$, by that section. The point $z$ connects to a small interior square above it at height $d$ with probability at least $c p(d)$ by the landing estimate of [profile §2](profile.md) in a free rectangle of height $2d$ and width $4d$ centred horizontally at $z$. Surround the target with an open circuit and connect across the vertical crossing from inside the circuit using buffered crossings. For instance a horizontal crossing at heights between one half and three quarters of the wired window width meets its vertical crossing, and the rest of the chain can stay at heights comparable to $d$. The needed extra events have constant cost, and FKG completes the estimate. Bounded $d$ follows by finite energy. Reflection gives (C2) for the corresponding points to the right of $y$ on the top.

## 3. Count pairs

Let $Z$ count ordered pairs of connected vertices, one on the bottom and one on the top of the enlarged rectangle. For each fixed path the two right-side connection events are increasing in the same right law. The path is physically open. Hence FKG and (C2) give
$$
 E[Z\mid\gamma]\ \ge\ c\left(\sum_{d=1}^{\lfloor n/100\rfloor}p(d)\right)^2
                  \ \ge\ c' S_j^2
$$
for large $n$. The dyadic comparison uses monotonicity and $Q_{i+1}\le2Q_i$. A conditional law with the path wired is sufficient throughout, since a connection to this wired set has a physical first hit. On the other hand each specified pair requires two boundary arms at distance of order $n$ with disjoint buffers. By [(3)](collars.md) and (N2), allowing free corner clipping, its probability is at most $C p(n)^2$. Therefore
$$
         c' S_j^2\,\Pr(E)\le E[Z]\le C n^2 p(n)^2.
$$
This proves (C1). The argument gives a comparison with an arm sum, without determining the remaining subpower correction.

## 4. A cumulative consequence

In particular
$$
      \sum_{i=1}^{j}\sqrt{b_i}\ \asymp\ \log(S_j/S_0)
           \ \ge\ \log(j+1)-O(1).                                \tag{C3}
$$
Indeed $Q_i/S_i\le 2/3$ for $i\ge1$ since $Q_i\le2Q_{i-1}$, so $\log(S_i/S_{i-1})=-\log(1-Q_i/S_i)$ is comparable to $Q_i/S_i$. Sum (C1) after taking square roots and use [(7)](arms.md). The sum in (C3) is also $o(j)$ by (8). Combining (C1) with [the pivotal estimate](pivots.md) relates the conditional mean number of pivotal bonds for opposite midpoints in the free dyadic square to $Q_j/\sqrt{b_j}$ up to constant factors.
