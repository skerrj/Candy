# The kernel's tree (HLD)

**Status: done (2026-12-07), accepted (2026-12-07) with the answers to its questions, as
proposed (tasks [[B296]] to [[B299]]); branch `kernel-tree`. Epic:
`byot.md` (its first branch). After tag `translator-depth`.** The translator reads a
program into a tree of the kernel's own, its children a sequence of the kernel's own,
not the library's `List`; each node keeps its position and the comments before it; the
front end works on it. The epic's answers 4.1a, 4.2 and 4.3a (`byot.md`, "Questions").

## Where things stand

- **The tree is `Form`** (`src/cdy/form.cdy`), a sum of ten variants, each with its
  position last: `Sym`, `Lst` (its items a `(List Form)`, the library's), `Txt`, and a
  literal for each number size, `Char` and `Bool`. With it, `Pos` and `NOWHERE`, and a
  few helpers: `sym-name`, `list-items`, `form-pos`, `pos-text`, `gensym`.
- **Who uses it:** about 420 mentions of `Form` and its variants, nearly all in the
  front end: `expand.cdy` (155), `core.cdy`'s analysis (147), the macro bridge
  `interp_macros.cdy` (51), `read.cdy` (23), `syntax.cdy` (12), `include.cdy` (9); the
  macro files (`prelude_macros.cdy`, `test_macros.cdy`) about 20. Past analysis, Core
  has its own nodes: `check.cdy`, `elaborate.cdy`, `lower.cdy` and `py_emit.cdy` see a
  `Form` only for a position (`Pos`, which stays).
- **A list form's items** are taken apart with the library's list operations, `len`,
  `at`, `map`, `fold`, `slice` and the rest, about 100 `list-items` and `Lst` sites
  (`core.cdy` 53, `expand.cdy` 35).
- **Comments are dropped** by the reader (`read.cdy`, "whitespace and comments").
- **Macro code works on `Form` too:** a `defmacro`'s parameters and result are `Form`s,
  values of the interpreter's (`interp_macros.cdy`'s `form-value`, `value-form`), and
  macro files take them apart by pattern (`(Lst items _)`). Macros go in branch 4.

## Goals

- **A node type of the kernel's**, `Node`, with a kind, a position, the comments before
  it, and its children or a leaf's value (answer 4.2).
- **A sequence of the kernel's**, `Seq`, for a node's children and the front end's own
  lists of nodes (answer 4.1a): declared by the kernel, a host type each host gives.
  On Python, in this branch, a tuple, as `List` is: the type is apart, the structure
  the same, so branch 2 can change it (a persistent vector) without touching a pass.
- **The front end on them:** the reader makes `Node`s; `syntax.cdy`, `include.cdy`,
  `expand.cdy` and `core.cdy`'s analysis take them apart; nothing in the front end
  uses the library's `List` for a node's children.
- **Macros unchanged:** a `defmacro` still takes and gives `Form`s; the bridge converts
  at the call, `Node` to `Form` and back, *for now*, till branch 4 takes macros out.

## Not goals

- **The tables and the checker's state** (branch 2: [[B292]], [[B69]]).
- **Core onto `Seq`:** Core's nodes (`core.cdy`'s `Expr`, a `Call`'s arguments) keep the
  library's `List`; whether they move is branch 2's question, with the tables.
- **The shapes as types** (answer 4.3a's other half): the syntax language's, branch 3;
  this branch names the tree (Question 4).
- **A formatter or anything that prints comments:** the tree keeps them, nothing reads
  them yet ("After the epic").

## Proposal

### Two modules, named by their type (Question 1, answered)

"Kernel" names the layer, in the docs; the code's modules are named by their type, as
the library's are (`string.len`, `map.at`): `seq` and `node`.

**`seq`,** a declaration module, as `translator.cdy` is: the translator and its tools
import it, a program sees it only if it imports it, and a host gives what it declares
(`doc/porting.md`, section 5). As a declaration module it is always the library's, so
the name `seq` is taken: a program can't have a `seq.cdy` of its own (and the library's
sequence interface, [[B34]], is `Collection`, not `seq`). Written qualified, by
convention with no names unqualified, `(import seq ())`:

