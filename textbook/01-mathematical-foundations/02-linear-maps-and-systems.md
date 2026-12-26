# 02 · Linear maps and systems

[Module map](00-module-map.md) · Mathematical Foundations · **Deep**

**Can you recover the rule from its scores?** Suppose you are auditing a simple scoring rule for language model responses. It multiplies each of two recorded features by a weight, then adds the results. You have the feature values and the scores. The weights are missing.

| Response | Feature 1 | Feature 2 | Recorded score |
|---|---:|---:|---:|
| A | 1 | 1 | 3 |
| B | 1 | 3 | 7 |

These are invented, unitless values. Think of the features as counts of two kinds of evidence. Assume the rule is exact, with the same weights for both responses and no extra constant. We will question those assumptions before drawing conclusions.

## Learning objectives

- Read a matrix as a collection of measurements and as the images of coordinate unit vectors.
- Predict the shapes and order of composed maps. Derive the transpose and identity rules.
- Solve and classify systems by hand and in Python. Determine when a map has an inverse.
- Find bases for the column space and null space and prove the rank–nullity theorem.
- Derive the determinant as signed area scaling and connect it to volume, elimination and information loss.
- Distinguish agreement on measured responses from a uniquely determined explanation.

**Prerequisites.** From [Chapter 01](01-from-numbers-to-vectors.md), recall that a dot product multiplies matching entries and adds, a linear combination scales vectors and adds them, and $e_j$ has a single 1 in position $j$. You will use Python lists, loops, functions and NumPy arrays. Try $(1,3)\cdot(1,2)$ before continuing. The result is $1+6=7$.

## Build Your Mental Model

Imagine two adjustable weights. Increasing the first by one raises both scores by one. Increasing the second by one raises the first score by one and the second by three. Since these changes leave different patterns, we may be able to tell which adjustment was made.

Compare A and B. Only the second feature changes. Two additional units account for four extra score points, so each is worth two. A now tells us the first weight is one. Check B by computing $1+3(2)=7$.

**Pause 1.** Suppose both responses instead have features $(1,1)$. Could you distinguish weights $(1,2)$ from $(2,1)$? Could either rule still give A and B different scores? Keep these questions separate. One asks about uniqueness, the other about existence.

## 2.1 · Matrices as maps and measurements

### How a table becomes a rule

A **matrix** is a rectangular array of numbers. Read entries across each horizontal row and down each vertical column. In a feature matrix $X\in\mathbb R^{n\times d}$, the first size counts rows (observations) and the second counts columns (features). Entry $X_{ij}$ is in row $i$, column $j$. Write $w\in\mathbb R^d$ for the column of weights and $y\in\mathbb R^n$ for the recorded scores. The symbol $\times$ in a shape reads “by.”

$$
X=\begin{pmatrix}1&1\\1&3\end{pmatrix},\qquad
w=\begin{pmatrix}w_1\\w_2\end{pmatrix},\qquad
y=\begin{pmatrix}3\\7\end{pmatrix}.
$$

A **map** is a function. Here the map takes one weight vector to one vector of predicted scores. To build output $i$, multiply each feature value in row $i$ by its weight and add. Stacking those dot products defines **matrix–vector multiplication**.

$$
(Xw)_i=\sum_{j=1}^d X_{ij}w_j,\qquad
Xw=\begin{pmatrix}w_1+w_2\\w_1+3w_2\end{pmatrix}.
$$

There are $d$ products per row and $n$ outputs. The input length must match the number of columns. Predicting scores means computing $Xw$. Recovering weights means solving $Xw=y$, a **system** of equations that must hold simultaneously.

### Why the columns tell a different part of the story

Regroup the same products by their weight. Let $c_j$ be column $j$ of $X$. Position $i$ in $\sum_j w_jc_j$ is $\sum_j w_jX_{ij}$, exactly the row calculation. Thus

$$
Xw=\sum_{j=1}^d w_jc_j,\qquad
X\begin{pmatrix}1\\2\end{pmatrix}
=1\begin{pmatrix}1\\1\end{pmatrix}
+2\begin{pmatrix}1\\3\end{pmatrix}
=\begin{pmatrix}3\\7\end{pmatrix}.
$$

