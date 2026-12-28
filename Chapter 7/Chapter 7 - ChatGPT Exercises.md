# Joint Distributions

## Q41 Variance f a Projection

Let $X$ and $Y$ be two random variables satisfying
$$
\mathbb E[X]=\mathbb E[Y]=0,
$$
$$
\operatorname{Var}(X)=\operatorname{Var}(Y)=1,
$$
and
$$
\operatorname{Cov}(X,Y)=0.8.
$$
Let
$$
\mathbf R=\begin{bmatrix}X\\Y\end{bmatrix}
$$
and let
$$
\mathbf u=\begin{bmatrix}a\\b\end{bmatrix}
$$
be a constant unit vector, where $a,b\in\mathbb R$ and $a^2+b^2=1$.

Define the random variable $Z$ as the scalar projection of $\mathbf R$ onto $\mathbf u$:
$$
Z=\mathbf u^\top\mathbf R=aX+bY.
$$

(a) Find $\operatorname{Var}(Z)$ in terms of $a$ and $b$.

(b) Find the unit vector $\mathbf u$ that maximizes $\operatorname{Var}(Z)$.

(c) Find the unit vector $\mathbf u$ that minimizes $\operatorname{Var}(Z)$.

(d) Compare the results of (b) and (c) with the eigenvalues and corresponding unit eigenvectors of $\Sigma_{\mathbf R}$.

Answer:

(a)

$$
\begin{aligned}
\operatorname{Var}(Z) 
&= \operatorname{Var}(aX+bY) \\
&= \operatorname{Var}(aX)+\operatorname{Var}(bY)+2\operatorname{Cov}(aX,bY) \\
&= a^2\operatorname{Var}(X) + b^2 \operatorname{Var}(Y)+2ab\operatorname{Cov}(X,Y) \\
&= a^2 + b^2 + 1.6 \cdot ab \\
&= 1+1.6 \cdot ab
\end{aligned}
$$

(b)

Introduce a new parameter $\lambda$, and construct the Lagrangian:
$$
\mathcal L(a,b,\lambda)=1+1.6ab-\lambda(a^2+b^2-1).
$$
Take partial derivatives and set them equal to zero:
$$
\begin{cases}
\displaystyle\frac{\partial\mathcal L}{\partial a}
=1.6b-2\lambda a=0,\\[6pt]
\displaystyle\frac{\partial\mathcal L}{\partial b}
=1.6a-2\lambda b=0,\\[6pt]
\displaystyle\frac{\partial\mathcal L}{\partial\lambda}
=1-a^2-b^2=0.
\end{cases}
$$


(c)