```candy
;; A sequence of the kernel's: a node's children, the front end's lists of nodes.
(deft (Seq a))
(sig empty (Seq a))
(sig from (Fn ((List a)) (Seq a)))         ; where the front end meets a list
(sig len (Fn ((Seq a)) Int))
(sig at (Fn ((Seq a) Int) a))
(sig map (Fn ((Fn (a) b) (Seq a)) (Seq b)))
;; ... the operations the front end uses on a list of forms
```

So `(seq.len items)`, `(seq.map f items)`, `(seq.at items 0)`.

Its operations are the ones the front end calls on a form's items today, no more:
about a dozen (`len`, `at`, `map`, `filter`, `fold`, `map-acc`, `slice`, `drop`, `take`,
`any`, `++`, `zip`), counted in step 1. On Python each is spelled as the list's same
primitive, since a `Seq` is a tuple. The interpreter's table leaves them out, as it
leaves `translator`'s: no program it runs sees a node, and macro code sees `Form`s
(Question 5).

### The node

**`node`,** an ordinary module of the translator's, plain Candy (as `form.cdy` is), so
it reserves no name: a program may have its own `node.cdy`.

```candy
;; Where a node starts (unchanged): its file, line and column; line 0 is nowhere.
(deft Pos ((file String) (line Int) (col Int)))

;; A node of a program as read: its kind and value, its position, and the comments
;; written just before it (each `;` line, its text without the `;`s), last.
(deft Node
  (Sym ((name String) (pos Pos) (notes (Seq String))))
  (Group ((items (Seq Node)) (pos Pos) (notes (Seq String))))
  (Txt ((val String) (pos Pos) (notes (Seq String))))
  (IntLit ((val Int) (pos Pos) (notes (Seq String))))
  ...)
```

- **The kinds as today's** (Question 2): a symbol, a parenthesised group, a string, a
  literal of each size; `Lst` renamed `Group`, since its items are no longer a list.
- **Comments** (Question 3): the `;` lines just before a node, kept on it; those before
  a closing `)`, on the group as its trailing ones; a file's last ones, on nothing
  (lost, *for now*). Most nodes have none, an empty `Seq`.
- **Helpers** move with it, named for the module: `node.name` (`sym-name`),
  `node.items` (`list-items`), `node.pos` (`form-pos`), `node.notes`, `pos-text` and
  `NOWHERE`; `gensym` stays macro code's (`form.cdy`).

### `Form` and macros, till branch 4

`form.cdy` keeps `Form` for macro code only: the bridge (`interp_macros.cdy`) turns a
`Node` into a `Form` value when a macro is called (its comments dropped), and the
`Form` it returns into a `Node` (no comments). So no macro file, test program or spec
example of a macro changes, and branch 4 takes `Form` out with macros.

### Where `Seq` stops

