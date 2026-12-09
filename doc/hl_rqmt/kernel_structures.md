# The kernel's data structures (HLD)

**Status: done (2026-12-09); accepted 2026-12-07, with the answers to its questions,
as proposed (tasks [[B302]] to [[B307]]); branch `kernel-structures`. Epic: `byot.md`
(its second branch). After tag `kernel-tree`.** The translator's tables move onto a map
of the kernel's own, persistent, so a `set` no longer copies the whole table; its lists
move onto the kernel's `Seq`, so the kernel uses none of the library's `List` or `Map`.
The epic's answers 5.1 to 5.4 (`byot.md`, "Questions"); [[B292]], [[B69]] for the
translator.

## Where things stand

- **The tables are the library's `Map`,** a Python dict that `map.set` copies whole
  (`primitives.map_set`, `{**m, key: val}`). The translator calls `map.set` at 111 sites,
  `map.at` at 118, `map.has` at 138: scopes and names (`core.cdy`), the checker's `Ctx`
  and `St` (`check.cdy`), `elaborate.cdy`'s, `py_emit.cdy`'s and the expander's.
- **What it costs,** measured on `master` at `kernel-tree` (a `cond` of N clauses,
  `bin`):

  | N | time | memory |
  |---|---|---|
  | 1000 | 0.6 s | 0.22 GB |
  | 2000 | 1.5 s | 0.67 GB |
  | 5000 | 6.3 s | 4.1 GB |

  Memory goes with the square of N. A profile at 2000 puts nearly all of it in one
  table: the checker's `typed` records each node's type in `St`'s `types`, 12,478
  `map.set`s copying 72 million entries in all; next, `bind-equatable`'s, 2 million.
  Each level of the nested `if` holds its own copy while the levels under it run.
- **The lists:** the front end's sequences of nodes are the kernel's `Seq` since
  `kernel-tree` (on Python a tuple); what it makes from them stays the library's `List`
  ("Where `Seq` stops", `kernel_tree.md`): Core's lists (a call's `Expr`s, patterns, a
  type's arguments), the shapes and the tables' lists of names. The later passes use
  `List` throughout (`check.cdy` 148 `(List ...)` types, `lower.cdy` 140,
  `py_emit.cdy` 115, `elaborate.cdy` 45).
- **The output:** `py_emit.cdy` builds Python text as strings, joined and indented at
  each level (`indent`); not yet measured.

## Goals

- **A map of the kernel's,** persistent (a hash array mapped trie, HAMT): `set` makes a
  new map sharing all but a path of the old one's, so keeping the old one costs a path,
  not a copy. A declaration module, as `seq` is; each host's own (5.3a): on Python in the
  runtime, on Rust `im::HashMap`.
- **The translator's tables on it:** every `Map` in the kernel's code, the checker's
  first, since it holds the measured cost.
- **The translator's lists on `Seq`:** Core's, the shapes', the tables' and the later
  passes', so the kernel's code uses no `List` or `Map` of the library's (the exit test's
  second condition), checked by a test as `kernel-tree`'s checks the front end.
