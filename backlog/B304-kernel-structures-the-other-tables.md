# B304: kernel-structures step 3: the other tables

kind: task
state: done
priority: normal
found: kernel-structures, 2026-12-07
fixed: kernel-structures, 2026-12-09
where: `src/cdy/core.cdy`, `src/cdy/elaborate.cdy`, `src/cdy/py_emit.cdy`, `src/cdy/expand.cdy`, `src/cdy/cdyc.cdy`, `src/cdy/include.cdy`, `src/cdy/syntax.cdy`
refs: 

Step 3 of `doc/hl_rqmt/kernel_structures.md`: every other `Map` in the kernel's code onto
`table`: no `map.` call left there.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-08, Claude: done: no `map.` left in the kernel's code; `translator.spellings` a
  table; translating the translator 7% slower (trie reads).
- 2026-12-09, the owner: ticked in review.