Setting $w=e_j$ selects just column $j$. A column tells us the output change from increasing one weight by one while keeping all others fixed.

The **image** of an input means the output it maps to. A map $T$ is **linear** if for any input vectors $u,v$ and real scalars $s,t$,

$$
T(su+tv)=sT(u)+tT(v).
$$

For a matrix, distribute in each row to prove this.

$$
\sum_j X_{ij}(su_j+tv_j)
=s\sum_j X_{ij}u_j+t\sum_j X_{ij}v_j.
$$

Conversely, every linear map from $\mathbb R^d$ to $\mathbb R^n$ has a matrix. Expand $w=\sum_j w_je_j$ and repeatedly apply linearity. Then $T(w)=\sum_jw_jT(e_j)$, so put $T(e_j)$ into column $j$. The columns are forced, which proves uniqueness in these coordinates.

For example, $T(2e_1-e_2)=2(1,1)-(1,3)=(1,-1)$. A linear map sends zero to zero by taking both scalars zero. Adding a fixed nonzero offset produces an **affine** map $T(w)=Xw+b$ with $T(0)=b$. Passing the zero check alone cannot prove linearity. The scalar function $t\mapsto t^2$ passes it but doubling 1 quadruples the output.

### Implement both readings

The algorithm checks the dimensions, then accumulates one dot product per row. A nested list stores the rows. As in Chapter 01, check lengths before using `zip`.

```python
def apply_rows(rows, weights):
    if len(rows) == 0 or len(weights) == 0:
        raise ValueError("Need at least one observation and one feature")
    scores = []
    for row in rows:
        if len(row) != len(weights):
            raise ValueError("Each row needs one entry per weight")
        total = 0
        for feature, weight in zip(row, weights):
            total += feature * weight
        scores.append(total)
    return scores

import numpy as np

X = np.array([[1, 1], [1, 3]])
w = np.array([1, 2])
y = np.array([3, 7])
assert apply_rows(X.tolist(), w.tolist()) == [3, 7]
assert np.array_equal(X @ w, y)
assert np.array_equal(w[0]*X[:, 0] + w[1]*X[:, 1], y)
assert np.array_equal(X @ np.array([2, -1]), [1, -1])
```

`+=` adds to the running total. `X[:, 0]` selects all rows of the first column. NumPy's `@` applies matrix multiplication. `*` on arrays multiplies individual entries and may repeat values across rows. Here `X * w` has shape $2\times2$, while `X @ w` has two scores. The loop performs $nd$ multiplications and stores $n$ outputs.

## 2.2 · Products, composition, transpose and identity

### Which operation happens first?

Suppose the second weight is stored in double units. A conversion $B$ doubles the second input before $X$ scores it. **Composition** means feeding one map's output into another.

$$
B=\begin{pmatrix}1&0\\0&2\end{pmatrix},\qquad
B(1,1)=(1,2),\qquad X(B(1,1))=(3,7).
$$

As in Chapter 01, inline pairs stand for columns. The notation $B(1,1)$ means applying $B$ to that column. To represent the two steps by one matrix $XB$, apply them to each $e_j$. The resulting column is $X$ times column $j$ of $B$. For general $A$ of shape $m\times n$ and $B$ of shape $n\times d$, this gives

$$
(AB)_{ij}=\sum_{k=1}^n A_{ik} B_{kj}.
$$

Here $k$ runs over the intermediate coordinates. The shared size $n$ counts intermediate values. The product has shape $m\times d$. For example the entry in row 2, column 2 of $XB$ is $1(0)+3(2)=6$.

$$
XB=\begin{pmatrix}1&2\\1&6\end{pmatrix},\qquad
BX=\begin{pmatrix}1&1\\2&6\end{pmatrix}.
$$

Reversing the order now doubles the second **score**. On $(1,1)$ it gives $(2,8)$. Some reversed products are undefined. A $3\times2$ map after a $2\times4$ map is valid, but the reverse would feed three values into a map expecting four.

Grouping compatible maps differently preserves their order. Both $(AB)C$ and $A(BC)$ send every input through $C$, then $B$, then $A$. They agree on every coordinate unit vector, so they are equal. This is **associativity**. Computing a product with no entries skipped directly costs $mnd$ scalar multiplications. For one input it may be cheaper to apply the two maps successively.

