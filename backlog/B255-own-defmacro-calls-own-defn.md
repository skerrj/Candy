# B255: A file's defmacro calling the file's own function says only "unknown name"

kind: defect
state: done
priority: low
found: macros-2 step 4, 2026-11-27
fixed: porting-surface, 2026-12-04
where: `src/cdy/core.cdy`, `src/cdy/cdyc.cdy` (`load-own-macros`)
refs: [[macros.defmacro]], [[macros.macro-code]], [[macros.import-macros]]

A program file's own `defmacro`s are macro code, which sees the macro world's base
(the prelude, `form`, `string`, `translator`) and macros, not the file's `defn`s, which
are run-time code. So a macro that calls one while it expands,
`(defn dbl (f) ...) (defmacro m (x) (dbl x))`, fails with `unknown name dbl`, though
`dbl` is right there. (Named in its template, `(quasi (dbl (unq x)))`, it works: the
name lands in the program.) The message should say why: `dbl is this file's run-time
code; a macro that calls a function while it expands goes in a macro file
(import-macros)`.

## Notes

- 2026-11-28, Claude: found while the owner asked how a macro file differs from a module
  that defines a macro, in `macros-2` step 4.
- 2026-12-04, Claude: planned in `porting-surface` step 1 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-04, Claude: fixed by `porting-surface` step 1: a file's own defmacros are
  analysed with its run-time names read so far (`run-time-names`), each defined by
  `RUN_TIME`, so `resolve` says why ([[macros.macro-code]]); two examples updated.
- 2026-12-05, the owner: ticked in review.
