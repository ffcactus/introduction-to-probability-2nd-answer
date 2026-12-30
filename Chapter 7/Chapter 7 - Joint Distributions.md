# Joint Distributions

## Joint, Marginal, and Conditional Distributions

### Q1

Alice and Bob arrange to meet for lunch on a certain day at noon. However, neither is
known for punctuality. They both arrive independently at uniformly distributed times
between noon and 1 pm on that day. Each is willing to wait up to 15 minutes for the
other to show up. What is the probability they will meet for lunch that day?

Answer:

Let $X$ and $Y$ be the arriving time of Alice and Bob after noon in minutes respectively. Let
$$
Z = |X - Y|
$$

We have
$$
\begin{aligned}
P(\text{meet})
&= P(Z \le 15) \\
&= P(X - Y \le 15 \mid X \gt Y)P(X \gt Y) + P(Y - X \le 15 \mid Y \gt X)P(Y \gt X) \\
&= \frac{1}{2} (P(X - Y \le 15 \mid X \gt Y) + P(Y - X \le 15 \mid Y \gt X)) \\
\end{aligned}
$$

We have
$$
f_X(x) = \frac{1}{60}, \quad f_Y(y) = \frac{1}{60}
$$
and since $X$ and $Y$ are independent, we have
$$
f_{X,Y} = \frac{1}{60} \frac{1}{60}= \frac{1}{3600}
$$

So we have
$$
\begin{aligned}
P(X - Y \le 15 , X \gt Y)
&= \int_0^{15} \int_0^x f_{X,Y} (x, y) \, dy \, dx + \int_{15}^{60} \int_{x-15}^x f_{X,Y} (x, y) \, dy \, dx \\
&= \int_0^{15} \int_0^x \frac{1}{3600} \, dy \, dx + \int_{15}^{60} \int_{x-15}^x \frac{1}{3600} \, dy \, dx \\
&= \int_0^{15} \frac{x}{3600} \, dx + \int_{15}^{60} \frac{15}{3600} \, dx \\
&= \frac{1}{3600} \frac{225}{2} + \frac{15 \cdot 45}{3600} \\
&\approx 0.2188
\end{aligned}
$$

By symmetry, $P(X \gt Y) = 0.5$, So
$$
\begin{aligned}
P(X - Y \le 15 \mid X \gt Y)
&= \frac{P(X - Y \le 15 , X \gt Y)}{P(X \gt Y)}
&\approx 0.4376
\end{aligned}
$$

By symmetry, we have
$$
P(Y - X \le 15 \mid Y \gt X) = P(X - Y \le 15 \mid X \gt Y)
$$

Therefore,
$$
\begin{aligned}
P(\text{meet})
&= P(Z \le 15) \\
&= P(X - Y \le 15 \mid X \gt Y)P(X \gt Y) + P(Y - X \le 15 \mid Y \gt X)P(Y \gt X) \\
&= \frac{1}{2} (P(X - Y \le 15 \mid X \gt Y) + P(Y - X \le 15 \mid Y \gt X)) \\
&\approx 0.4376 \\
\end{aligned}
$$

### Q2

Alice, Bob, and Carl arrange to meet for lunch on a certain day. They arrive independently at uniformly distributed times between 1 pm and 1:30 pm on that day.

(a) What is the probability that Carl arrives first?

For the rest of this problem, assume that Carl arrives first at 1:10 pm, and condition on this fact.

(b) What is the probability that Carl will be waiting alone for more than 10 minutes?

(c) What is the probability that Carl will have to wait more than 10 minutes until his
party is complete?

(d) What is the probability that the person who arrives second will have to wait more
than 5 minutes for the third person to show up?

Answer:

(a) There is nothing that restrict the arriving order, so by symmetry, Carl has $1/3$ probability to be arrives first.

(b)

Let $X, Y, Z$ be the arriving time in minutes after 1 pm, for Alice, Bob and Carl, respectively.

We need to find
$$
P(X \gt Z + 10, Y \gt Z + 10 \mid Z = 10, Z \lt X, Z \lt Y)
$$

This can be simplified as:
$$
P(X \gt 20, Y \gt 20 \mid X \gt 10, Y \gt 10)
$$

By the definition of conditional probability and since $X$ and $Y$ are independent, we have
$$
\begin{aligned}
P(X \gt 20, Y \gt 20 \mid X \gt 10, Y \gt 10)
&= \frac{P(X \gt 20, Y \gt 20, X \gt 10, Y \gt 10)}{P(X \gt 10, Y \gt 10)} \\
&= \frac{P(X \gt 20, Y \gt 20)}{P(X \gt 10, Y \gt 10)} \\
&= \frac{P(X \gt 20) P(Y \gt 20)}{P(X \gt 10) P(Y \gt 10)} \\
&= \frac{(1 - \frac{20}{30})^2}{(1-\frac{10}{30})^2} \\
&= \frac{1}{4}
\end{aligned}
$$

(c)

By inclusion and exclusion rule, symmetric and the result from (b), we have
$$
\begin{aligned}
P(\text{Party formed after more than 10 minutes of Carl's arrive})
&= P(X \gt 20 \mid X \gt  10) + P(Y \gt 20 \mid Y \gt 10) - P(X \gt 20, Y \gt 20 \mid X \gt 10, Y \gt 10) \\
&= 2 P(X \gt 20 \mid X \gt  10) - \frac{1}{4} \\
&= 2 \frac{P(X \gt 20, X \gt 10)}{P(X \gt 10)} - \frac{1}{4} \\
&= 2 \frac{1-\frac{20}{30}}{1-\frac{10}{30}} - \frac{1}{4} \\
&= \frac{3}{4}
\end{aligned}
$$

(d)

Let
$$
B = P(X \gt 10, Y \gt 10)
$$

Conditioned on who comes second, we need to find
$$
P(Y \gt X + 5 \mid B) + P(X \gt Y + 5 \mid B).
$$

By symmetry it equals to
$$
\begin{aligned}
2 P(Y \gt X + 5 \mid B)
\end{aligned}
$$

We have
$$
\begin{aligned}
P(Y \gt X + 5 \mid B)
&= \int_{10}^{25} \int_{x + 5}^{30} f_{X,Y \mid X \gt 10, Y \gt 10}(x,y) \, dy \, dx \\
\end{aligned}
$$

and
$$
\begin{aligned}
f_{X,Y \mid X \gt 10, Y \gt 10}(x,y)
&= \frac{f_{X,Y}(x,y)}{P(X \gt 10)P(Y \gt 10)}
&= \frac{\frac{1}{900}}{\frac{4}{9}}
&= \frac{1}{400}
\end{aligned}
$$

so
$$
\begin{aligned}
P(Y \gt X + 5 \mid B)
&= \int_{10}^{25} \int_{x + 5}^{30} \frac{1}{400} \, dy \, dx \\
&= \frac{1}{400} \int_{10}^{25} (25 - x) \, dx \\
&= \frac{1}{400}(25 \cdot 15 - \int_{10}^{25}x \, dx) \\
&= \frac{1}{400}(375 - \frac{525}{2}) \\
&= \frac{9}{32} \\
\end{aligned}
$$

Therefore, the result is
$$
\frac{9}{16}
$$

### Q3

One of two doctors, Dr. Hibbert and Dr. Nick, is called upon to perform a series of $n$ surgeries. Let $H$ be the indicator r.v. for Dr. Hibbert performing the surgeries, and suppose that $\mathbb{E}[H] = p$. Given that Dr. Hibbert is performing the surgeries, each surgery is successful with probability $a$, independently. Given that Dr. Nick is performing the surgeries, each surgery is successful with probability $b$, independently. Let $X$ be the number of successful surgeries.

(a) Find the joint PMF of $H$ and $X$.

(b) Find the marginal PMF of $X$.

(c) Find the conditional PMF of $H$ given $X=k$.

Answer:

(a)

We have
$$
\begin{aligned}
P(X=x \mid H = 1) = \binom{n}{x} a^x (1-a)^{n-x}
\end{aligned}
$$

and
$$
\begin{aligned}
P(X=x \mid H = 0) = \binom{n}{x} b^x (1-b)^{n-x}
\end{aligned}
$$

Since
$$
P(H=h, X=x) = P(X=x \mid H=h) P(H=h)
$$

We have,
$$
\begin{aligned}
P(H = h, X = x)
&=
\begin{cases}
\binom{n}{x} a^x (1-a)^{n-x} p & \text{for $h = 1$ and $0 \le x \le n$,} \\
\binom{n}{x} b^x (1-b)^{n-x} (1-p) & \text{for $h = 0$ and $0 \le x \le n$,} \\
0 & \text{otherwise.}
\end{cases}
\end{aligned}
$$

(b)

$$
\begin{aligned}
P(X=x)
&= P(X=x \mid H=1)P(H=1) + P(X=x \mid H=0)P(H=0) \\
&= \binom{n}{x} (a^x (1-a)^{n-x} p + b^x (1-b)^{n-x} (1-p))
\end{aligned}
$$

(c)

$$
\begin{aligned}
P(H=h \mid X=k)
&=\frac{P(X=k \mid H=h)P(H=h)}{P(X=k)} \\
&=
\begin{cases}
\frac{a^x (1-a)^{n-x} p}{a^x (1-a)^{n-x} p + b^x (1-b)^{n-x} (1-p)} & \text{for $h=1$,} \\
\frac{b^x (1-b)^{n-x} (1-p)}{a^x (1-a)^{n-x} p + b^x (1-b)^{n-x} (1-p)} & \text{for $h=0$.} \\
\end{cases}
\end{aligned}
$$

### Q4

A fair coin is flipped twice. Let $X$ be the number of Heads in the two tosses, and $Y$ be
the indicator r.v for the tosses landing the same way.

(a) Find the joint PMF of $X$ and $Y$.

(b) Find the marginal PMFs of $X$ and $Y$.

(c) Are $X$ and $Y$ independent?

(d) Find the conditional PMFs of $Y$ given $X=x$ and of $X$ given $Y=y$.

Answer:

(a)

The joint PMF is
$$
\begin{aligned}
P(X=x, Y=y)
&= P(X=x \mid Y=y)P(Y=y) \\
\end{aligned}
$$

Since $P(Y=y) = 1/2$ no matter $y=0$ or $y = 1$, we have
$$
\begin{aligned}
P(X=x, Y=y)
&= \frac{1}{2} P(X=x \mid Y=y) \\
\end{aligned}
$$

When $y=0$, there must be a head and a tail, so we have
$$
P(X=1, Y=0) = \frac{1}{2}
$$
and
$$
P(X=0, Y=0) = P(X=2, Y=0) = 0
$$

When $y=1$, there are either two head or two tail, so we have
$$
P(X=0, Y=1) = P(X=2, Y=1) = \frac{1}{4}
$$
and
$$
P(X=1, Y=1) = 0
$$

(b)

Based on the result of (a), we have
$$
P(X=0) = 0 + 0 + \frac{1}{4} = \frac{1}{4} \\
P(X=1) = \frac{1}{2} + 0 = \frac{1}{2} \\
P(X=2) = 0 + \frac{1}{4} = \frac{1}{4} \\
P(Y=0) = \frac{1}{2} + 0 + 0 = \frac{1}{2} \\
P(Y=1) = \frac{1}{4} + \frac{1}{4} + 0 = \frac{1}{2} \\
$$

(c)

Because
$$
P(X=0,Y=0) = 0, \qquad \text{but} \qquad P(X=0)P(Y=0) = \frac{1}{4} \frac{1}{2} = \frac{1}{8}
$$

Therefore, $X$ and $Y$ are no independent. Intuitively, if we know the two faces are different, we know $X=1$.

(d)

$$
P(Y=0 \mid X=0) = 0 \\
P(Y=1 \mid X=0) = 1 \\
P(Y=0 \mid X=1) = 1 \\
P(Y=1 \mid X=1) = 0 \\
P(Y=0 \mid X=2) = 0 \\
P(Y=1 \mid X=2) = 1 \\
$$

$$
P(X=0 \mid Y=0) = 0 \\
P(X=1 \mid Y=0) = 1 \\
P(X=0 \mid Y=0) = 0 \\
P(X=0 \mid Y=1) = \frac{1}{2} \\
P(X=1 \mid Y=1) = 0 \\
P(X=0 \mid Y=1) = \frac{1}{2} \\
$$

### Q5

A fair die is rolled, and then a coin with probability $p$ of Heads is flipped as many times
as the die roll says, e.g., if the result of the die roll is a 3, then the coin is flipped 3
times. Let $X$ be the result of the die roll and $Y$ be the number of times the coin lands
Heads.

(a) Find the joint PMF of $X$ and $Y$. Are they independent?

(b) Find the marginal PMFs of $X$ and $Y$.

(c) Find the conditional PMFs of $Y$ given $X=x$ and of $Y$ given $X=x$.

Answer:

(a)

$$
\begin{aligned}
P(X=x, Y=y)
&= P(Y=y \mid X=x) P(X=x) \\
&= \frac{1}{6} \binom{x}{y} p^y(1-p)^{x-y}
\end{aligned}
$$

for $x=1,\ldots,6$ and $0 \le y \le x$. Otherwise, $P(X=x, Y=y) = 0$. Obviously, if $0 \lt p \le 1$, knowing $X$ will change the probability distribution of $Y$, it changes the support of $Y$. When $p=0$, $X$ and $Y$ are independent.

(b)

$$
\begin{aligned}
P(X=x)
&= \sum_{y=0}^x P(X=x, Y=y) \\
&= \frac{1}{6} \sum_{k=0}^x \left( \binom{x}{k} p^k (1-p)^{x-k} \right) \\
&= \frac{1}{6}
\end{aligned}
$$

$$
\begin{aligned}
P(Y=y)
&= \sum_{x=\max(1,y)}^6 P(X=x, Y=y) \\
\end{aligned}
$$

(c)

By the definition of conditional probability, we have
$$
\begin{aligned}
P(X=x \mid Y = y)
&= \frac{P(X=x, Y=y)}{P(Y=y)} \\
&= \frac{\binom{x}{y} p^y(1-p)^{x-y}}{\sum_{k=\max(1,y)}^6 \binom{k}{y} p^y(1-p)^{k-y}}
\end{aligned}
$$

$$
\begin{aligned}
P(Y=y \mid X=x)
&= \frac{P(X=x, Y=y)}{P(X=x)} \\
&= \binom{x}{y} p^y(1-p)^{x-y}
\end{aligned}
$$

### Q6

A committee of size $k$ is chosen from a group of $n$ women and $m$ men. All possible committees of size $k$ are equally likely. Let $X$ and $Y$ be the numbers of women and men on the committee, respectively.

(a) Find the joint PMF of $X$ and $Y$. Be sure to specify the support.

(b) Find the marginal PMF of $X$ in two different ways: by doing a computation using the joint PMF, and using a story.

(c) Find the conditional PMF of $Y$ given that $X=x$.

Answer:

(a)

If we only look at $X$, we have $X \sim \operatorname{HGeom}(n, m, k)$. Since $X+Y=k$, given $X = x$, for $0 \le x \le \min(k,n)$, the probability that $P(Y = k-x) = 1$.

Therefore,
$$
\begin{aligned}
P(X=x, y=y)
&= P(X=x) P(Y=y \mid X=x) \\
&= \frac{\binom{n}{x} \binom{m}{k-x}}{\binom{n+m}{k}}
\end{aligned}
$$
for $x, y$ are integers, and $\max(0, k-m) \le x \le \min(k,n)$, and $x+y=k$. Otherwise, $P(X=x, y=y) = 0$.

(b)

After exclude the zero joint probability, we have

$$
\begin{aligned}
P(X=x)
&= P(X=x, Y=k-x) \\
&= \frac{\binom{n}{x} \binom{m}{k-x}}{\binom{n+m}{k}}
\end{aligned}
$$

This follows the exact story of Hypergeometric distribution.

(c)

Since knowing $X$ directly determine the value of $Y$ we have
$$
P(Y=y \mid X=x) =
\begin{cases}
1 & x+y=k, \\
0 & \text{otherwise}.
\end{cases}
$$

### Q7

A stick of length $L$ (a positive constant) is broken at a uniformly random point $X$. Given that $X=x$, another breakpoint $Y$ is chosen uniformly on the interval $[0,x]$.

(a) Find the joint PDF of $X$ and $Y$. Be sure to specify the support.

(b) We already know that the marginal distribution of $X$ is $\operatorname{Unif}(0,L)$. Check that marginalizing out $Y$ from the joint PDF agrees that this is the marginal distribution of $X$.

(c) We already know that the conditional distribution of $Y$ given $X=x$ is $\operatorname{Unif}(0,x)$. Check that using the definition of conditional PDFs (in terms of joint and marginal PDFs) agrees that this is the conditional distribution of $Y$ given $X=x$.

(d) Find the marginal PDF of $Y$.

(e) Find the conditional PDF of $X$ given $Y=y$.

Answer:

(a)

$$
\begin{aligned}
f_{X,Y}(x,y)
&= f_X(x) f_{Y \mid X}(y \mid x) \\
&= \frac{1}{L} \frac{1}{x} \\
&= \frac{1}{xL}
\end{aligned}
$$

for $0 \lt y \lt x \lt L$. Otherwise, $f_{X,Y}(x, y) = 0$.

(b)

$$
\begin{aligned}
f_X(x)
&= \int_0^x f_{X,Y}(x,y) \, dy \\
&= \frac{1}{xL}(x-0) \\
&= \frac{1}{L}
\end{aligned}
$$

So the marginal distribution of $X$ is $\operatorname{Unif}(0, L)$.

(c)

$$
\begin{aligned}
f_{Y \mid X=x}(y \mid x)
&= \frac{f_{X,Y}(x,y)}{f_X(x)}
&= \frac{\frac{1}{xL}}{\frac{1}{L}} \\
&= \frac{1}{x}
\end{aligned}
$$

So the conditional distribution of $Y$ given $X=x$ is $\operatorname{Unif}(0,x)$.

(d)

$$
\begin{aligned}
f_Y(y)
&= \int_y^L f_{X,Y}(x,y) \, dx \\
&= \int_y^L \frac{1}{xL} \, dx \\
&= \frac{1}{L} \ln(x) \Big|_y^L \\
&= \frac{\ln(L) - \ln(y)}{L}
\end{aligned}
$$

(e)

$$
\begin{aligned}
f_{X \mid Y}(x \mid y)
&= \frac{f_{X,Y}(x,y)}{f_Y(y)} \\
&= \frac{\frac{1}{xL}}{\frac{\ln(L) - \ln(y)}{L}} \\
&= \frac{1}{x(\ln(L) - \ln(y))}
\end{aligned}
$$
for $0 \lt y \lt x \lt L$. Otherwise, $f_{X \mid Y}(x \mid y) = 0$.

### Q8

(a) Five cards are randomly chosen from a standard deck, one at a time with replacement. Let $X,Y,Z$ be the numbers of chosen queens, kings, and other cards. Find the joint PMF of $X,Y,Z$.

(b) Find the joint PMF of $X$ and $Y$.

Hint: In summing the joint PMF of $X,Y,Z$ over the possible values of $Z$, note that most
terms are 0 because of the constraint that the number of chosen cards is five.

(c) Now assume instead that the sampling is without replacement (all 5-card hands are
equally likely). Find the joint PMF of $X,Y,Z$.

Hint: Use the naive definition of probability.

Answer:

(a)

Let $\mathbf{X} = (X, Y, Z)$, $\mathbf{p}=(1/13, 1/13, 11/13)$, we have $\mathbf{X} \sim \operatorname{Mult}_3(5, \mathbf{p})$. Therefore, for $x, y, z \in \{ 0,1,2,3,4,5 \}$ and $x+y+z=5$, we have
$$
P(X=x, Y=y, Z=z) = \frac{5!}{x! y! z!} (\frac{1}{13})^x (\frac{1}{13})^y (\frac{11}{13})^z .
$$
Otherwise, $P(X=x, Y=y, Z=z) = 0$.

(b)

The joint PMF of $X$ and $Y$ is
$$
P(X=x, Y=y) = \sum_z P(X=x, Y=y, Z=z)
$$

Since $X+Y+Z=5$, we have
$$
\begin{aligned}
P(X=x, Y=y)
&= P(X=x, Y=y, Z=5-x-y) \\
&= \frac{5!}{x! y! (5-x-y)!} (\frac{1}{13})^x (\frac{1}{13})^y (\frac{11}{13})^{5-x-y} .
\end{aligned}
$$
for $x,y\in\{0,1,2,3,4,5\}$, and $x+y \le 5$. Otherwise, it equals 0.

(c)

Without replacement, the possible way to select 5 cards is
$$
\binom{52}{5}
$$

The possible way to pick up $x$ queens, $y$ kings and $z$ others is
$$
\binom{4}{x} \binom{4}{y} \binom{48}{z}
$$

From the native definition of probability we have
$$
P(X=x,Y=y,Z=z) = \frac{\binom{4}{x} \binom{4}{y} \binom{48}{z}}{\binom{52}{5}}
$$

for $0 \le x \le 4$ and $0 \le y \le 4$ and $0 \le z \le 5$ and $x+y+z=5$. Otherwise, it equals 0.

### Q9

Let $X$ and $Y$ be i.i.d. $\operatorname{Geom}(p)$, and $N=X+Y$.

(a) Find the joint PMF of $X,Y,N$.

(b) Find the joint PMF of $X$ and $N$.

(c) Find the conditional PMF of $X$ given $N=n$, and give a simple description in words
of what the result says.

Answer:

(a)

Since $N=X+Y$, $P(X=x, Y=y, N=n)$ is none zero only when $n=x+y$, so
$$
\begin{aligned}
P(X=x, Y=y, N=n)
&=P(X=x, Y=y, N=x+y) \\
&= P(X=x) P(Y=y, N=x+y \mid X=x) \\
&= P(X=x) P(Y=y) \\
&= (1-p)^{x+y} p^2
\end{aligned}
$$
for non-negative integer $x, y, n$ and $x+y=n$. The joint PMF is zero otherwise.

(b)

Based on the result from (a), we have
$$
\begin{aligned}
P(X=x, N=n)
&= P(X=x, Y=n-x) \\
&= (1-p)^{n} p^2 \\
\end{aligned}
$$
for non-negative integer $x, n$ and $x \le n$. The joint PMF is zero otherwise.

(c)

$$
\begin{aligned}
P(X=x \mid N=n)
&= \frac{P(X=x, N=n)}{P(N=n)} \\
&= \frac{P(X=x, N=n)}{\sum_{i=0}^n P(X=i, N=n)} \\
&= \frac{(1-p)^{n} p^2}{(n+1) (1-p)^n p^2} \\
&= \frac{1}{n+1}
\end{aligned}
$$
for non-negative integer $x, n$ and $x \le n$. It is zero otherwise.

In words, given $N=n$, $X$ is uniformly distributed over $\{0, 1, \ldots, n\}$:
$$
X \mid N=n \sim \operatorname{DUnif}(0,n)
$$

### Q10

Let $X$ and $Y$ be i.i.d. $\operatorname{Expo}(\lambda)$, and $T= X+Y$.

(a) Find the conditional CDF of $T$ given $X=x$. Be sure to specify where it is zero.

(b) Find the conditional PDF $f_{T \mid X}(t \mid x)$, and verify that it is a valid PDF.

(c) Find the conditional PDF $f_{X \mid T}(x \mid t)$, and verify that it is a valid PDF.

Hint: This can be done using Bayes’ rule without having to know the marginal PDF of
$T$, by recognizing what the conditional PDF is up to a normalizing constant—then the
normalizing constant must be whatever is needed to make the conditional PDF valid.

(d) In Example 8.2.4, we will show that the marginal PDF of $T$ is $f_T(t) = λ^2te^{−\lambda t}$, for
$t \gt 0$. Give a short alternative proof of this fact, based on the previous parts and Bayes’
rule.

Answer:

(a)

$$
\begin{aligned}
F_{T|X}(t \mid x)
&= P(T \le t \mid X=x) \\
&= P(Y \le t-x \mid X=x) \\
&= P(Y \le t-x) \\
&= 1-e^{-\lambda (t-x)}
\end{aligned}
$$

for $0 \lt x \lt t$, otherwise it's 0.

(b)

$$
\begin{aligned}
f_{T \mid X}(t \mid x)
&= \frac{f_{X,T}(x,t)}{f_X(x)} \\
&= \frac{f_{X,Y}(x,t-x)}{f_X(x)} \\
&= \frac{f_X(x) f_Y(t-x)}{f_X(x)} \\
&= f_Y(t-x) \\
&= \lambda e^{-\lambda (t-x)}
\end{aligned}
$$

For a fixed $x$, we have
$$
\begin{aligned}
\int_x^{+\infty} \lambda e^{-\lambda (t-x)} \, dt
&= \int_x^{+\infty} \lambda e^{\lambda x} e^{-\lambda t} \, dt \\
&= \lambda e^{\lambda x} \int_x^{+\infty} e^{-\lambda t} \, dt \\
&= \lambda e^{\lambda x} (-\frac{e^{-\lambda t}}{\lambda})\Big|_x^{+\infty} \\
&= \lambda e^{\lambda x} (0 + \frac{e^{-\lambda x}}{\lambda} ) \\
&= 1
\end{aligned}
$$

(c)

$$
\begin{aligned}
f_{X \mid T}(x \mid t)
&= \frac{f_X(x) f_{T \mid X}(t \mid x)}{f_T(t)} \\
&= \frac{\lambda e^{-\lambda x} \lambda e^{-\lambda (t-x)}}{f_T(t)} \\
&= \frac{\lambda^2 e^{-\lambda t}}{f_T(t)}.
\end{aligned}
$$

Given $T=t$, it is a fixed value. $f_T(t)$ must be the value that normalize it. So we have
$$
\begin{aligned}
\int_0^t \frac{\lambda^2 e^{-\lambda t}}{f_T(t)} \, dx = 1
&\iff \frac{\lambda^2 e^{-\lambda t}}{f_T(t)}t = 1
&\iff f_T(t) = t \lambda^2 e^{-\lambda t}
\end{aligned}
$$

Therefore,
$$
f_{X \mid T}(x \mid t) = \frac{\lambda^2 e^{-\lambda t}}{t \lambda^2 e^{-\lambda t}} = \frac{1}{t}
$$

(d)

See the result from (c).

### Q11

Let $X,Y,Z$ be r.v.s such that $X \sim \mathcal{N}(0,1)$ and conditional on $X=x$, $Y$ and $Z$ are
i.i.d. $\mathcal{N}(x,1)$.

(a) Find the joint PDF of $X,Y,Z$.

(b) By definition, $Y$ and $Z$ are conditionally independent given $X$. Discuss intuitively
whether or not $Y$ and $Z$ are also unconditionally independent.

(c) Find the joint PDF of $Y$ and $Z$. You can leave your answer as an integral, though the integral can be done with some algebra (such as completing the square) and facts about the Normal distribution.

Answer:

(a)

$$
\begin{aligned}
f_{X,Y,Z}(x,y,z)
&= f_X(x) f_{Y,Z \mid X}(y,z \mid x) \\
&= f_X(x) f_{Y \mid X}(y \mid x) f_{Z \mid X}(z \mid x) \\
&= \varphi(x) \varphi(y-x) \varphi(z-x)
\end{aligned}
$$

for real $x,y,z$.

(b)

Knowing $Y=y$ will update our belief to the $\mathbb{E}[Y]$, and since $\mathbb{E}[Y
\mid X=x] = \mathbb{E}[Z \mid X=x] = x$, it will also update our belief of the distribution of $Z$.

(c)

$$
\begin{aligned}
f_{Y,Z}(y,z)
&= \int_{-\infty}^{+\infty} \varphi(x) \varphi(y-x) \varphi(z-x) \, dx \\
&= \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} e^{-x^2 / 2} \frac{1}{\sqrt{2 \pi}} e^{-(y-x)^2 / 2} \frac{1}{\sqrt{2 \pi}} e^{-(z-x)^2 / 2} \, dx \\
&= \frac{1}{2 \pi} \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(- \frac{3x^2+y^2+z^2-2xy-2xz}{2}) \, dx \\
&= \frac{1}{2 \pi} \exp(-\frac{y^2+z^2}{2}) \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{3x^2-2xy-2xz}{2}) \, dx \\
\end{aligned}
$$