### Transpose moves a measurement to the other side

The **identity** $I_d$ leaves every input unchanged. Its columns must be $e_1,\ldots,e_d$, so it has ones down the main diagonal and zeros elsewhere. For an $n\times d$ matrix, $I_nX=XI_d=X$.

The **transpose** $X^\top$ interchanges rows and columns, so $(X^\top)_{ji}=X_{ij}$. Why is this useful? Let $z$ assign a weight to each output score. Expand the weighted total, then collect terms by input.

$$
z^\top(Xw)=\sum_i\sum_j z_iX_{ij}w_j
=\sum_j\left(\sum_i X_{ij}z_i\right)w_j
=(X^\top z)^\top w.
$$

For the score difference use $z=(-1,1)$. Then $7-3=4$. Equivalently $X^\top z=(0,2)$ and $(0,2)\cdot(1,2)=4$. This explains exactly why subtracting responses isolated the second weight.

Moving $A$ and then $B$ across a dot product gives $z^\top ABw=(B^\top A^\top z)^\top w$. Since this holds for every $z,w$, choosing coordinate unit vectors tests every entry. Hence $(AB)^\top=B^\top A^\top$.

```python
B = np.diag([1, 2])
z = np.array([-1, 1])
assert np.array_equal(X @ B, [[1, 2], [1, 6]])
assert np.array_equal(B @ X, [[1, 1], [2, 6]])
assert np.array_equal((X @ B).T, B.T @ X.T)
assert np.array_equal(np.eye(2) @ X, X)
assert z @ (X @ w) == (X.T @ z) @ w == 4
```

`np.diag` places entries on the diagonal, `np.eye` creates the identity and `.T` transposes a matrix. A one-dimensional NumPy array keeps the same shape under `.T`. The product of two such arrays with `@` is their dot product.

**Pause 2.** The matrix $X$ happens to equal its transpose. Would transposing $XB$ undo it? Test the first column. Applying $XB$ to $e_1$ gives $(1,1)$, then $(XB)^\top$ gives $(2,8)$. We have not recovered $e_1$.

## 2.3 · Elimination, pivots and inverses

### Keep exactly the same solutions

An **augmented matrix** $[X\mid y]$ writes the target beside each equation. Each row still represents an equality. A row operation preserves the solutions if we can undo it.

- Swap two equations. Swap them back to undo.
- Multiply an entire equation by a nonzero number. Divide by it to undo.
- Add a multiple of one equation to another. Subtract that same multiple to undo.

Apply each operation to the target too. Write $R_i$ for row $i$. The arrow $\leftarrow$ means replace the row on its left.

$$
\begin{aligned}
\left[\begin{array}{cc|c}1&1&3\\1&3&7\end{array}\right]
&\xrightarrow{R_2\leftarrow R_2-R_1}
\left[\begin{array}{cc|c}1&1&3\\0&2&4\end{array}\right]
\\
&\xrightarrow{R_2\leftarrow R_2/2}
\left[\begin{array}{cc|c}1&1&3\\0&1&2\end{array}\right]
\\
&\xrightarrow{R_1\leftarrow R_1-R_2}
\left[\begin{array}{cc|c}1&0&1\\0&1&2\end{array}\right].
\end{aligned}
$$

A **pivot** is the leading nonzero entry chosen to eliminate that variable from other rows. The two pivots here were 1 and 2 before scaling. In **Gaussian elimination**, clear below successive pivots, then solve from the bottom up (back substitution). Here $2w_2=4$, then $w_1=3-w_2$. Clearing above as well and scaling pivots to 1 gives **Gauss–Jordan elimination**. In the reduced coefficient matrix each pivot is the only nonzero entry of its column, each next pivot lies farther right, and zero rows come last.

### What can the last row say?

Return to Pause 1. Replace the second feature of B by 1, giving the matrix $C$ below. Subtract the first row from the second in each system.

$$
C=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
\begin{aligned}
(3,7)&\ \longrightarrow\ 0w_1+0w_2=4,\\
(3,3)&\ \longrightarrow\ 0w_1+0w_2=0.
\end{aligned}
$$

