# Contacts and pivotal bonds

Consider the critical free FK law of [turns](turns.md) on any rectangle. Choose a nonempty finite set $A$ of its boundary vertices, one of them $x$. Let $T$ be the event they all belong to one open cluster. Write $K$ for the number of open bonds whose closure destroys $T$, and
$$
                  X_x=\sum_{v\in\partial D}(4-\deg_D v)
                              {\bf1}_{x\leftrightarrow v}.
$$
With $A=\{x\}$ the event is certain. We have
$$
                     E[X_x\mid T]=4+2 E[K\mid T].                 \tag{P1}
$$

To see this, distinguish the outer contour of the cluster of $x$ and cut it on a fixed exterior half-edge at $x$. The deterministic turns contribute exactly $X_x$. For each random bond condition on all the other bonds. If both choices preserve $T$, their contributions cancel exactly as in [turns §1](turns.md). If only one choice works it must be open and pivotal. Removing it separates the marked vertices into two nonempty groups in different open components. Since both groups touch the exterior of the rectangle, each of these components has its outer boundary incident to the missing bond. Indeed if the bond approached a component through a hole enclosed by a cycle of that component, the second component would be trapped in that hole without a boundary vertex. Thus opening the bond joins the two outer boundaries. Both turns are on the distinguished loop and are right turns, contributing $-2$. Taking conditional expectations in the total turn $+4$ proves (P1).

## Opposite side midpoints

For $n=2^j$ take the free square $[0,n]^2$, $A=\{x,y\}$ with $x,y$ the midpoints of the bottom and top sides, and use the notation of [the arm profile](profile.md). For sufficiently large $j$,
$$
      P_D(T)\asymp p(n)^2,\qquad
      E[K\mid T]\asymp S_j=\sum_{i=0}^j 2^i p(2^i).                \tag{P2}
$$
In particular this conditional mean is at least $c\log n$ and at most $C_\eta n^\eta$ for every $\eta>0$. These are pivotal bonds for a connection between specified vertices, with no wiring at either end.

First, the upper bound for $P_D(T)$ follows by using [(3)](collars.md) in disjoint half-boxes of radius $n/100$ and [(N2)](profile.md). For the lower bound send arms from each site to a small central target as in [profile §2](profile.md), and join by a surrounding circuit and FKG.

For a distinct boundary vertex $z$ put $d=\min(\|x-z\|_\infty,\|y-z\|_\infty)$. We claim
$$
     P_D(T,\ x\leftrightarrow z)\le C p(d)p(n)^2.                \tag{P3}
$$
Suppose $z$ is closer to $x$ and lies on the bottom side with $d<n/10$. Use the two inner tests and the common outer test from [profile §3](profile.md), with the latter ending at $n/100$ and beginning at $100d$ when this interval is nonempty. Add an arm from $y$ to radius $n/100$ with a disjoint buffer. This gives
$C p(d)^2 p(d,n)p(n)$, which suffices by (N5). As there use trivial bounds for missing tests. For any remaining site at distance at least $n/10$ from both marked points, take three separate arm tests at radius $\lfloor n/1000\rfloor$ with disjoint buffers, allowing clipping by the adjacent free side. The cost is at most $C p(n)^3$. Reflection handles all other sites. Summation gives $E[X_x\mid T]\le C S_j$.

Here are details of the reverse estimate. It is enough to use $z$ on the bottom side to the right of $x$ at distance $d\le n/10^5$, with $d$ larger than an absolute constant. Work in coordinates centered at $x$. The two near sites can each be connected to the square $U$ of radius $d/8$ about $(0,4d)$ with probability at least $c p(d)$. This follows from the landing argument of [profile §2](profile.md) embedded in a free rectangle of width, say, $20d$ and height $8d$, then domain monotonicity.

Take $s$ a dyadic number between $8d$ and $16d$, and $t$ a dyadic number between $n/400$ and $n/200$. Then $t\ge8s$. We need an arm of probability at least $c p(d,n)$ connecting $U$ to a small central target square of radius $n/100$ in $D$. To obtain it, first work under the free half-plane law. Take a witness of $H(s,t)$ having high visits both in $A(s,2s)$ and in $A(t/2,t)$ as in the proofs of (N3)–(N4). Choose the constant $\rho$ small enough that the two low alternatives together cost at most $\tfrac12 p(s,t)$, using (N2). If there is no witness high in both portions, any chosen witness has a low passage at one end. Thus, by pigeonholing over the two lists of disks, for some deterministic pair the probability of a connection between them inside $B_t$ is at least $c p(s,t)$. This increasing event transfers to $D$ by [(3)](collars.md) for a box, since $B_{20t}$ fits there. The inner disk, at height at least $\rho s$ about radius $s$ to $2s$, can be surrounded by an interior circuit and joined down to $U$ by buffered crossings. The outer disk, at height at least $\rho t$ about radius $t/2$ to $t$, can likewise be surrounded and joined up to the central target. The two disks are separated from one another and the respective target squares. All the added chains take a bounded number of crossings with $\rho$ fixed. By FKG the required lower bound follows from (N2).

Join the three connections incident to $U$ by an open circuit around it inside the concentric square of radius $d/2$. Add a connection from $y$ to the central target at cost at least $c p(n)$ in probability, again joining by a surrounding circuit. This yields
$$
  P_D(T,\ x\leftrightarrow z)
     \ge c\,p(d)^2p(d,n)p(n)\ge c'\,p(d)p(n)^2
$$
by (N5). Summing over the chosen sites gives $E[X_x\mid T]\ge c S_j$ for large $j$. Indeed each included dyadic shell contributes at least a constant times $Q_i$ by monotonicity. The omitted highest shells, a fixed number, cost at most a constant times the last included one since $Q_{i+1}\le2Q_i$. The omitted lowest shells have bounded sum while $S_j\ge c(j+1)$ by [(7)](arms.md). Now (P1) proves (P2).