Note that
$$
\begin{aligned}
3x^2-2xy-2xz
&= 3(x^2 - \frac{2(y+z) x}{3}) \\
&= 3(x^2 - \frac{2(y+z) x}{3} + \frac{(y+z)^2}{9} - \frac{(y+z)^2}{9}) \\
&= 3 ((x-\frac{y+z}{3})^2 - \frac{(y+z)^2}{9})
\end{aligned}
$$

Let
$$
t=\frac{y+z}{3}
$$
we have
$$
\begin{aligned}
f_{Y,Z}(y,z)
&= \frac{1}{2 \pi} \exp(-\frac{y^2+z^2}{2}) \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{3((x-t)^2 - t^2)}{2}) \, dx \\
&= \frac{1}{2 \pi} \exp(-\frac{y^2+z^2}{2}) \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{3((x-t)^2 - t^2)}{2}) \, dx \\
&= \frac{1}{2 \pi} \exp(-\frac{y^2+z^2 -3t^2}{2}) \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{(\sqrt{3}(x-t))^2}{2}) \, dx \\
\end{aligned}
$$

Let $u = \sqrt{3}(x-t)$, we have
$$
\begin{aligned}
\int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{(\sqrt{3}(x-t))^2}{2}) \, dx
&= \frac{1}{\sqrt{3}} \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}} \exp(-\frac{u^2}{2}) \, du \\
&= \frac{1}{\sqrt{3}}
\end{aligned}
$$

So, we have
$$
\begin{aligned}
f_{Y,Z}(y,z)
&= \frac{1}{2 \sqrt{3} \pi} \exp(-\frac{y^2+z^2 -3t^2}{2}) \\
&= \frac{1}{2 \sqrt{3} \pi} \exp(- \frac{y^2 + z^2 - yz}{3})
\end{aligned}
$$

### Q12

Let $X \sim \operatorname{Expo}(\lambda)$, and let $c$ be a positive constant.

(a) If you remember the memoryless property, you already know that the conditional
distribution of $X$ given $X \gt c$ is the same as the distribution of $c+X$ (think of waiting
$c$ minutes for a “success” and then having a fresh $\operatorname{Expo}(\lambda)$ additional waiting time).
Derive this in another way, by finding the conditional CDF of $X$ given $X \gt c$ and the conditional PDF of $X$ given $X \gt c$.

(b) Find the conditional CDF of $X$ given $X \lt c$ and the conditional PDF of $X$ given $X \lt c$.

Answer:

(a)

The conditional CDF is
$$
\begin{aligned}
F_{X | c}(x)
&= P(X \lt x \mid X \gt c) \\
&= \frac{P(X \lt x, X \gt c)}{P(X \gt c)} \\
&= \frac{P(c \lt X \lt x)}{P(X \gt c)} \\
&= \frac{P(X \lt x) - P(X \lt c)}{P(X \gt c)} \\
&= \frac{1 - e^{-\lambda x} - 1 + e^{-\lambda c}}{e^{-\lambda c}} \\
&= \frac{e^{-\lambda c} - e^{-\lambda x}}{e^{-\lambda c}} \\
&= 1 - e^{-\lambda(x-c)}
\end{aligned}
$$
for $0 \lt c \lt x$, and zero otherwise.

So the conditional PDF is
$$
\begin{aligned}
f_{X \mid c}(x \mid c)
&= \frac{d}{dx} \left( 1 - e^{-\lambda(x-c)} \right)\\
&= - e^{-\lambda(x-c)} (-\lambda) \\
&= \lambda e^{-\lambda (x-c)} \\
\end{aligned}
$$
for $0 \lt c \lt x$, and zero otherwise. Therefore we have
$$
X-c \mid X \gt c \sim \operatorname{Expo}(\lambda)
$$

(b)

The conditional CDF of $X$ given $X \lt c$ is
$$
\begin{aligned}
F_{X \mid c}(x \mid c)
&= P(X \lt x \mid X \lt c) \\
&= \frac{P(X \lt x, X \lt c)}{P(X \lt c)} \\
\end{aligned}
$$

If $0 \lt x \lt c$, we end up with
$$
\begin{aligned}
F_{X \mid c}(x \mid c)
&= \frac{P(X \lt x, X \lt c)}{P(X \lt c)} \\
&= \frac{P(X \lt x)}{P(X \lt c)} \\
&= \frac{1-e^{-\lambda x}}{1 - e^{-\lambda c}}
\end{aligned}
$$

If $x \gt c$, we end up with
$$
\begin{aligned}
F_{X \mid c}(x \mid c)
&= \frac{P(X \lt x, X \lt c)}{P(X \lt c)} \\
&= \frac{P(X \lt c)}{P(X \lt c)} \\
&= 1
\end{aligned}
$$

So we have
$$
F_{X \mid c}(x \mid c)
=
\begin{cases}
0 & x \le 0, \\
\frac{1-e^{-\lambda x}}{1 - e^{-\lambda c}} & 0 \lt x \le c, \\
1 & x \gt c.
\end{cases}
$$

So
$$
\begin{aligned}
f_{X \mid c}(x \mid c)
&= \frac{d}{dx} F_{X \mid c}(x \mid c)
&=
\begin{cases}
0 & x \le 0, \\
\frac{\lambda e^{-\lambda x}}{1 - e^{-\lambda c}} & 0 \lt x \lt c, \\
0 & x \gt c.
\end{cases}
\end{aligned}
$$

### Q13

Let $X$ and $Y$ be i.i.d. $\operatorname{Expo}(\lambda)$. Find the conditional distribution of $X$ given $X<Y$ in two diﬀerent ways:

(a) by using calculus to find the conditional PDF.

(b) without using calculus, by arguing that the conditional distribution of $X$ given $X < Y$ is the same distribution as the unconditional distribution of $\min(X,Y)$, and then applying an earlier result about the minimum of independent Exponentials.

Answer:

(a)

$$
\begin{aligned}
F_{X \mid X \lt Y}(x \mid X \lt Y)
&= P(X \lt x \mid X \lt Y) \\
&= \frac{P(X \lt x, X \lt Y)}{P(X \lt Y)} \\
\end{aligned}
$$

By symmetry, we have $P(X \le Y) = 0.5$. Let $u, v$ represent $X, Y$ respectively. The integral region is
$$
0 \lt u \lt x, \quad u \lt v \lt \infty.
$$

So we have
$$
\begin{aligned}
P(X \lt x, X \lt Y)
&= \int_0^x \int_u^{+\infty} f_{X,Y}(u,v) \,dv \, du \\
&= \int_0^x \int_u^{+\infty} f_X(u) f_Y(v) \,dv \, du \\
&= \lambda^2 \int_0^x \int_u^{+\infty} e^{-\lambda(u+v)} \, dv \, du \\
&= \lambda^2 \int_0^x \frac{e^{-\lambda(u+v)}}{-\lambda} \Big|_u^{+\infty} \, du \\
&= -\lambda \int_0^x - e^{-2 \lambda u} \, du \\
&= \lambda \int_0^x e^{-2 \lambda u} \, du \\
&= \frac{1-e^{-2\lambda x}}{2}
\end{aligned}
$$

Therefore,
$$
F_{X \mid X \lt Y}(x \mid X \lt Y) = 1-e^{-2\lambda x}.
$$

Therefore,
$$
f_{X \mid X \lt Y}(x \mid X \lt Y) = 2 \lambda e^{-2 \lambda x}.
$$

Therefore,
$$
X \mid X \lt Y \sim \operatorname{Expo}(2 \lambda).
$$

(b)

Let $T = \min(X,Y)$, we have
$$
\begin{aligned}
P(T \lt t)
&= P(\min(X,Y) \lt t \mid X \lt Y) P(X \lt Y) + P(\min(X,Y) \lt t \mid Y \lt X) P(Y \lt X) \\
&= P(X \lt t \mid X \lt Y) 0.5 + P(Y \lt t | Y \lt X) 0.5 \\
&= P(X \lt t \mid X \lt Y)
\end{aligned}
$$

### Q14

(a) A stick is broken into three pieces by picking two points independently and uniformly along the stick, and breaking the stick at those two points. What is the probability that the three pieces can be assembled into a triangle?

Hint: A triangle can be formed from 3 line segments of lengths a,b,c if and only if $a,b,c \in (0,1/2)$. The probability can be interpreted geometrically as proportional to an area in the plane, avoiding all calculus, but make sure for that approach that the distribution of the random point in the plane is Uniform over some region.

(b) Three legs are positioned uniformly and independently on the perimeter of a round
table. What is the probability that the table will stand?

Answer:

(a)

Let $X$ and $Y$ are the broken points. We have
$$
\begin{aligned}
X&<\frac12,\\
Y-X&<\frac12,\\
1-Y&<\frac12.
\end{aligned}
$$
If $Y \gt X$ the area is $1/8$, so the probability is $1/4$.

(b)

The same to part(a).

### Q15

Let $X$ and $Y$ be continuous r.v.s., with joint CDF $F(x,y)$. Show that the probability
that $(X,Y)$ falls into the rectangle $[a_1,a_2] \times [b_1,b_2]$ is
$$
F(a_2,b_2)−F(a_1,b_2) + F(a_1,b_1)−F(a_2,b_1).
$$

Answer:

We have
$$
P(a_1 \lt X \lt a_2, Y \lt y) = F(a_2, y) - F(a_1, y)
$$

And
$$
P(a_1 \lt X \lt a_2, b_1 \lt Y \lt b_2) = F(a_2, b_2) - F(a_1, b_2) - (F(a_2, b_1) - F(a_1, b_1))
$$

Which is
$$
F(a_2,b_2)−F(a_1,b_2) + F(a_1,b_1)−F(a_2,b_1).
$$

### Q16

Let $X$ and $Y$ have joint PDF
$$
f_{X,Y}(x,y) = x+y, \qquad \text{for $0 \lt x \lt 1$ and $0 \lt y \lt 1$.}
$$

(a) Check that this is a valid joint PDF.

(b) Are $X$ and $Y$ independent?

(c) Find the marginal PDFs of $X$ and $Y$.

(d) Find the conditional PDF of $Y$ given $X=x$.

Answer:

(a)

The joint CDF is
$$
\begin{aligned}
F_{X,Y}(x,y)
&=P(X \lt a, Y \lt b) \\
&=\int_0^b \int_0^a x+y \,dx \,dy \\
&= \int_0^b (\frac{x^2}{2} + yx) \Big|_0^a \,dy \\
&= \int_0^b \frac{a^2}{2} + ay \,dy \\
&= (\frac{a^2y}{2} + \frac{ay^2}{2}) \Big|_0^b \\
&= \frac{a^2b + ab^2}{2}
\end{aligned}
$$

