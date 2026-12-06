# B79: `tst/cdy/read_sexpr.cdy` types forms as `Any`

kind: tech-debt
state: done
priority: low
found: py-py-translator, 2026-10-17
fixed: porting-surface, 2026-12-05
where: `tst/cdy/read_sexpr.cdy`
refs:

Written before Candy had sum types, it tells a symbol from a number or a list only through
Python's runtime types. The translator's own `Form` is a sum (`src/cdy/form.cdy`); this
test program could be too. Partly fixed: the leak "Forms are `Any`" (`doc/archive/leaks_imvp_py_translator.md`) is left only
here.

## Notes

- 2026-10-26, the owner: `low` in triage ([[B103]]): cosmetic or harmless.
- 2026-12-04, Claude: planned in `porting-surface` step 3 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-05, Claude: fixed by `porting-surface` step 3: its forms are a sum, `Sx`,
  written back as text by `sx-text`; the program prints a form as `show` writes the sum
  too.
- 2026-12-05, the owner: ticked in review.
