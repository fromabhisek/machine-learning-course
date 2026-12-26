# 03 · Projection and least squares

[Module map](00-module-map.md) · Mathematical Foundations · **Deep**

**What should we predict when no choice of weights can reproduce all the scores?** Imagine three responses with a recorded feature and a human score. These are invented, unitless numbers. The feature measures deviation from a reference length, so it can be negative.

| Response | Feature | Score |
|---|---:|---:|
| A | −1 | 1 |
| B | 0 | 1 |
| C | 1 | 7 |

## Learning objectives

- Explain how choosing an inner product determines length, perpendicularity and the nearest attainable prediction.
- Derive projection onto a line, then prove existence and uniqueness of the nearest point in a finite-dimensional subspace.
- Derive the normal equations without calculus and fit a line by hand.
- Decide whether the predictions and the coefficients are unique. Implement and check a small solver.
- Separate sensitivity to data changes from arithmetic error and from the quality of the fit.

**Prerequisites.** Revisit [dot products, norms and Cauchy–Schwarz](01-from-numbers-to-vectors.md) and [matrix products, elimination, bases, rank and kernels](02-linear-maps-and-systems.md). We use real column vectors throughout. Run Python blocks in order with Python 3.10 or later and NumPy. The [first part of Lab A](../../notebooks/01-mathematical-foundations/01-least-squares.ipynb) uses the same data.

## Build Your Mental Model

Suppose a rule starts at an intercept $b$ and adds a slope $m$ times the feature. The three predictions must be $b-m,b,b+m$. The middle prediction is always the average of its neighbors. The recorded middle score is 1 and the average of the outer scores is 4. Chapter 02 gives us a verdict. An exact solution is impossible.

**Predict before reading on.** Would you force the rule through both outer scores? That gives $(1,4,7)^\top$. The discrepancies, prediction minus score, are $0,3,0$. Their squares sum to 9. Try lowering all three predictions by one. Now the discrepancies are $-1,2,-1$ and the squares sum to 6. Missing every score can beat matching two perfectly.

Why square? Opposite signs cannot cancel, and doubling a discrepancy quadruples its contribution. That choice makes a single large miss expensive. Absolute errors would give totals 3 and 4 and reverse this comparison. The criterion is a modeling decision. Our job here is to find and certify the best fit **under squared error**.

Think of the scores as one point with three coordinates. Turning either knob, intercept or slope, moves the entire prediction point along an allowed direction. We need the attainable point nearest the score point. First study one knob.

## 3.1 · What counts as perpendicular?

### Spaces, lengths and choices

A **real vector space** is a collection whose elements can be added and multiplied by real scalars while staying in the collection. The operations obey the following rules for vectors $u,v,z$ and scalars $s,t$.

- Addition commutes and associates. There is a zero vector and every vector has an additive inverse.
- Scaling satisfies $1u=u$ and $s(tu)=(st)u$.
- Both distributive rules hold, $s(u+v)=su+sv$ and $(s+t)u=su+tu$.

In $\mathbb R^n$ these follow coordinate by coordinate from real arithmetic. A **subspace** inherits the operations, contains zero and is closed under addition and scaling. The predictions above form one. Adding two prediction triples adds their intercepts and slopes, and scaling a triple scales both knobs. A line that misses the origin fails the zero test.

Those rules alone do not tell us how far apart two vectors are. An **inner product** assigns a real number $\langle u,v\rangle$ to each pair. It is symmetric, linear in each argument when the other is fixed, and positive definite. The last property means $\langle u,u\rangle\geq0$ with equality exactly at $u=0$. For instance, linearity gives $\langle su+tv,z\rangle=s\langle u,z\rangle+t\langle v,z\rangle$.

The **induced norm** is $\|u\|=\sqrt{\langle u,u\rangle}$. Distance is $\|u-v\|$. Zero inner product means **orthogonal**, written $u\perp v$. Even the zero vector is orthogonal to every vector, though it has no angle. Expanding by linearity and symmetry gives

$$
\|u+v\|^2=\|u\|^2+2\langle u,v\rangle+\|v\|^2.
$$

