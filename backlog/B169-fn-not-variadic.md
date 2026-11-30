# B169: A `fn` can't be variadic

kind: leak
state: done
priority: low
found: collections, 2026-11-07
fixed: patterns, 2026-11-30
where: `src/cdy/core.cdy`, `src/cdy/check.cdy`
refs: [[B161]]

A rest parameter is marked only in a `sig`'s `Fn` type, `(Rest t)`, with no marker in
the parameters (`doc/hl_rqmt/collections.md`, Question 1, *lasting*). A `fn` has no `sig`, so it can't take a
rest parameter, *for now*.

Fix: a way to write a `fn`'s type (an annotation on a `fn`, or a `the` form), which
then can say `(Rest t)`.

## Notes

- 2026-11-07, the owner: the cost accepted with Question 1's answer.
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `patterns`
  (`python_complete.md`, "The branches").
- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-30, Claude: fixed by `the` (`patterns` step 5, B262): `expr.the`.
- 2026-11-30, the owner: ticked in review.