The first target is impossible. The second leaves only $w_1+w_2=3$. A **free variable** has no pivot in its column. Choose $w_2=t$ freely and solve $w_1=3-t$. Every real $t$ gives a solution and every solution occurs this way. The zero row alone says only that an equation added no constraint. A system with a redundant row can still have a unique solution if every variable has a pivot.

### An exact solver for small integer examples

First scan coefficient columns left to right. Find a nonzero pivot in the unused rows, swap it into place, divide its row by it, and clear that column everywhere else. Skip a column when no pivot is available. Finally check for contradictions **before** counting free variables.

```python
from fractions import Fraction

def reduce_system(rows, targets):
    """Reduce integer or rational equations. Return rows, pivot indices, status."""
    n = len(rows)
    if n == 0 or len(targets) != n or len(rows[0]) == 0:
        raise ValueError("Need nonempty rows and one target per row")
    d = len(rows[0])
    table = []
    for row, value in zip(rows, targets):
        if len(row) != d:
            raise ValueError("Ragged matrix")
        table.append([Fraction(x) for x in row] + [Fraction(value)])

    pivots = []
    for j in range(d):
        r = len(pivots)
        for i in range(r, n):
            if table[i][j] != 0:
                table[r], table[i] = table[i], table[r]
                break
        else:
            continue
        pivot = table[r][j]
        table[r] = [v / pivot for v in table[r]]
        for i in range(n):
            if i != r:
                factor = table[i][j]
                table[i] = [a - factor*b for a, b in zip(table[i], table[r])]
        pivots.append(j)

    for row in table:
        if not any(row[:-1]) and row[-1] != 0:
            return table, pivots, "none"
    return table, pivots, "unique" if len(pivots) == d else "many"

C = [[1, 1], [1, 1]]
table, pivots, status = reduce_system(X.tolist(), y.tolist())
assert status == "unique" and pivots == [0, 1]
assert [row[-1] for row in table] == [1, 2]
assert reduce_system(C, [3, 7])[2] == "none"
assert reduce_system(C, [3, 3])[2] == "many"
assert np.allclose(np.linalg.solve(X, y), w)
```

`Fraction` keeps ratios of integers exact. `range(r, n)` visits unused rows from index `r` through `n-1`. The `else` belongs to the search loop. It runs when no `break` occurred, so `continue` moves to the next column. The row swap uses simultaneous assignment. The last position `row[-1]` holds the target. `any(row[:-1])` asks whether any coefficient is nonzero.

Each pivot clears at most $n-1$ rows of width $d+1$. For a square system of size $d$, the arithmetic count grows roughly as $d^3$ and storage as $d^2$. Fraction numerators and denominators can grow too. Use this implementation to inspect small exact systems. A float converted to a fraction preserves the stored approximation. It cannot restore lost measurement precision.

For floating-point computation, subtracting nearly equal values may lose important digits. Dividing by a tiny pivot can magnify rounding. **Partial pivoting** chooses the largest remaining absolute entry in the current column. For a square system with a unique solution use a tested solver such as `np.linalg.solve`. A small error when substituting back does not guarantee accurate weights if very different weights give almost identical outputs.

### Undoing a square map

An **inverse** $X^{-1}$ must satisfy $X^{-1}X=XX^{-1}=I$. To find it, solve $Xw=y$ for an arbitrary target. Subtraction gives $w_2=(y_2-y_1)/2$, then $w_1=(3y_1-y_2)/2$. Read off the coefficients.

$$
X^{-1}=\frac12\begin{pmatrix}3&-1\\-1&1\end{pmatrix}.
$$

The first row applied to $(3,7)$ gives $(9-7)/2=1$, the second gives $(7-3)/2=2$. Multiplying the proposed inverse by $X$ yields rows $(1,0)$ and $(0,1)$ in either order. Equivalently, solve once per identity column to build the inverse. If $C$ had an inverse, it would have to take $(3,3)$ back to both $(1,2)$ and $(2,1)$. A function cannot do that.

```python
undo = np.array([[3, -1], [-1, 1]]) / 2
assert np.allclose(undo @ X, np.eye(2))
assert np.allclose(X @ undo, np.eye(2))
assert np.allclose(undo @ y, w)
```

## 2.4 · Which changes are visible?

### Reachable outputs and invisible inputs

