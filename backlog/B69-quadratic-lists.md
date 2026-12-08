# B69: Building a list is quadratic

kind: tech-debt
state: open
priority: normal
found: system-prelude, 2026-10-19
fixed:
where: `src/cdy/`
refs:

`(+ acc (to-list x))` copies the whole tuple. `map`, `filter` and `fold` are built-ins to
avoid it, but the translator's own accumulator loops (about 94 `defn`s) still pay it.
Long-term fix: in `doc/hl_rqmt/mutation_optimization.md`. From `doc/tech_debt.md`.

## Notes

- 2026-10-31, Claude, in typed-core's review: maps too. `map-set` copies the whole dict,
  so a map built or updated one key at a time is quadratic as a list is. `typed-core`
  step 2 worked around it: the types the checker records are kept in a map of their own
  (`St`'s `types`), not in the substitution, which every unification reads and extends.
  The fix is the same as for lists (`doc/hl_rqmt/mutation_optimization.md`: persistent
  maps, or mutation behind the language).
- 2026-11-09, Claude: since `collections` step 4 the pattern is `(++ acc (to-list x))`:
  `++` joins lists, `+` adds numbers only ([[expr.append]]).
- 2026-11-11, Claude: `collections-2` moved the translator's loops onto `map`, `filter`,
  `fold` and `map-acc` ([[B123]]), which build a Python list and copy once, so most of its
  copies are gone. What stays: a `fold` that builds a list (`type-vars`, `bound-locals`),
  and a map built a key at a time (`map-set`). The build's time barely moved (the lists
  are short), so this is about long inputs, not today's build.
- 2026-12-06, Claude: measured in `translator-depth` step 2, once a deep program
  translates ([[B288]]): nested `if`s, a `cond`'s, cost memory with the square of their
  depth, 0.4 GB at 1000, 1.3 GB at 2000 and 7.9 GB at 5000 (15 s), the checker's state
  threaded through maps each level holds a copy of (`map_set` the top of a profile). A
  `let` of 5000 bindings is 0.5 GB. Persistent maps would fix it.
- 2026-12-08, Claude: the checker's part fixed in `kernel-structures` step 2 ([[B303]]):
  its tables persistent, its lists logs; a 5000-clause `cond` 130 MB, 2.1 s. The
  accumulator loops stay, for the kernel's sequence ([[B305]]).
