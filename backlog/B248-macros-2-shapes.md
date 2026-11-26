# B248: macros-2 step 1: shapes

kind: task
state: open
priority: normal
found: macros-2, 2026-11-26
fixed:
where: `src/cdy/syntax.cdy`, `src/cdy/special.cdy`, `src/cdy/expand.cdy`
refs: [[B61]]

Step 1 of `doc/hl_rqmt/macros_2.md`. `syntax.cdy`'s new categories (`Type`, `Pattern`,
`Expr`, `Form`, `(Rest c)`, `(Group c ...)`); every special form's shape in `special.cdy`;
`expand-form` driven by them, with no list of its own (Question 7: the expander only).

## Notes

- 2026-11-26, Claude: filed on the HLD's acceptance (the owner, 2026-11-26).
