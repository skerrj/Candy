*Archived 2026-11-30, from the Claude Code session that built branch `patterns`
(2026-11-29 to 2026-11-30; HLD `doc/hl_rqmt/patterns.md`, tag `patterns`), by
`script/chat_archive.py`, before the merge.* The owner's messages and Claude's replies,
verbatim; each tool call is a one-line marker, and thinking and tool output are left
out. The session had built and merged `macros-2` first (`chat_macros_2.md`); this starts
where the owner asked for the next branch, on `master`, where the HLD was drafted and
accepted, then the branch from its creation to the tick of its tasks. The session's
context was summarized on the way (the harness's, not shown).

What came of it: one pattern language, a node of Core (`Pat`: a name, `_`, a literal,
`(Tup p ...)`, a record's or a variant's, nested), in `match` (clauses in order,
conservative exhaustiveness, an unreachable clause an error), `let` and parameters (a
pattern that matches every value; the translator's 244 `((a b) init)` rewritten to
`((Tup a b) init)`); every special form checked against its shape, with three defects
([[B4]], [[B7]], [[B8]]); `(the Type expr)`, so a `fn` takes a rest parameter
([[B169]]); `List` a value, a rest function's arity as a value the expected type's
([[B171]]); and `format` expanded by the expander, out of Core ([[B16]]), which found
that an `unq` was never expanded ([[B267]]). Filed: [[B266]] (an operator as a value
takes only two) and, on the owner's note that `format` is now "a macro whose expander is
written into the translator", [[B268]] (define a translator).

# The chat of branch `patterns`

*On `master`: the HLD, drafted and accepted.*

## Owner

> Next

## Claude Code

The epic's next branch is the 11th in its list. Reading what it says:

*ran: Read the epic's branches after macros-2*

*ran: Read the titles and states of patterns' items*

Next on the epic's list is its 11th branch, `patterns`. Its items, all open:

- B17 (taking a `tup` apart is a stopgap): a pattern node in Core, and patterns everywhere, function parameters too. This is the core of the branch.
- B16 (`format` is an f-string hack, from smz): its holes become real syntax.
- B169 (a `fn` can't be variadic).
- B171 (`List` isn't a value).
- Three small defects near names and arguments:
  - B4: `(def (x) 1)` says " needs a (sig  Type)", with no name;
  - B7: a lowercase record name is accepted;
  - B8: a function with the same argument twice is accepted.

The epic sizes it as M to L, and it's tagged T (types) and D (defects).

Two links to what we just did:
- **B16 and macros:** making `format` a macro would also close the ordering gap from step 3, where a hole sees macros defined below it. So `patterns` is a natural place to take up part of B257 (macros: one model of the two times, and the code shaped by it). I'd scope that part in the HLD rather than doing the whole refactoring.
- **B253's table:** "Terms and types" already says a pattern is a term read backwards. The pattern grammar is that rule made real, and the `let` binding `((a b) init)` becomes `((Tup a b) init)`.

As before, I'd draft the HLD on `master` (`doc/hl_rqmt/patterns.md`), with questions for you to answer. Say "go" to start it.

## Owner

> Go

## Claude Code

Reading the seven items in full first:

*ran: Read the seven backlog items*

Now how patterns work today. Looking at analysis in `core.cdy` (match clauses, `let`'s `Tup` binding, parameters) and the Core nodes:

*ran: Read Core's Expr and find the pattern-related functions*

*ran: Read let's bindings and match's clause analysis*

*ran: Read parameter binding and count where match, Tuple and Temp are handled*

*ran: Find what the epic says about patterns and format*

*ran: Read the epic's tup-and-format section, its exit test, and B136*

Now the backend side: how `MatchE` and `Fmt` go through `check`, `lower`, `emit` and the interpreter:

*ran: Find match and format handling across the passes, and lower's IR*

*ran: Read format's analysis and the checker's match inference*

*ran: Find how Tup patterns are checked, and the spec's pattern rules*

*ran: Read the pattern, let, function, rest and format rules*

The design hinges on how much the translator itself writes the `let` tuple binding `((a b) init)`, since this branch may change it. Counting:

*ran: Count let tuple bindings and format calls in the sources*

Checking how `translator.cdy`'s built-ins are implemented, since `format` as a prelude macro would need a reader in macro code:

*ran: Read translator.cdy's built-ins and how they're implemented*

*ran: Read the macros-2 HLD's opening sections and Bootstrap, as a model*

A few quick checks of today's behaviour, so the HLD's "Where things stand" is accurate:

*ran: Check records, nested and literal patterns, pattern parameters, List as a value today*

I have what I need. Writing the HLD to `doc/hl_rqmt/patterns.md`:

*wrote: `doc/hl_rqmt/patterns.md`*

*ran: Unlink the not-yet-written rule id, check line lengths and links*

The HLD draft is at `doc/hl_rqmt/patterns.md`, on `master`, uncommitted. Its links check out, and no line goes past 90 characters.

Today there are three kinds of pattern, each with its own code: a `match` clause, a `Tup` clause or `let` tuple binding (which isn't in Core at all), and a parameter (a name only). I checked these all fail now:
- nesting;
- taking a record apart;
- a literal pattern;
- a pattern as a parameter.

`(defn f (x x) x)` is accepted and quietly gives the second argument, which is B8.

**What it proposes:**
- **One pattern language:**

  ```
  p ::= name | _ | literal | (Tup p ...) | (Name p ...)
  ```

  - Nested.
  - Records allowed.
  - Becomes one node in Core, `Pat`.
- **Patterns wherever a name is bound:** in `match`, `let` and parameters. In `let` and parameters a pattern must match every value of its type (be irrefutable).
- **`let` and pattern parameters:** turned into a one-clause `match` during analysis. The `_tup` hack and the checker's special case for it go.
- **`match`:** clauses are tried in order, and one variant can have several clauses. An unreachable clause is an error.
- **`format`:** expanded by the translator's expander, in order, into `++` of `text` calls. Its holes are read as real forms with positions. `Fmt` leaves Core and the four passes that handle it.
- **`(the Type expr)`:** a new special form, giving any expression a type. A `fn` under it can take a rest parameter (B169).
- **`List`:** becomes a value. A rest function used as a value takes as many arguments as the expected type asks for, so `(map List xs)` works (B171).
- **The defects:**
  - B4: `analyse` checks every special form against its shape.
  - B7: a record name must be Capitalised.
  - B8: a parameter name twice is an error.

It has eight steps. Step 4 rewrites the translator's 241 `((a b) init)` bindings by script, over two bootstrap steps, and step 7 may need `old-library` staging.

**Questions, with what I propose:**
1. **Scope:** one branch (proposed), or split off a `functions` branch for `the`, `List` and `format`.
2. **Pattern language:** literals included (proposed), or left out for now.
3. **Exhaustiveness:** a conservative rule (proposed): a variant counts as covered only by a clause whose fields are all irrefutable, literals never cover, and an unreachable clause is an error. The alternative is a full usefulness check, as OCaml and Rust do.
4. **`let`'s tuple binding:** `((Tup a b) init)` only, with the old form an error (proposed), or keep `((a b) init)` as a shorthand, *lasting*.
5. **Refutable patterns in `let` or parameters:** an error (proposed), or allowed with a panic when they don't match.
6. **`format`:** expanded by the expander (proposed); or a prelude macro, which needs a reader in macro code; or kept special, with only the scanner fixed.
7. **A `fn`'s type:** `the` as a general ascription (proposed), or a type written inside `fn` only.
8. **`List` as a value:** with the new arity rule (proposed); with today's rule, which gives an `(Fn () (List a))` of little use; or decided *lasting* as a constructor only.
9. **B4:** check every special form against its shape (proposed), or fix only `def` and `defn`.
10. **B136 (a pattern names every field):** left as an idea (proposed), or add a rest wildcard `(Call callee ..)` in this branch.

The HLD has the design detail, the pros and cons, and the steps.

## Owner

> Making me wonder if we'd need macros (in current form) at all with this?

## Claude Code

Not much less, I think. Patterns and macros do different jobs, though patterns could change how macros are written.

**What patterns replace:** taking values apart at run time. That was never a macro's job, so none of today's macros go.

**What still needs a macro:** anything that has to see code rather than values:
- **`cond`:** it mustn't evaluate every branch, so a function can't do it.
- **`put`:** takes arguments of mixed types, each shown by its own type. A rest parameter needs one type. That's `interfaces`' problem, not something patterns fix.
- **`deftest` and `check`:** they define top-level names and capture an expression's source text for the failure message.
- **`defconst`-style macros:** code that writes definitions.
- **`format`:** becomes the expander's own rewrite under Question 6. It still isn't a function.

**Where patterns change macros:** a macro body today takes forms apart by hand, with `list-items`, `sym-name` and `at`. With nested patterns and records, a macro can write `(match f ((Lst (Sym "if" _) test then else) _) ...))` instead. Forms are just values of a sum type, so macro code gets shorter.

That points at a bigger idea: pattern-based macros, in the style of Scheme's `syntax-rules` and Rust's `macro_rules!`. A macro would be a list of form patterns and templates, with no code run while translating. Most macros, `cond` included, would fit. Writing them would need none of:
- macro files;
- helpers;
- the interpreter at translate time;
- the hygiene rules for helpers.

Procedural macros like today's would stay for the rest, `deftest`'s text capture for one.

So "macros in their current form" may become the expert tool, with a simpler pattern macro for everyday use. That belongs to B257 (macros: one model of the two times, and the code shaped by it), and it needs this branch's patterns first. My suggestion: add a note to B257 now, and keep this branch to patterns. Then, once `patterns` is done, decide whether the refactoring is pattern macros. Shall I add the note?

## Owner

> Yes

## Claude Code

*ran: Add the pattern-macros note to B257*

I've added the note to B257 (macros: one model of the two times, and the code shaped by it). It records:
- your question, and that patterns don't replace macros;
- that forms are values, so a macro's body can take them apart with nested patterns;
- pattern macros, in the style of `syntax-rules` and `macro_rules!`, as an option for the refactoring, to decide once `patterns` is done.

The note and the HLD draft (`doc/hl_rqmt/patterns.md`) are both uncommitted on `master`. The HLD's ten questions still need your answers. If you accept them as proposed, say so with "gawc", and I'll commit the HLD and start the branch.

## Owner

> Gawc

## Claude Code

*ran: Commit the patterns HLD draft and the B257 note on master*

I've committed the HLD draft and the B257 note on `master` as `a31e7d6` ("patterns: the HLD, a draft"). The tree is clean, and nothing is pushed.

The HLD is still a draft: its ten questions need your answers before the branch starts. They're listed in `doc/hl_rqmt/patterns.md`, "Questions", each with a proposal. Once you answer:
1. I mark the HLD accepted;
2. I file the step tasks;
3. I create the `patterns` branch.

"Accept all" takes every proposal as written.

## Owner

> Accept all

## Claude Code

Marking the HLD accepted, answering each question, and filing the eight step tasks. Reading one of `macros-2`'s task files as the model:

*ran: Read a macros-2 task file and what its acceptance commit touched*

*On branch `patterns`, from its creation.*

## Claude Code

*ran: Create branch patterns, accept the HLD, file B258-B265, note the items and the epic*

Two things to fix: 11 answers for 10 questions, and the task texts' first lines run long. Checking where the extra answer went:

*ran: Show where each answer landed*

*ran: Remove the stray answer and rewrap the task texts*

The HLD is accepted with all ten proposals. I've created the `patterns` branch from `master`. Nothing is committed yet.

**What's ready:**
- **`doc/hl_rqmt/patterns.md`:** status *accepted (2026-11-28)*, an answer under each of the ten questions, and the tasks B258 to B265 named.
- **The eight step tasks:**
  - B258 (patterns step 1: defects)
  - B259 (patterns step 2: a pattern node)
  - B260 (patterns step 3: nested patterns)
  - B261 (patterns step 4: patterns everywhere)
  - B262 (patterns step 5: the)
  - B263 (patterns step 6: List a value)
  - B264 (patterns step 7: format)
  - B265 (patterns step 8: docs)
- **The items they fix:** B17, B16, B169, B171, B4, B7 and B8 each have a note that they're planned in `patterns`.
- **The epic:** the eleventh branch has its *Planned* paragraph.

The backlog and doc-link tests pass, and the index is regenerated.

Say "gawc" to commit this as the branch's first commit, "Start branch patterns: HLD accepted, B258-B265 its tasks". Then "go" for step 1, the defects.

## Owner

> Gawc

## Claude Code

*ran: Commit the accepted HLD and its tasks on branch patterns*

Committed on `patterns` as `61cd014` ("Start branch patterns: HLD accepted, B258-B265 its tasks"). The tree is clean, and nothing is pushed.

Next is step 1, B258 (patterns step 1: defects):
- **B4:** every special form checked against its shape in `analyse`, so `(def (x) 1)` says `def: expected (def Name Expr)`.
- **B7:** a record's name must be Capitalised.
- **B8:** a parameter name used twice is an error.

Checking every form against its shape will change some of the spec's error messages, so I'll count which ones before changing them.

Say "go" for step 1.

## Owner

> Go

## Claude Code

Step 1 starts with how `analyse` hands each special form to its rule, and whether `core.cdy` can see `SHAPES`:

*ran: Find core's imports and the special-form dispatch*

*ran: Check for multi-field assoc, and read analyse-list and analyse-special*

*ran: Read expand-form, expand-by and shape-text*

Adding the check where `expand-form` meets a special form, widening `assoc`'s shape, then building T1 and counting what the spec says:

*ran: Check every special form against its shape in the expander, build T1, run the spec*

*ran: Show each failing expectation line*

*ran: Update the 18 expectations, rerun the spec, and look for the old messages elsewhere*

*ran: See how test_spec treats a defect's repro, and find a done defect with one*

*ran: Read how test_spec picks backlog repros*

*ran: See how a past fix moved a repro out of its item*

A fixed defect's repro section is deleted, and its example goes into the spec. Now B7 and B8: the variant's capitalisation check, and parameter binding:

*ran: Find the capitalisation checks and top-deft*

*ran: Find bind-params' callers and is-upper*

*ran: Capitalise record and sum names, and reject a parameter twice*

Now moving the three repros into the spec as error rows, and deleting them from the items:

*ran: Find error tables near each defect's rule*

*ran: Read the records' error table, and where Capitalised names are specified*

*ran: Move the repros into the spec, mark B4, B7 and B8 fixed, rebuild T1, rerun the spec*

The spec passes on T1 with the new rows. Fixing a double blank line in the three items, then rebuilding `bin` and running the suite:

*ran: Tidy the items, rebuild bin, run the spec and the suite*

All 374 tests pass. The three expected failures are gone: they were the repros of B4, B7 and B8, now spec rows. Running the checkers and the line-length checks, then writing the bookkeeping:

*ran: Run the checkers, time the translator, write step 1's note, move B258 to review*

Step 1 is built: a malformed special form is now an error everywhere, and the three defects are fixed. Nothing is committed yet. Everything passes:
- the suite, 374 tests;
- the spec on the new `bin`, 460 examples;
- the checkers;
- `bin` is rebuilt, and its fixpoint test passes.

Translating the translator takes 1.50 to 1.52 s, against 1.49 before.

**What changed:**
- **B4 (`(def (x) 1)` says " needs a (sig  Type)", with no name):** every special form is now checked against its shape. A form that doesn't fit is an error in the shape's own words, so `(def (x) 1)` says `def: expected (def Name Expr)`.
  - **Where the check lives:** the expander, not `analyse` as the HLD said. The expander already walks every form by its shape, top level and nested, macro expansions included, so it was the one place to put it.
  - **`assoc`'s shape:** it took several field/value pairs but was declared with one. It's now `(Expr Name Expr (Rest Expr))`.
- **B7 (a lowercase record name is accepted):** a record's or a sum's name must be Capitalised: `deft: type names are Capitalised, not v`.
- **B8 (a function with the same argument twice is accepted):** a parameter twice is an error, `_` excepted: `names in a pattern must be different: x is a parameter twice`. Before, `(defn f (x x) x)` was accepted and quietly returned the second argument.

**Messages that changed:** 18 spec messages now use the shape's wording. Some examples:
- `if: expected (if test then else?)` is now `if: expected (if Expr Expr [Expr])`;
- `let: binding must be (name init)` is now `let: expected (let ((Pattern Expr)*) Expr)`.

The new wording is consistent across forms, but a few lost a detail: `def` no longer says "the initial value is required", and `fn` no longer says "with exactly one body form". The shape says the same thing in its own terms.

**Two smaller notes:**
- **Unreachable checks:** `core.cdy`'s own versions of these checks can no longer be reached. I left them in place rather than remove them in this step.
- **The repros:** the three defects' repros are now spec rows.

**Bookkeeping:**
- B4, B7, B8 and B258 (patterns step 1: defects) are in review.
- The HLD has step 1's *Done* note.

Say "gawc" to commit and tag `boot/116`. Step 2 is next, B259 (patterns step 2: a pattern node). It's an internal refactor that adds `Pat` to Core, with nothing a program can see changing.

## Owner

> Gawc

## Claude Code

*ran: Commit step 1, check its bootstrap step and tag boot/116*

Step 1 is committed as `5e0f6aa` ("patterns step 1: the defects") and tagged `boot/116`. The bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

Not pushed:
- branch `patterns`;
- `master`'s `a31e7d6` (the HLD draft);
- tag `boot/116`.

Step 2 is B259 (patterns step 2: a pattern node). It adds `Pat` to Core:
- **`match` clauses:** become a pattern and a body.
- **`Tup` clauses and `let` tuple bindings:** both become one-clause `match`es.
- **The passes:** `check`, `lower`, `emit` and the interpreter all work on `Pat`.
- **The `_tup` hack goes:** that's the temporary and the checker's special case for it.

Nothing a program can see changes. As a check, the old source translated by the new `bin` should match the old `bin` byte for byte where the output doesn't depend on the new code.

Say "go" for step 2.

## Owner

> Go

## Claude Code

Step 2 touches every pass that handles `match`. Finding each place that reads a `Clause` or the `_tup` Local:

*ran: Find every reader of Clause, binds and the _tup Local*

Reading each consumer in full, starting with the checker's `_tup` case, its match inference and retyping:

*ran: Read the checker's tuple-item case, match helpers, retype and uses*

Now `lower`, `emit` and the interpreter's match code:

*ran: Read lower's IR and its match lowering*

*ran: Read emit's match and the interpreter's eval-match*

*ran: Read emit's SMatch case*

*ran: Check the interpreter's tuple value, lower's other SMatch walkers, and the Tup spec rows*

Reading the last core pieces, `global-clauses` and `rename-clauses`:

*ran: Read global-clauses, rename-clauses, sibling-variants and interp helpers*

*ran: Add Pat and Clause to Core, and build let as applied fns and tuple MatchEs*

Now `match`'s side in `core.cdy`: the `Tup` clause, variant clauses, and the helpers that read a clause's variant:

*ran: Make match's clauses patterns in core.cdy and drop the old binding helpers*

Now the checker: the `Tup` pattern's check moves from the `_tup` read into `match`, and clauses are read through the new helpers:

*ran: Check a Tup pattern in match, read clauses through the helpers, retype patterns*

*ran: Read what's left around int-lit*

`int-lit` has no users left, so it goes. Now `lower`, `emit` and the interpreter:

*ran: Move lower, emit and the interpreter onto Pat*

*ran: Find NIL and build T1*

*ran: Write PWild as a value, and build T1 again*

T1 builds. Now T1 translating itself (the real test of the new `lower` and `emit`, under `mypy --strict`), then the spec on T1:

*ran: Have T1 translate itself, mypy the result, and run the spec on T1*

*ran: Start the fold from a typed constant, rebuild T1, check T2 under mypy*

T2 passes `mypy --strict`. Rebuilding `bin` and running the suite:

*ran: Rebuild bin, run the spec and the suite*

Everything passes on the new `bin`. Checking what a program could notice, by running a few edge cases on the old `bin` (`boot/116`) and the new:

*ran: Compare edge cases between boot/116 and the new bin, and time the translator*

*ran: Make the checker require a Tup pattern's exact length, add the row, rebuild T1*

The translator has no shorter `Tup` patterns, and the spec passes on T1 with the new row. Rebuilding `bin`, then the full run and the checkers:

*ran: Rebuild bin, run the spec, suite and checkers*

*ran: Rewrap two comments, write step 2's note, move B259 to review, rebuild and recheck*

Step 2 is built: Core now has its own pattern node, and `match`, the `Tup` clause and `let`'s tuple binding all use it. Nothing is committed yet. Everything passes:
- the suite, 374 tests;
- the spec on the new `bin`, 461 examples;
- the checkers;
- `bin` is rebuilt, and its fixpoint test passes, so T2 passes `mypy --strict` and reproduces itself.

**What changed inside:**
- **The node:** `Pat` in Core, with `PBind`, `PWild`, `PTup` and `PCon`. `PCon` carries its fields' names, since `emit`, the checker and the interpreter all read fields by name. A `Clause` is now a pattern and a body.
- **`let`:** built as applied `fn`s around the rest of the bindings. A tuple binding is now a one-clause `match` instead of the `_tup` hack.
- **One helper:** `tup-pats` handles a `Tup`'s names and a variant's alike.
- **The checker:** types a `Tup` match itself, so the `_tup` special case and `int-lit` are gone.
- **`emit`:** writes a `Tup` case's names from the match temporary, typed as the tuple.
- **The interpreter:** matches a pattern against a value directly, with nesting already handled.

**What a program can notice:** the HLD said "no change", but I compared four edge cases between `boot/116` and the new `bin`:
- **A name twice in a `let` tuple binding:** `(let (((a a) (Tup 1 2))) a)` returned 2 and is now an error. That's the rule `match` already had.
- **A `_` past the tuple's end:** `(Tup a b _)` on a pair was accepted and is now `has 2 items, not 3`.
- **Fewer names than the tuple has items:** `(Tup a b)` on a triple quietly took the first two. The spec's rule (`match.tup`) said a pattern names every item, so the checker now says `a (Tup Int Int Int) has 3 items, not 2`. That's a new row in `checking.match`. My first version broke this case, as an internal error in the interpreter, before I made the checker strict. The translator itself had no such patterns.
- **A value typed `Any` taken apart:** it still works unchecked, as before.

**Cost:**
- **Time:** translating the translator is unchanged at 1.48 to 1.50 s.
- **Size:** `bin` grew by 124 lines, to 9915, because a `let` tuple binding now goes through a match temporary.

On the way, `mypy --strict` hit the fold-typing problem again, B184 (mypy types a fold's start by its shape). I fixed it with a typed `NO_NAMES` constant.

**Bookkeeping:**
- B259 (patterns step 2: a pattern node) is in review.
- The HLD has step 2's *Done* note.

Say "gawc" to commit and tag `boot/117`. Step 3 is B260 (patterns step 3: nested patterns):
- nesting, records and literals in patterns;
- several clauses per variant;
- exhaustiveness and unreachable clauses;
- `lower` compiling paths for `emit`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 2, check its bootstrap step and tag boot/117*

Step 2 is committed as `0d9e533` ("patterns step 2: a pattern node") and tagged `boot/117`. The bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

Not pushed:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` and `boot/117`.

Step 3 is B260 (patterns step 3: nested patterns). It's the step where programs can write new things:
- **Patterns:** nested, records `(Vec x y)`, and literals `3`, `"a"`, `true`.
- **Clauses:** several per variant, first match wins.
- **Exhaustiveness:** a variant counts as covered only by a clause whose fields are all irrefutable, and an unreachable clause is an error.
- **`lower`:** compiles each clause into a test and bindings over paths from the subject, `isinstance` and `==` joined with `and`, which `emit` writes as the `if`/`elif` chain.
- **The spec:** a new `match.patterns` rule, with `match.flat-patterns` gone.

The main risk is mypy: its narrowing on nested `isinstance` paths, and its speed on unions of `NamedTuple`s. I'll measure both.

Say "go" for step 3.

## Owner

> Go

## Claude Code

Step 3 is the largest piece of the branch. First, the facts I need: the literal forms, what analysis knows about a record, and how the checker's `Shape` describes records and variants:

*ran: Read the literal forms, analysis's variant and record lookups, and the checker's Shape*

A record's `Entry` has no field names, and a record pattern needs them. Counting what adding them to `Record` would touch:

*ran: Find where Record entries are built and matched, and read add-deft*

*ran: Find the interpreter's equality and literal eval, and the checker helpers*

*ran: Check where the interpreter's equal lives, and the checker helpers' signatures*

*ran: Read the interpreter's Value*

Reading the current `match` analysis in full, which this step replaces:

*ran: Print core's whole match analysis*

*ran: Write analyse-pattern, check-coverage and the new match-clauses in core.cdy*

Now the checker: one `infer-pat` that types any pattern against the value it matches, recursively, in place of the `Tup` and sum versions:

*ran: Type patterns recursively in check.cdy*

`bind-fields` and `typed-binds` have no callers left. Removing them:

*ran: Remove the checker's unused binding helpers*

*ran: Locate emit's match section and its uses outside it*

*ran: Compile patterns into tests and bindings in emit.cdy*

Now the interpreter: `PCon`'s new field, and `PLit`, compared by a literal's own kind, since `Value` holds functions and so can't take `=`:

*ran: Match literals in the interpreter, and build T1*

*ran: Find the existing emit-parts*

*ran: Rename the new helper emit-sub-pats, and build T1*

*ran: Have T1 translate itself, mypy the result, and run the spec on T1*

*ran: Show the failing rows in context*

*ran: Read match.form, match.exhaustive and the file's head*

*ran: Write match.patterns, the coverage rule and the changed rows, then rerun the spec on T1*

*ran: Fix the links, rebuild bin, run the spec and the suite*

*ran: See the new pytest warning*

The test warns that an id went with no alias. `match.patterns` replaces `match.flat-patterns`, so the old id becomes an alias of the new rule, as `spec/README.md` asks for a renamed id:

*ran: Alias the old id, run the checkers, line lengths, timings and mypy's time on the translator*

*ran: Rewrap the long paragraphs and show two of them*

Last checks after the rewrap, then the HLD note and B260 to review:

*ran: Write step 3's note, move B260 to review, rebuild and recheck*

Step 3 is built: patterns now nest, and take records and literals. Nothing is committed yet. Everything passes:
- the suite, 374 tests;
- the spec on the new `bin`, 468 examples;
- the checkers;
- `bin` is rebuilt, and its fixpoint test passes, with T2 under `mypy --strict`.

**What a program can write now:**

```
(match t ((Node Leaf v _) v) ((Node l _ _) (leftmost l)) (Leaf 0))
(match p ((Vec 0 0) "origin") ((Vec x y) ...))
(match n (1 "one") (2 "two") (else "many"))
(match (Tup 1 (Some "a")) ((Tup 0 _) "zero") ((Tup _ (Some s)) s) ((Tup _ _) "none"))
```

That's the new `match.patterns` example. It runs on both implementations, and its Python passes `mypy --strict`, generic `Tree` included.

**Rules:**
- **Order:** clauses are tried in order, first match wins, and several can name one variant.
- **Coverage:** checked conservatively, as Question 3 decided. Three errors are new:
  - `this clause is never reached`;
  - `the else is never reached`;
  - `no clause matches every value (or add else)`.

  The rule replaces "more than one clause for Circle". Neither the translator nor any spec program had an unreachable `else`.
- **`Tup` patterns:** no longer have to be a `match`'s only clause.

**How it's built:**
- **Analysis:** `analyse-pattern` reads any pattern recursively and resolves each variant's module as it goes, so the separate renaming pass is gone. Record entries now carry their field names.
- **The checker:** one `infer-pat` types every pattern against what it matches.
- **Compiling, in `emit` rather than `lower` as the HLD said:** `lower`'s `Case` already holds the pattern, and the tests are Python's. A nested value is bound with a walrus, `isinstance((_t3_0 := _t3.l), Leaf)`, so mypy narrows that name.
- **The match temporary:** typed `object` only when every clause tests a variant.
- **The interpreter:** compares a literal by its kind, since `Value` holds functions and can't use `=`.

**Spec:**
- Ten error rows changed as designed.
- The old id `match.flat-patterns` is kept as an alias of `match.patterns`, which the doc-link test asked for.

**Cost:** translating the translator takes 1.52 s, against 1.50 before. The translator doesn't use nested patterns yet, so mypy's speed on them is only measured on the spec's examples.

**Bookkeeping:**
- B260 (patterns step 3: nested patterns) is in review.
- The HLD has step 3's *Done* note.

Say "gawc" to commit and tag `boot/118`. Step 4 is B261 (patterns step 4: patterns everywhere):
- patterns in `let` and in parameters, which must match every value;
- `((a b) init)` becomes an error, with the translator's 241 such bindings rewritten to `((Tup a b) init)` by script.

That step takes two bootstrap steps.

## Owner

> Gawc

## Claude Code

*ran: Commit step 3, check its bootstrap step and tag boot/118*

Step 3 is committed as `c32cc65` ("patterns step 3: nested patterns") and tagged `boot/118`. The bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

Not pushed:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/118`.

Step 4 is B261 (patterns step 4: patterns everywhere), in two commits:
1. **4a, new syntax:** `let` and parameters take any pattern that matches every value (`((Tup a b) init)`, `(defn dist ((Vec x y)) ...)`). A refutable one is an error that says to use `match`. The old `((a b) init)` still works, so the next `bin` can read both.
2. **4b, the rewrite and the error:** a script rewrites the translator's 241 `((a b) init)` bindings to `((Tup a b) init)`, then `((a b) init)` becomes an error saying so.

Each commit is a bootstrap step: `boot/119` and `boot/120`.

Say "go" for step 4a.

## Owner

> Go

## Claude Code

Step 4a. Reading the two callers of `bind-params`, since a pattern parameter means wrapping the body:

*ran: Read an-fn and top-defn around bind-params*

*ran: Take patterns in let and parameters, and build T1*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

T1 builds. Checking that it still translates itself and passes the spec, before adding the new rule's examples:

*ran: Self-translate with T1, mypy, spec, and find the let/parameter rules*

*ran: Read the spec's let and fn rules*

Checking what id the HLD gives step 4's rule:

*ran: Read the HLD's step 4*

Updating `expr.let` and `expr.functions` in the spec (the rules step 4 names), with examples and error rows:

*ran: Write the let and parameter patterns into the spec and run it on T1*

*ran: See the exact text of the fn paragraph*

*ran: Show the count example's exact lines*

The `count` example I anchored on is in a later section. Putting the parameter example after this section's own first example:

*ran: Apply the spec edits with the right anchor and show the section*

The section reads right. Running the spec on T1, then under Python and mypy for the new examples:

*ran: Run the spec on T1, rebuild bin, and run the Python target's spec checks*

*ran: Show the broken expect block*

My insert copied the first example's `expect` block, leaving a duplicate after the new one. Removing it:

*ran: Drop the duplicate expect block and rerun the spec checks*

A name repeated after a pattern parameter gives the plain parameter's message. It's the clearer of the two, so the row should expect it:

*ran: Fix the row, add the other order, and run the spec and the suite*

Everything passes. Checkers, line lengths and timing, then the notes:

*ran: Run the checkers, the fixpoint test, the timing, and read B261*

*ran: Rewrap, write the notes, rebuild bin and recheck*

Step 4a is built, not committed: `let` bindings and function parameters now take patterns that match every value.

```
(let (((Tup q (Vec a b)) (Tup 2 (Vec 3 4)))) (* q (+ a b)))
(defn dot ((Vec a b) (Vec c d)) (+ (* a c) (* b d)))
(map (fn ((Tup k v)) (* k v)) pairs)
```

**Tests:** the suite (374), the spec on the rebuilt `bin` (477 examples), the checkers and the fixpoint test all pass. The new examples also run as Python under `mypy --strict`. Translating the translator still takes about 1.52 s.

**New errors:**
- A pattern that might not match is an error: `let: the pattern doesn't match every value: take it apart with match`. That covers `(Some v)`, or `(Tup 0 b)` with its literal.
- A name repeated across parameters is an error, inside a pattern or outside one.
- A literal as a parameter is an error: `a parameter must be a name or a pattern`.

**How it's built:** a pattern binding turns into a one-clause `match`, and so does a pattern parameter, given a fresh hidden name (`_argK`). So the checker, `emit` and the interpreter needed no changes; all of it is in `core.cdy`.

**Docs:** the spec's `expr.let` and `expr.functions` now describe patterns, with examples and error rows. The HLD has a *4a done* note. B261 (patterns step 4: patterns everywhere) is `in-progress`, and goes to review after 4b.

The old `((a b) init)` form still works. 4b's script rewrites the translator's 241 uses of it to `((Tup a b) init)`, so the old form must still work for the `bin` that translates them.

Say "gawc" to commit this as `boot/119`, then 4b (the rewrite, and `((a b) init)` becomes an error) is `boot/120`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 4a, check its bootstrap step and tag boot/119*

Step 4a is committed as `c76f92f` ("patterns step 4a: patterns in let and parameters") and tagged `boot/119`. Its bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

Not pushed yet:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/119`.

Next is 4b, which finishes B261 (patterns step 4: patterns everywhere):
- A script rewrites the translator's `((a b) init)` bindings to `((Tup a b) init)`.
- The old form becomes an error: `let: write a tuple's pattern as (Tup a b)`.
- `bin` is rebuilt; that commit is tagged `boot/120`.
- B261 moves to review.

Say "go" for 4b.

## Owner

> Go

## Claude Code

4b. A script rewrites every old tuple binding to `((Tup ...) init)`: it reads the forms, skipping strings, characters and comments, finds each `let` binding whose target is a list of names, and inserts `Tup` after its paren. First a dry count:

*ran: Write the rewrite script and count the old bindings it finds*

*ran: Apply the rewrite, recount, and build T1 from the rewritten source*

*ran: See the failing example and the spec's rewrites*

One false hit: in `50-macros.md`, `((unq x) (unq e))` is a template binding a name spliced in by `unq`, not a tuple. Reverting it and checking for others like it:

*ran: Find and revert rewrites of unq bindings, and rerun the spec*

The same false hit is in `tst/cdy/cdyc/macros.cdy`. Reverting it, then making the old form an error:

*ran: Revert the test program's unq binding, and read let-nest*

The old branch becomes the error, and `tup-pats` goes with it (it has no other caller):

*ran: Make the old tuple binding an error and remove tup-pats*

`form-text` is only `test_macros.cdy`'s. Looking for `form.cdy`'s printer:

*ran: Find a Form-to-text function*

No printer exists, but the old form is names only, so `sym-name` is enough:

*ran: Use sym-name, build T1 and run the spec*

The new error works. That row is in an `errors` table, which the script skips, and it tests the checker's message, so it gets `Tup`. Then the old form's own rows in `expr.let`:

*ran: See the row and any other old-form text left*

*ran: Read the two paragraphs naming the old form*

*ran: Update the spec's text and rows, then T1 self-translation, bin and the suite*

The script skipped string contents, and line 480 of `emit.cdy` has a `let` inside a `format` hole. Finding every old binding inside a string:

*ran: Find old bindings inside format holes*

Just the one. Fixing it, then rerunning the chain:

*ran: Fix the format hole and rerun T1, bin, the spec and the suite*

All passes. Checking the docs outside the spec for old bindings a reader might copy:

*ran: Look for the old form in the docs*

None. Checkers, timing, then the notes and B261 to review:

*ran: Write the notes, move B261 to review, run the checkers and time it*

4b is built, not committed: `((a b) init)` is now an error, `let: a tuple's pattern is (Tup a b), not a list of names`. The suite (374 tests), the spec on the rebuilt `bin` (478 examples), the checkers and the fixpoint test all pass. Translating the translator takes 1.52 s, the same as before.

**The rewrite:** a script that reads the source as forms, not text, changed 244 bindings to `((Tup a b) init)`:
- 236 in the translator and its library;
- 5 in test programs and spec examples;
- 1 in the repro of B184 (an empty-list start fails mypy).

The spec's error rows were left alone, since they test messages; one checker row now writes `Tup` by hand. I fixed three of the script's mistakes by hand:
- It wrongly rewrote `((unq x) (unq e))` in two files (`spec/50-macros.md` and `tst/cdy/cdyc/macros.cdy`). There `(unq x)` splices a name into a macro template, so it isn't a tuple. Both are set back.
- It missed one binding inside a `format` hole in `emit.cdy`, because the script skips strings.

The script is a throwaway in `tmp/c7/tup_binds.py`; it isn't committed.

**Cleanup:** the old form's analysis (`tup-pats`) is gone. The spec's text and rows for `expr.let` and `match.tup` now describe `(Tup ...)` as the way.

**Bookkeeping:** the HLD has its *4b done* note, and B261 (patterns step 4: patterns everywhere) is in review.

Say "gawc" to commit this as `boot/120`. Step 5 is B262 (patterns step 5: `the`): `(the Type expr)`, so a `fn` can take a rest parameter.

## Owner

> Gawc

## Claude Code

*ran: Commit step 4b, check its bootstrap step and tag boot/120*

Step 4b is committed as `ab494af` and tagged `boot/120`. Its bootstrap step passed with no staging, the tag is annotated, and the working tree is clean.

That finishes step 4, so B261 (patterns step 4: patterns everywhere) is in review. Nothing is pushed yet: branch `patterns`, `master`'s `a31e7d6`, and tags `boot/116` to `boot/120`.

Step 5 is B262 (patterns step 5: `the`):
- **The form:** `(the Type expr)` says what type an expression has, and is checked; its shape is `(special the (Type Expr))`. Every target treats it as its own expression.
- **Rest parameters:** with `the`, a `fn` can take a rest parameter, written `(the (Fn (Int (Rest Int)) Int) (fn (a xs) ...))`. That is B169, which says only a `defn` can now.
- **What it touches:** `special.cdy`, the analysis, the checker, `emit` and the interpreter, the editor grammar's list of special forms, and the spec (`expr.rest`, plus a new rule for `the`).

Say "go" for step 5.

## Owner

> Go

## Claude Code

Reading what step 5 builds on: the HLD's text for `the`, B169 and B262, and how a `defn`'s rest parameter works now:

*ran: Read the HLD's the, B169 and B262*

*ran: Find the rest parameter's handling and the shapes' kinds*

A `defn`'s rest parameter is driven by its `sig`'s type. Seeing how a call to one is packed, and how the interpreter knows a closure is variadic:

*ran: Read the checker's variadic call handling and the interpreter's VFn*

And how Python spells a variadic `defn`, and how the type of a function value flows (a variadic function as a value is its fixed part, check.cdy:362):

*ran: Read emit's variadic spelling and the spec's expr.rest*

*ran: Read emit's rest parameter and infer-callee*

*ran: Find the Lambda's handling in each pass*

*ran: Read check-expr, check-lambda, lower's Lambda and emit's Lambda*

*ran: Read check-sig-type and the special form dispatch*

*ran: Read analyse-type, type resolution, the dispatch and Expr*

*ran: Read rename-type, which resolves a type's module*

*ran: Locate the checker's typing passes*

*ran: Count the Expr walks by their Assoc case*

About ten cases in all. Reading `check-lambda`, `emit-type`'s function case and `instantiate`:

*ran: Read check-lambda, instantiate and emit-type's TFn*

Writing it. Core first: the node, its analysis, and the end of `def`'s rule:

*ran: Read emit-type's TFn, def's rest rule and special.cdy's expressions*

*ran: Add the The node, its analysis and the special form*

`check-type` looks names up as written, so the check goes before the renaming:

*ran: Check the written type before renaming it*

Now the checker. Reading `infer`'s shape, to see where a node's type is recorded:

*ran: Read infer, retype's tail, and uses*

*ran: Find every Expr walk by its MatchE or Fmt case*

*ran: Read lower's tail and effect modes and the interpreter's eval-tail*

*ran: Write the checker, lower, interpreter and emit cases, and build T1*

*ran: Add emit's internal-error case and rebuild T1*

Trying it on both implementations, with mypy on the Python:

*ran: Run a the program on Python, under mypy, and on the interpreter*

*ran: Compare a the's full type for a variadic sig, and rerun the program*

*ran: Spell a variadic Callable with ..., rerun mypy, and try the errors*

The errors all read right. One tweak: the `(Rest t)` placement message should name `the` too. Then the spec, and the editor grammar (its test checks it lists every special form):

*ran: Find the message's uses, the grammar's list and the spec's index of forms*

*ran: Write expr.the, update expr.rest, the grammar and the index, and run the spec*

Expected: the four rows of the old message. Updating them, then the whole chain:

*ran: Update the old rows, then T1, bin, the spec and the suite*

All passes. Checkers, line lengths, timing, then the notes, with B262 and B169 to review:

*ran: Write the notes, move B262 and B169 to review, run the checkers and time it*

Step 5 is built and checked, not committed. `(the Type expr)` is a new special form: `expr`, checked as `Type`. That lets a `fn` take a rest parameter, which fixes B169 (a `fn` can't be variadic).

```
(def total (the (Fn ((Rest Int)) Int) (fn (ns) (fold + 0 ns))))
(total 1 2 3)                                                       ; 6
((the (Fn (Int (Rest Int)) Int) (fn (a more) (+ a (len more)))) 10 1 1)   ; 12
(the (List Int) empty-list)
```

The suite (374 tests), the spec on the rebuilt `bin` (486 examples) and the checkers pass, and the fixpoint test holds. Translating the translator takes 1.52 s, unchanged.

**How it behaves:**
- **Type variables:** each `the`'s are fresh, as a `sig`'s are where its name is used.
- **Calls:** called by a `def`'s name or as the `the` itself, a variadic function takes any number of arguments in its rest. Bound by `let` or passed on, it's the function of the arguments before the rest, as a variadic `defn` already is.
- **`def`:** a `def` whose `sig` has `(Rest t)` now works when its value is a `fn`, with or without `the`. Any other value is `def f: only a fn takes a rest parameter`, replacing the old "only a defn" error.

**How it's built:** Core has a `The` node, which the checker uses and `lower` drops. `emit` and the interpreter only see a `fn` whose type says it is variadic:
- Python gets `lambda a, *more:`.
- The interpreter's closure gets its `rest` flag.

**One Python compromise:** Python's `Callable` type can't say `*args: int`, so a function type with a rest parameter is written `Callable[..., R]`. mypy doesn't check those calls' arguments, but Candy's checker already has. The alternative is a generated `Protocol` per type, which is heavier.

**Spec and docs:**
- The spec has a new rule, `expr.the`, with examples and errors.
- `expr.rest` no longer says a `fn` can't take a rest parameter.
- The `(Rest t)` placement message now names "a sig's or a the's function type", which changed four rows.
- The editor grammar and the spec's index list `the`.
- The HLD has step 5's *Done* note.
- B262 (patterns step 5: `the`) and B169 are in review.

Say "gawc" to commit this as `boot/121`. Step 6 is B263 (patterns step 6: `List` a value): `List` becomes a value you can pass around, as in `(map List xs)`, with a function's arity as a value decided by the type expected where it's used (B171).

## Owner

> Gawc

## Claude Code

*ran: Commit step 5, check its bootstrap step and tag boot/121*

Step 5 is committed as `df168a2` ("patterns step 5: the") and tagged `boot/121`. Its bootstrap step passes with no staging, the tag is annotated, and the working tree is clean.

Not pushed yet:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/121`.

Step 6 is B263 (patterns step 6: `List` a value), which also fixes B171. Today `List` can only be called, not passed around like `(map List xs)`. After step 6:
- `List` is an ordinary variadic built-in, `(Fn ((Rest a)) (List a))`.
- A variadic function used as a value takes its arity from the type expected there, not always the arguments before the rest. Against `(Fn (Int Int) (List Int))`, `List` takes two.
- Where nothing fixes the type, the rule stays as it is today.

I'll read B171 and the HLD's step 6 text before writing anything. Say "go" for step 6.

## Owner

> Go

## Claude Code

*ran: Read B171 and the HLD's List section*

The HLD has `List` as both a built-in type and a built-in value. Reading how the built-ins map is shaped, and how a name in an expression becomes a `Prim`:

*ran: Read Builtin, BUILTIN_CONSTRUCTORS and library-builtins*

*ran: List the variadic built-ins*

*ran: Read analyse-expr and its name resolution*

*ran: Read check-expr's head, name-type and declared-name*

Writing both:

*ran: Make List a value and the rest value rule by the expected type; build T1*

Trying it on both implementations, with mypy:

*ran: Run a List-as-value program on Python, under mypy, and on the interpreter*

`List` isn't in the file's names table as a declared built-in, so `declared-name` gives nothing. Checking the name itself, provided no local or top-level name of the file's takes it:

*ran: Recognise List by name, rebuild, and rerun*

No `zip-with`; replacing that line with a `fold` over pairs:

*ran: Rerun the program on both implementations and under mypy*

The interpreter's output is right. Python's `show` needs a static type, and `(mk)`'s item type is never fixed. That's the same as an unfixed `empty-list`; checking that, then ascribing the line:

*ran: Compare with empty-list, then rerun ascribed*

Same as `empty-list`, as expected. Both implementations agree. Seeing mypy's two errors:

*ran: Show mypy's errors and the lines*

*ran: Run the spec on T1 and read types.constructors*

*ran: Read the paragraph before types.constructors and the type-as-value rows*

Updating `types.constructors` and the value rule in `expr.rest`, with examples. First, what `Tup` alone says now:

*ran: Try Tup and + as values, and find the next backlog id*

*ran: Write the spec's rules and examples, file B266, and run the spec on T1*

*ran: Fix the two rows, then T1, bin, the spec and the suite*

All passes. Checkers, lines, timing, notes; B263 and B171 to review:

*ran: Write the notes, move B263 and B171 to review, run the checkers and time it*

Rewrapping the two long comments and the note, then rebuilding and timing again (1.54 to 1.57 s is a little above the usual 1.52 s):

*ran: Rewrap, rebuild, and time against the previous bin*

The stash refused because of the intent-to-add file, so nothing was stashed or lost. Checking that the tree is intact, and timing the previous `bin` from git instead:

*ran: Check the tree, and time the previous bin against the new one*

Step 6 is built and passing, not yet committed. `List` is now a value: `(map List (List 1 2))` gives `(List (List 1) (List 2))`. That fixes B263 (patterns step 6) and B171 (`List` isn't a value), both now in review.

The suite (374 tests), the spec on the rebuilt `bin` (490 examples), the checkers and the fixpoint test all pass. The interpreter and Python give the same output, and the Python passes `mypy --strict`.

**The value rule.** A function with a rest parameter, used as a value, now takes as many arguments as the type expected there asks for, as long as that covers its arguments before the rest. `sum` is `(Fn (Int (Rest Int)) Int)`:
- `(twice sum)` passes a one-argument function.
- `(on-pair sum)` passes a two-argument one.
- With no expected type, the old rule holds: the arguments before the rest.

**Two departures from the HLD:**
- **How `List` is a value.** The HLD planned to make `List` a built-in value beside the built-in type. That would have meant one name in the built-ins map, `spelling.py` and the interpreter's table at once, each checked against the others. Instead, `List` in value position is read as `(the (Fn ((Rest a)) (List a)) (fn (items) items))`, built on step 5. Python gets `lambda *items: items`. Same language, much smaller change; recorded as *lasting*.
- **Operators stay on the old rule.** An operator as a value is the runtime's two-argument function (e.g. `int_add`), so `(fold + 0 xs)` works as before, but `+` can't be used as a three-argument value. That's filed as B266 (an operator as a value takes only its two arguments), *for now*. Fixing it means n-ary runtime functions.

`Tup` stays no value, *lasting*, since its type is its number of items.

**Docs.**
- `types.constructors` and `expr.rest` now describe this, with examples and rows.
- `(put List)` now says `show: a function can't be shown`, where it used to say `unknown name List`.
- The HLD has step 6's *Done* note.

**Speed.** The new `bin` is as fast as the last one: 1.54 to 1.55 s. The 1.52 s I quoted before was this machine at the time, not a regression.

Say "gawc" to commit this as `boot/122`. Step 7 is B264 (patterns step 7: `format`): the expander turns `format` into `(++ "..." (system.text x) ...)`, its holes read as forms, and `Fmt` leaves Core (B16). It may need `old-library` staging in the bootstrap.

## Owner

> Gawc

## Claude Code

*ran: Commit step 6, check its bootstrap step and tag boot/122*

Step 6 is committed as `1723a73` and tagged `boot/122`. Its bootstrap step passes with no staging, the tag is annotated, and the working tree is clean.

Still not pushed:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/122`.

Next is step 7, B264 (patterns step 7: `format`), which also fixes B16 (`format` is hacked in):
- **The expander does it:** it turns `(format "a {x} b")` into `(++ "a " (system.text x) " b")`. Its holes are read as forms.
- **Core gets smaller:** the `Fmt` node, its parts (`FPart`) and their handling go from analysis, the checker, `lower`, `emit` and the interpreter.
- **Bootstrap:** the expansion needs `system.text` from the library beside the translator. If `bin`'s copy of the library and `src/cdy`'s disagree mid-step, it needs the `old-library` staging. I'll find out when the bootstrap step runs.

I'll start by reading how `format` is read and analysed now. Say "go" for step 7.

## Owner

> Go

## Claude Code

*ran: Read B264, the HLD's format section, and Fmt's uses in the front end*

Reading the current `format` analysis, `read-hole`, and the expander's `expand-form`:

*ran: Read an-format, format-parts, read-hole and expand-form*

*ran: See how the expander treats unq, and the imports*

The expander has no `unq` case, so a `quasi`'s contents, `unq`s included, reach the analyser unexpanded. Checking with today's `bin` whether a macro inside an `unq` works now:

*ran: Try a macro and a format inside unq with today's bin*

*ran: Search the backlog for unexpanded unq, and nested quasi rules*

No item exists. I'll file it as a defect fixed in this step: B267, a macro inside a template's `unq` isn't expanded. Checking who else uses the pieces that move or go:

*ran: Find the uses of the format helpers and the Scope's parse field*

*ran: Find Fmt's cases and helpers in the back end*

Writing the expander part first: `format` rewritten before the shape check, and the `unq`s and `unq-sp`s inside a `quasi` expanded.

*ran: Expand format and a quasi's unqs in the expander*

Now removing `format` from Core: `Fmt`, `FPart`, the analyser's format code, and the `parse` field the `Scope` carried for it:

*ran: Read FPart's block and the analyse-module callers*

The `parse` argument threads through `cdyc.cdy`. Seeing all of it, and any callers in other files:

*ran: Read cdyc's parse threading*

Removing it all in one pass, then checking the tests for direct calls to these functions:

*ran: Remove Fmt, FPart, the analyser's format and the parse argument*

*ran: Fix the two sigs and the test's call*

Now the back end's `Fmt` cases and helpers, in the checker, `lower`, `emit` and the interpreter:

*ran: Read the Fmt helpers' blocks*

*ran: Remove Fmt's cases and helpers from the back end, and build T1*

T1 builds. Now T1 translates itself, with its own `format` expansion, then mypy and the spec:

*ran: Self-translate with T1, mypy, the spec, and the unq program*

The library modules loaded for macro code (`prelude`, `form`) are analysed straight from their read forms, without the expander, so their `format`s reach the analyser. Reading where they're read:

*ran: Read how the macro base's modules are read*

They use no macros, but `format` now needs the expander. Expanding them with no macros, and fixing the comment:

*ran: Expand the macro base's modules, rebuild and rerun the spec*

The whole spec passes on T1, and the `unq` program now works: `cond` inside an `unq` expands. Checking the chain to `bin`, and the time:

*ran: T1 self-translation, bin, the spec on bin, timing, size and the suite*

All passes. `bin` is about 5 KB smaller, and the time is unchanged at 1.55 s. Now the spec: `library.format`'s text, and an example for macros inside an `unq`.

*ran: Read library.format and B16*

*ran: Scan a hole as forms are, rebuild, and try nested formats and strings in holes*

Strings with braces, a `format` in a hole, and holes alone all work on both implementations, and pass mypy. Updating the spec:

*ran: List the macros spec's rule ids*

*ran: Read macros.quoting*

*ran: Write the spec's format and quoting text and examples, file B267, run the spec*

Now the notes, with B264 and B16 to review. Then rebuild and the full checks:

*ran: Write the notes, rebuild bin, and run the suite, the checkers and the timing*

Three loose ends: ruff wants a reformat of the test I edited, one B16 note line is long, and the time reads 1.58 s. Fixing the first two, then timing the previous `bin` side by side:

*ran: Reformat the test, rewrap the note, and time old against new bin*

*ran: Correct the HLD's timing, and recheck format, backlog and fixpoint*

Step 7 is built and passing, not committed: `format` is now expanded by the expander, so it's no longer a hack in Core. That fixes B16 (`format` is an f-string hack, from smz). The suite (374 tests), the spec on the rebuilt `bin` (491 examples), the checkers and the fixpoint test all pass.

**What `format` is now:** `(format "x: {x}!")` becomes `(system.++ "x: " (system.text x) "!")` as the file is expanded. A format with no holes is just the string, and a lone hole is just its `text`. Since the holes are now ordinary forms in the expansion:
- they're expanded in order, so a macro used in a hole above its `defmacro` is the usual order error;
- a hole is scanned the way forms are, so a `}` inside a string in a hole doesn't end it, and a `format` can sit inside a hole. Both were errors before, and the spec has examples of both now.

**What's gone:** `Fmt` and its parts, the analyser's `format` code, and the reader function the analyser's `Scope` carried for holes. Their cases in the checker, `lower`, `emit` and the interpreter went too. `emit` already wrote a format as joined strings, so the generated Python is unchanged.

**Two other changes it needed:**
- The prelude and `form`, which load unexpanded for macro code, are now expanded with no macros, because they use `format`.
- A macro inside an `unq` was never expanded: `(quasi (put (unq (cond ...))))` failed with `unknown name cond`. A `format` there only worked because the analyser read `format`. Now an `unq`'s or `unq-sp`'s expression is expanded as code. I filed this as B267 (a macro in an `unq` isn't expanded) and put it straight in review, with an example in `macros.quoting`.

**Cost:** the translator takes 1.57 s, against 1.53 s before. That's about 3% slower, probably because each `format` is now an `appendable` `++` call for the checker, where `Fmt` was simply a `String`. `bin` is 5 KB smaller. The HLD's note records both.

**Other edits:** one test in `test_self_host.py` called `program-tops` with the reader argument that's gone, and now calls it without. The HLD has step 7's *Done* note. B264 (patterns step 7: `format`), B16 and B267 are in review.

Say "gawc" to commit this as `boot/123`. If the bootstrap step needs the `old-library` staging, I'll add it then.

Step 8 is the last one, B265 (patterns step 8: docs):
- `CLAUDE.md`'s history and its sections on patterns, `let`, `format` and `the`;
- the epic's eleventh branch marked *done*;
- the HLD's "Looking back".

The merge into `master` comes after that.

## Owner

> But format is still a special form?

## Claude Code

Yes. `special.cdy` still declares `(special format (Form))`, but it's a special form only in name now: no Core node, no analyser code, no back-end cases. The expander rewrites it into `++` and `text`, so it behaves like a macro whose expander is written into the translator instead of in a `defmacro`. The HLD's answer to Question 6 chose this ("a special form the expander defines, as `quasi` is the analyser's").

**What the declaration still does:**
- No program can bind `format` as a local, parameter or `defmacro`, so a call can't be taken over.
- The editor grammar, and the test that checks it lists every special form, still see it.

**Making it a true macro**, in `prelude_macros.cdy` next to `cond` and `put`, would cost:
- **A new built-in.** Macro code would need a way to read forms from text at a position, probably `translator.read-hole` in `translator.cdy`, since only the translator's reader can do that today. The hole scanning would move into the macro.
- **Speed.** Macros run on the interpreter, and the translator alone has several hundred `format`s, so every translation would interpret one expansion per `format`. I'd expect a clear slowdown, well beyond the 3% this step costs, though I haven't measured it.
- **A small gain.** `format` would become one more prelude macro, not a translator rule.

**What I recommend:** keep it as built, and record in the spec and `CLAUDE.md` (step 8) that `format` is a special form the expander defines, with no Core node, *lasting*, for the speed reason. If you'd rather have the macro, I'd file it as an `idea` to try after `patterns`, with the timing as its first test, rather than fold it into this step.

Say "gawc" to commit step 7 as built, or tell me which way you want `format` to go.

## Owner

> "macro whose expander is written into the translator instead of in a defmacro" make a note of this... Idea: "define a translator"

## Claude Code

Filing it as an idea, linked to B257 (the item that gathers how macros should be reorganised):

*ran: File B268, an idea: define a translator*

I filed it as B268 (define a translator: the macros it writes itself), an `idea`, linked to B257 (one model of the two times, and the code shaped by it).

It records your line: `format` is now a macro whose expander is written into the translator, not in a `defmacro`. The idea is to name the parts a translator is made of:
- its reader;
- its special forms, the ones Core has a node for;
- the macros it writes itself, which run as translator code and so are fast, like `format`;
- the macros its library writes as `defmacro`s, which run on the interpreter, like `cond` and `put`.

`special.cdy` would then say which kind each form is. A form could move between kinds, for speed for example, without the language changing. The item also lists three open questions: whether the shape check covers the translator's macros, whether a program can tell the kinds apart, and whether a second target needs its own.

B268 is not committed yet; it will go in with step 7. Say "gawc" to commit both as `boot/123`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 7 and check its bootstrap step*

*ran: Tag boot/123 and check it*

Step 7 and B268 are committed as `0a3aca8` ("patterns step 7: format by the expander"), tagged `boot/123`. The bootstrap step passed with no staging, the tag is annotated, and the tree is clean.

Not pushed yet:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/123`.

Step 8, B265 (patterns step 8: docs), is the last step before the merge:
- **`CLAUDE.md`:**
  - the `patterns` history paragraph;
  - the Macros bullet, saying `format` is expanded by the expander (B268's note);
  - the Type checking bullet: patterns, `the`, and the value rule;
  - "Decisions that fill gaps": `let` with patterns, and no more "`format` is hacked in";
  - the Sum types bullet: nested patterns and the `match` chain.
- **The epic** (`python_complete.md`): its eleventh branch marked *done*.
- **The HLD:** a "Looking back" section on what changed from the plan:
  - patterns compiled in `emit`;
  - `List` as a `the`-wrapped `fn`;
  - B266 (operators as values) and B267 (macros in an `unq`);
  - the 3% cost of `format`.
- **B265** to review.

Then the ticks, the chat archive, `pytest -m bootstrap`, and the merge, each on your word. Say "go" for step 8.

## Owner

> Go

## Claude Code

Reading what step 8 edits: the epic's entry for `patterns`, the end of the HLD, and how the last HLD wrote its "Looking back":

*ran: Read the epic's patterns entry, the HLD's sections and macros-2's Looking back*

*ran: Read the epic's macros-2 and patterns entries and macros-2's status line*

Now the edits. Finding the passages in `CLAUDE.md` that step 8 changes:

*ran: Find the CLAUDE.md passages to update*

*ran: Read the exact CLAUDE.md lines*

*ran: Update CLAUDE.md and the epic*

*ran: Read B17*

Everything it lists is now fixed except the `Any` case, which B18 tracks. A record is no longer a tuple to a `Tup` pattern, and parameters can be patterns. Moving it to review, then the HLD:

*ran: Move B17 and B265 to review, and write the HLD's status and Looking back*

*ran: Rewrap the status paragraph and B17's note, and recheck*

Step 8 is written, not committed. It's docs only, so `bin` is unchanged and there's no `boot` tag. The doc-link and backlog tests pass.

**`CLAUDE.md`:**
- **History:** a paragraph for `patterns`, the epic's eleventh branch.
- **Macros:** `format` is a special form the expander defines, a macro written into the translator (B268). An `unq`'s expression is expanded as code.
- **Sum types:**
  - nested patterns, clauses tried in order, and the coverage rule;
  - Python's `match` is now an `if`/`elif` chain of tests, with `:=` for a nested variant and `==` for a literal.
- **Decisions:**
  - `let` and parameters take patterns that match every value;
  - `((a b) init)` is an error now;
  - `Tup`'s paragraph covers `the`, rest functions as values and `List` as a value;
  - "`format` is hacked in" is gone.

**The epic** (`python_complete.md`): the `patterns` entry has its *Done* note: the eight steps, the two departures from the plan, and the three items filed. The rows for B16, B17, B169 and B171 say done.

**The HLD:**
- Its status is now *done*.
- Step 8 has its note.
- A "Looking back" covers:
  - one node replacing three bits of code;
  - patterns ending up in `emit` and `List` as a `the`;
  - the rewrite being a bootstrap step of its own;
  - moving `format` exposing B267 and the unexpanded prelude;
  - conservative exhaustiveness costing nothing in practice;
  - the 3% cost.

**Backlog:**
- B265 (patterns step 8: docs) is in review.
- I also moved B17 (taking a `tup` apart is a stopgap) to review, which steps 2 to 4 fixed but I'd left open. The only part left is a value typed `Any` being taken apart unchecked, which B18 already tracks.

After "gawc" for this commit, the steps to the merge are:
1. "tick" for the items in review: B4, B7, B8, B16, B17, B169, B171, B258 to B265 and B267.
2. The chat archive, scrubbed for tokens.
3. `pytest -m bootstrap`.
4. The merge into `master`, which needs its own "gawc".
5. The `patterns` tag.

## Owner

> Gawc

## Claude Code

*ran: Commit step 8*

Step 8 is committed as `5154044` ("patterns step 8: the docs"), and the tree is clean. All eight steps of `patterns` are in. It's docs only, so there's no `boot` tag; the last is `boot/123`.

Not pushed yet:
- branch `patterns`;
- `master`'s `a31e7d6`;
- tags `boot/116` to `boot/123`.

To merge, each step on your word:
1. **"tick"** sets the items in review to done: B4, B7, B8, B16, B17, B169, B171, B258 to B265 and B267.
2. **Archive:** I write this branch's chat to `doc/archive/chat_patterns.md` and scrub it for tokens. This session is the one with the pasted token, so the scrub matters.
3. **Bootstrap:** I run `pytest -m bootstrap`.
4. **Merge:** "gawc" merges `patterns` into `master` and adds the annotated tag `patterns`.

Say "tick" when you're ready, or tell me what to look at first.

## Owner

> Can we quickly go thru them

## Claude Code

Here they are, grouped, with what each was and what fixed it. All but the last group come with spec examples that run on both implementations.

**The three defects (step 1, B258)**
- **B4:** a special form that didn't fit its shape gave scattered messages, or none. The expander now checks every special form against its shape in `special.cdy`. So `(def (x) 1)` says `def: expected (def Name Expr)`, and 18 messages changed to that form.
- **B7:** a record's name wasn't checked, so `(deft v ((x Int)))` was accepted. It is now `deft: type names are Capitalised, not v`, as a variant's already was.
- **B8:** `(fn (x x) x)` was accepted. It is now `names in a pattern must be different: x is a parameter twice`, in `fn` and `defn`, and across pattern parameters since step 4.

**The leaks the epic named**
- **B17:** `Tup` destructuring was a stopgap (a temporary read with `at`, records taken apart as tuples, no patterns as parameters). Now `Tup` is a real pattern, nested and checked, in `match`, `let` and parameters. A record is no longer a tuple to it. The `Any` case is B18's.
- **B16:** `format` was an f-string hack in Core. The expander now turns it into `(++ "..." (text x) ...)`. Its holes are scanned as forms and expanded in order, so a `}` in a string, or a `format`, can sit in a hole.
- **B169:** a `fn` couldn't take a rest parameter. Now `(the (Fn (Int (Rest Int)) Int) (fn (a more) ...))` does, and so does a `def` whose `sig` has one.
- **B171:** `List` wasn't a value. Now `(map List xs)` wraps each item. A rest function used as a value takes as many arguments as the type expected there; operators keep two, *for now* (B266, filed).

**The found defect**
- **B267:** a macro inside an `unq` wasn't expanded: `(quasi (put (unq (cond ...))))` gave `unknown name cond`. It's fixed, with an example in `macros.quoting`.

**The tasks, one per step (B258 to B265)**
- **B259 (the node):** Core's `Pat`.
- **B260 (nested patterns):** nested patterns, records, literals, and conservative exhaustiveness. An unreachable clause or `else` is an error.
- **B261 (patterns everywhere):** `let` and parameters take patterns, and the 244 old bindings were rewritten to `((Tup a b) init)`.
- **B262 (`the`):** the new special form.
- **B263 (`List` a value):** done as above.
- **B264 (`format`):** by the expander.
- **B265 (docs):** `CLAUDE.md`, the epic and the HLD.

Each has a *Done* note in `doc/hl_rqmt/patterns.md`, and the HLD's "Looking back" sums up what changed from the plan.

**Not ticking:** B266 (operators as values), a leak, and B268 (define a translator), an idea. Both stay open.

Say "tick" to set them all to done, or name any you want to look at more closely first.

## Owner

> Tick all

## Claude Code

*ran: Tick the sixteen items done*

*ran: Check the ticked defects for leftover Repro sections*

I ticked all sixteen done, each with a note: B4, B7, B8, B16, B17, B169, B171, B258 to B265, and B267. Nothing is left in review, the backlog index is rewritten, and the backlog and doc-link tests pass. None of the ticked defects has a `## Repro` section left; their examples went into the spec in steps 1 and 7.

The tick isn't committed yet. I'd put it in the archive commit, together with `doc/archive/chat_patterns.md`.

The steps left, each on your word:
1. **"go"** writes the chat archive from this session's transcript, scrubbed for tokens. I'll tell you what the scrub finds, since this is the session with the pasted token. Then I run `pytest -m bootstrap`. You can review the archive before you commit it with the ticks.
2. **"gawc"** merges into `master` and tags `patterns`.
3. **"push"**, if you want it, pushes `master`, `patterns` and the tags.
