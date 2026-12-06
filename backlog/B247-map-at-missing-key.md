# B247: `map.at` on a missing key: what it does, and the message's key in generic code

kind: idea
state: open
priority: low
found: numbers step 5, 2026-11-26
fixed:
where: `src/runtime/py/cdy_rt/primitives.py` (`map_get`), `src/cdy/py_emit.cdy`, `src/cdy/interp_builtins.cdy`
refs: [[library.maps]], [[library.errors]], [[B18]], [[B34]]

What `map.at` does today when its key isn't in the map (since `numbers` step 5):

- It is a panic, `map.at: no key "b"`, the key named as `show` writes it
  ([[library.errors]]). A key that is in the map gives its value, the same on every
  implementation; only the panic's message can differ, as below.
- To avoid the panic, a program asks `map.has` first, or uses `map.at-or` with a fallback
  ([[library.maps]]).
- On Python, `emit` passes the key's type for the message. In a generic function, where
  the key's type is a type variable, there is none to pass, and the key is named from its
  Python value, as a value typed `Any` is shown ([[B18]]): a `Long` or `Byte` key as a
  plain number (`no key 2` for `2l`), a `Float` as a `Double`, a `Char` as a `String`, a
  `Tup` as a `List`. Any other key, and every key on the interpreter (whose values carry
  their type), is named exactly.

To think about later: whether `map.at` should stay a panic or give a `(Maybe v)` (as
Rust's `get` beside its indexing), and whether interfaces ([[B34]]), which would pass
generic code its type's `show`, should name the key exactly there too.

## Notes

- 2026-11-26, Claude: filed at the owner's request in `numbers` step 5, to keep
  `map.at`'s missing-key behaviour on record, out of the branch's scope.
