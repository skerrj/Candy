# B281: porting-surface step 3: the decisions

kind: task
state: done
priority: normal
found: porting-surface, 2026-12-04
fixed: porting-surface, 2026-12-05
where: `spec/`, `tst/cdy/read_sexpr.cdy`
refs: 

Step 3 of `doc/hl_rqmt/porting_surface.md`. [[B18]], [[B34]], [[B37]] and [[B246]] decided
*lasting*, each a spec rule and its item closed; [[B79]]'s test program rewritten with a
sum; a test that no built-in is typed `Any`.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-05, Claude: done: [[B18]], [[B37]] and [[B246]] kept, [[B34]] an idea, [[B79]]
  fixed; `test_no_builtin_is_typed_any`; [[B286]] found.
- 2026-12-05, the owner: ticked in review.
