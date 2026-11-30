# B16: `format` is an f-string hack, from smz

kind: leak
state: done
priority: normal
found: py-py-translator, 2026-10-15
fixed: patterns, 2026-11-30
where: `src/cdy/core.cdy`, `src/cdy/special.cdy`
refs: [[library.format]], [[B36]]

`(format "x: {x} sum: {(+ x y)}")` is read as one string, and the translator finds each
`{...}` hole in it, reads the hole's text as one Candy form, and joins the parts. So a
hole is not real syntax: a `}` inside a string inside a hole ends the hole early, a hole
can't hold a nested `format`, and errors in a hole can't point inside it. Literal braces
are `{{` and `}}`, as in Python. `format` is a special form only because its holes are
forms in a string (`doc/archive/leaks_symbol_table.md`). How a value is shown is
[[B36]]. Fix: holes as part of the grammar, or a reader macro, or a macro.
From `doc/archive/leaks_imvp_py_translator.md` ("`format` (from smz)").

## Notes

- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `patterns`
  (`python_complete.md`, "The branches").
- 2026-11-26, Claude: since `macros-2` step 3 (include and expand one loop), a file's
  forms are expanded in order, but a hole is read in analyse, after the whole module, so
  a macro called in a hole above its `defmacro` isn't the order error the rest of the
  file gets. `format` as a macro closes this with no rule of its own: it would read its
  holes when it is expanded, in order. It needs macro code to read forms from text, the
  reader being the translator's today (`read.cdy`), perhaps through `translator.cdy`.
- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-30, Claude: fixed by `patterns` step 7 (B264): `format` expanded by the
  expander, its holes scanned as forms and expanded in order; [[library.format]].
- 2026-11-30, the owner: ticked in review.
