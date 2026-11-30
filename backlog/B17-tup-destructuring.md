# B17: Taking a `tup` apart is a stopgap

kind: leak
state: done
priority: normal
found: py-py-translator, 2026-10-17
fixed: patterns, 2026-11-30
where: `src/cdy/core.cdy`
refs: [[match.tup]], [[types.tuples]], [[expr.let]], [[B48]]

A `tup` pattern (in `match` or a `let` binding) binds a temporary and reads each name with
`at`, so Core needs no pattern node. A record (also a Python tuple) can be taken apart as
one, a value typed `Any` is taken apart unchecked ([[B18]]), and parameters can't be
patterns. `tup` is a special form because
it takes any number of items ([[B48]]). Fix: real tuple types in Candy's type
checker, and patterns everywhere. From `doc/archive/leaks_imvp_py_translator.md` ("`tup` destructuring").

## Notes

- 2026-10-29, type-checker step 3: narrowed. The type checker checks a pattern's arity
  against a `(Tup ...)` (`(put (match (tup 1 2) ((tup a b c) a))) => a (Tup Int Int) has
  2 items, not 3`, a row of `[[checking.match]]`); it said "The translator doesn't check
  its arity (mypy does, with a `sig`; otherwise an `IndexError` at run time)".
- 2026-11-09, Claude: narrowed by [[B165]] (`collections` step 5): `tup` is gone for
  `Tup` (so it is no special form, [[B48]]'s part), `at` on a tuple is an error, the
  pattern's own read excepted, and a `Tup` pattern on a typed value that isn't a tuple
  (a record, a function) is an error, "a Tup pattern takes a tuple, not a P" (a row of
  [[checking.match]]). What stays: the pattern is still a temporary read with `at` in
  Core, a value typed `Any` is taken apart unchecked, and parameters can't be patterns.
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `patterns`
  (`python_complete.md`, "The branches").
- 2026-11-26, Claude: from `macros-2` step 1 (the owner's question): `special.cdy`'s
  shapes have a `Pattern` category, loose on purpose (to the expander only "not expanded";
  analyse keeps the rules). Formalising it needs what shapes lack: alternatives (`Or`),
  literal words (`Tup`, `else`) and, once patterns nest, a named rule that refers to
  itself, such as `(syntax Pattern (Or Name "_" Literal (Tup VariantName (Rest
  Pattern)) (Tup "Tup" (Rest Pattern))))` next to the shapes. Today there are three
  patterns (a `match` clause's, a `let` binding's, a parameter's); this branch makes
  them one. A point for its HLD: a pattern `(Tup q r)` has `Tup` as its head, a shape's
  `(Tup c ...)` has none ([[B253]]).
- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-30, Claude: fixed by `patterns` steps 2 to 4 ([[B259]], [[B260]], [[B261]]):
  a `Tup` pattern is a node of Core (`PTup`), nested, in `match`, `let` and parameters;
  a record isn't a tuple to it (`a Tup pattern takes a tuple, not a P`); the Python
  reads `[i]` on the match's temporary, typed. A value typed `Any` is still taken apart
  unchecked, which is [[B18]]'s.
- 2026-11-30, the owner: ticked in review.