When the cross term vanishes, squared lengths add. This is the Pythagorean theorem in any inner product space. To check that the length really is a norm, positivity follows directly and scaling by $s$ multiplies length by $\sqrt{s^2}=|s|$. For $v\ne0$, expand the nonnegative square $\|u-tv\|^2$ at $t=\langle u,v\rangle/\|v\|^2$. It gives $0\leq\|u\|^2-\langle u,v\rangle^2/\|v\|^2$. Thus $|\langle u,v\rangle|\leq\|u\|\|v\|$, also true for $v=0$. Substitution in the display bounds the square by $(\|u\|+\|v\|)^2$. Taking square roots proves the triangle inequality.

In ordinary coordinates we use the dot product $u^\top v$. Another valid choice in two dimensions is $u_1v_1+4u_2v_2$. It is symmetric and linear in each input, and $u_1^2+4u_2^2$ vanishes only at zero. Now $(1,1)^\top$ and $(1,-1)^\top$ have product $1-4=-3$ instead of zero. A change of measurement can change which fit wins. For the rest of the chapter use ordinary Euclidean distance unless specified.

### One knob

Take a nonzero direction $a$ and a target $y$ of the same dimension. Every candidate on the line through zero has the form $ta$. How much of $y$ lies along $a$? Seek a point $p=t_*a$ whose discrepancy $p-y$ has zero component along $a$. Solving for the knob gives

$$
0=\langle a,t_*a-y\rangle
=t_*\|a\|^2-\langle a,y\rangle,\qquad
t_*=\frac{\langle a,y\rangle}{\|a\|^2}.
$$

The denominator corrects for the length of the chosen direction. Doubling $a$ doubles the numerator and quadruples the denominator. The coefficient halves and the point stays put. If $a=0$, every candidate is zero and the division is undefined.

For $a=(2,1)^\top$ and $y=(1,3)^\top$, the coefficient is $(2+3)/(4+1)=1$. Hence $p=(2,1)^\top$. Why should this perpendicular construction solve a minimization problem?

### Read the right triangle

Keep the target and the blue line fixed. Compare the nearest point p with another candidate q. The diagram distinguishes the error we cannot remove from the extra distance we choose by moving along the line.

![From y at (1,3) an arrow goes to p at (2,1), then turns at a right angle toward q at (4,2) along the line through zero. The dashed side connects y to q.](../../visualizations/01-mathematical-foundations/projection.svg)

*Squared distance to a line. Moving from p to q adds 5 to the unavoidable squared error of 5. The dashed side has squared length 10.*

For any $q=ta$, the trip from $y$ to $q$ splits into $p-y$ and $q-p=(t-t_*)a$. The two legs are orthogonal by construction. Therefore

$$
\|q-y\|^2=\|p-y\|^2+\|q-p\|^2.
$$

Only $q=p$ makes the extra term zero. For the pictured $q=2a$, the legs are $(1,-2)^\top$ and $(2,1)^\top$, with dot product $2-2=0$. The direct difference $(3,-1)^\top$ indeed has squared length 10. This uniquely nearest point is the **orthogonal projection**. To [regenerate the SVG](../../visualizations/01-mathematical-foundations/projection.py), run the linked Python script with NumPy and Matplotlib.

Compute the two dot products, divide once, then scale each coordinate. Here the inputs are short finite lists of equal length and ordinary magnitude.

```python
def inner(u, v):
    return sum(x * z for x, z in zip(u, v, strict=True))

def project_line(a, y, product=inner):
    denominator = product(a, a)
    if denominator == 0:
        raise ValueError("choose a nonzero direction")
    t = product(a, y) / denominator
    return [t * x for x in a]

a, y = [2, 1], [1, 3]
p = project_line(a, y)
assert p == [2, 1] == project_line([4, 2], y)
assert inner([1, -2], a) == 0
assert inner([3, -1], [3, -1]) == 5 + 5

def weighted(u, v):
    return u[0]*v[0] + 4*u[1]*v[1]

assert weighted([1, 1], [1, -1]) == -3
assert project_line(a, y, weighted) == [3.5, 1.75]  # t = 14/8
```

**Pause.** Which number is the coordinate along the chosen basis and which object is the projection? If your projection changes when you double the direction, check whether you divided by the squared length.

## 3.2 · From a line to a subspace

