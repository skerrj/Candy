# B241: numbers step 2: overflow

kind: task
state: done
priority: normal
found: numbers, 2026-11-25
fixed: numbers, 2026-11-25
where: `src/cdy/emit.cdy`, `src/cdy_rt/primitives.py`, `src/cdy/interp_builtins.cdy`
refs: [[B22]]

Step 2 of `doc/hl_rqmt/numbers.md`. Integer overflow a panic ([[B22]]; Question 1): the
checks by the operator's Core type in `emit.cdy` and `primitives.py` (a call, Question 3),
the interpreter's folds by size, generic code's results (Question 2), `string.to-int`'s
range; [[expr.arithmetic]] and [[syntax.numbers]]; the cost measured.

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
- 2026-11-25, Claude: built (the HLD's step 2, "Done").
- 2026-11-26, the owner: ticked in review.
