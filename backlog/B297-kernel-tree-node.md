# B297: kernel-tree step 2: `node` and the reader

kind: task
state: done
priority: normal
found: kernel-tree, 2026-12-07
fixed: kernel-tree, 2026-12-07
where: `src/cdy/node.cdy`, `src/cdy/read.cdy`, `tst/`
refs: 

Step 2 of `doc/hl_rqmt/kernel_tree.md`: `node.cdy`, `Node` (`Sym`, `Group`, `Txt`, the
literals; a position and the comments before it) and its helpers; the reader makes
`Node`s, comments kept; tests of where they land.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-07, Claude: done: `node.cdy`, the reader making `Node`s with notes; tests in
  `test_kernel.py`; found [[B301]].
- 2026-12-07, the owner: ticked in review.
