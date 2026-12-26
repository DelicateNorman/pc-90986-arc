---
title: "A single regular arc forces finite stopping of the string with dry friction"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90986"
---

# Result

Use the setting of [PC-90986](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/). The string has fixed ends at $0,L$, wave speed one, $u_0\in H^1_0$ and $u'_0,u_1\in L^\infty$. Its energy solution satisfies
$$
 v=u_t,\qquad u_{tt}-u_{xx}=-f,\qquad f\in{\rm Sgn}(v)
$$
with the full graph $[-1,1]$ at zero. Use odd extensions of $u,v,f$ of period $P=2L$, and let $w=u'_0+u_1$ on that circle. In particular the slope is extended evenly.

**Theorem.** The string stops in finite time if on **any one nonempty open arc** the distributional derivative satisfies
$$
                     Dw\le K\,ds\quad\text{or}\quad -Dw\le K\,ds
$$
for some finite $K$. The behavior on the complement is unrestricted subject to the given boundedness.

In fact it suffices that the set $G$ of eventually regular labels defined below is nonempty. The argument uses our [earlier note, Sections 2–6](https://github.com/DelicateNorman/pc-90986/blob/d55d548f075431d513900f7df70ad72d3ff9b941/submission/proof.md) [1], especially its uniform convergence and restriction on the equilibrium. The present proof treats even the case when the initially irregular labels of Theorem 3 in [1] have **every** difference on the circle. The main new observation is that an entire band of characteristic graphs carries constant energy relative to the limiting state. We estimate this energy using future dissipation and obtain a contradiction.

For example let $w$ vanish on an arbitrarily short arc and take values $+1,-1$ on the complement, each on half its measure and both on sets of positive measure in every open subarc there. Such a partition exists by placing disjoint compact nowhere dense sets of positive measure for both signs in each of a countable base of intervals, with the total assigned to either sign smaller than half the available measure, and then dividing the remainder. Its zero mean gives admissible data by taking even and odd parts and integrating the slope from zero. On every complementary subarc there is infinite variation. The previous missing-difference hypothesis on the data [1] fails for an initial zero arc of length less than $L$.

# Input from the earlier note

Write $s=t+x$, $r=t-x$, and $A(s,r)=2(u_x+v)(t,x)$, so $A(r,s)=2(u_x-v)(t,x)$. The functions $A(s,\cdot)$ on good rays (a periodic full-measure set of first labels) are 1-Lipschitz and satisfy
$$
       A_r(s,r)\in-{\rm Sgn}(A(s,r)-A(r,s)).
$$
Regular labels are those having a bounded open interval about them on which $A(\cdot,r)$ is 1-Lipschitz on good labels for all sufficiently large $r$. Their set $G$ is periodic modulo $P$. On any compact subset of $G$ modulo $P$ the estimate holds on neighborhoods of uniform size once the physical time is sufficiently large, by a finite cover and $A(s+P,r-P)=A(s,r)$.

We use the following conclusions of [1], Sections 3–6.

* A one-sided bound on an arc as in our theorem gives $G\ne\varnothing$.
* There is a fixed-end equilibrium $U$ with $|U''|\le1$, extended oddly. With $e=u-U$ we have
$$
     \|e_x(t)\|_\infty+\|v(t)\|_\infty\longrightarrow0.
$$
In particular $e$ tends uniformly to zero and both $A(s,r)$ and $A(r,s)$ on good rays converge uniformly on late tails to $g(s-r)=2U'((s-r)/2)$.
* If $G\ne\varnothing$ and the string does not stop, there is an integer $n\ge1$ such that with $h=L/n$, $G$ is invariant under translation by $2h$ and
$$
         U''(x)=\sigma_j\in\{-1,1\}\qquad (jh<x<(j+1)h)
$$
almost everywhere. This follows from [1], Section 6, using the invariance of the complement of $G$ under the finite group found there. The argument there only needs $G\ne\varnothing$ once the size bound on $n$ is dropped.

Assume this last situation for a contradiction. Work throughout on the full periodic extension. Write $\sigma(x)=\sigma_j$ in cell $j$, with indices modulo $2n$. Then
$$
       q=e_{tt}-e_{xx}=\sigma-f,\qquad
       \sigma q\ge0,\qquad vq=-2(\sigma v)_-,                     \tag{1}
$$
where $z_-=\max(0,-z)$. The signs cannot all coincide, by oddness of $U''$. The solution is locally Lipschitz in spacetime by the bounded data and characteristic formula.

# A band without dissipation

Use the triangular function and the graphs
$$
         D(x)={\rm dist}(x,2h\mathbb Z),\qquad t=p+D(x).
$$
There are intervals $I=(b,b+d)$ of fixed length $d>0$ with $b$ arbitrarily large such that
$$
        \sigma v\ge0\qquad\text{a.e. where } t-D(x)\in I .          \tag{2}
$$

To prove this, take a short interval compactly contained in $G$, translated by arbitrarily large multiples of $P$, for $I$. In each even cell the label $r=t-x$ is $p$ modulo $2h$, and in each odd cell $s=t+x$ is $p$ modulo $2h$. Thus one of the two labels always belongs modulo $P$ to a fixed compact subset of $G$. Near either edge of a cell **both** do, after slightly enlarging that compact set, since $s-r=2x$ is then close to a multiple of $2h$.

We detail the sign argument to include points arbitrarily close to the edges. Negate the solution if necessary so the cell under consideration has $\sigma=1$. There
$$
     R=A(s,r)-g(s-r),\quad Q=A(r,s)-g(s-r),\qquad
     R-Q=4v,\quad R_r=q,\quad Q_s=-q .
$$
Choose $\ell>0$ small, independent of $b$, so the regular label admits the preceding interval of length $\ell$ with the eventual 1-Lipschitz estimate. We may ensure that this interval stays in the same cell when varying that coordinate and fixing the other. Indeed decreasing $s$ moves left, decreasing $r$ moves right, and near the edges either is available, so we choose the direction into the cell.

For example if $s$ is varied, the pursuer $A(r,\cdot)$ has the 1-Lipschitz target $A(\cdot,r)$ on that segment (using the continuous extension). They remain together after any meeting, since the absolute difference cannot increase when positive. If $Q>R$ at the end, the strict inequality holds throughout, so $Q_s=-2$ almost everywhere along the segment. This contradicts uniform smallness at late times. When varying $r$ the same reasoning gives $R_r=2$ if the final $Q>R$, again impossible. This proves (2) using good labels and almost-everywhere transport along rays.

Define the energy on a graph by
$$
 M_p(x)=(e_x+D'(x)v)(p+D(x),x),\qquad
 F(p)=\tfrac12\int_0^P M_p(x)^2\,dx .
$$
We use almost every $p$, with all traces interpreted by slicing. In particular $M_p$ is the derivative of $x\mapsto e(p+D(x),x)$. Local conservation
$$
 \partial_t[(e_x^2+v^2)/2]-\partial_x(e_x v)=vq
$$
holds in distributions, for instance by convolution of the linear equation and local $L^2$ convergence. Testing with functions of $t-D(x)$ gives $F'(p)=\int_0^P(vq)(p+D(x),x)\,dx$, since $|D'|=1$ almost everywhere. These Lipschitz tests follow by approximation. By (1), (2) and convergence,
$$
 F(p)=2\int_0^P\int_{p+D(x)}^\infty(\sigma(x)v(t,x))_-\,dt\,dx
       =:F \quad\text{for a.e. }p\in I .                           \tag{3}
$$
In particular this energy is constant on the whole band. All constants $C$ below are independent of $b$ and of $F$.

# Future dissipation controls displacement

We show, for almost every $p\in I$, that
$$
 \int_0^P |e(p+D(x),x)|\,dx
       +\int_0^P\int_{p+D(x)}^\infty |v(t,x)|\,dt\,dx \le C F.     \tag{4}
$$
For $H(x)=\int_{p+D(x)}^\infty(\sigma(x)v(t,x))_-\,dt$ we have
$$
          \sigma(x)e(t,x)\le H(x)\qquad(t\ge p+D(x))
$$
for almost every $x$, by convergence and time integration. It remains to control the negative part on the graph. We give a weighted version of the wave identity used in [1], Section 8.

**Weights.** In each maximal run of $m$ consecutive equal signs in the cyclic list, put
$$
      w_j=1+(i-1)(m-i)/(2n)^2
$$
at its $i$th position, $1\le i\le m$. Opposite neighbors have equal weights, both one. Moreover
$$
 \lambda_j=\sigma_j(\sigma_{j-1}w_{j-1}+\sigma_{j+1}w_{j+1})
                       \le(2-\kappa)w_j,\qquad \kappa=1/(2n)^2.  \tag{5}
$$
In the interior of a run, $2w_j-\lambda_j=2/(2n)^2$. This gives (5) since $w_j\le2$. At a run end the opposite neighbor improves the inequality, directly from the formula, also for a singleton.

**Wave identity.** For $0<a<h$ put $x_j(a)=jh+a$ for even $j$, $(j+1)h-a$ for odd $j$. Thus $D(x_j(a))=a$ and $x_j(a)\pm h=x_{j\pm1}(h-a)$. The identity
$$
 e(t+h,x)+e(t-h,x)-e(t,x-h)-e(t,x+h)
       =\tfrac12\int_{-h}^h\int_{x-h+|r|}^{x+h-|r|}q(t+r,y)\,dy\,dr
                                                                    \tag{6}
$$
follows from the forward and backward wave formulas. It holds pointwise for $t>h$ by continuity, also by mollifying the linear equation. Sum (6) at the $x_j(a)$ with weights $w_j\sigma_j$. The right side is nonnegative. Indeed for any radius below $h$ and $y$ in a given cell, only that cell and its immediate neighbors can contribute after periodization. Each neighboring point has its reflection in the shared edge in the given cell, strictly closer to $y$. Both neighbors cannot occur together since their points are $2h$ apart. An opposite neighbor is canceled by the equal weight of the point in the given cell, and a same-sign neighbor helps, by (1). The slice $r=0$ is null and needs no pointwise sign claim. This reasoning uses the line with the full periodic list of centers and also applies when $n=1$.

**A finite recurrence.** For fixed $a$ put $a_k=a$ for even $k$ and $a_k=h-a$ for odd $k$. Write
$$
 \begin{aligned}
  z_{kj}&=-\sigma_j e(p+a+kh,x_j(a_k)),\qquad
  Y_k=\sum_j w_j z_{kj},\\
  B_a&=\sum_j [H(x_j(a))+H(x_j(h-a))].
 \end{aligned}
$$
For almost every $a$ and all $k\ge0$ we have $z_{kj}\ge-H(x_j(a_k))$, since $a+kh\ge a_k$. By (6) centered at time $p+a+(k+1)h$ and positions $x_j(a_k)$,
$$
       Y_k+Y_{k+2}\le\sum_j \lambda_j z_{k+1,j}
                    \le(2-\kappa)Y_{k+1}+C B_a .                  \tag{7}
$$
Here the last step uses (5) and the lower bounds, which also give $Y_k\ge-C B_a$.

Choose an integer $m\ge2$ with $2\cos(\pi/m)\ge2-\kappa$. Multiply (7) for $k=0,\ldots,m-2$ by $\sin((k+1)\pi/m)$ and sum. The endpoint terms are $\sin(\pi/m)(Y_0+Y_m)$, and the interior terms on bringing $(2-\kappa)Y_{k+1}$ to the left have nonnegative coefficients. The lower bounds give $Y_0\le C B_a$, hence $\sum_j |z_{0j}|\le C B_a$. Integrate in $a$ and use $\int_0^h B_a\,da=2\int_0^P H=F$ by (3). This proves the displacement bound in (4). The velocity bound follows since the time integral of $|v|$ at each such $x$ is $2H(x)-\sigma(x)e(p+D(x),x)$.

# Recovering the energy on the band

Integration in $p$ and use of (4) from an earlier slice give
$$
 \int_I\int_0^P(|e|+|v|)(p+D(x),x)\,dx\,dp\le CF .                 \tag{8}
$$
For the velocity part one can let the earlier slice decrease to $b$.

Write $E_p(x)=e(p+D(x),x)$ and $N_p(x)=(e_x-D'v)(p+D(x),x)$. Within each cell, for almost every $p$,
$$
      E_p'=M_p,\qquad N_p'=-q(p+D(x),x),\qquad
      |M_p-N_p|=2|v(p+D(x),x)|.
$$
The middle identity follows distributionally on each affine piece of $D$ by transport and slicing. Thus on a cell $[l,r]$,
$$
   Z(x)=\sigma_j\left(E_p(l)+\int_l^x N_p(y)\,dy\right)
$$
is concave and differs uniformly from $\sigma_j E_p(x)$ by at most $2\int_l^r |v(p+D(y),y)|\,dy$.

For a concave function on a fixed interval the positive parts at either endpoint and the positive maximum are bounded by $C\int |Z|$. For instance from a maximum take the longer side and a point in its last half where $|Z|$ is at most four times the mean absolute value on the whole interval. Integrate the chord to that point. Also the total variation is at most twice the positive maximum plus the absolute values at both endpoints. It follows, writing $T(p)=\int_0^P (|E_p(x)|+|v(p+D(x),x)|)\,dx$, that
$$
 \begin{aligned}
   \sigma_j E_p(l),\,\sigma_j E_p(r)&\le C T(p),\\
   \int_l^r |M_p|\,dx&\le C\big(T(p)+|E_p(l)|+|E_p(r)|\big).
 \end{aligned}\tag{9}
$$
We explain why the absolute values at mesh points are controlled on $J=(b+d/2,b+3d/4)$.

At a mesh point $x_0$ with opposite signs on the two sides, (9) already gives $|E_p(x_0)|\le CT(p)$. If both signs are the same, say $\sigma_*$, we still need a lower bound for $\sigma_* E_p(x_0)$. On the line $x=x_0$ this signed displacement is nondecreasing in time in the band by (2), first on nearby lines almost everywhere and then by continuity. Choose a smooth nonnegative time average $\chi$ of integral one supported where $t-D(x_0)\in(b+d/8,b+d/4)$, using a fixed translate of a single test. Take a fixed small interval around $x_0$ inside the two cells on which the support stays in the band. There
$$
 V(x)=\int\chi(t)\sigma_* e(t,x)\,dt,\qquad
 V''\le W(x)=\int\chi''(t)\sigma_* e(t,x)\,dt
$$
in distributions by (1). Both $\|V\|_1$ and $\|W\|_1$ are at most $CF$ by (8). Subtract from $V$ a double primitive of $W$ based at the left endpoint, of sup norm at most $CF$. The result is concave and has absolute integral at most $CF$. Its value at the center is bounded below by its average, so $V(x_0)\ge-CF$. Time monotonicity gives $\sigma_* E_p(x_0)\ge-CF$ on $J$.

Consequently (8), (9) give $\int_J\int_0^P |M_p|\,dx\,dp\le CF$. But by (3),
$$
   2|J| F=\int_J\int_0^P M_p^2\,dx\,dp
       \le C F\sup_{t\ge b}(\|e_x(t)\|_\infty+\|v(t)\|_\infty).
$$
Since $|J|=d/4$ is fixed, this forces $F=0$ for a sufficiently late band. By (4) the velocity then vanishes almost everywhere after the graph and hence at every later time in $L^2$ by continuity. This contradicts nonstopping and proves the theorem.

# Scope and sources

The remaining question of Haraux [2] concerns bounded data without even one regular arc. A bounded function can fail both one-sided derivative bounds in every interval, as in the partition example with the initial zero arc omitted. The present proof does not show that a regular arc eventually forms for such data, and gives no uniform stopping time as the arc shrinks.

1. X. Zhang and Z. Cui, [Finite stopping for a dry-friction string from a missing difference](https://github.com/DelicateNorman/pc-90986/blob/d55d548f075431d513900f7df70ad72d3ff9b941/submission/proof.md), [submission 9706](https://github.com/OpenRSI-Foundation/physics-commons/issues/9706), Sections 2–6 and 8. Earlier partial results in [proposal 8862](https://github.com/OpenRSI-Foundation/physics-commons/issues/8862) and [Y. Soga, submission 9615](https://github.com/OpenRSI-Foundation/physics-commons/issues/9615) are discussed there.
2. A. Haraux, [A sharp lower bound for the stopping time of the string with dry friction](https://arxiv.org/abs/2612.22629), Theorem 1 and Remark 3.
