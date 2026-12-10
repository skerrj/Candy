# B305: kernel-structures step 4: the lists

kind: task
state: done
priority: normal
found: kernel-structures, 2026-12-07
fixed: kernel-structures, 2026-12-09
where: `src/cdy/core.cdy`, `src/cdy/check.cdy`, `src/cdy/elaborate.cdy`, `src/cdy/lower.cdy`, `src/cdy/py_emit.cdy`, `src/cdy/read.cdy`, `tst/`
refs: 

Step 4 of `doc/hl_rqmt/kernel_structures.md`: Core's and the later passes' `List`s onto
`Seq`, a commit a pass; the reader building each group once;
`test_kernel_uses_no_library`.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-09, Claude: in two commits (the HLD, step 4): 4a, `seq`'s making operations
  and a host type given `=`; 4b, the conversion, with [[B309]] fixed.
- 2026-12-09, Claude: done (4b): the kernel's code on `Seq`;
  `test_kernel_uses_no_library`; the reader's groups left to [[B310]].
- 2026-12-09, the owner: ticked in review.
