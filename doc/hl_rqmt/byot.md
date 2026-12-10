# Build Your Own Translator (epic HLD)

**Status: accepted (2026-12-06), its questions answered by the owner ("Questions");
branch 1, the kernel's tree, done (2026-12-07); branch 2, the data structures, done
(2026-12-09); branch 3, the syntax language, next.
An epic: its steps are branches, each with an HLD of its own; this one sets their order
and scope, triages the backlog into them, and says when the epic is done.** Written
after tag `translator-depth`, before the Rust epic. From the owner's idea, [[B269]] (a
kernel and syntax extensions: "turnkey" translators, now *Build Your Own Translator*,
BYOT) and [[B292]] (the translator's own data structures).

A translator is a **kernel** and a set of **syntax extensions** chosen for it. The kernel
reads a program into a tree of its own, knows the special forms, and defines the
language extensions are written in; every other form is an extension (`cond`, `put`,
`deftest`, `check`); the library (`List`, `Map`, the prelude, interfaces) is the
programs', and neither the kernel nor an extension depends on it. The kernel's data
structures are its own, chosen and tuned for translation.

## Where things stand

The translator is 9716 lines of Candy in `src/cdy/`, its passes from `read.cdy` (286)
to `py_emit.cdy` (1005), `core.cdy` (2409) and `check.cdy` (1678) the largest.

- **The tree is the library's.** A program is read into `Form` (`form.cdy`), a sum of ten
  variants whose list is `(Lst ((items (List Form)) ...))`: the library's `List`. The
  passes take it apart with the list built-ins, about 1200 calls of `len`, `at`, `map`,
  `fold` and the rest in the front end and back end, and keep their tables in the
  library's `Map` (about 360 calls of `map.set`, `map.at`, `map.has`). So the library's
  `List` and `Map` can't be redesigned ([[B34]], a `Collection` interface) without
  touching every pass.
- **Its costs are the library's.** A `Map` is a Python dict copied whole by each
  `map.set`; the checker threads its state through maps, and each level of a deep
  program holds its own copy: a `cond` of 5000 clauses takes 15 s and 7.9 GB
  (`translator-depth`, [[B69]]).
- **Three kinds of syntax, each its own way** ([[B268]]):
  - 23 special forms (`special.cdy`), each with a declared shape (`macros-2`) and an
    analyser in `core.cdy`;
  - one form the expander writes itself, `format`, a special form in name only (319
    uses in the translator, nearly all in its error messages);
  - `defmacro`s (`prelude_macros.cdy`: `cond`, `put`; `test_macros.cdy`: `deftest`,
    `check`), Candy over `Form`s, checked and run on the interpreter while translating.
- **Macro code has three ways to load** ([[B257]]): a macro file (`import-macros`), a
  file's own `defmacro`s (module `""`), and the modules a macro file imports. A file is a
  macro file only by how it is imported ([[B256]]).
- **Two levels, one set of words** ([[B253]], `spec/README.md`, "Terms and types"): a
  word is a term or a type, over a program's values or over forms; a shape
  (`(List (Tup Pattern Expr))`) is already a type whose values are forms, and `List`,
  `Tup` and `Rest` mean one arrangement at both levels. Its categories `Expr` and `Form`
  share names with the translator's own types ([[B293]]).
- **What a host carries for this:** the interpreter, so macros run on it
  (`doc/porting.md`: a host's built-ins and the interpreter's table).

## Goals

- **A kernel:** the reader, a tree of its own (an n-ary node, its children its own type,
  with positions and comments), the special forms, and the syntax language. It uses
  none of the library's `List` or `Map`, so the library can change freely.
- **Syntax extensions:** every form that isn't a special form defined in the kernel's
  syntax language, rules and, for what computes, escapes, each with its shape declared;
  `format` excepted, frozen as it is ([[B295]]). Only a translator's definition extends
  the language: `defmacro`, `import-macros` and macro code go (Question 3).
- **The translator's own data structures** ([[B292]]): its trees, tables and output
  chosen for translation, so a program's depth costs memory in proportion to its size
  ([[B69]], for the translator).
- **A translator as a kernel and its extensions:** built from a definition that names
  them, as Racket's `#lang` names a language.
- **The exit test:**
  1. the spec passes on a translator built as the kernel and the standard extension set,
     on both implementations;
  2. the kernel's code and the extensions use no `List` or `Map` of the library's;
  3. a `cond` of 5000 clauses translates in about a second, in memory linear in its
     size, checked by a test;
  4. an extension set is something a tool can list: its forms, their shapes and
     examples;
  5. the translator translates without its interpreter: no extension runs on it
     (Question 2), the interpreter a tool for running programs.

## Not goals

- **The library's redesign:** a `Collection` interface ([[B34]]) and the rest are what
  the epic unblocks, a branch or an epic after it.
- **New syntax:** the `'` shorthand, brackets ([[B170]]), `and` and `or` as extensions
  ([[B100]]); possible once the kernel exists, each its own item.
- **Python's backend** (the P group: [[B55]], [[B57]], [[B113]]) and the type system
  ([[B133]], [[B276]], [[B277]]).
- **String templates:** `format` stays the translator's own form, frozen, through the
  epic: whether Candy's templates are the reader's, the library's or an extension is
  [[B295]]'s question.
- **A second target:** the Rust epic comes after, with a smaller host to supply.
- **Tools outside the translator** ("After the epic"), but for two constraints on the
  kernel's design that they need.

## Proposal

### The layers

| Layer | What | Changes |
|---|---|---|
| the kernel | the reader, its tree, the special forms, the syntax language, its data structures | rarely, each change a bootstrap step |
| syntax extensions | every other form, written in the syntax language | with the language, by a translator's definition |
| the library | the prelude, `List`, `String`, `Map`, interfaces, the standard modules | freely: nothing in the translator depends on it |

A host supplies the kernel's primitives (its data structures, as built-ins of the
kernel's, as `translator.cdy`'s are) and runs it. Extensions are compiled into the
translator (Question 2), so a host runs no interpreter to translate.