The **span** of a list of vectors is every linear combination of them, allowing any real coefficients. A **subspace** contains zero and stays closed under addition and scaling. A span is a subspace because we can combine the coefficients when adding or scaling its elements.

Two subspaces answer the questions from Pause 1.

- The **column space** $\operatorname{col}(X)=\{Xw:w\in\mathbb R^d\}$ consists of reachable outputs in $\mathbb R^n$. Here the colon means “as $w$ ranges over.” By the column formula, this is exactly the span of the columns. A solution exists exactly when $y$ belongs to this space.
- The **null space** $\ker X=\{h\in\mathbb R^d:Xh=0\}$ consists of invisible changes to the input. It contains zero. If $Xh=Xk=0$, then $X(sh+tk)=sXh+tXk=0$, proving closure.

For the repeated-row matrix $C$, every output is $(s,s)$ with $s=w_1+w_2$, and every such pair is reached by $(s,0)$. The null space contains exactly $(t,-t)$ because the sum must vanish.

If $w_0$ is one solution, then

$$
Xw=y \iff Xw-Xw_0=0 \iff X(w-w_0)=0
\iff w=w_0+h\text{ for some }h\in\ker X.
$$

The double arrow means the implication works in both directions. For $C$, start with $(1,2)$ and add $(1,-1)$ to reach $(2,1)$. The scores stay fixed. If a nonzero invisible change exists, we can add any multiple of it. Consequently a consistent real linear system has either one solution or infinitely many.

### How many directions matter?

Vectors are **linearly independent** when the only combination yielding zero uses all zero coefficients. Otherwise they are dependent. For example $C$ has equal columns, so one times the first minus one times the second gives zero. For $X$, elimination with target zero forces both coefficients to be zero.

A **basis** is an independent list that spans the space. Every vector in the space can then be written in exactly one way using that list. Spanning supplies at least one expression. Subtract two expressions for the same vector and independence forces every coefficient difference to vanish.

Why does counting basis vectors make sense? Suppose a space has a spanning list of length $m$. Express any $m+1$ vectors using that list. To find a combination of those vectors giving zero, ask that the combined coefficient at each of the $m$ positions vanish. This gives $m$ homogeneous equations (zero targets) in $m+1$ unknowns. At most $m$ pivots are possible, so there is a free variable. Set it to 1, set any other free variables to zero and solve for the pivot variables. The resulting nonzero combination proves dependence. Hence an independent list cannot exceed the length of a spanning list. Apply this argument in both directions to two bases. Their lengths agree.

This common count is the **dimension** of a subspace. The empty basis spans the zero subspace, of dimension zero. The **rank** is the dimension of the column space. The **nullity** is the dimension of the null space. Both counts for $C$ are one, with respective bases $(1,1)$ and $(1,-1)$. For $X$ they are two and zero.

### Reading bases from elimination

A reversible row operation preserves all relations among columns. If a weighted sum was zero, applying the same operation to the sum still gives zero. Reversibility proves the converse. In the reduced coefficient matrix the pivot columns are distinct coordinate unit vectors. They are independent and span every column because all rows below the pivots are zero. Therefore the corresponding **original** columns form a basis of the original column space. The reduced columns themselves may point elsewhere.

Try a rectangular matrix to separate rows from columns.

$$
F=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},\qquad
Fw=(w_1+w_3,w_2+w_3).
$$

The first two columns are pivots. Column three is their sum. For zero output, choose $w_3=t$, giving $w_1=w_2=-t$. A null-space basis is $(-1,-1,1)$. In general, set one free variable to 1 and the rest to zero in turn. The resulting solutions are independent because of those free coordinates. They span because every choice of free coordinates determines exactly one set of pivot coordinates.

```python
F = np.array([[1, 0, 1], [0, 1, 1]])
_, indices, outcome = reduce_system(F.tolist(), [0, 0])
assert indices == [0, 1] and outcome == "many"
assert np.array_equal(F[:, indices], np.eye(2))
h = np.array([-1, -1, 1])
assert np.array_equal(F @ h, [0, 0])
assert np.linalg.matrix_rank(F) == 2
```

`F[:, indices]` takes the original columns selected by elimination. The underscore stores a result we do not need here. NumPy estimates rank numerically, so this check uses clearly separated integer directions.

