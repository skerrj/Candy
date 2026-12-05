# B216: A number type variable has no zero

kind: leak
state: done
priority: low
found: stdlib, 2026-11-20
fixed: interfaces, 2026-12-03
where: `src/cdy/list.cdy`, `src/cdy/math.cdy`
refs: [[checking.constraints]], [[library.list]], [[library.math]]

A literal `0` is an `Int`, so Candy code on a `number` type variable can't write its
zero: `list.sum` of an empty list is a panic, since it starts from the first item, and
`math.abs` writes `(- x x)`. Elm's `number` literals take the constraint's type; a later answer could
be that, or a `zero` per number type (an interface, [[B34]]). Python's `sum([])` is `0`,
an `Int` whatever the list holds.

## Notes

- 2026-11-20, Claude: filed by step 7 of `doc/hl_rqmt/stdlib.md`.
- 2026-11-20, the owner: `list.sum`'s panic stays; the zero noted on the `number`
  constraint (`checking.constraints`).
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `interfaces`
  (`python_complete.md`, "The branches").
- 2026-11-25, the owner: linked to `numbers` (`numbers.md`, Question 2): the operations
  that give generic code its zero give it its type's checked `+` too, so overflow in
  generic code is checked at each step on Python, not only at its result.
- 2026-11-26, Claude: `math.abs` works round the missing zero (`numbers` step 4): its zero,
  `(- x x)`, is not a number for an infinite `x`, so it tests the sign as a `Double` and
  makes infinity as `(* x x)`. A zero of the type would make it one line again.
- 2026-12-01, Claude: planned in `interfaces` step 4 (`doc/hl_rqmt/interfaces.md`,
  accepted): `zero` and `one` in `Number`.
- 2026-12-02, Claude: fixed by `interfaces` step 4b: `zero` and `one`, built-ins of the
  type expected ([[expr.zero]]), each its type's literal or, in generic code, its
  dictionary's. `list.sum` starts from `zero` (the empty list's is `zero`), and
  `math.abs` is three lines comparing with it.
- 2026-12-04, the owner: ticked in review.