Let $S$ be a subspace of $\mathbb R^n$. Calling $r=p-y$ orthogonal to $S$ means $r^\top s=0$ for every $s$ in $S$. We will prove that for every target $y$ there is exactly one nearest point $p$ in $S$, characterized by this property.

**Sufficiency.** Suppose such a $p$ exists. For every $q$ in $S$, subtraction stays inside $S$, so $q-p$ is perpendicular to $r$. The same squared-distance identity as for the line proves that $p$ wins and every other point loses strictly. The proof never used the dimension of the line.

**Necessity.** Suppose $p$ is nearest. Pick any nonzero direction $s$ in $S$. Moving to $p+ts$ changes squared distance by

$$
\|r+ts\|^2-\|r\|^2=2t s^\top r+t^2s^\top s.
$$

If $s^\top r\ne0$, choose $t=-s^\top r/(s^\top s)$. The change becomes $-(s^\top r)^2/(s^\top s)<0$, contradicting minimality. The zero direction already has zero product. This also gives a practical diagnostic. At $q$ in the diagram the discrepancy is $(3,-1)^\top$. Its dot product with $a$ is 5. The correction $t=-5/5=-1$ moves us back to $p$ and saves 5.

**Existence.** For $S=\{0\}$ choose zero. Otherwise collect a basis of $S$ into a matrix $B$ with $n$ rows and $k$ independent columns. Write $p=Bc$ for a vector of $k$ coordinates $c$. Perpendicularity to each basis column suffices because the inner product distributes over every linear combination. Stacking the $k$ tests gives $B^\top(Bc-y)=0$. Can we always solve it?

For any real matrix $B$, the square matrix $B^\top B$ has exactly the same kernel as $B$. One direction follows by multiplying $Bz=0$ by $B^\top$. Conversely, if $B^\top Bz=0$, multiply on the left by $z^\top$ to get $0=(Bz)^\top Bz=\|Bz\|^2$, forcing $Bz=0$. Our basis has independent columns, so the kernel is trivial. By Chapter 02 the square matrix is invertible. Thus $c=(B^\top B)^{-1}B^\top y$ exists, completing the proof.

The map taking any target to that point is represented by the **projection matrix**

$$
P=B(B^\top B)^{-1}B^\top,\qquad p=Py.
$$

It is $n\times n$. It is symmetric because $B^\top B$ and its inverse are symmetric (transpose the inverse identity). It satisfies $P^2=P$ because a point already in $S$ has distance zero to itself. Any other basis of $S$ gives the same map by uniqueness. For the diagram, $B=a$ as a single column, so $P=\frac15\begin{pmatrix}4&2\\2&1\end{pmatrix}$. Multiplying by $y$ gives $(10,5)^\top/5$.

```python
import numpy as np

B = np.array([[2.], [1.]])
P = B @ np.linalg.solve(B.T @ B, B.T)
assert np.allclose(P, np.array([[4, 2], [2, 1]]) / 5)
assert np.allclose(P @ y, p)
assert np.allclose(P.T, P) and np.allclose(P @ P, P)
```

`solve(A, D)` finds the matrix of solutions to $AC=D$, one per column of $D$. Here we built $P$ to inspect it. To project a single target, solve for its coordinates and multiply by $B$ directly. This avoids storing $n^2$ entries.

## 3.3 · Squared error and the normal equations

### Which space contains the fit?

Take $n$ observations and $d$ features. The **design matrix** $X\in\mathbb R^{n\times d}$ has one row per observation and one column per feature, including a column of ones if we want an intercept. A coefficient vector $w\in\mathbb R^d$ produces $Xw\in\mathbb R^n$. The target vector is $y\in\mathbb R^n$. Write $r=Xw-y$ for the **residual**. Ordinary least squares chooses weights to minimize the sum of squared errors

$$
L(w)=\sum_{i=1}^n r_i^2=\|Xw-y\|^2.
$$

Dividing by $n>0$ gives the mean squared error and preserves the ordering of all fits. The sum has units of score squared if scores carry units.

Our opening problem has two geometries. On paper the graph of score against feature is a line. A discrepancy is a **vertical** difference at a fixed feature value. In the space of prediction triples, the attainable vectors form a plane through zero spanned by $(1,1,1)^\top$ and $(-1,0,1)^\top$. We measure perpendicular distance to **that plane**. Measuring the shortest distance from each plotted data point to the graph would allow the feature coordinate to move and would solve a different problem.

