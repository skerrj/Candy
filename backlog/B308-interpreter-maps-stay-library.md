# B308: The interpreter's own maps stay the library's Map

kind: tech-debt
state: open
priority: low
found: kernel-structures, 2026-12-08
fixed:
where: `src/cdy/interp.cdy`, `src/cdy/interp_builtins.cdy`, `src/cdy/interp_macros.cdy`, `src/cdy/spec_runner.cdy`
refs: [[B304]], [[B69]]

The kernel's code uses no library `Map` since `kernel-structures` step 3 ([[B304]]), but
the interpreter and the tools keep theirs: the interpreter's globals and built-ins (`Ctx`,
`load-tops`), `MACRO_BUILTINS`, the spec's runner. Today's interpreter isn't the
kernel's (`doc/hl_rqmt/kernel_structures.md`, Not goals and Question 4): its values model
the library's `List` and `Map`. Where they meet the kernel, they take its table
(`check-interp-builtins`).

The kernel will come with its own interpreter (the owner, 2026-12-08;
`doc/hl_rqmt/byot.md`, after the exit test): one on the kernel's structures, `table` and
`Seq`, for running programs and a REPL, not for translating (the epic's exit test's fifth
condition stands). Today's interpreter is left on the library's `Map` till then, and its
cost meanwhile is this item's: its maps are dicts copied at each `set`, so a long program
run on it, or a macro file's many definitions, pays the square of its size, as the
checker did before step 2 ([[B69]]); and while macros run on it during translation, the
translation runs code on both maps.

## Notes

- 2026-12-08, the owner: asked for a note that the interpreter's maps stay `Map`s, on step
  3's review.
- 2026-12-08, the owner: the kernel will come with its own interpreter; this item's
  question (move today's onto `table`, or not) is answered by that one.
- 2026-12-08, the owner and Claude, discussed, left for later: today's interpreter does
  three things: (1) it runs macros while translating (`cond` in every translation), which
  the epic's exit test 5 takes out; (2) it is the second implementation, the spec's `run`
  and `panic` examples and the test programs run on it and on Python with the same output
  (`python_complete.md`'s exit test), which catches a Python leak; (3) it runs a program
  without Python (`--interpret`). A REPL would be a fourth; there is none yet. Open: the
  kernel's interpreter is written as "for running programs and a REPL" (3 and 4); does it
  take on (2), the second implementation, too?
