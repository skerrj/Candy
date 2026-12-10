# B303: kernel-structures step 2: the checker's tables

kind: task
state: done
priority: normal
found: kernel-structures, 2026-12-07
fixed: kernel-structures, 2026-12-09
where: `src/cdy/check.cdy`, `tst/`
refs: 

Step 2 of `doc/hl_rqmt/kernel_structures.md`: `check.cdy`'s `Ctx` and `St` onto `table`;
the 1000, 2000 and 5000 `cond`s measured again; a test that memory grows linearly.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner, 2026-12-07).
- 2026-12-08, Claude: done: the checker's and `elaborate`'s tables, `St`'s lists logs;
  a 5000-clause `cond` 2.1 s and 130 MB (was 6.4 s, 4.1 GB); `test_memory_is_linear`.
- 2026-12-09, the owner: ticked in review.
