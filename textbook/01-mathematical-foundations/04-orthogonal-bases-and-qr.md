# 04 · Orthogonal bases and QR

[Module map](00-module-map.md) · Mathematical Foundations · **Deep**

**How can we keep a small difference between two features visible long enough to fit a model?** Suppose two measurements of a model agree on almost every prompt. A tiny difference on one prompt might be the only information distinguishing their effects on a fitted score. In Chapter 03 we saw that forming the normal equations can erase that difference.

## Learning objectives

- Read coordinates in an orthonormal basis and prove which lengths the coordinate map preserves.
- Build a basis by hand using Gram–Schmidt. Explain why the classical and modified algorithms can disagree on a computer.
- Factor a tall matrix into thin $Q$ and triangular $R$ and prove the factorization works.
- Derive and implement the triangular least-squares solve, then check it against a library.
- Distinguish inaccurate reconstruction, loss of orthogonality and sensitivity of the underlying fit.

**Prerequisites.** Revisit [length and dot product](01-from-numbers-to-vectors.md), [column independence, shape and triangular systems](02-linear-maps-and-systems.md) and [orthogonal projection and conditioning](03-projection-and-least-squares.md). Use real column vectors and ordinary Euclidean distance. Run the examples in order inside this repository with Python 3.10 or later and NumPy. Continue [Lab A](../../notebooks/01-mathematical-foundations/01-least-squares.ipynb) after the hand calculation.

## Build Your Mental Model

Consider the same two feature columns as in Chapter 03. Here $\delta$ is a small positive number.

$$
x_1=(1,0,0)^\top,\qquad x_2=(1,\delta,0)^\top.
$$

**Predict.** Which calculation would you trust more to reveal the size of the new direction when $\delta=10^{-8}$?

1. Measure the squared length of $x_2$, subtract the squared length of $x_1$, then take a square root.
2. Subtract the shared part from $x_2$ first, then measure what remains.

Here the shared part is exactly $x_1$. The first route gives $\sqrt{(1+\delta^2)-1}$. The second gives the length of $(0,\delta,0)^\top$. Both give $\delta$ in exact arithmetic. In ordinary double precision, $1+10^{-16}$ rounds to 1. The first route returns zero. The second still has the separate entry $10^{-8}$.

```python
import numpy as np

delta = 1e-8
a = np.array([1., 0., 0.])
b = np.array([1., delta, 0.])
assert np.sqrt((b @ b) - (a @ a)) == 0
assert np.linalg.norm(b - a) == delta
```

The first calculation works mathematically here because the shared and remaining parts are perpendicular. In general we must find the shared part first. The plan is to keep a list of mutually perpendicular unit directions, remove the parts each new feature shares with that list, and record everything removed. Those records will let us translate back to the original features. Subtraction can itself lose precision, so we will test this plan.

## 4.1 · Orthonormal coordinates

### A ruler for each independent direction

An **orthogonal** family of nonzero vectors has zero dot product between different members. An **orthonormal** family also has length one for every member. Let $Q$ have $d$ such columns $q_1,\ldots,q_d$ in $\mathbb R^n$. Entry $(i,j)$ of $Q^\top Q$ is $q_i^\top q_j$. The diagonal is one and every other entry is zero. In matrix form,

$$
Q^\top Q=I_d.
$$

Here $I_d$ is the $d$ by $d$ identity. If $Qz=0$, multiplying by $Q^\top$ gives $z=0$. The columns are independent, so they form a basis of their span. For a point $p=Qz$ in that span, $Q^\top p=z$. Each coordinate is just a dot product. There is no division by a squared length because every such length is one.

For a concrete pair use

$$
q_1=\frac{(1,1,0)^\top}{\sqrt2},\qquad
q_2=\frac{(1,-1,1)^\top}{\sqrt3}.
$$

The numerator of their dot product is $1-1+0=0$. Their squared lengths are $2/2$ and $3/3$. The coordinates $(\sqrt2,\sqrt3)^\top$ build the vector $(1,1,0)^\top+(1,-1,1)^\top=(2,0,1)^\top$. Read the coordinates back by taking dot products. They give $2/\sqrt2=\sqrt2$ and $3/\sqrt3=\sqrt3$.

### Proof · Building a vector preserves lengths

For all $u,v\in\mathbb R^d$, associativity gives

$$
(Qu)^\top(Qv)=u^\top Q^\top Qv=u^\top v.
$$

