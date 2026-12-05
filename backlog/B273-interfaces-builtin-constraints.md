# B273: interfaces step 4: the built-in constraints

kind: task
state: done
priority: normal
found: interfaces, 2026-12-01
fixed: interfaces, 2026-12-03
where: `src/cdy/system.cdy`, `src/cdy/core.cdy`, `src/cdy/check.cdy`, `src/cdy/list.cdy`, `src/cdy/math.cdy`
refs: [[B216]]

Step 4 of `doc/hl_rqmt/interfaces.md`. `Number`, `Integer`, `Float`, `Comparable`,
`Appendable` and `Equatable` in `system.cdy`, the operators typed by them; `zero` and
`one`; `list.sum` and `math.abs` on them; generic number code checked at each step on
Python; `CONSTRAINTS` and the constraint names gone, `where` the one way (Question 5).

## Notes

- 2026-12-01, Claude: filed on the HLD's acceptance (the owner, 2026-12-01).
- 2026-12-02, Claude: split in three (4a the syntax, in two bootstrap steps; 4b `zero`
  and `one`; 4c dictionaries); 4a-1 done (`interfaces.md`, step 4). The interface for `/`
  is `Floating`, since the type `Float` has that name.
- 2026-12-02, Claude: 4a-2 done: every `sig` says its constraints with `where`; the
  constraint names are ordinary type variables.
- 2026-12-02, Claude: 4c done, before 4b: generic number code is passed its type's
  dictionary and checks each step.
- 2026-12-02, Claude: 4b done: `zero` and `one` (closes B216).
- 2026-12-03, Claude: step 4 done (4a-1, 4a-2, 4c, 4b); to review.
- 2026-12-04, the owner: ticked in review.
