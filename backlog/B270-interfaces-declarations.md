# B270: interfaces step 1: declarations

kind: task
state: done
priority: normal
found: interfaces, 2026-12-01
fixed: interfaces, 2026-12-01
where: `src/cdy/special.cdy`, `src/cdy/core.cdy`
refs: 

Step 1 of `doc/hl_rqmt/interfaces.md`. `interface`, `instance` and `where`, their shapes;
analysis into Core; an instance's checks (every operation, typed by the interface, one
per type per interface, in the interface's module or the type's).

## Notes

- 2026-12-01, Claude: filed on the HLD's acceptance (the owner, 2026-12-01).
- 2026-12-01, Claude: done (`interfaces.md`, step 1, "As built"); an instance's
  definitions checked against the interface's types moved to step 2 ([[B271]]).
- 2026-12-04, the owner: ticked in review.