We have
$$
\lim_{x \to +0, y \to +0} F_{X,Y}(x, y) = 0
$$
and
$$
\lim_{x \to 1, y \to 1} F_{X,Y}(x, y) = 1
$$

So this is a valid PDF.

(b)

$$
\begin{aligned}
F_X(a)
&= \int_0^1 \int_0^a x+y \,dx \,dy \\
&= \int_0^1 (\frac{x^2}{2} + yx) \Big|_0^a \,dy \\
&= \int_0^1 \frac{a^2}{2} + ay \,dy \\
&= (\frac{a^2y}{2} + \frac{ay^2}{2}) \Big|_0^1 \\
&= \frac{a^2+a}{2}
\end{aligned}
$$

By symmetry, we have
$$
F_Y(a) = \frac{a^2+a}{2}
$$

So
$$
F_X(x) F_Y(y) = \frac{x^2+x}{2} \frac{y^2+y}{2} \ne F_{X,Y}(x,y) = \frac{x^2 y+ y^2 x}{2}
$$

(c)

By symmetry,
$$
\begin{aligned}
f_X(x) = f_Y(x)
&= \frac{d}{dx} F_X(x) \\
&= x + \frac{1}{2}
\end{aligned}
$$
for $0 \lt x \lt 1$, otherwise is 0.

(d)

$$
\begin{aligned}
f_{Y \mid X}
&= \frac{f_{X,Y}(x, y)}{f_X(x)} \\
&= \frac{x+y}{x+\frac{1}{2}} \\
&= \frac{2x + 2y}{2x + 1}
\end{aligned}
$$
for $0 \lt x \lt 1$ and $0 \lt y \lt 1$.

### Q17

Let $X$ and $Y$ have joint PDF
$$
f_{X,Y}(x,y) = cxy, \qquad \text{for $0 \lt x \lt y \lt 1$.}
$$

(a) Find $c$ to make this a valid joint PDF.

(b) Are $X$ and $Y$ independent?

(c) Find the marginal PDFs of $X$ and $Y$.

(d) Find the conditional PDF of $Y$ given $X=x$.

Answer:

(a)

To make it a valid joint PDF, first we need $c \gt 0$ to make the $f_{X,Y}(x,y) \gt 0$. Second, we need
$$
\int_0^1 \int_0^y cxy \,dx \,dy = 1
$$

And
$$
\begin{aligned}
\int_0^1 \int_0^y cxy \,dx \,dy
&= \int_0^1 \frac{c y x^2}{2} \Big|_0^y \,dy \\
&= \int_0^1 \frac{cy^3}{2} \,dy \\
&= \frac{c y^4}{8} \Big|_0^1 \\
&= \frac{c}{8}
\end{aligned}
$$

so we have $c=8$.

(b)

$X, Y$ is not independent, since in the range of $[0, 1]$ we have $X \lt Y$.

(c)

First, we find the marginal CDF.
$$
\begin{aligned}
F_X(x)
&= \int_0^x \int_x^1 8xy \,dy \,dx \\
&= \int_0^x 4xy^2 \Big|_x^1 \,dx \\
&= \int_0^x (4x - 4x^3) dx \\
&= (2x^2 - x^4) \Big|_0^x \\
&= 2x^2 - x^4
\end{aligned}
$$

$$
\begin{aligned}
F_Y(y)
&= \int_0^y \int_0^y 8xy \,dx \,dy \\
&= \int_0^y 4 y x^2 \Big|_0^y \,dy \\
&= \int_0^y 4 y^3 \,dy \\
&= y^4 \Big|_0^y \\
&= y^4
\end{aligned}
$$

Therefore, we have
$$
\begin{aligned}
f_X(x) = 4x - 4x^3
\end{aligned}
$$

$$
f_Y(y) = 4y^3
$$

(d)

$$
\begin{aligned}
f_{Y \mid X}(y \mid x)
&= \frac{f_{X,Y}(x,y)}{f_X(x)} = \frac{8xy}{4x-4x^3} = \frac{2y}{1-x^2}
\end{aligned}
$$

for $0 \lt x \lt y \lt 1$, otherwise 0.

### Q18

Let $(X,Y)$ be a uniformly random point in the triangle in the plane with vertices $(0,0),(0,1),(1,0)$. Find the joint PDF of X and Y, the marginal PDF of X, and the
conditional PDF of X given Y.

Answer:

Since $(X,Y)$ is a uniformly random point in the triangle, we can let $f_{X,Y} = c$, and we have
$$
\begin{aligned}
\int_0^1 \int_0^{1-x} c \,dy \,dx
&= c \int_0^1 \int_0^{1-x} \,dy \,dx \\
&= c \int_0^1 (1-x) \,dx \\
&= -c \frac{(1-x)^2}{2} \Big|_0^1 \\
&= -c(0-\frac{1}{2}) \\
&= \frac{c}{2} \\
&= 1
\end{aligned}
$$
So, $c=2$. Therefore, we have
$$
f_{X,Y}(x,y)=
\begin{cases}
2,&0<x<1,\quad 0<y<1-x,\\
0,&\text{otherwise}.
\end{cases}
$$

For a given $y$, the range of $x$ is $0 \lt x \lt 1-y$.
$$
f_Y(y) = \int_0^{1-y} 2 \,dx = 2-2y
$$

$$
f_{X \mid Y} = \frac{f_{X,Y}(x,y)}{f_Y(y)} = \frac{2}{2-2y} = \frac{1}{1-y}
$$

for $0<x<1,\quad 0<y<1-x$, otherwise 0.

### 19

A random point $(X,Y,Z)$ is chosen uniformly in the ball
$$
B = \{(x,y,z) : x^2+y^2+z^2 = 1\}
$$

(a) Find the joint PDF of $X,Y,Z$.

(b) Find the joint PDF of $X,Y$.

(c) Find an expression for the marginal PDF of $X$, as an integral.

Answer:

(a)

The volume of the ball is $4/3 \pi$, so the joint PDF is
$$
f_{X,Y,Z}(x,y,z) =
\begin{cases}
\frac{3 \pi}{4} & x^2+y^2+z^2 = 1, \\
0 & \text{otherwise.}
\end{cases}
$$

(b)
$$
f_{X,Y}(x,y) = \int_{-\sqrt{1-x^2 - y^2}}^{+\sqrt{1-x^2 - y^2}} \frac{3 \pi}{4} \,dz
= \frac{3 \pi \sqrt{1-x^2 - y^2}}{2}
$$

for $x^2+y^2 \le 1$, otherwise 0.

(c)

$$
\begin{aligned}
f_X(x)
&= \int_{-\sqrt{1-x^2}}^{+\sqrt{1-x^2}} \frac{3 \pi \sqrt{1-x^2 - y^2}}{2} \,dy
\end{aligned}
$$

### Q20

Let $U_1,U_2,U_3$ be i.i.d. $\operatorname{Unif}(0,1)$, and let $L=\min(U_1,U_2,U_3)$, $M = \max(U_1,U_2,U_3)$.

(a) Find the marginal CDF and marginal PDF of M, and the joint CDF and joint PDF
of $L,M$.

Hint: For the latter, start by considering $P(L \ge l,M \le m)$.

(b) Find the conditional PDF of $M$ given $L$.

Answer:

(a)

For $M$, we have
$$
\begin{aligned}
F_M(m)
&= P(\max(U_1,U_2,U_3) \lt m) \\
&= P(U_1 \lt m, U_2 \lt m, U_3 \lt m) \\
&= P(U_1 \lt m) P(U_2 \lt m) P(U_3 \lt m) \\
&= m^3
\end{aligned}
$$
for $0 \lt m \lt 1$.

For the PDF of $M$, we have
$$
f_M(m) = 3 m^2
$$
for $0 \lt m \lt 1$.

For the joint CDF of $L, M$, we have
$$
\begin{aligned}
F_{L,M}(l,m)
&= P(L \lt l, M \lt m) \\
&= P(M \lt m) - P(L \gt l, M \lt m) \\
&= P(M \lt m) - P(l \lt U_1 \lt m, l \lt U_2 \lt m, l \lt U_3 \lt m,) \\
&= P(M \lt m) - P(l \lt U_1 \lt m)^3 \\
&= m^3 - (m-l)^3
\end{aligned}
$$
for $0 \le L \le M \le 1$.

For the joint PDF of $L, M$, we have
$$
\begin{aligned}
f_{L,M}(l,m)
&= \frac{\partial^2}{\partial l, \partial m} F_{L,M}(l,m) \\
&= \frac{d}{dl}(3m^2 - 3(m-l)^2) \\
&= 6(m-l)
\end{aligned}
$$
for $0 \le L \le M \le 1$.

### Q21

Find the probability that the quadratic polynomial $Ax^2 +Bx+1$, where the coefficients $A$ and $B$ are determined by drawing i.i.d. $\operatorname{Unif}(0,1)$ random variables, has at least one real root.

Hint: By the quadratic formula, the polynomial $ax^2 + bx+ c$ has a real root if and only
if $b^2−4ac \ge 0$.

Answer:

Let $X=B^2, Y=4A$.

So we need to find the probability of
$$
P(B^2 \ge 4A) = P(X \ge Y)
$$

We can first find the joint CDF of $X,Y$. And since $A, B$ are independent so does $X, Y$, so we have
$$
\begin{aligned}
F_{X,Y}(x,y)
&= P(X \lt x)P(Y \lt y) \\
&= P(B \lt \sqrt{x}) P(A \lt \frac{y}{4}) \\
&= \frac{y \sqrt{x}}{4}
\end{aligned}
$$

And the joint PDF of $X,Y$ is
$$
f_{X,Y} = \frac{1}{8 \sqrt{x}}
$$
for $0 \lt X \le 1$ and $0 \le Y \le 4$.

So
$$
\begin{aligned}
P(X \ge Y)
&= \frac{1}{8}\int_0^1 \int_0^x \frac{1}{\sqrt{x}} \,dy \,dx \\
&= \frac{1}{8}\int_0^1 \sqrt{x} \,dx \\
&= \frac{1}{8} \frac{2}{3}x^{3/2} \Big|_0^1 \\
&= \frac{1}{12}
\end{aligned}
$$

### Q22

Let $X$ and $Y$ each have support $(0,\infty)$ marginally, and suppose that the joint PDF $f_{X,Y}$ of $X$ and $Y$ is positive for $0 \lt x \lt y$ and 0 otherwise.

(a) What is the support of the conditional PDF of $Y$ given $X= x$?

(b) Show that $X$ and $Y$ can’t be independent.

Answer:

(a)

$$
y \in (x, \infty), \qquad \text{for fixed $x \gt 0$.}
$$

(b)
If we know that $Y = 1$, it changes the support of $X$, so they can't be independent.

### Q23

The volume of a region in $n$-dimensional Euclidean space $\mathbb{R}^n$ is the integral of 1 over
that region. The unit ball in $\mathbb{R}^n$ is $\{(x_1,\ldots,x_n) : x_1^2 + \ldots + x_n^2 \le 1\}$, the ball of radius 1 centered at 0. As mentioned in Section A.7 of the math appendix, the volume of the
unit ball in $n$ dimensions is
$$
v_n = \frac{\pi^{n/2}}{\Gamma(n/2+1)}
$$
where $\Gamma$ is the gamma function, a very famous function which is defined by
$$
\Gamma(a) = \int_0^\infty x^a e^{-x} \frac{dx}{x}
$$
for all $a > 0$, and which will play an important role in the next chapter. A few useful facts about the gamma function (which you can assume) are that $\Gamma(a+1) = a \Gamma(a)$ for any $a > 0$, and that $\Gamma(1) = 1$ and $\Gamma(1/2) = \sqrt{\pi}$. Using these facts, it follows that $\Gamma(n) = (n−1)!$ for $n$ a positive integer, and we can also find $\Gamma(n+1/2)$ when $n$ is a nonnegative integer. For practice, verify that $v_2 = \pi$ (the area of the unit disk in 2dimensions) and $v_3 =
4/3 \pi$ (the volume of the unit ball in 3 dimensions).

Let $U_1,U_2,\ldots,U_n \sim \operatorname{Unif}(−1,1)$ be i.i.d.

(a) Find the probability that $(U_1,U_2,\ldots,U_n)$ is in the unit ball in $\mathbb{R}^n$.

(b) Evaluate the result from (a) numerically for $n = 1,2,\ldots,10$, and plot the results
(using a computer unless you are extremely good at making hand-drawn graphs). The
facts above about the gamma function are sufficient so that you can do this without
doing any integrals, but you can also use the command gamma in R to compute the
gamma function.

(c) Let $c$ be a constant with $0 \lt c \lt 1$, and let $X_n$ count how many of the $U_j$ satisfy
$|U_j|>c$. What is the distribution of $X_n$?

(d) For $c= 1/\sqrt{2}$, use the result of Part (c) to give a simple, short derivation of what
happens to the probability from (a) as $n \to \infty$.

Answer:

(a)

The probability is the ratio of volumes between the ball and the containing box in of the ball $\mathbb{R}^n $. The volume of the containing box is $2^n$, so the probability is
$$
\frac{\pi^{n/2}}{\Gamma(n/2+1) 2^n}
$$

(b)

In two dimensions, the unit disk occupies nearly 79% of the containing square. But in ten dimensions, the unit ball occupies only about 0.25% of the containing hypercube.

(c)

Let $I_i$ be the indicator of $|U_i| \gt c$. We have
$$
\begin{aligned}
X_n
= \sum_1^n I_i
\end{aligned}
$$

We know that
$$
I_i \sim \operatorname{Bern}(1-c)
$$

Therefore,
$$
X_n \sim \operatorname{Bin}(n, 1-c).
$$

(d)

Skip.

### Q24

Two students, A and B, are working independently on homework assignments. Student A takes $Y_1 \sim \operatorname{Expo}(\lambda_1)$ hours to finish their homework, while B takes
$Y_2 \sim \operatorname{Expo}(\lambda_2)$ hours.

(a) Find the CDF and PDF of $Y_1/Y_2$, the ratio of their problem-solving times.

(b) Find the probability that A finishes their homework before B does.

Answer:

(a)

$$
F_{Y_1/Y_2}(t) = P(Y_1/Y_2 \lt t) = P(Y_1 \lt t Y_2)
$$

To find the probability, we can take integral on the joint PDF.
$$
\begin{aligned}
P(Y_1 \lt t Y_2)
&= \int_0^\infty \int_{\frac{y_1}{t}}^\infty \lambda_1 \lambda_2 e^{-\lambda_1 y_1 - \lambda_2 y_2} \,dy_2 \,dy_1 \\
&= \lambda_1 \lambda_2 \int_0^\infty \left( \frac{e^{-\lambda_1 y_1 - \lambda_2 y_2}}{-\lambda_2} \Big|_{\frac{y_1}{t}}^\infty \right) \,dy_1 \\
&= \lambda_1 \lambda_2 \int_0^\infty \frac{e^{-\lambda_1 y_1 - \frac{\lambda_2}{t} y_1}}{\lambda_2} \,dy_1 \\
&= \lambda_1 \int_0^\infty e^{-\lambda_1 y_1 - \frac{\lambda_2}{t} y_1} dy_1 \\
&= \lambda_1 \frac{e^{-\lambda_1 y_1 - \frac{\lambda_2}{t} y_1}}{-\lambda_1-\frac{\lambda_2}{t}} \Big|_0^\infty \\
&= \lambda_1(0 - \frac{1}{-\lambda_1-\frac{\lambda_2}{t}}) \\
&= \frac{\lambda_1}{\lambda_1 + \frac{\lambda_2}{t}} \\
&= \frac{t \lambda_1}{t\lambda_1 + \lambda_2}
\end{aligned}
$$
for $0 \lt t$, otherwise 0.

So the PDF is
$$
\begin{aligned}
\frac{d}{dt} \frac{t \lambda_1}{t\lambda_1 + \lambda_2}
&= \frac{\lambda_1(t \lambda_1 + \lambda_2) - t \lambda_1^2}{(t \lambda_1 + \lambda_2)^2} \\
&= \frac{\lambda_1 \lambda_2}{(t \lambda_1 + \lambda_2)^2}
\end{aligned}
$$

(b)

So we need to find
$$
P(Y_1/Y_2 \lt 1) = P(Y_1/Y_2 \lt 1) = \frac{\lambda_1}{\lambda_1 + \lambda_2}
$$

### Q25

Two companies, Company 1 and Company 2, have just been founded. Stock market crashes occur according to a Poisson process with rate $\lambda_0$. Such a crash would put both companies out of business. For $j \in \{1,2\}$, there may be an adverse event of type $j$, which puts Company $j$ out of business (if it is not already out of business) but does not affect the other company; such events occur according to a Poisson process with rate $\lambda j$. If there has not been a stock market crash or an adverse event of type $j$, then Company $j$ remains in business. The three Poisson processes are independent of each other. Let $X_1$ and $X_2$ be how long Company 1 and Company 2 stay in business, respectively.

(a) Find the marginal distributions of $X_1$ and $X_2$.

(b) Find $P(X_1 \gt x_1,X_2 \gt x_2)$, and use this to find the joint CDF of $X_1$ and $X_2$.

Answer:

(a)

Let $T_0, T_1, T_2$ be the occurrence of the market crash, adverse to Company 1 and adverse to Company 2, respectively. By the story of Poisson process, we know that
$$
T_0 \sim \operatorname{Expo}(\lambda_0) \\
T_1 \sim \operatorname{Expo}(\lambda_1) \\
T_2 \sim \operatorname{Expo}(\lambda_2) \\
$$

So
$$
\begin{aligned}
F_{X_1}(x)
&= P(X_1 \lt x) \\
&= 1 - P(X_1 \gt x) \\
&= 1 - P(T_0 \gt x, T_1 \gt x) \\
&= 1 - P(T_0 \gt x)P(T_1 \gt x) \\
&= 1- e^{-x(\lambda_0 + \lambda_1)}
\end{aligned}
$$

Similarly
$$
F_{X_2}(x) = 1 - e^{-x(\lambda_0 + \lambda_2)}
$$

(b)

$$
\begin{aligned}
P(X_1 \gt x_1, X_2 \gt x_2)
&= P(T_1 \gt x_1, T_2 \gt x_2, T_0 \gt \max(x_1, x_2)) \\
&= P(T_1 \gt x_1) P(T_2 \gt x_2) P(T_0 \gt \max(x_1, x_2)) \\
&= e^{- \lambda_1 x_1 - \lambda_2 x_2 - \lambda_0 \max(x_1, x_2)}
\end{aligned}
$$

$$
\begin{aligned}
F_{X_1, X_2}
&= P(X_1 \le x_1, X_2 \le x_2) \\
&= P(X_1 \le x_1) + P(X_2 \le x_2) - P(X_1 \le x_1 \cup X_2 \le x_2) \\
&= P(X_1 \le x_1) + P(X_2 \le x_2) - P(X_1 \gt x_1, X_2 \gt x_2)^c \\
&= 1 - e^{-x(\lambda_0 + \lambda_1)} - e^{-x(\lambda_0 + \lambda_2)} + e^{- \lambda_1 x_1 - \lambda_2 x_2 - \lambda_0 \max(x_1, x_2)}
\end{aligned}
$$

### Q26

The bus company from Blissville decides to start service in Blotchville, sensing a promising business opportunity. Meanwhile, Fred has moved back to Blotchville. Now when Fred arrives at the bus stop, either of two independent bus lines may come by (both of which take him home). The Blissville company’s bus arrival times are exactly 10 minutes apart, whereas the time from one Blotchville company bus to the next is $\operatorname{Expo}(1/10)$. Fred arrives at a uniformly random time on a certain day.

