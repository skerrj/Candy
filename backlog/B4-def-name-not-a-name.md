# B4: `(def (x) 1)` says " needs a (sig  Type)", with no name

kind: defect
state: done
priority: normal
found: executable-spec, 2026-10-24
fixed: patterns, 2026-11-28
where: `src/cdy/core.cdy`
refs: [[types.sig]]

A `def` whose name isn't a name gets the missing-`sig` message, with an empty name. With a
`sig` before it, `(sig x Int) (def (x) 1)` says "sig for x, but no def or defn of x"; a
`defn` with a list for its name does the same. From `doc/tech_debt.md`;
the audit's defect 3 (`doc/hl_rqmt/tracking.md`).

## Notes

- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-28, Claude: fixed in `patterns` step 1 ([[B258]]); the repro is now a row of
  `types.sig`'s errors (`spec/20-types.md`), as `def: expected (def Name Expr)`: every special
  form is checked against its shape now.
- 2026-11-30, the owner: ticked in review.
