# B8: A function with the same argument twice is accepted

kind: defect
state: done
priority: normal
found: executable-spec, 2026-10-24
fixed: patterns, 2026-11-28
where: `src/cdy/core.cdy`
refs: [[expr.functions]]

`(fn (x x) x)` and `(defn f (x x) x)` translate (Python then rejects the duplicate
argument). A pattern with a name twice is an error already. From
`doc/archive/leaks_executable_spec.md`; the audit's defect 7 (`doc/hl_rqmt/tracking.md`).

## Notes

- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-28, Claude: fixed in `patterns` step 1 ([[B258]]); the repro is now a row of
  `expr.functions`' errors (`spec/40-expressions.md`), for `fn` and `defn`.
- 2026-11-30, the owner: ticked in review.