Taking $u=v$ and square roots proves $\|Qv\|=\|v\|$. Applying this to a difference proves distance preservation. The example above checks out. The squared length in coordinates is $2+3=5$, and in the original space it is $4+0+1=5$.

**Pause.** Does the reverse operation preserve the length of every input in $\mathbb R^n$? Try $s=(-1,1,2)^\top$. Both column products vanish, yet $\|s\|^2=6$. For a tall $Q$ with $n>d$, $Q^\top$ discards directions perpendicular to the span.

For an arbitrary target $y$, the point $p=QQ^\top y$ belongs to the span. Its residual satisfies $Q^\top(p-y)=Q^\top Q Q^\top y-Q^\top y=0$. Chapter 03 proves this makes $p$ the nearest point. Thus $QQ^\top$ projects in the original space, while $Q^\top Q$ is the identity in coordinate space. The two products even have different sizes when $n>d$.

```python
q1 = np.array([1., 1., 0.]) / np.sqrt(2)
q2 = np.array([1., -1., 1.]) / np.sqrt(3)
Q = np.column_stack((q1, q2))
z = np.sqrt([2., 3.])
s = np.array([-1., 1., 2.])
assert np.allclose(Q.T @ Q, np.eye(2))
assert np.allclose(Q @ z, [2, 0, 1])
assert np.allclose(Q.T @ (Q @ z), z)
assert np.isclose((Q @ z) @ (Q @ z), z @ z)
assert np.allclose(Q.T @ s, 0)
assert not np.allclose(Q @ Q.T, np.eye(3))
```

## 4.2 · Gram–Schmidt and its modified form

### Build the rulers from the features

Where did those two convenient basis vectors come from? Start with a design matrix $X$ with $n$ rows and $d$ independent columns, $n\ge d$. Our running example is tall, with three observations and two features.

$$
X=\begin{pmatrix}1&2\\1&0\\0&1\end{pmatrix}.
$$

Call its columns $x_1$ and $x_2$. Their dot product is 2. Using them directly as if they were perpendicular would count shared contributions twice.

1. The first feature has length $\sqrt2$. Save this number and divide $x_1$ by it. This gives $q_1$ from Section 4.1.
2. The coordinate of $x_2$ along $q_1$ is $q_1^\top x_2=2/\sqrt2=\sqrt2$. Save it. The part to remove is $\sqrt2 q_1=(1,1,0)^\top$.
3. The remainder is $(2,0,1)^\top-(1,1,0)^\top=(1,-1,1)^\top$. It is perpendicular to $q_1$. Save its length $\sqrt3$ and divide by that length to get $q_2$.

The original second column used two directions. Its new contribution was only the remainder. Dividing by the length gives a unit direction. Saving the length lets us undo the division.

### General step and proof

**Classical Gram–Schmidt** builds column $j$ by measuring all its coordinates along earlier directions against the original $x_j$. Write $r_{ij}$ for a scalar entry of a matrix we will assemble shortly. The lowercase vector $r=Xw-y$ remains reserved for a fit residual.

$$
r_{ij}=q_i^\top x_j\quad(i<j),\qquad
v_j=x_j-\sum_{i=1}^{j-1}q_i r_{ij},\qquad
r_{jj}=\|v_j\|,\qquad q_j=v_j/r_{jj}.
$$

For $j=1$ the sum is empty, so $v_1=x_1$. Suppose the previous directions are orthonormal and span exactly the previous columns. For any $k<j$, dotting the formula for $v_j$ with $q_k$ leaves $q_k^\top x_j-r_{kj}=0$ because all the other products vanish. A zero remainder would place $x_j$ in the old span, contradicting independence. The division is therefore legal. The new unit vector is a combination of the first $j$ columns, and adding the removed parts back reconstructs $x_j$ from the first $j$ directions. This proves equality of the spans in both directions. Starting at the first column and repeating the argument proves the claim for every step.

### Measure what is left

**Modified Gram–Schmidt** starts with a working copy $v=x_j$. For each earlier $q_i$ in order, compute $r_{ij}=q_i^\top v$ and immediately replace $v$ by $v-q_i r_{ij}$. Measure and normalize the final remainder as before.

Why can we change the input to the dot product? Before step $i$, the copy differs from $x_j$ only by multiples of $q_1,\ldots,q_{i-1}$. All are perpendicular to $q_i$. Thus the product is exactly $q_i^\top x_j$ in exact arithmetic. Rounded directions may retain small components of one another. Measuring the updated remainder often reduces the effect of those components. Neither procedure guarantees exact perpendicularity on a computer.

