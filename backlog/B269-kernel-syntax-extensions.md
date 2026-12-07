# B269: A kernel and syntax extensions: turnkey translators

kind: idea
state: open
priority: normal
found: master, 2026-12-01
fixed:
where: `src/cdy/` (all of it: the translator's split), `src/cdy/special.cdy`, `src/cdy/expand.cdy`
refs: [[B268]], [[B257]], [[B256]], [[B34]], [[macros.quoting]], [[match.patterns]]

The owner's idea (2026-12-01), from the `interfaces` discussion: the translator is built
on a **kernel**, and a language on it is the kernel and a set of **syntax extensions**,
written in a syntax language the kernel defines. A translator is **turnkey**: the kernel
plus the extensions chosen for it.

## The layers

- **The kernel:** the reader, a syntax tree of its own (an n-ary node, its own children
  type and a few operations), the special forms, and the syntax language. It knows no
  `List`, no `Collection`, no library; it changes rarely, and each change is a bootstrap
  step.
- **Syntax extensions:** every form that isn't a special form, each defined in the
  kernel's syntax language: `format` (today written into the translator, [[B268]]),
  `cond`, `put`, `deftest` and `check` (today `defmacro`s).
- **The library:** what programs use at run time: the prelude, `List`, `String`, `Map`,
  interfaces. It changes freely, since neither the translator nor an extension depends
  on it.

There are no macros in today's sense (code run on the interpreter over `(List Form)`):
an extension sees only the kernel's tree. So `Collection` ([[B34]]), and the library
generally, can be redesigned without touching the translator or any syntax, and the
translator's ~700 list calls (`len`, `at`, `map` on a node's children) are the kernel's
own.

## What Candy has already

- **Shapes** (`macros-2`): `special.cdy` declares each special form's syntax, `(special
  let ((List (Tup Pattern Expr)) Expr))`, which the expander checks: the start of "what
  a form looks like".
- **Patterns** (`patterns`, [[match.patterns]]): one pattern language, nested: the start
  of "how a form is taken apart". A declarative extension is rules, a shape and pattern
  on the left, a template on the right (Scheme's `syntax-rules`).
- **`format`** ([[B268]]): an extension that computes (it scans a string, reads its holes
  at their places), so the syntax language needs more than rules.
- **The two times** ([[B257]]): they become two languages, the kernel's syntax language
  at translation time and the library's at run time; a macro file's helpers and its
  module ([[B256]]) are the syntax language's.

## Questions

1. **What the syntax language is:** rules only (`syntax-rules`); rules and a procedural
   escape (Racket's `syntax-case`), which `format` needs; or one small kernel language
   for both.
2. **Who extends:** only a translator's definition (turnkey, a language fixed per
   translator, Racket's `#lang`), or a program too, as `defmacro` lets it today.
3. **What runs an extension:** the interpreter, cut to the kernel language; or the
   translator, the extensions compiled into it, as `format` is now (faster, and
   turnkey).
4. **Where it sits:** the architecture under everything else, bigger than `interfaces`.
   Interfaces as a mechanism don't depend on it; `Collection`, and anything touching
   macros, do. The epic's next branch (the epic changes), or after `python_complete`.
5. **The kernel's tree:** its children type, and whether it is what `List` is on each
   target, its operations the kernel's own names; and how today's `Form` and `defmacro`
   programs move onto it.
6. **How the kernel boots itself, and does it matter if it can't** (the owner,
   2026-12-01; not answered yet).

## Notes

- 2026-12-01, the owner: the idea, in three messages: a kernel that makes the syntax
  tree, "its own non-binary tree def that doesn't interfere with `Collection` and its
  subtypes"; then "There's no 'traditional' macros.... There's only 'syntax'
  extensions.. Which the kernel also defines..... Creating 'turnkey' translators...
  Like `format` but that's defined in the kernel syntax language".
- 2026-12-01, Claude: written up; related, `doc/brainstorm.md`'s "is `system` only the
  language?" (Candy's code is `Form`s, not its lists). Its order against `interfaces` is
  the owner's to decide.
- 2026-12-01, the owner: asked "How does the kernel boot itself.... And does it matter if
  it can't"; noted as Question 6, to answer later.
- 2026-12-06, the owner: a better name, *Build Your Own Translator* (BYOT), for
  turnkey; and its data-structure side, the translator's own structures and their
  optimization, filed as [[B292]].
- 2026-12-06, Claude: the epic drafted, `doc/hl_rqmt/byot.md`.
- 2026-12-06, the owner: the epic's questions answered (`doc/hl_rqmt/byot.md`): 1b, 2b
  for now ([[B294]]), 3a, 4.1a with 4.2 and 4.3a, 5.2a, 5.3a, 5.4a, 6 and 7 as proposed.
- 2026-12-06, the owner: the epic accepted (`doc/hl_rqmt/byot.md`).
