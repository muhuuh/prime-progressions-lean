# Proof of the asymptotic formula

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Verification](VERIFY.md) · [History and credit](HISTORY.md) · [DOI 10.5281/zenodo.25603674](https://doi.org/10.5281/zenodo.25603674)

**Theorem.** Let $\Lambda(p^k)=\ln p$ for primes $p$ and $k\ge1$, and $\Lambda(n)=0$ for all other integers. Let

$$
S(X)=\sum_{|(x-2y)x(x+2y)|\le X}\Lambda(x-2y)\,\Lambda(x)\,\Lambda(x+2y).
$$

Then

$$
\lim_{X\to\infty}\frac{S(X)}{X^{2/3}}=\frac{4\,C_2\,\Gamma(1/3)^2}{2^{7/3}\,\Gamma(2/3)},\qquad C_2=\prod_{p\gt2}\Bigl(1-\frac1{(p-1)^2}\Bigr).
$$

This page gives the argument in the order in which it runs. Every step links to the Lean theorem that proves it. Two classical results are used as tools and are proved in the Lean file as well: the Siegel–Walfisz theorem and Vaughan's bound for sums over primes.

| Step | What happens |
|---|---|
| [1](#1-triples-in-a-box) | The circle method counts the triples in every box, with one error bound for all boxes |
| [2](#2-the-twin-prime-constant) | The main term of a box is $C_2$ times its area |
| [3](#3-the-staircase) | Boxes from inside and outside give the middle part of the region |
| [4](#4-the-two-arms) | The two infinite arms are negligible |
| [5](#5-the-area) | The area of the region, and the end of the proof |

**Notation.** Write $a=x-2y$ for the first number and $b=x+2y$ for the third. The middle number is $x=(a+b)/2$, and $4$ divides $b-a$. Only positive $a,b$ contribute. The condition on the product becomes $ab(a+b)\le2X$. Put $N=X^{1/3}$, so that $S(X)/X^{2/3}=S(X)/N^2$. [Lean](lean/PrimeProgressions.lean#L7741)

After division by $N$ the pairs $(a,b)$ fill the region

$$
R:\quad \alpha\beta(\alpha+\beta)\le2,\qquad\alpha,\beta\gt0,
$$

that is $0\lt\beta\le F(\alpha)$ with

$$
F(\alpha)=\frac{\sqrt{\alpha^2+8/\alpha}-\alpha}{2}.
$$

It has two infinite arms along the axes, and $F(\alpha)\le2/\alpha^2$. [Lean](lean/PrimeProgressions.lean#L8818)

## 1. Triples in a box

Let $I$ and $J$ be intervals of positive integers up to $T=2\cdot4^{k+1}$. Put $Y=4^{k+1}$ and $H=k+2$, which has the size of $\ln Y$. Count

$$
C(I,J)=\sum_{a\in I,\ b\in J,\ 2\mid a+b}\Lambda(a)\,\Lambda(b)\,\Lambda\Bigl(\frac{a+b}2\Bigr).
$$

**As an integral.** With $e(t)=e^{2\pi it}$,

$$
C(I,J)=\int_0^1\Bigl(\sum_{a\in I}\Lambda(a)e(at)\Bigr)\Bigl(\sum_{b\in J}\Lambda(b)e(bt)\Bigr)\overline{\Bigl(\sum_{c\le T}\Lambda(c)e(2ct)\Bigr)}\,dt,
$$

because the integral picks out the terms with $a+b=2c$. [Lean](lean/PrimeProgressions.lean#L7012)

**Near fractions with small denominators.** Take all fractions $r/q$ with $q\le Q=2H^{20}$ and the points $t$ at distance at most $H^{60}/Y$ from one of them. The theorem of Siegel and Walfisz says that for all $n\le T$

$$
\Bigl|\sum_{c\le n}\Lambda(c)e(cr/q)-\frac{\mu(q)}{\varphi(q)}\,n\Bigr|\le\frac{Y}{H^{180}}
$$

as soon as $k$ is large. So near $r/q$ each of the three sums is a simple factor times the same sum without $\Lambda$. The factor is $\mu(q)/\varphi(q)$ for the first two. For the third the frequency is $2r/q$, and its denominator is $q'=q/\gcd(q,2)$. [Lean](lean/PrimeProgressions.lean#L7183)

Put

$$
\sigma(Q)=\sum_{q\le Q}\varphi(q)\,\frac{\mu(q)^2}{\varphi(q)^2}\,\frac{\mu(q')}{\varphi(q')}.
$$

Let $E(I,J)$ be the number of pairs $a\in I$, $b\in J$ with $a+b$ even. Then these parts of the circle contribute $\sigma(Q)\thinspace E(I,J)$, up to an error of $30000\thinspace Y^2/H^{18}$. [Lean](lean/PrimeProgressions.lean#L7874)

**Everywhere else.** If $t$ is not near any of these fractions, then $2t$ is not near a fraction with a small denominator either. Vaughan's bound gives

$$
\Bigl|\sum_{c\le T}\Lambda(c)e(2ct)\Bigr|\le\frac{900\,Y}{H^3}.
$$

The other two sums are estimated by the Cauchy–Schwarz inequality and Parseval's identity. [Lean](lean/PrimeProgressions.lean#L6874)

**Result.** For all large $k$ and for **all** intervals $I,J$ up to $2Y$ at once,

$$
\bigl|C(I,J)-\sigma(Q)\,E(I,J)\bigr|\le\frac{30000\,Y^2}{H^{18}}+\frac{900\,Y}{H^3}\Bigl(\sum_{a\in I}\Lambda(a)^2\Bigr)^{1/2}\Bigl(\sum_{b\in J}\Lambda(b)^2\Bigr)^{1/2}.\qquad\text{(1)}
$$

[Lean](lean/PrimeProgressions.lean#L7996)

The second error term depends on the box and is smaller for thin boxes. Step 4 relies on this.

### Two conditions that differ

The circle method counts pairs with $a+b$ even. The theorem needs $4\mid b-a$. If $a+b$ is even but $4$ does not divide $b-a$, then one of the three numbers $a$, $b$, $(a+b)/2$ is even. A term is not zero only if this number is a power of 2, and there are very few of those. All such terms together are at most

$$
2T\,(\ln T)^3\,(\log_2T+1),
$$

which is negligible against $Y^2$. [Lean](lean/PrimeProgressions.lean#L8149)

The same thought answers the question of the [illustrated guide](ONE_PAGER.md#a-question-to-take-along). If the first of three different primes with equal gaps were 2, the third would be $2+2d$, an even number larger than 2, and so not a prime.

## 2. The twin prime constant

Let $g(m)=\mu(m)/\varphi(m)^2$ for odd $m$ and $g(m)=0$ for even $m$. An odd $q$ contributes $g(q)$ to $\sigma(Q)$, and $q=2m$ with odd $m$ contributes $g(m)$. All other terms are zero. Hence

$$
\sigma(Q)=\sum_{m\le Q}g(m)+\sum_{m\le Q/2}g(m).
$$

The function $g$ is multiplicative, and the series over all $m$ converges absolutely, because $|g(m)|\le m^{-6/5}$. Euler's product gives

$$
\sum_{m\ge1}g(m)=\prod_{p\gt2}\Bigl(1-\frac1{(p-1)^2}\Bigr)=C_2,\qquad\text{so}\qquad\sigma(Q)\to2C_2 .
$$

Lean: [the split](lean/PrimeProgressions.lean#L7668) · [the product](lean/PrimeProgressions.lean#L7552) · [the limit](lean/PrimeProgressions.lean#L7683)

About half of all pairs $(a,b)$ in a box have an even sum. So for fixed numbers $0\le\alpha_1\le\alpha_2$ and $0\le\beta_1\le\beta_2$ the triples with $\alpha_1N\lt a\le\alpha_2N$ and $\beta_1N\lt b\le\beta_2N$ have the total weight

$$
\bigl(C_2\,(\alpha_2-\alpha_1)(\beta_2-\beta_1)+o(1)\bigr)N^2.\qquad\text{(2)}
$$

[Lean](lean/PrimeProgressions.lean#L8517)

## 3. The staircase

Fix a small $\delta\gt0$. The part of $R$ with $\alpha\gt\delta$ and $\beta\gt\delta$ is bounded, since there $\alpha\le2/\delta$. Cut the range from $\delta$ to $2/\delta$ into $K$ strips of equal width. The function $F$ decreases. So the boxes whose height is the value of $F$ at the right end of the strip lie inside the region, and those with the value at the left end cover it.

By (2) the triples in the middle part have a total weight between $C_2$ times the two staircase areas, up to $o(N^2)$. For $K\to\infty$ both staircases tend to the area of the middle part.

Lean: [inside](lean/PrimeProgressions.lean#L9012) · [outside](lean/PrimeProgressions.lean#L9075) · [both areas](lean/PrimeProgressions.lean#L9175) · [their difference](lean/PrimeProgressions.lean#L9215)

## 4. The two arms

What remains are the triples with $a\le\delta N$ or $b\le\delta N$. By symmetry it is enough to treat $a\le\delta N$. In this step $H$ belongs to the scale $N$, so $H\approx\log_4N+2$.

**The tip.** Let $a\le A_0=N/H^7$. For given $a$ we have $b\le\sqrt{2X/a}$, and each term is at most $\ln(2X)^3$. So the tip contributes at most

$$
\ln(2X)^3\sum_{a\le A_0}\sqrt{\frac{2X}a}\le2\sqrt2\,\ln(2X)^3\sqrt{X A_0}.
$$

This is of the order $H^3\cdot N^2/H^{7/2}=N^2/\sqrt H$. [Lean](lean/PrimeProgressions.lean#L9294)

**The rest of the arm.** Cover $A_0\lt a\le\delta N$ by the boxes

$$
A\lt a\le2A,\qquad b\le B=\sqrt{2X/A},\qquad A=A_0,\,2A_0,\,4A_0,\ldots
$$

and apply (1) to each of them, with $Y$ of the size of $B$. [Lean](lean/PrimeProgressions.lean#L9397) There are three contributions.

- **Main terms.** They are at most a constant times $AB=\sqrt{2XA}$. These numbers form a geometric series, and the sum is at most a constant times $\sqrt{X\thinspace \delta N}=\sqrt\delta\thinspace N^2$.
- **First error term.** It is of the order $B^2/H^{18}$. Because of $A\ge N/H^7$ we have $B^2\le2N^2H^7$, so this is far smaller than $N^2$.
- **Second error term.** The sums of $\Lambda^2$ are at most a constant times $AH$ and $BH$. So this term is of the order

$$
\frac B{H^3}\sqrt{AH\cdot BH}=\frac{B^{3/2}A^{1/2}}{H^2},
$$

which is a constant times $X^{3/4}A^{-1/4}H^{-2}$. It is largest for $A=A_0$, where it is a constant times $N^2H^{7/4-2}=N^2/H^{1/4}$. The sum over all boxes is again a geometric series.

**Result.** For every $\varepsilon\gt0$ and all large $X$ the arm contributes at most

$$
\bigl(\text{constant}\cdot\sqrt\delta+\varepsilon\bigr)N^2.\qquad\text{(3)}
$$

[Lean, with all constants](lean/PrimeProgressions.lean#L9616) · [Lean, the limit](lean/PrimeProgressions.lean#L9977)

**Why this works.** The tip needs $A_0$ smaller than $N/H^6$, and the second error term needs it larger than $N/H^8$. The power 7 lies between the two. The uniform estimate (1) makes it possible to use boxes of very different shapes.

## 5. The area

Substitute

$$
\alpha=(1-u)\Bigl(\frac2{u(1-u)}\Bigr)^{1/3},\qquad F(\alpha)=u\Bigl(\frac2{u(1-u)}\Bigr)^{1/3},\qquad0\lt u\lt1 .
$$

Then

$$
\int_0^\infty F(\alpha)\,d\alpha=\frac{2^{2/3}}3\int_0^1\Bigl(u^{-2/3}(1-u)^{-2/3}+u^{1/3}(1-u)^{-2/3}\Bigr)du .
$$

Both parts are Euler beta integrals. With $\Gamma(4/3)=\frac13\Gamma(1/3)$ and $\Gamma(5/3)=\frac23\Gamma(2/3)$ they add up to $\frac32\thinspace \Gamma(1/3)^2/\Gamma(2/3)$. So the region $R$ has the area

$$
\int_0^\infty F(\alpha)\,d\alpha=\frac{\Gamma(1/3)^2}{2^{1/3}\,\Gamma(2/3)}=4.2065\ldots
$$

[Lean](lean/PrimeProgressions.lean#L8790)

**The end of the proof.** Let $\varepsilon\gt0$. Choose $\delta$ so small that the arms contribute at most $\varepsilon N^2$ by (3), and that the area of the middle part differs from the area of $R$ by at most $\varepsilon$. Then choose $K$ so large that the two staircases differ by at most $\varepsilon$. Finally let $X$ grow. So $S(X)/N^2$ tends to $C_2$ times the area of $R$, and because of $2^{7/3}=4\cdot2^{1/3}$ this is the constant of the theorem.

Lean: [the limit](lean/PrimeProgressions.lean#L10151) · [the theorem](lean/PrimeProgressions.lean#L10267)

## Map of the Lean file

The proof is one file, [`lean/PrimeProgressions.lean`](lean/PrimeProgressions.lean), identical to the file published on 7 December 2026.

| Lines | Name | Content | From |
|---|---|---|---|
| [17](lean/PrimeProgressions.lean#L17) to 3068 | `C1.A284049` | Circle method for primes: the sums near fractions, and Vaughan's bound elsewhere | @avivorly, [solution of A284049](https://github.com/lefttosolve2/open-math-agents/blob/493316ba28312baa16eecbb141fc121011c74a8c/proofs/oeis-a284049.lean) |
| [3071](lean/PrimeProgressions.lean#L3071) to 6575 | `OAI.LargePrimeGaps` | The Siegel–Walfisz theorem | [OpenAI](https://github.com/openai/math), through the same file |
| [6593](lean/PrimeProgressions.lean#L6593) to 10293 | `WCS452479` | Steps 1 to 5 of this page | This work |

About 3,700 of the 10,300 lines are our own. The two toolkits are copied with their complete proofs, so Lean checks them as well. In the file, `Nn X` is $N$, `areaF` is $F$, `gW` is $g$, `singC` is $\sigma$, `triCount` is $C(I,J)$, and `cuspSum` is an arm. [How to check the file](VERIFY.md)
