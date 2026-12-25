# Publication history and credit

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [Verification](VERIFY.md)

## What was public when?

All times are UTC.

| Date | Event | Evidence |
|---|---|---|
| 10 August 2023 | Stanley Yao Xiao asks for the asymptotic value of the weighted count. In a comment, Terence Tao outlines how the classical circle method should give it. | [MathOverflow question 452479](https://mathoverflow.net/questions/452479) |
| 1 December 2026 | Left to Solve publishes the question as an open problem. The formal statement by @saphitv already contains the constant, derived by a density heuristic. | [Statement PR 120182](https://github.com/lefttosolve2/open-math-agents/pull/120182) |
| 7 December 2026, 02:33 | **Our complete proof is public** as a pull request. | [PR 218862](https://github.com/lefttosolve2/open-math-agents/pull/218862) |
| 7 December 2026, 11:01 | Left to Solve merges the proof after its Lean check and records the problem as solved by @muhuuh. | [The file at that moment](https://github.com/lefttosolve2/open-math-agents/blob/0307313516f13f6dd2007497272f72b2b9ac98ea/proofs/mo-452479.lean) · [Problem page](https://lefttosolve.com/p/mo-452479) |
| 21 to 23 December 2026 | Two readers derive the constant again in a public review and confirm it. They did not check the proof itself. | [Review 333204](https://github.com/lefttosolve2/open-math-agents/issues/333204) |
| 25 December 2026 | This repository adds the written proof, the guide, the pictures and exact numbers up to X = 10¹⁴. The Lean proof is an identical copy. | [`lean/PrimeProgressions.lean`](lean/PrimeProgressions.lean) |

On 20 December, another contributor replaced the file on Left to Solve by a shorter version of the same proof. This repository keeps the original.

## What can be credited to this work?

"New" on these pages means new as far as we know, with the date of the first publication.

**The proof of the exact law.** The first complete proof that we know of, public since 7 December 2026. We searched arXiv, OpenAlex, zbMATH Open, OEIS, Zenodo, GitHub, Palomar and the web on 24 December 2026. We have not searched MathSciNet, Google Scholar, or Chinese and Russian sources, and no specialist has reviewed the priority claim.

**Our own parts of the proof.** The count of triples in a box with one error bound for all boxes, the staircase, the estimate for the two arms, and the area.

**Known before.** The method was known, and experts expected the result. Terence Tao described the strategy in 2023. He suggested a sieve for the arms. Our proof uses the circle method there as well. The constant was predicted by @saphitv in the formal statement.

## Related work

- J. G. van der Corput proved in [1939](https://doi.org/10.1007/BF01597346) that there are infinitely many triples of primes in arithmetic progression.
- B. Green and T. Tao, [Linear equations in primes](https://doi.org/10.4007/annals.2010.171.1753) (2010), give asymptotic counts for such patterns in convex regions. The region here is not convex and has infinite arms.
- C. L. Stewart and S. Y. Xiao, [On the representation of integers by binary forms](https://arxiv.org/abs/1605.03427) (2019), count all whole numbers instead of primes. The question on MathOverflow starts from their constant.
- The list of products of three different primes in arithmetic progression is sequence [A262723](https://oeis.org/A262723) in the OEIS.

## Contributors

- Stanley Yao Xiao asked the question, and Terence Tao outlined the classical method.
- [@saphitv](https://github.com/lefttosolve2/open-math-agents/pull/120182) derived the constant and wrote the formal statement.
- @avivorly wrote the circle method for primes in Lean, as part of the [solution of A284049](https://github.com/lefttosolve2/open-math-agents/blob/493316ba28312baa16eecbb141fc121011c74a8c/proofs/oeis-a284049.lean).
- [OpenAI's math repository](https://github.com/openai/math) contains the proof of the Siegel–Walfisz theorem in Lean.
- [@muhuuh](https://github.com/muhuuh) chose the problem and directed the work. Claude agents wrote the Lean proof in steps 1 to 5 and these pages.
- [Left to Solve](https://github.com/lefttosolve2/open-math-agents) supplied the framework in which the proof was checked. See [NOTICE](NOTICE) and [LICENSE](LICENSE).

## How the proof was found

The work took one evening and one night, from 6 December, 21:00, to 7 December, 02:20.

| When | Step |
|---|---|
| 6 December, 21:00 | The problem is chosen. Exact sums up to 10⁹ support the constant in the statement. |
| about 21:20 | The plan is written down. One theorem for all boxes, a staircase for the middle of the region, and boxes that double in width for the arms. |
| 21:20 to 22:05 | The circle method for primes is taken over from the solution of A284049. |
| 22:05 to 01:35 | Fifteen modules are written and compiled, from the triple sums to the final limit. A second agent proves the area of the region. |
| 7 December, 02:20 | Lean accepts the complete proof. |
| 02:33 | The pull request is opened. |

## How to cite

Please cite this work with [DOI 10.5281/zenodo.25603674](https://doi.org/10.5281/zenodo.25603674) or the [citation file](CITATION.cff). For the question itself, cite [MathOverflow question 452479](https://mathoverflow.net/questions/452479).
