# Patterns, and the front end's leftovers (HLD)

**Status: done (2026-11-30), accepted (2026-11-28) with the answers to its questions, as
proposed (tasks [[B258]] to [[B265]]); branch `patterns`. Epic: `python_complete.md` (its
eleventh branch). After tag `macros-2`.** One pattern language, a node of Core, used
wherever a name is bound: a `match` clause, a `let` binding and a parameter, with nested
patterns, records and literals ([[B17]]); `format`'s holes read as forms, in order, and
`format` out of Core ([[B16]]); a `fn` that takes a rest parameter, through a way to write
an expression's type ([[B169]]); `List` a value ([[B171]]); and three defects near names
and arguments ([[B4]], [[B7]], [[B8]]).

## Where things stand

- **Three kinds of pattern, each its own code** (`core.cdy`):
  - a `match` clause's, `(Variant name ...)`, flat: a name or `_` per field, by position
    ([[match.form]], `match.flat-patterns`), one clause per variant at most, the
    `Clause` record in Core binding (field, Local) pairs (`match-clauses`,
    `pattern-binds`);
  - a `Tup` pattern, `(match e ((Tup a b) body))`, the only clause of its `match`
    ([[match.tup]]), and a `let` binding's `((a b) init)` ([[expr.let]]): neither is
    in Core, both desugar into a `_tup` Local read with `at` (`an-match-tup`,
    `destructure`), which the checker recognises by name to check the arity
    (`check.cdy`, "a Tup pattern's item");
  - a parameter, a name only (`bind-params`: `a parameter must be a name`).
