# B254: A template's prelude types and variants aren't qualified

kind: defect
state: done
priority: low
found: macros-2 step 4, 2026-11-27
fixed: porting-surface, 2026-12-04
where: `src/cdy/core.cdy` (`module-name`, `is-prelude-value`)
refs: [[macros.hygiene]], [[programs.shadowing]], [[B46]]

A name in a `quasi` template is qualified when it is a built-in (`system.len`), a prelude
value (`prelude.rest`) or a name of a module the macro's file imports (`test.Test`, since
`macros-2`), so it means where the expansion lands what it means in the macro's file. A
prelude type or variant (`Maybe`, `Some`, `None`, `Result`, `Ok`, `Err`) is left as
written, so a file that defines its own `Some` changes what a template's `Some` means.
Fix: qualify them too, `prelude.Some` (`is-prelude-value` takes values only).

## Notes

- 2026-11-28, Claude: found while the owner asked where hygiene's line falls, in
  `macros-2` step 4.
- 2026-12-04, Claude: planned in `porting-surface` step 1 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-04, Claude: fixed by `porting-surface` step 1: `is-prelude-name` takes a
  prelude type or variant too (`prelude.Some`); an example in [[macros.hygiene]].
- 2026-12-05, the owner: ticked in review.
