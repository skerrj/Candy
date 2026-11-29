# B44: A macro can't expand into `import`, `import-macros` or `defmacro`

kind: leak
state: done
priority: low
found: modules, 2026-10-19
fixed: macros-2, 2026-11-26
where: `src/cdy/include.cdy`, `src/cdy/expand.cdy`
refs: [[programs.import]], [[macros.import-macros]], [[macros.defmacro]]

The pipeline is read → include → expand → analyse: imports are resolved, and `defmacro`s
collected, before any macro runs. So a macro that returns `(import util)` reaches
`analyse`, which says "import is only allowed at top level", and the same goes for a
generated `defmacro`. Fix: expand top-level forms before `include`, one at a time (as
Racket and Clojure do; [[B224]]); until then, a better error. From
`doc/archive/leaks_modules.md`.

## Notes

- 2026-10-26, the owner: `low` in triage ([[B103]]): an easy workaround, or rare.
- 2026-11-22, the owner: left out of `host-macros`, though the epic gave it that branch
  (`doc/hl_rqmt/host_macros.md`, Question 1); the fix, include and expand as one loop,
  filed as [[B224]].
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `macros-2`
  (`python_complete.md`, "The branches").
- 2026-11-26, Claude: planned in `macros-2` (`doc/hl_rqmt/macros_2.md`, accepted).
- 2026-11-26, Claude: done in `macros-2` step 3 ([[B250]]): a macro can expand into `import`,
  `import-macros` or `defmacro` ([[programs.top-do]], [[macros.defmacro]]).
- 2026-11-28, the owner: ticked in review.