### The branches

1. **The kernel's tree:** its node type and operations, its kinds named ([[B293]]),
   positions and comments kept;
   the reader and `form.cdy` onto it; the passes' `Form` code moved, as the translator's
   loops moved onto the list operations in `collections-2`.
   *Done (2026-12-07; `kernel_tree.md`, branch `kernel-tree`):* `node.cdy`'s `Node`, a
   symbol, a `Group` or a literal, with its position and the comments before it; its
   children a `seq.cdy` `Seq` (19 operations, a declaration module). The reader makes
   nodes, the front end reads them; macro code keeps `Form` (`form.cdy`), a macro's
   call crossing at `expand-call`; Core, the shapes and the tables stay on `List` for
   branch 2. The kinds' names ([[B293]]) are branch 3's.
2. **The translator's data structures** ([[B292]], [[B69]] for the translator):
   persistent ones (a hash array mapped trie for maps, a persistent vector for the
   tree's sequence), each host's own as the kernel's built-ins; the tables (scopes and
   names, the checker's `Ctx` and substitution) onto them; the output built once. The
   exit test's third condition. And what branch 1 left on the library's `List`, at its
   tree's boundary (`doc/hl_rqmt/kernel_tree.md`, "Where `Seq` stops"): Core's lists
   (a call's `Expr`s, patterns, a type's arguments), the shapes (`Syntax`) and the
   tables' lists of names, so that the exit test's second condition holds.
   *HLD: `kernel_structures.md`* (accepted 2026-12-07, branch `kernel-structures`).
   *Done (2026-12-09):* `table.cdy`'s `Table`, persistent (on Python a dict up to 8
   keys, a hash array mapped trie past, `cdy_rt/kernel.py`), every table of the
   kernel's on it; Core's and the passes' lists on `Seq`, which stays a tuple on Python
   (a persistent vector a host's choice), and is given `=` by its module, a host type
   that is data ([[types.host]]). The exit test's second condition is a test
   (`test_kernel_uses_no_library`), and its third's memory half: a `cond` of 5000
   clauses in 130 MB, linear (`test_memory_is_linear`), but 2.1 s, not 1 s: the time
   left is mostly `cond` run on the interpreter and the reader, branches 3 and 4's.
   The output measured, not changed. Left: [[B308]] (today's interpreter's maps),
   [[B310]] (the reader's groups).
3. **The syntax language and rule extensions:** a shape and a pattern on the left, a
   template on the right (Scheme's `syntax-rules`, Rust's `macro_rules!`; [[B257]]'s
   *pattern macros*), each rule compiled into the translator as a function; `cond`,
   `put`, `deftest` and `check` rewritten as rules, the standard set's. If the design
   wants trying first, a spike at the branch's start: `cond` as a rule.
4. **Escapes, and macros gone:** an extension that computes, its shape declared, its
   body the kernel's language over the kernel's tree; `check` the first, its failure
   text the checked form written back (`form-text`), which a rule's template can't
   build; `defmacro`, `import-macros`, the quoting forms as a program's,
   macro files and `interp_macros.cdy` taken out ([[B256]], [[B257]]), the spec's macro
   rules made the syntax language's. The exit test's fifth condition.
5. **A translator from its definition:** a kernel and a named extension set built into
   a translator; the standard set Candy's; `special.cdy` and the extensions' shapes one
   listing a tool can read. The exit test checked; the epic *done*.

### One word, one arrangement, at both levels

The syntax language's types are the shapes: an extension declares its shape, as a
special form does today, in the words a program's types use (`List`, `Tup`, `Rest`,
`Opt`), so an extension's declaration reads as a type does ([[B253]]). The kernel's
tree is the forms' level made its own, no longer the library's `List` of `Form`s; the
shape categories are its types (`Name`, `Expr`, `Pattern`, `Type`, and one for any
node), and Core's `Expr` is written `core.Expr` where both are seen ([[B293]];
Question 4).

