# B253: One word at several levels: say what each level means

kind: idea
state: done
priority: normal
found: macros-2 step 1, 2026-11-26
fixed: macros-2, 2026-11-28
where: `spec/README.md`, `src/cdy/special.cdy`, `src/cdy/syntax.cdy`
refs: [[B17]], [[B34]], [[types.constructors]], [[match.tup]], [[macros.defmacro]]

Some words name a thing at several levels, and a reader has to learn which level a
use is at. Found when the owner chose `Tup` for a shape's fixed group, in `macros-2` step
1 (`doc/hl_rqmt/macros_2.md`, "Shapes"): a shape's `(Tup Pattern Expr)` is one of each,
as a type's `(Tup Int String)` is.

| Word | Value | Pattern | Type | Shape (`special.cdy`) | Macro code (forms) |
|---|---|---|---|---|---|
| `List` | `(List 1 2)` builds one | | `(List Int)`: any number of one type | `(List c)`: any number of one category | `Lst`, any parenthesised form |
| `Tup` | `(Tup 1 "a")` builds one | `(Tup q r)` takes one apart | `(Tup Int String)`: one of each | `(Tup c ...)`: one of each | `Lst` too |
| `Rest` | | | `(Rest number)`: the arguments left | `(Rest c)`: the parts left | |
| `Form` | | | `Form`, macro code's type | `Form`: a part as written | `Sym`, `Lst`, `Txt`, ... |
| `Expr` | | | Core's `Expr` (the translator's) | `Expr`: an expression part | |
| `Type`, `Pattern`, `Name` | | `Pattern` | `Type` | categories | a `Name` is a `Sym` |
| `Map` | `(Map (Tup "k" 1))` | | `(Map k v)` | | |
| `Opt` / `Maybe` | `(Some x)`, `None` | `(Some x)` | `(Maybe a)` | `(Opt c)`: may be left off | |
| `fn` / `Fn` | `(fn (x) ...)` | | `(Fn (Int) Int)` | | |

Flattened (the owner, 2026-11-26: "can we flatten the stack"), the five columns are two
levels in two worlds:

- **A pattern is a term read backwards:** the form that builds a value takes it apart,
  `(Tup 1 2)` and `(Tup q r)`, `(Some 4)` and `(Some x)`. The one break is a `let`
  binding's `((a b) init)`, with no `Tup` head, which [[B17]] can mend
  (`((Tup a b) init)`).
- **A shape is a type whose values are forms:** `Name`, `Expr`, `Pattern` and `Type` are
  kinds of `Form`, and `(List (Tup Pattern Expr))` reads as a type does.
- **Macro code is the value level, with forms for values:** a `Lst` is a value of type
  `Form`.

| | Term (builds; in a pattern, takes apart) | Type (describes) |
|---|---|---|
| a program's values | `(List 1 2)`, `(Tup q r)` | `(List Int)`, `(Tup Int String)` |
| forms (macro code, `special.cdy`) | `(Lst ...)`, a written `((x 1))` | `(List (Tup Pattern Expr))` |

Proposal: a short section in `spec/README.md` with this table and two sentences: a word
is a term or a type, and `List`, `Tup` and `Rest` mean one arrangement at both levels
(any number of one kind, one of each, the rest); a form doesn't carry its meaning, as a
value doesn't, its shape gives it one, as a type gives a value one. Each spec file links
to it rather than explaining again. What is left are naming questions: `Opt` and
`Maybe` (a type-level pair: whether a shape should say `Maybe`, though a missing part
isn't a value); `fn` and `Fn` (a term and its type, as expected); and `Expr` and `Form`,
which as categories share names with the translator's own types (whether to rename
them). And how the `patterns` branch's grammar for `Pattern` ([[B17]]) fits: a pattern
`(Tup q r)` has `Tup` as its head, a shape's `(Tup c ...)` has none, the difference
between a term and a type.

## Notes

- 2026-11-26, Claude: filed at the owner's request in `macros-2` step 1.
- 2026-11-28, Claude: done in `macros-2` step 5 ([[B252]]), with the owner's go: `spec/README.md`,
  "Terms and types".
- 2026-11-28, the owner: ticked in review.
- 2026-12-06, Claude: its open naming question filed as [[B293]], for the BYOT epic
  (`doc/hl_rqmt/byot.md`), where the shapes become the syntax language's types.