**Pause.** At which column can these two prescriptions first use different inputs for a projection? The second column has only one earlier direction. The first opportunity is the second subtraction on column three.

Try $x_3=(2,2,3)^\top$ after the two columns above. Its first coordinate is $4/\sqrt2=2\sqrt2$. Removing $(2,2,0)^\top$ leaves $(0,0,3)^\top$. Against $q_2$, the original gives $(2-2+3)/\sqrt3$ and the updated vector gives $3/\sqrt3$. Both equal $\sqrt3$. Removing $(1,-1,1)^\top$ leaves $(-1,1,2)^\top$, the perpendicular vector from Section 4.1.

```python
x3 = np.array([2., 2., 3.])
classical = x3 - Q @ (Q.T @ x3)
v = x3.copy()
for q in Q.T:  # each row of the transpose is one direction
    coefficient = q @ v
    v -= coefficient * q
assert np.allclose(v, classical)
assert np.allclose(v, s)
assert np.allclose(Q.T @ v, 0)
```

## 4.3 · Thin QR factorization

### Turn the saved numbers into a matrix

Read the removal steps backwards. For each column,

$$
x_j=q_1r_{1j}+\cdots+q_{j-1}r_{j-1,j}+q_jr_{jj}.
$$

Column $j$ never needed a direction created later. Set $r_{ij}=0$ when $i>j$. Stack these coordinate columns into $R$. All entries below its diagonal are zero, which is what **upper triangular** means. The column equations together say

$$
\underbrace{X}_{n\times d}=\underbrace{Q}_{n\times d}\underbrace{R}_{d\times d}.
$$

This is **thin QR**. We keep just the $d$ directions needed for the columns. A full orthogonal basis of $\mathbb R^n$ would have $n$ directions. Multiplying by $Q^\top$ gives $R=Q^\top X$. The diagonal lengths are positive under independence. The triangular system therefore has one solution for every right-hand side.

For our tall example, the three saved numbers give

$$
Q=\begin{pmatrix}
1/\sqrt2&1/\sqrt3\\
1/\sqrt2&-1/\sqrt3\\
0&1/\sqrt3
\end{pmatrix},\qquad
R=\begin{pmatrix}\sqrt2&\sqrt2\\0&\sqrt3\end{pmatrix}.
$$

Check column one as $\sqrt2 q_1=x_1$ and column two as $\sqrt2 q_1+\sqrt3 q_2=x_2$. The upper right entry is essential. Dropping it would lose the shared part of the second feature.

```python
X = np.array([[1., 2.], [1., 0.], [0., 1.]])
R = np.array([[np.sqrt(2), np.sqrt(2)], [0., np.sqrt(3)]])
assert np.allclose(Q @ R, X)
assert np.allclose(Q.T @ X, R)
assert np.allclose(X.T @ X, R.T @ R)
```

### What changed about conditioning?

For any weight vector $w$, length preservation gives $\|Xw\|=\|Q(Rw)\|=\|Rw\|$. In particular the largest and smallest stretches over unit inputs match. For independent columns the ratio of these stretches, the 2-norm condition number, satisfies

$$
\kappa_2(R)=\kappa_2(X),\qquad
\kappa_2(X^\top X)=\kappa_2(X)^2.
$$

The second equality was proved in Chapter 03. We can also see the source of the square in $X^\top X=R^\top Q^\top QR=R^\top R$. For the opening example, $Q$ consists of the first two coordinate unit vectors and $R$ has rows $(1,1)$ and $(0,\delta)$. Back substitution encounters $\delta$ directly. Elimination on the Gram matrix encounters $\delta^2$ after subtracting nearly equal entries. QR avoids that extra squaring. The original sensitivity to feature overlap remains.

For a hand check, append a zero row to the diagonal matrix with entries 1 and 0.01. Its columns already point along separate axes. Removing shared parts does nothing, so $R$ is the original diagonal matrix. Both designs stretch unit vectors by factors between 0.01 and 1. The ratio is 100, while the Gram ratio is 10,000.

```python
D = np.array([[1., 0.], [0., .01], [0., 0.]])
assert np.isclose(np.linalg.cond(D), np.linalg.cond(D[:2]))
assert np.isclose(np.linalg.cond(D.T @ D), 10_000)
assert np.isclose(np.linalg.cond(X), np.linalg.cond(R))
```

## 4.4 · Triangular back substitution and loss of orthogonality

### Why solve a smaller system?