(a) What is the probability that the Blotchville company bus arrives first?

Hint: One good way is to use the continuous law of total probability.

(b) What is the CDF of Fred’s waiting time for a bus?

Answer:

(a)

Let $X$ and $Y$ be the time to wait for the next bus from Blissville company and Blotchville company respectively. We have
$$
X \sim \operatorname{Unif}(0,10)
$$
and
$$
Y \sim \operatorname{Expo}(1/10)
$$
because of the memoryless of Exponential distribution. We need to find $P(Y \lt X)$.

$$
\begin{aligned}
P(Y \lt X)
&= \int_0^{10} \int_0^x f_{X,Y}(x,y) \,dy \,dx \\
&= \int_0^{10} \int_0^x f_X(x) f_Y(y) \,dy \,dx \\
&= \int_0^{10} \int_0^x \frac{1}{10} \frac{1}{10} e^{-\frac{y}{10}} \,dy \,dx \\
&= \frac{1}{100} \int_0^{10} \int_0^x e^{-\frac{y}{10}} \,dy \,dx \\
&= \frac{1}{100} \int_0^{10} \left( -10 e^{-\frac{y}{10}} \right) \Big|_0^x \,dx \\
&= \frac{1}{100} \int_0^{10} 10(1-e^{-\frac{x}{10}}) \,dx \\
&= \frac{1}{10} \int_0^{10} (1-e^{-\frac{x}{10}})\,dx \\
&= \frac{1}{10} \left(10 - \int_0^{10} e^{-\frac{x}{10}} \,dx \right) \\
&= e^{-1}
\end{aligned}
$$

(b)

Let $Z = \min(X, Y)$, so the CDF of waiting time is
$$
\begin{aligned}
F_Z(z)
&= P(X \lt z \cup Y \lt z) \\
&= P(X \lt z) + P(Y \lt z) - P(X \lt z \cap Y \lt z) \\
&= P(X \lt z) + P(Y \lt z) - P(X \lt z)P(Y \lt z) \\
&= \frac{z}{10} + 1-e^{-\frac{z}{10}} - \frac{z(1-e^{-\frac{z}{10}})}{10} \\
&= \frac{10 - 10e^{-\frac{z}{10}}+ ze^{-\frac{z}{10}}}{10} \\
&= 1-\left(1-\frac{z}{10}\right)e^{-z/10}.
\end{aligned}
$$

Therefore
$$
F_Z(z)=
\begin{cases}
0,&z<0,\\[4pt]
1-\left(1-\frac{z}{10}\right)e^{-z/10},
&0\le z\le10,\\[4pt]
1,&z>10.
\end{cases}
$$

### Q27

A longevity study is being conducted on $n$ married hobbit couples. Let $p$ be the probability that an individual hobbit lives at least until their eleventy-first birthday, and assume that the lifespans of different hobbits are independent. Let $N_0,N_1,N_2$ be the number of couples in which neither hobbit reaches age eleventy-one, one hobbit does but not the other, and both hobbits reach eleventy-one, respectively.

(a) Find the joint PMF of $N_0,N_1,N_2$.

_For the rest of this problem, suppose that it is observed that exactly h of the cohort of hobbits reach their eleventy-first birthdays._

(b) Using (a) and the definition of conditional probability, find the conditional PMF of $N_2$ given this information, up to a normalizing constant (that is, you do not need to find the normalizing constant in this part, but just to give a simplified expression that is proportional to the conditional PMF). For simplicity, you can and should ignore multiplicative constants in this part; this includes multiplicative factors that are functions
of $h$, since $h$ is now being treated as a known constant.

(c) Now obtain the conditional PMF of $N_2$ using a direct counting argument, now including any normalizing constants needed in order to have a valid conditional PMF.

(d) Discuss intuitively whether or not $p$ should appear in the answer to (c).

(e) What is the conditional expectation of $N_2$, given the above information (simplify fully)? This can be done without doing any messy sums.

Answer:

(a)

Let $q=1-p$.

We know that
$$
P(\text{neigher reaches age}) = q^2 \\
P(\text{both reach age}) = p^2
$$
So
$$
P(\text{exact one reaches age}) = 1 - P(\text{neigher reaches age}) - P(\text{both reach age}) = 1-p^2-q^2 = 2pq
$$

By the definition of Multinomial distribution, we have
$$
P(N_0=x,N_1=y,N_2=z) = \frac{n!}{x!y!z!} \cdot q^{2x} \cdot (2pq)^y \cdot p^{2z}
$$
for non negative $x,y,z$ and satisfying $x+y+z=n$, otherwise 0.

(b)

Let $H$ be the number of hobbits in the samples that reached their eleventy-first birthdays.
$$
\begin{aligned}
P(N_2 = z \mid H=h)
&= \frac{P(H=h \mid N_2 = z) P(N_2 = z)}{P(H=h)} \\
&= \frac{P(N_0=n-h+z, N_1=h-2z \mid N_2 = z) P(N_2 = z)}{P(H=h)} \\
&= \frac{P(N_0=n-h+z, N_1=h-2z, N_2 = z)}{P(H=h)} \\
\end{aligned}
$$

Therefore, we have
$$
P(N_2=z\mid H=h)
\propto
P(N_0=n-h+z,N_1=h-2z,N_2=z).
$$

(c)

$$
P(N_2 = z \mid H=h) = \frac{\text{number of favorable outcomes that $N_2=z$}}{\text{number of possible outcomes that there are $h$ hobbits reach their eleventy-first birthdays}}
$$

The number of possible outcomes that there are $h$ hobbits reach their eleventy-first birthdays is
$$
\binom{2n}{h}
$$

Given $H=h$, If $N_2 = z$, we have
$$
N_1 = h-2z \\
N_0 = n - h + z
$$

So there are
$$
\frac{n!}{(n-h+z)!(h-2z)!z!}
$$
ways to assign the couples to the three categories. After that, we need to specify which individuals reached the eleventy-first birthday. For the group of $N_1$, each couple have 2 choices, so there are $2^{h-2z}$. We don't need to specify the individuals for group of $N_0$ and $N_2$.

So we have
$$
P(N_2 = z \mid H=h) = \frac{n!}{(n-h+z)!(h-2z)!z!} \frac{2^{h-2z}}{\binom{2n}{h}}
$$

This can be verified in the following way too. Since
$$
P(H=h) = \binom{2n}{h} p^h q^{2n-h}
$$

we have
$$
\begin{aligned}
P(N_2 = z \mid H=h)
&= \frac{P(N_0=n-h+z, N_1=h-2z, N_2 = z)}{P(H=h)} \\
&= \frac{\frac{n!}{(n-h+z)!(h-2z)!z!} \cdot q^{2(n-h+z)} \cdot (2pq)^{h-2z} \cdot p^{2z}}{\binom{2n}{h} p^h q^{2n-h}} \\
&= \frac{\frac{n!}{(n-h+z)!(h-2z)!z!} \cdot 2^{h-2z} p^{2z+h-2z} q^{2(n-h+z)+h-2z}}{\binom{2n}{h} p^h q^{2n-h}} \\
&= \frac{\frac{n!}{(n-h+z)!(h-2z)!z!} \cdot 2^{h-2z} }{\binom{2n}{h}} \\
&= \frac{n! \cdot 2^{h-2z}}{(n-h+z)!(h-2z)!z! \binom{2n}{h}}
\end{aligned}
$$

(d)

1. How many hobbits survive? This depends on $p$.
2. Which hobbits survive, given that exactly $h$ survive? This does not depend on \(p\).

(e)

Let
$$
I_j=\mathbf 1_{\{\text{both hobbits in couple }j\text{ reach age 111}\}}
$$

We have
$$
\begin{aligned}
\mathbb{E}[N_2 \mid H=h]
&= \mathbb{E}[\sum_{j=1}^n I_j \mid H=h] \\
&= n \mathbb{E}[I_j \mid H=h] \\
&= n P(I_j \mid H=h)
\end{aligned}
$$

We can interpret
$$
P(I_j = 1 \mid H=h)
$$
in this way.
There are $2n$ hobbits, two of them are marked, we sample $h$ hobbits without replacement, find the probability that the two marked hobbits is sampled. The number of marked hobbits in the sample follows the Hypergeometric distribution $\operatorname{HGeom}(2,2n-2,h)$. So
$$
P(I_j = 1\mid H=h) = \frac{\binom{2}{2} \binom{2n-2}{h-2}}{\binom{2n}{h}}
$$

Therefore,
$$
\begin{aligned}
\mathbb{E}[N_2 \mid H=h]
&= n P(I_j \mid H=h) \\
&= n \frac{\binom{2n-2}{h-2}}{\binom{2n}{h}} \\
&= \frac{n \cdot (2n-2)! \cdot h! \cdot (2n-h)!}{(h-2)! \cdot (2n - h)! \cdot (2n)!} \\
&= \frac{n \cdot (2n-2)! \cdot h(h-1) }{(2n)!} \\
&= \frac{h(h-1) }{2(2n-1)} \\
\end{aligned}
$$

### Q28

There are $n$ stores in a shopping center, labeled from 1 to $n$. Let $X_i$ be the number of customers who visit store $i$ in a particular month, and suppose that $X_1,X_2,\ldots,X_n$ are i.i.d. with PMF $p(x) = P(X_i = x)$. Let $I \sim \operatorname{DUnif}(1,2,\ldots,n)$ be the label of a randomly chosen store, so $X_I$ is the number of customers at a randomly chosen store.

(a) For $i \ne j$, find $P(X_i = X_j)$ in terms of a sum involving the PMF $p(x)$.

(b) Find the joint PMF of $I$ and $X_I$. Are they independent?

(c) Does $X_I$, the number of customers for a random store, have the same marginal distribution as $X_1$, the number of customers for store 1?

(d) Let $J \sim \operatorname{DUnif}(1,2,\ldots,n)$ also be the label of a randomly chosen store, with $I$ and
$J$ independent. Find $P(X_I = X_J)$ in terms of a sum involving the PMF $p(x)$. How does $P(X_I = X_J)$ compare to $P(X_i = X_j)$ for fixed $i,j$ with $i \ne j$?

Answer:

(a)

For $i \ne j$
$$
\begin{aligned}
P(X_i = X_j)
&= \sum_{x=0}^\infty P(X_i = x, X_j=x) \\
&= \sum_{x=0}^\infty P(X_i = x)P(X_j = x) \\
&= \sum_{x=0}^\infty p(x)^2
\end{aligned}
$$

(b)

$I$ and $X_I$ are independent, this is because $X_1,X_2,\ldots,X_n$ are identically distributed. Knowing $I$ does not change the distribution of $X_I$.
$$
\begin{aligned}
P(I=i, X_I=x)
&= P(I=i, X_i=x) \\
&= P(I=i)P(X_i = x) \\
&= \frac{p(x)}{n}
\end{aligned}
$$
For integer $i \in \{1,\ldots,n\}$ and $x \in \{0,1,2,\ldots\}$, otherwise 0.

(c)

$$
P(X_I=x) = \sum_{i=1}^n P(I=i, X_I=x) = n \frac{p(x)}{n} = p(x)
$$

The distribution is the same to $X_i$.

(d)

$$
\begin{aligned}
P(X_I = X_J)
&= \sum_{i=1}^n \sum_{j=1}^n P(X_i = X_j)P(I=i)P(J=j) \\
&= \frac{1}{n^2} \sum_{i=1}^n \sum_{j=1}^n P(X_i = X_j) \\
\end{aligned}
$$

There are $n^2$ possible pairs of $I,J$, among them there are $n$ pairs that $I=J$. Therefore,
$$
\begin{aligned}
\frac{1}{n^2} \sum_{i=1}^n \sum_{j=1}^n P(X_i = X_j)
&= \frac{1}{n^2} (n^2-n) \sum_{x=0}^\infty p(x)^2 + \frac{1}{n^2} n \cdot 1 \\
&= (1 - \frac{1}{n}) \sum_{x=0}^\infty p(x)^2 + \frac{1}{n}
\end{aligned}
$$

Let
$$
S = \sum_{x=0}^\infty p(x)^2
$$

We have
$$
P(X_i = X_j) = S \\
P(X_I = X_J) = (1 - \frac{1}{n}) S + \frac{1}{n}
$$

They are not equal, when $n \to \infty$, they equal.

### Q29

Let $X$ and $Y$ be i.i.d. $\operatorname{Geom}(p)$, $L=\min(X,Y)$, and $M=\max(X,Y)$.

(a) Find the joint PMF of $L$ and $M$. Are they independent?

(b) Find the marginal distribution of $L$ in two ways: using the joint PMF, and using a story.

(c) Find $\mathbb{E}[M]$.

Hint: A quick way is to use (b) and the fact that $L+M= X+Y$.

(d) Find the joint PMF of $L$ and $M−L$. Are they independent?

Answer:

(a)

$L, M$ are dependent, since if we know the $M$, it will change the distribution of $X, Y$, and hence the distribution of $L$. For example, $P(L=3) \ne P(L=3 \mid M=2)$.

When $l \lt m$, there are two mutually exclusive events $\{X=l, Y=m\}$ and $\{Y=l, X=m\}$ that compose $P(L=l, M=m)$, so we have
$$
\begin{aligned}
P(L=l, M=m)
&= P(X=l, Y=m) + P(Y=l,X=m) \\
&= P(X=l)P(Y=m) + P(Y=l)P(X=m) \\
&= q^{l+m}p^2 + q^{l+m}p^2 \\
&= 2q^{l+m}p^2
\end{aligned}
$$

When $l=m$,
$$
\begin{aligned}
P(L=l, M=m)
&= P(X=l, Y=m) \\
&= P(X=l)P(Y=m) \\
&= q^{l+m}p^2
\end{aligned}
$$

When $l \gt m$, $P(L=l, M=m)=0$. Therefore,
$$
P(L=l, M=m) =
\begin{cases}
2q^{l+m}p^2 & \text{for $l \lt m$,} \\
q^{l+m}p^2 & \text{for $l = m$,} \\
0 & \text{otherwise.}
\end{cases}
$$

(b)

$$
\begin{aligned}
P(L=l)
&= \sum_{m=l}^{\infty} = q^{2l}p^2 + \sum_{m=l+1}^\infty 2q^{l+m}p^2 \\
&= q^{2l}p^2 + 2q^lp^2 \sum_{m=l+1}^\infty q^m \\
&= q^{2l}p^2 + 2q^lp^2 (\frac{1}{1-q} - \frac{1-q^{l+1}}{1-q}) \\
&= q^{2l}p^2 + 2q^lp^2 \frac{q^{l+1}}{1-q} \\
&= q^{2l}p^2 + 2q^{2l+1}p \\
&= q^{2l}p(p+2q) \\
&= (q^2)^l (1-q^2) \\
\end{aligned}
$$

Therefore, we have
$$
P(L) \sim \operatorname{Geom}(1-q^2)
$$

Imagine two independent sequence of Bernoulli trails running simultaneously, $L=l$ means any of then end up a successful trail at step $l+1$. That means none of them success before $l+1$, so the probability is $(q^2)^l$. At step $l+1$, any of them success is fine, so the complementary is none of them success, which is $1-q^2$. This end up with probability $(q^2)^l(1-q^2)$.

(c)

Since $L+M=X+Y$
$$
\begin{aligned}
\mathbb{E}[M]
&= \mathbb{E}[X+Y-L] \\
&= \mathbb{E}[X] + \mathbb{E}[Y] - \mathbb{E}[L] \\
&= \frac{2q}{p} - \frac{q^2}{1-q^2}
\end{aligned}
$$

(d)

$$
\begin{aligned}
P(L=l, M-L=d)
&= P(L=l, M=d+l) \\
&=
\begin{cases}
2q^{2l+d}p^2 & \text{for $0 \le l$ and $d \gt 0$,} \\
q^{2l+d}p^2 & \text{for $0 \le l$ and $d = 0$,} \\
0 & \text{otherwise.}
\end{cases}
\end{aligned}
$$

### Q30

Let $X,Y$ have the joint CDF
$$
F(x,y) = 1 − e^{−x} − e^{−y} + e^{−(x+y+ \theta x y)},
$$
for $x \gt 0,y \gt 0$ (and $F(x,y) = 0$ otherwise), where the parameter $\theta$ is in $[0,1]$.

(a) Find the joint PDF of $X,Y$. For which values of $\theta$ (if any) are they independent?

(b) Explain why we require $\theta$ to be in $[0,1]$.

(c) Find the marginal PDFs of $X$ and $Y$ by working directly from the joint PDF from (a). When integrating, do not use integration by parts or computer assistance; rather, pattern-match to facts we know about moments of famous distributions.

(d) Find the marginal CDFs of $X$ and $Y$ by working directly from the joint CDF.

Answer:

(a)

$$
\begin{aligned}
f(x,y)
&= \frac{\partial^2}{\partial x \partial y} 1 − e^{−x} − e^{−y} + e^{−(x+y+ \theta x y)} \\
&= \frac{d}{dy} \left( e^{-x} -(1+\theta y) e^{−(x+y+ \theta x y)} \right) \\
\end{aligned}
$$

Let
$$
u=-(1+\theta y) \\
v=e^{−(x+y+ \theta x y)}
$$
so
$$
u'= -\theta \\
v'= -(1+\theta x)e^{−(x+y+ \theta x y)}
$$

So
$$
\begin{aligned}
f(x,y)
&= \frac{d}{dy} \left( e^{-x} -(1+\theta y) e^{−(x+y+ \theta x y)} \right) \\
&= -\theta e^{−(x+y+ \theta x y)} +(1+\theta y)(1+\theta x)e^{−(x+y+ \theta x y)} \\
&= e^{−(x+y+ \theta x y)}((1+\theta y)(1+\theta x) - \theta)
\end{aligned}
$$

To find how $\theta$ make $X,Y$ independent if possible, we can look at the CDFs.
$$
\begin{aligned}
F_X(x)
&= \lim_{y \to \infty} F_{X,Y}(x, y) \\
&= \lim_{y \to \infty} \left( 1 − e^{−x} − e^{−y} + e^{−(x+y+ \theta x y)} \right) \\
&= 1 - e^{-x}
\end{aligned}
$$

$$
\begin{aligned}
F_Y(y)
&= \lim_{x \to \infty} F_{X,Y}(x, y) \\
&= \lim_{x \to \infty} \left( 1 − e^{−x} − e^{−y} + e^{−(x+y+ \theta x y)} \right) \\
&= 1 - e^{-y}
\end{aligned}
$$

If $X, Y$ are independent, we have
$$
F_{X,Y}(x,y) = F_X(x) F_Y(y)
$$

Solve the following equation to find the $\theta$.
$$
\begin{aligned}
1 − e^{−x} − e^{−y} + e^{−(x+y+ \theta x y)}
&= (1 - e^{-x}) (1 - e^{-y}) \\
&= 1 - e^{-y} - e^{-x} + e^{-(x+y)}
\end{aligned}
$$

So we have
$$
X \perp Y \iff \theta=0.
$$

(b)

To ensure
$$
\lim_{x \to \infty, y \to \infty} F_{X,Y}(x,y) = 1
$$
$\theta$ must not be negative.

