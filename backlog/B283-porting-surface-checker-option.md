# B283: porting-surface step 5: the checker as an option

kind: task
state: done
priority: normal
found: porting-surface, 2026-12-04
fixed: porting-surface, 2026-12-05
where: `src/cdy/cdyc.cdy`, `src/py_cdy/main.py`, `src/py_cdy/self_host.py`, `tst/py_cdy/`
refs: 

Step 5 of `doc/hl_rqmt/porting_surface.md`. [[B125]]: the driver's `--check` runs the
target's checker, `mypy --strict` for Python; the tests call it, a spec file's programs in
one run ([[B75]]); `self_host.py` checks T2 through it too.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-05, the owner: `self_host.py` added, so the host's build names no target's
  checker.
- 2026-12-05, Claude: done: B125 and B75 fixed, each to review; B288 found.
- 2026-12-05, the owner: ticked in review.
