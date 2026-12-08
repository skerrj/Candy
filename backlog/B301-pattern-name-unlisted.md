# B301: A name bound in a pattern can't be an import's unlisted name

kind: defect
state: done
priority: low
found: kernel-tree step 2, 2026-12-07
fixed: kernel-tree, 2026-12-07
where: `src/cdy/core.cdy` (`analyse-pattern`)
refs: [[programs.shadowing]], [[match.patterns]], [[programs.import]]

A local shadows an import's names ([[programs.shadowing]]), and a plain `let` binding or
a parameter does: `(let ((trim 1)) trim)` after `(import string ())` is fine. But a name
bound inside a pattern (`(Tup trim n)`, a variant's field) is looked up first, as if it
might be a variant, and an import's name the import doesn't list (or a clash, or a
private one) is an error there: `trim: the import of string doesn't list it`.
`analyse-pattern` checks `use-error` before it decides between a variant and a binding.
Fix: a lower-case name in a pattern is a binding, so only a capitalised one (a variant or
record) gets the use error. Found writing `read.cdy`, where a local `notes` met
`node.notes`.

The repro is in `spec/10-programs.md` now, after [[programs.shadowing]]'s example.

## Notes

- 2026-12-07, Claude: found in `kernel-tree` step 2 (`read.cdy`'s locals renamed `ns`).
- 2026-12-07, Claude: fixed in `kernel-tree` step 3, which binds `items`, `name` and
  `pos` in patterns, names `node` defines: `is-binding-name` (`core.cdy`), a lower-case
  unqualified name in a pattern a binding. Its own bootstrap step, `bin` first.
- 2026-12-07, the owner: ticked in review.
