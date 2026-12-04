# B277: A built-in interface can't have a program's instance, or be required

kind: feature
state: open
priority: low
found: interfaces, 2026-12-03
fixed:
where: `src/cdy/core.cdy` (`top-instance`, `top-interface`), `src/cdy/system.cdy`
refs: [[interfaces.requires]], [[interfaces.instance]], [[checking.constraints]], [[B276]]

`Number`, `Integer`, `Floating`, `Comparable`, `Appendable` and `Equatable` are
interfaces with no operations a program sees: their instances are the built-in types',
which the spelling and the checker's constraint table give. So a program can't give one
for its own type, `(instance (Comparable Version) ...)`, and an interface can't require
one, `(interface (Ord a) (requires (Comparable a)) ...)`: both are errors.

The fix: the built-in interfaces declared with their operations (`<`, `+`, `zero`), the
built-in types' instances declared too, and `elaborate` passing a program's instance
where the operation's type is the program's. `Equatable` and `Comparable` would then let a
record choose its own `=` and order.

## Notes

- 2026-12-03, Claude: filed by `interfaces` step 6: step 4a left it *for now*.
