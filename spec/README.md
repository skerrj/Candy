# The Candy spec

The language, rule by rule, each rule with examples that run
(`doc/hl_rqmt/executable_spec.md`). The spec's runner, written in Candy
(`src/cdy/spec_runner.cdy`, since `test-runner`; `doc/hl_rqmt/test_runner.md`), checks
each example: a `candy run` or `candy panic` one on the interpreter, a `candy error` one
or an error table's rows through the translator. `tst/py_cdy/test_spec.py` runs it, and
runs every `candy run` and `candy panic` example as a Python program too, which must do
the same: two implementations, so a rule must say enough for each. To check the spec, or
one file of it, without pytest:

```
python bin/py/cdy_translator.py --spec spec/*.md
```

It writes each failure as `file:line: kind: what`, then a count, and exits with 1 if
any example failed. A rule here is what
Candy *is*; the HLDs in `doc/hl_rqmt/` record how it got there.

## The files

One file per feature, a few hundred lines at most (split one that grows past that). The
numbers are a reading order, roughly bottom-up, but there can be order issues: a file's
examples use features a later file specifies (`00-syntax.md` uses `defn`, `if` and
`format`), and some point ahead (`10-programs.md` to `50-macros.md`). The tests don't care
(each example runs on its own), but a reader may.

| File | What it covers |
|---|---|
| `00-syntax.md` | forms, comments, literals, names: what the reader accepts and rejects; the naming rules' index |
| `10-programs.md` | the top level, one namespace, what every file sees, shadowing, `main`, the prelude, `import`, qualified and private names |
| `20-types.md` | the types, `sig`, `def`, records (`deft`, `get`, `assoc`), `Tup` |
| `25-checking.md` | type checking: calls, definitions, generics, locals, `if`, the operators, records, `match`, `Maybe`, `Any` |
| `26-interfaces.md` | interfaces, instances, `requires`, `where`, where an instance is |
| `30-match.md` | patterns and match: sum types (`deft` with variants), `match`, `Tup` patterns |
| `40-expressions.md` | names and calls, the operators, `do`, `if`, `cond`, `let`, `fn`, `defn`, `the`, `Unit` |
| `50-macros.md` | `defmacro`, quoting, `gensym`, macro files (`import-macros`), `cond` as a macro |
| `60-library.md` | the built-ins, the prelude, `format`, and errors (panics and `Result`) |

## Terms and types

Some words name a thing at more than one level (since `macros-2`, [[B253]]): `List`,
`Tup` and `Rest`, and `Form` and `Expr`. A word is a **term**, which builds a value (and,
in a pattern, takes one apart), or a **type**, which describes values; and there are two
worlds of values, a program's and forms, which macro code and `special.cdy` work on.

| | Term (builds; in a pattern, takes apart) | Type (describes) |
|---|---|---|
| a program's values | `(List 1 2)`, `(Tup q r)`, `(Some x)` | `(List Int)`, `(Tup Int String)`, `(Maybe a)` |
| forms (macro code, `special.cdy`) | `(Lst ...)`, a written `((x 1))` | `(List (Tup Pattern Expr))` |

- **A pattern is a term read backwards:** the form that builds a value takes it apart,
  `(Tup 1 2)` and `(Tup q r)` ([[match.tup]]).
- **A shape is a type whose values are forms** ([[macros.defmacro]]): `Name`, `Expr`,
  `Pattern` and `Type` are kinds of `Form`, and `List`, `Tup` and `Rest` mean one
  arrangement at both levels: any number of one kind, one of each, the rest.
- **A form doesn't carry its meaning,** as a value doesn't: its shape gives it one, as a
  type gives a value one. `((x 1))` is a `let`'s bindings by `let`'s shape, a call
  anywhere else.

