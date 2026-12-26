# Worked solutions · Linear maps and systems

[Return to the exercises](../../textbook/01-mathematical-foundations/02-linear-maps-and-systems.md#exercises)

## 1 · Two readings

Three rows give three scores. The row products are $2-2=0$, $0+1=1$ and $6-1=5$. By columns the same output is $2(1,0,3)-(2,-1,1)=(0,1,5)$. Add $(0,1)$ to the weights. The new output $(2,0,6)$ differs by exactly $(2,-1,1)$.

## 2 · Reconstruct the map

The unit vectors go to $(1,2)$ and $(-1,1)$. Put these in columns.

$$
\begin{pmatrix}1&-1\\2&1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
=\begin{pmatrix}x-y\\2x+y\end{pmatrix}.
$$

Adding $(0,1)$ sends zero to $(0,1)$, violating a necessary condition for linearity. Checking the full formula matters because knowing only the unit-vector images does not prove that an unknown function is linear.

## 3 · Product order

First $B$ gives $(2,-2)$, then $X$ gives $(0,-4)$. First $X$ gives $(1,-1)$, then $B$ gives $(1,-2)$. Transposing the product exchanges its two off-diagonal entries.

$$
(XB)^\top=
\begin{pmatrix}1&1\\2&6\end{pmatrix}
=\begin{pmatrix}1&0\\0&2\end{pmatrix}
\begin{pmatrix}1&1\\1&3\end{pmatrix}=B^\top X^\top.
$$

## 4 · Extra information or contradiction?

Swap the equations to place $u+v=5$ first. Divide $2v=4$ by 2 to get $v=2$, then subtract this equation from the first to get $u=3$. The third equation minus twice the first original sum equation gives $0=0$ at target 10. The two pivots still give a unique answer. At target 11 the same subtraction gives $0=1$, so no solution exists.

## 5 · A missing direction

Subtract twice the first row from the second. Everything cancels. Choose $v=t$ and obtain $(u,v)=(5-2t,t)$ for all real $t$. Substitution gives $2(5-2t)+4t=10$. Changing the second target to 11 yields $0=1$. The second coefficient row is always twice the first, so there can never be a second pivot. Every consistent system permits adding $(-2,1)$ to any solution.

## 6 · Bases

Subtract twice row one from row two and three times row one from row three. Both lower rows become $(0,0,1)$. Subtract row two from row three to leave zero. Pivots occur in positions 1 and 3, corresponding to Python indices 0 and 2. Take those columns from the original matrix.

$$
\text{Column basis: }\{(1,2,3),(0,1,1)\},\qquad
\text{Null basis: }\{(-2,1,0)\}.
$$

Indeed the reduced equations for zero output are $w_1+2w_2=0$ and $w_3=0$. The general solution is $w_2(-2,1,0)$. Rank 2 plus nullity 1 equals input dimension 3.

## 7 · Extend and map

Append $e_1$ and $e_3$ to $(-2,1,0)$. In a zero combination, the second coordinate forces the first coefficient to zero. The remaining two coefficients then vanish by positions one and three. The three vectors span because $e_2=(-2,1,0)+2e_1$. Their images are zero and the two original pivot columns. The first coordinate of a zero combination of the pivot columns forces the first coefficient to vanish, then the second coordinate forces the other to vanish.

In general, any combination of appended vectors mapping to zero belongs to the original null space. Expand it in the null basis. Independence of the extended basis makes all coefficients zero. Every input has an expansion in the extended basis, so the surviving images span all outputs.

## 8 · Undo the map

Let the output be $(p,q)$. Subtract $u+v=q$ from $2u+v=p$ to get $u=p-q$, then $v=q-u=2q-p$. Thus

$$
A=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
$$

$AA^{-1}$ has rows $(2-1,-2+2)$ and $(1-1,-1+2)$. The reverse product has rows $(2-1,1-1)$ and $(-2+2,-1+2)$. Both equal the identity. But $A^\top=A$ and $A^2e_1=(5,3)$, so transposition fails to undo this map.

## 9 · Signed volume

One swap of the first two rows makes the matrix upper triangular. Its diagonal product is $3(2)(4)=24$. Undo the sign change to obtain $-24$. Volume scales by 24 and orientation reverses. Doubling the final row doubles the signed multiplier to $-48$ and the unsigned multiplier to 48.

## 10 · Reachable yet restricted

Choose rows $(1,0),(0,1),(1,1)$. The image of $(u,v)$ is $(u,v,u+v)$. The first two outputs determine both inputs. Consequently $(2,3,5)$ has unique preimage $(2,3)$, while $(2,3,6)$ has none. Equivalently, the rank is 2 and the output dimension is 3.

## 11 · Sensitivity to error

Subtract $w_1+w_2=3$ from $w_1+(1+\delta)w_2=3+\epsilon$. The difference gives $\delta w_2=\epsilon$. With $\delta>0$ the unique answer is

$$
w_2=\epsilon/\delta,\qquad w_1=3-\epsilon/\delta.
$$

The first case yields $(3,0)$ and the second $(-7,10)$. Substitution into the second row gives $-7+10(1+10^{-6})=3+10^{-5}$. Here the second weight changes by one million times the score change. Exact uniqueness alone cannot ensure reliable estimates.

## 12 · Evidence for a particular weight

For a row $(t,2t)$, weights $(2,0)$ and $(0,1)$ both predict $2t$. Their difference $(2,-1)$ has zero dot product with every such row. A feasible observation $(1,1)$ separates them, giving 2 versus 1. If feature definitions force the ratio on all possible observations, no additional rows of this type will help. Even if the new row separates the rules, this comparison cannot establish that manipulating the first feature causes a change in model safety.
