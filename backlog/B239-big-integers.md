# B239: Arbitrary-size integers

kind: idea
state: open
priority: low
found: numbers, 2026-11-25
fixed:
where: `src/cdy/system.cdy`
refs: [[syntax.numbers]]

An unbounded integer type (a `BigInt`), for a program whose numbers outgrow a `Long`.
Cheap on Python, whose `int` is one, but a library type on the next target; best as a type
that implements `number` once interfaces exist (the epic's `interfaces` branch). Out of
`numbers`' scope (`doc/hl_rqmt/numbers.md`, "Not goals").

## Notes

- 2026-11-25, Claude: filed on the HLD's acceptance (the owner, 2026-11-25).
