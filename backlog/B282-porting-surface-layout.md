# B282: porting-surface step 4: the layout

kind: task
state: done
priority: normal
found: porting-surface, 2026-12-04
fixed: porting-surface, 2026-12-05
where: `src/cdy_rt/`, `src/cdy/emit.cdy`, `src/cdy/translator.cdy`, `pyproject.toml`, `script/bootstrap.py`
refs: 

Step 4 of `doc/hl_rqmt/porting_surface.md`. The Python runtime to `src/runtime/py/cdy_rt/`
(its tests to `tst/runtime/py/`), `emit.cdy` to `py_emit.cdy`, `translator.py-spellings`
to `translator.spellings`.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-05, Claude: 4a, the runtime's move, done.
- 2026-12-05, Claude: 4b, `emit.cdy` renamed `py_emit.cdy`, done.
- 2026-12-05, Claude: 4c, `py-spellings` renamed `translator.spellings`, done, with no
  staging: the step's own library and runtime agree.
- 2026-12-05, the owner: ticked in review.