### Test one coefficient at a time

Call column $j$ of $X$ the vector $x_j$. Increasing weight $j$ by $t$ changes the prediction by $tx_j$. By Section 3.2, any nonzero $x_j^\top r$ would let us reduce the error by moving along just that column. Every minimizing choice $\hat w$ must therefore satisfy all $d$ tests. Since row $j$ of $X^\top$ is $x_j^\top$, stacking and rearranging gives the **normal equations** (normal means perpendicular here)

$$
X^\top(X\hat w-y)=0
\quad\Longleftrightarrow\quad
\underbrace{X^\top X}_{d\times d}\hat w
=\underbrace{X^\top y}_{d\times 1}.
$$

In particular an intercept forces residuals to sum to zero. Without the ones direction in the column space that conclusion need not hold.

Could changing two coefficients together still help? Let $h$ be any vector of coefficient changes and $\hat r=X\hat w-y$. If the tests pass, then $(Xh)^\top\hat r=h^\top X^\top\hat r=0$. Expand as before to get the exact certificate

$$
L(\hat w+h)=L(\hat w)+\|Xh\|^2.
$$

This proves global optimality even with dependent columns. It tells us exactly when a change in weights costs nothing.

### Solve the opening problem by hand

Use the first coefficient for the intercept. The two columns have squared lengths $1+1+1=3$ and $1+0+1=2$. Their inner product is $-1+0+1=0$. Dotting them with the scores gives $1+1+7=9$ and $-1+0+7=6$. Thus

$$
X=\begin{pmatrix}1&-1\\1&0\\1&1\end{pmatrix},\quad
y=\begin{pmatrix}1\\1\\7\end{pmatrix},\quad
\begin{pmatrix}3&0\\0&2\end{pmatrix}
\begin{pmatrix}b\\m\end{pmatrix}
=\begin{pmatrix}9\\6\end{pmatrix}.
$$

Divide each row to get $b=m=3$. The predictions are $(0,3,6)^\top$. Check the residual $(-1,2,-1)^\top$ against the columns. The sum is $-1+2-1=0$ and the slope test is $1+0-1=0$. We have certified the error of 6. Moving back to the line through both outer scores means $h=(1,0)^\top$. Its prediction change is three ones, adding exactly 3 to the error.

**Pause.** Why did dividing by two separate numbers work? Our feature values happened to sum to zero. If we recode them as $0,1,2$, the column product becomes 3. The same family of lines is available, but the two equations must now be solved together.

### Implement the calculation

The matrix $G=X^\top X$ is called a **Gram matrix**. Entry $(i,j)$ is the dot product of columns $i$ and $j$. For independent columns and ordinary scales, use this procedure.

1. Check the row counts, rectangular shape and finite entries. Reject more columns than rows because those columns cannot be independent.
2. Form the augmented array $[G\mid X^\top y]$ by dot products.
3. In each remaining column of $G$, swap the remaining row with largest absolute entry in that column into the pivot position. This **partial pivoting** keeps elimination multipliers at most one in magnitude. Stop if the pivot is numerically too small.
4. Subtract multiples of the pivot row to clear entries below it. Solve upward from the last row by subtracting known terms and dividing by the diagonal.
5. Recompute the residual using the original data and check the column tests.

The [plain Python solver](../../implementations/01-mathematical-foundations/least_squares.py) follows those steps. It uses `fsum` for more accurate summation of already rounded products. For example, with the recoded feature the augmented rows are $(3,3,9)$ and $(3,5,15)$. Subtract the first row from the second to get $(0,2,6)$. Back substitution gives slope 3, then intercept $(9-3\cdot3)/3=0$. Changing the origin changed the intercept as expected.

Run this block from anywhere inside the repository. The directory search locates the same solver from a notebook or the project root. `run_path` loads the named function from that file.

