# B238: Wrapping and saturating arithmetic

kind: idea
state: open
priority: low
found: numbers, 2026-11-25
fixed:
where: `src/cdy/system.cdy`
refs: [[expr.arithmetic]]

Overflow is a panic (`doc/hl_rqmt/numbers.md`, Question 1, *lasting*), so a program that
wraps on purpose (a hash, a checksum) has no way to. Operations of their own, as Rust's
`wrapping_add` and `saturating_add`, or a type whose `+` wraps (Rust's `Wrapping<T>`),
once interfaces exist ([[B216]], the epic's `interfaces` branch).

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
- 2026-11-25, the owner: a translation may override the default panic too (Rust's
  `overflow-checks`, Swift's `-Ounchecked`): chosen when translating, by a flag such as
  `--overflow=wrap` or per module, and only with a behaviour Candy defines, never a
  target's own (`numbers.md`, Question 1's answer).