Also we need $f_{X,Y}(x,y) \ge 0$.
$$
f_{X,Y}(x,y) = e^{−(x+y+ \theta x y)}((1+\theta y)(1+\theta x) - \theta)
$$
So we need
$$
\begin{aligned}
(1+\theta y)(1+\theta x) - \theta \ge 0
&\iff 1 + \theta y + \theta x + \theta^2 xy - \theta \ge 0 \\
\end{aligned}
$$
We already have $\theta y, \theta x, \theta^2 xy$ non negative. When both $x, y$ approach 0, we need
$$
1 - \theta \ge 0
$$
So we have $0 \le \theta \le 1$.

(c)

$$
\begin{aligned}
f_X(x)
&= \int_0^\infty f_{X,Y}(x,y) \,dy \\
&= \int_0^\infty e^{−(x+y+ \theta x y)}((1+\theta y)(1+\theta x) - \theta) \,dy \\
&= \int_0^\infty e^{-x} e^{-y-\theta xy} (1+\theta x - \theta + \theta(1+\theta x)y) \,dy \\
&= e^{-x} \int_0^\infty e^{-y-\theta xy} (1+\theta x - \theta + \theta(1+\theta x)y) \,dy \\
&= e^{-x} \left( \int_0^\infty e^{-y-\theta xy} (1+\theta x) \,dy + \int_0^\infty e^{-y-\theta xy} (- \theta + \theta(1+\theta x)y) \,dy \right)
\end{aligned}
$$

Let $\lambda = 1+\theta x$, we have
$$
\int_0^\infty e^{-y-\theta xy} (1+\theta x) \,dy = \int_0^\infty \lambda e^{-\lambda y} \,dy = 1
$$

$$
\begin{aligned}
\int_0^\infty e^{-y-\theta xy} (- \theta + \theta(1+\theta x)y) \,dy
&= \int_0^\infty e^{-\lambda y} (- \theta + \theta \lambda y) \,dy \\
&= -\theta \int_0^\infty e^{-\lambda y} \,dy + \theta \int_0^\infty e^{-\lambda y} \lambda y \,dy \\
&= -\theta \frac{1}{\lambda} + \theta \int_0^\infty e^{-\lambda y} \lambda y \,dy \\
\end{aligned}
$$

Note that
$$
\int_0^\infty e^{-\lambda y} \lambda y \,dy = \mathbb{E}[Y]
$$
where $Y \sim \operatorname{Expo}(\lambda)$. So it equals to $1/\lambda$.

$$
\begin{aligned}
f_X(x)
&= e^{-x} \left( \int_0^\infty e^{-y-\theta xy} (1+\theta x) \,dy + \int_0^\infty e^{-y-\theta xy} (- \theta + \theta(1+\theta x)y) \,dy \right) \\
&= e^{-x}(1 -\theta \frac{1}{\lambda} + \theta \frac{1}{\lambda}) \\
&= e^{-x}
\end{aligned}
$$

By symmetry, we have $f_Y(y) = e^{-y}$.

(d)

See the marginal CDF in part (a).

## 2D LOTUS

### Q31

Let $X$ and $Y$ be i.i.d. $\operatorname{Unif}(0,1)$. Find the standard deviation of the distance between
$X$ and $Y$.

Answer:

Let $D=|X-Y|$, we have
$$
\begin{aligned}
\mathbb{E}[D]
&= \int_0^1 \int_0^1 |x-y| \,dx \,dy \\
&= \int_0^1 \int_0^y (y-x) \,dx \,dy + \int_0^1 \int_y^1 (x-y) \,dx \,dy \\
&= \int_0^1 (y^2 - \frac{y^2}{2}) \,dy + \int_0^1 (\frac{1-y^2}{2} -y + y^2) \,dy \\
&= \frac{1}{2} \int_0^1 y^2 \,dy + \frac{1}{2} \int_0^1 (1-y)^2 \,dy \\
&= \frac{1}{2} \frac{1}{3} + \frac{1}{2}\frac{1}{3} \\
&= \frac{1}{3}
\end{aligned}
$$

$$
\begin{aligned}
\mathbb{E}[D^2]
&= \int_0^1 \int_0^1 (x-y)^2 \,dx \,dy \\
&= \int_0^1 \left( \frac{(x-y)^3}{3} \Big|_0^1 \right) \,dy \\
&= \int_0^1 \left( \frac{(x-y)^3}{3} \Big|_0^1 \right) \,dy \\
&= \int_0^1 \left( \frac{(1-y)^3 + y^3}{3} \right) \,dy \\
&= \frac{1}{3} \left( \int_0^1 (1-y)^3 \,dy + \int_0^1 y^3 \,dy \right) \\
&= \frac{1}{3} (\frac{1}{4} + \frac{1}{4}) \\
&= \frac{1}{6}
\end{aligned}
$$

So
$$
\operatorname{Var}(D) = \mathbb{E}[D^2] - (\mathbb{E}[D])^2 = \frac{1}{6} - \frac{1}{9} = \frac{1}{18}
$$

$$
\operatorname{SD}(D) = \sqrt{\operatorname{Var}(D)} = \frac{\sqrt{2}}{6}.
$$

### Q32

Let $X,Y$ be i.i.d. $\operatorname{Expo}(\lambda)$. Find $\mathbb{E}[|X−Y|]$ in two different ways:

(a) using 2D LOTUS and (b) using the memoryless property without any calculus.

Answer:

(a)

By 2D LOTUS we have:
$$
\begin{aligned}
\mathbb{E}[|X−Y|]
&= \int_0^\infty \int_0^\infty |x-y| \lambda^2 e^{-\lambda (x+y)} \,dx \,dy \\
&= \int_0^\infty \int_0^y (y-x) \lambda^2 e^{-\lambda (x+y)} \,dx \,dy + \int_0^\infty \int_y^\infty (x-y) \lambda^2 e^{-\lambda (x+y)} \,dx \,dy \\
&= 2 \int_0^\infty \int_0^y (y-x) \lambda^2 e^{-\lambda (x+y)} \,dx \,dy \\
&= 2 \lambda^2 \int_0^\infty \int_0^y (y-x) e^{-\lambda (x+y)} \,dx \,dy \\
&= 2 \lambda^2 \int_0^\infty \left( \int_0^y y e^{-\lambda (x+y)} \,dx  - \int_0^y x e^{-\lambda (x+y)} \,dx \right) \,dy \\
&= 2 \lambda^2 \int_0^\infty \left( y e^{-\lambda y} \int_0^y e^{-\lambda x} \,dx  - e^{-\lambda y} \int_0^y x e^{-\lambda x} \,dx \right) \,dy \\
&= 2 \lambda^2 \int_0^\infty \left( y e^{-\lambda y} \frac{1-e^{-\lambda y}}{\lambda}  - e^{-\lambda y} \frac{1}{\lambda^2}(1-e^{-\lambda y} - \lambda y e^{-\lambda y}) \right) \,dy \\
&= 2 \int_0^\infty \left( \lambda y e^{-\lambda y} (1-e^{-\lambda y})  - e^{-\lambda y} (1-e^{-\lambda y} - \lambda y e^{-\lambda y}) \right) \,dy \\
&= 2 \int_0^\infty \left( \lambda ye^{-\lambda y}-e^{-\lambda y}+e^{-2\lambda y} \right) \,dy \\
&= 2 \mathbb{E}[Y] - \frac{2}{\lambda} + \frac{2}{2 \lambda} \\
&= \frac{1}{\lambda}
\end{aligned}
$$

(b)

We know that $\min(X,Y) \sim \operatorname{Expo}(2\lambda)$, and $\max(X,Y) = T_1 + T2$, where $T_1 \sim \operatorname{Expo}(2 \lambda)$, $T_2 \sim \operatorname{Expo}(\lambda)$. Therefore,
$$
\begin{aligned}
\mathbb{E}[|X−Y|]
&= \mathbb{E}[\max(X,Y)] - \mathbb{E}[\min(X,Y)] \\
&= \frac{1}{2 \lambda} + \frac{1}{\lambda} - \frac{1}{2\lambda} \\
&= \frac{1}{\lambda}
\end{aligned}
$$

### Q33

Alice walks into a post office with 2 clerks. Both clerks are in the midst of serving customers, but Alice is next in line. The clerk on the left takes an $\operatorname{Expo}(\lambda_1)$ time to serve a customer, and the clerk on the right takes an $\operatorname{Expo}(\lambda_2)$ time to serve a customer. Let $T$ be the amount of time Alice has to wait until it is her turn.

(a) Write down expressions for the mean and variance of $T$, in terms of double integrals (which you do not need to evaluate).

(b) Find the distribution, mean, and variance of $T$, without using calculus.

Answer

(a)

Let $X, Y$ be the remaining service time of clerks respectively. So we have $T=\min(X,Y)$.

$$
\begin{aligned}
\mathbb{E}[T]
&= \int_0^\infty \int_0^\infty \min(x,y) f_{X,Y}(x,y) \,dx \,dy \\
&= \int_0^\infty \int_0^\infty \min(x,y) \lambda_1 \lambda_2 e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy \\
&= \lambda_1 \lambda_2 \left( \int_0^\infty \int_0^y x e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy + \int_0^\infty \int_y^\infty y e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy \right) \\
\end{aligned}
$$

$$
\begin{aligned}
\mathbb{E}[T^2]
&= \int_0^\infty \int_0^\infty \min(x,y)^2 f_{X,Y}(x,y) \,dx \,dy \\
&= \int_0^\infty \int_0^\infty \min(x,y)^2 \lambda_1 \lambda_2 e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy \\
&= \lambda_1 \lambda_2 \left( \int_0^\infty \int_0^y x^2 e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy + \int_0^\infty \int_y^\infty y^2 e^{-\lambda_1 x - \lambda_2 y} \,dx \,dy \right) \\
\end{aligned}
$$

$$
\operatorname{Var}(T) = \mathbb{E}[T^2] - (\mathbb{E}[T])^2
$$

(b)

Since $\min(X,Y) \sim \operatorname{Expo}(\lambda_1 + \lambda_2)$, so
$$
\mathbb{E}[T] = \frac{1}{\lambda_1 + \lambda_2}
$$
$$
\operatorname{Var}(T) = \frac{1}{(\lambda_1 + \lambda_2)^2}
$$

### Q34

Let $(X,Y)$ be a uniformly random point in the triangle in the plane with vertices $(0,0),(0,1),(1,0)$. Find $\operatorname{Cov}(X,Y)$. (Exercise 18 is about joint, marginal, and conditional PDFs in this setting.)

Answer:

$$
\operatorname{Cov}(X,Y) = \mathbb{E}[XY] - \mathbb{E}[X] \mathbb{E}[Y]
$$

From result of exercise 18, we know that the joint PDF is
$$
f_{X,Y}(x,y)=
\begin{cases}
2,&0<x<1,\quad 0<y<1-x,\\
0,&\text{otherwise}.
\end{cases}
$$

The marginal PDF of $X$ and $Y$ is:
$$
f_X(x) = 2-2x
$$
$$
f_Y(y) = 2-2y
$$

So we have
$$
\begin{aligned}
\mathbb{E}[XY]
&= \int_0^1 \int_0^{1-x} 2xy \,dy \,dx \\
&= \int_0^1 2x \int_0^{1-x} y \,dy \,dx \\
&= \int_0^1 2x \int_0^{1-x} y \,dy \,dx \\
&= \int_0^1 x (1-x)^2 \,dx
\end{aligned}
$$

Let
$$
u=x, \qquad dv = (1-x)^2dx
$$
we have
$$
du = dx, \qquad v= -\frac{(1-x)^3}{3}
$$

$$
\begin{aligned}
\int_0^1 x (1-x)^2 \,dx
&= \int_0^1u \,dv \\
&= uv - \int_0^1 v \,du \\
&= - \frac{x(1-x)^3}{3} \Big|_0^1 + \frac{1}{3}\int_0^1 (1-x)^3 dx \\
&= \frac{1}{3} \left( -\frac{(1-x)^4}{4} \Big|_0^1\right) \\
&= \frac{1}{3} \frac{1}{4} \\
&= \frac{1}{12}
\end{aligned}
$$

So $\mathbb{E}[XY] = \frac{1}{12}$

$$
\begin{aligned}
\mathbb{E}[X]
&= \int_0^1 x(2 - 2x) \,dx \\
&= 2 \int_0^1 (x - x^2) \,dx \\
&= 2 \int_0^1 x \,dx - 2 \int_0^1 x^2 \,dx \\
&= 1 - \frac{2}{3} \\
&= \frac{1}{3}
\end{aligned}
$$

By symmetry, $\mathbb{E}[X] = \frac{1}{3}1$

Therefore,
$$
\operatorname{Cov}(X,Y) = \mathbb{E}[XY] - \mathbb{E}[X] \mathbb{E}[Y] = \frac{1}{12} - \frac{1}{3}\frac{1}{3} = -\frac{1}{36}
$$

### Q35

A random point is chosen uniformly in the unit disk $\{(x,y): x^2 + y^2 \le 1\}$. Let $R$ be its distance from the origin.

(a) Find $\mathbb{E}(R)$ using 2D LOTUS.

Hint: To do the integral, convert to polar coordinates (see the math appendix).

(b) Find the CDFs of $R^2$ and of $R$ without using calculus, using the fact that for a Uniform distribution on a region, probability within that region is proportional to area. Then get the PDFs of $R^2$ and of $R$, and find $\mathbb{E}(R)$ in two more ways: using the definition of expectation, and using a 1D LOTUS by thinking of $R$ as a function of $R^2$.

Answer:

(a)

$$
\begin{aligned}
\mathbb{E}[R]
&= \iint_D \sqrt{x^2 + y^2} f_{X,Y}(x,y) \,dx \,dy
&= \frac{1}{\pi}\iint_D \sqrt{x^2 + y^2} \,dx \,dy
\end{aligned}
$$
for $D=\{(x,y):x^2+y^2\le 1\}$.

Transformed to polar coordinate we have
$$
\begin{aligned}
\mathbb{E}[R]
&= \frac{1}{\pi} \int_0^{2\pi} \int_0^1 r^2 \,dr \,d\theta \\
&= \frac{1}{\pi} \int_0^{2\pi} \frac{1}{3} \,d\theta \\
&= \frac{2}{3}
\end{aligned}
$$

(b)

$$
\begin{aligned}
F_{R^2}(x)
&= P(R \le \sqrt{x}) \\
&= \frac{\text{the area of the disk with radius $\sqrt{x}$}}{\text{the area of the disk with radius 1}} \\
&= \frac{\pi x}{\pi} \\
&= x
\end{aligned}
$$
for $0 \le x \le 1$.

$$
\begin{aligned}
F_{R}(x)
&= P(R \le x) \\
&= \frac{\text{the area of the disk with radius $x$}}{\text{the area of the disk with radius 1}} \\
&= \frac{\pi x^2}{\pi} \\
&= x^2
\end{aligned}
$$
for $0 \le x \le 1$.

$$
\begin{aligned}
f_{R^2}(x) = 1
\end{aligned}
$$
for $0 \le x \le 1$.

$$
\begin{aligned}
f_{R}(x) = 2x
\end{aligned}
$$
for $0 \le x \le 1$.

By definition of expectation
$$
\mathbb{E}[R] = \int_0^1 r 2r \,dr = \frac{2}{3}
$$

Or by taking $R=\sqrt{R^2}$, we have
$$
\mathbb{E}[R] = \int_0^1 \sqrt{r} \,dr = \frac{2}{3} \left[r^{\frac{3}{2}}\right]_0^1 = \frac{2}{3}
$$

### Q36

Let $X$ and $Y$ be discrete r.v.s.

(a) Use 2D LOTUS (without assuming linearity) to show that $\mathbb{E}[X+Y] = \mathbb{E}[X]+\mathbb{E}[Y]$.

(b) Now suppose that $X$ and $Y$ are independent. Use 2D LOTUS to show that they are uncorrelated, i.e., $\mathbb{E}[XY] = \mathbb{E}[X] \mathbb{E}[Y]$.

Answer:

(a)
By 2D LOTUS, we have
$$
\begin{aligned}
\mathbb{E}[X+Y]
&= \sum_x \sum_y (x+y) P(X=x, Y=y) \\
&= \sum_x \sum_y (xP(X=x, Y=y) + yP(X=x, Y=y)) \\
&= \sum_x \sum_y xP(X=x, Y=y) + \sum_x \sum_y yP(X=x, Y=y) \\
&= \sum_x xP(X=x) + \sum_y yP(Y=y) \\
&= \mathbb{E}[X]+\mathbb{E}[Y]
\end{aligned}
$$

(b)
$$
\begin{aligned}
\mathbb{E}[XY]
&= \sum_x \sum_y xy P(X=x, Y=y) \\
&= \sum_x \sum_y xP(X=x) yP(Y=y) \\
&= \sum_y \sum_x xP(X=x) yP(Y=y) \\
&= \sum_y yP(Y=y) \mathbb{E}[X] \\
&= \mathbb{E}[X] \mathbb{E}[Y]
\end{aligned}
$$

### Q37

Let $X$ and $Y$ be i.i.d. continuous random variables with PDF $f$, mean $\mu$, and variance $\sigma^2$. We know that the expected squared distance of $X$ from its mean is $\sigma^2$, and likewise for $Y$; this problem is about the expected squared distance of $X$ from $Y$.

(a) Use 2D LOTUS to express $\mathbb{E}[(X−Y)^2]$ as a double integral.

(b) By expanding $(x−y)^2=x^2−2xy+ y^2$
show that
$$
\mathbb{E}[(X−Y)^2] = 2\sigma^2
$$
and evaluating the double integral from (a).

(c) Give an alternative proof of the result from (b), based on the trick of adding and
subtracting µ:
$$
(X−Y)^2 = (X−\mu + \mu−Y)^2 = (X−\mu)^2−2(X−\mu)(Y−\mu) + (Y−\mu)^2.
$$

Answer:

(a)

$$
\mathbb{E}[(X−Y)^2] = \iint_{\mathbb{R}^2} (x-y)^2 f_{X,Y}(x,y) \,dx \,dy = \iint_{\mathbb{R}^2} (x-y)^2 f(x)f(y) \,dx \,dy
$$

(b)
$$
\begin{aligned}
\mathbb{E}[(X−Y)^2]
&= \iint_{\mathbb{R}^2} (x-y)^2 f(x)f(y) \,dx \,dy \\
&= \iint_{\mathbb{R}^2} (x^2 -2xy +y^2) f(x)f(y) \,dx \,dy \\
&= \iint_{\mathbb{R}^2} x^2 f(x)f(y) \,dx \,dy - \iint_{\mathbb{R}^2} 2xy f(x)f(y) \,dx \,dy + \iint_{\mathbb{R}^2} y^2 f(x)f(y) \,dx \,dy \\
&= \int f(y)(\sigma^2+\mu^2) \,dy - \int2yf(y) \mu \,dy + \int f(x) (\sigma^2+\mu^2) \,dx \\
&= (\sigma^2+\mu^2) \int f(y) \,dy - 2 \mu^2 + (\sigma^2+\mu^2) \int f(x) \,dx \\
&= (\sigma^2+\mu^2) - 2 \mu^2 + (\sigma^2+\mu^2) \\
&= 2 \sigma^2
\end{aligned}
$$

(c)
$$
\begin{aligned}
\mathbb{E}[(X−Y)^2]
&= \mathbb{E}[(X−\mu + \mu−Y)^2] \\
&= \mathbb{E}[(X−\mu)^2−2(X−\mu)(Y−\mu) + (Y−\mu)^2] \\
&= \mathbb{E}[(X−\mu)^2] - 2\mathbb{E}[(X−\mu)(Y−\mu)] + \mathbb{E}[(Y−\mu)^2] \\
&= \sigma^2 - 2\mathbb{E}[X−\mu]\mathbb{E}[Y−\mu] + \sigma^2 \\
&= 2\sigma^2
\end{aligned}
$$

