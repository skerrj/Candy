# B310: The reader builds a group an item at a time

kind: tech-debt
state: open
priority: low
found: kernel-structures step 4, 2026-12-09
fixed:
where: `src/cdy/read.cdy` (`read-list`, `line-starts`)
refs: [[B305]], [[B69]]

The reader adds each item of a group to a `Seq` with `seq.append`, which copies the
group so far: a group of n items costs n²/2 copies. Measured (`kernel-structures` step
4): a flat group of 5,000 symbols reads in 48 ms, of 20,000 in 449 ms; about 30 ms of
the 230 ms the reader takes on a `cond` of 5,000 clauses. `line-starts` gathers a file's
line starts the same way.

`doc/hl_rqmt/kernel_structures.md` (Question 2) planned to gather a list and make the
`Seq` once, but on Python the library's `List` is a tuple too, so gathering one copies as
much. A fix needs a way to build a `Seq` in one go: an operation that runs a step until
it says stop, `seq.unfold` say, which the host does with a buffer (on Python a list,
made a tuple at the end). Its design (what the step returns, without the prelude's
`Maybe` in a declaration module) is the open part.

## Notes

- 2026-12-09, Claude: filed in step 4b, the plan's "gather a list" found not to help on
  Python; left, its cost small at today's sizes.