### Proof · Rank plus nullity equals input dimension

The pivot count suggests the answer. Here is a proof explaining why the identity belongs to the map itself.

1. Start with a basis $u_1,\ldots,u_k$ of $\ker X$. The preceding free-variable construction supplies one.
2. Extend it to a basis of $\mathbb R^d$. Inspect $e_1,\ldots,e_d$ in turn. Append each one outside the current span. A new dependence with a nonzero coefficient on that vector would express it in the previous span, which is impossible. After the last check every $e_j$ lies in the span, so the list spans the input. Call the appended vectors $v_1,\ldots,v_{d-k}$.
3. The vectors $Xv_j$ span the column space. Expand any input in this full basis and apply $X$. All terms involving $u_i$ disappear.
4. They are independent. If $\sum_j b_j Xv_j=0$, then $\sum_j b_jv_j$ lies in the null space and equals some $\sum_i a_i u_i$. Subtracting gives a zero combination of the full basis. All coefficients, including the $b_j$, must vanish.

Thus the image has a basis of size $d-k$, and

$$
\operatorname{rank}(X)+\dim(\ker X)=d.
$$

For $F$, extend $(-1,-1,1)$ with $e_1,e_2$. Their images are zero, $(1,0)$ and $(0,1)$. Hence $2+1=3$. It is the **input** dimension on the right, even though the output has only two coordinates.

| Question for an $n\times d$ matrix | Exact test | Reason |
|---|---|---|
| Is this particular target reachable? | No contradiction after elimination | Free inputs can be chosen, then pivots solved |
| Can every target be reached? | Rank equals $n$ | The output space is spanned |
| Can two different inputs agree? | Rank is less than $d$ | A nonzero null direction exists |
| Does a two-sided inverse exist? | $n=d$ and rank equals $d$ | Every target has exactly one input |

For the last row, unique recovery for every target lets us build an inverse from the solutions for each output unit vector. Conversely a two-sided inverse supplies existence and uniqueness, forcing both rank conditions. A tall matrix can give unique weights for reachable targets while missing other targets.

## 2.5 · Determinants and volume scaling

### Watch the unit square

Take the corners $0,e_1,e_1+e_2,e_2$ in that order. Under a two-dimensional linear map the corners become zero, the first column, the sum of the columns and the second column. The edges form a parallelogram unless the columns lie on one line.

![Three equal-scale plots show the unit square, a parallelogram with corners (0,0), (1,1), (2,4), (1,3), and a segment from (0,0) to (2,2).](../../visualizations/01-mathematical-foundations/area-comparison.svg)

*Figure 1. Keep the input square and grid scale fixed. Under $I_2$, $X$ and $C$, the enclosed area changes from 1 to 2 to 0. “Sum” marks the image of $(1,1)$. A long segment can enclose zero area.*

The axes count unitless coordinates. For $X$, the two edge vectors are $(1,1)$ and $(1,3)$. For $C$, both edges point to $(1,1)$ and their sum reaches $(2,2)$. The whole square collapses onto a segment. Distinct columns can also collapse area when one is a multiple of the other, as with $(1,1)$ and $(2,2)$. This is the geometric effect of an invisible direction.

### Derive the two-dimensional formula

Let the columns be $u=(a,c)$ and $v=(b,d)$. In this two-dimensional calculation $d$ names an entry. For $u\ne0$, turn $u$ a quarter turn counterclockwise to $(-c,a)$. Its dot product with $u$ is zero and its length is unchanged. Divide by $\|u\|$ to get a unit direction perpendicular to the base. By the cosine formula from Chapter 01, the component of $v$ along this direction is its signed height. Multiply by the base length.

$$
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}
=\|u\|\frac{(-c,a)\cdot(b,d)}{\|u\|}
=ad-bc.
$$

If $u=0$, the area and the formula both give zero. This **determinant** is positive when the ordered edges have the original counterclockwise orientation and negative when they reverse it. Ordinary area uses its absolute value. For $X$ we get $1(3)-1(1)=2$. For $C$ we get $1-1=0$. Interchanging the two coordinates swaps the unit axes and gives determinant $-1$, preserving area.

### From area to volume

