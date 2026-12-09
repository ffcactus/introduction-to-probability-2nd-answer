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