```python
from pathlib import Path
from runpy import run_path

here = Path.cwd()
source = Path("implementations/01-mathematical-foundations/least_squares.py")
solver = next(folder / source for folder in (here, *here.parents)
              if (folder / source).is_file())
normal_fit = run_path(str(solver))["normal_fit"]

X = np.array([[1., -1.], [1., 0.], [1., 1.]])
y = np.array([1., 1., 7.])
w = np.array(normal_fit(X, y))
r = X @ w - y
assert np.allclose(w, [3, 3])
assert np.allclose(r, [-1, 2, -1])
assert np.allclose(X.T @ r, 0, atol=1e-12)
assert np.isclose(r @ r, 6)
shifted = X.copy()
shifted[:, 1] += 1
assert np.allclose(normal_fit(shifted, y), [0, 3])
```

NumPy's one-dimensional arrays omit the singleton dimension. Here `X.T @ y` has shape `(2,)`. The next block forms the same system with matrix multiplication, then checks against a routine that accepts the original rectangular problem. Its first return value is a coefficient vector and its third is the number of independent directions retained numerically.

```python
G = X.T @ X
rhs = X.T @ y
assert np.array_equal(G, [[3, 0], [0, 2]])
assert np.array_equal(rhs, [9, 6])
direct = np.linalg.solve(G, rhs)
reference, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
assert rank == 2
np.testing.assert_allclose(w, direct, rtol=1e-12, atol=1e-12)
np.testing.assert_allclose(w, reference, rtol=1e-12, atol=1e-12)
```

A tolerance of $10^{-12}$ leaves room for rounding in these few well-scaled double-precision operations. A test against zero needs an absolute allowance. For larger systems, assess each column product against the sizes of the column and the quantities subtracted to form the residual.

Forming $d^2$ dot products of length $n$ costs on the order of $nd^2$ arithmetic operations. Elimination updates shrinking squares of the array, costing order $d^3$ in total. The system needs order $d^2$ space. Our teaching code also copies order $nd$ input entries. Solving directly avoids computing a whole inverse. For real data prefer a tested least-squares routine accepting $X$ directly. Forming $G$ can destroy information before elimination starts.

## 3.4 · Existence, uniqueness and conditioning

### What is determined by the data?

For any finite real design, the column space is a subspace. Section 3.2 guarantees a unique fitted vector there. By the definition of column space, at least one coefficient vector produces it. This remains true when the score vector lies outside that space or the columns repeat.

From the certificate, a second vector $\hat w+h$ is optimal exactly when $Xh=0$. Thus **weights are unique if and only if the columns are independent** (rank $d$). Having at least as many rows as columns is necessary but insufficient. With the slope feature copied twice, both $(3,3,0)^\top$ and $(3,1,2)^\top$ work. Their difference moves weight between copies without changing predictions. The normal equations still hold, but their matrix has no inverse.

```python
copies = np.column_stack((X, X[:, 1]))
assert np.allclose(copies @ [3, 3, 0], copies @ [3, 1, 2])
assert np.allclose(copies @ [0, -2, 2], 0)
chosen, _, rank, _ = np.linalg.lstsq(copies, y, rcond=None)
assert rank == 2 and np.allclose(copies @ chosen, X @ w)
```

### Almost dependent is different from dependent

**Conditioning** describes how sensitive an answer is to changes in the inputs, even with perfect arithmetic. Consider a positive number $\delta$ and a new design

$$
A=\begin{pmatrix}1&1\\0&\delta\\0&0\end{pmatrix},
\qquad y=\begin{pmatrix}1\\0\\1\end{pmatrix}.
$$

The third score is unreachable. Matching the first two gives weights $(1,0)^\top$. Change only the second score to $\eta$. Row two demands $\delta w_2=\eta$, and row one still demands $w_1+w_2=1$. The weights become $(1-\eta/\delta,\eta/\delta)^\top$. For $\eta=10^{-6}$ and $\delta=10^{-8}$ they jump to $(-99,100)^\top$. The fitted vector changes by just $10^{-6}$ in length and the squared error stays at 1. At $\delta=0$ the second score becomes unreachable too. The division no longer applies.

There is a second effect. In exact arithmetic

$$
A^\top A=\begin{pmatrix}1&1\\1&1+\delta^2\end{pmatrix}.
$$

Elimination leaves a second pivot $\delta^2$. In standard double precision the gap from 1 to the next larger representable number is about $2.22\times10^{-16}$. At $\delta=10^{-8}$, adding $10^{-16}$ to 1 rounds back to 1. Pivoting cannot recover the lost distinction. Our solver rejects pivots no larger than the number of columns times that gap times the largest absolute Gram entry. This scale-dependent warning is a heuristic. A rejection does not prove exact dependence, and passing does not certify accurate weights.

