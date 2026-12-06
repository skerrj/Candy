# B288: Translating a `cond` of about 130 clauses overflows the stack

kind: defect
state: open
priority: low
found: porting-surface step 5, 2026-12-05
fixed:
where: `src/cdy/core.cdy` (`analyse-expr`, `an-if`), and the passes after it
refs: [[macros.cond]], [[expr.tail-calls]], [[B13]]

`cond` expands into nested `if`s, one per clause, and analysis (`core.cdy`) recurses
into each `else`, seven of the host's frames a level (`analyse-expr`, `analyse-list`,
`analyse-special`, `an-if`, `analyse-all`, `map-acc` and its `fn`): on Python, whose
default limit is 1000 frames, `bin` translates a `cond` of 120 clauses and fails on one
of 150 with `candy: stack overflow`, as a value or in a tail. Expanding it is not where
(its traceback, `CANDY_TRACEBACK=1`, is analysis only); the checker, `lower` and `emit`
recurse down the same chain after it, so a loop in analysis alone may move the
overflow on. A program's depth is an
implementation's ([[expr.tail-calls]]); the translator's own limit on what it can read
should be far past any program's. Fix: each pass loops over a chain of `else`s (an
`if` whose `else` is an `if`), or the driver raises the host's limit. The repro is a
150-line program, so it is described: `test_long_cond` (`tst/py_cdy/test_self_host.py`)
raises the limit to translate one, till this is fixed.

## Notes

- 2026-12-05, Claude: found in `porting-surface` step 5: mypy's API, run in pytest's
  process, raised Python's recursion limit to 16384 for the session, so `test_long_cond`
  passed; with mypy run as a tool (`--check`, [[B125]]) it overflowed. A `cond` used as a
  value has Python's own limit too ([[B13]]).
- 2026-12-05, Claude, for the owner: the seven frames a level are how the translator's
  Candy is written, not Python's: six are its own functions, each one Python function
  (`emit` inlines nothing), and the seventh the runtime's `list_map_acc` calling the
  `fn` given to `map-acc`. Python only sets the limit (1000 calls). So the fix is in the
  Candy: a loop down a chain of `else`s, and fewer calls a level.
- 2026-12-06, Claude: planned in `translator_depth.md` (accepted, the owner):
  step 2, [[B290]];
  expansion fails second, at about 165 clauses, not never: the text's "not where" is
  corrected there.
