# B293: The shapes' categories share names with the translator's types

kind: idea
state: open
priority: low
found: master, 2026-12-06
fixed:
where: `src/cdy/special.cdy`, `src/cdy/syntax.cdy`, `src/cdy/form.cdy`, `src/cdy/core.cdy`, `spec/README.md`
refs: [[B253]], [[B269]], [[macros.defmacro]]

A special form's shape (`special.cdy`, since `macros-2`) names the kinds of form it
takes: `Name`, `Expr`, `Pattern`, `Type`, `Form`. Two of them are also the names of the
translator's own types: `Expr`, Core's expression (`core.cdy`), and `Form`, what the
reader makes (`form.cdy`) and macro code's type. A shape's `Expr` is a form written where
an expression goes, not a Core `Expr`; a shape's `Form` is any form, which is a `Form`.
[[B253]] wrote the two levels down ("Terms and types", `spec/README.md`) and left this
naming open.

In the BYOT epic (`doc/hl_rqmt/byot.md`) the shapes become the syntax language's types
and the kernel's tree replaces `Form`, so the names are settled there: the categories
made the kernel's types (a shape's `Expr` the kernel's kind of node), or one side
renamed (Core's `Expr` as `Core`, or the category as `Exp`).

## Notes

- 2026-12-06, the owner: asked whether the "levels of naming" belong in the BYOT epic;
  Claude: yes, and this, [[B253]]'s open question, filed to be settled there.
