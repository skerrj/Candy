# B292: The translator's own data structures, tuned apart from the library (BYOT)

kind: idea
state: open
priority: normal
found: translator-depth, 2026-12-06
fixed:
where: `src/cdy/` (the passes' tables and trees), `src/runtime/py/cdy_rt/primitives.py`
refs: [[B269]], [[B69]], [[B288]], [[B34]], [[B133]]

The owner's idea (2026-12-06), in the vein of [[B269]] (a kernel and syntax extensions,
which the owner now calls *Build Your Own Translator*, BYOT): the translator's own data
structures, and their optimization, belong to the translator's level, not the library's.

## Where it comes from

The translator works on the same `List` and `Map` a program gets: a Python tuple, and a
dict copied whole by each `map.set`. So its costs are the library's, and the library's
design ties its hands:

- **Memory with the square of the depth** ([[B69]], measured in `translator-depth`): the
  checker threads its state through maps, and each level of a deep `if` holds its own
  copy: 0.4 GB for a `cond` of 1000 clauses, 7.9 GB (15 s) for 5000.
- **Frames a level** ([[B288]]): seven in analysis, a `map-acc`'s `fn` through the
  runtime among them; fixed by a deep stack, not by fewer frames.
- **Every list built is a tuple copied once,** the output's text a string joined at
  each level (`indent`).

## The idea

In a BYOT translator the kernel owns the data structures the translator works on, each
chosen for translation and tuned on its own: the syntax tree ([[B269]]'s question 5),
the tables (a name's `Entry`, the checker's substitution and `Ctx`), and the output
(text built once). The library's `List`, `Map` and a `Collection` ([[B34]]) are then
the programs', redesigned without touching the translator, and the translator's
structures optimized without touching a program.

## Questions

1. **Which structures:** the trees (forms, Core), the tables (scopes, the checker's
   maps), the substitution (union-find, mutable behind the language), the output (a text
   builder).
2. **How:** persistent structures (a hash array mapped trie, Clojure's vector), or
   mutation the language can't see (in-place updates where the old value is unreachable,
   Perceus; `doc/hl_rqmt/mutation_optimization.md`).
3. **Whose:** each host's (a Python HAMT, Rust's own), behind built-ins of the kernel's,
   as `translator.cdy`'s are; or Candy over a few primitives.
4. **[[B69]]:** fixed here for the translator only, the library's lists and maps left;
   or for both, the library using the kernel's structures.
5. **The measure:** a target to hold, a `cond` of 5000 clauses in a second and in
   memory linear in its size, checked by a test as `test_deep_programs` checks depth.

## Notes

- 2026-12-06, the owner: "in the same vein of the 'turnkey' stuff (although thinking now
  'Build your own Translator (BYOT)' is better) but this would focus on translator level
  data structures and their optimization".
- 2026-12-06, Claude: written up, from `translator-depth` step 2's measurements.
- 2026-12-06, Claude: in the BYOT epic, `doc/hl_rqmt/byot.md` (branch 2).