Let $d$ again count dimensions. For a square matrix the determinant measures the signed volume of the transformed unit box. A useful algebraic definition assigns 1 to the identity, is linear in each column with the others fixed, and vanishes when two columns coincide. These rules mirror base times signed height. Holding the other edges fixed makes height a linear measurement perpendicular to their span. If those edges are already dependent, every such volume is zero.

Here is why the rules determine a calculation.

- Swapping two columns reverses sign. Put the same sum $u+v$ in both positions. Expand using linearity twice. The two repeated-column terms vanish, leaving the two opposite orders summing to zero.
- Adding a multiple of another column preserves the determinant. The extra term has a repeated column. Scaling one column scales the determinant by the same factor.
- Expand each column in coordinate unit vectors. Only terms using every unit vector once survive. Each surviving term has the product of its selected entries times the sign from reordering the axes.

More explicitly, for a square matrix $M$ of size $d$,

$$
\det M=\sum_{\pi}\operatorname{sgn}(\pi)\prod_{j=1}^d M_{\pi(j),j}.
$$

Here $\pi$ runs over all orderings of row indices, and $\prod$ multiplies one entry per column. The sign starts at $+1$ and flips for each pair that appears in reversed order. Swapping adjacent positions flips exactly one pair. Exchanging positions $k$ places apart takes $k$ adjacent swaps going out and $k-1$ coming back, an odd total. Thus a swap flips sign. This formula also proves existence: each term uses each column once, equal columns cancel in swapped pairs, and only the original ordering survives for the identity. For size two the orders $(1,2)$ and $(2,1)$ recover $ad-bc$.

Reading a selection by rows instead of columns gives the inverse ordering. Each reversed pair of positions corresponds to a reversed pair of values, so the sign stays the same. Hence $\det(M^\top)=\det M$ and the column rules also hold for rows.

This gives a practical shortcut. Eliminate entries below the diagonal using row additions and swaps. In the resulting **upper triangular** matrix, column one must select row one to avoid a zero below the diagonal. Column two must then select row two, and so on. Only the diagonal product can contribute. Multiply it by $-1$ per swap to undo the sign changes. If you divided a pivot row by its pivot, multiply that factor back too.

For example, swap the first two rows below and subtract twice the new first row from the last.

$$
\begin{pmatrix}0&2&0\\1&1&0\\2&3&3\end{pmatrix}
\longrightarrow
\begin{pmatrix}1&1&0\\0&2&0\\0&1&3\end{pmatrix}
\longrightarrow
\begin{pmatrix}1&1&0\\0&2&0\\0&0&3\end{pmatrix}.
$$

The second arrow subtracts half the second row from the last. The original determinant is $-1(1)(2)(3)=-6$, so the unit cube becomes a solid of volume 6 with reversed orientation.

**Why the multiplier works for other boxes.** Fix a square map $A$. As a function of the columns of $B$, $\det(AB)$ has the same linearity and repeated-column properties because $A$ is linear. At $B=I$ its value is $\det A$. The same expansion therefore gives $\det(AB)=\det A\det B$, including when $\det A=0$. Applying $B$ from section 2.2 and then $X$ multiplies area by $2(2)=4$. Indeed $XB$ gives $1(6)-2(1)=4$.

```python
def det2(matrix):
    (a, b), (c, d) = matrix
    return a*d - b*c

assert det2(X) == 2 and det2(C) == 0
assert det2(X @ B) == det2(X)*det2(B) == 4
cube = [[0, 2, 0], [1, 1, 0], [2, 3, 3]]
assert np.isclose(np.linalg.det(cube), -6)
```

The paired assignment unpacks two rows into four entries. For a square matrix, a missing pivot leaves a zero row after elimination and forces determinant zero. A full set of pivots gives a nonzero product. This proves that nonzero determinant and invertibility are equivalent in exact arithmetic. Ordinary determinants require square matrices. Rank still applies to rectangular ones.

**Pause 3.** Does a tiny determinant guarantee poor recovery? Multiplying both coordinates by $10^{-8}$ gives determinant $10^{-16}$ but treats both directions identically. Conversely multiplying one coordinate by $10^8$ and the other by $10^{-8}$ gives determinant 1 while undoing the second scaling amplifies absolute error by $10^8$. A determinant threshold alone cannot diagnose numerical reliability.