```python
delta, eta = 1e-8, 1e-6
A = np.array([[1., 1.], [0., delta], [0., 0.]])
changed = np.array([1., eta, 1.])
assert (A.T @ A)[1, 1] == 1.0
stable, _, rank, _ = np.linalg.lstsq(A, changed, rcond=None)
assert rank == 2
np.testing.assert_allclose(stable, [-99, 100], atol=1e-6, rtol=0)
assert np.isclose(np.linalg.norm(A @ stable - changed), 1)
```

### Why forming the normal matrix amplifies the problem

For a full-column-rank matrix $A$ with at least one column, let $M$ and $m$ be the largest and smallest lengths of $Az$ over unit inputs $z$. Here we use the extreme value theorem without proof. A continuous real function on a nonempty closed and bounded set in finite-dimensional Euclidean space attains both extremes. The unit sphere includes its boundary and is bounded, and the output length varies continuously because it is built from sums, products and a square root. This is the only existence fact we need from analysis for this argument. Independence gives $m>0$. The **2-norm condition number** $\kappa_2(A)=M/m$ compares the strongest and weakest stretches. Along a weakest direction, a unit coefficient change moves predictions by only $m$. Recovering that change from the predictions can amplify errors by a factor $1/m$. This ratio of stretches describes the design. Sensitivity to a particular perturbation also depends on its direction and the fitting problem.

For $G=A^\top A$, the stretches become $M^2$ and $m^2$. Here is a proof using only dot products. For any unit $z$, Cauchy–Schwarz gives

$$
m^2\le z^\top Gz=\|Az\|^2\le\|Gz\|.
$$

For every unit $u$, $u^\top Gz=(Au)^\top(Az)\le M^2$. Choose $u=Gz/\|Gz\|$ to get $\|Gz\|\le M^2$. The upper bound is attained when $\|Az\|=M$ by the first display.

For the lower bound take a minimizing unit $z$. For any vector $v$ and real $t$, scaling the minimum-stretch inequality gives $\|A(z+tv)\|^2\ge m^2\|z+tv\|^2$. Expand both sides. The constant terms cancel, leaving

$$
2t v^\top(Gz-m^2z)+t^2(\|Av\|^2-m^2\|v\|^2)\ge0.
$$

A nonzero linear coefficient would make this negative for a sufficiently small $t$ of opposite sign. Hence $v^\top(Gz-m^2z)=0$ for all $v$, including $v=Gz-m^2z$. So $Gz=m^2z$ and the lower bound is attained too. Consequently $\kappa_2(A^\top A)=\kappa_2(A)^2$ in exact arithmetic.

For a diagonal matrix scaling the axes by 1 and 0.01, the squared output length on a unit input is $z_1^2+0.0001z_2^2$. It ranges from 0.0001 to 1. The stretch ratio is 100. The normal matrix scales by 1 and 0.0001, giving 10,000.

```python
D = np.diag([1., 0.01])
assert np.isclose(np.linalg.cond(D), 100)
assert np.isclose(np.linalg.cond(D.T @ D), 10_000)
```

In Lab A compare the exact prediction with the condition of the **rounded** Gram matrix. If the smallest direction has already disappeared, a numerical estimate can disagree sharply with the square. At exact dependence the minimum stretch is zero and there is no finite ratio.

## Research check · Can we trust a feature weight?

Suppose a **probe** is a fitted rule that predicts an annotation from numbers recorded inside a language model. Two features may carry almost the same signal. The probe can fit the scores reproducibly while assigning very different weights to each feature across small annotation changes. Exactly zero residual products with all columns certify the least-squares optimum on the observed data. It supplies no causal evidence that the model uses a particular feature for reasoning.

Record feature definitions and units, annotation procedure and duplicated examples. Freeze the feature matrix, perturb the annotations within plausible disagreement, and compare changes in weights and predictions separately. Then evaluate on untouched prompts, keeping variants of each prompt together. A conclusion about performance on these prompts requires those measurements. A claim about a mechanism would additionally require evidence about what happens when the proposed mechanism is changed. No assumptions about randomness or independent noise were needed for the geometric proof.

