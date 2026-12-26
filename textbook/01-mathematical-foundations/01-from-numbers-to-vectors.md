# 01 · From numbers to vectors

[Module map](00-module-map.md) · Mathematical Foundations · **Deep**

**Opening question.** Two systems improve by the same average amount. Did they improve in the same way?

Imagine you evaluate short and long prompts separately. The entries below are changes in the percentage of answers judged correct. A change from 60% to 63% is **3 percentage points** (pp). We use the same two sets of prompts for each system and give the sets equal weight.

| System | Short prompts (pp) | Long prompts (pp) | Average change (pp) |
|---|---:|---:|---:|
| A | +3 | +4 | +3.5 |
| B | +4 | +3 | +3.5 |
| C | +6 | +8 | +7 |

Cover the last column. Which system has the same pattern of changes as A, scaled up? Which has the same average? Of B and C, which lies closer to A if we measure straight-line distance?

Keep those three questions separate. By the end you will be able to choose a measurement for each, derive it, compute it by hand and check it in Python. All data in this chapter are invented for arithmetic practice.

## Learning objectives

By the end of this chapter you can

- Represent measurements as a vector with ordered, labelled coordinates.
- Add, subtract and scale vectors by hand and in Python.
- Choose and calculate a norm, distance, dot product or cosine similarity for a given question.
- Normalize a nonzero vector and explain which information is lost.
- Prove the Cauchy–Schwarz and triangle inequalities and identify when equality holds.
- Diagnose numerical failures from overflow, underflow and nonfinite inputs.
- Explain why similarity scores alone cannot establish how a model reasons or behaves.

## Build Your Mental Model

Picture a sheet of squared paper. Start at the origin, the point labelled zero on both axes. Each step right means one more percentage point on short prompts. Each step up means one more point on long prompts. Draw one arrow from the origin to each system.

- To reach A, walk three steps right and four up.
- To reach B, swap the counts. The total number of steps stays seven. The endpoint moves.
- To reach C, repeat A's entire walk twice. The arrow gets longer while its direction stays fixed.

What would an arrow pointing left and up mean? Performance on short prompts fell while performance on long prompts rose. A negative coordinate is meaningful here.

The paper gives us a way to reason about two measurements. Nothing in the data requires these axes to count equally. One step on each axis looks equally long because **we chose the scale**. For a hundred prompt groups we can still keep the measurements in order and do the arithmetic, even though we cannot draw all the axes.

## 1.1 · Reading a mathematical expression

**Prerequisites.** Bring basic counting, addition and multiplication. No programming or prior vector knowledge is assumed.

### A short arithmetic check

Try these before continuing. The right column shows how to repair a missed step.

| Question | Reasoning |
|---|---|
| What is $3-(-2)$? | Undoing a decrease of two adds two, giving 5. |
| What is $(-3)^2$? | The superscript 2 means multiply the whole parenthesized number by itself. Two negative factors give $9$. |
| What is $\sqrt{9}$? | The square root sign selects the nonnegative number whose square is 9, hence 3. |
| What is $\frac{3+4}{2}$? | The bar groups the numerator. Add first and divide 7 into two equal parts to get 3.5. |
| If $2t+3=11$, what is $t$? | Subtract 3 from both sides, then divide both sides by 2. This gives $t=4$. Division by zero is undefined. |

The signs $<$ and $>$ mean less than and greater than. A bar underneath allows equality, as in $\le$ and $\ge$. The symbol $\ne$ means unequal.

A **scalar** here is one real number, such as $-2$, $0$ or $3.5$. The symbol $\mathbb R$ denotes the real numbers, the numbers on the continuous number line. A **variable** is a name for a value. Writing $2t$ means $2$ times $t$. An equals sign states that two expressions have the same value.

A **function** is a rule assigning exactly one output to each allowed input. For example, $f(t)=2t+3$ gives $f(4)=11$. The allowed inputs form its **domain**. The real-valued function $t\mapsto 1/t$ excludes zero. The arrow reads “maps to.”

### From one value to an indexed collection

Give the two measurements for A one name, $a$. Write $a_1=3$ and $a_2=4$. The lower number is an **index**, a position. It does not multiply the entry. Let $d$ count the positions, so $d=2$ here.

