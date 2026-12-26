# Arbitrary spacings along one free side

Use the [arm probabilities](profile.md) at four. Write $T_A$ for the event that the sites of $A$ belong to a single physical open cluster. In the free square $[0,n]^2$, take $m\ge2$ distinct integer sites in the middle half of the floor, written in increasing order. Write $g_i$ for their successive gaps, $R=\sum_i g_i$, and $j=\lfloor\log_2 R\rfloor$. For fixed $m$, uniformly even when the gaps are of different orders, we obtain
$$
          \Pr(T_A)\asymp_m p(R)\prod_{i=1}^{m-1}p(g_i).           \tag{F1}
$$
In the free half-plane the same estimate holds without a position restriction. Moreover in the square, with $X_x,K$ as in [the contact identity](pivots.md) and $x\in A$,
$$
     E[X_x\mid T_A]\asymp_m S_j,\qquad
     E[K\mid T_A]\asymp_m S_j \quad(R\ \text{sufficiently large}). \tag{F2}
$$

## 1. Splitting at largest gaps

Recursively split each interval of marks at one of its largest gaps until only singletons remain. Give each node the span $r$ of its marks (zero for a singleton) and use the leftmost mark as its centre. For every edge from a child to its parent, write $r,t$ for the child and parent spans. Charge this edge $p(r,t)$ with $p(0,t)=p(t)$. By [(N5)](profile.md), for $r>0$ the charge is comparable to $p(t)/p(r)$. Hence the product of charges is comparable to
$$
                   p(R)\prod_{\text{internal nodes }v} p(r_v).
$$
Each internal node corresponds to one gap and its span lies between that gap and $m$ times the gap. Thus this is the right hand side of (F1) up to constants, by [(N2)](profile.md).

Every edge with $t/(1\vee r)$ sufficiently large requires a physical arm centred on the child, across radii $128r$ to $\lfloor t/(128m)\rfloor$, using the box event for $r=0$. Indeed a mark in the sibling is at distance at least $t/m$. Take the ratio cutoff large enough for these annuli to have room and for the radii in [(3)](collars.md) to apply, increasing 128 on the inside if necessary. All omitted charges are bounded below. For retained edges the conditional probability of each test given all edges off its buffer is at most a constant times its charge by (3), enlargement to the free half-plane and (N2).

The buffers are disjoint. The outer buffer radius is at most $t/(8m)$, whereas the inner buffer radius at a nonsingleton is at least $8r$. All descendant buffers are within $2r$ of the child centre. At a split of span $t$, each of the two branches has buffers within $t/(8m)$ of its own interval of marks, while the gap between intervals is at least $t/m$. Thus one can multiply the bounds by conditioning. This gives the upper estimate even in the half-plane.

## 2. Joining the arms

For the lower estimate keep all marks at least $n/8$ from the corners, thus allowing a larger central interval than required. At each internal node of span $t$ take a target square of radius $t/(1000m)$ at height $t/10$ above its centre, and require an open circuit around it inside twice that radius. For large enough spans these cost a constant each. Targets with bounded span can instead be joined to the underlying mark by forcing a bounded neighbourhood open, contracting all such small subtrees. More explicitly choose a fixed large cutoff depending on $m$, force the bonds in a half-box covering each small subtree and use its leftmost mark as the target. For a small parent all the internal connections can be forced together. For a small child and large parent a point arm costs at least a constant times the edge charge by (N5). Bounded $n$ can be treated by finite energy throughout.

For each remaining edge require an open path visiting both targets. Related targets at successive levels have disjoint doubled squares, since $t-r\ge t/m$. At bounded positive ratios the path costs a constant by buffered crossings, starting inside each target. For a singleton use a point arm to a fixed small fraction of scale $t$ and a buffered connection to the parent target, as in [profile §2](profile.md).

For large ratios with $r$ above the fixed cutoff take the half-annulus centred on the child from a dyadic scale in $[4r,8r]$ to a dyadic scale in $[t/1000,t/500]$. Use the two high visits proved in [the argument following (P3)](pivots.md), taking the ratio cutoff large. They supply a connection between two fixed interior disks inside the outer half-box with probability at least a constant times $p(r,t)$. This lower bound transfers from the half-plane by (3), since even the twentyfold box fits. Surround each disk and connect it to the respective target using interior crossings. At each end only bounded ratios are involved. In particular at the parent end a horizontal displacement up to $t$ can be taken at height of order $t/10$, well inside the available margins. The two disks are far enough apart for the connecting path to hit both circuits. This proves the claimed edge cost.

All requirements are increasing. At every large node the incident paths necessarily intersect its surrounding circuit, since their other targets are outside it. Thus FKG gives the product lower bound. The half-plane conclusion follows by embedding a large enough free square. This proves (F1).

## 3. Pivotality at the scale of the span

For an extra floor point $z$ within distance $d\le R$ of its nearest mark, the conditional probability that $z$ joins the cluster given $T_A$ is at most $C_m p(d)$, for $d\ge1$. Indeed the upper bound in (F1) uses no corner separation, by half-plane domination. An insertion inside a gap replaces that gap by two distances, the larger at least half the old gap. An exterior insertion adds one gap and changes the span by at most a factor two. Use (N2). If $z$ lies in the central three quarters the same argument gives the matching lower estimate.

