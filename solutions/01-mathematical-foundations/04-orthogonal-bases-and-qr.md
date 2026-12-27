# 04 · Orthogonal bases and QR · Worked solutions

[Exercises](../../textbook/01-mathematical-foundations/04-orthogonal-bases-and-qr.md#exercises) · [Lab A](../../notebooks/01-mathematical-foundations/01-least-squares.ipynb)

## 1 · Two identities

The first unit vector has coordinates $(1/\sqrt2,1/\sqrt3)^\top$ along the two directions. Rebuilding gives $(1,1,0)^\top/2+(1,-1,1)^\top/3=(5,1,2)^\top/6$. Subtracting the input leaves $(-1,1,2)^\top/6$ with squared length $6/36=1/6$. The retained squared length is $1/2+1/3=5/6$. The product $QQ^\top$ acts on three-dimensional inputs and loses the perpendicular component. The product $Q^\top Q$ recovers both coordinates exactly.

## 2 · Reverse the proof

Let $e_i$ have one in position $i$ and zeros elsewhere. The image $Qe_i=q_i$ has length one by hypothesis. For distinct $i,j$, the input $e_i+e_j$ has squared length two. Its image $q_i+q_j$ has squared length $1+2q_i^\top q_j+1$. Equality forces $q_i^\top q_j=0$ for every distinct pair. Together these conditions give orthonormality.

## 3 · Independent factorization

The first direction is $(1,0,1)^\top/\sqrt2$. The second column has coordinate $2/\sqrt2=\sqrt2$ on it, leaving $(0,2,0)^\top$. Thus

$$
Q=\begin{pmatrix}1/\sqrt2&0\\0&1\\1/\sqrt2&0\end{pmatrix},
\qquad R=\begin{pmatrix}\sqrt2&\sqrt2\\0&2\end{pmatrix}.
$$

Each column of $Q$ has squared length one and their nonzero positions are disjoint. The lower left entry of $R$ is zero. The first reconstructed column is $(1,0,1)^\top$ and the second adds twice the middle unit vector to it, giving $(1,2,1)^\top$.

## 4 · Solve and certify

The coordinates are $((1+5)/\sqrt2,4)^\top=(3\sqrt2,4)^\top$. The bottom row gives $2w_2=4$ and the top gives $w_1+w_2=3$. Thus $w=(1,2)^\top$, giving prediction $(3,4,3)^\top$ and residual $(2,0,-2)^\top$. Both column products are $2-2=0$. The unavoidable squared error is 8.

## 5 · Order matters

The first direction becomes $(1,2,1)^\top/\sqrt6$ with diagonal length $\sqrt6$. The coordinate of the old first column along it is $2/\sqrt6$. Subtracting $(1,2,1)^\top/3$ leaves $(2,-2,2)^\top/3$, whose length is $2/\sqrt3$. The span is unchanged, so the fitted vector remains $(3,4,3)^\top$. Swapping the weights to $(2,1)^\top$ reproduces it. Independence makes this the unique reordered solution.

## 6 · A lost direction

The second projection coefficient becomes $2\sqrt2$. Removing its contribution leaves zero, so forming $q_2$ would divide by zero. The design now predicts $(t,0,t)^\top$ for $t=w_1+2w_2$. Projecting onto the first column gives $t=(1+5)/2=3$. Both $(3,0)^\top$ and $(1,1)^\top$ give prediction $(3,0,3)^\top$. Its residual $(2,-4,-2)^\top$ is perpendicular to both columns.

## 7 · Classical versus modified

Write the columns as $(1,\delta,0,0)^\top,(1,0,\delta,0)^\top,(1,0,0,\delta)^\top$. With the first length rounded to one, the first removal leaves the second direction $q_2=(0,-1,1,0)^\top/\sqrt2$. Its dot product with the original third column is zero. Classical Gram–Schmidt therefore normalizes $(0,-\delta,0,\delta)^\top$, giving $q_3=(0,-1,0,1)^\top/\sqrt2$. The product $q_2^\top q_3=1/2$ contributes twice to the squared Frobenius error, giving at least $\sqrt{1/2}$ up to rounding.

The modified product uses the current remainder and gives $\delta/\sqrt2$. Subtracting that multiple of $q_2$ leaves $(0,-\delta/2,-\delta/2,\delta)^\top$. It has zero dot product with $q_2$ in this calculation. Small components along the rounded first direction can survive.

## 8 · Back substitution

The last row gives $w_3=4/4=1$. The middle row has known contribution 2, so $w_2=(8-2)/3=2$. In the first row the known contribution is $2-1=1$, so $w_1=(1-1)/2=0$.

```python
from pathlib import Path
from runpy import run_path
import numpy as np

here = Path.cwd()
path = Path("implementations/01-mathematical-foundations/qr.py")
solve = run_path(str(next(p / path for p in (here, *here.parents)
                          if (p / path).is_file())))["back_substitute"]
R = np.array([[2., 1., -1.], [0., 3., 2.], [0., 0., 4.]])
c = np.array([1., 8., 4.])
assert solve(R, c) == [0., 2., 1.]
np.testing.assert_allclose(solve(R, c), np.linalg.solve(R, c), atol=1e-12)
```

## 9 · Signs

Negate both entries in row one of $R$, giving $(-\sqrt2,-\sqrt2)$. Each contribution from the first direction now contains two sign changes. Also the first target coordinate becomes $-2\sqrt2$, so the first equation is simply multiplied by $-1$. The weights stay $(1,1)^\top$ and the prediction stays $(3,1,1)^\top$. A library can return either sign convention while representing the same factorization.

## 10 · Scale and rank

The second length $10^{-18}$ is below the cutoff $2\epsilon\approx4.44\times10^{-16}$ because the largest column length is one. The implementation refuses. Both diagonal entries are nonzero, so the exact matrix is invertible. Multiplying the second column by $10^{18}$ gives the identity. For weights $u$ on that rescaled design, the original weights are $(u_1,10^{18}u_2)^\top$. Recovering the second weight still magnifies uncertainty in the second target.

## 11 · Experiment

The first prediction must remain 1, so the two weight changes sum to zero. The second must increase by $10^{-6}$, so $\Delta w_2=10^{-6}/\delta$. The two changes are $(-0.01,0.01)^\top$ and $(-100,100)^\top$. The prediction changes by $(0,10^{-6},0)^\top$ in each case. The third residual stays $-1$.

At $10^{-4}$ the normal-equation result can differ slightly because its small pivot comes from subtraction. At $10^{-8}$ the rounded pivot vanishes and the teaching normal solver reports failure. A refusal supplies no weight estimate. The QR solver sees the small component directly and recovers both changes on this axis-aligned example. Even a correct solution can change dramatically under a small score perturbation.

## 12 · Transfer

Factor $X=QR$ once. For each annotator $k$, compute $c_k=Q^\top y_k$ and solve $Rw_k=c_k$. Their fitted score difference is $Q(c_1-c_2)$ with length $\|c_1-c_2\|$. Compare this with the raw score difference and inspect the remaining perpendicular component. If the raw scores differ only along a direction orthogonal to every feature, the fitted scores coincide even though the annotators disagree. Check rubric units, shared prompts and disagreements directly. The projections cannot identify which rubric is correct or establish that a feature causes model behavior.