### Two constraints from the tools after it

- **Comments and positions in the kernel's tree,** so a formatter or a language server
  needn't change the tree again.
- **An extension set a tool can list,** so the editor's grammar, the docs and the spec
  per translator can be generated, not kept by hand (today `test_editor_grammar.py`
  checks the grammar against `special.cdy`). Every extension declaring its shape
  (Question 1) gives it, compiled in or not.

## Pros and cons

- **For:** the library can be redesigned without touching the translator, and the
  translator tuned without touching a program; every form but the special forms is
  written one way; a second host carries a kernel, not today's macros on an
  interpreter; a language becomes a choice of extensions.
- **Against:** the largest change since self-hosting: every pass moves onto a new tree,
  and every macro is rewritten. A program can no longer define its own syntax; a
  language is fixed by its translator. Changing an extension means rebuilding the
  translator, *for now* ([[B294]]).
- **Why now:** before Rust, since it decides what a Rust host carries; and while the
  translator is the only large program, before other code is written against `Form`
  and `defmacro`.

## Steps

1. **The questions answered** (2026-12-06, "Questions"); a spike, if one is wanted,
   at branch 3's start.
2. **The branches,** in order, each with its HLD.
3. **The exit test,** checked in the last branch; the HLD becomes *done*.

## After the epic

Not in its scope; noted for what BYOT makes possible (the owner, 2026-12-06):

- **The editor's grammar** from a translator's extensions, not hand-kept
  (`editors/vscode-candy`); or a **language server**, completion and errors as one
  types, on the kernel's tree and positions.
- **A formatter**, the kernel's tree written back as source, its comments kept.
- **A REPL**, the interpreter loading a kernel and an extension set.
- **The kernel's own interpreter** (the owner, 2026-12-08): the kernel will come with
  an interpreter of its own, on the kernel's structures (`table`, `Seq`), for running
  programs and a REPL, not for translating (exit test 5 stands). Until then today's
  interpreter keeps the library's `List` and `Map` ([[B308]]).