`Seq` is the tree's: a group's items, and the front end's sequences of nodes. What the
front end makes from the tree stays the library's `List`, *for now*: Core (a call's
`Expr`s, a `match`'s patterns, a type's arguments), the shapes (`Syntax`, from
`special.cdy`) and the tables (names, type variables, macros, an import's names). So a
`seq.map` over nodes whose result goes there ends in `seq.to-list`, and a sequence of
nodes built in place starts with `seq.from`, at the boundary. Core is read by the
checker, `elaborate`, `lower`, the interpreter and each backend, so moving it is a
branch's work; the epic's branch 2 moves these onto the kernel's structures, with the
tables (`doc/hl_rqmt/byot.md`, "The branches"), before its exit test's second condition
(no library `List` or `Map` in the kernel) is checked. (Decided 2026-12-07, in step 3.)
*Closed by `kernel-structures` (2026-12-09, `kernel_structures.md`, steps 3 and 4):*
Core, the shapes and the tables are the kernel's now; a library `List` is met only at
the `string` module, the macro bridge, `main`'s arguments and the interpreter.

### What moves

| File | What changes |
|---|---|
| `read.cdy` | makes `Node`s, comments kept |
| `syntax.cdy` | a shape checked against a `Node` |
| `include.cdy`, `expand.cdy` | modules' forms, imports, expansion on `Node`s; a template (`quasi`) builds `Node`s |
| `core.cdy` | analysis takes `Node`s apart; Core unchanged |
| `interp_macros.cdy` | the bridge: `Node` to a `Form` value and back |
| `cdyc.cdy`, `spec_runner.cdy` | what they read |

Each site moves as the translator's loops moved in `collections-2`: mechanically, a
file at a time, the tests passing after each.

## Pros and cons

- **For:** the front end no longer shares a type with the library, so branch 2 can
  change `Seq` alone, and B34's `Collection` can change `List` alone; comments are kept
  for the tools after the epic; macros don't notice.
- **Against:** about 500 sites edited, for no change a program can see; a conversion at
  each macro call (the bridge already converts, `Form` to a value: one more step), till
  branch 4.
- **Why now:** first in the epic, since branches 2 to 4 work on this tree.

## Bootstrap

`seq.cdy` is a new declaration module, with its spellings: copied beside `bin` before
T1 is built, as `translator.cdy`'s new built-ins were (`translator-depth` step 2); no
staging expected. Each step after is the translator's own code, an ordinary step.

## Steps

1. **[[B296]] `seq`:** `seq.cdy`, `Seq` and its operations, declared, spelled
   (`spelling.py`), counted in `doc/porting.md` (a host's part grows); a test of each.
   *Why a sequence of its own* (the epic's motivation, [[B269]], [[B292]]): today the
   translator reads a program into the library's own `List`, so the library and the
   translator are tied. `core.cdy`, finding a form's head:

   ```candy
   (match form ((Lst items _) (if (> (len items) 0) (sym-name (at items 0)) "")) ...)
   ```

   `items` is a `(List Form)`: `len` and `at` are the library's. If the library changes
   `List` (a `Collection` interface, [[B34]]; a persistent vector; `at` renamed or
   taking a `Maybe`), this line, and about 1200 like it across the passes, change with
   it; and if the translator needs its lists faster (a cond of 5000 clauses, 7.9 GB,
   [[B69]]), changing `List` changes every program's. With the kernel's own:

   ```candy
   (match node ((Group items _ _) (if (> (seq.len items) 0) (node.name (seq.at items 0)) "")) ...)
   ```

   `items` is a `(Seq Node)`: the library may redesign `List` without touching this
   line, and branch 2 may make `Seq` a persistent vector without touching a program.
   Same operations, same names, apart.
   *Done. As built:* `src/cdy/seq.cdy`, `(deft (Seq a))` and 18 operations: `empty`,
   `from` (a list to a `Seq`), `to-list` (back, where the front end hands one to the
   library or to Core; not `list`, the name of a library module), `append`, `len`,
   `at`, `slice`, `take`, `drop`, `reverse`, `zip`, `map`, `filter`, `fold`, `map-acc`,
   `any`, `all`, `find-index`. On Python a tuple, `from` and `to-list` `tuple(...)`, the
   rest the list's own primitives, `append` the `+` that `++` is (`spelling.py`'s `SEQ`).
   Like `translator`'s, its built-ins are the translator's, not the language's: the
   interpreter's table and `library.builtins`' index leave them out
   (`is-interpreted`, `declared_builtins`). `self_host.py`'s library list has it.
   `test_seq` runs each operation, translated and `mypy --strict`-clean, its type
   written qualified (`(seq.Seq String)`) and imported unqualified (`(import seq
   (Seq))`). `doc/porting.md`: a paragraph in section 5, `seq`'s 18 built-ins and its
   type counted, the spellings 125.
   *Found and fixed:* a declaration module's generic type wasn't exported:
   `declared-names` (`core.cdy`) took a declaration's name as its second item's, a
   name for `(deft HostFn)` but a list for `(deft (Seq a))`, so `(import seq (Seq))`
   said "seq doesn't define Seq" and a written `seq.Seq` was a type of its own, not the
   built-ins'. Now `declared-name-of` takes the list's head. No generic host type had
   been declared before.
   *For step 2:* `Seq` is a host type ([[types.host]]), which can't be compared or
   shown, so neither can a `Node` that holds one; the front end doesn't compare or
   show a form today (a type error would say where), and macro code sees `Form`s.
   Bootstrap: the new library copied beside `bin` first; `bin` rebuilt; no staging.
2. **[[B297]] `node` and the reader:** `node.cdy`, `Node` and its helpers; `read.cdy`
   makes `Node`s, comments kept; tests of where comments land.
   *Done. As built:* `src/cdy/node.cdy`: `Node`, ten variants as `Form`'s (`Lst` named
   `Group`), each with `notes`, a `(Seq String)`, last; a `Group` has `end-notes` too,
   the comments before its `)` (the draft put both in one field). Helpers `node.name`,
   `node.items`, `node.pos`, `node.notes`, `node.with-notes`, and `node.to-form`, a
   node as a `Form`, its notes dropped. `Pos`, `NOWHERE` and `pos-text` stay in
   `form.cdy` for now (macro code reads that file), imported by name. `node.cdy` is the
   translator's own, not the library's: not copied beside `bin`.
   `read.cdy` makes `Node`s: `read-nodes` (a file's, as a `(Seq Node)`); `skip-notes`
   collects the comment lines on the way to each node (a line's text, its `;`s and one
   space gone), which become its notes, or, before a `)`, its group's end-notes; those
   after a file's last node are dropped ([[B300]]). `skip` is gone. The front end still
   reads `Form`s: `read-forms`, `read-source` and `read-hole` give the nodes as Forms
   (`forms-of`), till step 3.
   *What the rule does with a line's end:* a comment after a node on its line (`42 ;
   why`) comes before the next node, so it is the next node's note. A formatter would
   want it on the line's node; left for when one is written ("After the epic").
   Tests (`tst/py_cdy/test_kernel.py`, new; `test_seq` moved there with them, as
   `test_self_host.py` passed pylint's 1000 lines): where the notes land, and that the
   forms read are as before.
   *Found:* [[B301]], a name bound in a pattern can't be an import's unlisted name
   (`read.cdy`'s locals named `notes` met `node.notes`; renamed `ns`); a defect, its
   repro a strict expected failure, left for later.
   Bootstrap: an ordinary step, `bin` rebuilt.
3. **[[B298]] The front end:** `syntax.cdy`, `include.cdy`, `expand.cdy`, `core.cdy`'s
   analysis, `cdyc.cdy` and `spec_runner.cdy` onto `Node` and `Seq`; the bridge converting
   at a macro's call. No `(List Form)` left in the front end, checked by a test.
   *Done. As built:* two commits. First [[B301]]'s fix, its own bootstrap step: this step
   binds `items`, `name` and `pos` in patterns, which `node` defines, and the old
   translator rejected that. Then the conversion, `read`, `syntax`, `include`, `expand`,
   `core` and `cdyc` (about 600 sites; `core.cdy` 340 `seq.` calls, `expand.cdy` 200),
   mostly by script and the type checker: `Form` to `Node`, `Lst` to `Group`, a
   constructor given its notes, then each list operation the checker said was on a
   `Seq` made `seq`'s (`rest` is `seq.drop 1`, `++` `seq.append`). Then by hand: a
   `seq.map` whose result belongs to Core or to a table (types, `Expr`s, names) ends in
   `seq.to-list`, so Core, `Syntax` shapes and the tables keep `List`; a list built in
   place (`(List form)`) starts with `seq.from`.
   - The reader's entries renamed for what they give: `read-nodes` (was `read-source`),
     `read-text-nodes` (was `read-forms`, no positions), `read-hole`; `forms-of` gone.
   - `seq.concat` added (19 operations, the spellings 126): `expand.cdy`'s stray-call
     search concatenates a `Seq` of them.
   - The bridge is `expand.cdy`'s `expand-call`, not `interp_macros.cdy`: a macro's
     function stays `(Fn ((List form.Form)) form.Form)` (`Macro`, the `Expander`'s
     `load-own`, `cdyc.cdy`'s runner), and its call crosses `node.to-form` in,
     `node.from-form` out (notes dropped). `interp_macros.cdy` and `spec_runner.cdy`
     unchanged.
   - Core's `Lit` keeps a `form.Form` (a literal node as `node.to-form` makes it), which
     the checker, the interpreter and the backends read: Core unchanged, as proposed.
   - `test_front_end_reads_nodes` (`test_kernel.py`): no bare `Form` or `(List Node)` in
     the front end's code, `form.Form` only in `cdyc`, `core` and `expand` (the bridge
     and `Lit`). The reader's tests moved to the new names.
   - Same speed: the full tests take as long as before (about 106 s).
4. **[[B299]] Docs:** CLAUDE.md, `doc/porting.md`, `spec/README.md`'s "Terms and types"
   (the tree), the epic's *Done* note, "Looking back".
   *Done. As built:* CLAUDE.md (`node.cdy` and `seq.cdy` in the code's list, the
   branch's history, a node's `Pos`, the macro bridge); `doc/porting.md` had `seq`
   since step 1 (its count 19 since step 3); `spec/README.md`'s "Terms and types", a
   paragraph on the tree, the names left to [[B293]]; `byot.md`'s branch 1 *Done*.

## Looking back

What the branch taught, and what a later one will meet again:

- **The type checker is the refactoring tool.** About 600 sites moved by three small
  scripts driven by its errors (each gives the argument's line and column, so the call
  around it can be found and rewritten), then about 50 by hand. Reporting every type
  error at once ([[checking.errors]], since `porting-surface`) made each round one run.
- **A type apart shows its boundary.** Making the tree's sequence a type of its own
  marked every place the front end hands something on: 26 `seq.to-list`s and 27
  `seq.from`s, which branch 2 now has as its list ("Where `Seq` stops").
- **A rename finds the defects a name hid.** `node`'s `items`, `name` and `pos` met
  [[B301]], a pattern's name looked up as if a variant; it needed a bootstrap step of
  its own before the conversion, since the old translator couldn't read the new code.
  So did a declaration module's generic type (step 1): nothing had declared one.
- **A script edits strings and comments too.** `Form` meant macro code's in 13
  comments and strings (a shape's category `Form`, a macro's type); they were put back
  by hand. Scope a rename to code.
- **A host type can't be compared or shown,** so neither can a `Node`. The front end
  never did either to a form; a later tool that prints a tree will need its own printer.
- **Left open:** [[B300]] (a file's last comments), [[B293]] (the categories' names,
  branch 3), a line's end comment taken as the next node's (for a formatter).

## Questions

1. **The modules' names.** *Answer (the owner, 2026-12-06): `seq` and `node`*, named by
   their type as the library's modules are; not `kernel` (`kernel.len` reads as the
   kernel's length) nor `kst` (an abbreviation to learn). `seq` is a declaration
   module, so its name is reserved; `node` is plain Candy and reserves none.
2. **The node's kinds.** *Answer (accepted, as proposed): today's*, `Sym`, `Group`,
   `Txt` and a literal of each size, `Lst` renamed `Group` for its `Seq`; not one `Lit`.
3. **Comments.** *Answer (as proposed):* the `;` lines just before a node, on it, and
   those before a `)`, on its group; a file's last ones dropped, *for now* ([[B300]]).
4. **The shapes as types** (4.3a). *Answer (as proposed): in branch 3*, with the syntax
   language; this branch names the tree, `Node` and its kinds, and the categories
   `Name`, `Expr`, `Pattern` and `Type` stay `special.cdy`'s words till then ([[B293]]).
5. **Macro code.** *Answer (as proposed): keeps `Form`*, the bridge converting at a
   macro's call, *for now*, till branch 4 takes macros out ([[B257]]); nothing a macro
   writes changes.
6. **The branch's name.** *Answer: `kernel-tree`.*
