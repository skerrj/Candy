# B264: patterns step 7: format

kind: task
state: done
priority: normal
found: patterns, 2026-11-28
fixed: patterns, 2026-11-30
where: `src/cdy/expand.cdy`, `src/cdy/core.cdy`, `src/cdy/check.cdy`, `src/cdy/lower.cdy`, `src/cdy/emit.cdy`, `src/cdy/interp.cdy`
refs: [[B16]], [[library.format]]

Step 7 of `doc/hl_rqmt/patterns.md`. `format` expanded by the expander, in order, into
joined `text`s, its holes read as forms (Question 6); `Fmt` out of Core.

## Notes

- 2026-11-28, Claude: filed on the HLD's acceptance (the owner, 2026-11-28).
- 2026-11-30, Claude: built (the HLD's step 7, "Done"); B267 found and fixed with it.
- 2026-11-30, the owner: ticked in review.
