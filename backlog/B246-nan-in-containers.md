# B246: `=` on a list, tuple, map or record holding not a number is Python's

kind: leak
state: open
priority: low
found: numbers step 4, 2026-11-26
fixed:
where: `src/cdy_rt/primitives.py`, `src/cdy/interp_builtins.cdy`
refs: [[expr.equality]], [[expr.floats]]

Not a number isn't equal to itself ([[expr.floats]]), and both implementations say so of
two floats. But a list, tuple, map or record compares its items through Python's tuple
equality, which takes an item as equal to itself before comparing it: so `(= (List
math.NAN) (List math.NAN))` is `true` on Python, where `math.NAN` is one object, and on
the interpreter too, whose `=` hands anything but two floats to the host. By Candy's
rule it is `false`. Fix: a structural `=` that compares floats as floats at every depth
(a cost on every comparison of a structure, on Python), or a rule that a structure's `=`
takes not a number as equal to itself (Java's `Double.equals` does). Found in `numbers`
step 4 (`doc/hl_rqmt/numbers.md`).

## Notes

- 2026-11-26, Claude: filed in `numbers` step 4; left for later, as `=` on a structure
  holding not a number is rare and either fix is a decision of its own.
- 2026-12-04, Claude: planned in `porting-surface` step 3 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