Let $y$ be an $n$-entry target and $c=Q^\top y$ its $d$ coordinates along our directions. The nearest attainable prediction is $Qc$. We want the original feature weights $w$, whose prediction is $Xw=QRw$. Split the residual into two parts,

$$
Xw-y=Q(Rw-c)+(Qc-y).
$$

The first is inside the column space. The second is perpendicular to it by Section 4.1. Pythagoras and length preservation give

$$
\|Xw-y\|^2=\|Rw-c\|^2+\|Qc-y\|^2.
$$

Only the first term depends on $w$. Since $R$ is triangular with nonzero diagonal, we can make this term exactly zero by solving

$$
Rw=Q^\top y.
$$

This proves optimality and uniqueness under the stated independence assumption. Multiplying a residual by $Q^\top$ alone would have hidden the unavoidable error. The decomposition shows where it went.

### Work upward from the last row

Take $y=(4,0,-1)^\top$ for the tall example. The coordinates are $c_1=4/\sqrt2=2\sqrt2$ and $c_2=(4-0-1)/\sqrt3=\sqrt3$. Read the second equation first. It contains only $\sqrt3 w_2=\sqrt3$, so $w_2=1$. The first is $\sqrt2 w_1+\sqrt2 w_2=2\sqrt2$, giving $w_1=1$. Notice that the two original weights differ from the coordinates $c$.

The prediction is $(3,1,1)^\top$ and the residual is $(-1,1,2)^\top$. Its column products are $-1+1=0$ and $-2+2=0$. Squared error is 6. A rival $w=(0,1)^\top$ has residual $(-2,0,2)^\top$ and squared error 8. The extra 2 is exactly the squared length of the missing first column.

In general row $i$ has no terms before $w_i$. Once $w_{i+1},\ldots,w_d$ are known, move their contributions to the right and divide,

$$
w_i=\frac{c_i-\sum_{j=i+1}^{d}r_{ij}w_j}{r_{ii}},
\qquad i=d,d-1,\ldots,1.
$$

The last row starts with an empty sum. This is **back substitution**. Division by a tiny diagonal entry can magnify an error in the numerator.

```python
y = np.array([4., 0., -1.])
c = Q.T @ y
w = np.zeros(2)
for i in reversed(range(len(w))):
    known = R[i, i+1:] @ w[i+1:]
    w[i] = (c[i] - known) / R[i, i]
assert np.allclose(w, [1, 1])
r = X @ w - y
assert np.allclose(r, [-1, 1, 2])
assert np.allclose(X.T @ r, 0, atol=1e-12)
other = np.array([0., 1.])
extra = R @ other - c
assert np.isclose(extra @ extra + r @ r, 8)
```

### Implement and verify

Use this sequence for a tall or square design with independent columns.

1. Start with an empty list of basis vectors and a square zero array for $R$.
2. Copy each column in order. For each saved direction, record the dot product with the **current copy** above the diagonal and subtract that multiple.
3. Store the remaining length on the diagonal. Stop on an unresolved direction. Otherwise divide and append the unit vector.
4. Dot each direction with the target. Solve from the last row upwards.

The [plain Python implementation](../../implementations/01-mathematical-foundations/qr.py) uses `zip(*rows)` to read columns, `fsum` to sum products and `hypot` to measure lengths without naively squaring extreme entries. It returns matrices as lists of rows. The block below loads it and compares with NumPy. The slice `i+1:` above selects just the entries to the right of the diagonal. Python starts counting at zero.

```python
from pathlib import Path
from runpy import run_path

here = Path.cwd()
relative = Path("implementations/01-mathematical-foundations/qr.py")
qr = run_path(str(next(p / relative for p in (here, *here.parents)
                       if (p / relative).is_file())))
thin_qr = qr["thin_qr"]
qr_fit = qr["qr_fit"]
back_substitute = qr["back_substitute"]
U, T = map(np.asarray, thin_qr(X))
np.testing.assert_allclose(U, Q, rtol=0, atol=1e-12)
np.testing.assert_allclose(T, R, rtol=0, atol=1e-12)
np.testing.assert_allclose(back_substitute(T, U.T @ y), w, atol=1e-12)
lib_Q, lib_R = np.linalg.qr(X, mode="reduced")
assert np.allclose(lib_Q @ lib_R, X)
assert np.allclose(lib_Q @ lib_Q.T, U @ U.T)
reference = np.linalg.lstsq(X, y, rcond=None)[0]
np.testing.assert_allclose(qr_fit(X, y), reference, rtol=0, atol=1e-12)
```

