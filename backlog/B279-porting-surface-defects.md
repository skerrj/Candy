# B279: porting-surface step 1: the defects

kind: task
state: review
priority: normal
found: porting-surface, 2026-12-04
fixed:
where: `src/cdy/expand.cdy`, `src/cdy/core.cdy`, `src/cdy/cdyc.cdy`
refs: 

Step 1 of `doc/hl_rqmt/porting_surface.md`. [[B254]], [[B255]] and [[B278]]: a template's
prelude types qualified; a file's `defmacro` calling the file's own function told why; a
`translator` built-in on the interpreter an error with a position, at the front end.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-04, Claude: done: B254, B255 and B278 fixed, each to review.