Three dots stand for continuing the same pattern. The Greek capital sigma means “add the following terms.” The index below it starts at 1 and stops at the number above it.

$$
\sum_{i=1}^{d} a_i = a_1 + \cdots + a_d.
$$

For two entries the expansion is simply $a_1+a_2$. To share the total equally across $d$ entries, divide by $d$. This gives the mean function

$$
m(a)=\frac{1}{d}\sum_{i=1}^{d}a_i=\frac{3+4}{2}=3.5.
$$

The same input always produces the same mean. Different inputs can also give that mean. Once you keep only 3.5, you cannot tell whether the original was A or B.

> **Pause 1.** Write down a third pair with mean 3.5. What would you need to record to distinguish it from A and B?

**Python translation.** You can follow every calculation on paper. To run the examples, use a Python 3 notebook and execute the code blocks in order. A cell is one group of instructions. In Jupyter, Shift+Enter runs the selected cell.

```python
a = [3.0, 4.0]
b = [4.0, 3.0]
c = [6.0, 8.0]

def mean(x):
    if len(x) == 0:
        raise ValueError("A mean needs at least one entry")
    total = 0.0
    for value in x:
        total = total + value
    return total / len(x)

assert a[0] == 3.0
assert mean(a) == mean(b) == 3.5
```

Square brackets make a list. Python counts positions from zero, so mathematical $a_1$ is `a[0]`. A decimal such as `3.0` asks for a floating-point number, a finite approximation to a real number. These small integers and halves are exactly representable.

`def` names a function and `x` is its local name for the input. Indentation groups instructions. `len` counts entries. `if` checks a condition and `raise` stops an invalid calculation with a message. Single `=` stores a value, while `==` compares values. The loop visits each entry once. Trace `total` through $0,3,7$. The last line of the function returns the quotient. An `assert` signals a failed expectation when its condition is false.

## 1.2 · Coordinates and linear combinations

A **vector** in $\mathbb R^d$ is an ordered collection of $d$ real coordinates, with addition and scalar multiplication defined below. We take $d$ to be a positive integer. Here **dimension** means the number of coordinate positions. We write vectors as columns. For compact inline examples, $(3,4)$ also denotes the column in the order shown.

$$
a=\begin{pmatrix}3\\4\end{pmatrix},\qquad
b=\begin{pmatrix}4\\3\end{pmatrix}.
$$

Equality requires equal dimensions and equality in every position. When interpreting data, also check the labels and units. Comparing the first entry of A with the first entry of a file ordered long first would silently compare different groups.

### Two operations from one recording rule

If two successive changes on short prompts are $x_1$ and $y_1$, the net change is $x_1+y_1$. Apply the same reasoning independently to every position. Repeating a change twice doubles each entry. We extend that scaling rule to any scalar $s$, including fractions and negative numbers.

$$
(x+y)_i=x_i+y_i,\qquad (sx)_i=sx_i.
$$

For $a$ and a subsequent change $h=(-1,2)$ this gives $a+h=(2,6)$. The vector $-a=(-3,-4)$ reverses the change. Their sum $a+(-a)=(0,0)$ is the **zero vector**, written $0$ when the dimension is clear. It leaves every vector unchanged under addition. Subtraction means adding the reverse, so $b-a=(1,-1)$ is the displacement taking A to B.

A **linear combination** scales vectors then adds them. For two vectors it has the form $sx+ty$. The scalars $s,t$ are called coefficients. They need not add to one. For example,

$$
2a-h=(6,8)-(-1,2)=(7,6).
$$

Let $e_1=(1,0)$ and $e_2=(0,1)$. Each changes exactly one coordinate by one unit. Then $3e_1+4e_2=(3,0)+(0,4)=a$. In $d$ dimensions, define $e_i$ to have 1 in position $i$ and zeros elsewhere. In the sum $\sum_{i=1}^d x_i e_i$, only the term with $i=j$ contributes to position $j$. That position therefore contains $x_j$. This proves the sum equals $x$ in every coordinate.

```python
def combine(s, x, t, y):
    if len(x) != len(y) or len(x) == 0:
        raise ValueError("Use equal, positive dimensions")
    result = []
    for xi, yi in zip(x, y):
        result.append(s * xi + t * yi)
    return result

h = [-1, 2]
assert combine(2, a, -1, h) == [7, 6]
assert combine(1, b, -1, a) == [1, -1]
assert combine(3, [1, 0], 4, [0, 1]) == a
```