`Opt` (a shape's part that may be left off) and `Maybe` (a value that may be missing)
are the one pair named apart at the two levels, since a part left off isn't a value.

The translator reads a program into a tree of its own, the kernel's (since
`kernel-tree`, `doc/hl_rqmt/kernel_tree.md`): a `Node` is a `Sym`, a `Group` (what a
form calls `Lst`) or a literal, with its position and the comments before it, its
children a `Seq`. Macro code keeps `Form`: a macro's arguments cross to it as forms, and
its result back as a node. In the BYOT epic the shapes become the kernel's types, and
the names above are settled there ([[B293]]).

## Writing a spec file

A spec file starts with a title and a status line:

````markdown
# Sum types and match

status: stable, since: sum-types
````

- **status** is `draft` (written with the feature's HLD, before its code: its examples may
  fail), `stable` (its examples must pass) or `deprecated` (they still pass until the
  feature goes; the file says what replaces it);
- **since** is the feature branch that brought it, by its tag (Candy has no versions).

**Every rule has an id:** an anchor on the line before its heading, or before its paragraph
when a section holds several rules, `<a id="match.exhaustive"></a>` (dotted, lowercase,
by feature; invisible when rendered). The examples below an anchor are that rule's, up to
the next anchor. Anything else links to a rule as `[[match.exhaustive]]`. A rule whose
examples can't be written here says where it is tested, as "*Tested in* `test_x`". An id
that is renamed keeps the old one beside it, as an alias: `<a id="new.id"></a><a
id="old.id"></a>` (`tst/py_cdy/test_doc_links.py` checks all of this;
`doc/hl_rqmt/tracking.md`).

In each section, the rule comes first, in prose, so it reads on its own; then its examples.
Every rule that is meant to stay has at least one example; edge cases go in a `candy
errors` table, or stay in `tst/`. A rule that holds only *for now* says so, and points at
its backlog item, a `leak` (`backlog/`, linked as `[[B15]]`).

**Output is Candy's:** an example prints any value, as Candy shows it
([[library.show]]; the rule that it print only numbers and text went with [[B36]]).

## The blocks

A fenced block's info string says what it is. Each example is a whole program, in a file
of its own, with the prelude and the prelude macros as every program has them.

- **`candy run`**, followed by **`expect`**: the program runs, translated and on the
  interpreter, and each one's output must be the `expect` block, exactly:

  ```candy run
  (put (+ 1 2))
  (put (format "{(* 6 7)} is the answer"))
  ```
  ```expect
  3
  42 is the answer
  ```

- **`candy error`**, followed by **`expect-error`**: translating the program must fail,
  and the message must contain the `expect-error` text. The position before it
  (`line 2, column 1: `) is usually left out, and given only for a rule about where an
  error points (as in `50-macros.md`):

  ```candy error
  (put nope)
  ```
  ```expect-error
  unknown name nope
  ```

- **`candy panic`**, followed by **`expect-panic`**: the program must translate, and
  running it, translated and on the interpreter, must fail (a panic, as an index out of
  range is), writing the `expect-panic` text to stderr, and no Python traceback
  ([[library.errors]]):

  ```candy panic
  (import string ())
  (put (string.slice "abc" 2 4))
  ```
  ```expect-panic
  index out of range
  ```

- **`candy errors`**: a table of error examples, one per line, `source => message`, for a
  rule's edge cases. Lines before a `---` line (one per table) are the table's setup,
  which goes before each row; the setup must translate on its own, so a row can only fail
  on its own source:

  ```candy errors
  (put ()) => empty form
  (put (+ 1)) => takes at least 2 argument(s)
  ```
  ```candy errors
  (sig n Int)
  (def n 1)
  ---
  (def n 2) => defined more than once: n
  (put (len n n)) => takes 1 argument(s), got 2
  ```

- **any other block** (`candy` alone, `markdown`): an illustration, not run. A block of
  four backticks can show these blocks without running them, as "Writing a spec file"
  does.

A failing example is reported as `file:line`, the line of its opening fence (or of its row
in a `candy errors` table).
