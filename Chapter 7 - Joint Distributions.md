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