- **What a pattern can't do:** nest (`((Node (Leaf) v _) v)`: `match name must be a
  name`), take a record apart (`(match (Vec 1 2) ((Vec a b) ...))`: `Vec is not a
  variant of a sum type`), match a literal (`(match 3 (3 "three") ...)`: `pattern must
  be (Variant name*) or else`), or be a parameter (`(fn ((Tup a b)) a)`). Each pattern
  names every field ([[B136]], an idea, not this branch's).
- **`format`** ([[library.format]], [[B16]]) is a special form whose string `analyse`
  scans for `{...}` holes (`an-format`, `format-parts`), reading each hole's text with
  the reader. A `}` in a string in a hole ends the hole, a hole can't hold a brace (so
  no `format` in a hole), its errors' columns are one short per escape ([[B131]]), and
  since `macros-2` a hole is read after the module is expanded, so a macro in a hole
  above its `defmacro` isn't the order error. Core has `Fmt` and `FPart`, which `check`,
  `lower`, `emit` (an f-string) and the interpreter each handle. The translator writes
  226 of them, the spec and test programs 39.
- **A rest parameter** ([[expr.rest]]) is said only by a `sig`'s `(Rest t)`, so only a
  `defn` takes one ([[B169]]): `def f: only a defn can take a rest parameter`.
- **`List` isn't a value** ([[B171]]): `(List x ...)` is the analyser's own
  constructor (`ListOf`), so `(map List xs)` is `unknown name List`. By today's value
  rule, a rest function as a value takes its fixed arguments only (`sum` is an `(Fn
  (Int) Int)`), so `List` as a value would be an `(Fn () (List a))`, and useless.
- **Defects:** `(def (x) 1)` says ` needs a (sig  Type)`, with no name ([[B4]]); `(deft
  v ((x Int)))` is accepted, a lowercase record name ([[B7]]); `(defn f (x x) x)` is
  accepted, and gives the second argument ([[B8]]).
- **Shapes** (since `macros-2`): `special.cdy` declares every special form's shape, with
  a `Pattern` category kept loose on purpose: to the expander it means "not expanded",
  and `analyse` keeps the rules. Only `import` is checked against its shape in
  `analyse`.

## Goals

- **One pattern language** ([[B17]]): a name, `_`, a literal, `(Tup p ...)`, a record or
  variant `(Name p ...)`, nested; one node in Core, `Pat`, checked, lowered, emitted and
  interpreted in one place each.
- **Patterns wherever a name is bound:** a `match` clause, a `let` binding and a
  parameter (`fn` and `defn`); a `match` with several clauses per variant, first match
  wins, exhaustive by a rule that nested patterns keep.
- **`format` in order** ([[B16]]): its holes read when it is expanded, as forms with
  their positions, a string in a hole read as a string; `Fmt` out of Core.
- **A `fn` with a rest parameter** ([[B169]]), by a way to write an expression's type.
- **`List` a value** ([[B171]]), useful where a function of one argument is wanted.
- **The three defects fixed** ([[B4]], [[B7]], [[B8]]).

## Not goals

- **Fields by name, or a rest wildcard,** in a pattern ([[B136]]): it stays an idea;
  nested patterns make it more wanted, so it is a question (Question 10).
- **Guards** (`(Some x) when (> x 0)`), or-patterns, `as`-patterns: later, if wanted;
  each is a clause or a nested `match` today.
- **A grammar for patterns in `special.cdy`:** the `Pattern` category stays loose,
  *lasting*; the grammar is the spec's (`match.patterns`, new) and `analyse-pattern`'s,
  one place each. A shape that could say it would need alternatives, literal words and
  a rule that refers to itself (B17's note of 2026-11-26).
- **The macros refactoring** ([[B257]]): only its `format` part is this branch's.

## Proposal

### A pattern

```candy
p ::= name | _ | literal | (Tup p ...) | (Name p ...)
```

- a **name** binds the value (a new local, scoped to the clause, the binding's body or
  the function's), and `_` matches it with no binding;
- a **literal** (a number, a string, a `Char`, `true`, `false`) matches a value `=` to
  it;
- `(Tup p ...)` matches a tuple of as many items, each item by its pattern;
- `(Name p ...)`, a record's or a variant's, matches a value built by `Name`, each
  field by its pattern, by position, in the `deft`'s order; a fieldless variant is
  `(None)` or `None`.

A name can be bound once in a pattern (today's `must be different`, now over the whole
pattern, nested too). The checker gives each pattern a type, from the subject's: a
`Tup` pattern a `(Tup ...)` of its items' types, a variant's its sum, applied to fresh
type variables as the `match` today; a literal its literal's type.

A pattern is **irrefutable** if it matches every value of its type: a name, `_`, a
`Tup` of irrefutable patterns, and a record's (a record has one shape) of irrefutable
patterns. A variant's pattern, and a literal, are **refutable**.

### Where patterns go

- **`match`:** `(match e (p body) ... (else body)?)`. Clauses are tried in order, the
  first that matches is taken. Several clauses may name one variant, with different
  nested patterns: `((Node (Leaf) v _) ...)` then `((Node l v r) ...)`.
  - **Exhaustive** without `else` (today's rule, kept for nesting): a variant is
    covered if some clause names it with irrefutable patterns for its fields; a `Tup`
    or record subject is covered by an irrefutable clause; literals never cover, so a
    `match` on an `Int` needs `else` (Question 3).
  - **Unreachable** clauses are an error: a clause after one that covers what it names
    (`match: this clause is never reached: (Circle r) at 3:5 matches it first`), and an
    `else` after a set that covers every variant.
  - A `Tup` subject's clause need not be the only one.
- **`let`:** `(let ((p init) ...) body)`, `p` irrefutable. A tuple is taken apart as
  `((Tup a b) init)`, as in `match` ([[B253]]: a pattern is a term read backwards); the
  old `((a b) init)` becomes an error saying so (Question 4).
- **Parameters:** `(fn (p ...) body)` and `(defn f (p ...) body)`, each `p`
  irrefutable, `(defn dist ((Vec x y)) ...)`; all the parameters' names are different
  ([[B8]], since a function's parameters are one pattern list).
- A refutable pattern in a `let` or a parameter is an error (Question 5): `let: (Some x)
  doesn't match every (Maybe Int): use match`.

### In Core and after

- **`Pat`** (`core.cdy`): `PBind` (a `Local`), `PWild`, `PLit` (a `Lit`), `PTup`,
  `PCon` (the record's or variant's module and name, and its fields' patterns), each
  with a `pos`. `Clause` becomes `(pat body)`, and `MatchE` keeps its `default`.
- **`let` and parameters desugar into `MatchE`:** a binding whose pattern isn't a name
  becomes a one-clause `MatchE` on its init; a parameter that isn't a name, a fresh
  `Local` with a one-clause `MatchE` round the body. So `Lambda`'s parameters stay
  `Local`s, and `lower`'s turning applied `fn`s back into assignments is unchanged; the
  `_tup` Local and the checker's special case for it go.
- **The checker** (`check.cdy`) types a pattern against the subject's type, binds its
  names, and narrows a local subject in a clause as today (`checking.narrowing`), to
  the clause's top variant.
- **`lower`** compiles each clause into a test and bindings over **paths** from the
  subject: a field read (`.r`) or a tuple item (`[0]`) for each nested pattern, a test
  each (`isinstance` for a variant, `==` for a literal), joined with `and`, and
  assignments for the names. `emit` writes the `if`/`elif` chain as today, with the
  conjunction for the test; a generic sum's nested names are annotated and cast as a
  flat clause's are now.
- **The interpreter** matches a `Pat` against a value directly (`eval-match`).

### `format` (Question 6)

`format` is expanded by the translator's expander, in order, as any form, into joined
`text`s: `(format "x: {x} sum: {(+ x y)}")` is `(++ "x: " (system.text x) " sum: "
(system.text (+ x y)))`. The expander reads each hole as forms, with positions from the
string's (`text-pos`), and a hole is scanned as forms are, so a `}` in a string in it
doesn't end it and a `format` can be in a hole (its quotes escaped, since the hole is in
a string). `{{` and `}}` stay literal braces. `Fmt` and `FPart` go from Core, and with
them their cases in `check`, `lower`, `emit` and the interpreter; `special.cdy` declares
`format` still, a special form the expander defines, as `quasi` is the analyser's.

