*Archived 2026-11-28, from the Claude Code session that built branch `macros-2`
(2026-11-26 to 2026-11-28; HLD `doc/hl_rqmt/macros_2.md`, tag `macros-2`), by
`script/chat_archive.py`, before the merge.* The owner's messages and Claude's replies,
verbatim; each tool call is a one-line marker, and thinking and tool output are left
out. The session had built and merged `numbers` first (`chat_numbers.md`); this starts
where the owner asked for the next HLD, on `master`, where it was drafted and accepted,
then the branch from its creation to the tick of its tasks. The session's context was
summarized on the way (the harness's, not shown).

What came of it: every special form's shape declared in `special.cdy` (`Name`, `Expr`,
`Pattern`, `(List c)`, `(Tup c ...)`, `(Opt c)`, `(Rest c)`; the owner named the fixed
group `Tup`), which the expander reads; `gensym`'s count restarted once per translation,
*lasting*; include and expand one loop, a file's forms read in order, so a macro can
expand into `import`, `import-macros` or `defmacro`, and a macro used above its
`defmacro` is an error; a template's names from the modules its file imports qualified,
the module imported where the expansion lands, a macro file's helper in a template an
error; the library beside the translator decided *lasting*. The owner's questions gave
[[B253]] (one word at several levels: terms and types, in `spec/README.md`),
[[macros.times]] (the two times code runs at, in one place), and [[B254]], [[B255]],
[[B256]] and [[B257]] (a macros refactoring, an idea).

# macros-2

## Owner

> Go, next hld

## Claude Code

"Go" isn't a push, so the push waits. Starting the `macros-2` HLD with its six items and the HLD template:

*ran: Read the macros-2 backlog items*

*ran: Read the HLD template's opening and both HLDs' sections*

Now the code these items touch: the pipeline in the driver, `include` and `expand`:

*ran: Size the files, and list include.cdy's definitions*

*ran: List expand.cdy's and the bridge's definitions, and read expand's header*

*ran: Read the expander's state and its file expansion*

*ran: Read expand-form and its special-form knowledge (B61)*

*ran: Read special.cdy and syntax.cdy's head*

*ran: List cdyc.cdy's functions and where the pipeline is wired*

*ran: Read the driver's pipeline, expand-modules, and read-modules*

*ran: Read the fresh-name counter and where gensym lives*

*ran: See what is copied next to bin, and how*

*ran: Read the hygiene rule and host-macros' Question 2*

*ran: Find where templates' names are qualified*

Still gathering facts for the `macros-2` HLD: so far the pipeline, the expander and `gensym`. Next is where a template's names get qualified.

*ran: Find the template qualification in core.cdy*

*ran: Read quasi-form's handling of symbols*

I have the pipeline and the expander. Reading the one real macro file in the library, to see how a template there calls a helper today:

*ran: Read test_macros.cdy and prelude_macros.cdy*

I have what I need on the code. Two last checks: does the translator's own source define macros, and what happens today when the library isn't next to a translator (B64):

*ran: Check the translator's own macro use, and run a translator with no library beside it*

*wrote: `doc/hl_rqmt/macros_2.md`*

Checking the draft's links and line lengths:

*ran: Check the HLD's rule ids exist, its line lengths, and the doc-link test*

`[[macros]]` isn't a rule id (the link test didn't flag it), so I'm pointing those at real ones:

*ran: List the macro spec's ids, and the bad links*

*ran: Fix the two links*

`macros.binding` is about binding a macro's name, not what gets expanded. Checking whether the spec has a rule for that, and fixing the long line:

*ran: Find the spec's rule on what is expanded, and read the long line*

*ran: Point step 1 at macros.defmacro, rewrap step 3, recheck*

*ran: Shorten the long line*

*ran: Read the lines around 196*

*ran: Rewrap the step's last line*

The `macros-2` HLD draft is written: `doc/hl_rqmt/macros_2.md`, on `master`. It isn't committed yet, and the push from earlier is still waiting for your "push".

The proposal covers the epic's six macro items in five steps, each one commit and one boot tag:
1. **Shapes, for B61** (`expand.cdy` knows the shape of some special forms):
   - `special.cdy` declares every special form's shape, using new categories such as `Expr`, `Pattern`, `Type` and `(Group Pattern Expr)`.
   - The expander reads which parts to expand from those shapes, instead of keeping its own list.
2. **`gensym`'s counter, for B43** (`gensym` is impure): restarted once per translation instead of each time macro code is loaded. Step 3 forces this. Loads will then come between expansions, so the current restart would hand out `x__1` twice in one module.
3. **One loop, for B224 and B44.** These are "expand and include as one loop" and "a macro can't expand into `import`, `import-macros` or `defmacro`". A module's forms are expanded one at a time, in order:
   - An `import` that comes out of the expansion is read at that point.
   - An `import-macros` or `defmacro` gives its macros to the forms after it.
