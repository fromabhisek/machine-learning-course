# 03 · Projection and least squares · Worked solutions

[Return to the exercises](../../textbook/01-mathematical-foundations/03-projection-and-least-squares.md#exercises) · [Lab A](../../notebooks/01-mathematical-foundations/01-least-squares.ipynb)

## 1 · Space or slice?

Every triple satisfying the first constraint has the form $(b-t,b,b+t)^\top$ with $t=c-b$. Conversely each such triple satisfies the constraint. This is the span of $(1,1,1)^\top$ and $(-1,0,1)^\top$, hence a subspace. The middle coordinate pins down $b$ and the last then fixes $t$, so the coordinates are unique and these vectors form a basis. The shifted constraint excludes the zero triple.

## 2 · Change the ruler

For direction $a=(1,1)^\top$, the ordinary coefficient is $3/2$. The residual is $(-3/2,3/2)^\top$, whose coordinates sum to zero. Under the weighted product the coefficient is $3/(1+4)=3/5$. The residual $(-12/5,3/5)^\top$ passes the weighted test $-12/5+4(3/5)=0$. The second discrepancy costs four times as much per squared unit, pulling the common prediction closer to zero.

## 3 · Repair a candidate

At zero the residual is $(-1,-3)^\top$. Its product with $a$ is $-5$. The change in squared error is $-10t+5t^2=5(t-1)^2-5$. The best step is 1, saving 5 from the original 10. It leaves $(1,-2)^\top$, perpendicular to $a$. At 2 we are equally far past the optimum as we started short of it. The residual is $(3,-1)^\top$ and the error is again 10.

## 4 · Projection twice

The outer product of the direction with itself divided by its squared length gives

$$
P=\tfrac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

Reflection across the diagonal leaves the entries unchanged. Squaring the integer matrix gives rows $(2,-2)$ and $(-2,2)$, so including the factor $1/4$ yields $P^2=P$. Both output coordinates vanish exactly when the two input coordinates coincide. The kernel is the span of $(1,1)^\top$.

## 5 · A tempting shortcut

The separate feet are $(1,0)^\top$ and $(1,1)^\top$. Their sum $(2,1)^\top$ leaves residual $(1,0)^\top$, which fails the first column test. The target already belongs to the span, so its true projection is itself. Both lines include a contribution in the first coordinate and the separate fits interfere.

For a pairwise orthogonal basis $a_1,\ldots,a_k$, set $p=\sum_i a_i(a_i^\top y)/(a_i^\top a_i)$. Dotting with $a_j$ removes every term except the one with index $j$. The denominator cancels, giving $a_j^\top p=a_j^\top y$. Hence $p$ lies in the span and its residual is orthogonal to the span, which proves optimality.

## 6 · Independent line fit

Column products give $3b+3m=9$ and $3b+5m=12$. Subtract to obtain $2m=3$, then $b=3-m=1.5$. The predictions $(1.5,3,4.5)^\top$ leave $(-0.5,1,-0.5)^\top$. Sum and feature product are both zero. Squared error is $0.25+1+0.25=1.5$. The constant candidate moves predictions by $(1.5,0,-1.5)^\top$, adding $2(1.5)^2=4.5$. Its residual $(1,1,-2)^\top$ gives the expected total of 6.

## 7 · Proof from scratch

For column $x_j$ the cost change is $2t x_j^\top r+t^2\|x_j\|^2$. If the column is nonzero, $t=-x_j^\top r/\|x_j\|^2$ saves $(x_j^\top r)^2/\|x_j\|^2$. At a minimum this must be zero. A zero column automatically passes. Stacking gives $X^\top Xw=X^\top y$. Conversely for a solution and any change $h$, the cross term $2h^\top X^\top r$ vanishes. The cost rises by $\|Xh\|^2$, so equality is possible exactly for kernel changes. A minimizing vector exists by projection onto the column space and is unique exactly at full column rank. When $X=0$, every weight produces zero, every residual is $-y$ and every weight minimizes the same constant cost.

## 8 · Missing intercept

The coefficient is $(2+2)/(1+4)=4/5$. The residual is $(-6/5,3/5)^\top$. It sums to $-3/5$ but passes the required test $-6/5+2(3/5)=0$. The ones vector is outside this column space, so a nonzero sum is compatible with an exact least-squares solve.

## 9 · A wide system

Set the third weight to $t$. The first two must be $2-t$ and $3-t$ to give zero residual, which is attainable and passes both row predictions and all three column tests. The squared weight length is

$$
(2-t)^2+(3-t)^2+t^2=3(t-5/3)^2+14/3.
$$

The shortest choice is $(1/3,4/3,5/3)^\top$. The third column equals the sum of the first two. The teaching solver requires independent columns and has no rule for choosing among tied weights.

## 10 · Check the implementation

The augmented rows are $(3,15,9)$ and $(15,77,51)$ since $4+5+42=51$. Pivot on 15 by swapping. Subtract $1/5$ of the new first row from the second. The remaining row is $(0,-2/5,-6/5)$. This gives $m=3$ and $b=(51-77\cdot3)/15=-12$. The new feature is the old one plus 5, so $-12+3(x+5)=3+3x$. Predictions, slope and residual $(-1,2,-1)^\top$ survive. The column tests give zero by summation and $-4+10-6=0$.

```python
from pathlib import Path
from runpy import run_path
import numpy as np

here = Path.cwd()
path = Path("implementations/01-mathematical-foundations/least_squares.py")
fit = run_path(str(next(p / path for p in (here, *here.parents)
                        if (p / path).is_file())))["normal_fit"]
X = np.array([[1., 4.], [1., 5.], [1., 6.]])
y = np.array([1., 1., 7.])
for w in (fit(X, y), np.linalg.lstsq(X, y, rcond=None)[0]):
    np.testing.assert_allclose(w, [-12, 3], rtol=0, atol=1e-12)
    np.testing.assert_allclose(X.T @ (X @ w - y), 0, atol=1e-12)
```

## 11 · Separate two effects

The baseline weights are $(1,0)^\top$. The change is $(-\eta/\delta,\eta/\delta)^\top$, first $(-0.01,0.01)^\top$ and then $(-100,100)^\top$. In both cases the prediction change is $(0,10^{-6},0)^\top$. Each fit against its own target leaves $(0,0,-1)^\top$, orthogonal to both columns, with squared error 1. The ideal second pivots are $10^{-8}$ and $10^{-16}$. Double precision retains approximately the first and rounds the second to zero in the subtraction $(1+\delta^2)-1$. The rejection concerns information lost in the Gram matrix. The original columns remain independent.

## 12 · Transfer

Let $s$ be an optimal total coefficient on the two identical training columns, keeping any other weights fixed. Splits $(s,0)$ and $(s-1,1)$ have identical training predictions for every $s$. At $(1,0)$ their contributions are $s$ and $s-1$. Even training agreement to every decimal cannot distinguish them. Collect separate prompts on which the features vary independently, keep prompt families disjoint across fitting and evaluation, and compare predictions under alternate splits and annotation perturbations. Report the disagreements. A causal claim about reasoning still needs a controlled intervention and checks for other changes it induces.