The generated Python joins strings with `+`, where it writes an f-string now; the
translator's time is measured in the step.

### A `fn`'s type: `the` (Question 7)

`(the Type expr)`, a new special form, is `expr` checked as `Type`, its value `expr`'s
(Common Lisp's, Racket's and Idris's `the`). A `fn` under `the` whose type's last
argument is `(Rest t)` takes a rest parameter, as a `defn` does: `(the (Fn (Int (Rest
Int)) Int) (fn (a more) (fold + a more)))`. Anywhere else `the` is an ascription:
`(the (List Int) empty-list)`. `def f`'s rule (`only a defn can take a rest parameter`)
goes: `(def f (the (Fn ((Rest Int)) Int) (fn (ns) ...)))` does. Its shape is `(special
the (Type Expr))`.

### `List` a value (Question 8)

`List` is a built-in value as well as a built-in type, `(sig List (Fn ((Rest a)) (List
a)))` (a name both a type and a value in `Builtin` and `spelling.py`, each with its
spelling), and a call of it is still a Python tuple literal. The **value rule** for a
rest function changes: used as a value where an `(Fn (t1 ... tn) r)` is expected, it is
the function of `n` arguments, those past its fixed ones going into the rest; with no
expected type, its fixed ones only (today's). So `(map List (List 1 2))` is `(List
(List 1) (List 2))`, and `(twice sum)` is unchanged. `Tup` stays no value, *lasting*:
its type is its number of items.

### The defects

- **[[B4]]:** `analyse` checks every special form against its shape (`fits-shape`,
  since `macros-2`), before its own rules, as it does `import`: `(def (x) 1)` says
  `def: expected (def Name Expr)` (Question 9). Each form's own messages stay for what a
  shape can't say (a `sig`'s type, a pattern's rules).
- **[[B7]]:** a record's name is checked as a variant's is: `deft: type names are
  Capitalised, not v`.
- **[[B8]]:** a function's parameters are one pattern list, so a name twice is `names in
  a pattern must be different`.

## Pros and cons

- **For:** the epic's five T items close, and three defects; one pattern language with
  one node, where there are three bits of code today; the `_tup` hack and its special
  case in the checker go; `Fmt` goes from Core and four passes; nested patterns make the
  translator's own `match`es shorter; `the` gives the checker an ascription, which
  `porting-surface` can use for what is left of `Any`.
- **Against:** a large branch (eight steps); the translator's 241 `((a b) init)`
  bindings rewritten (by a script, in two bootstrap steps); nested patterns make Python's
  `isinstance` chains longer, where mypy's narrowing of unions of `NamedTuple`s is slow
  (the step measures it); `format` as joined strings may cost the generated Python some
  speed; and each step changes spec messages.

## Bootstrap

Steps 1 to 3 and 5 to 6 change the translator inside, and what a program can write,
with nothing the translator's own source then uses until a later rebuild: one commit
and one `boot/NN` each (from `boot/115`). Step 4 takes two: first `let` takes both
`((a b) init)` and `((Tup a b) init)` (rebuild), then a script rewrites the translator's
bindings, and the old form becomes an error (rebuild). Step 7 drops `format` from the
analyser while the old `bin` still has it: if the old `bin` can't read the new library
(`special.cdy`, `prelude_macros.cdy`), the step is staged `old-library`, as `macros-2`
step 1 was.

## Steps

1. **The defects** ([[B4]], [[B7]], [[B8]]): every special form checked against its
   shape in `analyse`; a record's name Capitalised; a parameter twice an error; their
   repros pass.
   *Done (2026-11-28). As built:* the check is the expander's, not `analyse`'s: it
   already walks every special form by its shape, at top level and nested, macro
   expansions too, so `expand-form` fails on one that doesn't fit, `def: expected (def
   Name Expr)`, the shape's text (`shape-text`). `assoc`'s shape grows to `(Expr Name
   Expr (Rest Expr))`, since it takes several pairs (its own rule checks them). 18 of
   the spec's messages became the shape's (`(if test then else?)` is `(if Expr Expr
   [Expr])`, `let: binding must be (name init)` is `let: expected (let ((Pattern
   Expr)*) Expr)`); `core.cdy`'s own checks for what a shape says are left, now not
   reached. A type's name is Capitalised, a record's and a sum's (`deft: type names are
   Capitalised, not v`); a parameter twice, `_` excepted, is `names in a pattern must be
   different: x is a parameter twice` (`bind-params`). The three repros are spec rows.
2. **A pattern node** ([[B17]]): `Pat` in Core, `Clause` a pattern and a body; the
   `Tup` clause and `let`'s tuple binding as one-clause `MatchE`s; `check`, `lower`,
   `emit` and the interpreter on `Pat`; the `_tup` Local gone. No change a program can
   see.
   *Done (2026-11-29). As built:* `Pat` (`PBind`, `PWild`, `PTup`, `PCon`, which carries
   its fields' names, since `emit`, the checker and the interpreter read fields by
   name) and `Clause` a pattern and a body; `let` built as applied `fn`s round the rest
   (`let-nest`), a tuple binding a one-clause `MatchE`; one helper for a `Tup`'s or a
   variant's names (`tup-pats`). The checker types a `Tup` match itself
   (`infer-tup-match`), and its `_tup` case and `int-lit` go; `emit` writes a `Tup`
   case's names from the temporary, typed as the tuple; the interpreter matches a
   pattern against a value (`pat-matches`, `pat-bind`), nested already. What a program
   sees, beyond the HLD's "no change": a name twice in a `let`'s tuple binding is an
   error, and a `Tup` pattern must name as many items as the tuple has, fewer too
   (`a (Tup Int Int Int) has 3 items, not 2`, a new row of [[checking.match]]; it took
   the first ones before, which the spec's rule didn't allow). The translator's time is
   unchanged (1.48 to 1.50 s); `bin` grew 124 lines (9915), a `let`'s tuple binding a
   match's temporary.
3. **Nested patterns** (`match.patterns`, new): records, literals, nesting; several
   clauses per variant, exhaustive and unreachable as above; `match.flat-patterns`
   gone.
   *Done (2026-11-29). As built:* `analyse-pattern` reads any pattern, recursively,
   resolving a variant's or a record's module as it goes (so the clauses' renaming pass
   goes); a record's `Entry` holds its fields, and `PCon` says whether it is a record's
   (no test). `check-coverage` replaces the one-clause-per-variant check: a clause after
   one that matches all it does is `match: this clause is never reached`, an `else`
   after clauses that match every value `the else is never reached`, and a match with
   neither a covering clause nor an `else`, on literals or tuples, `no clause matches
   every value (or add else)`; neither the translator nor a spec program had an
   unreachable `else`. The checker types every pattern with one `infer-pat`, against
   the type of what it matches. Patterns are compiled in `emit`, not `lower`
   (`emit-pat`: `lower`'s `Case` already holds the pattern, and the tests are Python's):
   a nested variant's value is bound with `:=`, `isinstance((_t3_0 := _t3.l), Leaf)`, so
   mypy narrows the name the bindings read; a match's temporary is typed `object` only
   if every clause tests a variant. The interpreter compares a literal by its kind
   (`same-literal`), since `Value` holds functions. `match.patterns` replaces
   `match.flat-patterns` (kept as its alias), with an example of a generic nested sum,
   a record, literals and tuples, on both implementations and under `mypy --strict`. The
   translator's time: 1.52 s (1.50); it uses no nested pattern yet, so mypy's cost on
   them is measured only on the spec's.
4. **Patterns everywhere:** `let` and parameters take irrefutable patterns; `((a b)
   init)` an error, the translator's rewritten; [[expr.let]], [[expr.functions]].
   *4a done (2026-11-29). As built:* a `let` binding whose target is a pattern, `(Tup
   ...)`, a record's or a variant's, is a one-clause `MatchE` (`let-nest`), and a
   pattern parameter a fresh `_argK` Local whose body is one (`bind-params`,
   `with-param-pats`), so the checker, `emit` and the interpreter needed nothing new; a
   pattern that may not match every value is an error (`must-match-all`), and the names
   of all the parameters are one pattern's, each once. The old `((a b) init)` stays
   until 4b. The translator's time: 1.52 s.
   *4b done (2026-11-29). As built:* a script (reading the forms, not their text, and
   not kept) rewrote 244 old bindings to `((Tup a b) init)`: 236 in the translator and
   its library, 5 in the test programs and spec examples (not the `errors` tables'
   rows), and B184's repro; it took a template's `((unq x) (unq e))`, a name spliced in,
   for one too, set back by hand in two files, and missed one in a `format` hole, done by
   hand. `((a b) init)` is now `let: a tuple's pattern is (Tup a b), not a list of
   names`, and `tup-pats` is gone. The translator's time: 1.52 s.
5. **`the`** ([[B169]]): the special form, its shape; a `fn` with a rest parameter;
   [[expr.rest]].
   *Done (2026-11-30). As built:* `(special the (Type Expr))`; Core's `The` holds the
   type, resolved and checked as a `sig`'s (`an-the`), and `lower` drops it, so `emit`
   and the interpreter see only its expression. The checker checks the expression as
   the type, its variables fresh (`infer-the`); as a value a `the` is the function of the
   arguments before a rest, as a callee, or for a `def` whose `sig` has one, it keeps
   it. A `fn` checked against a type with a rest parameter takes one, so `(def f (fn (ns)
   ...))` under a variadic `sig` does too; `def`'s rule is now that its value is a `fn`.
   A variadic `fn` is Python's `lambda a, *more:`, the interpreter's `VFn` with `rest`,
   both read from the `Lambda`'s type; a function type with a rest parameter is spelled
   `Callable[..., R]`, since `Callable` can't say `*args: T` (the checker has checked
   the arguments). `expr.the` is new; the translator's time: 1.52 s.
6. **`List` a value** ([[B171]]): the built-in, the value rule by the expected type;
   [[types.constructors]], [[expr.rest]].
   *Done (2026-11-30). As built:* not a built-in value beside the type, as planned (one
   name both in `Builtin`, `spelling.py` and the interpreter's table, each checked
   against the others): `List` in value position is analysed as `(the (Fn ((Rest a))
   (List a)) (fn (items) items))` (`list-value`), step 5's machinery, Python's `lambda
   *items: items`, *lasting*. The value rule is `check-rest-value`, for a name and a
   `the`: against an `(Fn (t1 ... tn) r)`, n at least the fixed arguments, the function
   of n. An operator as a value keeps the old rule, its runtime function taking two,
   *for now* ([[B266]], filed). The translator's time: 1.52 s.
7. **`format`** ([[B16]]): expanded by the expander, holes read as forms, `Fmt` out of
   Core; [[library.format]].
   *Done (2026-11-30). As built:* `expand-form` writes `(format "...")` as `(system.++
   "text" (system.text form) ...)` before the shape check (`format-form`), a hole alone
   as its `text` and no hole as the string; the hole's form is read at its place
   (`read-hole`, `text-pos`), and scanned as forms are (`scan-hole`: strings and nested
   braces), so a `}` in a string or a `format` can be in a hole. `Fmt`, `FPart`, the
   analyser's `format` and the reader the `Scope` carried for it (`parse`) are gone,
   with their cases in `check`, `lower`, `emit` and the interpreter. Two things it
   needed: the prelude and `form`, loaded for macro code unexpanded, are expanded with
   no macros; and an `unq`'s expression is expanded as code, which it never was
   ([[B267]], filed fixed: a `cond` in an `unq` was `unknown name cond`). `emit` already
   wrote a format as joined strings, so the Python is as it was. The translator's
   time: 1.57 s, from 1.53 s (each `format` now an `appendable` `++` call to check,
   where `Fmt` was a `String`); `bin` 5 KB smaller.
8. **Docs:** CLAUDE.md, the epic's eleventh branch *done*; "Looking back".
   *Done (2026-11-30):* CLAUDE.md (the history, the Macros and Sum types bullets, `let`,
   `Tup` and `the` in the decisions), the epic's eleventh branch *done*, [[B17]] to
   review, and "Looking back" below.

## Looking back

What the branch taught, and what a later one will meet again:

- **One node for one idea took three bits of code out.** The `Tup` pattern's `at`s,
  the flat variant clause and the `let` tuple were three ways to take a value apart;
  `Pat` is one, and nesting, records and literals came with it almost for free: the
  interpreter's matcher was recursive from the start. A `let` binding and a parameter
  became one-clause `match`es, so the checker, `emit` and the interpreter needed
  nothing for them.
- **Where a pass lives follows what it needs.** Patterns were planned for `lower`, and
  went into `emit`: `lower`'s `Case` already held the pattern, and the tests are
  Python's (`isinstance`, `:=` so mypy narrows a nested value, `==`). `List` as a value
  was planned as a built-in beside the type, three tables checked against each other,
  and is a `the` around a `fn`, step 5's work reused.
- **A rewrite of the translator's own code is a bootstrap step of its own.** 244
  bindings moved to `((Tup a b) init)` by a script that read forms, not text, with the
  old form allowed for one step and an error the next; the script still met a
  template's `((unq x) ...)`, which looks like a binding and isn't, and a `let` in a
  `format` hole, which it skipped as a string.
- **Moving a form exposes what leaned on it.** `format` out of the analyser found that
  an `unq`'s expression was never expanded ([[B267]]), and that the prelude and `form`,
  loaded for macro code, were never expanded at all. And `format` is now a macro written
  into the translator, a kind with no name yet ([[B268]]).
- **Conservative exhaustiveness is cheap to have.** No program in the translator or the
  spec had an unreachable `else`; a literal covering nothing asks for an `else` a
  `match` on numbers needs anyway.
- **A checker's cost moves with its forms.** `format` as `++` calls costs the translator
  3% (1.53 to 1.57 s), the checker typing an `appendable` call where `Fmt` was a
  `String`; the translator's own nested patterns, none yet, are mypy's to measure.

## Questions

1. **Scope:** all seven items in one branch (proposed); or two, `patterns` (steps 1 to
   4) and `functions` (`the`, `List`, `format`), smaller each but with the epic one
   branch longer.
   *Answer (2026-11-28, the owner): as proposed.*
2. **The pattern language:** names, `_`, `Tup`, records, variants, nested, and literals
   (proposed); or without literals for now (a `match` on a number stays an `if` or a
   `cond`).
   *Answer (2026-11-28, the owner): as proposed.*
3. **Exhaustiveness with nesting:** a variant covered only by a clause whose fields'
   patterns are irrefutable, literals never covering, an unreachable clause an error
   (proposed, conservative: a `match` it accepts is exhaustive, though it may ask for an
   `else` it doesn't need); or a full usefulness check (OCaml's, Rust's), exact but more
   code.
   *Answer (2026-11-28, the owner): as proposed.*
4. **`let`'s tuple binding:** `((Tup a b) init)` only, `((a b) init)` an error that
   says so, the translator's 241 rewritten (proposed: one pattern language, as `match`
   writes it); or both kept, `((a b) init)` a shorthand, *lasting*.
   *Answer (2026-11-28, the owner): as proposed.*
5. **A refutable pattern in a `let` or a parameter:** an error (proposed; Elm's, and
   Rust's without `let ... else`); or allowed, a panic when it doesn't match (Erlang's,
   Clojure's destructuring).
   *Answer (2026-11-28, the owner): as proposed.*
6. **`format`:** expanded by the translator's expander, in order, into joined `text`s
   (proposed: no new built-in, positions known); or a prelude macro, which needs a
   reader in macro code (`read.cdy` in the library, and the reader run on the
   interpreter for each of the translator's 226); or a special form still, with only
   the hole scanner mended.
   *Answer (2026-11-28, the owner): as proposed.*
7. **A `fn`'s type:** `(the Type expr)`, a general ascription (proposed); or a type
   written in the `fn`, `(fn (a more) : (Fn ...) body)`, for a `fn` only.
   *Answer (2026-11-28, the owner): as proposed.*
8. **`List` a value:** with the value rule by the expected type (proposed); or a value
   with today's rule (an `(Fn () (List a))`, of little use); or [[B171]] decided
   *lasting*, `List` a constructor only.
   *Answer (2026-11-28, the owner): as proposed.*
9. **[[B4]]:** every special form checked against its shape, messages the shape's
   (`def: expected (def Name Expr)`; proposed, one rule, the shapes being the truth); or
   a check in `def` and `defn` only.
   *Answer (2026-11-28, the owner): as proposed.*
10. **[[B136]]** (a pattern names every field): left an idea (proposed); or a rest
    wildcard in this branch, `(Call callee ..)`, small once patterns are a node.
    *Answer (2026-11-28, the owner): as proposed.*