Library signs may differ. Negate one column of $Q$ and the corresponding row of $R$. Their signs cancel in the product. Compare reconstructions and projections, or align signs before comparing entries. Our algorithm fixes signs by choosing positive diagonal lengths. The $10^{-12}$ absolute allowance is generous for a few double-precision operations on these small, well-separated columns. It is not a universal accuracy guarantee.

For $d$ columns there are $0+1+\cdots+(d-1)=d(d-1)/2$ earlier-direction removals. Each requires a dot product and an update of length $n$, so factorization costs order $nd^2$ operations. Storing the factors costs order $nd+d^2$ numbers. For a second target on the **same** design, reuse both factors. The new dot products cost order $nd$ and the triangular solve costs order $d^2$.

### When to distrust a result

Our code treats a remaining length at most $n\epsilon$ times the largest input column length as unresolved. Here $\epsilon$ is the gap above 1 in double precision. Back substitution similarly uses $d\epsilon$ times the largest absolute entry of its triangular input. These are teaching heuristics for ordinary scales. A small column expressed in different units can trip a threshold even when it is independent. A repeated column should supply no new direction. Normalizing its rounding debris could invent one. The solver rejects wide designs and does not choose among tied fits.

Check three different claims. For a matrix $B$, the **Frobenius norm** $\|B\|_F$ is the square root of the sum of all squared entries, just the Euclidean length of the entries written as a list. NumPy uses it by default for a matrix in `np.linalg.norm`.

- **Reconstruction.** For nonzero $X$, how small is $\|X-QR\|_F/\|X\|_F$? The division makes this comparison independent of a common scaling.
- **Orthogonality.** How small is $\|Q^\top Q-I_d\|_F$? The diagonal tests lengths and the off-diagonal entries test perpendicularity.
- **Fit.** Recompute $r=Xw-y$. Compare its length with a reference solve and check $X^\top r$ in the original units. The residual itself may legitimately be large.

For a counterexample take $X=Q$ with columns $(1,0)^\top$ and $(1,1)^\top$ and $R=I_2$. The reconstruction error is zero, yet $Q^\top Q-I_2$ has rows $(0,1)$ and $(1,1)$, giving norm $\sqrt3$. For $y=(1,0)^\top$ the shortcut $Q^\top y$ gives $(1,1)^\top$, whose prediction is $(2,1)^\top$. The correct weights are $(1,0)^\top$. Accurate reconstruction alone cannot justify the solve.

```python
bad = np.array([[1., 1.], [0., 1.]])
assert np.linalg.norm(bad - bad @ np.eye(2)) == 0
assert np.isclose(np.linalg.norm(bad.T @ bad - np.eye(2)), np.sqrt(3))
assert np.allclose(bad @ (bad.T @ [1., 0.]), [2, 1])

A = np.column_stack((a, b))
target = np.array([1., 1e-6, 1.])
assert np.allclose(qr_fit(A, target), [-99, 100], rtol=0, atol=1e-10)
```

### Predict the rounding experiment

The opening pair has a convenient first direction aligned exactly with an axis. Try a harder pair $(1,\delta,0)^\top$ and $(1,0,\delta)^\top$. At $\delta=10^{-8}$ the first length can round to 1. The computed first direction then has coordinates $(1,\delta,0)^\top$. Removing it from the second column leaves $(0,-\delta,\delta)^\top$. After normalization, the dot product with the first direction is about $-\delta/\sqrt2$. The tiny lost correction matters because we divided by a tiny length.

Add a third similar feature by placing a common 1 in the first row and a separate $\delta$ in a different row for each of three columns. If classical Gram–Schmidt takes both later products against the original third column, it can miss the overlap between the two remainders. Modified Gram–Schmidt measures that overlap after subtracting the first direction. **Predict which method will have the larger orthogonality error.** Then run the last experiment in Lab A.

In our double-precision run on this example at $10^{-8}$, the classical error is about 0.71 and the modified error about $10^{-8}$. Both reconstructions can be excellent. For example, a dot product of 0.5 between two supposedly perpendicular directions contributes two entries of 0.5 to the error matrix. Together they contribute $2(0.5)^2=0.5$ to the squared error, already giving a norm of at least $\sqrt{0.5}\approx0.707$. These are observations for a particular construction. For consequential fits, compare against a tested library solver and investigate discrepancies. A second pass removing remaining components can improve orthogonality, but cannot recover information absent from the inputs.