- **A translator packaged:** today one is its directory (`bin/py/`, the library beside
  it); one built from a definition needs a form someone else can build or use.
- **Versions:** a kernel and extension sets that others depend on are the first thing
  outside the repository that would (`doc/process.md`, "no version numbers yet").
- **The spec per translator:** the kernel's spec and each extension's, and which a
  translator passes.
- **Docs generated** from the extensions, each one's shape and examples, as
  `library.builtins` indexes the built-ins.
- **Runtime specs and extensions:** what a target supplies, specified and extended the
  same way; another axis, the owner's, left out.

## Questions (answered: the owner, 2026-12-06)

Taken in the order that decides most: who extends first.

1. **What the syntax language is** ([[B269]] 1). *Answer: 1b, rules and a procedural
   escape*, and every extension declares its shape, an escape too. Most are rules
   (`cond`, `put`, `check`, `deftest` mostly), checked when the translator is built and
   listed by tools; `check`, which writes its form back as text, is an escape. Not 1a,
   rules only, which `check` can't be;
   not 1c, one language for both, where a rule is code and tools can't read it.
2. **What runs an extension** ([[B269]] 3, [[B217]]). *Answer: 2b, compiled into the
   translator, for now* ([[B294]]): a rule a function that matches its shape and builds
   its template, an escape the kernel's language; changing one rebuilds the
   translator, and a host runs no interpreter to translate. Not 2a, the interpreter.
   Kept for later, 2c ([[B294]]): the kernel matches rules itself, as data read at
   start-up, escapes compiled in.
3. **Who extends** ([[B269]] 2). *Answer: 3a, only a translator's definition*: a
   language is fixed per translator, as Racket's `#lang`; `defmacro` goes, and
   `deftest` and `check` join the standard set. Not 3b, a program too, nor 3c, a
   program's rules only.
4. **The kernel's tree** ([[B269]] 5, [[B293]]). *Answer: 4.1a*, its children a
   sequence of the kernel's own, not the library's `List`; *4.2*, a node its kind, its
   position, its comments, and its children or a leaf's value (the literal kinds as
   today); *4.3a*, the shapes' categories types over the tree, a shape a type, Core's
   `Expr` written `core.Expr` where both are seen (or renamed, if that reads badly).
   The migration is branch 1's HLD.
5. **The translator's structures** ([[B292]] 1 to 4). *Answer:* 5.1, the tree's
   sequence, the tables (scopes and names, the checker's `Ctx` and substitution) and
   the output; *5.2a*, persistent (a hash array mapped trie, a persistent vector), not
   mutation behind the language; *5.3a*, each host's own as the kernel's built-ins
   (Python's in its runtime, Rust's `im`), not Candy over primitives; *5.4a*, [[B69]]
   for the translator only, the library's structures [[B34]]'s to choose.
6. **How the kernel boots** ([[B269]] 6, [[B287]]). *Answer, as proposed:* from today's
   translator, a step at a time, each a `boot/NN`, as every change has been; it needn't
   build itself from nothing. A second root is [[B287]]'s, the Rust epic's.
7. **The order against Rust.** *Answer, as proposed:* this epic first, since 2b's small
   host pays off only then; a Rust target (Core to Rust) beside it stays possible.

## The triage

| Item | What | Where |
|---|---|---|
| [[B269]] a kernel and syntax extensions | the epic's idea | all |
| [[B292]] the translator's own data structures | its tables, trees, output | 2 |
| [[B69]] building a list is quadratic | for the translator | 2 |
| [[B257]] macros: one model of the two times | the syntax language; macro code gone | 3, 4 |
| [[B256]] a macro file or a module | gone with macro files (3a) | 4 |
| [[B253]] one word at several levels (done) | the shapes the syntax language's types | 1, 3 |
| [[B293]] the shapes' categories share the translator's names | the kernel's kinds named | 1, 3 |
| [[B268]] the macros a translator writes itself | `format` left the translator's, frozen | none |
| [[B295]] string templates | decided apart from the epic | after |
| [[B294]] rules read at start-up | 2c, kept for later | after |
