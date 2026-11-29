# Macros, the second pass (HLD)

**Status: accepted (2026-11-26), with the answers to its questions, as proposed (tasks
[[B248]] to [[B252]]); for branch `macros-2`. Epic: `python_complete.md` (its tenth
branch, re-planned 2026-11-25). After tag `numbers`.** What `host-macros` left of
the macro system: a macro that can expand into `import`, `import-macros` or `defmacro`,
by expanding and including a module's forms as one loop, in order ([[B224]], [[B44]]);
a template that can call the functions its macro file imports, wherever it is used
([[B46]]); `gensym`'s counter decided ([[B43]]); the expander reading each special form's
shape from `special.cdy`, not knowing them itself ([[B61]]); and the library beside the
translator decided ([[B64]]). It closes the epic's macro items.

## Where things stand

- **A fixed pipeline** (`cdyc.cdy`, `translate-modules`): read every module
  (`include.cdy`, `read-modules`: each `import` resolved, its module read, depth first,
  a cycle an error), then expand each module (`expand.cdy`, `expand-modules`: its
  `import-macros` loaded, its `defmacro`s collected, then every call expanded), then
  analyse. So nothing a macro returns can add a module or a macro: a macro that returns
  `(import util)` reaches `analyse`, which says `import is only allowed at top level`,
  and a returned `defmacro` likewise ([[B44]]). A returned top-level `do` is spliced,
  but not one holding those three (`splice-dos`).
- **A macro can be used above its `defmacro`,** since a file's `defmacro`s are all
  collected before any call is expanded (`pick-forms`).
- **Templates are hygienic for built-ins only** ([[macros.hygiene]], since
  `host-macros`): `core.cdy`'s `hygienic` qualifies a template's symbol that names a
  built-in value or a prelude value (`system.text`, `prelude.rest`). A name the macro's
  module defines or imports stays as written ([[B46]]), so:
  - a template that calls a function of a module its macro file imports needs the user
    to import that module too: `test_macros.cdy` writes `test.Test`, `test.Pass` and
    `test.Fail` qualified, and its users write `(import test ())`;
  - a template that calls the macro file's own helper (`form-text` in
    `test_macros.cdy`) compiles, but the helper is macro code, which runs only while
    translating: in the expansion it names nothing, or the user's own `form-text`.
- **`gensym`** ([[macros.gensym]], [[B43]]) is `(Sym (fresh-name prefix) NOWHERE)`
  (`form.cdy`), and `translator.fresh-name` a counter in the runtime
  (`primitives.py`, `_FRESH`), restarted each time macro code is loaded
  (`cdyc.cdy:183`, `restart-fresh-names`) so that a translation doesn't depend on what
  was translated before it. That is safe only because a module loads all its macros
  before it expands any call: with loads among the expansions, a restart would hand out
  `x__1` twice in one module.
- **The expander knows special forms' shapes** ([[B61]]): `expand-form` has its own
  list of which positions are expressions (`defn` after 3 items, `fn` after 2, a `let`
  binding's and a `match` clause's first item a name or pattern, `sig`, `deft`,
  `private`, `import`, `import-macros`, `quo` and `quasi` left whole). `special.cdy`
  declares a shape only for `import` (`(special import (ModName (Opt (List Name))))`,
  `syntax.cdy`), which `analyse` checks; every other special form is `analyse`'s own
  rule, in `core.cdy`.
- **The library beside the translator** ([[B64]]): since `stdlib` the library is 13
  files (`form.cdy` among them, which macro code imports), copied next to every
  translator (`self_host.py`, `copy_library`; `bin/py/`). A translator copied alone says
  so: `candy: the translator needs prelude.cdy next to it, in DIR`. `form.cdy` is no
  longer special: it is one library file among the others.
- **Only two files define macros:** `prelude_macros.cdy` (`cond`, `put`) and
  `test_macros.cdy` (`deftest`, `check`); the translator's own source uses only
  `cond` and `put`. Seven spec and test files define macros (`spec/50-macros.md` the
  most).

