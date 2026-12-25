# Three primes in arithmetic progression · How fast does their weighted number grow?

[![Lean check](https://github.com/muhuuh/prime-progressions-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/muhuuh/prime-progressions-lean/actions/workflows/lean.yml)

Three primes with equal gaps, such as 3, 5, 7, form an arithmetic progression. The product of these three is 105. Collect all such triples whose product is at most X, and give each triple p, q, r the weight ln p · ln q · ln r, because primes get rarer as they grow. **How fast does the total weight grow with X?**

Up to X = 1000 there are only five triples with different primes: (3, 5, 7), (3, 7, 11), (3, 11, 19), (3, 13, 23) and (5, 11, 17). Up to X = 10¹⁴ the total is already about 5.96 billion. Divided by X<sup>2/3</sup>, the total is 1.136 at X = 1000, 2.351 at a million, 2.714 at 10¹⁰ and 2.764 at 10¹⁴. In August 2023, Stanley Yao Xiao asked on MathOverflow for the exact law behind these numbers.

**The total divided by X<sup>2/3</sup> tends to 2.7770012622…, and this number has an exact formula. The proof is checked by the proof assistant Lean.**

$$
\frac{4\,C_2\,\Gamma(1/3)^2}{2^{7/3}\,\Gamma(2/3)}=2.7770012622\ldots
$$

Here $C_2=0.6601618\ldots$ is the twin prime constant and $\Gamma$ is Euler's gamma function.

**New in this work** ([what "new" means](HISTORY.md#what-can-be-credited-to-this-work))

**This is the first complete proof that we know of. It has been public since 7 December 2026.**

- **The exact law.** The limit is proved, with the exact constant, for all progressions with a bounded product.
- **The two long arms.** The triples also include very lopsided ones, with a tiny first prime and two huge ones. The proof shows that they cannot disturb the law.
- **The complete argument in Lean.** It turns the classical circle method into an estimate for all boxes of first and third numbers at once, with explicit error terms.

The original was published on Left to Solve, and this repository contains an identical copy: [the problem and its solution](https://lefttosolve.com/p/mo-452479) · [our pull request of 7 December](https://github.com/lefttosolve2/open-math-agents/pull/218862) · [the original file](https://github.com/lefttosolve2/open-math-agents/blob/0307313516f13f6dd2007497272f72b2b9ac98ea/proofs/mo-452479.lean)

[Illustrated guide](ONE_PAGER.md) · [Full mathematical proof](PROOF.md) · [Verify in Lean](VERIFY.md) · [History and credit](HISTORY.md) · [DOI 10.5281/zenodo.25603674](https://doi.org/10.5281/zenodo.25603674)

[![Animation. Left: each dot is a progression of three prime powers with product at most X, placed by its first and third number. The dots fill a region with two long arms. Right: the weighted count divided by X to the power two thirds rises towards the limit 2.7770 while X grows.](figures/progressions.gif)](figures/progressions.gif)

[Still image](figures/progressions.png) · [Recreate the pictures](figures/draw.py) · [Compute the numbers](figures/count.py)

**Status.** Lean checked the whole proof before it was published on 7 December, and again in this project on 25 December. No mathematician has reviewed the pages yet. [What Lean checked](#what-lean-checked) · [What remains open](#what-remains-open)

| Where to start | On this page | Details |
|---|---|---|
| A first encounter | [The numbers](#the-numbers) | [Illustrated guide](ONE_PAGER.md) |
| The mathematics | [The theorem](#the-theorem) · [Why it is hard](#why-it-is-hard) · [How the proof works](#how-the-proof-works) | [Full proof](PROOF.md) |
| Verification | [What Lean checked](#what-lean-checked) · [Map of the files](#map-of-the-files) | [Check it yourself](VERIFY.md) |
| Context | [What remains open](#what-remains-open) · [Earlier work and credit](#earlier-work-and-credit) | [History](HISTORY.md) |

## The numbers

| X | Total weight | Divided by X<sup>2/3</sup> | Share of the limit |
|---|---:|---:|---:|
| 1,000 | 113.6 | 1.1358 | 40.9 % |
| 10,000 | 774.7 | 1.6690 | 60.1 % |
| 1 million | 23,507 | 2.3507 | 84.7 % |
| 10⁸ | 568,376 | 2.6382 | 95.0 % |
| 10¹⁰ | 12,596,341 | 2.7138 | 97.7 % |
| 10¹² | 274,648,351 | 2.7465 | 98.9 % |
| 10¹⁴ | 5,955,459,417 | 2.7643 | 99.5 % |

The totals are exact sums, rounded for the table. They illustrate the theorem and are not part of the proof.

**What is counted.** The total follows the usual convention for primes. Each triple counts upwards and downwards, as 3, 5, 7 and as 7, 5, 3. Constant triples such as 3, 3, 3 count once. Prime powers such as 9 = 3² count with the weight ln 3, and the gap must be even, which is automatic for three different primes. For X = 105 the total is

(ln 2)³ + (ln 3)³ + (ln 2)³ + 2 · ln 3 · ln 5 · ln 7 = 8.873…

from 2, 2, 2 and 3, 3, 3 and 4, 4, 4 and from 3, 5, 7 in both directions. [Step by step](ONE_PAGER.md)

## The theorem

Let $\Lambda(n)=\ln p$ if $n$ is a power of a prime $p$, and $\Lambda(n)=0$ for all other whole numbers, also for zero and the negative ones. Let

$$
S(X)=\sum \Lambda(x-2y)\,\Lambda(x)\,\Lambda(x+2y),
$$

where the sum runs over all whole numbers $x,y$ with $|(x-2y)\thinspace x\thinspace (x+2y)|\le X$.

**Then $S(X)/X^{2/3}$ tends to the constant above as $X\to\infty$.** In Lean:

```lean
theorem main :
    Tendsto (fun X : ℕ => weightedSum X / (X : ℝ) ^ (2 / 3 : ℝ)) atTop
      (𝓝 (4 * twinPrimeConstant * Real.Gamma (1 / 3) ^ 2 /
        (2 ^ (7 / 3 : ℝ) * Real.Gamma (2 / 3))))
```

[Statement with all definitions](lean/OMAStatements/S_mo_452479.lean#L43) · [Theorem that proves it](lean/PrimeProgressions.lean#L10267)

## Why it is hard

**Primes are irregular.** Nobody can predict where the next prime is. The proof has to show that over all triples together the irregularities cancel.

**The region has infinite arms.** A product of at most X allows a tiny first number and two huge ones, such as 3, 100003, 200003. After scaling, the region of all allowed triples has two arms that never end. The usual theorems on primes in progressions are about bounded regions without such arms, and in the arms the error terms grow. The proof needs estimates that hold for all boxes at once, however long and thin they are.

**The constant must be exact.** The answer combines a product over all primes with the area of a region of infinite length, and both have to be computed exactly.

## How the proof works

**1. Boxes.** First count the triples whose first and third numbers lie in two given intervals. The circle method writes this count as an integral over a circle. Near fractions with small denominators, a theorem of Siegel and Walfisz gives the main term. Everywhere else, Vaughan's method shows that the contributions nearly cancel. The result is one estimate for all boxes of a given size. [Step 1](PROOF.md#1-triples-in-a-box)

**2. The factor C₂.** The main terms add up to a sum over all denominators. It turns into the product that defines the twin prime constant. So a box contributes C₂ times its area. [Step 2](PROOF.md#2-the-twin-prime-constant)

**3. A staircase.** The middle part of the region is covered by thin boxes from inside and from outside. With more boxes the two staircases close in on the exact area. [Step 3](PROOF.md#3-the-staircase)

**4. The two arms.** The very tip of each arm is small for a trivial reason. The rest is cut into boxes whose width doubles each time, and step 1 bounds each of them. Together the arms contribute as little as we like. [Step 4](PROOF.md#4-the-two-arms)

**5. The area.** The region has the area Γ(1/3)² / (2<sup>1/3</sup> · Γ(2/3)) = 4.2065…, which follows from Euler's beta integral. Multiplied by C₂ this is the constant of the theorem. [Step 5](PROOF.md#5-the-area)

## What Lean checked

| Result | Lean theorem | Public since |
|---|---|---|
| **The exact law** for S(X) | [`final`](lean/PrimeProgressions.lean#L10267) | 7 December 2026 |
| Estimate for all boxes at once (step 1) | [`eventually_box_scale`](lean/PrimeProgressions.lean#L7996) | 7 December 2026 |
| Limit for a single box (step 2) | [`tendsto_box`](lean/PrimeProgressions.lean#L8517) | 7 December 2026 |
| The arms are negligible (step 4) | [`cusp_small`](lean/PrimeProgressions.lean#L9977) | 7 December 2026 |
| The exact area (step 5) | [`integral_areaF`](lean/PrimeProgressions.lean#L8790) | 7 December 2026 |

Left to Solve accepts a proof only if it uses nothing but Lean's three standard axioms, `propext`, `Classical.choice` and `Quot.sound`. The check here tests the same. The statement was written by @saphitv [before the proof existed](https://github.com/lefttosolve2/open-math-agents/pull/120182).

**Not checked by Lean:** the totals for single values of X, the decimal digits 2.7770012622…, and the explanations on these pages. Lean proves the law with the exact formula for the constant.

GitHub repeats the check whenever the Lean files change. The badge at the top shows the latest result. [Run it yourself](VERIFY.md) · [Recorded run on a laptop](verification/lean.txt)

## What remains open

- **The speed.** The theorem says that the ratio reaches the constant in the limit. It gives no explicit error for a given X.
- **Counting without weights.** The plain number of triples up to X should follow by a standard argument. It is not part of the Lean proof.

If you find an error or an earlier proof, please open an issue.

## Map of the files

| File | Content |
|---|---|
| [ONE_PAGER.md](ONE_PAGER.md) | Illustrated guide for a general audience |
| [PROOF.md](PROOF.md) | The full argument, with links to the Lean theorems |
| [`lean/OMAStatements/S_mo_452479.lean`](lean/OMAStatements/S_mo_452479.lean) | The statement, with all definitions |
| [`lean/PrimeProgressions.lean`](lean/PrimeProgressions.lean) | The proof, an [identical copy of the original](VERIFY.md#compare-with-the-original). [Which part comes from whom](PROOF.md#map-of-the-lean-file) |
| [VERIFY.md](VERIFY.md) · [verify.py](verify.py) · [verification/](verification/lean.txt) | How to check everything, and the recorded run |
| [HISTORY.md](HISTORY.md) | Dates, credit and how the proof was found |

## Earlier work and credit

- Stanley Yao Xiao asked the question on [MathOverflow](https://mathoverflow.net/questions/452479) in 2023. Terence Tao outlined the classical method in a comment there. This is the full proof. For the arms it uses a different argument than the one he suggested.
- @saphitv derived the constant with a density heuristic and wrote the [formal statement](https://github.com/lefttosolve2/open-math-agents/pull/120182).
- The proof builds on two toolkits, copied with their proofs: the circle method for primes by @avivorly, and the Siegel–Walfisz theorem from [OpenAI's math repository](https://github.com/openai/math). About 3,700 of the 10,300 lines are our own.
- The methods go back to Hardy, Littlewood, Vinogradov, van der Corput, Siegel, Walfisz and Vaughan.
- [@muhuuh](https://github.com/muhuuh) chose the problem and directed the work. Claude agents wrote the Lean proofs and these pages. [Left to Solve](https://lefttosolve.com/p/mo-452479) accepted the proof on 7 December 2026. [Contributors](HISTORY.md#contributors)

[Dates, evidence and limits of the claims](HISTORY.md)

To cite this work, use [DOI 10.5281/zenodo.25603674](https://doi.org/10.5281/zenodo.25603674) or the [citation file](CITATION.cff). The files are available under the [Apache License 2.0](LICENSE). [Origin of each part](NOTICE)

**More proofs:** [Nikolov–Rafailov conjecture](https://github.com/muhuuh/nikolov-rafailov-lean) · [Fejes Tóth's conjecture](https://github.com/muhuuh/fejes-toth-angle-sums) · [Lih–Wang permanent conjecture](https://github.com/muhuuh/lih-wang-permanent) · [Van de Lune–te Riele conjecture](https://github.com/muhuuh/power-sum-ratios-lean) · [Erdős Problem 967](https://github.com/muhuuh/erdos-967-lean) · [Erdős Problem 122](https://github.com/muhuuh/erdos-122-lean) · [All results](https://github.com/muhuuh/open_math_solved)