## Research check · Can a weight explain behavior?

On $C$, weights $(1,2)$ and $(2,1)$ predict $(3,3)$. On a new row $(1,0)$ they predict 1 and 2. The original measurements cannot distinguish them. To separate these two candidates, choose a row whose dot product with their difference is nonzero. In a real study first check whether such a feature combination is possible. Even uniquely recovered coefficients describe the assumed scoring rule. A causal claim about how a language model reasons would require separate evidence.

In the [practice notebook](../../notebooks/01-mathematical-foundations/02-linear-maps-and-systems.ipynb), change one feature while holding the rule fixed, compare exact and numerical rank and test how an extra observation separates competing explanations. All conclusions above can also be checked by hand.

## Exercises

Predict the outcome before calculating. Show the steps and check numerical answers by substitution or code. [Worked solutions](../../solutions/01-mathematical-foundations/02-linear-maps-and-systems.md) are separate.

1. For rows $(1,2),(0,-1),(3,1)$ and weights $(2,-1)$, predict the output shape and compute by rows and columns. Which input change adds the second column?
2. For $T(x,y)=(x-y,2x+y)$ recover the matrix from unit vectors. Does adding $(0,1)$ preserve linearity? Give a test.
3. Using $X,B$ from the chapter, apply both orders to $(2,-1)$. Verify the transpose identity for the product $XB$ by hand.
4. Solve $2v=4$, $u+v=5$ by elimination with a swap. Add $2u+2v=10$, then change its target to 11. Classify both extended systems.
5. Find all solutions of $u+2v=5$, $2u+4v=10$. Change only the second target to produce an impossible system. Why can no target give a unique solution?
6. For rows $(1,2,0),(2,4,1),(3,6,1)$ find the pivot columns, original column-space basis and null-space basis. Check rank–nullity.
7. Extend the null-space basis from exercise 6 to an input basis and verify independence of the two surviving images. Explain why this step works for any linear map.
8. Find the inverse of the matrix with rows $(2,1),(1,1)$ by solving for a general target. Verify both products. Does its transpose undo the map?
9. For rows $(0,2,1),(3,1,0),(0,0,4)$ compute signed and unsigned volume scaling. What changes if the last row is doubled?
10. Construct a $3\times2$ matrix where every reachable target has unique weights but some targets are unreachable. Give examples of each.
11. Replace the bottom-right entry of $C$ by $1+\delta$ for a positive number $\delta$. Hold the target at $(3,3+\epsilon)$. Solve for both weights. Evaluate at $\delta=10^{-6}$ with $\epsilon=0$ and $10^{-5}$. Explain the effect of measurement error.
12. Two prompt features always appear in the ratio $1:2$. Construct two different weight vectors giving identical scores on every such prompt. Suggest a distinguishing observation and state one claim this experiment cannot establish.

## Revision sheet and glossary

| Term | Question it answers |
|---|---|
| Row measurement | Which dot product produces this score? |
| Column | What changes if I increase one input coordinate by one? |
| Composition | Which map receives the intermediate vector? Read right to left. |
| Transpose | How can I transfer a weighted sum of outputs to the inputs? |
| Pivot and free variable | Which variables are determined once the free values are chosen? |
| Span and basis | What can be generated, and which independent directions suffice? |
| Column space and rank | Which outputs are possible, and how many independent output directions exist? |
| Null space and nullity | Which inputs map to zero, and how many independent choices are invisible? |
| Inverse and determinant | For a square map, can all inputs be recovered? A zero determinant means volume collapsed. |

**Decision rule.** First check for contradictions. If none exist, count free variables. Each one contributes a direction of ambiguity. Check any proposed solution by applying the original map.

### Mastery checklist

- [ ] I can predict dimensions and compute a product in two ways.
- [ ] I can derive the transpose rule and explain why reversing order matters.
- [ ] I can trace a pivot swap, classify all three outcomes and verify an inverse.
- [ ] I can find bases in the correct spaces and prove rank–nullity by basis extension.
- [ ] I can explain area loss, orientation reversal and the limits of determinant tests.
- [ ] I can design an observation that distinguishes two rules and limit my conclusion to the evidence.
