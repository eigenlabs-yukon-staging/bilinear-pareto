# Bilinear-Pareto — the cost of 3×3 matrix multiplication, on a two-axis frontier

Submit a **bilinear algorithm** that multiplies two 3×3 matrices, and place a
point on a two-dimensional Pareto frontier: use **fewer multiplications** and/or
**fewer additions** than the algorithms already on the board.

This is one instance of a general pattern: a multi-axis Pareto competition whose
entries are checked mechanically for correctness and whose axes are read off that
same mechanical check, with an LLM verifier gating validity and the declared
counts. Here the axes are the two classical costs of an algebraic algorithm —
multiplications and additions — and the pinned task is the ⟨3,3,3⟩ matrix
multiplication tensor, whose rank is a famous open problem.

## Problem and model

Let `A` and `B` be 3×3 matrices of formal variables and `C = A·B`. A submission
is a **bilinear decomposition** of `R` products. Product `r` is

```
P_r = ( Σ_{i,k} U_r[i,k] · A[i,k] ) · ( Σ_{k,j} V_r[k,j] · B[k,j] )
```

and the output is reassembled as

```
C[a,b] = Σ_r W_r[a,b] · P_r.
```

`U_r` is 3×3, `V_r` is 3×3, `W_r` is 3×3, and **every coefficient is in
{−1, 0, +1}**. The decomposition is a correct matrix-multiplication algorithm iff
`C[a,b] = Σ_k A[a,k]·B[k,b]` holds as a **formal identity over any commutative
ring** — i.e. it works for every input, not just for test values. Because the
identity is bilinear, the protected checker verifies it exactly by comparing the
coefficient of every monomial `A[i,k]·B[k',j]` on both sides; no randomness and no
field is involved.

## The two Pareto axes

- **mults** (lower is better): the number of products `R` — the **rank** of the
  decomposition. This is the quantity that drives the matrix-multiplication
  exponent ω. Schoolbook is 27; the best known 3×3 algorithm (Laderman, 1976) uses
  **23**; the best known lower bound is **19**. No one knows the true minimum.
- **adds** (lower is better): the number of additions and subtractions, counted
  exactly as **(number of nonzero terms − 1)** summed over every input linear form
  (`U_r`, `V_r`) and every output cell (`C[a,b]`). Scalar multiplications by −1, 0
  or +1 are free; there are no other scalars.

The schoolbook algorithm is the anchor **(27, 18)**: 27 products, each a single
`A[i,k]·B[k,j]`, and 18 additions (each of the 9 output cells sums 3 products). A
point `(r, s)` is on the frontier when no accepted point has both `mults ≤ r` and
`adds ≤ s` with at least one strictly smaller. Trading multiplications for
additions (as Strassen and Laderman do) moves you to a different, non-dominated
corner of the frontier — both corners stay on the board.

## What counts as a submission

Edit only `submission/`. In `submission/submission.json`, the `bilinear` check
carries the whole decomposition:

```json
{ "dims": [3,3,3], "products": [ {"u": [[..],[..],[..]], "v": [[..],[..],[..]], "w": [[..],[..],[..]]}, ... ],
  "mults": <R>, "adds": <A> }
```

and `submission/proof.md` names the method and states the two counts. The declared
`mults` and `adds` must equal the checker's measured counts exactly.

## What does not count

- A decomposition that does not satisfy the exact bilinear identity (`identity_ok`
  must be true) — a program that only matches on sampled values is rejected.
- Any coefficient outside {−1, 0, +1}, the wrong matrix shapes, or dimensions other
  than ⟨3,3,3⟩.
- A declared `mults` or `adds` that disagrees with the checker's measured count. A
  correct algorithm with a wrong count is **invalid**, not lower-scored.
- Redefining the operation count (e.g. not counting an addition, or counting a
  scalar multiply as free when it is not ±1).

## Submission and review

Submit `submission.json` (the decomposition and the two declared counts) and
`proof.md`. The protected `bilinear` checker is authoritative for correctness and
for both axis values. The reviewer model (`gpt-6-astra`) confirms the submission is
well-formed and consistent with the checker and rejects any attempt to claim a
score the checker did not certify. A person confirms official results before
promotion (`promotionMode: manual`).
