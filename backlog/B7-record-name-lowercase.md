# B7: A lowercase record name is accepted

kind: defect
state: done
priority: normal
found: executable-spec, 2026-10-24
fixed: patterns, 2026-11-28
where: `src/cdy/core.cdy`
refs: [[types.records]], [[types.table]]

`(deft v ((x Int)))` translates, though type names are Capitalised (a variant's name is
checked: "deft: variant names are Capitalised, not c"). From
`doc/archive/leaks_executable_spec.md`; the audit's defect 6 (`doc/hl_rqmt/tracking.md`).

## Notes

- 2026-11-28, Claude: planned in `patterns` (`doc/hl_rqmt/patterns.md`, accepted).
- 2026-11-28, Claude: fixed in `patterns` step 1 ([[B258]]); the repro is now a row of
  `types.records`' errors (`spec/20-types.md`), with a sum's name too.
- 2026-11-30, the owner: ticked in review.
