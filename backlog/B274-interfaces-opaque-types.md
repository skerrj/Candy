# B274: interfaces step 5: opaque host types

kind: task
state: done
priority: normal
found: interfaces, 2026-12-01
fixed: interfaces, 2026-12-03
where: `src/cdy/core.cdy`, `src/cdy/translator.cdy`
refs: [[B49]]

Step 5 of `doc/hl_rqmt/interfaces.md`. A bodiless `deft` in a declaration module is an
opaque type; `module-dir` takes one.

## Notes

- 2026-12-01, Claude: filed on the HLD's acceptance (the owner, 2026-12-01).
- 2026-12-03, Claude: in two commits, since one bootstrap step can't both add a built-in
  and have the translator use it: 5a declares `HostFn` and `host-fn` (staged `old-both`,
  a new kind: the translator before reads neither the new `translator.cdy` nor the new
  `spelling.py`), 5b types `module-dir` with it.
- 2026-12-03, Claude: 5b done: `module-dir` takes a `HostFn` (closes B49); to review.
- 2026-12-04, the owner: ticked in review.
