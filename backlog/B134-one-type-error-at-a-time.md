# B134: Translation stops at the first type error

kind: leak
state: done
priority: low
found: typed-core, 2026-10-31
fixed: porting-surface, 2026-12-05
where: `src/cdy/check.cdy`, `src/cdy/cdyc.cdy`
refs: [[checking.calls]], [[B15]]

`type-check` fails with the first type error it finds (`fail`, which raises), so a
program with several errors is fixed one translation at a time. The checker already
collects errors in `St`'s `errors` (`check-program` returns them), so reporting them all
is mostly a driver change: keep checking after an error (with `Any` for the failed node's
type, so one mistake doesn't cascade) and print every message. Split out of [[B15]].
- 2026-12-04, Claude: planned in `porting-surface` step 2 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-05, Claude: fixed by `porting-surface` step 2: `type-check` fails with every
  error, a line each (the instance and order errors too); where two types don't unify,
  their unsolved variables are solved as `Any` (`given-up`), so one mistake is reported
  once. Rule [[checking.errors]].
- 2026-12-05, the owner: ticked in review.
