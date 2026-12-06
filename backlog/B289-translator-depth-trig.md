# B289: translator-depth step 1: trigonometry at infinity

kind: task
state: done
priority: normal
found: translator-depth, 2026-12-06
fixed: translator-depth, 2026-12-06
where: `src/runtime/py/cdy_rt/`, `src/cdy/interp_builtins.cdy`, `spec/60-library.md`
refs: 

Step 1 of `doc/hl_rqmt/translator_depth.md`. [[B286]]: `math.sin`, `math.cos` and
`math.tan` the runtime's own, not a number for an infinity, on both implementations;
the example in [[library.math]].

## Notes

- 2026-12-06, Claude: filed on the HLD's acceptance (the owner, 2026-12-06).
- 2026-12-06, Claude: done: the runtime's `sin`, `cos` and `tan`; [[B286]] to review.
- 2026-12-06, the owner: ticked in review.