## Goals

- **Expand and include as one loop** ([[B224]]): a module's top-level forms expanded in
  order, one at a time, until each one's head is a special form; an `import` met then
  read at that point, an `import-macros` or a `defmacro` met then (written, or returned
  by a macro) giving its macros to the forms after it. So a macro can expand into an
  `import`, an `import-macros` or a `defmacro` ([[B44]]): a `(use-tests)` can be
  `(do (import test ()) (import-macros test_macros))`.
- **A template means the same wherever it is used** ([[B46]]): a name the macro's file
  imports from a program module is written qualified, and the module is imported where
  the expansion lands, qualified only; a template can't name its file's macro-time
  helpers, an error where the macro is defined.
- **`gensym` decided** ([[B43]]): its count restarted once per translation, a
  translation's one effect besides reading files, *lasting* (Question 4).
- **Each special form's shape declared** in `special.cdy` ([[B61]]), with categories
  enough to say which parts are expressions; `expand-form` reads them, and keeps no list
  of its own.
- **The library beside the translator, decided** ([[B64]]): a translator is its
  directory, *lasting* (Question 6).

## Not goals

- **Full hygiene** (Racket's scope sets, a template's binding renamed apart from the use
  site's): `gensym` stays the way to bind a fresh name; a template's free names are
  qualified, as Clojure's syntax-quote does (Question 5).
- **A macro that runs at the program's run time,** or one a program defines in a
  function: `defmacro` stays top-level.
- **Macro-time imports of program modules beyond what they are now**: macro code still
  imports the library and its own file's imports.
- **Faster expansion:** one form at a time keeps today's cost (each call crosses the
  bridge twice); measured, not optimised.
- **Reader macros** (`'x` for `(quo x)`, [[syntax.reserved]]): later.

## Proposal

### One loop: include and expand

`include.cdy`'s `add-module` and `expand.cdy`'s `expand-file` become one function over a
module's forms, `expand-module`, with the modules read so far, the Expander and the
module's macros so far as its state:

1. Take the next top-level form; while its head is a macro, replace it by its expansion.
2. A `do` is spliced: its forms go first in the queue ([[programs.top-do]]).
3. An `import` is resolved and its module read and expanded at that point (depth
   first, as `add-module` does now, the stack of modules being read catching a cycle);
   it is kept in the module's forms as now.
4. An `import-macros` is loaded (`load-file`, once per translation, [[B63]]); its
   macros are added for the forms after it.
5. A `defmacro` is analysed and loaded with the module's other `defmacro`s so far
   (`load-own`), and its macro added for the forms after it.
6. Anything else is expanded inside (`expand-form`, by its shape) and kept.

**Order matters for macros only** (Questions 2 and 3): a macro is usable below its
`defmacro` or `import-macros`, not above (Racket's and Clojure's rule: today's file-wide
collection goes); an import's names stay visible to the whole module, since analysis
comes after the module is expanded, as now. A module's import list (`Module`'s
`imports`) is the imports met, written or expanded.