## Research check · Did the feature matter?

Imagine one feature counts reasoning steps in a response and another counts lines. They nearly coincide when each step occupies one line. With steps first, the second direction measures the part of line count left after removing its projection onto step count. Reversing the columns gives the shared variation to the other direction. A large coordinate on the first direction is weak evidence for a unique role of that feature.

Keep the same prompts and scores. Reverse the feature order, undo that permutation when comparing original weights, and compare projected scores. In exact arithmetic the span is unchanged. With independent columns the reordered weights must agree after undoing the permutation. The coordinates in the two bases need not agree. Then perturb scores within plausible annotation disagreement and report both prediction and coefficient changes. To distinguish the features empirically, seek prompts where step and line counts differ. A good fit alone cannot establish how the model reasons.

## Exercises

Attempt these before opening the [worked solutions](../../solutions/01-mathematical-foundations/04-orthogonal-bases-and-qr.md).

1. **Two identities.** For the running $Q$, compute $QQ^\top(1,0,0)^\top$ and the squared length discarded. Why is $Q^\top Q$ different?
2. **Reverse the proof.** Suppose a real matrix preserves every input length. Apply it to the coordinate unit vectors and to sums of two different unit vectors. Prove its columns are orthonormal.
3. **Independent factorization.** Factor the matrix with columns $(1,0,1)^\top$ and $(1,2,1)^\top$ by hand. Verify triangularity, orthonormality and reconstruction.
4. **Solve and certify.** With the design from Exercise 3 and $y=(1,4,5)^\top$, find the coordinates, original weights, prediction and residual. Check the column products.
5. **Order matters.** Reverse the columns of Exercise 3. Compute the first new unit direction and both new diagonal lengths. Explain what must happen to the fit and weights in Exercise 4.
6. **A lost direction.** Replace the second column of Exercise 3 by twice the first. Locate the failing division. Give two different optimal weights for the same target.
7. **Classical versus modified.** Use the three-column rounding example at the end of 4.4. Assume the first length rounds to 1. Compute the dot product of the second direction with the third classical direction. Show which subtraction changes in the modified algorithm.
8. **Back substitution.** Solve the triangular system with rows $(2,1,-1),(0,3,2),(0,0,4)$ and right-hand side $(1,8,4)^\top$. Trace the known terms and check against the implementation.
9. **Signs.** Flip the first direction of the running example. Which entries of $R$ must change? Verify that the fit is unchanged and explain why a direct entrywise comparison could fail.
10. **Scale and rank.** For the diagonal design with entries 1 and $10^{-18}$, predict the teaching solver's decision. Is the exact matrix singular? Give a rescaling and explain how to convert the weights back.
11. **Experiment.** For the opening pair, perturb the second target entry by $10^{-6}$ from a baseline $(1,0,1)^\top$. Predict the changes at separations $10^{-4}$ and $10^{-8}$. Compare methods in Lab A and distinguish refusal from an inaccurate answer.
12. **Transfer.** Two annotators score the same prompts using different rubrics. You have one fixed full-rank feature matrix. Explain how to reuse the factors, how to compare differences in their fitted scores and what the comparison cannot establish.

## Revision sheet and glossary

| Term | Reconstruct from memory |
|---|---|
| Orthonormal columns | Unit lengths and zero cross products give $Q^\top Q=I_d$. |
| Thin QR | $Q$ holds the directions. Column $j$ of $R$ records how to rebuild feature $j$. |
| Modified Gram–Schmidt | Dot each direction with the current remainder, then subtract immediately. |
| Back substitution | Start at the bottom, remove known contributions and divide by the pivot. |
| Loss of orthogonality | Check $Q^\top Q$ separately from the reconstruction. |
| Conditioning | $R$ retains the original stretch ratio. The normal matrix squares it. |

**Revision prompt.** Explain to a colleague why $Q^\top y$ supplies coordinates, why solving for $w$ still requires $R$, and how you would detect a misleading result.

### Mastery checklist

- [ ] I can prove length preservation and give a counterexample for the reverse map.
- [ ] I can factor a new tall matrix by hand and recover its original columns.
- [ ] I can derive the reduced solve without forming the normal equations.
- [ ] I can implement modified Gram–Schmidt and back substitution, including a diagnostic for unresolved columns.
- [ ] I can reproduce the rounding experiment and distinguish small residuals, good reconstruction and orthogonality.
- [ ] I can explain how feature order, units and annotation changes affect a research interpretation.
