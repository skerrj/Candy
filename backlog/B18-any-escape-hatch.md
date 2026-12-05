# B18: `Any` turns checking off

kind: leak
state: kept
priority: normal
found: py-py-translator, 2026-10-15
fixed: porting-surface, 2026-12-05
where: `.cdy` files that use `Any`
refs: [[types.table]], [[B34]], [[B48]], [[B49]]

`Any` is the escape hatch for a type Candy can't write yet: Candy's checker matches it
with every type, both ways ([[checking.any]]), and it becomes Python's `Any`, so mypy
checks nothing that passes through it either. A `get` on a value typed `Any` translates
and, for a field the value lacks, fails when run (`AttributeError`). Every use is a leak; grep `.cdy` files for
`Any` to find them. Fix: the types it stands in for ([[B48]],
[[B34]], [[B49]]). From `doc/archive/leaks_imvp_py_translator.md` ("`Any`").

## Notes

- 2026-10-29, type-checker step 3: Candy's checker skips `Any` too; the text says so.
- 2026-11-02, the owner: the semantics HLD (Question 13) defaults a type variable that
  met only `Any` to `Any`, and `show` on a value typed `Any` inspects the Python value at
  run time (inexact for `Char` against `String`, the integer and float sizes, `List`
  against `Tup`): part of this leak. What stays here is using `Any` less.
- 2026-11-10, Claude: [[B166]] (`collections` step 6) took `Any` out of `len`, `at`,
  `slice`, `in` and `put`: a `Char` read from a string is a `Char` (`char-at`). The
  built-ins left `Any` are `is-coll` and `is-str` ([[B79]]), the regular expressions'
  results ([[B49]]), and the translator's host built-ins ([[checking.any]]).
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `porting-surface`
  (`python_complete.md`, "The branches").
- 2026-11-26, Claude: on Python, the message of `map.at`'s panic (`numbers` step 5) names
  a key whose type is a type variable as `Any` is shown, from its value: `map.at: no key
  2` for `2l`.
- 2026-12-04, Claude: planned in `porting-surface` step 3 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-05, Claude: kept (`porting-surface` step 3, the HLD's Question 2): `Any` is
  the gradual escape hatch, *lasting* ([[checking.any]]), for code that can't be typed
  yet. No built-in is typed with it (`test_no_builtin_is_typed_any`), the translator and
  the library write none, and the last test program that did is rewritten ([[B79]]).
  What a value typed `Any` does when shown, or as a key in `map.at`'s panic, goes with
  it, *lasting* too.
