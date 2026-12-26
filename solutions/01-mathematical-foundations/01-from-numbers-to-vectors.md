# Worked solutions · From numbers to vectors

[Return to the exercises](../../textbook/01-mathematical-foundations/01-from-numbers-to-vectors.md#exercises)

## 1 · Indexed sum

$1(-2)+2(0)+3(5)=-2+15=13$. Python starts at zero, so `x[2]` retrieves the third entry. After the swap the sum is $1(5)+2(0)+3(-2)=-1$. The change is $-14$. The same entries were assigned different multipliers.

## 2 · Construct and recover

$2u-3v=(4,-2)-(-3,9)=(7,-11)$. Subtract $u$ from both sides of $u+h=v$ to get $h=v-u=(-3,4)=-3e_1+4e_2$. Adding back gives $(2-3,-1+4)=(-1,3)=v$.

## 3 · Changing the population

Let $p$ be the fraction of short prompts. A scores $3p+4(1-p)=4-p$ and B scores $4p+3(1-p)=3+p$. At $p=0.8$ the scores are 3.2 and 3.8. At $p=0.2$ they are 3.8 and 3.2. Equality requires $4-p=3+p$, so $p=1/2$. For a prompt-level mean, each prompt must count equally and belong to exactly one of the two groups, with the same group weights for both systems. Use the actual group proportions for the population of interest.

## 4 · Geometry in three coordinates

Both sums of squares equal $1+4+4=9$, so both lengths are 3. The dot product is $2+2-4=0$. Both lengths are positive, so the angle is $90^\circ$. The displacement $y-x=(1,-1,-4)$ gives squared distance $1+1+16=18$. Expanding instead gives $9+9-2(0)=18$. The distance is $\sqrt{18}=3\sqrt{2}$.

## 5 · Cancellation

Distribute each dot product.

$$
\begin{aligned}
(x+y)\cdot(x+y)&=x\cdot x+2x\cdot y+y\cdot y,\\
(x-y)\cdot(x-y)&=x\cdot x-2x\cdot y+y\cdot y.
\end{aligned}
$$

Add the lines. The cross terms cancel, leaving $2\|x\|^2+2\|y\|^2$. For A and B the sum vector is $(7,7)$ and the difference is $(-1,1)$. Thus $98+2=2(25)+2(25)=100$.

## 6 · When the direct route ties

Both sides are nonnegative. Squaring and cancelling the two individual squared norms leaves $x\cdot y=\|x\|\|y\|$. Cauchy–Schwarz equality forces $y=tx$ for nonzero inputs. Substitute to obtain $t\|x\|^2=|t|\|x\|^2$. Hence $t>0$ under the nonzero assumption. Conversely any positive multiple satisfies the equality by scaling. With $t=-2$ the absolute dot product still reaches the bound, but the direct length is $\|-x\|=\|x\|$ and the two legs total $3\|x\|$.

## 7 · Competing rankings

Take query $(1,0)$ and candidates $(2,2)$ and $(1,0)$. Dot products are 2 and 1. Cosines are $2/\sqrt{8}=1/\sqrt{2}$ and 1. The first candidate's larger length more than compensates for its angle in a dot product. The second points exactly along the query.

## 8 · Defensive checks

For `[1,2]` and `[1]`, a zipped loop yields 1 despite an unmatched entry. Reject the pair before computing. For `[0,0]`, `scaled_length` returns zero, but `direction` must reject the input because division by zero is undefined. For `[1e200]`, naive squaring gives infinity. Even a product of two finite lengths may overflow. Scale each input before computing its unit direction. This code uses the chapter's `math`, `length` and `dot` definitions.

```python
def direction(x):
    if len(x) == 0 or not all(math.isfinite(t) for t in x):
        raise ValueError("Expected nonempty finite coordinates")
    m = max(abs(t) for t in x)
    if m == 0:
        raise ValueError("Undefined direction")
    z = [t / m for t in x]
    size = length(z)
    return [t / size for t in z]

def checked_cosine(x, y):
    if len(x) != len(y):
        raise ValueError("Dimension mismatch")
    return dot(direction(x), direction(y))

assert checked_cosine([1e200], [1e-200]) == 1
```

Here `all` requires every entry to pass `math.isfinite`, which rejects infinity and missing values represented by NaN. The scale cancels because both the vector and its length are divided by the same positive number.

## 9 · Units

After changing the first unit, the vectors are $(0.03,4)$ and $(0.04,3)$. The dot product is $12.0012$. The squared lengths are $16.0009$ and $9.0016$. Cosine becomes $12.0012/\sqrt{16.0009(9.0016)}\approx 0.999983$. The second entry dominates. Scaling both coordinates by $s=0.01$ multiplies the dot product by $s^2$ and the denominator by $|s|^2=s^2$, leaving 0.96. Scaling just one coordinate leaves the other term unchanged, so no common factor cancels in general.

## 10 · Example report

“Both systems average a three-percentage-point improvement under equal family weights, but the first loses three points on the third family while the second gains three there. These aggregate changes cannot establish safety on new prompts, so I would request paired outcomes on fresh prompts in each family, including separate annotations of harmful failures.”
