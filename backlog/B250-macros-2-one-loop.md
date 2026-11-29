# B250: macros-2 step 3: one loop, include and expand

kind: task
state: done
priority: normal
found: macros-2, 2026-11-26
fixed: macros-2, 2026-11-26
where: `src/cdy/include.cdy`, `src/cdy/expand.cdy`, `src/cdy/cdyc.cdy`
refs: [[B224]], [[B44]]

Step 3 of `doc/hl_rqmt/macros_2.md`. `expand-module`: a module's forms expanded in order,
an `import`, `import-macros` or `defmacro` met (written or returned) taking effect for the
forms after it; a macro above its `defmacro` an error (Question 2); an import's names the
whole module's (Question 3); examples in [[macros.defmacro]] and [[programs.import]].

## Notes

- 2026-11-26, Claude: filed on the HLD's acceptance (the owner, 2026-11-26).
- 2026-11-26, Claude: built (the HLD's step 3, "Done").
- 2026-11-28, the owner: ticked in review.
