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
`load-tops`), `MACRO_BUILTINS`, the spec's runner. They aren't the kernel
(`doc/hl_rqmt/kernel_structures.md`, Not goals and Question 4): their values model the
library's `List` and `Map`. Where they meet the kernel, they take its table
(`check-interp-builtins`).

Two costs follow. The interpreter's maps are dicts copied at each `set`, so a long program
run on it, or a macro file's many definitions, pays the square of its size, as the
checker did before step 2 ([[B69]]). And while macros run on the interpreter during
translation (until the BYOT epic's exit test's fifth condition takes it out), the
translation runs code on both maps. Decide, once the interpreter is out of translation,
whether it moves onto `table` as a tool, or stays the library's as a program would.

## Notes

- 2026-12-08, the owner: asked for a note that the interpreter's maps stay `Map`s, on step
  3's review.
