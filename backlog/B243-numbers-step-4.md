# B243: numbers step 4: IEEE 754

kind: task
state: done
priority: normal
found: numbers, 2026-11-25
fixed: numbers, 2026-11-26
where: `src/cdy_rt/primitives.py`, `src/cdy/math.cdy`, `src/cdy/interp_builtins.cdy`
refs: [[B158]]

Step 4 of `doc/hl_rqmt/numbers.md`. `/` by zero infinity or not a number; `math.INF` and
`math.NAN`, which `show` writes (Question 4); `=` and the comparisons on not-a-number as
IEEE 754 says ([[B158]]).

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
- 2026-11-26, Claude: built (the HLD's step 4, "Done").
- 2026-11-26, the owner: ticked in review.
