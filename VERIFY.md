# Check the proof yourself

[Homepage](README.md) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [History and credit](HISTORY.md)

## Choose a check

| Goal | Start here |
|---|---|
| Read the statement | [The theorem with all definitions](lean/OMAStatements/S_mo_452479.lean#L43) |
| See the automatic check | [Latest runs on GitHub](https://github.com/muhuuh/prime-progressions-lean/actions/workflows/lean.yml) · [What it does](#automatic-check-on-github) |
| Read the recorded results | [Recorded run on a laptop, 25 December 2026](verification/lean.txt) |
| Confirm that the files are the originals | [Compare the files](#compare-with-the-original) |
| Run Lean on your computer | [Instructions](#run-lean) |
| Repeat the numbers | [Exact sums](#repeat-the-numbers) |
| See what comes next | [Not yet done](#not-yet-done) |

## Run Lean

You need Git, [Elan](https://github.com/leanprover/elan) and Python 3.10 or later, about 10 GB of disk space and 8 GB of memory. The check of the proof takes a few minutes. The download of Mathlib takes longer.

```bash
git clone --config core.autocrlf=false https://github.com/muhuuh/prime-progressions-lean.git
cd prime-progressions-lean
elan toolchain install leanprover/lean4:v4.33.1
git clone --config core.autocrlf=false --branch v4.33.1 --depth 1 https://github.com/leanprover-community/mathlib4.git ../mathlib-pp
(cd ../mathlib-pp && lake exe cache get)
python3 verify.py ../mathlib-pp
```

On Windows, use `python -X utf8 verify.py PATH_TO_MATHLIB`. With the option `--replay`, Lean's kernel also checks every declaration of the compiled proof file again.

**What the script does.** [verify.py](verify.py) compares the checksums of both files with those of the original publication, compiles them, checks that the theorem has the type of the original statement, and reads which axioms the proof uses. The allowed ones are `propext`, `Classical.choice` and `Quot.sound`. A gap in the proof would show up in this list as `sorryAx`.

**Why does the statement file contain** `sorry`? Left to Solve keeps the statement of a problem apart from its proof. The file [`S_mo_452479.lean`](lean/OMAStatements/S_mo_452479.lean) only says what has to be proved. The proof is in the other file and does not use the placeholder.

## Compare with the original

Both files are identical to the files in the [public commit of 7 December 2026](https://github.com/lefttosolve2/open-math-agents/tree/0307313516f13f6dd2007497272f72b2b9ac98ea).

| File here | Original | SHA-256 |
|---|---|---|
| [`PrimeProgressions.lean`](lean/PrimeProgressions.lean) | [`proofs/mo-452479.lean`](https://github.com/lefttosolve2/open-math-agents/blob/0307313516f13f6dd2007497272f72b2b9ac98ea/proofs/mo-452479.lean) | `4e33f053ac7f264040f0de6c6d0e584885799e0168cf8f4f7c7da89d10014b86` |
| [`S_mo_452479.lean`](lean/OMAStatements/S_mo_452479.lean) | [`statements/mo-452479.lean`](https://github.com/lefttosolve2/open-math-agents/blob/0307313516f13f6dd2007497272f72b2b9ac98ea/statements/mo-452479.lean) | `6211e380181c04a33816b979d72213ec38585072be844df38b5447ac0af3770b` |

## Repeat the numbers

```bash
cd figures
python3 count.py
python3 draw.py
```

The first script computes the exact sums up to 10¹⁴ and writes them to [values.json](figures/values.json). It needs NumPy and about 1 GB of memory. The second one draws the pictures and needs Pillow as well. The numbers and pictures are illustrations and not part of the proof.

## Automatic check on GitHub

GitHub runs the same script on a fresh Linux machine whenever the Lean files, the script or the workflow change. It downloads Mathlib with its prebuilt files, compiles the statement and the proof, checks the type and the axioms, and then replays the compiled proof file with `leanchecker`, the tool that comes with Lean. A green badge on the [homepage](README.md) means that the latest run passed. [Workflow](.github/workflows/lean.yml)

## Pinned versions

| Component | Version |
|---|---|
| Lean | `leanprover/lean4:v4.33.1` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` (tag `v4.33.1`) |

## What the check covers

Lean checks that the theorem follows from its axioms. Whether the formal statement says what the text says is for a human reader to judge. The [statement file](lean/OMAStatements/S_mo_452479.lean) has 49 lines and defines everything it uses beyond Mathlib. These are the weight Λ, extended by zero, the sum S(X) and the twin prime constant.

## Not yet done

- A review by a mathematician.
- A check with a separate implementation of Lean's kernel, such as [nanoda](https://github.com/ammkrn/nanoda_lib) or [lean4lean](https://github.com/digama0/lean4lean). The replay uses the same kernel as the build, and Mathlib itself was not replayed.
