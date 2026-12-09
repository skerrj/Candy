# Porting Candy: what a target and a host supply

A reference, since `porting-surface` (`doc/hl_rqmt/porting_surface.md`): everything a new
**target** must supply for Candy programs to run there, and what a new **host** must
supply for the translator itself to run there, part by part, each with its rule or file
and how the Python target does it. The counts at the end are checked against the files
(`tst/py_cdy/test_doc_links.py`, `test_porting_counts`), so they can't drift.

- A **target** is what the translator writes: Python today (`bin/py/`), Rust next. It
  needs a backend (Core to its code), a runtime (each built-in), and, if it wants one, a
  checker of its own for what is written.
- A **host** is what the translator runs on. A host is a target the translator is
  translated to, so it is first a target, and then supplies the few built-ins only the
  translator needs, and a driver that builds and runs it.

Everything else is Candy, the same on every target: the reader, macros (run on the
translator's own interpreter, `doc/hl_rqmt/host_macros.md`), analysis, the type checker,
`elaborate` (interfaces made plain Core), the interpreter, the spec's runner, the
prelude and the library modules' Candy.

## A target

### 1. The backend: Core to the target's code

A backend reads the whole program as typed Core after `elaborate` (`src/cdy/core.cdy`;
every node carries its position and its type): no macros, no `let` (an applied `fn`), no
`cond` (nested `if`s), no `format` (calls of `++` and `text`), no interfaces (records and
functions; a constrained function's dictionaries its first parameters,
[[interfaces.where]]). What is left:

| Core | What | From the special forms |
|---|---|---|
| top level: `TDeft`, `TDeftSum` | a record; a sum and its variants | `deft` ([[types.records]], [[match.sum-types]]) |
| top level: `TDef`, `TDefn`, `TExpr` | a value, a function, an expression run at start | `def`, `defn`, any other form |
| `Lit`, `Local`, `Global`, `Prim` | a literal; a local; a top-level name, by module; a built-in | names and literals |
| `Call`, `If`, `Do`, `Lambda` | a call; a test; a sequence; a function | calls, `if`, `do`, `fn`, `let` |
| `Tuple`, `ListOf` | `(Tup ...)`, `(List ...)` | the constructors ([[types.constructors]]) |
| `Field`, `Assoc` | a field read; a copy with fields replaced | `get`, `assoc` |
| `MatchE` with its patterns (`PBind`, `PWild`, `PLit`, `PTup`, `PCon`) | clauses tried in order | `match`, a pattern binding or parameter ([[match.patterns]]) |
| `The`, `Temp` | a checked type; a temporary | `the`; `lower`'s |

`sig`, `private`, `import`, `import-macros`, `defmacro`, the quoting forms, `interface`
and `instance` leave nothing for a backend. What the backend must keep is the spec's:
`=` by structure ([[expr.equality]]), overflow a panic ([[expr.overflow]]), IEEE 754
floats ([[expr.floats]]), a self tail call a loop ([[expr.tail-calls]]), a `main` run
with the arguments ([[programs.main]]).

*Python:* `src/cdy/lower.cdy` turns Core into a statement language (its IR, shared: a
second target may read it too), and `src/cdy/py_emit.cdy` writes Python from it.

### 2. The built-ins: the runtime

Each declaration module declares built-ins with bodiless `sig`s and types with bodiless
`deft`s ([[programs.import]]); a target's runtime gives each one. Each is specified in
`spec/60-library.md`, its type and what it does at the edges, `library.builtins`' table
the index ([[library.builtins]]); every panic in Candy's words ([[library.errors]]).

| Module | What a target gives | Its Candy (free) |
|---|---|---|
| `system` (every file's) | the operators, the list operations, `show`, `text`, `put-line`, `slurp`, `fail`, the conversions; the built-in types | none |
| `math` | `PI`, `INF`, `NAN`, `sin`, `cos`, `tan` | `abs`, `min`, `max` |
| `string` | a string's operations | `trim`, `lines` (and their helpers) |
| `map` | a map's operations | `update`, `values`, `at-or` |

The built-in interfaces (`Number`, `Integer`, `Floating`, `Comparable`, `Appendable`,
`Equatable`) need nothing more: their dictionaries are Candy, written by `elaborate`
from the operations above ([[expr.overflow]], [[expr.zero]]). A built-in that could be
Candy is a backlog item, not a part of the surface.

*Python:* `src/runtime/py/cdy_rt/spelling.py` (each built-in's Python spelling: an
operator infix, a call, a value, or a type's template; and an operator's function as a
value) and `primitives.py` (the functions it names). A translated program imports only
`cdy_rt`, which imports only Python's standard library.

### 3. A checker of its own (optional)

A target may check what the translator writes with a checker of its own, run when the
driver is asked (`--check`, [[types.checking]]): the host's
`translator.target-check`. It checks the backend, not the program, which Candy's checker
has checked already.

*Python:* `mypy --strict`, run as a tool. A target with none gives `""`.

### 4. What only one target has

A target may add a declaration module of its own, for what only it can do; a program
that imports one runs only there. Today there is none for Python: `translator.cdy` is
the translator's, not Python's ([[types.host]] for a host's own types).

## A host

### 5. The translator's own built-ins

`translator.cdy`, a declaration module only the translator, its tools and macro code
import, declares what the translator needs from the host it runs on:

| Built-in | What for |
|---|---|
| `spellings` | the target's spellings, as Candy data (`py_emit.cdy`, and the check of the declarations against them) |
| `call-macro` | a macro's function applied, its errors at the call ([[macros.errors-at-call]]) |
| `fresh-name`, `restart-fresh-names` | `gensym`'s names, the count restarted per translation ([[macros.gensym]]) |
| `HostFn`, `host-fn`, `module-dir` | the translator's own directory, where its library is ([[types.host]]) |
| `run-caught`, `capture-output` | for tools: a panic as a value, the output captured (`catch-panic` is Candy over `run-caught`) |
| `target-check` | the target's checker on what was written (section 3) |
| `deeply` | the translator's passes on a deep stack, a program may nest far deeper than it may call ([[B288]]) |

`seq.cdy`, a declaration module too, declares the kernel's sequence (since `kernel-tree`,
`doc/hl_rqmt/kernel_tree.md`): a host type, `Seq`, for the kernel's lists (a node's
children, Core's, the passes'), and the list's operations on it (`seq.len`, `seq.map` and
the rest, `seq.of` for `(List a b)`), apart from the library's `List` so either can change
alone. It is given `=` (`(instance (Equatable (Seq a)))`, [[types.host]]), so a port's
must compare by items. On Python a tuple, spelled as the list's primitives (`seq.of`
`kernel.py`'s). `table.cdy` declares the kernel's map (since `kernel-structures`,
`doc/hl_rqmt/kernel_structures.md`): a host type, `Table`, for the translator's tables,
and the map's operations on it, persistent (`set` gives a new table sharing all but a
path with the old one); on Python a hash array mapped trie, `cdy_rt/kernel.py`, the
kernel's structures apart from the runtime's `primitives.py`, which generated code
imports too; it makes `spelling.py`'s spellings a table once, for `translator.spellings`.

