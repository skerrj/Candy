# B273: interfaces step 4: the built-in constraints

kind: task
state: open
priority: normal
found: interfaces, 2026-12-01
fixed:
where: `src/cdy/system.cdy`, `src/cdy/core.cdy`, `src/cdy/check.cdy`, `src/cdy/list.cdy`, `src/cdy/math.cdy`
refs: [[B216]]

Step 4 of `doc/hl_rqmt/interfaces.md`. `Number`, `Integer`, `Float`, `Comparable`,
`Appendable` and `Equatable` in `system.cdy`, the operators typed by them; `zero` and
`one`; `list.sum` and `math.abs` on them; generic number code checked at each step on
Python; `CONSTRAINTS` and the constraint names gone, `where` the one way (Question 5).

## Notes

- 2026-12-01, Claude: filed on the HLD's acceptance (the owner, 2026-12-01).