## Exercises

Work on paper first. In each numerical fit, give the residual with its sign and check the column tests. Use the [worked solutions](../../solutions/01-mathematical-foundations/03-projection-and-least-squares.md) after your attempt.

1. **Space or slice?** Do the triples $(a,b,c)$ satisfying $a+c=2b$ form a subspace? Give a basis for the set. What if the constraint becomes $a+c=2b+1$?
2. **Change the ruler.** Project $(3,0)^\top$ onto the span of $(1,1)^\top$ under the dot product and under the weighted product from 3.1. Check both residuals. Why does the answer move?
3. **Repair a candidate.** In the diagram start at the origin. Derive the best step along $a$ from the change in squared distance. How much is saved? What happens if you step twice as far?
4. **Projection twice.** Build the matrix projecting onto the span of $(1,-1)^\top$. Verify symmetry and idempotence (applying twice has the same effect as once). Find all targets projected to zero.
5. **A tempting shortcut.** For $y=(1,1)^\top$, add its two separate projections onto $(1,0)^\top$ and $(1,1)^\top$. Compare with projection onto their span. Explain the discrepancy and prove when an orthogonal basis makes the shortcut valid.
6. **Independent line fit.** With feature values $0,1,2$ and scores $2,2,5$, solve for intercept and slope by hand. Compare with the constant prediction 3 using the squared-distance decomposition.
7. **Proof from scratch.** Without assuming independence, change one weight at a time to derive the normal equations. Prove their sufficiency. State the exact condition for unique weights and explain why a solution exists even with a zero design.
8. **Missing intercept.** Fit one column $(1,2)^\top$ to $(2,1)^\top$. Is the residual sum zero? Would a nonzero sum alone diagnose a solver bug?
9. **A wide system.** Take rows $(1,0,1)$ and $(0,1,1)$ with target $(2,3)^\top$. List every optimal vector, then find the shortest by completing the square. Why must the teaching solver refuse this input?
10. **Check the implementation.** Use rows $(1,4),(1,5),(1,6)$ with target $(1,1,7)^\top$. Predict the first pivot row, trace elimination, then compare the Python solver with NumPy. Which result from the opening problem survives recoding?
11. **Separate two effects.** In 3.4 take $\delta=10^{-4}$ then $10^{-8}$ and keep $\eta=10^{-6}$. Predict changes in weights, fit and squared error relative to the original target fit for each design. Compare the rounded second pivots in Lab A. Explain any solver rejection.
12. **Transfer.** Two probe features are identical on all training prompts. On a new prompt they take values 1 and 0. Show how equally optimal training fits can disagree there. Design a check before presenting a feature as evidence of model reasoning.

## Revision sheet and glossary

| Term | Recall without notes |
|---|---|
| Inner product and induced norm | A symmetric, bilinear, positive-definite pairing defines length by the square root of the self-product. |
| Orthogonal projection | The unique nearest point in a subspace. The discrepancy is perpendicular to every direction in it. |
| Design and residual | Rows record examples. Columns span possible fits. Subtract the target from the prediction. |
| Gram matrix and normal equations | Pairwise column products form $X^\top X$. Test $X^\top r=0$ to certify a fit in exact arithmetic. |
| Kernel | Changes in weights invisible to the design. Only a trivial kernel gives unique weights. |
| Conditioning | Compare largest and smallest stretches. The ratio squares on forming the full-rank normal matrix. |

**Reconstruct the argument.** Start with a disputed fit. Try a step along one column. If no column helps, decompose the cost of an arbitrary step. Identify all ties. Finally ask what rounding might have changed before the solve.

### Mastery checklist

- [ ] I can explain why the graph is a line while the attainable predictions form a plane.
- [ ] I can derive the one-direction formula and prove existence and uniqueness of subspace projection.
- [ ] I can recover the normal equations, solve a new example and verify it without relying on solver output.
- [ ] I can implement the pivoted solve and explain why its diagnostic can fire at full rank.
- [ ] I can produce two optimal weight vectors, specify where their predictions agree and demonstrate where they differ.
- [ ] I can report the results of Lab A separately for residuals, weight changes and numerical failure, and state a research claim the fit cannot justify.
