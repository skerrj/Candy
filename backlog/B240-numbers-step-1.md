# B240: numbers step 1: the translator's numbers by size, and the conversions

kind: task
state: done
priority: normal
found: numbers, 2026-11-25
fixed: numbers, 2026-11-25
where: `src/cdy/form.cdy`, `src/cdy/core.cdy`, `src/cdy/read.cdy`, `src/cdy/interp.cdy`, `src/cdy/system.cdy`
refs: [[B159]]

Step 1 of `doc/hl_rqmt/numbers.md`. A `Long` literal held as a `Long` and a `Float` as a
`Float`, in `form.cdy`, Core and the interpreter's values; `string.to-long`, and the
reader's range check with no `Int` past its range; the conversions `to-int`, `to-long`,
`to-byte`, `to-float`, `to-double` in `system` (Question 6); [[B159]] closed as done by
`library-layers`.

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
- 2026-11-25, Claude: built (the HLD's step 1, "Done").
- 2026-11-26, the owner: ticked in review.