## Covariance

### Q38

Let $X$ and $Y$ be r.v.s. Is it correct to say

“$\max(X,Y) + \min(X,Y) = X+Y$”?

Is it correct to say

“$\operatorname{Cov}(\max(X,Y),\min(X,Y)) = \operatorname{Cov}(X,Y)$ since either the max is $X$ and
the min is $Y$ or vice versa, and covariance is symmetric”?

Explain.

Answer:

It is correct to say $\max(X,Y) + \min(X,Y) = X+Y$ because it holds for every realization of $X,Y$.

Be by definition of covariance, we have
$$
\begin{aligned}
\operatorname{Cov}(\max(X,Y),\min(X,Y))
&=\mathbb{E}[\max(X,Y) \min(X,Y)] - \mathbb{E}[\max(X,Y)]\mathbb{E}[\min(X,Y)] \\
&= \mathbb{E}[XY] - \mathbb{E}[\max(X,Y)]\mathbb{E}[\min(X,Y)] \\
\end{aligned}
$$

$$
\operatorname{Cov}(X,Y) = \mathbb{E}[XY] - \mathbb{E}[X]\mathbb{E}[Y]
$$

So we need to compare $\mathbb{E}[\max(X,Y)]\mathbb{E}[\min(X,Y)]$ and $\mathbb{E}[X]\mathbb{E}[Y]$.

Suppose $X$ and $Y$ can only take two values, 1 and -1, each with 50% probability. We have $\mathbb{E}[X]\mathbb{E}[Y] = 0$, since $\mathbb{E}[X]=0$. But

$$
\begin{aligned}
\mathbb{E}[\min(X,Y)]
&= \sum_x \sum_y \min(x,y) P(X=x)P(Y=y) \\
&= \min(1,2) \cdot 0.25 + \min(1,-2) \cdot 0.25 + \min(-1,2) \cdot 0.25 + \min(-1,-2) \cdot 0.25 \\
&= 1 \cdot 0.25 + (-2) \cdot 0.25 +(-1) \cdot 0.25 + (-2) \cdot 0.25 \\
&= -1
\end{aligned}
$$

$$
\begin{aligned}
\mathbb{E}[\max(X,Y)]
&= \sum_x \sum_y \max(x,y) P(X=x)P(Y=y) \\
&= \max(1,2) \cdot 0.25 + \max(1,-2) \cdot 0.25 + \max(-1,2) \cdot 0.25 + \max(-1,-2) \cdot 0.25 \\
&= 2 \cdot 0.25 + 1 \cdot 0.25 + 2 \cdot 0.25 + (-1) \cdot 0.25 \\
&= 1
\end{aligned}
$$

$$
\mathbb{E}[\max(X,Y)]\mathbb{E}[\min(X,Y)] \ne \mathbb{E}[X]\mathbb{E}[Y]
$$

Therefore,
$$
\operatorname{Cov}(\max(X,Y),\min(X,Y)) \ne \operatorname{Cov}(X,Y)
$$

### Q39

Two fair, six-sided dice are rolled (one green and one orange), with outcomes $X$ and $Y$ for the green die and the orange die, respectively.

(a) Compute the covariance of $X+Y$ and $X−Y$.

(b) Are $X+Y$ and $X−Y$ independent?

Answer:

(a)

$$
\begin{aligned}
\operatorname{Cov}(X+Y,X-Y)
&= \mathbb{E}[X^2 - Y^2] - \mathbb{E}[X+Y]\mathbb{E}[X-Y] \\
&= \mathbb{E}[X^2] - \mathbb{E}[Y^2] - (\mathbb{E}[X] + \mathbb{E}[Y])(\mathbb{E}[X] - \mathbb{E}[Y]) \\
&= \mathbb{E}[X^2] - \mathbb{E}[Y^2] - ((\mathbb{E}[X])^2 - (\mathbb{E}[Y])^2) \\
&= \operatorname{Var}(X) - \operatorname{Var}(Y) \\
&= 0
\end{aligned}
$$

(b)

There are not independent, if $X+Y=12$, we know $X-Y=0$.

### Q40

Let $X$ and $Y$ be i.i.d. $\operatorname{Unif}(0,1)$.

(a) Compute the covariance of $X+Y$ and $X−Y$.

(b) Are $X+Y$ and $X−Y$ independent?

Answer:

(a)

From the result of Q39 (a), we know that if $\operatorname{Var}(X) = \operatorname{Var}(Y)$, we have
$\operatorname{Cov}(X+Y,X-Y) = 0$. So the result is 0.

(b)

Intuitively, knowing that the sum is close to 2 restricts the possible values of the difference to a small interval around 0.

### Q41

Let $X$ and $Y$ be standardized r.v.s (i.e., marginally they each have mean $0$ and
variance $1$) with correlation $\rho \in (−1,1)$. Find $a,b,c,d$ (in terms of $\rho$) such that $Z=aX+bY$ and $W=cX+dY$ are uncorrelated but still standardized.

Answer:

#### Solution 1

We need to meet the following requirements:
$$
\begin{aligned}
\operatorname{Cov}(Z,W)
&= \mathbb{E}[ZW] - \mathbb{E}[Z]\mathbb{E}[W] \\
&= \mathbb{E}[acX^2 + (ad+bc)XY + bdY^2] - \mathbb{E}[aX+bY] \mathbb{E}[cX+dY] \\
&= ac\mathbb{E}[X^2] + (ad+bc)\mathbb{E}[XY] + bd\mathbb{E}[Y^2] - ac(\mathbb{E}[X])^2 - (ad+bc)\mathbb{E}[X]\mathbb{E}[Y] - bd(\mathbb{E}[Y])^2 \\
&= ac\operatorname{Var}[X] + (ad+bc)\operatorname{Cov}(X,Y) + bd\operatorname{Var}[Y] \\
&= ac + bd + (ad+bc) \rho \sqrt{\operatorname{Var}[X]\operatorname{Var}[Y]} \\
&= ac + bd + (ad+bc) \rho \\
&= 0
\end{aligned}
$$

Since $\mathbb{E}[X] = \mathbb{E}[Y] = 0$, by linearity, we have $\mathbb{E}[Z] = \mathbb{E}[W] = 0$, it does not provide any restriction on $a,b,c,d$.

$$
\begin{aligned}
\operatorname{Var}(Z)
&= \mathbb{E}[Z^2] - (\mathbb{E}[Z])^2 \\
&= a^2\mathbb{E}[X^2] + 2ab\mathbb{E}[XY] + b^2\mathbb{E}[Y^2] - (a\mathbb{E}[X]+b\mathbb{E}[Y])^2 \\
&= a^2\mathbb{E}[X^2] + 2ab\mathbb{E}[XY] + b^2\mathbb{E}[Y^2] - a^2(\mathbb{E}[X])^2 - 2ab\mathbb{E}[X]\mathbb{E}[Y] - b^2(\mathbb{E}[Y])^2 \\
&= a^2\operatorname{Var}[X] + b^2\operatorname{Var}[Y] + 2ab \operatorname{Cov}(X,Y)\\
&= a^2+b^2 + 2ab\rho \\
&=1
\end{aligned}
$$

Similarity, we need $c^2+d^2 + 2cd\rho=1$. Therefore, the equations set is
$$
\begin{cases}
ac + bd + (ad+bc) \rho = 0 \\
a^2+b^2 + 2ab\rho = 1 \\
c^2+d^2 + 2cd\rho = 1 \\
\end{cases}
$$

By the result from Q39 and Q40, we can let $a=b, c=-d$, then we have
$$
\begin{cases}
0 = 0 \\
2a^2 + 2a^2p = 1 \\
2c^2 -2c^2 \rho = 1 \\
\end{cases}
$$

So
$$
a=b=\sqrt{\frac{1}{2(1+\rho)}}
$$

$$
c=-d=\sqrt{\frac{1}{2(1-\rho)}}
$$

Since we have $\rho \in (−1,1)$, $a,b,c,d$ exists.

#### Solution 2

We have
$$
\begin{bmatrix} Z \\ W \end{bmatrix} =
\begin{bmatrix} a & b \\ c & d \end{bmatrix}
\begin{bmatrix} X \\ Y \end{bmatrix}
$$

Let
$$
\mathbf R =\begin{bmatrix} X \\ Y \end{bmatrix}
$$

$$
\mathbf S =\begin{bmatrix} Z \\ W \end{bmatrix}
$$

$$
A=\begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

__How Matrix $A$ changes the expectation and covariance__

Let
$$
\boldsymbol\mu_{\mathbf R} = \mathbb E[\mathbf R]
$$

We have
$$
\Sigma_{\mathbf R}
=\mathbb E[(\mathbf R-\boldsymbol\mu_{\mathbf R})
(\mathbf R-\boldsymbol\mu_{\mathbf R})^\top].
$$

Check the changes to the expectation. By the linearity of expectation we have
$$
\boldsymbol\mu_{\mathbf S}
=\mathbb E[A\mathbf R]
=A \boldsymbol\mu_{\mathbf R}.
$$

Check the changes to the covariance. First, observe that
$$
\begin{aligned}
\mathbf S - \boldsymbol\mu_{\mathbf S}
&= A \mathbf R - A \boldsymbol\mu_{\mathbf R} \\
&= A (\mathbf R - \boldsymbol\mu_{\mathbf R}) \\
\end{aligned}
$$

By the definition of covariance, we have
$$
\begin{aligned}
\Sigma_{\mathbf S}
&=\mathbb E[(\mathbf S-\boldsymbol\mu_{\mathbf S})
(\mathbf S-\boldsymbol\mu_{\mathbf S})^\top]\\
&=\mathbb E[A(\mathbf R-\boldsymbol\mu_{\mathbf R})
(A(\mathbf R-\boldsymbol\mu_{\mathbf R}))^\top]\\
&=\mathbb E[A(\mathbf R-\boldsymbol\mu_{\mathbf R})
(\mathbf R-\boldsymbol\mu_{\mathbf R})^\top A^\top]\\
&=A\mathbb E[(\mathbf R-\boldsymbol\mu_{\mathbf R})
(\mathbf R-\boldsymbol\mu_{\mathbf R})^\top]A^\top\\
&=A\Sigma_{\mathbf R}A^\top.
\end{aligned}
$$

__Resolve matrix A__

So we have
$$
\begin{aligned}
\Sigma_{\mathbf S}
&= A \Sigma_{\mathbf R} A^\top
&=
A
\begin{bmatrix}
1 & \rho \\
\rho & 1 \\
\end{bmatrix}
A^\top
&=\begin{bmatrix}
1 & 0 \\
0 & 1 \\
\end{bmatrix}
\end{aligned}
$$

Since $\Sigma_{\mathbf R}$ is symmetric, let
$$
\Sigma_{\mathbf R} = Q \Lambda Q^\top
$$
$$
\Lambda=
\begin{bmatrix}
\lambda_1 & 0 \\
0 & \lambda_2 \\
\end{bmatrix}
$$

we have
$$
\begin{aligned}
A Q \Lambda Q^\top A^\top = I
&\iff (AQ) \Lambda (AQ)^\top = I
\end{aligned}
$$

Let $C=AQ$, we have
$$
C
\begin{bmatrix}
\lambda_1 & 0 \\
0 & \lambda_2 \\
\end{bmatrix}
C^\top
= I
$$

Let
$$
C = \begin{bmatrix}
c_1 & 0 \\
0 & c_2 \\
\end{bmatrix}
$$

We have
$$
\begin{bmatrix}
c_1^2 \lambda_1 & 0 \\
0 & c_2^2 \lambda_2 \\
\end{bmatrix}
= I
$$

Since we can find the $\lambda_1, \lambda_2$, we can find $a, b, c, d$.

### Q42

Let $X$ be the number of distinct birthdays in a group of 110 people (i.e., the number of days in a year such that at least one person in the group has that birthday). Under the usual assumptions (no February 29, all the other 365 days of the year are equally likely, and the day when one person is born is independent of the days when the other people are born), find the mean and variance of $X$.

Answer:

Let $D_i$ be the indicator that there is a birth at day $i$. We have
$$
P(D_i = 1) = 1-(\frac{364}{365})^{110} \approx 0.2605
$$

$$
\mathbb{E}[X]=\sum_1^{365} \mathbb{E} [D_i] = 365 (1-(\frac{364}{365})^{110}) \approx 95.083
$$

$$
\operatorname{Var}(X) = 365 \operatorname{Var}(D_1) + 2 \binom{365}{2} \operatorname{Cov}(D_1, D_2)
$$

To get the covariance, note that
$$
\begin{aligned}
\operatorname{Cov}(D_1, D_2)
&= \mathbb{E}[D_1 D_2] - \mathbb{E}[D_1]\mathbb{E}[D_2] \\
\end{aligned}
$$

and
$$
\begin{aligned}
\mathbb{E}[D_1 D_2]
&= P(D_1 D_2 = 1) \\
&= P(D_1 = 1 \cap D_2 = 1) \\
&= P(D_1 = 1) + P(D_2 = 1) - P(D_1 = 1 \cup D_2 = 1) \\
&= P(D_1 = 1) + P(D_2 = 1) - (1 - P(\text{no birthday in these two days}) \\
&\approx 2 \cdot 0.2605 - (1 - (\frac{363}{365})^{110}) \\
&\approx 0.0674
\end{aligned}
$$

So
$$
\operatorname{Cov}(D_1, D_2) \approx 0.0674 - 0.2605^2 \approx -0.00046
$$

For the variance of $D_1$, we have
$$
\begin{aligned}
\operatorname{Var}(D_1)
&= \mathbb{E}[D_1^2] - (\mathbb{E}[D_1])^2 \\
&= P(D_1^2 = 1) - (\mathbb{E}[D_1])^2 \\
&= P(D_1 = 1) - (\mathbb{E}[D_1])^2 \\
&\approx 0.1926
\end{aligned}
$$

Therefore,
$$
\begin{aligned}
\operatorname{Var}(X)
&= 365 \operatorname{Var}(D_1) + 2 \binom{365}{2} \operatorname{Cov}(D_1, D_2) \\
&\approx 365 \cdot 0.1926 + 365 \cdot 364 \cdot -0.00046025
\end{aligned}
$$

### Q43

(a) Let $X$ and $Y$ be Bernoulli r.v.s, possibly with different parameters. Show that if $X$
and $Y$ are uncorrelated, then they are independent.

(b) Give an example of three Bernoulli r.v.s such that each pair of them is uncorrelated,
yet the three r.v.s are dependent.

Answer:

(a)

We know that
$$
\begin{aligned}
\operatorname{Cov}(X, Y)
&= \mathbb{E}[XY] - \mathbb{E}[X]\mathbb{E}[Y] \\
&= \sum_{x=0}^1 \sum_{y=0}^1 xy P(X=x, Y=y) - P(X=1)P(Y=1) \\
&= P(X=1, Y=1) - P(X=1)P(Y=1) \\
&= 0
\end{aligned}
$$

$$
\begin{aligned}
P(X=1, Y=0)
&= P(X=1) - P(X=1,Y=1) \\
&= P(X=1) - P(X=1)P(Y=1) \\
&= P(X=1)(1-P(Y=1)) \\
&= P(X=1)(Y=0)
\end{aligned}
$$

$$
\begin{aligned}
P(X=0, Y=1)
&= P(Y=1) - P(X=1, Y=1) \\
&= P(Y=1) - P(X=1)P(Y=1) \\
&= P(Y=1)(1-P(X=1)) \\
&= P(Y=1)P(X=0)
\end{aligned}
$$

$$
\begin{aligned}
P(X=0, Y=0)
&= P(Y=0) - P(X=1, Y=0) \\
&= P(Y=0) - P(X=1)(Y=0) \\
&= P(Y=0)(1-P(X=1)) \\
&= P(Y=0)P(X=0)
\end{aligned}
$$

Therefore, $X$ and $Y$ are independent.

(b)

Let $X \sim \operatorname{Bern}(0.5)$, $Y \sim \operatorname{Bern}(0.5)$, and $X, Y$ are independent. Let $Z = X \oplus Y$.

Each pair are independent, but the three are not independent, since $X, Y$ determine $Z$.

### Q44

Find the variance of the number of toys needed until you have a complete set in Example 4.3.12 (the coupon collector problem), as a sum.

Example 4.3.12 (Coupon collector). Suppose there are $n$ types of toys, which you
are collecting one by one, with the goal of getting a complete set. When collecting
toys, the toy types are random (as is sometimes the case, for example, with toys
included in cereal boxes or included with kids’ meals from a fast food restaurant).
Assume that each time you collect a toy, it is equally likely to be any of the $n$ types.
What is the expected number of toys needed until you have a complete set?

Answer:

Let
$$
X = \sum_{i=1}^n N_i
$$

Where $X$ is the number of toys needed until you have a complete set. $N_1$ is the number of toys you need to meet the first new type of toy. $N_2$ is the number of extra toys, to meet the second new type of toy, and so forth.

Obviously, $N_1=1$. Also, we have $N_2 \sim \operatorname{FS}(n-1/n)$, and similarly
$$
N_i \sim \operatorname{FS}(\frac{n-i+1}{n})
$$

Therefore, we have
$$
\begin{aligned}
\operatorname{Var}(X)
&= \operatorname{Var}(\sum_{k=1}^n N_k) \\
&= \sum_{i=1}^n \operatorname{Var}(N_i) + 2 \sum_{i \lt j} \operatorname{Cov}(N_i, N_j)
\end{aligned}
$$

Because the type of the coupon is independent, $N_i$4$ are independent, so we have
$$
\operatorname{Cov}(N_i, N_j) = 0
$$

So
$$
\operatorname{Var}(X) = \sum_{i=1}^n \operatorname{Var}(N_i) = \sum_{i=1}^n \frac{n(i-1)}{(n-i+1)^2}
$$

### Q45

A random triangle is formed in some way, such that all pairs of angles have the same joint distribution. What is the correlation between two of the angles (assuming that the variance of the angles is nonzero)?

Answer:

Let $X, Y, Z$ be the three angles. Let
$$
\operatorname{Var}(X) = \operatorname{Var}(Y) = \operatorname{Var}(Z) = \sigma^2
$$
And let
$$
\operatorname{Cov}(X,Y) = \operatorname{Cov}(X,Z) = \operatorname{Cov}(Y,Z) = c
$$

Because
$$
\begin{aligned}
\operatorname{Var}(X+Y+Z)
&= \operatorname{Var}(X) + \operatorname{Var}(Y) + \operatorname{Var}(Z) + 2 \operatorname{Cov}(X,Y) + 2 \operatorname{Cov}(X,Z) + 2 \operatorname{Cov}(Y,Z) \\
&= 3 \sigma^2+6c \\
&= \operatorname{Var}(\pi) \\
&= 0
\end{aligned}
$$

We know that $\sigma^2 = -2c$. Therefore,
$$
\operatorname{Corr}(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}} = \frac{c}{\sigma^2} = -\frac{1}{2}.
$$

### Q46

Each of $n \ge 2$ people puts their name on a slip of paper (no two have the same name). The slips of paper are shuffled in a hat, and then each person draws one (uniformly at random at each stage, without replacement). Find the standard deviation of the number of people who draw their own names.

Answer:

Let $X$ be the number of person who draw their own names. Let $S_i$ be the indicator that the person $i$ draw his own name.

By the symmetry, we have
$$
\begin{aligned}
\operatorname{Var}(X)
&= \sum_{i=1}^n \operatorname{Var}(S_i) + \sum_{i \lt j} 2\operatorname{Cov}(S_i, S_j) \\
&= n \operatorname{Var}(S_1) + 2 \binom{n}{2} \operatorname{Cov}(S_1, S_2) \\
\end{aligned}
$$

For the covariance, we have
$$
\begin{aligned}
\operatorname{Cov}(S_1, S_2)
&= \mathbb{E}[S_1 S_2] - \mathbb{E}[S_1] \mathbb{E}][S_2] \\
&= P(S_1=1, S_2=1) - \frac{1}{n^2} \\
&= \frac{1}{n} \frac{1}{n-1} - \frac{1}{n^2} \\
&= \frac{1}{n^2(n-1)}
\end{aligned}
$$

For the variance of $S_1$, we have
$$
\begin{aligned}
\operatorname{Var}(S_1)
&= \mathbb{E}[S_1^2] - (\mathbb{E}[S_1])^2 \\
&= P(S_1 = 1) - P(S_1 = 1)^2 \\
&= \frac{1}{n} - \frac{1}{n^2} \\
&= \frac{n-1}{n^2}
\end{aligned}
$$

Therefore,
$$
\begin{aligned}
\operatorname{Var}(X)
&= n \frac{n-1}{n^2} + n(n-1) \frac{1}{n^2(n-1)} \\
&= \frac{n-1}{n} + \frac{1}{n} \\
&= 1
\end{aligned}
$$

$$
\operatorname{SD}(X) = \sqrt{\operatorname{Var}(X)} = 1
$$

### Q47

As in Example 4.4.7, an urn contains $w$ white balls and $b$ black balls. The balls are randomly drawn one by one without replacement until $r$ white balls have been drawn. Let $X \sim \operatorname{NHGeom}(w,b,r)$ be the number of black balls drawn before drawing the $r$-th white ball. In this exercise, you will derive $\operatorname{Var}(X)$.

As explained in Example 4.4.7, we can assume that we continue drawing balls until the urn has been emptied out. Label the black balls as $1,2,\ldots,b$, and write
$$
X=\sum_{j=1}^b I_j
$$
where $I_j$ is the indicator of black ball $j$ being drawn before the $r$-th white ball is drawn.

(a) Show that
$$
\mathbb{E}[I_j] = \frac{r}{w+1}
$$

(b) Give an intuitive explanation of whether $I_i$ and $I_j$ are positively correlated, uncorrelated, or negatively correlated, for $i \ne j$.

(c) Show that for $i \ne j$,
$$
\mathbb{E}[I_i I_j] = \frac{\binom{r+1}{2}}{\binom{w+2}{2}} = \frac{(r+1)r}{(w+2)(w+1)}
$$

Hint: Imagine $w+2$ slots, into which black balls $i$ and $j$ and the $w$ white balls will be placed. All orderings for these $w+2$ balls are equally likely.

(d) Find an expression for $\operatorname{Var}(X)$. With some algebra (which you don’t have to do), your expression should simplify to
$$
\operatorname{Var}(X) = \frac{rb(w+b+1)(w-r+1)}{(w+1)^2(w+2)}.
$$

Answer:

(a)

Assume all the balls are drawn, the balls are ordered in the order that they are drawn. There are $w$ balls, and they partitioned the order into $w+1$ regions. By symmetry the black ball $j$ can be in any of the region with equal probability. Therefore, the probability that the black ball $j$ appears before the first $r$ white balls is
$$
\mathbb{E}[I_j] = P(I_j=1) = \frac{r}{w+1}
$$

(b)

Suppose there are 2 black balls and 1 white ball. Assume $r=1$. We have all the possible arrangement like this:
$$
\begin{array}{c|c}
\text{case}&\text{arrangement} \\
\hline
1&w, b_1, b_2 \\
2&w, b_2, b_1 \\
3&b_1, w, b_2 \\
4&b_2, w, b_1 \\
5&b_1, b_2, w \\
6&b_2, b_1, w \\
\end{array}
$$

In this case, $P(I_1 = 1)=P(I_2 = 1) = 1/2$.
Given $I_1=1$, which is the case 3,5,6, that $I_2 = 1$ is case 5, 6, so we have $P(I_2=1 \mid I_1=1) = 2/3$
Given $I_1=0$, which is the case 1,2,4, that $I_2 = 0$ is case 1, 2, so we have $PP(I_2=0 \mid I_1=0) = 2/3$.
So $I_1$ and $I_2$ are positive correlated.

Base on the interpretation to the experiment in part (a), each black balls are independently, with equal probability be assigned to regions partitioned by the white balls. So $I_i$ and $I_j$ are uncorrelated for $i \ne j$.

(c)

$$
\mathbb{E}[I_i, I_j] = P(I_i=1, I_j=1)
$$

Based on the hint, the possible assigned to the black ball among the $w+2$ slot is
$$
\binom{w+2}{2}
$$

Among this arrangement, we only allow $r-1$ white balls to be placed with the black balls, so the favorable outcome is
$$
\binom{2+r-1}{2}
$$
Therefore we have
$$
\mathbb{E}[I_i, I_j] = \frac{\binom{r+1}{2}}{\binom{w+2}{2}}
$$

(d)

Based on the result from (c)
$$
\begin{aligned}
\operatorname{Var}(X)
&=\operatorname{Var}(\sum_{j=1}^b I_j) \\
&= b \operatorname{Var}[I_1] + 2 \binom{b}{2} \operatorname{Cov}(I_1, I_2) \\
&= b (\mathbb{E}[I_1^2] - (\mathbb{E}[I_1])^2) + b(b-1)(\mathbb{E}[I_1 I_2] - (\mathbb{E}[I_1])^2) \\
&= b \mathbb{E}(I_1) - b^2 (\mathbb{E}(I_1))^2 + b(b-1) \mathbb{E}[I_1 I_2] \\
&= b \frac{r}{w+1} - b^2 (\frac{r}{w+1})^2 + b(b-1) \frac{(r+1)r}{(w+2)(w+1)} \\
&= \frac{br(w+1)(w+2) - b^2 r^2 (w+2) + b(b-1)(r+1)r(w+1)}{(w+1)^2 (w+2)} \\

\end{aligned}
$$

### Q48

Athletes compete one at a time at the high jump. Let $X_j$ be how high the $j$-th
jumper jumped, with $X_1,X_2,\ldots$ i.i.d. with a continuous distribution. We say that the $j$-th jumper sets a record if $X_j$ is greater than all of $X_{j−1},\ldots,X_1$.

Find the variance of the number of records among the first $n$ jumpers (as a sum). What happens to the variance as $n \to \infty$?

Answer:

Let $R$ be the number of the records in the $n$ jumps. Let $I_i$ be the indicator that the $i$-th jump is a record.
$$
\begin{aligned}
\operatorname{Var}(R)
&= \operatorname{Var}(\sum_{i=1}^n I_i) \\
&= \sum_{i=1}^n \operatorname{Var}(I_i) + 2 \sum_{i \lt j} \operatorname{Cov}(I_i, I_j)
\end{aligned}
$$

For $i \lt j$, we need to find out
$$
\mathbb{E}[I_i], \qquad \mathbb{E}[I_i, I_j]
$$

We have
$$
\mathbb{E}[I_1] = 1
$$

Since $X_1,\ldots, X_n$ are independent, and by the symmetry, we have
$$
\mathbb{E}[I_2] = P(I_2 = 1) = P(X_2 \gt X_1) = \frac{1}{2}
$$

$$
\mathbb{E}[I_3] = P(I_3 = 1) = P(X_3 \gt X_2, X_3 \gt X_1) = \frac{1}{3}
$$

$$
\mathbb{E}[I_n] = \frac{1}{n}
$$

For $i \lt j$, we have
$$
\begin{aligned}
\mathbb{E}[I_i, I_j]
&= P(I_i = 1, I_j = 1) \\
&= P(I_i = 1 \mid I_j = 1) P(I_j = 1)
\end{aligned}
$$

However, given that the $j$-th jumper sets a record, all possible relative orderings of the first $j-1$ jumpers remain equally likely by symmetry. Therefore, we have
$$
P(I_i = 1 \mid I_j = 1) = P(I_i = 1)
$$
So
$$
\mathbb{E}[I_i I_j] = P(I_i = 1) P(I_j = 1) = \frac{1}{ij}
$$

So we have
$$
\begin{aligned}
\operatorname{Var}(I_i)
&= \mathbb{E}[I_i^2] - (\mathbb{E}[I_i])^2 \\
&= \frac{1}{i} - \frac{1}{i^2} \\
&= \frac{i-1}{i^2} \\
\end{aligned}
$$

$$
\begin{aligned}
\operatorname{Cov}(I_i, I_j)
&= \mathbb{E}[I_i I_j] - \mathbb{E}[I_i] \mathbb{E}[I_j] \\
&= \frac{1}{ij} - \frac{1}{ij} \\
&= 0
\end{aligned}
$$

Therefore
$$
\begin{aligned}
\operatorname{Var}(R)
&= \operatorname{Var}(\sum_{i=1}^n I_i) \\
&= \sum_{i=1}^n \operatorname{Var}(I_i) + 2 \sum_{i \lt j} \operatorname{Cov}(I_i, I_j) \\
&= \sum_{i=1}^n (\frac{1}{n} - \frac{1}{n^2})
\end{aligned}
$$

And
$$
\begin{aligned}
\lim_{n \to \infty} \operatorname{Var}(R)
&= +\infty
\end{aligned}
$$

### Q49

A chicken lays a $\operatorname{Pois}(\lambda)$ number $N$ of eggs. Each egg hatches a chick with probability $p$, independently. Let $X$ be the number which hatch, so $X \mid N = n \sim \operatorname{Bin}(n,p)$.

Find the correlation between $N$ (the number of eggs) and $X$ (the number of eggs which hatch). Simplify; your final answer should work out to a simple function of p (the $\lambda$ should cancel out).

Answer:

__Solution 1:__

$$
\operatorname{Cov}(N, X) = \mathbb{E}[NX] - \mathbb{E}[N] \mathbb{E}[X]
$$

Because the distribution of $X$ comes from a realized $N$, to find the $\mathbb{E}[X]$ and $\mathbb{E}[NX]$, we need to sum all the possible $N$.

$$
\begin{aligned}
\mathbb{E}[X]
&= \sum_{n=0}^\infty \mathbb{E}(X \mid N=n) P(N=n) \\
\end{aligned}
$$

We know that $\mathbb{E}(X \mid N=n) = np$, so
$$
\begin{aligned}
\mathbb{E}[X]
&= \sum_{n=0}^\infty np P(N=n) \\
&= p \sum_{n=0}^\infty n P(N=n) \\
&= p \mathbb{E}[N] \\
&= p\lambda
\end{aligned}
$$

$$
\begin{aligned}
\mathbb{E}[NX]
&= \sum_{n=0}^\infty \mathbb{E}[NX \mid N=n] P(N=n) \\
&= \sum_{n=0}^\infty \mathbb{E}[nX \mid N=n] P(N=n) \\
&= \sum_{n=0}^\infty n \mathbb{E}[X \mid N=n] P(N=n) \\
&= \sum_{n=0}^\infty n \cdot np P(N=n) \\
&= p \sum_{n=0}^\infty n^2 P(N=n) \\
&= p \mathbb{E}[N^2] \\
&= p (\operatorname{Var}(N) + (\mathbb{E}[N])^2) \\
&= p (\lambda + \lambda^2)
\end{aligned}
$$

With these information, we can find
$$
\operatorname{Cov}(X, N) = p (\lambda + \lambda^2) - p \lambda^2 = p \lambda
$$

Therefore,
$$
\begin{aligned}
\operatorname{Corr}(X, N)
&= \frac{\operatorname{Cov}(X, N)}{\sqrt{\operatorname{Var}(X) \operatorname{Var}(N)}} \\
\end{aligned}
$$

For the $\operatorname{Var}(X)$ we have
$$
\begin{aligned}
\operatorname{Var}(X)
&= \mathbb{E}[X^2] - (\mathbb{E}[X])^2
\end{aligned}
$$

$$
\begin{aligned}
\mathbb{E}[X^2]
&= \sum_{n=0}^\infty \mathbb{E}[X^2 \mid N=n] P(N=n) \\
\end{aligned}
$$

Since $X \mid N=n \sim \operatorname{Bin}(n, p)$,
$$
\begin{aligned}
\mathbb{E}[X^2 \mid N=n]
&= \operatorname{Var}(X \mid N=n) + (\mathbb{E}[X \mid N=n])^2 \\
&= np(1-p) + n^2 p^2
\end{aligned}
$$

So
$$
\begin{aligned}
\mathbb{E}[X^2]
&= \sum_{n=0}^\infty \mathbb{E}[X^2 \mid N=n] P(N=n) \\
&= \sum_{n=0}^\infty (np(1-p) + n^2 p^2) P(N=n) \\
&= p(1-p) \sum_{n=0}^\infty n P(N=n) + p^2 \sum_{n=0}^\infty n^2 P(N=n) \\
&= p(1-p) \mathbb{E}[N] + p^2 \mathbb{E}[N^2] \\
&= p(1-p) \mathbb{E}[N] + p^2 (\operatorname{Var}(N) + (\mathbb{E}[N])^2) \\
&= p(1-p) \lambda + p^2 (\lambda + \lambda^2) \\
&= p \lambda + p^2 \lambda^2
\end{aligned}
$$

So
$$
\begin{aligned}
\operatorname{Var}(X)
&= \mathbb{E}[X^2] - (\mathbb{E}[X])^2 \\
&= p \lambda + p^2 \lambda^2 - p^2 \lambda^2 \\
&= p \lambda
\end{aligned}
$$

So
$$
\begin{aligned}
\operatorname{Corr}(X, N)
&= \frac{\operatorname{Cov}(X, N)}{\sqrt{\operatorname{Var}(X) \operatorname{Var}(N)}} \\
&= \frac{p \lambda}{\sqrt{p \lambda^2}} \\
&= \sqrt{p}
\end{aligned}
$$

__Solution 2:__

Let $Y$ be the number of eggs that do not hatch. Let $q = 1-p$.

$$
\begin{aligned}
P(X=x, Y=y)
&= P(X=x, N=x+y) \\
&= P(X=x \mid N=x+y) P(N=x+y) \\
&= \binom{x+y}{x} p^{x} q^{y} e^{-\lambda} \frac{\lambda^{x+y}}{(x+y)!} \\
&= \frac{(x+y)!}{x! y!} p^{x} q^{y} e^{-\lambda} \frac{\lambda^{x+y}}{(x+y)!} \\
&= p^x q^y e^{-\lambda} \frac{\lambda^x}{x!} \frac{\lambda^y}{y!} \\
&= e^{-\lambda (p+q)} \frac{(\lambda p)^x}{x!} \frac{(\lambda q)^y}{y!} \\
&= e^{-\lambda p} \frac{(\lambda p)^x}{x!} \cdot e^{-\lambda q} \frac{(\lambda q)^y}{y!} \\
\end{aligned}
$$

Therefore, we have
$$
X \sim \operatorname{Pois}(p \lambda), \qquad Y \sim \operatorname{Pois}(q \lambda)
$$
And $X, Y$ are independent.

$$
\begin{aligned}
\operatorname{Cov}(X, N)
&= \operatorname{Cov}(X, X+Y) \\
&= \operatorname{Cov}(X, X) + \operatorname{Cov}(X, Y) \\
&= \operatorname{Var}(X) \\
&= p \lambda
\end{aligned}
$$

$$
\begin{aligned}
\operatorname{Corr}(X, N)
&= \frac{\operatorname{Cov}(X, N)}{\sqrt{\operatorname{Var}(X) \operatorname{Var}(N)}} \\
&= \frac{p \lambda}{\sqrt{p \lambda \lambda}} \\
&= \sqrt{p}
\end{aligned}
$$

### Q50

Let $X_1,\ldots,X_n$ be random variables such that $\operatorname{Corr}(X_i,X_j) = \rho$ for all $i \ne j$. Show that
$$
\rho \ge - \frac{1}{n-1}.
$$
This is a bound on how negatively correlated a collection of r.v.s can all be
with each other.

Hint: Assume $\operatorname{Var}(X_i) = 1$ for all $i$; this can be done without loss of generality, since
rescaling two r.v.s by positive constant does not affect the correlation between them. Then use the fact that $\operatorname{Var}(X_1 +\ldots+ X_n) \ge 0$.

Answer:

Assume $\operatorname{Var}(X_i) = 1$, this can be done without lose generality, since rescaling two r.v. does not affect the correlation between them.

We know that
$$
\begin{aligned}
\operatorname{Var}(X_1 +\ldots+ X_n)
&= \sum_{i=1}^n \operatorname{Var}(X_i) + 2 \sum_{i \lt j} \operatorname{Cov}(X_i, X_j) \\
&= n + 2 \sum_{i \lt j} \rho \sqrt{\operatorname{Var}(X_i) \operatorname{Var}(X_j)} \\
&= n + 2 \binom{n}{2} \rho \\
&= n + n(n-1) \rho \\
\end{aligned}
$$

Therefore we have
$$
\begin{aligned}
n + n(n-1) \rho \ge 0
&\iff (n-1) \rho \ge -1 \\
&\iff \rho \ge - \frac{1}{n-1}
\end{aligned}
$$

### Q51

Let $X$ and $Y$ be independent r.v.s. Show that
$$
\operatorname{Var}(XY) =
\operatorname{Var}(X)\operatorname{Var}(Y) +
(\mathbb{E}[X])^2 \operatorname{Var}(Y) +
(\mathbb{E}[Y])^2 \operatorname{Var}(X).
$$

Hint: It is often useful when working with a second moment $\mathbb{E}[T^2]$ to express it as
$\operatorname{Var}(T) + (\mathbb{E}[T])^2$.

Answer:

$$
\begin{aligned}
\operatorname{Var}(XY)
&= \mathbb{E} [X^2 Y^2] - (\mathbb{E} [XY])^2 \\
&= \mathbb{E} [X^2] \mathbb{E}[Y^2] - (\mathbb{E}[X])^2 (\mathbb{E}[Y])^2 \\
&= (\operatorname{Var}(X) + (\mathbb{E}[X])^2) (\operatorname{Var}(Y) + (\mathbb{E}[Y])^2) - (\mathbb{E}[X])^2 (\mathbb{E}[Y])^2 \\
&= \operatorname{Var}(X) \operatorname{Var}(Y) + (\mathbb{E}[Y])^2 \operatorname{Var}(X) + (\mathbb{E}[X])^2 \operatorname{Var}(Y) + (\mathbb{E}[X])^2 (\mathbb{E}[Y])^2 - (\mathbb{E}[X])^2 (\mathbb{E}[Y])^2 \\
&= \operatorname{Var}(X) \operatorname{Var}(Y) + (\mathbb{E}[Y])^2 \operatorname{Var}(X) + (\mathbb{E}[X])^2 \operatorname{Var}(Y)
\end{aligned}
$$

### Q52

Stat 110 shirts come in $3$ sizes: small, medium, and large. There are $n$ shirts of each size (where $n \ge 2$). There are $3n$ students. For each size, $n$ of the students have that size as the best fit. This seems ideal. But suppose that instead of giving each student the right size shirt, each student is given a shirt completely randomly (all allocations of the shirts to the students, with one shirt per student, are equally likely). Let $X$ be the number of students who get their right size shirt.

