# A comparison next to a free side

Use the model of [turns](turns.md). We give details because the comparison will be iterated with **one constant per annulus**, independent of the ratio of radii. All radii are in lattice units. Rounding just changes constants.

## 1. Reaching a wired arc

We use the interior circuit estimate for $1\le q\le 4$ recorded in [Duminil-Copin, Manolescu and Tassion, (1.2)](https://arxiv.org/pdf/2007.14707#page=6). In particular, crossings of rectangles of bounded aspect ratio with a fixed proportional buffer have a uniform positive lower bound under arbitrary boundary conditions. To obtain these crossings one can chain circuits around small squares on the midline, with the circuits confined to double squares and consecutive centers separated by $3/2$ of the small radius. The interiors then overlap and neither can contain the other, so consecutive circuits meet. Extend past the two ends of the crossing and apply FKG. The bound applies equally on the dual lattice. We call such bounds interior RSW.

On the rectangle $[0,k]\times[0,k+1]$ wire the top and the bottom separately, leaving both sides free. The probability $u$ of an actual vertical connection is $1/3$. Indeed joining the two wirings outside gives probability $4u/(1+3u)$ by counting clusters. The dual for the latter law, with the two exterior arcs kept separate by the joining bond, has the original geometry after rotation. Its $k$ by $k+1$ interior faces have extensions to separate wired sides through the left and right boundaries, and no extensions through the two contracted rows. A dual crossing is complementary, hence $4u/(1+3u)=1-u$. An endpoint on a wired row may be chosen anywhere on that row.

Now wire **only the bottom** of $[0,k]\times[0,2k]$. With probability at least $c>0$ the bottom connects to an actual horizontal crossing of the band $k/3\le y\le 2k/3$. Here we assume an available horizontal buffer on both sides, for instance the window lies in a rectangle of width $3k$ with the whole bottom wired. First the horizontal crossing has probability bounded below by interior RSW. Given the exterior of the window, explore from above to the highest such crossing, on success. Its determination leaves the region below uninspected. Indeed the event specifying a particular highest simple left-to-right crossing requires the crossing open and excludes higher detours on its upper side only. Equivalently expose the accessible dual region above the first open barrier. The crossing is wired in the conditional law below, and the bottom remains wired.

The conditional probability to connect the bottom to this barrier is at least $u$. In the separately wired $k$ by $k+1$ rectangle cut at this same deterministic path, revealing the edges above and along it. Their induced boundary condition below is dominated by wiring the entire path and the bottom separately, since the upper part has no contact with the bottom. Every vertical connection in the rectangle has an initial piece from the bottom to the path. This proves the comparison, also for crossings visiting the vertical sides several times, by taking the bottom component after cutting at the vertices of the path. Extra identifications can only help.

By FKG we may also require a vertical crossing of
$[k/4,3k/4]\times[k/4,k]$. This joins the horizontal one. Thus physical connections to a wired floor can be included at the ends of chains of buffered rectangles at constant cost. All these estimates are uniform for sufficiently large $k$.

## 2. A dual barrier

Write $B_t=[-t,t]\times[0,t]$ and $A(s,t)=B_t\cap\{\|x\|_\infty\ge s\}$, using induced subgraphs. On any segment of free floor the dual edges across that segment have their outside ends wired. This local fact can also be used after conditioning on exterior primal edges. In a rectangle abutting that floor the most adverse primal wiring identifies the other sides, leaving the floor open to no exterior bonds except at its two endpoints. In the planar dual the exterior ends along the floor are identified. The one-layer offset can be handled by treating these ends as a wired row, with its horizontal bonds contracted.

In $A(l,4l)$ with free floor on both feet, one can therefore block every primal path from the inner to the outer wall with conditional probability at least $c>0$, given arbitrary bonds away from this half-annulus. Require a dual arch from the left floor segment to the right, using the outside ends only at its endpoints. For clarity, place the two windows of §1 at horizontal positions near $\pm 2l$, of width $k=\lfloor l/10\rfloor$. Connect the interior vertical paths from those windows by vertical extensions near $x=\pm 2l$ up to height just above $2l$ and a horizontal crossing near height $2l$ extending beyond both legs. Overlap the rectangles so that successive crossings must intersect. All extensions have interior buffers of fixed proportional size. Individual lower bounds follow by restricting to their own buffered windows with arbitrary exterior conditioning, and the intersection bound follows by FKG for decreasing primal events. The arch separates even paths along the primal floor, since it crosses actual floor bonds. The same construction gives a single dual crossing from the floor through a strip of height $l$, in a window of width $O(l)$ with fixed proportional buffers on top and at the sides.

## 3. Uniform cost of changing the remote wiring

Let $F$ be any increasing event on the edges of $A(s,t)$, $s\le t$. Its buffer domain is $V=A(\lfloor s/16\rfloor,16t)$ with $s$ sufficiently large. The analogous version for $F$ supported in $B_t$ takes $V=B_{16t}$. The floor is free and arbitrary wiring is allowed on the artificial radial walls of $V$, including their endpoints on the floor. Then
$$
             \phi_V^\xi(F)\le C\phi_{B_{20t}}^0(F).                 \tag{3}
$$
This includes laws obtained by conditioning on any exterior edges with the same free-floor convention.

It suffices to wire all artificial walls together, giving a law $P$ to compare with the free law $P_0$ on $V$. On the specified edges the density of $P$ relative to $P_0$ is increasing. In fact, with the other specified edges fixed, the conditional opening odds of the next edge are larger under the coarser wiring by the spatial Markov property and stochastic domination. Thus the maximum density is $P(E)/P_0(E)$ with $E$ the event that **all specified edges are open**.

Given $E$, with probability at least $c>0$ under $P$ there is no physical open connection from any artificial wall to the vertices of the test region. Call this disconnection $D$. Use §2 on scales $l=\lfloor s/8\rfloor$ and $l=2t$, omitting the first in the box version. Now under $P$ without the conditioning explore the cluster of the wired walls. On $D$ it misses the test vertices and its closed edge boundary leaves a free law on the remaining induced graph. By domain monotonicity the conditional probability of $E$ there is at most $P_0(E)$. Consequently
$$
                 cP(E)\le P(E\cap D)\le P_0(E).
$$
This bounds the density, and enlargement from the free domain $V$ to $B_{20t}$ proves (3).

If an additional perpendicular **free** side clips the buffer near a corner, take the law on the clipped buffer and enlarge to all of $V$ with its artificial walls jointly wired. This dominates the former law on its old bonds, by conditioning on the added bonds. Thus (3) still bounds any physical arm test in the clipped set by the enlarged test. This observation requires that there be no imposed wiring on the perpendicular side except at artificial walls.
