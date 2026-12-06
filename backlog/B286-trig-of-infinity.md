# B286: `math.sin` of infinity is a Python error

kind: defect
state: done
priority: low
found: porting-surface step 3, 2026-12-05
fixed: translator-depth, 2026-12-06
where: `src/runtime/py/cdy_rt/primitives.py`, `src/runtime/py/cdy_rt/spelling.py`, `src/cdy/interp_builtins.cdy`
refs: [[library.math]], [[expr.floats]], [[library.errors]]

IEEE 754 gives not a number for the sine, cosine and tangent of an infinity, but
`math.sin`, `math.cos` and `math.tan` are Python's, which raise `ValueError: expected a
finite input`: a Python error with its traceback, on both implementations (the
interpreter hands them to the host), where Candy's rule is a `Double` ([[expr.floats]]).
Fix: the runtime's own functions, giving `math.NAN` for an infinity, and the
interpreter's the same.

```text
(import math ())
(put (math.sin math.INF) (math.cos (- 0.0 math.INF)) (math.tan math.INF))
```
```text
math.NAN math.NAN math.NAN
```

## Notes

- 2026-12-05, Claude: found in `porting-surface` step 3, trying how `=` treats a
  not-a-number made by different operations ([[B246]]).
- 2026-12-06, Claude: planned in `translator_depth.md` (accepted, the owner):
  step 1, [[B289]].
- 2026-12-06, Claude: fixed in `translator-depth` step 1 ([[B289]]): `primitives.sin`,
  `cos` and `tan`, not a number for an infinity, the interpreter's through them too; the
  repro is an example in [[library.math]] now.
- 2026-12-06, the owner: ticked in review.
