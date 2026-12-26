# Reading a grid of symbols using only binary pairs

Take a finite alphabet of symbols $a$, each with a phase $k(a)\in\Gamma=(\mathbb Z/M)^2$, $M\ge7$. Denote the two standard generators by $h,v$. We want increments $h,v$ for the steps east and north. Additional restrictions can exclude ordered symbol pairs $(a,b)$ of **different phases** at a logical displacement $(i,j)$ with $|i|,|j|\le 2M$ and $k(b)-k(a)=ih+jv$.

We describe finite tests of binary pair probabilities imposing these rules. Write $\rho=P(\eta_0=1)>0$ and $p(w)=P(\eta_0=\eta_w=1)$ under a translation-invariant law on the binary lattice.

## 1. Displacements and tests

Enumerate the symbols by $l(a)=1,\ldots,q$. Set
$$
     L=100M,\qquad d_a=L\,10^{l(a)},\qquad D=\max_a d_a,\qquad
     B=100D,\qquad R=10MB .
$$
A sum of three $d$ values determines its multiset of summands, by base ten with no carries. In particular a nonzero difference identifies its ordered endpoints. We call $d_b-d_a$ an arrow $a\to b$, with phase increment $k(b)-k(a)$.

For the following six short steps use the horizontal tolerance $4D$. For each $(i,j)$ in
$$
          (1,0),\ (2,0),\ (3,0),\ (0,1),\ (1,1),\ (1,-1)
$$
consider the window of displacements $(iB+u,j)$ with $|u|\le4D$. Allow exactly those with
$$
 u=d_b-d_a+w,\qquad k(b)-k(a)=ih+jv,\qquad |w|\le |i|+|j|,          \tag{2}
$$
where $w$ is an integer. In particular every allowed displacement in a window identifies a unique arrow, since $d$ values are multiples of $L$ and the phase increment is nonzero. Use these tests.

1. Forbid same-row pairs with $0<|x|\le 3B/4$. Forbid every disallowed displacement within the six windows. A forbidden displacement means $p(w)=0$.
2. In each of the east and north windows, require the sum of $p$ over that window to equal $\rho$.
3. For each additional forbidden symbol pair as above set
$$
             p(iB+d_b-d_a+w,j)=0\qquad (|w|\le4M).                   \tag{3}
$$

All tests use displacements of Euclidean length at most $R$. By translation invariance and countability, all forbidden pairs are absent almost surely everywhere. Given an occupied site, its east and north windows contain at most one occupied site each by the same-row exclusion. The sums in test 2 force exactly one in each, and likewise in the opposite windows by $p(-w)=p(w)$.

## 2. Geometry and horizontal orientation

In any nonempty configuration obeying these conclusions every row consists of a bi-infinite sequence of occupied sites with successive gaps $B+O(D)$. The east successor is the next occupied site since its gap is at most $B+D+1$ and two gaps larger than $3B/4$ cannot fit there. Thus for each east step
$$
                         B-D-1\le\text{gap}\le B+D+1.                 \tag{4}
$$
Each row has a vertical match in both directions. East and north successors commute. In fact the north images of successive sites, each within $D+1$ horizontally of its source, have horizontal separation between $B-3D-3$ and $B+3D+3$. By (4) they are successive in the same order. This gives a grid of occupied sites indexed by $\mathbb Z^2$ after choosing one occupied origin.

The arrows assigned to two successive east steps have to concatenate either in direct or in reverse order. Their differences sum to a single nonzero difference by the $(2,0)$ test. The small errors drop out exactly since they sum to less than $L$ in the comparison. The multiset property of three summands forces cancellation between arrows, and both cancellations would give zero. This also proves the same cancellation rule for any two signed arrows tested by one of the diagonal windows.

The choice of direct or reverse is constant along each row. For example, a switch would give three east arrows
$$
                   a\to b,\quad b\to c,\quad d\to b .
$$
Their sum reduces to $d_b+d_c-d_a-d_d$. The positive phases are $k(a)+h,k(a)+2h$ while the negative phases are both $k(a)$. No cancellation is possible, so this cannot be a single difference by the multiset property, contrary to $(3,0)$. Reversing each arrow without changing their order, and using $-h$ as phase step, covers the other switch. All comparisons have absolute accumulated noise at most six.

Thus on a direct row, the incoming and outgoing arrows at a site are $l\to a$ and $a\to r$. On a reverse row they are $a\to l$ and $r\to a$. Assign symbol $a$ to the site. Always $l\ne r$ by their phases.

## 3. Vertical consistency

Let $u\to w$ be the north arrow from a site carrying $a$ to one carrying $b$. At a direct lower row the incoming east arrow plus the north arrow must form a single difference by $(1,1)$, so $a=u$ or $l=w$. The outgoing east arrow minus the north arrow is tested by $(1,-1)$, so $a=u$ or $r=w$. Hence $a=u$. Reversing the horizontal arrows gives $a=w$ on a reverse lower row. At the upper endpoint use its outgoing east arrow plus the north arrow, and its incoming east arrow minus the north arrow. The same cancellation gives $b=w$ on a direct upper row and $b=u$ on a reverse one.

If two adjacent rows have different orientations, matched sites therefore have identical symbols. Moving east then changes their phases in opposite directions, impossible by commutation and $2h\ne0$. All rows have the same orientation. In the direct case use east and north as the logical steps. In the reverse case use west and south. In both cases phases advance by the required generators. In physical coordinates the steps along a logical path have horizontal displacement given by
$$
                 \varepsilon(iB+d_b-d_a)+w,\qquad
           |w|\le |i|+|j|,\qquad \varepsilon\in\{1,-1\},             \tag{5}
$$
for a shortest grid path from a site labeled $a$ to one labeled $b$ with logical displacement $(i,j)$. The physical vertical displacement is $\varepsilon j$. This follows by telescoping the arrow differences. Thus (3) and symmetry of binary pairs enforce every additional restriction. Positive intensity guarantees that a nonempty configuration exists.

## 4. Checking the tests in the forward direction

A sufficient construction starts from an ordinary symbol array $Y$ satisfying its phase and pair restrictions. Take increasing base positions $S_i$ with increments $B$ or $B+1$ and row shifts $T_j$ with increments zero or one, indexed by all integers. Put one occupied site at
$$
                         (S_i+T_j+d_{Y_{ij}},j)                     \tag{6}
$$
for each $i,j$ and allow a common translation. The spacing, short windows, and successor conditions follow immediately. To verify (3), a displacement being tested must involve the indicated logical column difference $i$. Indeed any other column difference $i'$ gives an error of at least $B|i'-i|$ in the main term, whereas the two endpoint differences and all noises together are bounded by $2D+|i'|+|j|+4M<B|i'-i|$ if $i'\ne i$. For the correct column the noises are smaller than $L/2$, and the nonzero difference therefore identifies the two forbidden symbols. This reasoning also applies to the short windows with tolerance $4D$. Each check in the forward direction requires at most the two symbols at the tested displacement, with the phase rule. Thus the relevant zero probabilities follow already from consistent tables at each separate displacement.
