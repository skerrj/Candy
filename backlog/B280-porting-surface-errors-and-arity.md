# B280: porting-surface step 2: every type error, an operator's arity

kind: task
state: done
priority: normal
found: porting-surface, 2026-12-04
fixed: porting-surface, 2026-12-05
where: `src/cdy/check.cdy`, `src/cdy/cdyc.cdy`, `src/runtime/py/cdy_rt/`, `src/cdy/interp_builtins.cdy`
refs: 

Step 2 of `doc/hl_rqmt/porting_surface.md`. [[B134]]: the checker goes on after an error,
the failed node `Any`, and the driver prints every message. [[B266]]: each operator as a
value an n-ary function, on Python and the interpreter.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-05, Claude: done: B134 and B266 fixed, each to review.
- 2026-12-05, the owner: ticked in review.
