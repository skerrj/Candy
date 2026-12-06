# The porting surface, and the epic's exit test (HLD)

**Status: done (2026-12-05), accepted (2026-12-04) with the answers to its questions, as
proposed (tasks [[B279]] to [[B285]]); branch `porting-surface`. Epic:
`python_complete.md` (its thirteenth and last branch). After tag `interfaces`.** What a
new target or host must supply, written down in one place and specified; the per-target
files in a layout a second target fills in; mypy kept as the Python target's own checker,
run as an option ([[B125]]); and the exit test checked: every open item in the groups
*borrowed semantics*, *static types* and *macros on the host* fixed or decided *lasting*.
Then the epic is *done*.

## Where things stand

The exit test (`python_complete.md`, "Goals"), condition by condition:

1. **The spec runs on two implementations, with the same output.** Done since
   `interpreter`: every `run` and `panic` example and every test program run on the
   Python target and on the interpreter (`test_spec.py`, `test_self_host.py`).
2. **No open item in the S, T or M groups.** Nine are open:

   | Item | Group | What |
   |---|---|---|
   | [[B18]] `Any` turns checking off | T | the translator and the library write no `Any` now (`interfaces`); one test program does ([[B79]]) |
   | [[B34]] no `Collection` interface | T | left for the kernel by `interfaces` ([[B269]]) |
   | [[B134]] translation stops at the first type error | T | the checker collects errors; the driver stops at the first |
   | [[B266]] an operator as a value takes two arguments | T | `(the (Fn (Int Int Int) Int) +)` is an error |
   | [[B37]] only self tail calls are loops | S | the depth of other recursion is an implementation's (`expr.tail-calls`, *for now*) |
   | [[B246]] `=` on a structure holding not a number | S | `(= (List math.NAN) (List math.NAN))` is `true`, by Python's rule |
   | [[B254]] a template's prelude types aren't qualified | M | a defect |
   | [[B255]] a file's `defmacro` calling its own function | M | a defect: the message |
   | [[B278]] a `translator` built-in on the interpreter | M | a defect: an internal error a program reaches |

