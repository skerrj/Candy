# B256: Nothing says whether a file is a macro file or a module

kind: idea
state: open
priority: low
found: macros-2 step 4, 2026-11-27
fixed:
where: `src/cdy/include.cdy` (`import-path`), `src/cdy/expand.cdy`
refs: [[macros.import-macros]], [[programs.import]]

A file is a macro file only by how it is imported: `(import-macros name)` reads it as one,
its `defn`s helpers that run while translating; `(import name)` reads it as a module, its
`defn`s run-time code. The `_macros` suffix (`test_macros`, `prelude_macros`) is a
convention only, and one file could be imported both ways in one program (untested).
Options: an error when a file is imported both ways in one translation, or the suffix
made a rule, or a marker in the file.

## Notes

- 2026-11-28, Claude: from the owner's question how macro files are told from other
  files, in `macros-2` step 4.
