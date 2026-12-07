# B296: kernel-tree step 1: `seq`

kind: task
state: open
priority: normal
found: kernel-tree, 2026-12-07
fixed:
where: `src/cdy/seq.cdy`, `src/runtime/py/cdy_rt/spelling.py`, `doc/porting.md`, `tst/`
refs: 

Step 1 of `doc/hl_rqmt/kernel_tree.md`: `seq.cdy`, a declaration module, the kernel's
sequence `Seq` and the operations the front end uses on a form's items, spelled on
Python as the list's primitives (a `Seq` a tuple, for now); counted in `doc/porting.md`.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