(a) Find $\mathbb E [X]$.

(b) Give each student an ID number from $1$ to $3n$, such that the right size shirt is small for students $1$ through $n$, medium for students $n+1$ through $2n$, and large for students $2n+1$ through $3n$. Let $A_j$ be the event that student $j$ gets their right size shirt. Find $P(A_1,A_2)$ and $P(A_1,A_{n+1})$.

(c) Find $\operatorname{Var}(X)$.

Answer:

(a)

Let $I_i$ be the indicator that student $i$ get the right size, for $1 \le i \le 3n$. By symmetry, each students has the equal probability to get the three sizes, therefore
$$
P(I_1 = 1) = P(I_2 = 1) = \ldots = P(I_{3n} = 1) = \frac{1}{3}
$$

By the linearity of expectation, we have
$$
\mathbb{E}[X] = \sum_{i=1}^{3n} \mathbb{E}[I_i] = 3n \frac{1}{3} = n
$$

(b)

$$
\begin{aligned}
P(A_1, A_2)
&= P(I_1 = 1, I_2 = 1) \\
&= P(I_2 = 1 \mid I_1 = 1) P(I_1 = 1)
\end{aligned}
$$

Given that student 1 found the matching size, and since student 1 and 2 need the same size, the student 2 faces $3n-1$ shirts, among these shirts there are $n-1$ matches, so
$$
P(I_2 = 1 \mid I_1 = 1) = \frac{n-1}{3n-1}
$$

So
$$
P(A_1, A_2) = \frac{n-1}{3n-1} \cdot \frac{1}{3} = \frac{n-1}{9n-3}
$$

$$
\begin{aligned}
P(A_1, A_{n+1})
&= P(I_1 = 1, I_{n+1} = 1) \\
&= P(I_{n+1} = 1 \mid I_1 = 1) P(I_1 = 1)
\end{aligned}
$$

This time, student 1 and $n+1$ need different sizes, the student n+1 faces $3n-1$ shirts, among these shirts $n$ matches, so
$$
P(I_{n+1} = 1 \mid I_1 = 1) = \frac{n}{3n-1}
$$

So
$$
P(A_1, A_{n+1}) = \frac{n}{3n-1} \cdot \frac{1}{3} = \frac{n}{9n-3}
$$

(c)

$$
\begin{aligned}
\operatorname{Var}(X)
&= \operatorname{Var}(\sum_{i=1}^{3n} I_i) \\
&= \sum_{i=1}^{3n} \operatorname{Var}(I_i) + 2 \sum_{i \lt j} \operatorname{Cov}(I_i, I_j)
\end{aligned}
$$

By symmetry, $I_i$ has the same variance.
$$
\operatorname{Var}(I_1) = \mathbb{E}[I_1^2] - (\mathbb{E}[I_1])^2 = \frac{1}{3} - \frac{1}{9} = \frac{2}{9}
$$

For the $\operatorname{Cov}(I_i, I_j)$, we have
$$
\begin{aligned}
\operatorname{Cov}(I_i, I_j)
&= \mathbb{E}[I_i I_j] - \mathbb{E}[I_i] \mathbb{E}[I_j] \\
&= P(A_i, A_j) - \mathbb{E}[I_i] \mathbb{E}[I_j]
\end{aligned}
$$

Based on the result of part (b), we know that $\operatorname{Cov}(I_i, I_j)$ varies based on the $i, j$.
For all the possible pair $(i,j)$, there are
$$
3 \binom{n}{2}
$$
pairs belongs to the same size. So there are
$$
\binom{3n}{2} - 3 \binom{n}{2} = 3n^2
$$
pairs belongs to the different size. Therefore,

$$
\begin{aligned}
\sum_{i \lt j} \operatorname{Cov}(I_i, I_j)
&= 3 \binom{n}{2} \frac{n-1}{9n-3} + 3n^2 \frac{n}{9n-3} - \binom{3n}{2} \frac{1}{3} \frac{1}{3} \\
&= \frac{n (n-1)^2}{2 (3n-1)} + \frac{3n^3}{3(3n-1)} - \frac{n(3n-1)}{6} \\
&= \frac{3n(n-1)^2 + 6n^3-n(3n-1)^2}{6(3n-1)} \\
&= \frac{2n}{6(3n-1)} \\
&= \frac{n}{3(3n-1)} \\
\end{aligned}
$$

Therefore,
$$
\begin{aligned}
\operatorname{Var}(X)
&= 3n \frac{2}{9} + 2\frac{n}{3(3n-1)} \\
&= \frac{2n^2}{3n-1}
\end{aligned}
$$

### Q53

A drunken man wanders around randomly in a large space. At each step, he moves
one unit of distance North, South, East, or West, with equal probabilities. Choose
coordinates such that his initial position is $(0,0)$ and if he is at $(x,y)$ at some time, then
one step later he is at $(x,y+ 1)$,$(x,y−1)$,$(x+ 1,y)$, or $(x−1,y)$. Let $(X_n,Y_n)$ and $R_n$
be his position and distance from the origin after n steps, respectively.

General hint: Note that $X_n$ is a sum of r.v.s with possible values $−1,0,1$, and likewise
for $Y_n$, but be careful throughout the problem about independence.

(a) Determine whether or not $X_n$ is independent of $Y_n$.

(b) Find $\operatorname{Cov}(X_n,Y_n)$.

(c) Find $\mathbb{E}[R_n^2]$.

Answer:

(a) $X_n$ and $Y_n$ are dependent. Generally, if the man move further in the $x$ axis he moves less further in $y$ axis. If $X_{10} = 10$, we must have $Y_{10} = 0$.

(b)

$$
\mathbb{E}[X_n] = \sum^n (0 \frac{2}{4} + 1 \frac{1}{4} -1 \frac{1}{4}) = 0,
$$

Similarly, we have $\mathbb{E}[Y_n] = 0$

Let $U_i, D_i, L_i, R_i$ be the indicators that the man moves up, down, left, right at step $i$, respectively. So we have
$$
X_n = \sum_{i=1}^n (R_i - L_i) , \qquad Y_n = \sum_{i=1}^n (U_i - D_i)
$$

So
$$
\begin{aligned}
\mathbb{E}[X_n Y_n]
&= \mathbb{E}[\sum_{i=1}^n (R_i - L_i) \cdot \sum_{i=1}^n (U_i - D_i)]
\end{aligned}
$$

Expand the production of the sum, we have
$$
\begin{aligned}
\sum_{i=1}^n (R_i - L_i) \cdot \sum_{i=1}^n (U_i - D_i)
&= \sum_{i=1}^n \sum_{j=1}^n R_i U_j + \sum_{i=1}^n \sum_{j=1}^n L_i D_j - \sum_{i=1}^n \sum_{j=1}^n R_i D_j - \sum_{i=1}^n \sum_{j=1}^n L_i U_j
\end{aligned}
$$

So
$$
\begin{aligned}
\mathbb{E}[X_n Y_n]
&= \sum_{i=1}^n \sum_{j=1}^n \mathbb{E}[R_i U_j] + \sum_{i=1}^n \sum_{j=1}^n \mathbb{E}[L_i D_j] - \sum_{i=1}^n \sum_{j=1}^n \mathbb{E}[R_i D_j] - \sum_{i=1}^n \sum_{j=1}^n \mathbb{E}[L_i U_j]
\end{aligned}
$$

Look at
$$
\mathbb{E}[R_i U_j]
$$
If $i = j$, $\mathbb{E}[R_i U_j] = 0$. If $i \ne j$, $R_i, U_j$ are independent, we have $\mathbb{E}[R_i U_j] = \mathbb{E}[R_i] \mathbb{E}[U_j] = 1/16$.

So we have
$$
\begin{aligned}
\mathbb{E}[X_n Y_n]
&= (n^2-n) \frac{1}{16} + (n^2-n) \frac{1}{16}  - (n^2-n) \frac{1}{16}  - (n^2-n) \frac{1}{16} \\
& = 0
\end{aligned}
$$

Therefore,
$$
\begin{aligned}
\operatorname{Cov}(X_n, Y_n)
&= \mathbb{E}[X_n Y_n] - \mathbb{E}[X_n] \mathbb{E}[Y_n] \\
&= 0-0 \\
&= 0
\end{aligned}
$$

(c)

$$
\begin{aligned}
\mathbb{E}[R_n^2]
&= \mathbb{E}[X_n^2 + Y_n^2] \\
&= \mathbb{E}[X_n^2] + \mathbb{E}[Y_n^2] \\
&= (\operatorname{Var}(X_n) + (\mathbb{E}[X_n])^2) + (\operatorname{Var}(Y_n) + (\mathbb{E}[Y_n])^2) \\
&= \operatorname{Var}(X_n) + \operatorname{Var}(Y_n) \\
&= 2 \operatorname{Var}(X_n) \\
&= 2 \operatorname{Var}(\sum_{i=1}^n (R_i - L_i)) \\
&= 2 (\sum_{i=1}^n \operatorname{Var}(R_i) + \sum_{i=1}^n \operatorname{Var}(L_i) - 2 \sum_{i=1}^n \sum_{j=1}^n \operatorname{Cov}(R_i, L_i)) \\
\end{aligned}
$$

If $i \ne j$, we have $\operatorname{Cov}(R_i, L_i) = 0$, when $i=j$, we have
$$
\operatorname{Cov}(R_i, L_i) = \mathbb{E}[R_i L_i] - \mathbb{E}[R_i]\mathbb{E}[L_i] = - \frac{1}{16}
$$

Therefore
$$
\sum_{i=1}^n \sum_{j=1}^n \operatorname{Cov}(R_i, L_i) = -\frac{n}{16}
$$

And
$$
\sum_{i=1}^n \operatorname{Var}(R_i) = \sum_{i=1}^n \operatorname{Var}(L_i) = \sum_{i=1}^n (\mathbb{E}[R^2] - (\mathbb{E}[R])^2) = \frac{3n}{16}
$$

Therefore,
$$
\begin{aligned}
\mathbb{E}[R_n^2]
&= 2(\frac{3n}{16} + \frac{3n}{16} + \frac{2n}{16}) \\
&= n
\end{aligned}
$$

### Q54

A scientist makes two measurements, considered to be independent standard Normal r.v.s. Find the correlation between the larger and smaller of the values.

Hint: Note that $\max(x,y) + \min(x,y) = x+y$ and $\max(x,y)−\min(x,y) = |x−y|$.

Answer:

Let $X, Y$ be the two independent standard Normal r.v., $M=\max(X, Y), L=\min(X, Y)$.

We have
$$
ML=\frac{(M+L)^2 - (M-L)^2}{4} = \frac{(X+Y)^2 - (X-Y)^2}{4} = XY
$$

Since $X, Y$ are independent, we have
$$
\mathbb{E}[ML] = \mathbb{E}[XY] = \mathbb{E}[X] \mathbb{E}[Y] = 0
$$

By the definition of expectation, we have
$$
\begin{aligned}
\mathbb{E}[M]
&= \iint_{\mathbb R^2} \max(x,y) \varphi(x) \varphi(y) \,dx \,dy \\
&= \int_{-\infty}^{+\infty} \int_x^{+\infty} y \varphi(x) \varphi(y) \,dy \,dx + \int_{-\infty}^{+\infty} \int_y^{+\infty} x \varphi(x) \varphi(y) \,dx \,dy \\
&= 2 \int_{-\infty}^{+\infty} \int_x^{+\infty} y \varphi(x) \varphi(y) \,dy \,dx \\
&= 2 \int_{-\infty}^{+\infty} \varphi(x) \int_x^{+\infty} y \varphi(y) \,dy \,dx \\
\end{aligned}
$$

Note that
$$
\varphi(y) = \frac{1}{\sqrt{2 \pi}} e^{-y^2/2}
$$
and
$$
\varphi'(y) =  -y \frac{1}{\sqrt{2 \pi}} e^{-y^2/2} = -y \varphi(y)
$$

Therefore,
$$
y \varphi(y) = - \varphi'(y)
$$

So
$$
\begin{aligned}
\int_x^{+\infty} y \varphi(y) \,dy 
&= - \int_x^{+\infty} \varphi'(y) \,dy \\
&= - \varphi(y)\Big|_x^{+\infty} \\
&= -(0-\varphi(x)) \\
&= \varphi(x)
\end{aligned}
$$

Substitute it to the $\mathbb{E}[M]$, we have
$$
\begin{aligned}
\mathbb{E}[M]
&= 2 \int_{-\infty}^{+\infty} \varphi(x) \varphi(x) \,dx \\
&= \frac{1}{\pi} \int_{-\infty}^{+\infty} e^{-x^2} \,dx \\
&= \frac{1}{\pi} \int_{-\infty}^{+\infty} e^{-(\sqrt{2}x)^2/2} \,dx \\
\end{aligned}
$$

Let $u=\sqrt{2}x$, we have $du = \sqrt{2} dx$, $dx = \frac{1}{\sqrt{2}}du$, so
$$
\begin{aligned}
\mathbb{E}[M]
&= \frac{1}{\pi} \int_{-\infty}^{+\infty} e^{-(\sqrt{2}x)^2/2} \,dx \\
&= \frac{1}{\pi \sqrt{2}} \int_{-\infty}^{+\infty} e^{-u^2/2} \,du \\
&= \frac{1}{\pi \sqrt{2}} \sqrt{2 \pi} \int_{-\infty}^{+\infty} \frac{1}{\sqrt{2 \pi}}e^{-u^2/2} \,du \\
&= \frac{1}{\sqrt{\pi}}
\end{aligned}
$$

Since
$$
M+L=X+Y
$$
We have
$$
\mathbb{E}[M] + \mathbb{E}[L] = \mathbb{E}[X] + \mathbb{E}[Y] = 0
$$
so, we have
$$
\mathbb{E}[L] = - \frac{1}{\sqrt{\pi}}
$$

Therefore,
$$
\operatorname{Cov}(M,L) = \mathbb{E}(M,L) -\mathbb{E}[M]\mathbb{E}[L] = \frac{1}{\pi} 
$$

Note that
$$
M^2 + L^2 = (M + L)^2 - 2ML = (X+Y)^2 - 2XY = X^2 + Y^2
$$
Take expectation, we have
$$
\mathbb{E}[M^2] + \mathbb{E}[L^2] = \mathbb{E}[X^2] + \mathbb{E}[Y^2] = 2\mathbb{E}[X^2] = 2(\operatorname{Var}(X) + (\mathbb{E}[X])^2) = 2
$$
and we also have
$$
M \overset{d} = -L.
$$
So we have $\mathbb{E}[M^2] = \mathbb{E}[L^2] = 1$.

So
$$
\operatorname{Var}(M) = \mathbb{E}(M^2) - (\mathbb{E}[M])^2 = 1 - \frac{1}{\pi}
$$
$$
\operatorname{Var}(L) = \mathbb{E}(L^2) - (\mathbb{E}[L])^2 = 1 - \frac{1}{\pi}
$$

Therefore,
$$
\operatorname{Corr}(M,L) = \frac{\operatorname{Cov}(M, L)}{\sqrt{\operatorname{Var}(M) \operatorname{Var}(L)}}
= \frac{\frac{1}{\pi}}{(1 - \frac{1}{\pi})} = \frac{1}{\pi - 1}
$$

### Q55

Let $U \sim \operatorname{Unif}(−1,1)$ and $V = 2|U|−1$.

(a) Find the distribution of $V$ (give the PDF and, if it is a named distribution we have
studied, its name and parameters).

Hint: Find the support of $V$, and then find the CDF of $V$ by reducing $P(V \le v)$ to probability calculations about $U$.

(b) Show that $U$ and $V$ are uncorrelated, but not independent. This is also another
example illustrating the fact that knowing the marginal distributions of two r.v.s does
not determine the joint distribution.

Answer:

The support of $V$ is $(-1, 1)$.

$$
\begin{aligned}
F_V(v)
&= P(2|U| - 1 \lt v) \\
&= P(|U| \lt \frac{v+1}{2}) \\
&= F_U(\frac{v+1}{2}) - F_U(-\frac{v+1}{2}) \\
&= \frac{v+3}{4} - \frac{1-v}{4} \\
&= \frac{v+1}{2}
\end{aligned}
$$
for $-1 \le v \le 1$.

So we have
$$
f_V(v) = \frac{1}{2}
$$
for $-1 \le v \le 1$, otherwise 0.

Therefore, $V \sim \operatorname{Unif}(-1, 1)$.

(b)

Since $U, V$ have the zero mean, we have
$$
\begin{aligned}
\operatorname{Cov}(U, V)
&= \mathbb{E}[UV] \\
&= \mathbb{E}[U(2|U| -1)] \\
&= \frac{1}{2} \int_{-1}^0 (-2 u^2-u) \,du + \frac{1}{2} \int_0^1 (2u^2-u) \,du \\
&= \int_0^1 u^2 \,du - \frac{1}{2}\int_0^1 u \,du - \int_{-1}^0 u^2 \,du - \frac{1}{2}\int_{-1}^0 u \,du \\
&= \frac{1}{3} - \frac{1}{4} - \frac{1}{3} + \frac{1}{4} \\
&= 0
\end{aligned}
$$

For $V \le 0$, we need $-\frac{1}{2} \le U \le \frac{1}{2}$. So we have
$$
P(V \le 0, U  \ge \frac{2}{3}) = 0.
$$
However $P(V \le 0) P(U \ge \frac{2}{3}) \ne 0$, therefore $U, V$ are dependent.

### Q56

Consider the following method for creating a _bivariate Poisson_ (a joint distribution for two r.v.s such that both marginals are Poissons). Let $X = V + W$, $Y= V + Z$ where $V,W,Z$ are i.i.d. $\operatorname{Pois}(\lambda)$ (the idea is to have something borrowed and something new but not something old or something blue).

(a) Find $\operatorname{Cov}(X,Y)$.

(b) Are $X$ and $Y$ independent? Are they conditionally independent given $V$?

(c) Find the joint PMF of $X,Y$ (as a sum).

Answer:

(a)

$$
\begin{aligned}
\operatorname{Cov}(X, Y)
&= \operatorname{Cov}(V+W, V+Z) \\
&= \operatorname{Cov}(V, V) + \operatorname{Cov}(V, Z) + \operatorname{Cov}(W, V) + \operatorname{Cov}(W, Z) \\
&= \operatorname{Var}(V) \\
&= \lambda
\end{aligned}
$$

(b)

$X, Y$ are dependent since the covariance must be 0 for two independent r.v.s with finite variance. Given $V=v$, we have $X=W+v, Y=Z+v$, but adding a constant to two independent r.v. does not create dependency.

Therefore, adding $V$ makes them dependent, but condition on $V$ removes the dependence.

(c)

$$
\begin{aligned}
f_{X,Y}(x, y)
&= P(X=x, Y=y) \\
&= P(V+W=x, V+Z=y) \\
&= \sum_{v=0}^\infty P(V=v) P(W=x-v, Z=y-v \mid V=v) \\
&= \sum_{v=0}^\infty P(V=v) P(W=x-v) P(Z=y-v) \\
&= \sum_{v=0}^{\min(x,y)} P(V=v) P(W=x-v) P(Z=y-v) \\
&= \sum_{v=0}^{\min(x,y)} e^{-3\lambda}\frac{\lambda^{x+y-v}}{v!(x-v)!(y-v)!}
\end{aligned}
$$

