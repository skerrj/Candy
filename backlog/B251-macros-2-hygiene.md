# B251: macros-2 step 4: hygiene for module names

kind: task
state: done
priority: normal
found: macros-2, 2026-11-26
fixed: macros-2, 2026-11-27
where: `src/cdy/core.cdy`, `src/cdy/test_macros.cdy`
refs: [[B46]], [[macros.hygiene]]

Step 4 of `doc/hl_rqmt/macros_2.md`. A template's name its macro file imports from a
program module written qualified, the module imported where the expansion lands, qualified
only; a macro-time helper in a template an error (Question 5); `test_macros.cdy` written
so; [[macros.hygiene]] and [[library.test]].

## Notes

- 2026-11-26, Claude: filed on the HLD's acceptance (the owner, 2026-11-26).
- 2026-11-27, Claude: built (the HLD's step 4, "Done").
- 2026-11-28, the owner: ticked in review.