`!=` means unequal. `or` accepts either failure condition. `zip` pairs matching entries, `*` multiplies and `append` adds one item to the result list. The dimension check matters because `zip` silently stops at the shorter list. Python lists also give `+` a different meaning. Try `[3, 4] + [1, 2]` and predict the length before running it.

## 1.3 · Dot products, lengths, angles and distances

### How much does each coordinate count?

Suppose the evaluation gives short prompts twice the weight of long prompts. For each three equally weighted slots, two carry the short score and one the long score. The weighted average for A is $(3+3+4)/3=10/3$. Group the repeated terms to get $(2/3)3+(1/3)4$.

That “multiply matching entries and add” operation is the **dot product**. For real vectors of equal dimension we write $x\cdot y$, also written $x^\top y$. The raised T reads “transpose” and indicates the first column is read across as a row. For now the sum completely defines the calculation.

$$
x\cdot y=\sum_{i=1}^{d}x_i y_i.
$$

A weighted average uses nonnegative weights summing to one. A dot product allows any real entries. For example $a\cdot b=3(4)+4(3)=24$, whereas $(1,-1)\cdot a=3-4=-1$ measures a contrast.

Two rules follow from arithmetic. Swapping the vectors preserves each product, hence the sum. Distributing inside each term gives

$$
x\cdot(sy+tz)
=\sum_i (sx_i y_i+tx_i z_i)
=s(x\cdot y)+t(x\cdot z).
$$

Here $\sum_i$ runs over all coordinates. For example $a\cdot(2b-a)=a\cdot(5,2)=23$, which also equals $2(24)-25$. These rules let us expand squared lengths later.

### Why square, add and take a square root?

**Figure 1 · Why the length is 5 even though the coordinates add to 7.** Hold the origin and A fixed. The two perpendicular legs show the changes on separate prompt groups. The direct arrow measures the length of their combined displacement. One grid step on either axis means one percentage point.

![A right triangle from the origin to (3, 0) to A at (3, 4). The arrow from the origin to A has length 5.](../../visualizations/01-mathematical-foundations/vector-length.png)

Starting at the origin, go 3 units right, then 4 up to A. To see why the diagonal length $r$ satisfies $r^2=3^2+4^2$, take four identical right triangles with legs $p,q$. Arrange one at each corner of a square of side $p+q$, alternating the legs along each side. Their diagonals enclose a square of side $r$ because the two acute angles of a right triangle add to a right angle. Subtract the four triangular areas from the large square.

$$
r^2=(p+q)^2-4\frac{pq}{2}=p^2+2pq+q^2-2pq=p^2+q^2.
$$

For A, $r=\sqrt{9+16}=5$. With another perpendicular coordinate, the previous diagonal and the new coordinate form the next right triangle. Repeating this reasoning gives the **Euclidean norm**, our choice of length in $d$ dimensions.

$$
\|x\|_2=\sqrt{x\cdot x}=\sqrt{\sum_i x_i^2}.
$$

Every squared term is nonnegative. Their sum is zero exactly when every coordinate is zero. Also $\|sx\|_2=\sqrt{s^2\sum_i x_i^2}=|s|\|x\|_2$, where $|s|$ is the distance of a number from zero. Thus $-2a$ has length 10 even though it points backwards. We abbreviate this norm as $\|x\|$ below.

> **Pause 2.** Both A and B have length 5. Sketch their endpoints. Where should an arrow measuring the change from A to B start and end?

**Distance** is the length of the displacement. Subtract the starting coordinates from the destination coordinates before measuring.

$$
D(a,b)=\|b-a\|=\sqrt{1^2+(-1)^2}=\sqrt{2},\qquad
D(a,c)=\|(3,4)\|=5.
$$

Both A and B have length 5. Their distance is positive. Length measures from the origin, which explains why subtracting two lengths would have given the wrong answer.

