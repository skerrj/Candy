# B249: macros-2 step 2: gensym's count once per translation

kind: task
state: done
priority: normal
found: macros-2, 2026-11-26
fixed: macros-2, 2026-11-26
where: `src/cdy/cdyc.cdy`, `src/cdy_rt/primitives.py`
refs: [[B43]], [[macros.gensym]]

Step 2 of `doc/hl_rqmt/macros_2.md`. `restart-fresh-names` moved from each load of macro
code to the translation's entry points; [[macros.gensym]] says the count is the
translation's, *lasting* (Question 4); [[B43]] closed as decided.

## Notes

- 2026-11-26, Claude: filed on the HLD's acceptance (the owner, 2026-11-26).
- 2026-11-26, Claude: built (the HLD's step 2, "Done").
- 2026-11-28, the owner: ticked in review.