The library is read at run time from beside the translator (`bin/py/*.cdy`), *lasting*.
The interpreter needs nothing more: its table (`src/cdy/interp_builtins.cdy`) is Candy,
handing each built-in to the host's of the same name; it runs `fresh-name` too, for
`gensym`, and no other translator built-in ([[B278]]).

### 6. The driver and the tools

The translator's driver is Candy (`cdyc.cdy`'s `main`: translate, `--check`,
`--interpret`, `--spec`). Around it, six Python files are run directly:

| File | Whose | What |
|---|---|---|
| `src/py_cdy/main.py` | the Python host's driver | translates a file with `bin` or T1, and runs it (`--run`, `--interpret`, `--check`) |
| `src/py_cdy/self_host.py` | the Python host's driver | builds T1 and T2, checks the fixpoint and the target's check, rebuilds `bin/py/` |
| `script/bootstrap.py` | the Python target's | checks the chain from the Python translator at `self-host-py` to `bin/py/` (one per target: [[B287]]) |
| `script/backlog.py` | the repository's | the backlog's index |
| `script/doc_links.py` | the repository's | the docs' ids, links and fences, for the tests |
| `script/chat_archive.py` | the repository's | a branch's chat, archived |

A new host writes its own driver, the first two; the repository's tools are outside the
surface, Python by choice.

## The Python target's own limits

How the Python target writes Python, invisible in Candy unless named here; each stays,
an item of its own (the P group, `doc/hl_rqmt/python_complete.md`):

- a program sees two: a field can't start with `_` ([[B113]]) or be named like a tuple
  method ([[B114]]), each an error when translated;
- a record is a `NamedTuple` ([[B29]]), a `match` an `isinstance` chain ([[B55]]) on a
  temporary ([[B56]]); the translator's own Python is plain ([[B57]]), its strings close
  to `repr` ([[B74]]), its reserved words Python 3.14's ([[B76]]);
- what the spec leaves to an implementation, Python does its own way: other recursion
  about 1000 calls deep ([[expr.tail-calls]]), a not a number in a structure as
  [[expr.equality]] says.

## The counts

Each part's size, as the files declare it today (`test_porting_counts` checks each row):

| Part | Count |
|---|---|
| special forms (`special.cdy`) | 23 |
| `system` built-ins | 55 |
| `system` types | 12 |
| `system` interfaces | 6 |
| `math` built-ins | 6 |
| `string` built-ins | 17 |
| `map` built-ins | 7 |
| `translator` built-ins | 10 |
| `translator` types | 1 |
| `seq` built-ins | 22 |
| `seq` types | 1 |
| `table` built-ins | 9 |
| `table` types | 1 |
| Core expressions | 15 |
| Core patterns | 5 |
| Core top-level forms | 8 |
| Python spellings (`spelling.py`) | 139 |
| Python runtime functions (`primitives.py`) | 121 |
| Python kernel functions (`kernel.py`) | 9 |
| interpreter table (`interp_builtins.cdy`) | 77 |