A file's own `defmacro`s are loaded as a group when the first call of one is met,
again whenever another `defmacro` has come since (each load analyses the group so far,
so a macro can call the helpers defined above it in the file's macro code). A file with
no `defmacro`s loads nothing, as now.

### Hygiene for module names (Question 5)

`hygienic` (`core.cdy`) gets one more case: a template's symbol that the macro's module
imports from a **program module** (one a program can import: not a macro file, not a
declaration module that is the translator's) is written qualified, `test.Test`, the
module being where the name is defined. The expansion's module then imports it
implicitly, with no names unqualified (as `(import test ())` does), at the point the
expansion lands: so the one loop is what makes this possible. A template's symbol that
names a function the macro file defines (a helper, which runs only while translating) is
an error where the macro is defined: `form-text: a helper of test_macros, which runs
only while translating, can't be in a template; unquote its result`.

`test_macros.cdy` then imports `test` by name and writes `Test`, `Pass` and `Fail`
unqualified; a user of `deftest` no longer needs `(import test ())` for them (only for
`test.run`, which the user calls).

### gensym (Question 4)

The counter stays, restarted once per translation (in `translate-modules` and the
interpreter's entry points), not per load, since loads now come between expansions. It
is decided *lasting*: a translation's names are deterministic, from the program alone;
Common Lisp's `gensym` and Clojure's are counters too. The item closes as decided.

### Shapes (Question 7)

`syntax.cdy`'s categories grow to say what each part of a special form is:

| Category | Is | Expanded |
|---|---|---|
| `Name` | a symbol being defined or bound | no |
| `ModName` | a module path | no |
| `Type` | a type | no |
| `Pattern` | a name or a pattern (`match`, a `let` binding's) | no |
| `Expr` | an expression | yes |
| `Form` | a form taken as it is (`quo`; `quasi`'s, analysed by its rule) | no |
| `(List c)` | a parenthesised list of c's | its items, by `c` |
| `(Opt c)` | c, or nothing (only last) | by `c` |
| `(Rest c)` | the rest of the form, each a c (only last) | by `c` |
| `(Tup c ...)` | a parenthesised group, one of each (`(name init)`), as a tuple type | by each |

`special.cdy` declares each special form with its shape (`(special defn (Name (List
Name) Expr))`, `(special let ((List (Tup Pattern Expr)) Expr))`, `(special match (Expr
(Rest (Tup Pattern Expr))))`), and `expand-form` expands a special form's parts by
it: no list of its own. `analyse` keeps its own rules (and errors) for every form but
`import`, as now; a shape that a form doesn't fit is left to `analyse` to reject, so
the expander never gives a worse error than today. The shapes are *lasting*: the
declaration a second target, or an editor, reads.

### The library beside the translator (Question 6)

Decided *lasting*: a translator is its directory, the translated Python and the 13
library files beside it, as Python's standard library is beside its interpreter; the
error for a missing file stays. `bin/README.md` says so, and the item closes as decided.

## Pros and cons

- **For:** the epic's six macro items close; a macro can set up its users' imports; a
  template means one thing everywhere; the expander loses its own copy of the forms'
  syntax; the shapes are data a second target or an editor can read.
- **Against:** a macro above its `defmacro` becomes an error, which may break a spec or
  test file (step 3 counts them); `include` and `expand`, two files with clear jobs,
  become one loop with more state; implicit imports from expansions are a little
  magic, visible only in the expansion.

## Bootstrap

Each step changes the translator only inside, with no syntax its own source doesn't
already have: each is one commit and one `boot/NN` (from `boot/112`). The translator's
source uses `cond` and `put`, both from the prelude's macros, which every module gets
before its first form, so the one loop changes nothing for it.

## Steps

1. **Shapes** ([[B61]]): `syntax.cdy`'s new categories; every special form's shape in
   `special.cdy`; `expand-form` driven by them; [[macros.defmacro]] saying what is
   expanded (not a binding's name, a type or a quoted form), unchanged in effect; the
   editor grammar's test still passing.
   *Done (2026-11-26). As built:* `syntax.cdy`'s categories grow by `Type`, `Pattern`,
   `Expr`, `Form`, `(Tup c ...)` and `(Rest c)`; `special.cdy` declares all 20 special
   forms' shapes, read once into `include.cdy`'s `SHAPES` (`declared-shapes`), which
   `import`'s check uses too, instead of rereading `special.cdy` at each import.
   `expand-form` expands a special form's parts by its shape (`expand-by`,
   `expand-as`): `expand-after`, `expand-clauses` and its list of forms left whole are
   gone; where a form doesn't fit, the parts left over are expanded as expressions, as
   the old rules did with a malformed `let`. Unchanged in effect: the new `bin` translates
   `boot/111`'s source to `boot/111`'s `bin`, byte for byte. [[macros.defmacro]] says what
   is expanded, with an example of each. The step needs `old-library` staging, since
   the translator before can't read the new categories in `special.cdy` (as
   `collections` step 2 did with `system.cdy`). The group is named `Tup` (the owner, at
   step 1; proposed as `Group`), as `List` and `Rest` are named for their types: one of
   each category, as a tuple type is one of each type.
2. **gensym's count once per translation** ([[B43]]): the restart moved to the
   translation's entry points; [[macros.gensym]] says so, *lasting*.
   *Done (2026-11-26). As built:* `cdyc.cdy`'s `expander`, made once per translation
   (`program-tops`, for the translator and the interpreter alike, and
   `load-macro-code`), restarts the count first; `load-macro-tops` no longer does.
   [[macros.gensym]] says the count is the translation's, *lasting*. Checked: a program
   whose own `defmacro` and imported macro file both call `gensym` gets `x__1` to
   `x__4`, the same on both implementations, and the same output translated twice in
   one process. The step's commit carries step 1's `STAGING` entry
   (`script/bootstrap.py`).
3. **One loop** ([[B224]], [[B44]]): `expand-module`; a macro above its `defmacro` an
   error; a macro that expands into `import`, `import-macros` or `defmacro`, with
   examples in [[macros.defmacro]] and [[programs.import]]; [[programs.top-do]]'s
   exception gone.
   *Done (2026-11-26). As built:* `expand.cdy`'s `read-program` and `read-text`
   (`expand-module`, `run-module`, and a `run-pass` loop over a `Pass`, the module's
   state: its forms left and kept, its imports, macro imports, own macros, macros,
   defmacros, and the program's `Reading`); `include.cdy` keeps only finding what an
   import names (its `read-modules`, `add-module` and the rest are gone), and `cdyc.cdy`
   reads a program with it (`translate-ready`, `interpret-ready`), a macro file too
   (`load-macro-file` runs `run-module` as a macro file's: its defmacros collected, not
   loaded, the modules macro code always has read already). A program's own defmacros are
   loaded as a group before the next other form, again when another has come since. A
   macro used above its `defmacro` or `import-macros` is an error, found once the module
   is read (`no-stray-calls`, by the shapes): `twice: a macro is used only below the
   defmacro or import-macros that makes it one`; one spec example did, none of the test
   programs. Examples: a macro that defines a macro, one that imports (`use-math`), and
   B224's `(use-tests)`. The translator's time is unchanged (1.44 to 1.46 s); the spec's,
   about 7% more (12.9 s for six files, against 12.1 s on `boot/113`). A `format` hole is
   still expanded with the module's final macros, above its `defmacro` too (holes are read
   in analyse, *for now*: [[B16]]).
4. **Hygiene for module names** ([[B46]]): `hygienic`'s new case, the implicit import,
   the error for a helper in a template; `test_macros.cdy` written so; [[macros.hygiene]]
   and [[library.test]].
   *Done (2026-11-27). As built:* in macro code, `hygienic` writes a name of a module the
   macro's module imports by name (or of its own, a program module's) marked,
   `__test.Test`, which no program can write (`Scope`'s `marks`, `marks-of`;
   `module-name`); expand.cdy writes a kept form's marked names plain (`kept-form`,
   `unmarked`) and imports each module they name, with no names unqualified, unless the
   module imports it already (`with-use`, through `MacroFile`'s new `uses`, the program
   modules a macro file reads). A macro file's own function in a template is an error
   where the macro is defined: `helper: a helper of bad, which runs only while
   translating, can't be in a template; unquote its result` (`test_self_host.py`'s
   `test_macro_file_errors`). `test_macros.cdy` imports `test (Test Pass Fail)` and writes
   them plain; [[library.test]] has an example with no `(import test ())`. A type's and a
   variant's names are now qualified as a value's are, which the HLD's text implied. The
   translator's time: 1.49 s (1.45 before).
5. **Docs:** the library beside the translator decided ([[B64]], `bin/README.md`);
   CLAUDE.md, the epic's tenth branch *done*; "Looking back".
   *Done (2026-11-28). As built:* `bin/README.md` lists the 13 library files by what
   reads them, and says a translator is its directory, *lasting*; CLAUDE.md's history,
   macros and `bin`; the epic's tenth branch *done*, its six items done in its table;
   "Looking back", below. With the owner's go, [[B253]] too: `spec/README.md`, "Terms
   and types", the flattened table, a word a term or a type in two worlds.

## Looking back

What the branch taught, and what a later one will meet again:

- **Reading in order makes a macro a definition with a place.** A function can be used
  above its `defn`, a macro now only below its `defmacro`: the loop that lets a macro
  write an `import` is the one that reads forms in order. Only one spec example broke,
  and no test program; `format`'s holes, read in analyse, still see the whole module's
  macros ([[B16]]), which `format` as a macro would mend.
- **A name that crosses worlds needs to say which one.** A template is written in the
  macro file's world and lands in its user's; the mark, `__test.Test`, carries the
  module through expansion, which no program can write, and the import comes with it.
  The cost was small: 1.45 to 1.49 s translating the translator.
- **A file's functions live on one side of translation.** A macro file's `defn`s run
  only while translating, a program file's only at run time, so each is an error on the
  other side: a mirror the owner's questions found, with where hygiene's line falls
  ([[B254]], [[B255]], [[B256]]). Asking where a rule's line is finds its edges, as an
  example on both implementations did in `numbers`.
- **One word at two levels is a thing to explain once.** `Tup` for a shape's fixed group
  made `List`, `Tup` and `Rest` mean one arrangement as terms and as types, over a
  program's values and over forms ([[B253]]); `spec/README.md` says it, once.
- **mypy types a fold's start by its shape** ([[B184]]), again: a literal `map.empty`
  failed T2's `mypy --strict`, mended with a typed parameter, as before.

## Questions

1. **Scope:** the six items, with the one loop (proposed); or the one loop left for
   later and [[B44]] a better error only (smaller, but [[B46]]'s implicit import needs
   the loop).
   *Answer (2026-11-26, the owner): as proposed.*
2. **A macro above its `defmacro`:** an error, as in Racket and Clojure (proposed); or
   still allowed, by collecting a file's `defmacro`s first (keeps today's rule, but a
   returned `defmacro` would then be the only one that is positional).
   *Answer (2026-11-26, the owner): as proposed.*
3. **An import's names:** visible to the whole module, as now (proposed); or only to the
   forms below the import (Racket's rule for macros, not for names in Candy, whose
   analysis is after expansion).
   *Answer (2026-11-26, the owner): as proposed.*
4. **`gensym`:** a counter restarted once per translation, decided *lasting* (proposed);
   or a supply passed through the interpreter to each macro call (pure, but every call
   of macro code would carry and return it).
   *Answer (2026-11-26, the owner): as proposed.*
5. **Hygiene for module names:** a template's imported names qualified, their module
   imported where the expansion lands, a macro-time helper in a template an error
   (proposed); or macro files' helpers emitted into the program too, so a template can
   call them (they would then have to be ordinary code, checked twice).
   *Answer (2026-11-26, the owner): as proposed.*
6. **The library:** beside the translator, *lasting* (proposed); or embedded in the
   translated translator as text, so one file is a whole translator (a 13-file string
   table in `cdy_translator.py`, rebuilt with it).
   *Answer (2026-11-26, the owner): as proposed.*
7. **Shapes:** the categories in the table, declared for every special form, read by
   the expander only (proposed); or read by `analyse` too, its errors written from them
   (as `import`'s are), a larger change to `core.cdy`.
   *Answer (2026-11-26, the owner): as proposed.*
