# B125: Run the target's own static checker, as an option

kind: idea
state: done
priority: low
found: master, 2026-10-30
fixed: porting-surface, 2026-12-05
where: `src/cdy/cdyc.cdy`, `src/py_cdy/main.py`
refs: [[B15]], [[B75]]

A target may name a static checker for the code it writes, and the driver runs it when
asked (`--check`, say): mypy for Python, as `test_self_host.py` and `test_spec.py` do
today by hand; a C target's compiler warnings; nothing extra for Rust, whose compiler
checks anyway. The checker becomes one more optional entry in the porting surface,
instead of a test-suite special case (`doc/hl_rqmt/python_complete.md`, Question 3,
the `porting-surface` branch).

## Notes

- 2026-10-31, Claude: takes [[B15]]'s mypy part ("mypy still checks the Python"), closed by typed-core: whether mypy stays is decided with this, in `porting-surface`.
- 2026-12-04, Claude: planned in `porting-surface` step 5 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-05, Claude: fixed by `porting-surface` step 5: the driver's `--check` runs the
  target's checker (`translator.target-check`; `mypy --strict` on Python, as a tool), and
  `main.py`, `self_host.py` and the tests go through it (`check-outputs`). mypy stays, as
  the check that the translator writes well-typed Python ([[types.checking]]).
- 2026-12-05, the owner: ticked in review.
