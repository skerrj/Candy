# B61: `expand.cdy` knows the shape of some special forms

kind: tech-debt
state: done
priority: normal
found: macros, 2026-10-18
fixed: macros-2, 2026-11-26
where: `src/cdy/expand.cdy`
refs: [[B11]]

`defn`, `fn`, `let`, `match`, `cond`, and the forms with no expressions, to leave binding
positions unexpanded. It duplicates a little of `analyse`'s syntax, and gets malformed
forms past to `analyse` only roughly. (Its variant check is [[B11]].)
From `doc/tech_debt.md`.

## Notes

- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `macros-2`
  (`python_complete.md`, "The branches").
- 2026-11-26, Claude: planned in `macros-2` (`doc/hl_rqmt/macros_2.md`, accepted).
- 2026-11-26, Claude: done in `macros-2` step 1 ([[B248]]): every special form's shape in
  `special.cdy`, and the expander driven by them.
- 2026-11-28, the owner: ticked in review.