```python
import math

def dot(x, y):
    if len(x) != len(y) or len(x) == 0:
        raise ValueError("Use equal, positive dimensions")
    total = 0.0
    for xi, yi in zip(x, y):
        total = total + xi * yi
    return total

def length(x):
    return math.sqrt(dot(x, x))

def distance(x, y):
    return length(combine(1, y, -1, x))

assert dot(a, b) == 24
assert dot(a, combine(2, b, -1, a)) == 2 * dot(a, b) - dot(a, a) == 23
assert length(a) == 5 and length(combine(-2, a, 0, a)) == 10
assert math.isclose(dot([2/3, 1/3], a), 10/3)
assert math.isclose(distance(a, b), math.sqrt(2))
assert distance(a, c) == 5
```

`math` supplies numerical functions. `isclose` allows a small discrepancy caused by rounding. For the dot product, the algorithm starts with zero, accumulates one product per position and returns one number. On A and B its running totals are 0, 12 and 24. It performs $d$ multiplications with one running total. Doubling dimension roughly doubles the work. The displacement list in `distance` also stores $d$ numbers.

### Can a dot product be arbitrarily large if lengths are fixed?

Before using the dot product to measure direction, we need a bound. Take $a=(3,4)$ and $b=(4,3)$. Imagine trying to reach B by travelling some multiple $t$ of A. The leftover displacement is $b-ta$. Its squared length can never be negative.

For any vectors $x,y$ with $x\ne 0$, expand this observation using the two dot-product rules.

$$
0\le \|y-tx\|^2
= (y-tx)\cdot(y-tx)
=\|y\|^2-2t(x\cdot y)+t^2\|x\|^2.
$$

Why choose any particular $t$? We want the strongest restriction, so make the right side as small as possible. Use $(t-k)^2=t^2-2kt+k^2$. Factoring out $\|x\|^2$ from the terms containing $t$ makes $k=(x\cdot y)/\|x\|^2$. Add and subtract the missing square.

$$
\|y-tx\|^2
=\|x\|^2(t-k)^2+\|y\|^2-\frac{(x\cdot y)^2}{\|x\|^2}.
$$

At $t=k$ the first term vanishes. The remaining quantity must still be nonnegative. Multiply by the positive $\|x\|^2$, rearrange and take nonnegative square roots.

$$
(x\cdot y)^2\le \|x\|^2\|y\|^2
\quad\Longrightarrow\quad
|x\cdot y|\le \|x\|\|y\|.
$$

This is the **Cauchy–Schwarz inequality**. If $x=0$, both sides are zero directly. For $x\ne 0$, equality means the leftover length is zero at $t=k$, exactly when $y=kx$. Negative multiples count too.

Check the running example. With $k=24/25$, the leftover is $(28/25,-21/25)$, whose squared length is $(784+441)/625=49/25$. The formula gives $25-576/25=49/25$ as well. For C, $k=2$ leaves zero.

A useful consequence is the **triangle inequality**. A direct displacement cannot be longer than taking two legs in succession. Expand the left side and apply the bound.

$$
\|x+y\|^2=\|x\|^2+2x\cdot y+\|y\|^2
\le \|x\|^2+2\|x\|\|y\|+\|y\|^2
=(\|x\|+\|y\|)^2.
$$

Both lengths are nonnegative, so taking square roots preserves the comparison. For the legs $(3,0)$ and $(0,4)$, we get $5\le 3+4$. Together with the zero and scaling properties, this justifies calling Euclidean length a norm.

```python
k = dot(a, b) / dot(a, a)
leftover = combine(1, b, -k, a)
assert math.isclose(dot(leftover, leftover), 49/25)
assert abs(dot(a, b)) <= length(a) * length(b)
assert length(a) <= length([3, 0]) + length([0, 4])
```

## 1.4 · Unit vectors and similarity

### Remove length deliberately

A **unit vector** has length one. To obtain the direction of $x\ne 0$, scale it by $1/\|x\|$. The scaling rule proves that the result $\hat{x}=x/\|x\|$ has length $\|x\|/\|x\|=1$. This operation is called **normalization** here.

For A we obtain $(3/5,4/5)$. C gives $(6/10,8/10)$, exactly the same pair. If preserving the amount of improvement matters, keep the original length too. You can recover $x$ by multiplying $\hat{x}$ by $\|x\|$.

> **Pause 3.** Suppose you keep only the normalized vectors for A and C. Can you still tell which system improved more? Which single number would you save alongside each vector?

### Why does an angle appear?

