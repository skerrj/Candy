# B290: translator-depth step 2: a deep stack for the translator

kind: task
state: done
priority: normal
found: translator-depth, 2026-12-06
fixed: translator-depth, 2026-12-06
where: `src/cdy/translator.cdy`, `src/cdy/cdyc.cdy`, `src/runtime/py/cdy_rt/`, `tst/py_cdy/`
refs: 

Step 2 of `doc/hl_rqmt/translator_depth.md`. [[B288]]: `translator.deeply`, the
driver's entry points run through it; tests of a 5000-clause `cond`, a 5000-binding
`let` and nesting 2000 deep; `test_long_cond` without its own limit.

## Notes

- 2026-12-06, Claude: filed on the HLD's acceptance (the owner, 2026-12-06).
- 2026-12-06, Claude: done: `translator.deeply`, the entry points through it; the tests
  smaller than planned, a `cond` of 1000 clauses, as [[B69]] makes 5000 cost 8 GB;
  [[B288]] to review.
- 2026-12-06, the owner: ticked in review.
