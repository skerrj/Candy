# B266: An operator as a value takes only its two arguments

kind: leak
state: open
priority: low
found: patterns, 2026-11-30
fixed:
where: `src/cdy/check.cdy` (`check-rest-value`), `src/cdy_rt/spelling.py`, `src/cdy_rt/primitives.py`
refs: [[expr.rest]], [[B171]]

Since `patterns` step 6, a function with a rest parameter, used as a value, takes as
many arguments as the type expected there asks for ([[expr.rest]]): `(map List xs)`
wraps each item. An operator doesn't: as a value it is the runtime's function of two
arguments (`spelling.py`, `int_add`), so `(the (Fn (Int Int Int) Int) +)` is an error,
and `+` is always the function of its arguments before the rest, *for now*.

Fix: an n-ary function for each operator as a value (in the runtime, and the
interpreter's table), then `check-rest-value` applies to built-ins too.

## Notes

- 2026-11-30, Claude: filed with `patterns` step 6 (B263), which left the operators on the
  old rule.
- 2026-12-04, Claude: planned in `porting-surface` step 2 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