- **The measure:** a `cond` of 5000 clauses in memory linear in its size, checked by a
  test (the exit test's third condition, its memory half).
- **The output built once,** if measuring shows it costs: text gathered as pieces and
  joined at the end, not at each level.

## Not goals

- **The library's `List` and `Map`:** a program's, [[B34]]'s to redesign (5.4a). A
  program's `map.set` still copies.
- **Mutation behind the language** (Perceus, in-place updates where the old value is
  unreachable; `doc/hl_rqmt/mutation_optimization.md`): not this (5.2a).
- **The time half of the exit test's third condition,** a 5000-clause `cond` in about a
  second: today `cond` is a macro run on the interpreter for each translation, and macros
  go in branch 4; this branch measures the time and leaves the target to the epic's end.
- **The interpreter and the tools** (`interp.cdy`, `interp_builtins.cdy`,
  `interp_macros.cdy`, `spec_runner.cdy`): they run programs, and their values model the
  library's `List` and `Map`, so those stay theirs (Question 4). The kernel will come
  with its own interpreter, on its structures (the owner, 2026-12-08; `byot.md`); till
  then today's keeps the library's ([[B308]]).
- **[[B300]]** (a file's last comments dropped), the kinds' names ([[B293]], branch 3).

## Proposal

### `table`, the kernel's map (Question 1)

A declaration module, as `seq.cdy` is: a host type and the operations the translator
calls on a map, named as `map`'s, so a site moves by its module's name:

```candy
;; A map of the kernel's: persistent, `set` sharing all but a path with the old one.
(deft (Table k v))
(sig empty (Table k v))
(sig at (Fn ((Table k v) k) v))         ; a missing key a panic, as map.at's
(sig has (Fn ((Table k v) k) Bool))
(sig set (Fn ((Table k v) k v) (Table k v)))
(sig update (Fn ((Table k v) k (Fn (v) v)) (Table k v)))
(sig keys (Fn ((Table k v)) (Seq k)))   ; in the order the keys were first set
(sig values (Fn ((Table k v)) (Seq v)))
(sig from (Fn ((Seq (Tup k v))) (Table k v)))
(sig size (Fn ((Table k v)) Int))
```

So `(table.set (get st types) key t)`, `(table.at scope name)`. Keys are a string in
every table today; the type takes any key a host can hash, as `Map`'s does.

- **The order of `keys`:** a dict keeps its keys in the order first set, and the
  translator's output may depend on it (a module's names, emitted in order). A HAMT has
  no order of its own, so `table` keeps one: each entry its insertion's number, `keys`
  sorted by it. A test checks that the output is byte for byte what it was (the fixpoint
  does: T2 reproduces itself, and is `bin`).
- **A host type,** as `Seq`: it can't be compared with `=` or shown. A site that compares
  two tables (if the checker finds one) gets a function of its own.
- **Not in the interpreter's table,** as `seq`'s and `translator`'s built-ins aren't: no
  program it runs sees one.

### On Python: a HAMT in the runtime (Question 3)

`primitives.py` gets a HAMT of its own, standard library only, as the runtime's rule is:
a node a 32-way bitmap and its entries, a key's hash 5 bits a level, a collision a list.
`set` copies one path (four nodes for a million keys); `at` walks it.
Small tables, the many scopes of a few names, may stay a dict copied whole under a size
(say 8), where a copy is cheaper than a path; measured in step 1.

A pure-Python HAMT reads more slowly than a dict: the build (`self_host.py`) and the full
tests (106 s) are measured before and after, and the step says what they cost.

### `Seq` stays a tuple on Python (Question 2)

The tree's sequences are built once and read many times: a group's items, Core's
arguments. A tuple reads as fast as Python can; a persistent vector in pure Python would
read several times more slowly, to save copies the profile doesn't show. So `Seq` keeps
its spelling, and where the kernel builds one a piece at a time (the reader's
`seq.append` per item) it gathers a list and makes the `Seq` once. 5.2a's "a persistent
vector for the tree's sequence" is a host's choice (5.3a): Rust's `im::Vector`.

### The kernel's code (Question 4)

The exit test's second condition is checked on the kernel's code: the passes from
reading to output, `read`, `node`, `syntax`, `include`, `expand`, `core`, `check`,
`elaborate`, `lower`, `py_emit` and the translator's path through `cdyc` (its driver,
its macro loading). Not the interpreter and the tools (Not goals), nor `form.cdy`, macro
code's till branch 4. `kernel-tree`'s `test_front_end_reads_nodes` grows into
`test_kernel_uses_no_library`: no `(List ...)` or `(Map ...)` type, and no `map.`
call, in those files, but where a list or map is a program's (a built-in's type read
from `system.cdy`, a literal's value).

### What moves

| Step | Files | Sites (about) |
|---|---|---|
| the checker's tables | `check.cdy` (`Ctx`, `St`) | 100 `map.` calls |
| the other tables | `core.cdy`, `elaborate.cdy`, `py_emit.cdy`, `expand.cdy`, `cdyc.cdy`, `include.cdy`, `syntax.cdy` | 320 |
| Core's lists, and the passes' | `core.cdy`, `check.cdy`, `elaborate.cdy`, `lower.cdy`, `py_emit.cdy` | 1000 |

Each as `kernel-tree`'s step 3 went: the types changed, the type checker listing every
site, a script switching each operation to its module's (`map.set` to `table.set`,
`len` to `seq.len`), the rest by hand; a commit per pass where they can be apart, each a
bootstrap step.

## Pros and cons

