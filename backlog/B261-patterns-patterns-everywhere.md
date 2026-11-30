# B261: patterns step 4: patterns everywhere

kind: task
state: done
priority: normal
found: patterns, 2026-11-28
fixed: patterns, 2026-11-29
where: `src/cdy/core.cdy`, `src/cdy/*.cdy` (the rewrite)
refs: [[B17]], [[expr.let]], [[expr.functions]]

Step 4 of `doc/hl_rqmt/patterns.md`. `let` and parameters take irrefutable patterns, a
refutable one an error (Question 5); `((a b) init)` an error, `((Tup a b) init)` the way
(Question 4), the translator's 241 rewritten, in two bootstrap steps.

## Notes

- 2026-11-28, Claude: filed on the HLD's acceptance (the owner, 2026-11-28).
- 2026-11-29, Claude: 4a built: `let` and parameters take irrefutable patterns, the old
  `((a b) init)` kept for the translator until 4b rewrites it.
- 2026-11-29, Claude: 4b built: the 244 old bindings rewritten, `((a b) init)` an error
  (the HLD's step 4, "Done").
- 2026-11-30, the owner: ticked in review.
