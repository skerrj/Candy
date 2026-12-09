# B309: A record holding a host value can be compared

kind: defect
state: open
priority: normal
found: kernel-structures step 4, 2026-12-09
fixed:
where: `src/cdy/check.cdy` (`has-host`)
refs: [[types.host]], [[checking.constraints]], [[B49]], [[B305]]

A host value can't be compared ([[types.host]]: "comparing one with `=` is an error, and
so is showing one, in a list too"), but the checker looks for one only in a type's
arguments, not in a record's or a variant's fields: `has-host` (`check.cdy`) doesn't
follow fields as `has-fn` does for a function. So `(= a b)` on two records that each hold
a `HostFn` translates, and on Python compares the two functions by identity, Python's
`==`: a Python leak behind the defect.

Fix: `has-host` looks into fields, each named type once, as `has-fn` does. Found in
`kernel-structures` step 4 ([[B305]]): the kernel compares Core values that, once its
lists are `Seq`s, hold host values; they pass only by this gap, so `seq.cdy` gives `Seq`
`=` first (`(instance (Equatable (Seq a)))`, step 4a), then this is fixed (step 4b).

## Repro

The translator should fail:

```candy error
(import translator (HostFn host-fn))
(deft Box ((h HostFn)))
(sig same (Fn (Box Box) Bool))
(defn same (a b) (= a b))
(put 1)
```
```expect-error
line 4, column 17: =: a host's value can't be compared, got Box
```

## Notes

- 2026-12-09, Claude: found by the owner's question on step 4, whether a host type that
  is data can be compared ("go with 1, plus B309 for the defect").