An angle measures the turn between two directions. A quarter turn is $90^\circ$, a half turn $180^\circ$. Use the smaller turn, between $0^\circ$ and $180^\circ$. For a unit arrow making angle $\theta$ with the positive horizontal axis, its horizontal coordinate is called $\cos\theta$ (cosine), its vertical coordinate $\sin\theta$ (sine). Pythagoras gives $\cos^2\theta+\sin^2\theta=1$.

Consider two nonzero arrows of lengths $r$ and $s$. In the plane containing them, choose the first direction as horizontal. Their endpoints have coordinates $(r,0)$ and $(s\cos\theta,s\sin\theta)$. Turning the measuring axes together preserves the physical separation. For parallel arrows the vertical coordinate is zero. Compute the same squared separation two ways.

$$
\begin{aligned}
\|y-x\|^2
&=(s\cos\theta-r)^2+(s\sin\theta)^2\\
&=s^2(\cos^2\theta+\sin^2\theta)-2rs\cos\theta+r^2\\
&=s^2+r^2-2rs\cos\theta,\\
\|y-x\|^2&=s^2+r^2-2x\cdot y.
\end{aligned}
$$

Cancel the common terms and divide by $rs>0$. This motivates the definition in any dimension. Cauchy–Schwarz guarantees the quotient lies between $-1$ and $1$, so it always corresponds to an angle.

$$
\operatorname{cosine}(x,y)=\hat{x}\cdot\hat{y}
=\frac{x\cdot y}{\|x\|\|y\|}=\cos\theta.
$$

Aligned arrows give 1, perpendicular arrows give 0 and opposite arrows give $-1$. In formulas, $x\ne 0$ means at least one coordinate is nonzero. A zero dot product is called **orthogonality**. The zero vector is orthogonal to every vector by this algebraic definition, yet it has no direction. Cosine with a zero vector is undefined.

For A and B, cosine is $24/25=0.96$. The inverse cosine finds the angle whose cosine is 0.96, about $16.26^\circ$. For A and C, cosine is $50/(5\times10)=1$. Notice what happens when C is replaced by $-a$. The length remains 5 for $-a$, but its cosine with A is $-1$.

```python
def unit(x):
    size = length(x)
    if size == 0:
        raise ValueError("Cannot normalize a vector of zero length")
    return [xi / size for xi in x]

def cosine(x, y):
    return dot(unit(x), unit(y))

score = cosine(a, b)
assert math.isclose(score, 24/25)
assert math.isclose(cosine(a, c), 1)
assert math.isclose(cosine(a, [-3, -4]), -1)
assert math.isclose(length(unit(a)), 1)
angle = math.degrees(math.acos(max(-1.0, min(1.0, score))))
assert math.isclose(angle, 16.26, abs_tol=0.01)
```

The bracketed loop builds a list by dividing each coordinate by the same length. Python's inverse cosine returns **radians**, an angle unit in which a half turn is $\pi$ (about 3.14159). `degrees` converts the result. The inner `min` caps the score at 1 and `max` sets a floor of $-1$. Use this only for tiny rounding overshoots after validating the inputs. A score of 1.1 indicates an error to investigate. The last assertion allows 0.01 degree of absolute error.

**One more connection.** For two unit vectors, the squared-separation identity becomes

$$
\|\hat{x}-\hat{y}\|^2=2-2\operatorname{cosine}(x,y).
$$

A and B give $2-2(24/25)=2/25$. Direct subtraction of the normalized coordinates gives $(-1/5,1/5)$, confirming the result. Thus ranking by smallest distance after normalization agrees with ranking by largest cosine. Without normalization A is closer to B than C. After normalization C is the exact match.

**Predict before coding.** Given two nonzero vectors, how would you compare directions in a new language? The following pseudocode makes the failure cases explicit.

```text
check that the inputs have equal positive dimension and finite entries
for each vector:
    find its largest absolute entry
    reject zero, otherwise divide every entry by that maximum
    divide the resulting vector by its Euclidean length
return the sum of products of corresponding normalized entries
```

The extra scaling protects the calculation at extreme sizes. The next section shows why. Exercise 8 implements this version.

## 1.5 · Check the implementation against NumPy

NumPy is a Python library for numerical arrays. An array stores numbers with a **shape**, the count along each axis. Here `(2,)` means one axis with two entries. A one-dimensional array has no explicit row or column orientation. We use it for one vector. Reject mismatched shapes before computing. Some array operations automatically repeat values to fit another shape, a behavior called broadcasting.

