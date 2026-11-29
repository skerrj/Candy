# B259: patterns step 2: a pattern node

kind: task
state: open
priority: normal
found: patterns, 2026-11-28
fixed:
where: `src/cdy/core.cdy`, `src/cdy/check.cdy`, `src/cdy/lower.cdy`, `src/cdy/emit.cdy`, `src/cdy/interp.cdy`
refs: [[B17]]

Step 2 of `doc/hl_rqmt/patterns.md`. `Pat` in Core, `Clause` a pattern and a body; the
`Tup` clause and `let`'s tuple binding as one-clause `MatchE`s; every pass on `Pat`; the
`_tup` Local gone. No change a program can see.

## Notes

- 2026-11-28, Claude: filed on the HLD's acceptance (the owner, 2026-11-28).
