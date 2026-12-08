# B298: kernel-tree step 3: the front end onto `Node` and `Seq`

kind: task
state: done
priority: normal
found: kernel-tree, 2026-12-07
fixed: kernel-tree, 2026-12-07
where: `src/cdy/syntax.cdy`, `src/cdy/include.cdy`, `src/cdy/expand.cdy`, `src/cdy/core.cdy`, `src/cdy/interp_macros.cdy`, `src/cdy/cdyc.cdy`, `src/cdy/spec_runner.cdy`
refs: 

Step 3 of `doc/hl_rqmt/kernel_tree.md`: the front end on `Node` and `Seq`; the macro
bridge converting `Node` to `Form` and back at a macro's call; no `(List Form)` left
in the front end, checked by a test.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-07, Claude: started. First commit: [[B301]]'s fix, its own bootstrap step, since
  `core.cdy` on `Node` binds `items`, `name` and `pos` in patterns, which `node` defines.
- 2026-12-07, Claude: done: the front end on `Node` and `Seq`, the bridge at
  `expand-call`; `seq.concat` added; `test_front_end_reads_nodes`.
- 2026-12-07, the owner: ticked in review.