```python
import numpy as np

u = np.array(a, dtype=float)
v = np.array(b, dtype=float)
assert u.shape == v.shape == (2,)
np.testing.assert_allclose(2*u - np.array(h), combine(2, a, -1, h))
assert np.isclose(u.mean(), mean(a))
assert np.isclose(np.dot(u, v), dot(a, b))
assert np.isclose(np.linalg.norm(v - u), distance(a, b))
un = u / np.linalg.norm(u)
vn = v / np.linalg.norm(v)
assert np.isclose(np.dot(un, vn), score)
assert np.isclose(np.linalg.norm(un - vn)**2, 2 - 2*score)
```

`dtype=float` asks for floating-point entries. Array subtraction pairs entries and `**2` squares a value. `np.dot` performs the multiplication and sum, while `np.linalg.norm` computes Euclidean length for these arrays. `assert_allclose` checks all corresponding numbers with rounding tolerance. Writing the operations on whole arrays is called **vectorization**. The underlying calculation still processes the coordinates.

### Where the classroom implementation fails

The loop examples assume finite real entries of moderate size. A computer stores only a limited range of numbers. Try a one-coordinate vector containing $10^{200}$. Its length is $10^{200}$, yet squaring first produces $10^{400}$, too large for an ordinary double-precision float. A very small nonzero coordinate can instead square to zero.

For a nonzero vector, let $m$ be its largest absolute entry. Then $x=m(x/m)$ and the scaling rule gives $\|x\|=m\|x/m\|$. The largest scaled coordinate now has absolute value 1. For $(3,4)$ this gives $4\sqrt{(3/4)^2+1}=5$. For the zero vector return zero before division.

`scaled_length` accepts a nonempty sequence of finite real coordinates. `math.isfinite` rejects both infinities and NaN (“not a number”). `all` requires every coordinate to pass. Check before finding the maximum so a value like `[0, math.nan]` cannot be mistaken for a zero vector.

```python
def scaled_length(x):
    if len(x) == 0 or not all(math.isfinite(xi) for xi in x):
        raise ValueError("Expected a nonempty vector of finite coordinates")
    m = max(abs(xi) for xi in x)
    if m == 0:
        return 0.0
    return m * length([xi / m for xi in x])

assert scaled_length(a) == 5
assert scaled_length([0, 0]) == 0
for value in [1e200, 1e-200]:
    assert math.isclose(scaled_length([value]), math.hypot(value))
```

`1e200` means $10^{200}$. `abs` takes absolute value and `max` selects the largest result. `math.hypot` is a library reference for Euclidean length. Scaling protects the intermediate squares. The final length can still exceed the available range. Nearly cancelling positive and negative dot-product terms can also lose precision.

In the [practice notebook](../../notebooks/01-mathematical-foundations/01-vector-practice.ipynb), change a scale factor, reverse a direction and compare direct and scaled calculations. Predict each change before running the cell. The angle slider isolates direction by keeping both lengths at one. As the angle increases from $0^\circ$ to $180^\circ$, cosine falls from 1 to $-1$ and the distance between the tips grows from 0 to 2. At $90^\circ$ the distance is $\sqrt{2}$.

## 1.6 · Return to the research question

| Comparison with A | Mean change (pp) | Dot product with A (pp²) | Distance from A (pp) | Cosine (unitless) |
|---|---:|---:|---:|---:|
| B | 3.5 | 24 | $\sqrt{2}$ | 0.96 |
| C | 7 | 50 | 5 | 1 |

B ties A on the equally weighted average and is closer in raw coordinates. C preserves A's direction. A researcher reporting “most similar” needs to name the measurement and justify what it discards.

A language model can also represent a piece of text by a list of numbers called an **embedding**. Unlike the two labelled prompt groups, individual coordinates may have no simple human interpretation. Compare vectors in a shared coordinate system. Even a cosine of 1 establishes only positive proportionality for nonzero vectors. It cannot establish identical reasoning or safe behavior.

**Measurement check.** If one file gives the short score in fractions and the long score in percentage points, A becomes $(0.03,4)$. Its direction changes because only one coordinate was rescaled. Normalizing the whole vector cannot undo a unit mismatch. Check labels and measurement units before choosing a geometry. With real prompts, also ask how many examples produced each rate and whether the same prompts were reused. The arithmetic alone says nothing about uncertainty.

