# B302: kernel-structures step 1: table

kind: task
state: done
priority: normal
found: kernel-structures, 2026-12-07
fixed: kernel-structures, 2026-12-09
where: `src/cdy/table.cdy`, `src/runtime/py/cdy_rt/spelling.py`, `src/runtime/py/cdy_rt/primitives.py`, `doc/porting.md`, `tst/`
refs: 

Step 1 of `doc/hl_rqmt/kernel_structures.md`: `table.cdy`, the kernel's map: a declaration
module, `Table` and `map`'s operations, on Python a HAMT in the runtime (standard library
only), the order of `keys` kept; a test of each, measured against `map_set`; counted in
`doc/porting.md`.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-07, Claude: done: `table.cdy`, `cdy_rt/kernel.py` (a dict up to 8 keys, a HAMT
  past), tests and measures; `own-types` resolving a qualified type.
- 2026-12-09, the owner: ticked in review.