For floor points at distance $d>R$, the enlarged span is comparable to $d$, so the bound is $C_m p(d)^2/p(R)$. Any site on the other three sides has conditional probability at most $C_m p(n)^2/p(R)$. To see this add that point as a new child of a root at scale $n$, with the old tree as the other child. The distance between the new point and the old marks is at least $n/4$. The same disjoint-buffer upper proof works, using a half-box oriented on an incident side of the new point with clipping allowed in (3). The two new costs are $p(n)$ and $p(R,n)$, giving the assertion by (N5).

The total of these far bounds is $O_m(Rp(R))$, since (N5) and [(5)](arms.md) imply $p(d)/p(R)\le C(d/R)^{-3/4}$ for $d\ge R$. The other sides contribute at most $C_m n p(n)^2/p(R)$, also of the required size. The near bounds sum to $O_m(S_j)$ by dyadic grouping, including the marks. Conversely points to the left of the first mark at distances up to $R/8$ remain in the central three quarters. Their lower bounds sum to at least $c_m S_j$ for large $R$, since dropping a fixed number of last shells costs only a bounded factor. Corner multiplicities are bounded. This proves the contact estimate and [(P1)](pivots.md) yields the pivotal estimate as $S_j\to\infty$.

## 4. Every fixed positive moment of the contact count

In the same square setting we obtain, for every fixed $a>0$,
$$
                       E[X_x^a\mid T_A]\asymp_{m,a} S_j^a.       \tag{F3}
$$
This remains true for the opposite midpoints in [P2](pivots.md). We give details because a large number of extra marks can occur at much larger distances than the span of the prescribed ones.

For any finite boundary set $B$ of at least two points, let $R_B$ denote its diameter in sup norm. Define $W(B)$ as $p(R_B)$ times the largest product of $p(d_e)$ over spanning trees on $B$, with edge lengths $d_e$ in sup norm. Then
$$
                        \Pr(T_B)\le C_{|B|} W(B).
$$
Indeed take a minimum length spanning tree and recursively delete a longest remaining edge in each subtree. At each split of diameter $t$, the two children are separated by at least the deleted length, itself at least $t/|B|$. The first assertion follows from the exchange property of a minimum spanning tree and the second from the triangle inequality. Run the buffer proof of §1 using any marked centre in each group and the incident free side. The distances to descendant centres are bounded by the diameter of their group. Use (3) with clipping at corners. The telescoping calculation now gives $p(R_B)$ times the product on this particular tree up to a constant. For the original collinear $A$ the reverse bound holds up to constants by (F1), since the consecutive chain maximizes the product. Indeed each gap is a shortest edge of the corresponding cut, and an exchange can insert it while preserving earlier chain edges. For the two opposite midpoints use (P2).

Insert a new boundary point $z$ at distance $d>0$ from $B$. In a maximizing tree of the enlarged set, identify $z$ with a nearest old point, discarding the first edge of the former path from $z$ to that point. This breaks the resulting cycle, including the case of a loop. This removes one edge of length at least $d$ and multiplies the other lengths by at most two, by the triangle inequality. By (N2) and monotonicity,
$$
         W(B\cup\{z\})\le C_{|B|}\,W(B)\, p(d)
                                      \frac{p(R_{B\cup\{z\}})}{p(R_B)}.
$$
Write $S(R)=S_{\lfloor\log_2 R\rfloor}$. For any fixed nonnegative integer $k$,
$$
      \sum_{z\in\partial D} W(B\cup\{z\})S(R_{B\cup\{z\}})^k
                     \le C_{k,|B|}W(B) S(R_B)^{k+1}.
$$
Repeated points cost a bounded multiple of the right side. The sites at distances up to $R_B$ cost at most this much by dyadic grouping, since at most $C |B| l$ boundary sites lie within distance $l\ge1$ of $B$ and $S(2R)\le 3S(R)$. For distances between $2^h R_B$ and $2^{h+1}R_B$, $h\ge0$, use (N5) and (5) with $\eta=1/(2k+6)$. We have
$$
  p(2^h R_B)\le C_\eta p(R_B)2^{-h(1-\eta)},\qquad
  S(2^{h+2}R_B)\le C_\eta S(R_B)2^{h\eta}.
$$
The second follows by summing the first and using $R_B p(R_B)\le 2 S(R_B)$. The contribution divided by $W(B)S(R_B)^{k+1}$ is at most $C_{k,|B|}2^{-h(1-(k+2)\eta)}$, which is summable. This proves the sum estimate.

Expand an integer moment of $X_x$ as a sum over extra marks, counting each corner twice. Use the upper probability estimate once, then sum out one mark at a time by the last bound starting at $k=0$. Divide by $\Pr(T_A)\ge c_m W(A)$. This proves the upper half of (F3) at integers and hence for all positive orders by Hölder. The first and second moment bounds give a positive conditional probability of $X_x\ge c_m S_j$ by Paley–Zygmund, giving the lower half. Finally for every integer $k\ge0$,
$$
      E[K X_x^k\mid T_A]\le \tfrac12 E[X_x^{k+1}\mid T_A].
$$
In the marked expansion, on the connection event for the larger set every pivotal bond for the original marks remains pivotal for that set. Apply (P1) to the enlarged set. This last assertion bounds mixed moments with one factor of $K$.