- **For:** the measured cost goes (memory linear in a program's size); the kernel no
  longer shares a type with the library, so [[B34]] can redesign `List` and `Map`
  freely; the epic's second and third conditions get their tests here.
- **Against:** about 1400 sites edited for a cost only long programs see; a pure-Python
  HAMT may slow the ordinary build (measured in step 1, with a small-table shortcut if
  so); one more host type a port must supply (`doc/porting.md`).
- **Why now:** branch 3's rules and branch 4's escapes are written against the kernel's
  structures; moving them after would edit those too.

## Bootstrap

`table.cdy` is a new declaration module, with its spellings and runtime functions:
copied beside `bin` before T1 is built, as `seq.cdy` was; no staging expected. Each step
after is the translator's own code, an ordinary step.

## Steps

1. **[[B302]] `table`:** `table.cdy`, its spellings and the HAMT in `primitives.py`, the
   order of `keys` kept; a test of each operation, and of a thousand sets keeping the old
   maps; measured against `map_set` (a set, an `at`, a copy kept); counted in
   `doc/porting.md`.
   *Done. As built:* `src/cdy/table.cdy`, `(deft (Table k v))` and nine operations
   (`empty`, `at`, `has`, `set`, `update`, `keys`, `values`, `from`, `size`), `keys` and
   `values` a `seq.Seq`. On Python a new runtime module, `cdy_rt/kernel.py` (the
   kernel's structures, standard library only; `primitives.py` would have passed
   pylint's 1000 lines), which generated code imports too (`PY_IMPORTS`); spelled by
   `spelling.py`'s `TABLE` (`kernel(...)`, `KERNEL_MODULE`). Like `seq`'s, its
   built-ins are the translator's: out of the interpreter's table and
   `library.builtins`' index.
   - **Small tables a dict:** up to `SMALL` (8) keys a table is a dict copied whole,
     past that a HAMT (a 32-way bitmap node a level, a `_Collision` for equal hashes),
     each entry `(key, value, order)`, so `keys` keeps the order first set. Measured
     (every version kept, as the checker's levels keep them): 10,000 sets 0.19 s and
     10 MB against `map_set`'s 0.65 s and 1.3 GB; 1000, 13 ms and 0.8 MB against 7 ms
     and 14 MB. A small table's set 320 ns against a dict copy's 200; a trie's read
     about 300 ns against a dict's 23 (a small table's, a dict's). The reads are the
     cost to watch in step 2's build.
   - *Found and fixed:* a declaration module couldn't name another's type: `own-types`
     (`core.cdy`) made any name not its own a `system` type, so `table.cdy`'s `(Seq k)`
     wasn't `seq`'s. Now a qualified name, `seq.Seq`, is that module's type, and
     `table.cdy` writes it so (a declaration file has no imports).
   - Tests (`test_kernel.py`): each operation through T1; a thousand sets, each version
     kept and unchanged; collisions; a missing key's panic. `doc/porting.md`: `table`'s
     paragraph, its 9 built-ins and type, the spellings 136, `kernel.py`'s 8 functions
     (a new row). Bootstrap: the library copied beside `bin` first; `bin` rebuilt.
2. **[[B303]] The checker's tables:** `Ctx` and `St` onto `table`. The 1000, 2000 and 5000
   `cond`s measured again; a test that memory grows linearly (the peak at 2000 at most
   about twice 1000's), beside `test_deep_programs`.
   *Done. As built:* every `Map` of `check.cdy`'s onto `table` but the built-ins', which
   `core.cdy` makes (step 3's); `elaborate.cdy`'s too, since it reads the checker's
   (`Info`, `put-vars`), ahead of step 3. `St`'s three lists built an item at a time
   (`pending`, `compared`, `wanted`, each `++`'d at every level) are tables too, keyed by
   number (`log-add`, `log-items`), so an added item shares the rest.
   - **Measured** (`bin`, before and after): a `cond` of 5000 clauses 6.4 s and 4.1 GB,
     now 2.1 s and 130 MB; 5000 nested `if`s 5.6 s and 4.1 GB, now 1.4 s and 131 MB (an
     empty program 0.2 s and 72 MB). The time left is mostly the `cond` macro on the
     interpreter and the reader, the exit test's 1 s branch 3's and 4's.
   - **The test** is `test_memory_is_linear` (`test_kernel.py`), a ratio, not the
     2000-against-1000 peak: under `tracemalloc` a deep translation's time grows with its
     square (64 s at 2000), so it measures 150 and 600 clauses, 1.8 and 5.8 MB, and asks
     less than six times; the old checker took 4.9 and 59 MB.
   - **Covariant:** `Table` is covariant in its values, as `Mapping` (`Map`'s spelling)
     is, so mypy takes a table of tuples where one of `Sequence`s is asked (a
     `(List a)` parameter); written with `TypeVar`s, since type parameters infer it.
3. **[[B304]] The other tables:** `core.cdy`'s scopes and names, `elaborate.cdy`,
   `py_emit.cdy`, `expand.cdy`, `cdyc.cdy`, `include.cdy`, `syntax.cdy`; no `map.` left in
   the kernel's code.
   *Done. As built:* every `Map` in `syntax`, `include`, `expand`, `core`, `check`
   (the built-ins'), `py_emit` and `cdyc` onto `table`, renamed in code only (not in
   strings or comments; a `format` hole's by hand), then the `List`/`Seq` mismatches the
   checker listed wrapped (13). No `map.` call is left in the kernel's code.
   - **Where a map came in:** `translator.spellings`, a built-in, is typed
     `table.Table` (`translator.cdy`); on Python `kernel.py` makes `spelling.py`'s
     `SPELLINGS` a table once, when it loads (`kernel.SPELLINGS`), so `kernel.py` imports
     `spelling.py`. The library copied beside `bin` first, for the new type.
   - **Where one goes out:** the interpreter's `check-interp-builtins` takes the
     built-ins as a table; the interpreter's own tables stay `Map`s, as it isn't the
     kernel ([[B308]]). Four tests read a kernel map as a dict, now a table.
   - **Measured:** the 5000-deep programs as after step 2 (2.2 s and 1.5 s, 130 MB);
     translating the translator 2.44 s against 2.28 s, 7% slower: a trie's read is
     slower than a dict's (657,000 of them, 0.56 s of 8.4 s profiled), many a `has` then
     an `at` of the same key. Left for now: steps 4 and 5 change the hot paths.
4. **[[B305]] The lists:** Core's and the passes' onto `Seq`, pass by pass (Core's types
   and `core.cdy`, then `check`, `elaborate`, `lower`, `py_emit`), each a commit; the
   reader building each group once; `test_kernel_uses_no_library`.
   *As built, two commits, not one a pass:* Core's types are every pass's (and the
   interpreter's), so changing them changes every pass at once; wrapping each pass at the
   boundary to unwrap it a commit later would be the work twice. And the kernel compares
   Core values, which then hold `Seq`s, a host type, which can't be compared
   ([[types.host]]); they passed only by a gap in the check, [[B309]]. So (the owner,
   2026-12-09): a host type that is data may be given `=` by its module, a bodiless
   `(instance (Equatable (Seq a)))`; `HostFn`, a handle, is given none; nor is `Table`
   (on Python its class has no `__eq__`, so `==` would be identity, a leak), till the
   kernel compares one. `boot/149` could read neither that form nor a library declaring
   `seq.of` without today's runtime, hence two commits:
   - **4a,** *done:* `seq.of` (a rest built-in; `(seq.of)` none), `seq.range`,
     `seq.contains`, what the kernel's code writes for `(List a b)`, `range` and
     `contains`; on Python `kernel.seq_of`. The translator reads a declaration module's
     `instance` (`read-equatable`; `BType`'s `equatable`, `is-equatable-host`), and the
     compare check lets such a type through. *Found and fixed:* `emit` failed on a rest
     built-in called with no arguments (`emit-prim-call` read the first). Tests:
     `test_seq_making`, `test_a_host_type_given_equality` (on a copy of the library
     whose `translator.cdy` gives `HostFn` `=`); the spec's [[types.host]] says so.
   - **4b,** *done:* `seq.cdy`'s instance; [[B309]] fixed (`has-host` follows a record's
     and a variant's fields, each named type once, as `has-fn` does), its repro a row of
     [[types.host]]'s errors. The kernel's code onto `Seq`, every pass: a script for the
     types (`sig` and `deft`), the constructors (`(List a b)` to `(seq.of a b)`) and the
     list operations (`len` to `seq.len`), strings, comments and `format` holes left
     alone, then the checker's errors fixed in rounds (a wrapper unwrapped, a boundary
     wrapped, an operation switched, `++` on sequences `seq.append`), the rest by hand:
     a local named like an operation (`rest`, `range`, `all`), `main`'s
     `(List String)`, the macro bridge's `(List form.Form)`. A library `List` is now met
     only at a boundary: the `string` module's (`string.split` and `string.join`), the
     bridge's, `main`'s and the interpreter's, which reads Core and isn't the kernel
     ([[B308]]). `test_kernel_uses_no_library` checks the kernel's checked Core: no
     library list or map operation, no `(List ...)` (it finds 45 in the interpreter's).
   - **Measured:** the 5000-deep programs as after step 3 (2.2 s, 1.5 s, 131 MB);
     translating the translator 2.6 s (2.4 s after step 3; `seq.of`'s calls 0.015 s of
     it, the rest within a run's spread of 0.1 s). The tests 132 s.
   - *Not done:* "the reader building each group once". Gathering a list and making the
     `Seq` once copies as much on Python, the library's `List` being a tuple too; a fix
     needs an operation that builds a `Seq` in one go ([[B310]]). Its cost measured,
     small for now: a flat group of 5,000 items 48 ms, of 20,000 449 ms.
5. **[[B306]] The output:** measured; built once if it costs, else noted.
   *Done, noted, not changed:* `python-of` (`lower` and `emit` together) takes 0.22 s of
   the 2.3 s that translating the translator takes, and 0.11 s and 0.16 s of the
   5000-deep programs' 2.1 s and 1.3 s. A statement is emitted at its own indentation
   and a block's text joined into its parent's, so a line is copied once a level: 1.5 MB
   joined (`emit-stmts`) for 616 kB of output, about 2.5 times, a few milliseconds.
   Python's limit of about 100 levels of indentation bounds it. So the text stays
   strings joined at each level.
6. **[[B307]] Docs:** CLAUDE.md, `doc/porting.md`, `kernel_tree.md`'s "Where `Seq` stops"
   closed, the epic's *Done* note, "Looking back".

## Looking back

What the branch taught, and what a later one will meet again:

- **The cost was copies, and not only the maps'.** The checker's tables copied at each
  `set` were the measured cost (4.1 GB at 5000 clauses), but three of its lists, `++`'d
  at every level (`pending`, `compared`, `wanted`), were a second copy each level held;
  they became tables keyed by number. A persistent map with a dict for small tables kept
  a small `set` near a dict copy's cost (320 ns, 200); its reads, about 300 ns to a
  dict's 23, cost the build some 7%.
- **Core's types are every pass's,** so "a pass a commit" couldn't hold: changing them
  changes the checker, `elaborate`, `lower`, `emit` and the interpreter at once. The
  conversion was one commit, a script and the checker's errors in rounds.
- **A host type can be data.** [[types.host]] assumed every host type a handle, which
  can't be compared; `Seq` is data, compared by its items, so its module now says so.
  The kernel's comparisons of Core values holding `Seq`s had passed only by a gap,
  [[B309]], found because the rule was asked about.
- **A form the old translator can't read needs its own step.** The `instance` in a
  declaration module, and `seq.of` declared beside today's runtime, made step 4 two
  commits (4a, 4b), each an ordinary bootstrap step; `test_newest_step_reads_the_library`
  said so before the commit.
- **A script's edits need checking, not only its output.** The conversion missed `(List`
  before a newline, renamed locals named like an operation (`rest`, `range`, `all`),
  and placed edits a character early after an escaped quote in a `format` hole (the
  checker's column); one edit, finding no end, wrote a file twice. Each was caught by
  the checker or a diff, not by the script.
- **A measurement can change the plan.** "Gather a list, make the `Seq` once" copies as
  much on Python, the list a tuple too ([[B310]]); the output, measured, needed nothing.
  Under `tracemalloc` a deep translation slows with its square, so the memory test is a
  ratio at small sizes.
- **Left open:** the exit test's time half (2.1 s for 5000 clauses, not 1 s: `cond` on
  the interpreter and the reader, branches 3 and 4), [[B308]] (today's interpreter's
  maps; the kernel will have its own interpreter), [[B310]], `Table`'s `=` (none till
  the kernel compares one).

## Questions

Answered by the owner (2026-12-07): each as proposed.

1. **The map's name.** *Answer, as proposed: `table`,* the epic's word for what the
   translator keeps ("the tables", 5.1), short at a site (`table.set`), and no library
   module's. Or `dict` (Python's word), or `pmap` (says persistent, reads as jargon).
2. **`Seq` on Python.** *Answer, as proposed: (a) a tuple still,* built once where it was
   built a piece at a time; a persistent vector is Rust's choice. Or (b) a persistent
   vector now, as 5.2a reads, a pure-Python one slower to read.
3. **The HAMT on Python.** *Answer, as proposed: (a) the runtime's own,* standard library
   only, as the runtime's rule is, with a small-table shortcut if measuring asks. Or (b)
   `immutables` (CPython's own HAMT, in C, fast): the runtime's first dependency, though
   only the translator would use it.
4. **What the kernel's code is** (the exit test's second condition). *Answer, as proposed:
   (a) the passes from reading to output,* not the interpreter and the tools, whose values
   model the library's. Or (b) every file of the translator.
5. **Core's lists in this branch.** *Answer, as proposed: (a) yes, step 4,* as the epic
   says, a commit a pass. Or (b) a branch of their own after this one, the tables first:
   step 4 is the largest, and branch 3 doesn't need it.
6. **The branch's name.** *Answer, as proposed: `kernel-structures`,* the epic's "the
   translator's data structures", as `kernel-tree` named branch 1.