3. **The porting surface is written down, specified and small.** Specified, rule by
   rule: each built-in has its `library.*` rule (since `library-layers`). Not written
   down in one place: what a target supplies is spread over `special.cdy`, five
   declaration modules, `spelling.py`, `primitives.py`, `interp_builtins.cdy` and the
   backend (`lower.cdy`, `emit.cdy`). Its size today:

   | Part | What a target supplies | Count |
   |---|---|---|
   | special forms (`special.cdy`) | a backend for each | 23 |
   | `system.cdy` | each built-in, typed | 55 sigs, 12 types, 6 interfaces |
   | `math`, `string`, `map` | their built-ins (each module's Candy is free) | 9, 21, 10 sigs (10 defns of Candy) |
   | `translator.cdy` | the translator's own, on its host | 9 sigs, 1 type |
   | the Python runtime | a spelling each (`spelling.py`), and the functions (`primitives.py`) | 104 spellings, 115 functions, 914 lines |
   | the interpreter | its table (`interp_builtins.cdy`) | 77 |

4. **What only one target has is in its extension modules.** Mostly: `translator.cdy`
   is a declaration module only the translator imports (`library-layers`). What isn't:
   Python's names in code every target shares, `translator.py-spellings` and
   `emit.cdy`, which sits with the front end in `src/cdy/`; and `src/cdy_rt/`, the
   Python runtime, in no target's directory.

## Goals

- **One document of the porting surface:** what a target, and a host, must supply,
  part by part, with each part's rule or file; the counts above, checked by a test so
  they can't drift.
- **A layout a second target fills in:** the target in each target's path
  (`src/runtime/py/`, as `bin/py/`), the shared front end in one place (Question 3).
- **mypy as the Python target's checker,** run by the driver when asked (`--check`),
  and by the tests through it ([[B125]], Question 4).
- **The exit test's condition 2,** each of the nine fixed or decided *lasting*.
- **The epic *done*:** its HLD's status, "Looking back", CLAUDE.md.

## Not goals

- **A second target.** The point is that one could start; Rust is the next epic.
- **A smaller surface by moving built-ins into Candy.** `with-default` and the list
  set moved in earlier branches; what is left is the host's leaf work. A built-in that
  could be Candy, found while writing the document, is an item.
- **The P group** (Python's own limits, [[B29]], [[B113]], [[B114]], [[B55]]...): they
  stay, the Python target's, written down as such in the porting document.

## Proposal

### The porting document (Question 1)

`doc/porting.md`, a reference (not an HLD): for a **target**, the special forms its
backend writes (from Core after `elaborate`), the declared built-ins its runtime gives,
each with its rule, and how the Python target does each (`lower.cdy`, `emit.cdy`,
`spelling.py`, `primitives.py`); for a **host**, what the translator itself needs
(`translator.cdy`'s nine, the library beside it, *lasting*) and the interpreter's table;
the optional checker. `test_doc_links.py` checks its counts against the files.

### The open items (Question 2)

- **[[B18]] `Any`:** decided *lasting*: the gradual escape hatch, which the spec keeps
  ([[checking.any]]) for code that can't be typed yet; no built-in is typed with it, and
  a test checks that (`system.cdy` and the other declaration modules). [[B79]]'s test
  program is rewritten with a sum for its forms, so only the spec's `Any` examples use
  it.
- **[[B34]] `Collection`:** decided *lasting* for this design: each collection has its
  own operations (`string.len`, `map.size`), as Elm's and Gleam's do. A shared interface
  is an idea under the kernel ([[B269]]); the item becomes an `idea`.
- **[[B134]] every type error:** fixed: the checker goes on after an error, the failed
  node `Any` so one mistake doesn't cascade, and the driver prints every message.
- **[[B266]] an operator's arity:** fixed: each operator as a value is an n-ary function
  (the runtime's, and the interpreter's), so it takes as many as the type expected asks.
- **[[B37]] tail calls:** decided *lasting*: a self tail call in a `defn` is a loop on
  every target; any other call's depth is an implementation's. The interpreter's loops
  for every tail call stay, allowed and not required. Rust has no general tail calls
  either.
- **[[B246]] not a number in a structure:** decided *lasting*: `=` on a structure takes
  an item as equal to itself first (Java's `Double.equals`, Python's containers), so
  `(= (List math.NAN) (List math.NAN))` is `true`, and the two floats alone are not
  equal. Both implementations do this already; the spec says so.
- **[[B254]], [[B255]], [[B278]]:** fixed. [[B278]]: a program run on the interpreter
  that uses a `translator` built-in it hasn't got is an error with a position, at the
  front end.

### The layout (Question 3)

The target in the path, the package's name the same for every target, as `bin/<target>/`
already is:

```text
bin/py/cdy_translator.py      the checked-in translators, a directory per target
src/runtime/py/cdy_rt/        the Python runtime: spelling.py, primitives.py
src/runtime/rs/cdy_rt/        later: a Rust crate, the same name
```

`src/cdy_rt/` moves to `src/runtime/py/cdy_rt/`, and its tests, `tst/cdy_rt/`, to
`tst/runtime/py/`. Generated code imports `cdy_rt` on every target (`import
cdy_rt.primitives`, a Rust `use cdy_rt::...`), so the translator and every generated
program are unchanged, and the move needs no bootstrap staging: what changes is
`pyproject.toml`'s package path (and a reinstall), `script/bootstrap.py`'s `old-runtime`
staging (the runtime's path by commit: `src/cdy_rt` before the move), and the docs.
Besides: `emit.cdy` becomes `py_emit.cdy`, since `import` finds a module beside its
importer or in the library, not under a path, and `translator.py-spellings` becomes
`translator.spellings`; `lower.cdy` stays shared, its IR a statement language a second
target could read too. `src/py_cdy/` is the Python *host's* driver, not a target's: its
name stays, and the porting document says which is which.

### mypy (Question 4)

The driver's `--check` runs the target's checker on what it wrote, `mypy --strict` for
Python ([[B125]]); `main.py` passes it through; the tests call it instead of mypy by
hand, and check a spec file's programs in one run ([[B75]]). mypy stays, as the check
that `emit` writes well-typed Python, which neither Candy's checker nor the interpreter
can see.

## Pros and cons

- **For:** the epic ends with a list a second target can work through, and with no
  *for now* in the groups the exit test names; the decisions are each one line in the
  spec. The fixes are small.
- **Against:** the renames (Question 3) are churn for a target that doesn't exist yet
  (the runtime's move is plumbing only; `emit.cdy`'s and `py-spellings`' change what the
  translator reads); and four of the nine items are decided, not fixed.

## Bootstrap

The runtime's move needs no staging: generated code and the translator import `cdy_rt`
as before, and only `old-runtime` staging learns the runtime's path by commit. Renaming
`py-spellings` changes a built-in the translator before reads, so it is staged, or two
steps, as `interfaces` step 5 was (`old-both`); `emit.cdy`'s rename is an ordinary step.
The rest changes the translator as ordinary steps do.

## Steps

1. **[[B279]] The defects:** [[B254]], [[B255]], [[B278]].
   *As built:* a template qualifies a prelude type or variant too (`prelude.Some`;
   `is-prelude-name`), so a file's own `Some` doesn't change a template's. A file's own
   `defmacro`s are analysed with its run-time names read so far, each "defined" by a
   marker no module's stem can be (`RUN_TIME`), so a call of one says why it can't be
   (two spec rows said `unknown name`). On the interpreter, a use of a `translator`
   built-in the interpreter hasn't got, in a program's own code, is an error at the use,
   before it runs (`uninterpreted`), the translator's own `catch-panic` not counted; a
   program runs with macro code's table, so `fresh-name` (`gensym`'s) runs. Tested in
   `test_interp.py`, since a `candy errors` example is checked by translating.
2. **[[B280]] Every type error** ([[B134]]) and **an operator's arity** ([[B266]]).
   *As built:* the checker collected its errors already; `type-check` now fails with
   them all, a line each, in the order found. Where two types don't unify, what neither
   had solved is solved as `Any` (`given-up`), so a mistake isn't reported again where
   its types are met later ([[checking.errors]]). An operator as a value is checked as a
   rest function's name is (`check-rest-value`); on Python one of more than two
   arguments is a lambda writing the call (`operator-lambda`), so the runtime is
   unchanged, and the interpreter's operators took any number already.
3. **[[B281]] The decisions:** [[B18]] (with [[B79]]'s program and the test), [[B34]],
   [[B37]], [[B246]], each a spec rule *lasting* and its item closed.
   *As built:* [[B18]] and [[B37]] kept, [[B34]] an idea; `read_sexpr.cdy` reads into a
   sum, and `test_no_builtin_is_typed_any` checks the built-ins. [[B246]] went the other
   way: the proposal's premise was wrong (Python's containers compare by identity first,
   so a not a number made by `-` isn't equal to itself in a list, on both
   implementations), and the owner kept the comparison an implementation's, *lasting*.
   Found: [[B286]], `math.sin` of infinity a Python error.
4. **[[B282]] The layout** (Question 3), in as many bootstrap steps as it needs.
   *As built (4a):* the runtime is `src/runtime/py/cdy_rt/` and its tests
   `tst/runtime/py/`; `pyproject.toml`'s package directory and ruff's first-party path
   follow, and a reinstall. `bootstrap.py` finds a commit's runtime by looking
   (`runtime_dir`), for a step's own run and its `old-runtime` staging alike, as
   `test_bootstrap.py` does. Open items' `where:` lines, the living docs and the
   library's comments say the new path; the closed items and older HLDs keep the old
   one, as history. *(4b):* `emit.cdy` is `py_emit.cdy` (its Python names `py_emit__x`;
   the tests reach `py_emit.py-global-name`), an ordinary step. *(4c):* `py-spellings`
   is `translator.spellings`, its key in `spelling.py` with it. Not staged after all: a
   step runs the translator before it with the step's own library and runtime, and those
   agree (its code reads the runtime's `SPELLINGS` by its Python name, unchanged); only
   rebuilding `bin` here needed the new library copied beside it first.
5. **[[B283]] The checker as an option** ([[B125]], [[B75]]).
   *Added (2026-12-05, the owner):* `self_host.py` checks T2 through `--check` too, not
   mypy by hand, so the host's build names no target's checker.
   *As built:* a translator built-in, `translator.target-check` (the target's checker on
   the files it wrote, `""` or its report), is the hook; on Python the runtime runs
   `python -m mypy --strict` as a tool, so it still imports only the standard library.
   The driver's `--check` and `cdyc.cdy`'s `check-outputs` call it; `main.py`,
   `self_host.py` and the tests call `check-outputs`, the test programs all in one run
   ([[B75]]). Found: mypy's API, run in pytest's process, had raised Python's recursion
   limit for the session, which hid that analysing a `cond` of about 130 clauses
   overflows ([[B288]]); `test_long_cond` raises it itself now. The tests take 97 s, from
   102.
6. **[[B284]] The porting document,** with its test.
   *Added (2026-12-05, the owner):* a section on the tools, each of the six Python
   files run directly sorted into the host's driver (`main.py`, `self_host.py`: a new
   host writes its own), the Python target's (`bootstrap.py`, whose chain is
   `bin/py`'s; one per target is [[B287]]), and the repository's own, outside the
   surface (`backlog.py`, `doc_links.py`, `chat_archive.py`).
   *As built:* `doc/porting.md`: a target's backend (Core after `elaborate`, node by node,
   with the special forms each comes from), its runtime (the declaration modules, their
   Candy free), its optional checker, and what only it has (none for Python); a host's
   built-ins (`translator.cdy`'s nine, each what for) and its driver; the tools; the
   Python target's own limits (the P group); and fifteen counts, each checked against
   the files by `test_porting_counts` (`test_doc_links.py`), the Core sums' variants
   through T1. Against the table above, from the draft: 105 spellings (104) and 117
   runtime functions (115), `target-check` among them.
7. **[[B285]] Docs and the exit test:** CLAUDE.md; the epic's HLD *done*, each condition
   checked, with "Looking back" for the epic.
   *As built:* CLAUDE.md (the branch, `doc/porting.md`, `--check`, the runtime's place,
   the type errors and operators' rules); `python_complete.md` *done*, its exit test
   checked condition by condition in "Steps", and "Looking back" for the epic.

## Looking back

What the branch taught, and what a later one will meet again:

- **Check a plan's premise before building on it.** [[B246]]'s accepted answer said
  both implementations already took a not a number in a structure as equal to itself;
  a test of two ways to make one showed Python compares by identity, and the owner
  chose again. A claim about the host is a test, not a sentence.
- **Staging is about which library and runtime meet, not about what changed.** 4c and
  step 5 each changed a built-in the translator reads, which the HLD expected to stage;
  neither needed it, since a step runs the translator before it with the step's own
  library and runtime, which agree. Only a local rebuild needed the new library copied
  beside `bin` first.
- **Running a tool in-process shares its state.** mypy's API left Python's recursion
  limit at 16384 for the session; with mypy run as a tool, two tests overflowed, and a
  defect from long before showed ([[B288]]). The tests got faster too (97 s from 102),
  the test programs checked in one run ([[B75]]).
- **A small fix in the right pass.** Every type error ([[B134]]) was one line, the
  checker having collected them all along; that one mistake is reported once took a
  second, solving what a failed unification left open as `Any`. An operator's arity
  ([[B266]]) went through the rest functions' rule, the Python spelled as a lambda, with
  no runtime change.
- **Counts in a document drift unless a test reads them.** `doc/porting.md`'s fifteen
  are each counted from the files; the draft's table had already drifted by two.
- **Left open:** [[B286]] and [[B288]], defects found here; [[B287]], one bootstrap
  chain per target, for when a second one ships a translator.

## Questions

1. **The porting document:** `doc/porting.md`, a reference with counts a test checks
   (proposed); or a spec file (`spec/70-porting.md`), rules with ids; or part of
   `multi_target.md`.
   *Answer (2026-12-04, the owner): as proposed.*
2. **The nine items:** as proposed (fix five: [[B134]], [[B266]] and the three defects;
   decide four *lasting*: [[B18]], [[B34]], [[B37]], [[B246]]); or fix [[B37]] too,
   mutual tail calls by trampolines on Python ([[B98]]), at a cost on every call that
   isn't a self one; or fix [[B246]] the other way, `=` on floats at every depth (a cost
   on every structural `=` on Python).
   *Answer (2026-12-04, the owner): as proposed.*
3. **The layout:** the runtime under `src/runtime/py/cdy_rt/`, the package's name the
   same for every target, with `py_emit.cdy` and `translator.spellings` (proposed); or
   the package renamed, `cdy_py` (every generated program's import changes, and the
   bootstrap); or none, the porting document naming which files are Python's; or the
   backend in a directory per target too (`src/cdy/py/`), which needs `import` to read
   a path.
   *Answer (2026-12-04, the owner): as proposed.*
4. **mypy:** kept, as the Python target's checker behind `--check` (proposed); or
   dropped from the tests, run only when asked; or kept as it is, by hand in the tests.
   *Answer (2026-12-04, the owner): as proposed.*
5. **The P group:** stays, written down in the porting document as the Python target's
   (proposed); or [[B113]] and [[B114]] (a field's name) fixed by mangling, so the
   Python target has no limit a program sees.
   *Answer (2026-12-04, the owner): as proposed.*
