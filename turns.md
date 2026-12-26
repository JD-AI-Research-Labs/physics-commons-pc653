# A unit surplus of boundary contacts

All FK laws below are on the square lattice, with cluster weight $4$ and open probability parameter $2/3$. Thus each open bond has weight 2 and each connected component weight 4. In counting components, identify the prescribed boundary blocks. We use the usual spatial Markov property, stochastic ordering in the wiring, FKG and planar duality. See [Gheissari–Lubetzky, §2](https://arxiv.org/pdf/1607.02182#page=7). All connection tests in this proof use actual open paths. When one end is a prescribed wired side, it suffices to reach any vertex of that side.

## 1. An exact identity

Take the induced square $[0,m]^2$ with integral vertices and take **only the bottom side** wired. Equivalently fix all its horizontal bonds open, including those at the two bottom corners. Write $W$ for this side. Extend by closed bonds to the rest of the plane. Let $W^*$ be the exterior dual component. Count the following two types of contact.

* $X$ counts boundary vertices off $W$ connected to $W$, with multiplicity two at the two upper corners and one elsewhere.
* $Y$ counts the $m$ faces immediately above the bottom side which are connected by dual open bonds to $W^*$. A dual bond is open if its primal bond is closed.

Then
$$
                          \mathbb E X-\mathbb E Y=1 .               \tag{1}
$$

The contour argument is related to the parafermionic contour sums of [Duminil-Copin, Manolescu and Tassion, §5.2](https://arxiv.org/pdf/2007.14707#page=19). At four we can use ordinary signed turning and a local cancellation.

Draw the medial loops on bond midpoints, turning to avoid open primal or dual bonds. Round each turn slightly, making disjoint Jordan curves. Orient the outer boundary of the cluster of $W$ with primal on the left. This is the unique loop between that cluster and the exterior dual cluster. Indeed it is the outer boundary of the thickened connected open graph of $W$. Every turn separating the two named clusters is on this boundary, and conversely. Its total signed turn in quarter-turn units is $+4$. It turns left around a primal endpoint at a closed bond, and right around a face center at an open bond. Both passages at the same bond, if used, have the same sign.

At **each random bond**, the expected signed contribution of the distinguished loop is zero. To see it fix all other states and cut the loop at a fixed exterior edge on the underside of $W$, producing a distinguished strand with two fixed ends. Remove the two turns at the bond under examination. If the ends are still joined this bond contributes nothing. Otherwise two of the half-edges lead separately to the two ends and the other two join each other. These latter two must be adjacent in cyclic order. For example, each medial half-edge has the orientation putting the primal face on its left, incoming and outgoing alternating around the midpoint. The path joining the latter pair enters and leaves, so they cannot be opposite.

One pairing now visits this midpoint once on the distinguished strand and closes one extra loop. The other pairing visits it twice with the opposite turn sign. The first state has twice the weight of the second. To check this ratio, on adding a bond which merges two components the weight is multiplied by $2/4$ and the number of loops decreases by one. On adding a bond within a component the weight is multiplied by 2 and the number of loops increases by one. These loop counts follow also by summing the boundary counts of thickened components, one outer contour per component and one more per independent cycle. Thus the two weighted turns cancel exactly.

It remains to count deterministic turns. The exterior bonds leaving the square at vertices connected to $W$ give all the deterministic left turns. The bottom vertices supply $m+1$ downward bonds and two additional side bonds. The others supply $X$. Each of the $m$ fixed open bottom bonds supplies a right turn below and an additional right turn above exactly if the upper face reaches $W^*$. Hence
$$
                   4=(m+3)+\mathbb E X-m-\mathbb E Y ,
$$
as asserted.

## 2. Cancellation near the two bottom corners

Let $Z$ count the contacts in $X$ restricted to the top side and to heights **strictly greater** than $\lfloor m/2\rfloor$ on the vertical sides with the same multiplicities. We have
$$
                            \mathbb E Z\ge1.                        \tag{2}
$$

Here is the comparison including the half-lattice offsets. Label an interior face by its lower left indices $(i,j)$, $0\le i,j<m$. The dual FK graph has all interior face bonds, together with bonds through the left, right and upper sides to one wired exterior vertex. The bottom side admits no passage. This is the self-dual law after contracting the fixed bottom bonds and applying planar duality. Under the reflection and shift
$$
                          (i,j)\longmapsto(j,i+1)
$$
the interior faces become the array $0\le x<m,\ 1\le y\le m$. The extra bonds extend to wired vertices at $x=m$, $y=0$ and $y=m+1$. There are no bonds through the side $x=0$.

For an original vertex $(0,k)$, $1\le k\le m$, its probability of reaching the wired bottom is bounded above by the reflected dual probability of reaching **any** of the wired sides from $(0,k)$. In fact, in the original square additionally wire $x=m$ to the bottom. This can only increase the chance to reach the union, and bonds running along those two wired sides can be deleted after identification. The remaining graph is exactly the reflected array with the right and bottom extensions. Adding the upper wired extensions can only increase the chance again. The resulting connection, in original dual coordinates, is from the face $(k-1,0)$ to the exterior. From the right side the same argument gives the face $(m-k,0)$. For $1\le k\le\lfloor m/2\rfloor$ the assigned faces from both sides are all distinct. Thus the expected number of omitted contacts is at most $\mathbb E Y$. Use (1) to obtain (2).