4. **Hygiene for module names, for B46** (macro templates aren't hygienic across modules):
   - A name in a template that comes from a module the macro file imports is written qualified, and the user's module imports it implicitly.
   - A template that names the macro file's own helper becomes an error. Today that helper silently names nothing in the expansion, because it exists only while translating.
5. **Docs:** B64 (`form.cdy` is copied next to every translator) closes as decided, plus `CLAUDE.md`, the epic note and "Looking back".

Seven questions, with what I recommend. The first three:
1. **Scope:** all six items, including the one loop. Without the loop, B44 could only get a better error, and step 4's implicit import needs the loop.
2. **A macro used above its `defmacro`:** this becomes an error, as in Racket and Clojure. It's the one rule change users would notice, and step 3 will count any spec or test file it breaks.
3. **An import's names:** they stay visible to the whole module. Only macros become order-dependent.

The other four:

4. **`gensym`:** keep the counter, restarted per translation, and decide it *lasting*. Common Lisp and Clojure use counters too. The pure alternative threads a supply through every call of macro code.
5. **Templates calling helpers:** qualify the names and add the import implicitly, and make a macro-time helper in a template an error. The alternative is to emit macro files' helpers into the program as well.
6. **The library:** decide *lasting* that a translator is its directory, the translated Python plus the 13 library files beside it. A lone translator already stops with a clear message. The alternative embeds the library as text inside `cdy_translator.py`.
7. **Shapes:** only the expander reads them, and `analyse` keeps its own rules and errors. The larger alternative has `analyse` write its errors from the shapes too, as it already does for `import`.

Say which answers you'd change, or "accept all". "Gawc" commits the draft as it stands.

## Owner

> Accept all, gawc

## Claude Code

*ran: See how the numbers branch's start commit recorded acceptance*

*ran: Read how numbers.md recorded its answers*

Committing the draft on `master`, then starting the branch with the acceptance, the answers and the tasks:

*ran: Commit the draft on master and create branch macros-2*

*ran: Mark the HLD accepted with its answers, file B248-B252, note the epic and the six items*

## Claude Code

*ran: Commit the acceptance as the branch's first commit*

The `macros-2` HLD is accepted with all seven answers as proposed, and the branch is started.

- **`b65fdff` on `master`:** the draft, `doc/hl_rqmt/macros_2.md`.
- **`5b6b47b`, the first commit on the new branch `macros-2`:**
  - **The HLD:** marked accepted, with "*Answer (2026-11-26, the owner): as proposed.*" under each question.
  - **The tasks, one per step:**
    - B248 (macros-2 step 1: shapes)
    - B249 (macros-2 step 2: gensym's count once per translation)
    - B250 (macros-2 step 3: one loop, include and expand)
    - B251 (macros-2 step 4: hygiene for module names)
    - B252 (macros-2 step 5: docs)
  - **The epic:** its tenth branch gets a *Planned* note.
  - **The six items it plans:** B224, B44, B46, B43, B61 and B64 each get a dated note pointing at the HLD.

You're on `macros-2` and the tree is clean. Still not pushed: `master` (now including `b65fdff`), branches `numbers` and `macros-2`, and tags `boot/107` to `boot/111` and `numbers`.

Next is step 1, B248: every special form's shape declared in `special.cdy`, and the expander driven by those shapes. Say "go" for it.

## Owner

> Go

## Claude Code

Starting step 1 (B248). First, how `syntax.cdy` is used today: who reads the shapes, and whether `analyse` checks every declared shape or only `import`'s:

*ran: Read the rest of syntax.cdy, and find where shapes are used*

*ran: Read import's shape check, core's shape reading, and the editor test's use of special.cdy*

*ran: Read splice-dos, pick-forms and expand-defs, and outside uses of expand-form*

*ran: Read the defmacro rule's text on expansion*

The spec doesn't say what gets expanded, so step 1 adds that sentence to `macros.defmacro`. Writing the code:

*ran: Write the shape categories, every special form's shape, and the shape-driven expander*

The edits applied. The exit code 1 came from my last `grep`, which found nothing left of the old helpers. `declared-shape` is now unused, so I'm removing it, then building:

*ran: Drop declared-shape, and build T1*

`declared-shape` was already gone: my first script replaced it. The parse error is an extra `)` I wrote at the end of the `Syntax` type:

*ran: Fix the paren, and build T1*

*ran: Restore bin's special.cdy, build T1, and rebuild bin*

*ran: Read the failing format line*

The Python heredoc turned my `\"` into a bare `"`, which ends the string inside the hole. I'm writing it without a hole:

*ran: Write the group's text without a format hole, and rebuild*

*ran: Import map in syntax.cdy, and rebuild*

*ran: Translate boot/111's source with the new bin and compare with boot/111's bin*

Identical: the shapes expand the translator exactly as the old rules did. Now the spec sentence and an example, including what happens when a macro's name appears as a pattern:

*ran: Try an example of expansion inside let and match, and a macro name as a pattern*

The first error is mine: a fieldless variant's pattern is `(None)`, not `None`. The second shows what I wanted, a macro's name in a pattern isn't expanded:

*ran: Rerun the expansion example*

Both behave as intended. Adding the rule and the two examples to `macros.defmacro`:

*ran: Read the rest of the defmacro rule*

*ran: Specify what a macro call is expanded in, run the spec and the suite*

*ran: See the new warning*

That warning is the bootstrap snag I hit by hand: `boot/111` can't read the new `special.cdy`. `script/bootstrap.py` has a staging for exactly this case. Reading how a step registers it:

*ran: Find how bootstrap.py stages a step with the old library*

*ran: Read the staging docs and the table*

`STAGING` is keyed by the commit's hash, which only exists after the commit. Checking how an earlier step added its entry:

*ran: See when an old-library entry was added, and its tag's message*

Precedent: the entry is added after the commit, the tag records it in its message, and the entry itself goes in with the next step's commit. Now the checkers, then step 1's notes:

*ran: Run the checkers and the line-length checks*

*ran: Write step 1's note, move B248 and B61 to review, recheck*

There are 20 special forms, not the 21 I wrote. Finding step 1's exact text in the HLD:

*ran: Read step 1 in the HLD*

*ran: Write step 1's note, and move B248 and B61 to review*

Step 1 is built: the expander now reads every special form's shape from `special.cdy` instead of keeping its own rules. Nothing is committed yet. The suite passes (373 tests), the spec runs all 452 examples, and the checkers are clean.

**What changed:**
- **Shapes:** `special.cdy` declares a shape for all 20 special forms, for example `(special let ((List (Group Pattern Expr)) Expr))`. `syntax.cdy` gains the categories `Type`, `Pattern`, `Expr`, `Form`, `(Group c ...)` and `(Rest c)`.
- **Read once:** the shapes are read into `SHAPES` in `include.cdy`, and `import`'s check uses them too. Before, `special.cdy` was read again at every `import`.
- **The expander:** `expand-form` expands only the parts a shape marks `Expr`. Its own rules are gone: the list of forms left whole, `expand-after` for `defn` and `fn`, and `expand-clauses` for `let` and `match`.
- **Spec:** `macros.defmacro` now says where a macro call is expanded and where it isn't, with an example of each. In a pattern, a macro's name is analysed as a variant name: `twice is not a variant of a sum type`.

**The check that nothing changed:** the new `bin` translates `boot/111`'s source to exactly `boot/111`'s `bin`, byte for byte. So the shapes expand the whole translator the same way the old rules did.

**Bootstrap:** this step needs `old-library` staging, because the old translator can't read the new categories in `special.cdy`. The suite flags it with a warning (`boot/111 can't read today's library`). On "gawc" I'll:
1. commit;
2. add the commit's hash to `STAGING` in `script/bootstrap.py`, as earlier steps did;
3. run `--step` and `--tag`, so `boot/112`'s message records `staging: old-library`.

The `STAGING` edit itself goes in with step 2's commit.

**Bookkeeping:** B248 (macros-2 step 1: shapes) and B61 (`expand.cdy` knows the shape of some special forms) are in review, and the HLD has step 1's *Done* note.

## Owner

> "(special let ((List (Group Pattern Expr)) Expr))".... What's the Group Pattern stuff

## Claude Code

It reads as "what each part of a `let` is". Lined up against a real `let`:

```
(let ((x 1) ((Tup a b) pair))   (+ x a))
     ╰──── bindings ────────╯   ╰ body ╯
```

The shape `((List (Group Pattern Expr)) Expr)` has one category per argument of `let`. There are two:

1. **`(List (Group Pattern Expr))`, the bindings.** This is a parenthesised list of any number of bindings.
   - Each binding is a **`Group`**: a parenthesised group with exactly one of each category, in order.
   - **`Pattern`** is what's being bound. It's a name (`x`), or a tuple pattern (`(Tup a b)`), which `let` also takes. That's why it's `Pattern` and not `Name`.
   - **`Expr`** is its initial value (`1`, `pair`).
2. **`Expr`, the body.**

`List` and `Group` differ the way a list differs from a tuple in a type:
- `(List c)` is any number of parts, all of the same category.
- `(Group c1 c2 ...)` is a fixed run of parts, possibly of different categories. Here a binding is always a pattern followed by one value.

For the expander, the only category that matters is `Expr`, because only those parts are expanded. So in `(let ((x (twice n))) (twice x))` both `(twice ...)` calls are expanded, but nothing in the pattern position is. Before step 1, `expand-clauses` hard-coded "a `let` binding's first item isn't expanded". Now the shape says it.

`match` uses the same pieces: `(Expr (Rest (Group Pattern Expr)))`. That's the subject, then any number of clauses, each a pattern followed by its result.

## Owner

> Ok it just took me a bit .. to me trying to simplify... Group, Tup, List.... They're all "parenthesised" stuff

## Claude Code

Yes, all three are parenthesised. What tells them apart is what's inside, and Candy's types already make that split:

| Shape | Inside the parens | Like the type |
|---|---|---|
| `(List c)` | any number of parts, all one category | `(List Int)` |
| `(Group c1 c2)` | a fixed run, one of each category | `(Tup String Int)` |

One "parenthesised" category wouldn't be enough. The expander has to know whether to expand every item the same way, as for a `do` body, or each by its own position, as for a binding's pattern and then its value.

The two names can still share the language's vocabulary, though. `Group` is just `Tup` under a new name, and renaming it makes the shapes read as types do:

```
(special let ((List (Tup Pattern Expr)) Expr))   ; a list of (pattern, value) pairs, then the body
(special match (Expr (Rest (Tup Pattern Expr))))
```

That's one name fewer to learn, and `(List (Tup Pattern Expr))` reads the same way as `(List (Tup String Int))`. The one catch: `Tup` in a shape means "a parenthesised group", not a written `(Tup a b)` form. But a shape only ever describes forms, the same way `List` already does.

I'd rename it. It's a small change to uncommitted work in `syntax.cdy`, `special.cdy`, the HLD and the spec sentence, before step 1's "gawc". Do you want `Tup`, or keep `Group`?

## Owner

> If we're doing it for List... Why not for Tup?... Are there any other differences?... My vote is Tup

## Claude Code

Doing `Tup`. To your question, the other differences:

- **No head.** A list value is written with its constructor, `(List 1 2)`, but the bindings a shape describes are bare parentheses, `((x 1) (y 2))`. In a shape, `List` and `Tup` name the arrangement inside the parentheses, not a word you write. So a shape's `Tup` won't match a written `(Tup a b)`. That form, inside a `let` binding, is a `Pattern`.
- **`Rest` already matches.** It means what it means in a `sig`: `(Fn (number (Rest number)) number)` takes any number of further arguments, and `(Rest Expr)` takes any number of further parts.
- **`Opt` has no type counterpart.** It's an argument that may be left off at the end, like `import`'s name list. Candy functions have no optional parameters, and `Maybe` is a value, not a missing argument. So `Opt` stays a shape-only word.

Renaming:

*ran: Find every use of Group*

*ran: Rename Group to Tup in the code, spec, HLD and task*

Now saying why it's `Tup` in the comments and the HLD, then rebuilding:

*ran: Explain the name, rebuild, recheck the byte-for-byte test and the spec*

*ran: Run the suite and checkers after the rename*

It's `Tup` now. `let` reads `(special let ((List (Tup Pattern Expr)) Expr))`, and `match` reads `(Expr (Rest (Tup Pattern Expr)))`.

The rename covers:
- `syntax.cdy` (`SynTup`) and the expander;
- `special.cdy`;
- the spec sentence in `macros.defmacro`;
- the HLD;
- B248 (macros-2 step 1: shapes).

`syntax.cdy`'s comment now says that `List`, `Tup` and `Rest` mean what they mean in a type, applied to forms, and that in a shape they have no head. The HLD's step 1 note records the name as your choice at step 1, in place of the proposed `Group`.

After rebuilding, everything still holds:
- The new `bin` still translates `boot/111`'s source to `boot/111`'s `bin`, byte for byte.
- The spec runs all 452 examples, and the suite passes (373 tests, with the expected `old-library` warning).
- ruff and mypy are clean.

Step 1 is still uncommitted. Say "gawc" to commit it, add its `STAGING` entry and tag `boot/112` with `staging: old-library`.

## Owner

> "No head" ... Sorry my question was.... For `special` special forms.... What's the difference between `List` and `Tup`?.... And `Group`

## Claude Code

Inside a special form's shape, it's all about how many items sit inside the parentheses, and what each one is:

- **`(List c)`:** any number of items, all of the same category `c`. `fn`'s parameters are `(List Pattern)`, so `(x)`, `(x y)` and `(x y z)` all fit, each item a pattern.
- **`(Tup c1 c2 ...)`:** exactly these items, in this order, each with its own category. A `let` binding is `(Tup Pattern Expr)`, so `(x 1)` fits: first a pattern, then an expression. `(x)` and `(x 1 2)` don't.
- **`Group`:** the same thing as `Tup`. It was my first name for it, and since your vote it no longer exists anywhere in the code.

They nest. A `let`'s bindings are `(List (Tup Pattern Expr))`: any number of bindings, each exactly one pattern followed by one expression.

```
(let ((x 1) (y 2)) body)
     ╰ List of: ─╯
      (x 1) and (y 2), each a Tup of: Pattern, Expr
```

## Owner

> Group: the same thing as Tup.... Sounds good... Where were we

## Claude Code

We're at step 1 of `macros-2`, B248 (macros-2 step 1: shapes). It's built, renamed to `Tup`, checked, and still uncommitted.

To recap:
- **What it does:** every special form's shape is declared in `special.cdy`, and the expander reads which parts to expand from those shapes, instead of keeping its own rules.
- **Checks:** the suite passes, the spec runs all 452 examples, and the checkers are clean. The new `bin` translates `boot/111`'s source to `boot/111`'s `bin`, byte for byte.
- **Bookkeeping:** B248 and B61 (`expand.cdy` knows the shape of some special forms) are in review.

On "gawc" I'll:
1. commit;
2. add the commit's hash to `STAGING` in `script/bootstrap.py`, because the old translator can't read the new `special.cdy`;
3. run `--step` and `--tag`, so `boot/112` is tagged with `staging: old-library`. The `STAGING` edit goes in with step 2's commit.

After that comes step 2, B249 (macros-2 step 2: gensym's count once per translation). It moves `gensym`'s counter restart from each load of macro code to the start of each translation, which step 3's one loop needs.

Still not pushed:
- `master`;
- branches `numbers` and `macros-2`;
- tags `boot/107` to `boot/111`, and `numbers`.

## Owner

> If we had to formalize `Pattern` what would it look like?

## Claude Code

Checking what Candy actually accepts as a pattern in each place, before writing a grammar for it:

*ran: Find what patterns match, let and fn accept*

*ran: Read the flat-pattern rule and where Tup patterns are allowed*

*ran: Read the Tup pattern rule*

It would need two things the shape vocabulary doesn't have yet. Candy also has three different patterns today, depending on where one is written. All of them are flat (`match.flat-patterns`):

| Where | What it accepts | Example |
|---|---|---|
| a `match` clause | a variant and a name per field; a tuple by position; or `else` | `(Circle r)`, `(Tup q _)`, `else` |
| a `let` binding | a name, or a tuple's items with no `Tup` head | `x`, `((a b) init)` |
| a `fn` or `defn` parameter | a name only | `(defn f (x y) ...)` |

Written out properly, each would be a choice between alternatives:

```
MatchPattern = (Or (Tup VariantName (Rest Name))   ; (Circle r)
                   (Tup "Tup" (Rest Name))         ; (Tup q r): the word Tup, then names
                   "else")
LetPattern   = (Or Name (List Name))
Param        = Name
```

So the missing pieces are:
- **`Or`:** a part that may be one of several shapes. Every category today is one fixed shape.
- **Literal words:** a way to say the part is the symbol `Tup`, or `else`, as opposed to any name.

The `patterns` branch (B17, patterns everywhere) needs a third: **recursion**. That branch makes patterns nested and allowed everywhere, so a pattern contains patterns:

```
Pattern = (Or Name "_" Literal (Tup VariantName (Rest Pattern)) (Tup "Tup" (Rest Pattern)))
```

That means a named rule that refers to itself. Shapes are per special form and anonymous, so they can't say that.

The table above also shows the naming collision coming back. The pattern `(Tup q r)` is written with the word `Tup` as its head, while a shape's `Tup` means "a fixed group, no head". `(Tup "Tup" (Rest Name))` reads badly.

That's why step 1 keeps `Pattern` loose: to the expander it only means "don't expand this part", and `analyse` keeps the real rules. Formalizing it belongs in the `patterns` branch, where patterns get one grammar and a Core node. There it could be a named rule declared next to the shapes, for example `(syntax Pattern (Or ...))` in `special.cdy`.

Want me to add a dated note to B17 saying so, with the collision as a point for that branch's HLD? It would go in with step 1's commit.

## Owner

> Yes... Also, note we have, at least, two levels of formalizations for some "terms" ...I.e `List` and `Tup` etc... Others?.... And we should figure how to explain/convey those...

## Claude Code

First, finding the other words used at more than one level, and whether the spec has a glossary yet:

*ran: Check for a glossary, and read Form's variants*

There's no glossary yet. I count five levels, and several words appear at more than one:

| Word | Value (expression) | Pattern | Type | Shape (`special.cdy`) | Macro code (forms as values) |
|---|---|---|---|---|---|
| `List` | `(List 1 2)` builds one | none | `(List Int)`: any number, one type | `(List c)`: any number, one category | `Lst`, a parenthesised form |
| `Tup` | `(Tup 1 "a")` builds one | `(Tup q r)` takes one apart | `(Tup Int String)`: one of each | `(Tup c ...)`: one of each | also `Lst` |
| `Rest` | none | none | `(Rest number)`: the remaining arguments | `(Rest c)`: the remaining parts | none |
| `Form` | none | none | `Form`, the type macro code uses | `Form`: a part left as written | its variants `Sym`, `Lst`, `Txt`, … |
| `Expr` | none | none | Core's `Expr`, the translator's own | `Expr`: an expression part | none |
| `Type`, `Pattern`, `Name` | none | `Pattern`: what a pattern is | `Type`: what a type is | categories | `Name` is a `Sym` |
| `Map` | `(Map (Tup "k" 1))` builds one | none | `(Map k v)` | none | none |
| `Opt` / `Maybe` | `(Some x)`, `None` | `(Some x)` | `(Maybe a)` | `(Opt c)`: may be left off | none |
| `fn` / `Fn` | `(fn (x) ...)` makes one | none | `(Fn (Int) Int)` | none | none |

Some of this is consistent, and some trips readers up:
- **Consistent:** `List`, `Tup` and `Rest` mean the same arrangement at every level: any number of one kind, one of each, the remaining ones. That's a single idea, which is why you picked `Tup` over `Group`.
- **Surprising:** at the macro-code level, a written `(List 1 2)` and a written `(Tup 1 "a")` are both just a `Lst`. Forms don't know their meaning.
- **Different words:** `Opt` and `Maybe` are near-twins, and so are `fn` and `Fn`.
- **Different meanings:** `Expr` and `Form` name both a shape category and a translator-internal type.

On how to explain it, my recommendation: one short section, "One word, several levels", in `spec/README.md`, built around the table and one rule. The rule would be that a constructor word names the same arrangement at every level where it appears, and that a form doesn't carry its meaning: `Lst` is any parenthesised form. Each spec file then links to that section instead of re-explaining.

I'm filing it as an idea now, B253, and writing the B17 note. Both go in with step 1's commit:

*ran: File B253 with the table, and add the pattern note to B17*

*ran: Rewrap B17's note*

I've recorded both, uncommitted, to go in with step 1:

- **B253 (One word at several levels: say what each level means), a new idea.** It has the table above and the proposal: a short "One word, several levels" section in `spec/README.md` that the spec files link to. It also lists three questions to settle when it's written up:
  - should shapes use `Maybe`'s word for `Opt`, or keep them apart, since a missing part isn't a value?
  - should the categories `Expr` and `Form` be renamed, so they stop sharing names with the translator's types?
  - how does it fit with the `patterns` branch's grammar for `Pattern`?
- **A dated note on B17 (patterns everywhere).** `Pattern` is loose on purpose for now. Formalizing it needs alternatives (`Or`), literal words (`Tup`, `else`) and, once patterns nest, a named rule that refers to itself. It also flags the collision for that branch's HLD: the pattern `(Tup q r)` has `Tup` as its head, while a shape's `Tup` has none.

B253 isn't scheduled in any branch. I'd suggest the epic's last branch, `porting-surface`, which writes the porting doc, since this is about how the language is explained. Or it could go earlier, as a small docs task on its own. Your call when we plan.

Step 1 is still waiting on "gawc". That commits it, adds the commit's hash to `STAGING` and tags `boot/112` with `staging: old-library`.

## Owner

> B253... And can we flatten the stack

## Claude Code

Taking "flatten the stack" to mean the side topics we've nested into. Here's everything open, as one flat list:

1. **Step 1 of `macros-2`, B248 (shapes):** built, renamed to `Tup`, checked, uncommitted. Your "gawc" commits it along with three backlog changes: B253, the B17 note, and B61 in review. It then adds the commit's hash to `STAGING` and tags `boot/112` with `staging: old-library`.
2. **B253 (One word at several levels):** filed as an idea, not yet in any branch. It's yours to place:
   - **Fold it into `macros-2` step 5 (docs):** that step already touches the docs, the section is small, and the words came up in this branch. This is my suggestion.
   - **Leave it for `porting-surface`:** the epic's last branch, which writes the porting doc.

   Its three questions (`Opt`/`Maybe`, renaming the `Expr` and `Form` categories, and `Pattern`'s grammar) can be decided when it's written.
3. **Steps 2 to 5 of `macros-2`:**
   - B249 (`gensym`'s count once per translation);
   - B250 (one loop, include and expand);
   - B251 (hygiene for module names);
   - B252 (docs).
4. **The push:** `master`, branches `numbers` and `macros-2`, and tags `boot/107` to `boot/111` and `numbers`.

Nothing else is pending: the `Group`/`Tup` question and the `Pattern` question are both settled and recorded.

If "flatten the stack" meant something else, such as the interpreter's recursion depth or the nesting in a `let`, say so and I'll take that up instead.

## Owner

> Sorry, "flatten the stack" was specific to b253.... In response to your "I count five levels" of formalizations

## Claude Code

Got it: can the five levels be fewer? I think they collapse to two ideas, each applied to two kinds of thing.

**Pattern folds into value.** A pattern is the value written backwards: the same constructor form that builds a value takes it apart.

| Builds | Takes apart |
|---|---|
| `(Tup 1 2)` | `(Tup q r)` |
| `(Some 4)` | `(Some x)` |

So that's one level, a *term*, used in two directions. The one break today is `let`'s `((a b) init)`, which drops the `Tup` head. B17 (patterns everywhere) can mend that by writing it `((Tup a b) init)`.

**Shape folds into type.** A shape is a type whose values are forms:
- The categories `Name`, `Expr`, `Pattern` and `Type` are kinds of `Form`, the way `Int` is a kind of number.
- `(List (Tup Pattern Expr))` reads exactly as a type does, and means what a type would mean.

**Macro code folds into value.** Macro code is ordinary values that happen to be forms: a `Lst` is a value of type `Form`.

Flattened, that leaves two levels across two worlds:

| | Term (builds; in a pattern, takes apart) | Type (describes) |
|---|---|---|
| a program's values | `(List 1 2)`, `(Tup q r)` | `(List Int)`, `(Tup Int String)` |
| forms (macros, `special.cdy`) | `(Lst ...)`, a written `((x 1))` | `(List (Tup Pattern Expr))` |

The explanation then fits in two sentences:
- A word is either a term or a type, and `List`, `Tup` and `Rest` mean the same arrangement at both levels.
- A form doesn't carry its meaning, just as a raw value doesn't: its shape gives it one, as a type does for a value.

The leftovers become plain naming questions. `Opt` vs `Maybe` is a type-level pair. `fn` vs `Fn` is the term and its type, which is the expected pattern rather than a clash. `Expr` and `Form` are the only real collision with the translator's own type names.

Rewriting B253 around this:

*ran: Rewrite B253's proposal around the two levels*

I've rewritten B253 (One word at several levels) around the flattening. The five-column table stays as the inventory. The two-by-two table above now comes after it as the explanation, with your "can we flatten the stack" quoted.

The proposed `spec/README.md` section is that table plus the two sentences:
- A word is either a term or a type, and `List`, `Tup` and `Rest` mean the same arrangement at both levels.
- A form doesn't carry its meaning, just as a raw value doesn't: its shape gives it one, as a type does for a value.

Flattening also explains the `Tup` collision from B17 (patterns everywhere): a pattern's `(Tup q r)` is a term, so it has a head, while a shape's `(Tup c ...)` is a type, so it doesn't.

The B253 change is uncommitted, with the rest of step 1. Say "gawc" to commit step 1, add its `STAGING` entry and tag `boot/112`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 1*

*ran: Add the STAGING entry, check the step, and tag boot/112*

Step 1 is committed as `ced4190` ("macros-2 step 1: shapes") and tagged `boot/112`.

- **Bootstrap:** the step passes with `old-library` staging, and the annotated tag's message records `staging: old-library`.
- **`STAGING`:** the entry for `ced4190` is in `script/bootstrap.py` but not committed. It goes in with step 2, as earlier steps did. That's the only change in the tree.
- **Not pushed:**
  - `master`;
  - branches `numbers` and `macros-2`;
  - tags `boot/107` to `boot/112`, and `numbers`.

Next is step 2, B249 (macros-2 step 2: gensym's count once per translation). It moves the counter's restart from each load of macro code to the start of each translation, and decides it *lasting* in `macros.gensym`. Say "go" for it.

## Owner

> Go

## Claude Code

Reading where the restart is now, and the translation's entry points:

*ran: Read the restart and every place a translation starts*

Both entry points build their expander through `expander` in `cdyc.cdy`, once per translation, and so does `load-macro-code` at line 277. So the restart moves there:

*ran: Read load-macro-code and the gensym rule*

*ran: Move the restart to the expander, once per translation; say so in the spec; rebuild*

*ran: Check gensym names across a macro file and own macros, and the same output twice in one process*

*ran: Fix translator.cdy's comment, rebuild, run the spec and the suite*

*ran: Run the checkers, write step 2's note, move B249 and B43 to review*

Step 2 is built: `gensym`'s count now restarts once per translation instead of each time macro code is loaded. Nothing is committed yet. The suite passes (373 tests), the spec runs all 452 examples, the checkers are clean, and `bin` is rebuilt with its fixpoint test passing.

**What changed:**
- **Where it restarts:** `expander` in `cdyc.cdy` now restarts the count first. It's built once per translation, for the translator and the interpreter alike, and `load-macro-tops` no longer restarts it.
- **Spec:** `macros.gensym` now says the count belongs to the translation, so a program's names come from it alone. It's *lasting*, and the rule notes that Common Lisp's and Clojure's `gensym` keep a count too.
- **Comments:** the ones in `translator.cdy` and the runtime say the same.

**Checked:**
- A program whose own `defmacro` and an imported macro file both call `gensym` gets four distinct names, `x__1` to `x__4`. Both implementations print `18 16`.
- Translating that program twice in one process gives identical output.
- The suite's warning from step 1 is gone, because `boot/112` reads today's library.

**Bookkeeping:**
- B249 (macros-2 step 2: gensym's count once per translation) and B43 (`gensym` is impure, now closed as decided) are in review.
- The HLD has step 2's *Done* note.
- This commit also carries step 1's `STAGING` entry in `script/bootstrap.py`.

Say "gawc" to commit and tag `boot/113`. Step 3 comes next, B250 (macros-2 step 3: one loop, include and expand). It's the branch's main change, and it makes a macro used above its `defmacro` an error.

## Owner

> Gawc

## Claude Code

*ran: Commit step 2, check its bootstrap step and tag boot/113*

Step 2 is committed as `4f6b4f5` ("macros-2 step 2: gensym's count once per translation") and tagged `boot/113`. The step passes with no staging, the tag is annotated, and the tree is clean. The commit also carries step 1's `STAGING` entry.

Not pushed:
- `master`;
- branches `numbers` and `macros-2`;
- tags `boot/107` to `boot/113`, and `numbers`.

Next is step 3, B250 (macros-2 step 3: one loop, include and expand), the branch's main change:
- **`include` and `expand` merge into one loop:** `expand-module` expands a module's forms in order.
- **Order starts to matter for macros:** an `import`, `import-macros` or `defmacro` takes effect for the forms after it, whether written or returned by a macro.
- **What breaks:** a macro used above its `defmacro` becomes an error. I'll count which spec and test files that breaks before changing them.

This step is the largest in the branch, so I'll report any surprise in the design before going far with it. Say "go" for it.

## Owner

> Go

## Claude Code

Step 3 starts with reading. I need all of `include.cdy`, and the parts of `cdyc.cdy` and `expand.cdy` that load macro files:

*read: `src/cdy/include.cdy`*

*read: `src/cdy/cdyc.cdy`*

*read: `src/cdy/expand.cdy`*

I've read the pipeline; the design holds. Before writing, checking whether any test reaches these functions by name, and where `read-modules` and the other entry points are called from:

*ran: Find every caller of the reading and expanding entry points*

*ran: Read the test that reads modules, and find definitions and module-exports*

Two things I need before writing: what `definitions` keeps of a declaration module, and how `module-exports` is called:

*ran: Read definitions, module-exports and with-declared*

Now writing step 3: the one loop goes into `expand.cdy`, which already imports `include` and `core`. `include.cdy`'s reading and the old file expansion are replaced by it, and `cdyc.cdy` calls it.

*ran: Read the parts of expand.cdy and cdyc.cdy to replace*

*ran: Write the one loop in expand.cdy, replacing the file-at-once expansion*

The loop is in. Now trimming `include.cdy` to what's left of its job, and rewiring `cdyc.cdy`:

*ran: Trim include.cdy, and rewire cdyc.cdy onto read-program*

The rewiring is done. Building T1:

*ran: Build T1*

*ran: Try T1 on test programs, on itself, and on the spec*

T1 translates itself to itself, byte for byte. Checking whether `quoting.cdy` failed the same way under the old `bin`, and listing the four spec failures:

*ran: Compare quoting.cdy on the old bin, and show the spec failures*

*ran: Read programs.top-do and the example near line 173*

*ran: Try the new examples on T1, both implementations*

All four work on both implementations, including the error. Writing them into the spec:

*ran: Rewrite the top-level do rule and the order rule, and add the one-loop rule to macros.defmacro*

*ran: Read the end of programs.import's first paragraph*

*ran: Say where an import may be, and rerun the spec on T1*

The spec passes on T1. Updating the test that read modules through the old entry point and the header of `expand.cdy`, then rebuilding `bin` and running everything:

*ran: Update the typed-core test and expand.cdy's header, rebuild bin, run spec and suite*

The `bin` rebuild failed (its last line came out empty), and the spec ran on the old `bin`. The failing tests point at `mypy --strict` on the generated translator:

*ran: Show mypy's errors on T1*

*ran: Type the fold's start through a parameter, rebuild, run spec and suite*

Everything passes: the spec on the new `bin`, and the suite. Only one spec example used a macro above its `defmacro`, and no test program did. Measuring the cost, then the checkers:

*ran: Time the translator and the spec, and run the checkers*

*ran: Rewrap the long comment lines*

*ran: Rewrap the last comment, and time the spec on boot/113 against the new bin*

*ran: Write step 3's note, move B250, B224 and B44 to review, recheck*

The spec's long lines were there before this step. Checking only the lines I added, and fixing the HLD's one long line:

*ran: Check the spec's added lines, and rewrap the HLD line*

*ran: Rewrap step 3's note to 90 columns*

Step 3 is built: a module's forms are now read one at a time, in order, and including and expanding are one loop. Nothing is committed yet. The suite passes (373 tests), the spec runs all 452 examples on the new `bin`, the checkers are clean, and `bin` is rebuilt with its fixpoint test passing.

**What changed:**
- **The loop:** `read-program` in `expand.cdy` reads each top-level form, expands it until its head isn't a macro, then acts on what it is:

  | Form | What happens |
  |---|---|
  | `import` | the module is read right there, and its names cover the whole module |
  | `import-macros` | its macros apply to the forms after it |
  | `defmacro` | its macro applies to the forms after it |
  | top-level `do` | its forms are read in its place |
  | anything else | it's expanded and kept |

  This is true whether the form was written or returned by a macro. So B44 (a macro can't expand into `import`, `import-macros` or `defmacro`) is fixed, and B224's `(use-tests)` macro now works.
- **Macro files:** loaded with the same loop in macro-file mode. Their `defmacro`s are collected rather than loaded, as before.
- **`include.cdy`:** now only finds what an import names. Its whole-program reading is gone.
- **The new rule:** a macro used above its `defmacro` or `import-macros` is an error: `twice: a macro is used only below the defmacro or import-macros that makes it one`. Only one spec example broke, and I moved its `defmacro` up. No test program broke.
- **Spec:**
  - `programs.top-do` drops its "can't be in a top-level `do`" errors and shows `(use-tests)` instead.
  - `programs.import` says an import can be anywhere at top level.
  - `macros.defmacro` gets the in-order rule, with examples: a macro that defines a macro, one that imports, and the order error.

**Cost:**
- **Translating the translator:** unchanged at 1.44 to 1.46 s.
- **Spec run:** about 7% slower, 12.9 s against 12.1 s on `boot/113` for the same six files.

**Two things to know:**
- **A known gap:** a `format` hole is still expanded with all of the module's macros, even above a `defmacro`, because holes are read later, in analysis (B16, `format` holes aren't real syntax).
- **One fix on the way:** one `fold` started from a literal `map.empty`, which `mypy --strict` rejected on T2 (B184). It now goes through a function with a typed start, as elsewhere.

**Bookkeeping:**
- B250 (macros-2 step 3: one loop, include and expand), B224 (expand and include as one loop) and B44 are in review.
- The HLD has step 3's *Done* note.

Say "gawc" to commit and tag `boot/114`. Step 4 comes next, B251 (macros-2 step 4: hygiene for module names): a template's imported names get qualified, and their module is imported where the expansion lands.

## Owner

> Wondering about the `format` stuff.... Doesn't seem like a big deal ... Thoughts?.... Aren't we going to make format a macro anyways?

## Claude Code

Checking what B16 (`format`'s holes aren't real syntax) plans before answering:

*ran: Read B16 and the epic's plan for format*

*ran: Add the note to B16*

I've added that note to B16 (`format` is an f-string hack, from smz). It's uncommitted, and will go in with step 3.

Step 3 is still waiting on "gawc". That commits it and tags `boot/114`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 3, check its bootstrap step and tag boot/114*

Step 3 is committed as `6300fd1` ("macros-2 step 3: one loop, include and expand"), with the B16 note in it. It's tagged `boot/114`. The bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

Not pushed:
- `master`;
- branches `numbers` and `macros-2`;
- tags `boot/107` to `boot/114`, and `numbers`.

Next is step 4, B251 (macros-2 step 4: hygiene for module names), the last code step:
- **Qualified names:** a name in a template that comes from a program module the macro file imports gets written qualified, `test.Test`.
- **An implicit import:** that module gets imported, qualified only, wherever the expansion lands.
- **A new error:** a template that names the macro file's own helper fails where the macro is defined.
- **`test_macros.cdy`:** rewritten to use the rule, so a `deftest` user no longer needs `(import test ())` for the test names.

Say "go" for it.

## Owner

> Go

## Claude Code

Step 4 (B251) starts in `core.cdy`: what `hygienic` does today, and what an `Entry` records about where a name comes from:

*ran: Read hygienic, Entry and Scope*

Reading `analyse-module`, where a module's `Scope` is built, and the `Macro` record:

*ran: Read analyse-module, Scope's construction, Macro and Import*

*ran: Try two imports of one module, and find where MacroFile is built*

Two imports of one module already work, so the implicit import only has to skip a module that's already imported. Writing the `core.cdy` part:

*ran: List analyse-module's callers, and read hygienic's helpers*

*ran: Read core's other analyse-module call and the entry helpers*

*ran: Mark a template's imported names in hygienic, with the helper error, and pass the macro file's stem*

`MacroFile` now records which modules its templates can mark, as stem and path. The loop then replaces each marked name with its plain spelling, and imports what it needs:

*ran: Unmark a kept form's names and import their modules; record a macro file's uses*

`expand.cdy` doesn't import `string`, so I'm adding that, then building T1:

*ran: Import string in expand.cdy, and build T1*

T1 builds. Now `test_macros.cdy` imports `test` by name and writes its names plainly. I'll try it on T1 both ways: a user with `(import test ())` and one without, plus the new helper error:

*ran: Rewrite test_macros.cdy plainly, and try it with and without importing test, and the helper error*

*ran: Find how macro-file errors are tested*

*ran: Read test_macro_file_errors and its neighbours*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

Calling a helper from a program still gives "unknown name", so that case stays. I'm adding a case for the new error, a template that names its macro file's helper:

*ran: Add a test for the helper error, and find files using test_macros*

*ran: Read the library spec's test section, and the HLD's hygiene section*

Now the spec: `macros.hygiene`, and `library.test` (spec/60-library.md:822):

*ran: Read macros.hygiene*

Spec examples are one file each, so the macro-file cases stay in pytest. The spec says the rule and shows `deftest` used without `(import test ())`:

*ran: Write the hygiene rule into the spec and test.cdy's comment*

Building T1, then running the spec on it:

*ran: Build T1 and run the spec on it*

*ran: Rebuild bin, run spec and the suite*

*ran: See the failing test's message*

*ran: Show the assertion detail*

MACRO_FILE has three lines, so the template is on line 4. My expected position was wrong, not the code:

*ran: Fix the expected position, rerun tests, checkers, line lengths, timing*

Fixing the one long spec line, then the bookkeeping:

*ran: Rewrap the spec line, write step 4's note, move B251 and B46 to review, recheck*

*ran: Rewrap the next spec line*

*ran: Rewrap the whole test paragraph to 90 columns*

Step 4 is built: a macro's template can now use names from a module the macro file imports, and the expansion imports that module itself. Nothing is committed yet.

Everything passes:
- the full suite, apart from the one test whose expected position I'd written wrong, fixed and passing since;
- the spec, all 453 examples, on T1 and on the new `bin`;
- the checkers;
- `bin` is rebuilt, and its fixpoint test passes.

**How it behaves now:**
- **Names from imported modules:** if the macro's file imports a module by name, as `test_macros` does with `(import test (Test Pass Fail))`, those names come out of the expansion qualified, `test.Test`. The module is imported where the expansion lands, with no names unqualified, unless that file already imports it.
- **Helpers in templates:** a template that names one of its own macro file's helpers is now an error where the macro is defined: `bad.cdy:4:28: helper: a helper of bad, which runs only while translating, can't be in a template; unquote its result`. A pytest case checks it.
- **`deftest` users:** a file using `deftest` only needs `(import-macros test_macros)`. It needs `(import test ())` only to call `test.run`. `library.test` has an example without it.
- **`test_macros.cdy`:** writes `Test`, `Pass` and `Fail` plain now.

**One wider change:** a type's or variant's name in a template is now qualified the same way a value's is. Before, they stayed as written. The HLD's wording implied this, and nothing broke.

**How it works inside:**
- **Marking:** while analysing macro code, `hygienic` writes such a name with a mark, `__test.Test`, which no program can write.
- **Unmarking:** as each expanded form is kept, `expand.cdy` strips the mark and adds the import.
- **Finding the module:** it looks the module up in a new `uses` field on `MacroFile`, the program modules that macro file reads.

**Cost:** translating the translator takes 1.49 s, against 1.45 s before.

**Bookkeeping:**
- B251 (macros-2 step 4: hygiene for module names) and B46 (templates aren't hygienic) are in review.
- The HLD has step 4's *Done* note.

Say "gawc" to commit and tag `boot/115`. After that comes step 5, the docs.

## Owner

> Can you expand on "templates"?

## Claude Code

A **template** is the `quasi` form inside a macro: the code the macro writes out, with holes. Everything outside it is code the macro runs while translating.

```
(defmacro twice (x)
  (quasi (* 2 (unq x))))
```

- `(quasi ...)` is the template. Its contents are written into the program where `(twice 3)` was, so `(twice 3)` becomes `(* 2 3)`.
- `(unq x)` is a hole. It's filled with the argument's form.
- `(unq-sp xs)` is a hole that splices a list of forms in.

A macro can also do work before building its output. That work is ordinary code, run on the interpreter while translating:

```
(defmacro shout (s)
  (Txt (++ (string.upper (sym-name s)) "!") NOWHERE))
```

This one has no template at all. It computes a string form and returns it.

**Why step 4 cares:** a template's names end up in the user's file, not the macro file. So a name in the template has to mean the same thing there, which is what "hygiene" means here.

- **Built-ins:** `len` in a template becomes `system.len`, so a user's own `len` can't hijack it (since `host-macros`).
- **Names from an imported module (new):** `test_macros` imports `test (Test Pass Fail)` and writes `Test` in its `deftest` template. The expansion says `test.Test`, and `test` is imported into the user's file so that name resolves.
- **Helpers (new error):** say a macro file defines a function and a template names it:

  ```
  (defn helper (f) f)
  (defmacro wrap (e) (quasi (helper (unq e))))
  ```

  `helper` only exists while translating. It isn't in the translated program, so `(helper 1)` in the user's file could never run. That's now an error at the template. To fix it, call the helper outside the template, or in a hole, `(unq (helper e))`, so its result goes in rather than the call.

Step 4 is still waiting on "gawc" (`boot/115`).

## Owner

> Helpers in templates... Thru me... User defined "helper" functions that get called in a template, quasi/unq pattern, blah, blah, blah...

## Claude Code

That pattern still works. The error is only for a helper written in the template's text, where it would be copied into the user's program. A helper called inside a hole is fine.

**Allowed:** the helper runs while the macro expands, and its result goes into the output.

```
(sig wrap-list (Fn (Form) Form))
(defn wrap-list (f) (quasi (List (unq f))))

(defmacro both (e) (quasi (++ (unq (wrap-list e)) (unq (wrap-list e)))))
```

`(both 1)` expands to `(++ (List 1) (List 1))`. `wrap-list` never appears in the output. A helper that itself builds a template, as `wrap-list` does, is fine too.

**The error:** the helper's name sits in the template's text, so it's copied into the output.

```
(defmacro bad (e) (quasi (wrap-list (unq e))))
```

`(bad 1)` would expand to `(wrap-list 1)` in the user's file, a call at run time. But `wrap-list` only exists while translating, so before step 4 this failed as "unknown name wrap-list" at the user's call. Now it fails at the template, naming the helper and saying to unquote it.

So the rule only applies to a helper's name with no `unq` around it.

## Owner

> Thanks. "A helpers name".... Tracking.... So just wondering, and sorry if you've covered it,  where the "line" is... Ie system, prelude, library, other operators, etc...?

## Claude Code

That depends on what kind of name it is. I'll check two edge cases on T1 before answering: a library module like `math` imported in a macro file, and a program's own `defmacro` naming an imported module's function.

*ran: Test a library module, a program's own defmacro, and prelude names in templates*

Both edge cases work, along with prelude names. Here's where the line falls for a name written plainly in a template, outside any `unq`:

| Kind of name | Example | In the expansion | Why |
|---|---|---|---|
| Local, bound in the template | `x` in `(let ((x 1)) x)` | as written | it's bound right there |
| Special form | `if`, `let`, `match` | as written | syntax, not a name to look up |
| Macro | `cond`, `put` | as written | expanded again where it lands |
| Built-in every file sees (`system`), operators too | `len`, `+`, `text` | `system.len` | a user's own `len` can't change it (`host-macros`) |
| Prelude value | `rest`, `find` | `prelude.rest` | same reason |
| Prelude type or variant | `Some`, `Ok` | as written | every file sees the prelude (a user's own `Some` would shadow it, an old gap) |
| Name from a module the macro file imports by name: a library module or a program's own | `math.abs`, `test.Test` | `math.abs`, with `math` imported where it lands | **new in step 4** |
| Macro file's own function (a helper) | `wrap-list` | **error** | only exists while translating; call it in a hole |

The line, in short:
- Run-time names, whatever their module (built-ins, prelude, library, the user's modules), come out qualified and reachable from the user's file.
- Translate-time names (helpers) can't be written plainly in the template.
- Syntax (special forms, macros, locals) passes through untouched.

One gap is left: prelude types and variants such as `Some` stay unqualified. A user who defines their own `Some` would change what a template's `Some` means. Qualifying them as `prelude.Some` would close it. Do you want me to fold that into step 4, or file it as an item?

Step 4 is still uncommitted, waiting on "gawc" (`boot/115`).

## Owner

> "Macro file's"....  Is there a difference between this and "a users module that defines a macro"?

## Claude Code

Yes, there's a difference: which side of translation the other functions run on. I'll test which functions a program file's own `defmacro` can call while it expands:

*ran: Test a program file's defmacro calling its own file's function, at expansion and in a template*

Yes: they're mirror images. In each, the file's ordinary functions (its `defn`s) run on one side of translation only.

| | A macro file (loaded with `import-macros`) | A program file with its own `defmacro` |
|---|---|---|
| Its `defn`s are | translate-time helpers | run-time code |
| Called while the macro expands, `(defmacro m (x) (dbl x))` | works | error: `unknown name dbl` |
| Named in a template, `(quasi (inc (unq x)))` | error (new in step 4) | works: `4`, since the name lands in the same program |
| What its macros can call while expanding | its helpers, its imports, the macro world's base (prelude, `form`, `string`, `translator`) | only the macro world's base and other macros, not the file's `defn`s |

From the tests just run:
- `q1.cdy`, a program file whose `defmacro` calls its own `dbl` while expanding: `unknown name dbl`;
- `q2.cdy`, where a template names the file's own `inc`: prints `4`.

That's why `deftest` lives in a macro file, `test_macros`, apart from `test.cdy`. A macro that needs helpers at expansion time has to be in a macro file.

One rough edge: `q1`'s error, `unknown name dbl`, doesn't say why. `dbl` exists in the file but is run-time code. A better message would be: "dbl is this file's, run-time code; a macro that calls a function while expanding goes in a macro file". I can add that to step 4 alongside the `prelude.Some` gap, or file both as items. My recommendation is to file both and keep step 4 as is.

## Owner

> Sounds good ... One more dumb question .... Which I sure you've covered.... How are "macro" files delimited from normal files?

## Claude Code

Nothing in the file marks it. A file is a macro file because of how it's brought in:

- `(import-macros name)` loads `name.cdy` as a macro file. Its `defn`s become translate-time helpers, and its `defmacro`s apply to the forms after the import.
- `(import name)` loads `name.cdy` as a program module. Its `defn`s are run-time code, and any `defmacro`s in it are that file's own.

Both find the file the same way: next to the importing file, or else in the library (`include.cdy`'s `import-path`).

The `_macros` suffix (`test_macros`, `prelude_macros`) is only a convention, so a reader can tell. The translator doesn't check it.

So one file could in principle be imported both ways, by two different files. I haven't tested that, and nothing stops it today. If you'd like a firmer line, two options:
- an error when one file is imported both ways in one translation;
- the suffix made a rule.

I'd file it as an `idea` with the other two rather than do it in this branch.

When you're ready, say "gawc" for step 4, and I'll file the three items alongside it:
- prelude types and variants left unqualified in a template;
- a clearer error when a program file's `defmacro` calls its own `defn`;
- the line between a macro file and a module.

## Owner

> Gawc

## Claude Code

Filing the three items first, so they go in with the commit:

*ran: Find the next backlog id and an item's header*

*ran: File B254, B255 and B256, and recheck the backlog*

*ran: Commit step 4, check its bootstrap step and tag boot/115*

Step 4 is committed as `aaeced5` ("macros-2 step 4: hygiene for module names") and tagged `boot/115`. The bootstrap step passes with no staging, the tag is annotated, and the tree is clean.

The commit also files the three items from your questions:
- **B254**, a `defect`: a template's prelude types and variants, such as `Some`, aren't qualified.
- **B255**, a `defect`: when a file's `defmacro` calls the file's own function, the error says only "unknown name".
- **B256**, an `idea`: nothing says whether a file is a macro file or a module.

Not pushed:
- `master`;
- branches `numbers` and `macros-2`;
- tags `boot/107` to `boot/115`, and `numbers`.

Step 5, B252 (macros-2 step 5: docs), is the branch's last:
- **Library location:** B64 decides *lasting* that the library stays next to the translator, written up in `bin/README.md`.
- **CLAUDE.md:** updated for the one loop and the new hygiene.
- **The epic:** its tenth branch marked *done*.
- **The HLD:** its "Looking back".

B253 (one word at several levels) still needs a home. I'd fold it into step 5, since it's docs, unless you'd rather it waited for `porting-surface`. Say "go" for step 5, and tell me where B253 goes.

## Owner

> Step 5 , go

## Claude Code

I'm reading "step 5" as B253 going in too, since you didn't say otherwise. Reading B252, B64 and B253, and the HLD's remaining sections:

*ran: Read B252, B64 and B253*

*ran: List the HLD's sections, its B64 parts, and bin/README.md*

*ran: Read the HLD's library section and the epic's branch list*

*ran: Read the epic's ninth and tenth entries and numbers' Looking back*

Now the edits. First `bin/README.md`: it lists only 6 of the 13 library files, and the decision goes in there.

*ran: List bin's library files and record the lasting decision*

*ran: Read spec/README.md and check whether bin/README links are checked*

Next the B253 section in `spec/README.md`, then CLAUDE.md, the epic, the HLD and the backlog:

*ran: Add terms and types to spec/README, update CLAUDE.md and the epic*

*ran: Mark the six items done in the epic's table, and read the HLD headers*

Now step 5's *Done* note and "Looking back" in the HLD, and the backlog items:

*ran: Write step 5's note and Looking back, move B252, B64 and B253 to review, check*

Docs only, but I'm running the whole suite and the spec once more before reporting:

*ran: Run the suite and spec, scan for tokens, show status*

Step 5, the branch's last, is written and nothing is committed yet. I took your "go" as putting B253 (one word at several levels) in this step, as I'd recommended. The suite passes (374 tests), and so does the spec, all 453 examples. Only docs changed, so there's no `bin` change and no `boot/` tag.

- **`bin/README.md`:** the old text listed only 6 library files. It now lists all 13, grouped by what reads them:
  - the translator itself;
  - every file, implicitly;
  - macro code;
  - the standard library.

  It also records B64 (`form.cdy` is copied next to every translator) as decided *lasting*: a translator is its directory, with the library beside it.
- **`spec/README.md`, new section "Terms and types" (B253):**
  - the flattened table: a word is a term or a type, in two worlds, a program's values and forms;
  - three points: a pattern is a term read backwards, a shape is a type whose values are forms, and a form gets its meaning from its shape;
  - a note that `Opt` and `Maybe` are the one pair named differently at the two levels.
- **CLAUDE.md:**
  - a `macros-2` sentence in the history;
  - the Macros bullet rewritten for the one loop, shapes and the new hygiene;
  - `bin` described as its directory.
- **The epic (`python_complete.md`):** the tenth branch marked *done*, with the three filed items. Its six items are marked done in the table.
- **The HLD:** step 5's *Done* note, and "Looking back", with five lessons:
  - reading in order makes a macro a definition with a place;
  - a name that crosses worlds needs to say which one;
  - a file's functions live on one side of translation, which your questions found;
  - a word at two levels is explained once;
  - mypy's fold typing, met again.
- **Backlog:** B252 (macros-2 step 5: docs), B64 and B253 are in review.

Say "gawc" to commit. After that, finishing the branch takes:
- your review: a "tick" for B248–B253 (the step tasks) and the items they fix (B61, B43, B224, B44, B46, B64);
- the chat archive, scrubbed of tokens;
- `pytest -m bootstrap`;
- the merge into `master`, which needs its own "gawc";
- the `macros-2` tag.

## Owner

> Gawc

## Claude Code

*ran: Commit step 5*

Step 5 is committed as `53d40be` ("macros-2 step 5: docs"). It has no `bin` change, so no `boot/` tag, and the tree is clean. All five steps of `macros-2` are in now.

What's left to finish the branch:

1. **Review:** your "tick" moves these to *done*:
   - the step tasks, B248 to B252 (macros-2 steps 1 to 5);
   - B253 (one word at several levels);
   - the items they fix: B61 (the expander knows special forms' shapes), B43 (`gensym` is impure), B224 (expand and include as one loop), B44 (a macro can't expand into `import`), B46 (templates aren't hygienic) and B64 (`form.cdy` is copied next to every translator).
2. **The chat archive:** written into `doc/archive/` with `script/chat_archive.py`. It gets scrubbed of tokens and I'll tell you what it found. Then the `bootstrap` tests (`pytest -m bootstrap`).
3. **Merge:** into `master`, which needs its own "gawc", then the `macros-2` tag.

Say "tick" for step 1.

## Owner

> Which one is the "helper" macro error?

## Claude Code

The helper error is from step 4: B251 (macros-2 step 4: hygiene for module names), which fixes B46 (templates aren't hygienic). Both are on the list to tick. It's the error for a template that names its macro file's own function:

```
bad.cdy:4:28: helper: a helper of bad, which runs only while translating, can't be in a template; unquote its result
```

- **The code:** `module-name` in `src/cdy/core.cdy`.
- **The rule:** `macros.hygiene` in `spec/50-macros.md`.
- **The test:** the `bad.cdy` case in `test_macro_file_errors`, in `tst/py_cdy/test_self_host.py`.

Its mirror image is the program file whose `defmacro` calls the file's own `defn`, which still says only `unknown name dbl`. That one isn't fixed: it's B255 (a file's defmacro calling the file's own function says only "unknown name"), still open, so it isn't on the list to tick.

## Owner

> Tick all... Then can you put up b255?

## Claude Code

*ran: Tick the twelve items done, and show B255*

All twelve are ticked to *done*:
- B248 to B252, the five step tasks;
- B253 (one word at several levels);
- B61, B43, B224, B44, B46 and B64, the items the steps fix.

The backlog index is regenerated and its test passes. The ticks aren't committed yet. They'll go in with the next commit.

Here is B255 (a file's defmacro calling the file's own function says only "unknown name"):

- **Kind:** defect, open, low priority. Found in macros-2 step 4, 2026-11-27.
- **Where:** `src/cdy/core.cdy` and `src/cdy/cdyc.cdy` (`load-own-macros`).
- **The problem:** a program file's own `defmacro`s are macro code. They see the macro world's base (the prelude, `form`, `string`, `translator`) and macros, but not the file's own `defn`s, which are run-time code. So this fails:

  ```
  (defn dbl (f) ...)
  (defmacro m (x) (dbl x))
  ```

  with `unknown name dbl`, though `dbl` is right there. Naming it in the template instead, `(quasi (dbl (unq x)))`, works, because the name lands in the program.
- **The fix it asks for:** a message that says why, along the lines of `dbl is this file's run-time code; a macro that calls a function while it expands goes in a macro file (import-macros)`.

The fix itself is small:
- `load-own-macros` passes the file's own top-level names to the macro code's analysis;
- where analysis reports an unknown name, it checks those names first and gives the longer message;
- plus a test case.

It does change the translator, so it would need a `bin` rebuild and `boot/116`.

I'd do it now, as a small extra step on `macros-2` before the merge: it's the mirror of step 4's helper error, and the two read best together. The other choice is to leave it open for a later branch. Say "go" to fix it now, or say so if you'd rather it waited.

## Owner

> Is this different from the helper template issue?

## Claude Code

Yes. It's the mirror image: same idea, opposite direction.

| | Helper in a template (step 4, fixed) | B255 (open) |
|---|---|---|
| Where | a macro file | a program file with its own `defmacro` |
| The function | a helper, which exists only while translating | a `defn`, which exists only at run time |
| The mistake | naming it plainly in the template, `(quasi (helper ...))` | calling it while expanding, `(defmacro m (x) (dbl x))` |
| What would happen | the call lands in the user's program, where the helper doesn't exist | the call runs while translating, when `dbl` doesn't exist yet |
| Message | `helper: a helper of bad, which runs only while translating, can't be in a template; unquote its result` | just `unknown name dbl` |

Each one works the other way round:
- a macro file's helper can be called while the macro expands, in a hole;
- a program file's `defn` can be named in a template.

The underlying problem is the same in both: a function used on the wrong side of translation. Step 4 gave the first case a clear message. B255 is giving the second one a message as clear.

The language doesn't change. The program is still an error either way. Only the message gets better, so it's a small fix.

## Owner

> Is there an issue for the helper in a template?

## Claude Code

*ran: Read B46's text*

Yes: B46 (macro templates aren't hygienic across modules). It's the one step 4 fixed, through its task B251 (macros-2 step 4: hygiene for module names), and both are among the twelve you just ticked.

B46's text: "a macro whose expansion calls a helper of its own module works only where that helper is imported". Step 4 split that into two cases:

- **A run-time function from a module the macro file imports**, such as `test.Test`: it's now qualified, and its module is imported where the expansion lands, so it works anywhere.
- **The macro file's own helper**, which exists only while translating: it can never work in the output, so it's now the clear error at the template.

B255 (a file's defmacro calling the file's own function says only "unknown name") is the one case left: a program file's own run-time `defn`, called from its `defmacro` while expanding. It has no issue other than B255 itself.

## Owner

> So the fix for b46 is an error message?

## Claude Code

No. The main fix for B46 is a change in what works:

- **The fix:** a template's names from a module the macro file imports are now written qualified, and that module is imported where the expansion lands. So the expansion works in any file, whatever that file imports.
- **What you can see:** `deftest` used to work only if the user wrote `(import test ())`, because its expansion names `test.Test`, `test.Pass` and `test.Fail`. Now `(import-macros test_macros)` alone is enough. `library.test` has an example without the import.

The error message covers the one case that can't be made to work: a macro file's own helper exists only while translating, so a call to it in the expansion would have nothing to call at run time. Before step 4 that case failed too, at the user's call site, as `unknown name helper`. Now it fails at the template and says why.

The real fix is the qualifying and the implicit import. The error message is only the leftover case.

## Owner

> I feel like macros will need some refactoring.... Can we capture "macro file's own helper exists only while translating" thing and others... Like `import-macros` etc.... In one place?

## Claude Code

The rules are spread over several sections of `spec/50-macros.md` today. Reading how it's laid out:

*ran: List 50-macros.md's sections and read macros.macro-code*

*ran: Read the macros spec's intro and macro-files section*

*ran: Add macros.times to the spec and file B257, then check them*

I've done both. They're uncommitted, along with the ticks.

**The one place: `macros.times` in `spec/50-macros.md`**, the file's first section, "Two times: translating and running". Code runs either while translating (macro code, on the interpreter) or at run time (the translated program), and every function belongs to one of the two. The section has:
- **A table:** five kinds of code (a `defn`, a `defmacro`'s body, a macro file's helper, a template, a hole), each with where it's written, when it runs, what it can call, and what happens when a template names it.
- **Macro code's base:** what every piece of macro code imports implicitly.
- **A file's kind:** set by how it's brought in, `import` or `import-macros`, with nothing in the file saying which.
- **The order rule:** a macro is used only below what makes it one.
- **A template:** it crosses from one time to the other, so its names are qualified and translate-time values go in through holes.
- **Two examples that run:** a template naming the file's own `defn` works; a `defmacro` calling it while expanding is `unknown name dbl`, the B255 case.

The other sections keep their detail, and the new one links to them.

**The refactoring: B257 (macros: one model of the two times, and the code shaped by it)**, an `idea`. It quotes your remark and lists what a refactoring would take up:
- **One way to load macro code:** today there are three, macro files, a file's own `defmacro`s and the modules a macro file imports. A file's own `defmacro`s would load as a macro file's do, which is where B255 comes from.
- **What marks a file as a macro file:** B256 (nothing says whether a file is a macro file or a module).
- **Hygiene as one rule over the table:** B254 (a template's prelude types and variants aren't qualified), the `__m.name` mark, and the helper error.
- **`format` as a macro:** B16 (`format` is an f-string hack, from smz).
- **The words:** a term or a type, B253 (one word at several levels).

The spec on the runner, the doc-link checks and the backlog tests all pass.

Say "gawc" to commit the ticks and these docs together. That leaves the chat archive, `pytest -m bootstrap` and the merge. B255 stays open: since B257 would rework how a file's own `defmacro`s load, its message may be better fixed there than patched now.

## Owner

> Gawc

## Claude Code

*ran: Commit the ticks, macros.times and B257*

Committed as `2015db6` ("macros-2: review ticked; macros.times; B257 filed"). The tree is clean. The commit has:
- the twelve tickets marked *done*;
- the new `macros.times` section in the spec;
- B257 (macros: one model of the two times, and the code shaped by it).

What's left to finish the branch:
1. **The chat archive:** I'll write it into `doc/archive/` with `script/chat_archive.py`, scrub it of tokens (`github_pat_`, `ghp_` and other shapes), and tell you what turned up. Then I'll run `pytest -m bootstrap`.
2. **Merge into `master`:** needs its own "gawc", then the annotated `macros-2` tag.

Not pushed:
- `master`;
- branches `numbers` and `macros-2`;
- tags `boot/107` to `boot/115`, and `numbers`.

Say "go" for step 1.

## Owner

> Go

## Claude Code

*ran: Read chat_archive's usage and the existing chat archives*

*ran: See how past chats were archived and find the transcripts*

*ran: Read the numbers chat archive's header and structure*

*ran: Read chat_archive.py*

*ran: Find when the owner asked for the next HLD*
