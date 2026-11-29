# B257: Macros: one model of the two times, and the code shaped by it

kind: idea
state: open
priority: normal
found: macros-2, 2026-11-28
fixed:
where: `src/cdy/expand.cdy`, `src/cdy/cdyc.cdy` (`load-macro-file`, `load-own-macros`), `src/cdy/core.cdy` (`hygienic`), `src/cdy/interp_macros.cdy`
refs: [[macros.times]], [[B254]], [[B255]], [[B256]], [[B16]], [[B253]]

The owner, at `macros-2`'s end: "I feel like macros will need some refactoring." The model
is now in one place, [[macros.times]]: code runs while translating (macro code) or at run
time, each function at one of them. The code grew in steps (`macros`, `host-macros`,
`macros-2`), and keeps three kinds of macro code apart, each loaded its own way: a macro
file (`load-macro-file`, `run-module` as a macro file's), a file's own `defmacro`s
(`load-own-macros`, module `""`, loaded as a group when another form comes), and the
modules a macro file imports. What a refactoring would take up:

- one way to load macro code, a file's own `defmacro`s being a macro file's in all but
  where they are written (their module, `""`, and why they can't call the file's own
  `defn`s, [[B255]]);
- what marks a file a macro file ([[B256]]), and whether one file may be both;
- hygiene as one rule over [[macros.times]]'s table: prelude types and variants
  ([[B254]]), the mark `__m.name` and the implicit import (`kept-form`, `with-use`), the
  helper error;
- `format` as a macro, so its holes are expanded in order too ([[B16]]);
- the words: a term or a type, over a program's values and forms ([[B253]]).

## Notes

- 2026-11-28, Claude: filed at the owner's request; the model written down as
  [[macros.times]] in `macros-2`.
