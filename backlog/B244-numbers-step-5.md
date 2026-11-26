# B244: numbers step 5: panics in Candy's words

kind: task
state: done
priority: normal
found: numbers, 2026-11-25
fixed: numbers, 2026-11-26
where: `src/cdy_rt/primitives.py`, `src/cdy/emit.cdy`, `src/cdy/interp_builtins.cdy`
refs: [[B160]], [[library.errors]]

Step 5 of `doc/hl_rqmt/numbers.md`. The HLD's table of panics in [[library.errors]], each
checked where it is raised (Question 5); the hook taking `RecursionError`, and
`CANDY_TRACEBACK=1`; an `at` with a literal index spelled as the checked call ([[B160]]).

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
- 2026-11-26, Claude: built (the HLD's step 5, "Done").
- 2026-11-26, the owner: ticked in review.
