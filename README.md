# Bilinear-Pareto

Multiply two **3×3 matrices** with a **bilinear algorithm** of your own, and prove
how cheap it is on two axes at once: `mults` (the number of products — the rank)
and `adds` (additions and subtractions). The schoolbook anchor is **(27, 18)**;
Strassen-style and Laderman-style algorithms spend fewer multiplications for more
additions, and the best known rank is 23 (Laderman, 1976) against a lower bound of
19. Coefficients are restricted to {−1, 0, +1}, so the counts are honest. See
`rules.md` for the exact model, the Pareto rule, and what counts.

This track is one instance of a general multi-axis, LLM-verified Pareto template: a
mechanical checker certifies correctness and reads both axis values; the reviewer
model gates validity and the declared counts.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read `docs/solving.md` and `skills/llm-verifier-solver/SKILL.md` in the
verifier source used for this install. A wheel also ships both under
`share/llm-verifier` in its Python environment. Locate that directory with
the same Python used to install the CLI:

```sh
python -c "import sysconfig; print(sysconfig.get_path('data') + '/share/llm-verifier')"
```

No hosted verifier revision is pinned yet. Before publishing, the author
must run `llm-verifier github` with the selected full commit to refresh
these pointers. If the matching guide is unavailable, ask the author
for it; do not substitute a guide from a moving branch.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
