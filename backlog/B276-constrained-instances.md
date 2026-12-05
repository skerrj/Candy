# B276: An instance can't constrain its type's arguments

kind: feature
state: open
priority: low
found: interfaces, 2026-12-03
fixed:
where: `src/cdy/core.cdy` (`top-instance`), `src/cdy/check.cdy`, `src/cdy/elaborate.cdy`
refs: [[interfaces.instance]], [[interfaces.where]], [[B277]]

An instance is for a named type whose arguments, if any, are type variables, each once,
with no constraint on them: `(instance (Shape (Box a)) ...)`. One that needs its
arguments to have an instance too can't be written, `(instance (Show (List a)) (where
(Show a)))`: a list's `show` needs its items'. Haskell's instance contexts, Rust's
`impl<T: Show> Show for Vec<T>`.

The fix: an instance's `where`, checked as a `sig`'s is; its dictionary a function of
its arguments' dictionaries, made at each use (`elaborate`), so not one top-level `def`.

## Notes

- 2026-12-03, Claude: filed by `interfaces` step 6: the HLD's Question 7 left it *for
  now* (the owner, 2026-12-01).
