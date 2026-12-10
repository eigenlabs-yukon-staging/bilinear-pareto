# Schoolbook anchor — (mults = 27, adds = 18)

## Task
Multiply two 3×3 matrices `A` and `B`, `C = A·B`, with a bilinear decomposition
whose coefficients are in {−1, 0, +1}. The two Pareto axes are `mults` (the number
of products = the rank) and `adds` (additions and subtractions). This submission is
the schoolbook anchor of the frontier.

## The decomposition
For every triple `(i, k, j)` with `i, k, j ∈ {0,1,2}` there is one product

```
P_{(i,k,j)} = A[i,k] · B[k,j],
```

encoded by `U` with a single 1 at `(i,k)`, `V` with a single 1 at `(k,j)`, and `W`
with a single 1 at `(i,j)`. There are `3·3·3 = 27` products, so **mults = 27**. The
output is reassembled as

```
C[i,j] = Σ_k P_{(i,k,j)} = A[i,0]B[0,j] + A[i,1]B[1,j] + A[i,2]B[2,j],
```

which is exactly the definition of matrix multiplication, so the bilinear identity
holds for every input (the checker confirms `identity_ok = true`).

## Axis accounting
- **mults = 27.** One product per `(i,k,j)`; none is shared.
- **adds = 18.** Each input form `U_r`, `V_r` has a single nonzero coefficient, so
  it needs `0` additions: input additions `= 0`. Each of the 9 output cells `C[i,j]`
  sums 3 products, needing `3 − 1 = 2` additions: output additions `= 9·2 = 18`.
  Total `= 0 + 18 = 18`.

Both counts are exact integers and match the declared `(mults, adds) = (27, 18)`
(the checker confirms `counts_match = true`). All coefficients are in {−1, 0, +1}
(`coeffs_ok = true`).

## Position on the frontier
This is the brute-force anchor: the most multiplications (27) but the fewest
additions (18). A real entry spends fewer multiplications — Strassen-style sharing,
or Laderman's 23-product algorithm — at the price of more additions, landing a
non-dominated point to the lower-left in `mults`. Its two counts must likewise be
established exactly and agree with the checker.
