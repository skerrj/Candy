# B268: Define a translator: the macros it writes itself

kind: idea
state: open
priority: low
found: patterns, 2026-11-30
fixed:
where: `src/cdy/expand.cdy` (`format-form`, `expand-unqs`), `src/cdy/special.cdy`
refs: [[B257]], [[B16]], [[library.format]], [[macros.quoting]]

Since `patterns` step 7, `format` is a special form only in name: `special.cdy` declares
it, but it has no Core node and no analyser; the expander rewrites it into `(system.++
... (system.text x) ...)`. It is a macro whose expander is written into the translator
instead of in a `defmacro` (the owner's note, 2026-11-30). `cond` and `put` are the
other kind, `defmacro`s in `prelude_macros.cdy`, run on the interpreter.

The idea: define a translator, what it is made of, so that this has a name and a place.
A translator would be its reader, its special forms (what Core has a node for), the
macros it writes itself (Candy in the translator, run as translator code, fast:
`format`), and the macros its library writes (`defmacro`s, run on the interpreter:
`cond`, `put`). Then `special.cdy` would say which kind each form is, and a form could
move between kinds (a `defmacro` made a translator macro for speed, or the reverse)
without the language changing. Questions: does the shape declaration cover a translator
macro (it does today, as a special form's); can a program see the difference (no, it
shouldn't); does a second target need its own (no: they work on forms, before Core).

## Notes

- 2026-11-30, the owner: "make a note of this... Idea: \"define a translator\"" (on
  `format` being a macro whose expander is written into the translator).
- 2026-11-30, Claude: filed; belongs with [[B257]]'s gathering of how macros work.
- 2026-12-06, Claude: in the BYOT epic `format` stays the translator's, frozen; string
  templates in general are [[B295]].