### Scope and limitations

We treat embeddings as given. How models learn them and how to test whether cosine tracks similarity in meaning are outside this chapter. A high cosine alone gives no semantic guarantee.

Three further topics need separate study. **High-dimensional concentration** describes how quantities such as distances can cluster tightly under certain assumptions as dimensions increase. **Metric learning** uses data to learn a distance rule. **Representation anisotropy** means embeddings favor some directions over others, which can raise the baseline cosine even for unrelated texts.

## Exercises

Try these without the [worked solutions](../../solutions/01-mathematical-foundations/01-from-numbers-to-vectors.md). For each numerical problem, predict the sign or ordering first, show the arithmetic and verify with code.

1. **Read the notation.** For $x=(-2,0,5)$ expand $\sum_{i=1}^3 i x_i$. Which Python expression retrieves $x_3$? How does the weighted sum change if you swap the first and last entries?
2. **Construct and recover.** With $u=(2,-1)$ and $v=(-1,3)$ compute $2u-3v$. Find $h$ such that $u+h=v$. Verify by substitution and express $h$ using coordinate unit vectors.
3. **Choose weights.** Compare A and B with 80% of prompts short. Repeat with 20% short. Find the exact short-prompt weight where the ranking flips. State the assumption that makes this a prompt-level average.
4. **Measure.** For $x=(1,2,2)$ and $y=(2,1,-2)$ compute both lengths, dot product, angle and distance. Check the squared-distance identity two ways.
5. **Prove.** Derive $\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2$. Test it on A and B. Which terms cancel?
6. **Find the equality case.** For nonzero $x,y$, show exactly when $\|x+y\|=\|x\|+\|y\|$. Explain why $y=-2x$ gives equality in Cauchy–Schwarz but fails this test.
7. **Design a counterexample.** Choose a query and two nonzero candidates so the largest dot product and largest cosine select different candidates. Explain what made the ranking change.
8. **Debug.** Find three ways a loop over `zip(x,y)` followed by division by both lengths can mislead. Include mismatched dimensions, a zero input and an extreme finite input. Write checks and show the expected behavior.
9. **Investigate units.** Recompute the A–B cosine after dividing only the first coordinate of both by 100. Compare with dividing both coordinates by 100. Explain the difference algebraically.
10. **Transfer.** Two hypothetical systems change correctness on three prompt families by $(6,6,-3)$ and $(3,3,3)$ percentage points. Write a two-sentence result for a safety evaluation. Include one conclusion the data cannot support and one measurement you would request.

## Revision sheet and glossary

| Term | Meaning and quick check |
|---|---|
| Scalar, index, dimension | One number, a position, and the number of positions. For $x\in\mathbb R^d$, entry $x_i$ is a scalar. The symbol $\in$ means “belongs to.” |
| Linear combination | Scale and add matching coordinates. Check labels before pairing. |
| Dot product | Sum of pairwise products. Its value depends on size and direction. |
| Norm and distance | $\lVert x\rVert=\sqrt{x\cdot x}$ measures from zero. $\lVert x-y\rVert$ measures separation. |
| Orthogonality | $x\cdot y=0$. Only nonzero arrows have an angle. |
| Unit vector and cosine | Divide by length, then compare unit vectors by dot product. Check for zero first. |
| Cauchy–Schwarz | The absolute dot product is bounded by the product of lengths. Equality for nonzero inputs means one is a multiple of the other. |

### Mastery checklist

- [ ] I can reconstruct A, B and C from the opening description and explain why three comparisons give different answers.
- [ ] I can translate a sum into a loop, including the change in indexing.
- [ ] I can compute a linear combination, displacement, length, dot product and cosine by hand on new data.
- [ ] I can derive Euclidean length and the angle formula and prove Cauchy–Schwarz and the triangle inequality, including zero cases.
- [ ] I can justify the ranking equivalence after normalization and give a counterexample before normalization.
- [ ] I can implement and check the calculations, reject incompatible inputs and diagnose overflow or underflow.
- [ ] I can explain what a similarity score permits me to claim about model behavior.

**Stop here for review.** Revisit the first unchecked item and solve a fresh example before marking it complete.
