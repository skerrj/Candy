# B246: `=` on a list, tuple, map or record holding not a number is Python's

kind: leak
state: kept
priority: low
found: numbers step 4, 2026-11-26
fixed: porting-surface, 2026-12-05
where: `src/runtime/py/cdy_rt/primitives.py`, `src/cdy/interp_builtins.cdy`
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
- 2026-12-05, Claude: the HLD's answer (a structure takes an item as equal to itself) was
  found untrue of both implementations: Python's containers compare by identity first, so
  `math.NAN` and `/`'s not a number (one object) equal themselves in a list, and
  `(- math.INF math.INF)`'s (a new one) doesn't, on the interpreter too, which hands `=`
  to the host.
- 2026-12-05, the owner: kept, the comparison an implementation's, *lasting*
  ([[expr.equality]]), over one NaN everywhere (a cost on each float operation on Python)
  or floats compared as floats at every depth (a cost on each structural `=`).
