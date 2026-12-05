*Archived 2026-12-04, from the Claude Code session that built branch `interfaces`
(2026-11-30 to 2026-12-04; HLD `doc/hl_rqmt/interfaces.md`, tag `interfaces`), by
`script/chat_archive.py`, before the merge.* The owner's messages and Claude's replies,
verbatim; each tool call is a one-line marker, and thinking and tool output are left
out. The session had built and merged `patterns` first (`chat_patterns.md`); this starts
where the owner asked for the next branch, on `master`, where [[B269]] (a kernel and
syntax extensions) was filed and the HLD drafted and accepted, then the branch from its
creation to the tick of its tasks. The session's context was summarized on the way (the
harness's, not shown); a background task's notice shows as a quote, as the transcript
records it.

What came of it: interfaces as a mechanism, `interface`, `instance` and `where`, resolved
by the checker and made plain Core by `elaborate` (dictionaries passed first); the
built-in constraints as interfaces, every `sig` written with `where`; generic number code
passed its type's checked operations, so overflow is a panic at each step on Python too;
`zero` and `one`; host types, `HostFn`, so no built-in is typed `Any`. Filed: [[B276]],
[[B277]] (features) and [[B278]] (a defect). A new staging kind, `old-both`.

# interfaces

## Owner

> Next

## Claude Code

Reading the epic's entry for `interfaces`, and the items it names:

*ran: Read the epic's interfaces entry and B34, B216, B49*

The entry is short and says the work may need an HLD with branches of its own. Reading what the epic already decided around it, at lines 51, 228, 249, 565 and 624:

*ran: Read the epic's earlier decisions on interfaces, and the brainstorm*

Branch 12, `interfaces`, is the largest design question left in the epic. Its entry reads more like a theme than a plan, and says it may need an HLD with branches of its own. I agree, and here is why.

**What it asks for:**
- **B34 (no `Collection` interface):** one name for each collection operation. Today it's `len` for lists, `string.len` for strings, `map.at` for maps.
- **A constraint syntax in a `sig`:** the `where` you proposed in `collections`, e.g. `(sig same (Fn (a a) Bool) (where (equatable a)))`. Today the constraints are only special variable names (`number`, `comparable`, `appendable`, `equatable`, and the rest).
- **B216 (a number type variable has no zero):** `list.sum` of an empty list panics, and `math.abs` writes `(- x x)`.
- **B49 (host objects have no Candy type):** opaque host types. `translator.module-dir` takes an `Any`.
- **From `numbers`, Question 2:** generic number code checks overflow at each step, not only at its result. That falls out once generic code is passed its type's operations.

**The decisions the HLD would have to make:**
1. **The model.** I'd recommend Rust-like traits, or Haskell-like type classes: an interface declared once, an instance per type, and constraints on a `sig`'s variables, resolved by the checker. Each target implements them its own way: on Python and the interpreter, generic code gets passed a record of the operations; a Rust target would use real traits. The alternatives are Go-style structural interfaces checked at run time, or ML modules, and neither fits Candy's checker as well.
2. **What a `Collection` is.** This is the hardest part. A string's items are `Char`s and a map's are pairs, so `(Collection c)` needs either an item type that depends on the collection type (Rust's associated types) or two parameters, `(Collection c e)`. Elm never solved it; Haskell has several answers.
3. **Whether the built-in constraints become interfaces.** `number`, `comparable`, `appendable` and `equatable` would become `Number`, `Ord` and so on. The question is whether the operators stay special or become ordinary interface methods. That decides `zero` (a method chosen by its return type) and the per-step overflow checks.
4. **Cost.** Passing operations at run time costs speed on Python. Generating a copy of each generic function per type is the other way, and it matters later for Rust.

**How I'd split it:** an HLD that makes `interfaces` a series of branches:
- **`interfaces`:** the mechanism itself (declaring an interface and an instance, `where`, the checker, passing operations on both implementations), with the built-in constraints moved onto it.
- **`collections-3`:** `Collection`, one name per operation, replacing `string.len` and the like across the library and the translator. That's a large rewrite, like step 4's.
- **`numbers-2`:** `zero`, overflow checked at each step, and perhaps wrapping arithmetic.
- **Opaque host types (B49):** small and independent. They could go first, or fold into `porting-surface`.

Say "go" and I'll draft that HLD on `master`, as with `patterns`. It would describe where things stand, compare the models, and propose answers to the questions above, each with my recommendation, for you to accept or change. Or tell me if you'd rather scope it differently first, for example `Collection` only, or the mechanism only.

## Owner

> Isn't 2 even worse than you have described? Ie `List`

## Claude Code

Yes, it's worse. I described the problem as "what is an item's type", but `List` itself breaks the simple picture in several ways.

1. **`map` changes the type it returns.** `(map f xs)` turns a `(List a)` into a `(List b)`. A `Collection` with `map` must say "the same kind of collection, holding other items", so it ranges over `List` itself, not over `(List a)`. That needs higher-kinded type variables, an `f` in `(f a)`, which the checker doesn't have. The epic lists higher kinds as left for later. `zip` and `map-acc` have the same problem.
2. **String and Map don't fit that shape at all.** A `String` isn't some `(f Char)`, so `map` on it can only go from `Char` to `Char` (Haskell's `MonoFunctor`, a separate class). `(Map k v)` has two parameters, so mapping over its values means abstracting over `(Map k)` partly applied. A second kind of type-constructor abstraction.
3. **The operations don't line up.** `at` takes an `Int` on a list or string but a key on a map. `slice` means nothing on a map. `contains` on a map would test keys or pairs. One interface ends up either a lowest common denominator (`len`, `fold`, `to-list`) or several interfaces with associated types for the index and the item.
4. **Type inference gets worse.** Today `(len xs)` tells the checker that `xs` is a list. With one name, an unannotated local only gets a `Collection` constraint, which must be resolved by a default or reported as ambiguous at the end of the definition. Error messages get worse too. This is Haskell's `Foldable` debate: there, `length (1, 2)` is `1`.
5. **The translator is built on `List`.** Every `len` and `at` in it would go through the interface. That costs speed, unless the checker resolves each call statically when it knows the type, which it does almost everywhere, and passes operations only in generic code. Either way it means another rewrite of the translator.

Elm and Gleam looked at this and kept `List.map`, `String.map` and `Dict.map`: one module per collection, names qualified. That's already what Candy has: `len` for lists, `string.len`, `map.at`.

**What I'd recommend:**
- **B34:** decide the per-collection modules *lasting* and close B34 on that, rather than build a `Collection` interface.
- **The interface mechanism:** keep it for what generic code actually needs: `where` constraints, the built-in constraints as interfaces, `zero` for numbers (B216), overflow checked at each step, and `show` and `=` made explicit.
- **Later, if wanted:** a narrow read-only interface (`len`, `fold`, `to-list`, with an associated item type) could come after that. No `map`, so no higher kinds needed.

That shrinks the `interfaces` branch a lot and removes the planned `collections-3` rewrite. I'd put it to you as the HLD's first question, with the full `Collection` design written out as the alternative, so the cost is on record. Say "go" to draft the HLD on that basis.

## Owner

> "translator is built on List"... For some reason I thought it was built on `Form`... Which I thought was a tree

## Claude Code

You're right that the translator works on trees. Checking what those trees are made of, so I can answer exactly:

*ran: Show the Form type and count the translator's list, string and map operations*

You're right: the translator's data are trees. `Form` is a sum (`form.cdy:18`), with leaves (`Sym`, `Txt`, the literals) and one branch, `Lst`. Core's `Expr` is a tree in the same way.

But a branch holds its children as a list: `(Lst ((items (List Form)) (pos Pos)))`. Core's `Call` args, `Do` body and `match` clauses are lists too. So walking a tree mostly means working on those lists of children, which is what I meant by "built on `List`", and I put it loosely. The counts in the translator's own modules:

| operations | calls |
|---|---|
| `len`, `at` (lists) | 296, 398 |
| `map`, `fold`, `map-acc`, `filter`, `rest`, `take`, `slice` (lists) | 287 |
| `string.` ops | 227 |
| `map.` ops (name tables) | 303 |

Some `len`, `at` and `map` hits are names inside longer words, so the list figures are a little high.

So the point stands: one `Collection` name would touch about 700 list calls, plus the string and map ones. And `Form` itself would gain nothing from it, since it's a tree, not a collection.

Your question points at another use of interfaces, though. A generic way to walk a tree (Haskell's `Traversable`, or a "children of a node" interface) could replace the many hand-written walks over `Form` and `Expr`. Each pass in `check`, `lower` and `emit` has its own `match` over every node kind, which is why adding `The` meant ten cases. That needs the same higher kinds as `map` does, so it's further off. It could go in the HLD as a motivating example, alongside the per-collection decision.

Say "go" and I'll draft the HLD on `master`. Its first question would be the per-collection modules, decided *lasting*, against a `Collection` interface, with these numbers.

## Owner

> What if we write a "kernel" that creates a `Form`/syntax tree... That has it's own non-binary tree def that does interfere with `Collection` and it's subtypes?

## Claude Code

I'm reading "does interfere" as "doesn't interfere": the kernel's tree would be kept apart from `Collection`. Tell me if you meant the opposite, a tree that is a `Collection`.

**The idea, as I read it:** a small kernel with its own syntax tree, an n-ary node with its own children type and its own handful of operations. It knows nothing of `List`, so the library can redesign `List`, `String`, `Map` and any `Collection` interface freely, and the translator, written against the kernel, doesn't move.

**What it buys:**
- **Separation.** Today the translator depends on the library's list operations, about 700 calls. With a kernel, the library's design stops being a bootstrap risk: `Collection` could change without rewriting the translator each time, and step 4's 244-binding rewrite is the kind of thing it avoids.
- **Speed.** The kernel's operations stay direct calls, never passed as a record of operations, even if the library's collections become generic.
- **A name for B268's idea.** "Define a translator" becomes the kernel: the reader, `Form`, the special forms, and the macros it writes itself (`format`). The library then sits on top: the prelude, `cond`, and the collections.

**What it costs, or leaves unsolved:**
- **Macro authors see the kernel.** A `defmacro` gets its arguments as `(List Form)` today and uses `rest`, `at` and `map` on them. With a kernel tree, macro code either learns the kernel's sequence operations or converts at the boundary. That's a second sequence type every macro writer meets, unless the kernel's children type is what `List` is underneath.
- **It doesn't make `Collection` itself easier.** `map` changing the item type (higher kinds), `String` and `Map` not fitting `(f a)`, and the inference problems all stay. The kernel only stops them reaching the translator.
- **Two of everything at the base:** the kernel's children type and `List`, with conversions wherever they meet.

**Where it fits:** I'd make it the HLD's second question, after per-collection modules versus `Collection`. With a kernel, the `Collection` interface becomes a library decision that can be tried later, with less at stake. Without one, I'd still decide per-collection modules *lasting*. It also deserves its own `idea` item next to B268, since it's an architecture choice more than part of `interfaces`.

If that reading is right, say "go" and I'll file the kernel as an idea and draft the HLD with both questions. If you meant the tree to be a `Collection` (so `len`, `fold` and generic walks work on `Form`), say so and I'll write that up as the alternative instead.

## Owner

> Sorry, doesn't interfere.... Start over

## Claude Code

Starting over, with the kernel as a given.

**The layering:**
- **Kernel:** what the translator is made of, and all it depends on.
  - The reader, the syntax tree (an n-ary node with its own children type and a few operations), the special forms, and the macros the translator writes itself (`format`).
  - No `List`, no `Collection`, no library.
  - It changes rarely, and every change to it is a bootstrap step.
- **Library:** what programs use, built on top. The prelude, `cond`, `List`, `String`, `Map`, and the interfaces.
  - It can change freely, since the translator doesn't depend on it.

**What that does to `interfaces`:**
1. **The interface mechanism** is a plain language feature: declare an interface, declare an instance, and add `where` constraints on a `sig`. The built-in constraints (`number`, `comparable`, `appendable`, `equatable`) become ordinary interfaces. B216's `zero`, and overflow checked at each step, follow from that.
2. **`Collection` becomes a library experiment** rather than a translator rewrite. The kernel's tree doesn't take part, so the cost that worried us, about 700 calls in the translator, is gone. The type-system problems remain (`map` changing the item type, `String` and `Map` not fitting `(f a)`, inference), so it still deserves its own design. That design can be tried, and redone, without risk to the bootstrap.

**The one real cost:** macro code works on the kernel's tree. A macro's arguments would be the kernel's children type, not `(List Form)`. So either macro writers learn the kernel's few sequence operations, or the kernel's children type is exactly what `List` is on each target, and only the names differ. That's the kernel's main design question.

**The order this suggests, as an HLD with branches:**
1. **`kernel`:** split the translator from the library, with the kernel's tree and its operations. A large rewrite, but done once, and the one that protects all the later ones.
2. **`interfaces`:** the mechanism, with the built-in constraints moved onto it, `zero` and per-step overflow.
3. **`collections-3`, if wanted:** `Collection` in the library, or a decision that per-collection modules are *lasting*.
4. **Opaque host types (B49):** small and independent, so they can go anywhere.

This changes the epic's plan: `kernel` comes before `interfaces`, and it's the biggest branch since self-hosting. Say "go" and I'll:
- file the kernel as an `idea`, linked to B268 (define a translator) and B257 (macros, the two times);
- draft that HLD on `master`, with the kernel's questions (what its tree and children type are, what macro code sees) and the interface questions, each with my recommendation.

## Owner

> "The one real cost: macro code"... There's no "traditional" macros.... There's only "syntax" extensions .. Which the kernel also defines..... Creating  "turnkey" translators... Like `format` but that's defined in the kernel syntax language..

## Claude Code

So there are no macros in today's sense, code run on the interpreter over `(List Form)`. Instead, the kernel defines a syntax language, and every extension is written in it. `format` is the first example, but written in that language rather than in the translator. A translator is then turnkey: the kernel plus a chosen set of syntax extensions.

The parts Candy already has line up with that:
- **Shapes** (`macros-2`): `special.cdy`'s `(special let ((List (Tup Pattern Expr)) Expr))` already declares a form's syntax. It's the start of the syntax language's "what a form looks like".
- **Patterns** (`patterns`): the new pattern language is the start of "how a form is taken apart". A syntax extension could be a set of rules, each a shape and pattern on the left and a template on the right, much as Scheme's `syntax-rules` is.
- **`format`** (B268): an extension that needs computation, here scanning a string, so the syntax language needs more than rewrite rules. It needs a small language of its own over the kernel's tree, strings and positions.
- **B257** (macros, one model of the two times): the two times become two languages, the kernel's syntax language at translation time and the library's language at run time.

**What changes:**
- `defmacro`, `import-macros` and macro files running on the interpreter give way to syntax definitions in the kernel language. `cond`, `put`, `deftest` and `check` become extensions, most of them declarative rules.
- Macro writers never see `List`, so my "one real cost" goes away. And `Collection`, and the library generally, can change without touching syntax.
- Hygiene gets simpler: rule-based extensions know what they bind, and that's harder for arbitrary code to state.

**The questions it raises:**
1. **What the syntax language is.** Declarative rules only (`syntax-rules`), rules plus a procedural escape like Racket's `syntax-case` (which `format` needs), or one small kernel language for both.
2. **Who can extend.** Only a translator's definition, which is what "turnkey" suggests (a language is fixed per translator, like Racket's `#lang`), or a program too, as with `defmacro` today.
3. **What runs it.** The interpreter, cut down to the kernel language, or the translator compiling extensions into itself, the way `format` is compiled in now. The second is faster and fits "turnkey".
4. **Where it sits in the plan.** This is the architecture under everything else, bigger than `interfaces`. Interfaces as a mechanism don't depend on it. `Collection` and anything touching macros does.

**What I'd suggest now:** don't draft the interfaces HLD yet. Instead:
- file this as an `idea` item, "the kernel and syntax extensions: turnkey translators", linked to B268, B257 and B256 (macro file or module);
- write it up in `doc/brainstorm.md`, with the four questions above and the parts Candy already has;
- then decide the order together: the kernel as the epic's next branch (and the epic changes), or `interfaces` first with only its mechanism (no `Collection`) and the kernel after `python_complete`.

Say "go" for the item and the write-up. Or, if you already know the order, tell me, and I'll draft the HLD that comes first.

## Owner

> Go

## Claude Code

*ran: Check the tree and read the brainstorm's format*

*wrote: `backlog/B269-kernel-syntax-extensions.md`*

*ran: Index B269 and check it*

I filed B269 (a kernel and syntax extensions: turnkey translators) as an `idea`. The brainstorm file's rule is that a written-up thought moves to the backlog and leaves the file, so the whole write-up is in the item. The backlog and doc-link tests pass. Nothing is committed; it's on `master`.

**What B269 records:**
- **The three layers:**
  - the kernel: the reader, its own tree, the special forms and the syntax language;
  - syntax extensions: `format`, `cond`, `put`, `deftest`;
  - the library: the run-time collections, interfaces and the prelude, free to change.
- **What Candy has already:** shapes, the new patterns, `format` as the first computing extension, and B257's two times as two languages.
- **Five open questions:**
  1. What the syntax language is: rules only, rules plus a procedural escape, or one small language for both.
  2. Who can extend: a translator only, or a program too.
  3. What runs an extension: the interpreter, or the translator compiling extensions into itself.
  4. Where it sits against `interfaces`.
  5. The kernel's tree and its children type.
- **Your words**, quoted in its notes.
- **Links** to B268 (define a translator), B257 (macros, two times), B256 (macro file or module) and B34 (no `Collection`), and to the brainstorm's "is `system` only the language?".

The order is yours to decide. Three ways:
1. **Kernel next:** it becomes the epic's twelfth branch, `interfaces` moves after it, and the epic is redrawn. Its first branch would be an HLD answering B269's questions.
2. **`interfaces` next, mechanism only:** constraints, built-in constraints moved onto it, `zero`, per-step overflow, no `Collection`. The kernel comes after `python_complete`, as the start of the next epic.
3. **Neither yet:** go on to `porting-surface`, and let the kernel and interfaces wait.

I'd go with 2. The interface mechanism doesn't depend on the kernel, it closes the epic's remaining type items, and the epic's exit test (a complete language on Python) doesn't need a kernel. The kernel is a redesign of the translator, which deserves its own epic and HLD rather than a slot in this one.

Say "gawc" to commit B269. Then tell me the order, or say "go" for option 2's HLD.

## Owner

> "How does the kernel boot itself.... And does it matter if it can't"? Sorry if you covered this .. Still reading... Note this but don't answer right now

## Claude Code

*ran: Add the owner's question to B269, unanswered*

I've added your question to B269 as Question 6, "How the kernel boots itself, and does it matter if it can't", marked not answered yet, with your words quoted in its notes. I haven't answered it, and I didn't cover it before.

The backlog test passes, and B269 is still uncommitted on `master`.

## Owner

> Gawc, go option 2

## Claude Code

*ran: Commit B269 on master*

*ran: Find the constraint code, numbers' Question 2 and the HLD's structure*

*ran: Read CONSTRAINTS and numbers' generic overflow text and Question 2*

Before drafting, measuring what the built-in constraints touch now: which `sig`s outside the operators use a constraint variable, and how generic number code is spelled on Python.

*ran: Count the constraint variables' uses in the library, the translator and the spec*

*ran: Read the patterns HLD's Pros and cons, Bootstrap and first steps*

Writing the draft:

*wrote: `doc/hl_rqmt/interfaces.md`*

Checking line lengths and the links, including the `candy` fence (plain `candy` fences aren't run):

*ran: Check the draft's lines and links*

One loose end in my draft: I left "the conversions?" in `Number`'s list of operations. Settling it: the conversions stay ordinary built-ins, so they aren't part of `Number`.

*edited: `doc/hl_rqmt/interfaces.md`*

B269 is committed (`05c8e05`). The interfaces HLD draft is written at `doc/hl_rqmt/interfaces.md`, on `master`, not committed. Its lines and links check out.

**What it proposes:**

```candy
(interface (Shape a)
  (sig area (Fn (a) Double))
  (sig name (Fn (a) String)))
(instance (Shape Square)
  (defn area (s) ...)
  (defn name (_) "square"))
(sig describe (Fn (a) String) (where (Shape a)))
```

- **Declarations:**
  - An `interface` declares operations over one type variable, as `sig`s.
  - An `instance` gives them for one type.
  - An interface can require others: `Integer` requires `Number`.
  - `where` on a `sig` puts constraints on its variables.
- **The checker:** it resolves each operation by its types, and checks a call's constraints at the end of the definition that makes it, as `equatable` is checked today. Two new errors: no instance, and a type never known.
- **The built-in constraints become interfaces in `system.cdy`:** `Number`, `Integer`, `Float`, `Comparable`, `Appendable`, and `Equatable` (structural, with no instance you can write). The operators keep their names, typed with `where`. `Number` gets `zero` and `one`, which fixes B216: `list.sum` of an empty list is `zero`.
- **A new pass after the checker, `elaborate`:** an interface becomes a record of its operations, an instance a value of it, and a constrained function takes them as extra parameters. Code on known types calls directly and pays nothing. Generic code calls through the instance, so on Python `Number` for `Int` checks overflow at each step, closing `numbers`' Question 2. `lower`, `emit` and the interpreter see only plain Core. A later Rust target could use traits instead.
- **Opaque host types (B49):** a bodiless `deft` in a declaration module.
- **Steps:**
  1. the declarations;
  2. the checker;
  3. `elaborate`, with a new spec file;
  4. the built-in constraints moved onto it, perhaps staged `old-library`;
  5. opaque types;
  6. the docs.

**The ten questions, each with a proposed answer:**
1. **Scope:** the mechanism plus everything above, with `Collection` left for the kernel.
2. **Model:** nominal interfaces with explicit instances, not Go-style structural ones.
3. **Implementation:** pass the operations as records, not one copy per type.
4. **Syntax:** `interface` / `instance` / `where`, not `definterface`, and not Rust's `trait` / `impl`.
5. **Constraint names:** `number` and the rest go, and `where` is the one way. The alternative keeps them as shorthand.
6. **Operators:** stay built-ins typed by the interfaces, not methods of them.
7. **Instances for generic types:** without constraints of their own now. `(Comparable (List a))`-style ones come later.
8. **Where an instance may be:** the interface's module or the type's (Rust's orphan rule).
9. **A number's zero:** `zero` and `one`, not literals typed by what's expected.
10. **Opaque host types:** in this branch.

Questions 5 and 9 change what programs look like the most. You can answer "accept all", or change any by number. Say "gawc" to commit the draft as it stands.

## Owner

> Accept all, gawc

## Claude Code

Writing the answers in, marking the HLD accepted, filing its six tasks, and adding *Planned* to the epic's entry. First, the shape of the tasks `patterns` filed:

*ran: See how patterns' branch start and its tasks were written*

First the draft, on `master`, as with `patterns`; then the branch, starting with the acceptance and its tasks:

*ran: Commit the draft on master and start branch interfaces*

*ran: Accept the HLD, file its six tasks, note B216, B49, B34, and plan the epic's entry*

*ran: Index, check, and commit the branch's start*

Two of the new note lines run past 90 characters. Rewrapping them now; the fix goes in with step 1's commit:

*ran: Rewrap the two long notes*

I've accepted the HLD with all ten answers as proposed and started the `interfaces` branch. Two commits:
- `8f67dae` on `master`: the draft HLD, `doc/hl_rqmt/interfaces.md`.
- `e5aa25e`, the branch's first commit:
  - the HLD marked accepted, with the answers written in;
  - its tasks filed, B270 to B275, one per step;
  - notes on B216 (a number type variable has no zero) and B49 (host objects have no Candy type), which steps 4 and 5 fix;
  - a note on B34 (no `Collection` interface), which stays open, left for the kernel;
  - the epic's twelfth entry marked *Planned*.

Two notes I added on B216 and B49 ran past 90 characters. They're rewrapped but not yet committed, and will go in with step 1. The two other long lines those tests flagged are older text, which I left as they are.

Nothing is pushed: `master`'s two new commits (B269 and the draft) and the `interfaces` branch are local.

Step 1 is B270 (interfaces step 1: declarations):
- `interface`, `instance` and `where`, with their shapes in `special.cdy`;
- their analysis into Core;
- the checks an instance needs: every operation, each typed as the interface says, one instance per type per interface, defined in the interface's module or the type's.

A program can write them after this step, but nothing resolves an operation until step 2's checker. Say "go" for step 1.

## Owner

> Go

## Claude Code

Step 1. Reading how a top-level form becomes a `Top`: the `Top` type, `analyse-tops`, how a `sig` is kept, and how a module's names (its `Entry`s) are collected:

*ran: Read Top, Prog, Entry and locate the top-level analysis*

*ran: Read module-exports, add-deft, analyse-top and top-sig*

Before choosing Core's representation, counting where `TDef`/`TDefn` and the `CType` variants are matched, since a constraint has to ride on one or the other:

*ran: Count the matches on TDef, TDefn and CType's variants*

*ran: Find the Top matches and the spec's index format*

*ran: See each Top match's cases and default*

*ran: Find the helpers, Scope and Exports*

*ran: Read the rest of Scope, the entry helpers and analyse-module*

Writing the Core side:

*ran: Read analyse-module, is-upper, type-check's head and the top-level-only list*

*ran: Write the interfaces' analysis in core.cdy and the shapes in special.cdy*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

*ran: Check the helpers the new code uses*

*ran: See how a module's stem is set and top-module*

*ran: Read lower's and interp's Top matches*

*ran: Read emit's Top matches*

Writing step 1 (`interface`, `instance` and `where`, analysed into Core). Next I make the passes after analysis set the new declarations aside, and add the one-instance-per-type check.

*ran: Rename the new tops, and set them aside in type-check after the instance check*

*ran: Build T1 with the new code*

*ran: Give the remaining Top matches an else*

*ran: Find a typed empty statement list*

*ran: Fix lower's else and rebuild T1*

T1 builds. Trying the declarations and their errors:

*ran: Try the declarations and each error*

*ran: Fix the two messages; test nested, requires, the orphan rule and imports*

*ran: Fix the requires message; test orphan rule and an imported interface*

*ran: Read the spec index, an errors table and the grammar's keyword list*

*ran: Read the grammar's special-form list, a spec file's head, and how a multi-file example is written*

*ran: Read the spec's status rules and multi-file examples*

*ran: Read the rest of the blocks and how imports are tested*

*ran: See how draft spec files are run, and the multi-module test programs*

*wrote: `spec/26-interfaces.md`*

*ran: Run the new spec file on T1*

Every error row passes; the three `run` examples fail as a draft's may, until steps 2 and 3. Now the grammar, the spec's index and `sig`'s syntax line in `20-types.md`:

*ran: Add the forms to the grammar and the file to the spec's index*

*ran: Read the sig rule's paragraph*

*ran: Note where in 20-types.md, then run the whole test suite*

*ran: See the broken link*

*ran: Read the link test*

The new spec file isn't tracked yet, and the link check reads only tracked files. Marking it intent-to-add:

*ran: Track the spec file and run all the tests*

While the tests run, adding the "as built" note to the HLD's step 1, and a note on B270 (interfaces step 1: declarations):

*ran: Record step 1 in the HLD and B270*

*used ReadNotifications*

Meanwhile, the translator's time with these changes, against the old `bin`'s 1.57 s:

*ran: Time T1 translating the translator*

The tests are running alongside, so that timing isn't reliable; I'll measure again once they finish.

*ran: Check whether the test run has finished*

*ran: Wait for the test run to finish*

*ran: List the failures*

*ran: See the 20-types spec failure*

`sig`'s shape message now shows its optional `where` as `[Form]`. Updating those two rows:

*ran: Update the sig shape message in the spec*

The other two failures are only that `bin` isn't rebuilt yet. Rebuilding it, then the whole suite again and the time:

*ran: Rebuild bin, run all tests, time the translator*

*ran: Check line lengths, tokens and status*

All the long lines are older text. Adding the timing to step 1's "as built":

*ran: Add the timing to the HLD*

Step 1, B270 (interfaces step 1: declarations), is done and set to `review`. All 375 tests pass and `bin` is rebuilt; nothing is committed.

A program can now declare interfaces, instances and constraints, and the translator checks them. Calls aren't resolved yet: an operation such as `area` is still a name with no definition. The checker (step 2) and the pass that turns instances into plain Core (step 3) will fix that.

**What a program can write now:**
- **`interface`:** `(interface (Shape a) (requires (Named a)) (sig area (Fn (a) Double)) ...)`. Its operations become names of the module, so defining one again there is an error.
- **`instance`:** `(instance (Shape Square) (defn area (s) ...))`, giving one `defn` or `def` per operation.
- **`where`:** `(sig f T (where (Shape a)))`, the new optional last part of a `sig`.

**What's checked:**
- **An interface:** the name is Capitalised, the type variable isn't a constraint's name, there is at least one operation, and each operation's type holds the variable.
- **`requires` and `where`:** each names an interface and one of the right type variables.
- **An instance:** every operation is defined, once, and nothing else is. Its type is a named type, with plain type variables as its arguments.
- **Where an instance may be:** only in the interface's module or the type's (the orphan rule).
- **One instance per type per interface,** across the whole program.

Not checked yet, moved to step 2 because it needs the types: whether an instance's definitions match the interface's types.

**Spec:** `spec/26-interfaces.md` is new, as a draft. Its four error tables (25 rows) pass. Its three `run` examples fail until step 3, which a draft allows. In `20-types.md`, the `sig` rule mentions `where`, and the message for a malformed `sig` is now `sig: expected (sig Name Type [Form])`.

**Cost:** the translator translates itself in 1.63 s, up from 1.57 s, about 4%. Most of it is the new whole-program instance check. It's recorded in the HLD's step 1 note.

Say "gawc" to commit. Since `bin` changed, the commit gets `boot/124`.

## Owner

> What's the interface `Name` thing?

## Claude Code

If you mean `(interface (Name tvar) ...)` in the syntax line, `Name` isn't a real interface. It's a placeholder for the interface's own name, as `(deft Name ...)` is in the other spec files. In `(interface (Shape a) ...)`, `Shape` fills that slot.

If you mean the `Named` in my summary, `(requires (Named a))`, it's an example interface. It's declared in the `interfaces.requires` example in `spec/26-interfaces.md`:

```candy
(interface (Named a) (sig label (Fn (a) String)))
(interface (Shape a) (requires (Named a)) (sig area (Fn (a) Double)))
```

`Shape` requires `Named`, so a type can have a `Shape` instance only if it has a `Named` one too. A function constrained by `(where (Shape a))` can then use `label` as well as `area`. Nothing named `Named` is built in.

Here, `Name` and `Named` are only one letter apart, which is confusing. I can rename the example interface (`Labelled`, say) if you'd like.

## Owner

> Got it thanks, gawc

## Claude Code

*ran: Commit step 1 and check its bootstrap step*

*ran: Tag boot/124 and confirm it*

Step 1 is committed as `ba71fa8` on `interfaces`. The bootstrap check passed with no staging, and it's tagged `boot/124` (an annotated tag). The two rewrapped notes on B216 and B49 went in with it. Nothing is pushed.

Next is step 2, B271 (interfaces step 2: the checker):
- Each definition's `where` constraints go on its type variables, and an interface's operations can be used on those types.
- A call of an operation is resolved by the type of its arguments.
- A call's constraints are checked once the calling definition is checked, with two new errors: a type with no instance, and a type that's never known.
- An instance's definitions are checked against the interface's types (moved here from step 1).

Say "go" for step 2.

## Owner

> Go

## Claude Code

Step 2. Reading the checker's core: `Ctx`, `St`, how a global is typed and instantiated, and how `equatable` is checked at a definition's end, since the instance check follows that pattern.

*ran: Read Ctx, St, check-tops, check-top, top-types*

*ran: List the checker's functions*

*ran: Read name-type, check-compared, unify, bind-var, instantiate*

*ran: Read retype-top and find the Ctx and St constructors*

Writing step 2 in `check.cdy`:

*ran: Read report, put-vars, show and the imports*

*ran: Write step 2's checker*

*ran: Rename a local that shadowed at, and build T1*

*ran: Try the checker's cases*

*ran: Confirm that the valid programs type-check*

Every valid program passes the check, and a call through another constrained function without a `where` is caught. Running the spec on T1, then the whole suite in the background:

*ran: Run the whole spec on T1*

The three draft `run` examples still wait for step 3; everything else passes. Adding step 2's errors to the spec's tables:

*ran: Add step 2's errors to the spec and run it*

*ran: Reword the rule, rebuild bin, run all tests, time it*

All pass. Self-translation is 1.70 s against 1.63 at step 1; checking whether that's the machine, by timing step 1's `bin` now:

*ran: Time step 1's bin against the new one, alternating*

*ran: Drop is-interface-top, record step 2, rebuild and test*

Step 2, B271 (interfaces step 2: the checker), is done and set to `review`. All 375 tests pass and `bin` is rebuilt; nothing is committed.

The checker now resolves interfaces. A program that calls an operation type-checks but can't run yet: the translated program and the interpreter have no definition for `area` to call. Step 3 (`elaborate`) fixes that.

**What it checks now:**
- **Constraints of a use:** using an operation or a constrained function records a constraint on the type it's used at. Once the definition is checked, that constraint needs:
  - an instance, for a named type: `area: no instance of Shape for String`;
  - the definition's own `where`, for a type variable of the sig: `area: needs Shape of a: add (where (Shape a)) to the sig`. A required interface counts, so `(where (Shape a))` also gives `Named`.
- **A type that can't pick an instance:** one never known (`... is never known, and needs an instance of Shape`), `Any`, or a function is an error.
- **An instance's definitions** are checked against the interface's types, with its type put in: `defn area: expected Double, got String`, and `area takes 1 argument(s), as the interface says`.
- **An instance needs the instances its interface requires:** `instance Shape for Sq: needs an instance of Named for Sq, which Shape requires`.

**Tried and passing the check:**
- a generic `total` over a list;
- constrained functions calling each other;
- recursion;
- an instance's definition using another operation;
- an operation used as a value (`(map area xs)`);
- a value operation (`zero`) chosen by its expected type;
- an instance for `(Box b)` used at `Int` and `String`;
- an interface imported qualified.

**For step 3:** the interface declarations now stay in the typed program. `elaborate` can work out each use's types by matching the node's recorded type against the name's `sig`, so the checker records nothing extra.

**Caveat:** an instance's type variables could clash with an operation's other type variables of the same name. The spec and the library have no such case; step 3 renames them if it needs to.

**Spec:** 8 new error rows in `spec/26-interfaces.md`, all passing. The three `run` examples still wait for step 3.

**Speed:** no change. Step 1's `bin` and this one both translate the translator in 1.67–1.71 s today.

Say "gawc" to commit. It gets `boot/125`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 2, check and tag boot/125*

Step 2 is committed as `5d9487b` on `interfaces`. The bootstrap check passed with no staging, and it's tagged `boot/125`. Nothing is pushed.

Next is step 3, B272 (interfaces step 3: elaborate). It's the pass that makes programs that use interfaces run:
- an interface becomes a record of its operations;
- an instance becomes a value of that record;
- a constrained function takes one extra parameter per constraint;
- each call passes the instance its types chose, or, in generic code, its own parameter.

After it, both the translated Python and the interpreter run these programs, and `spec/26-interfaces.md` becomes stable.

Say "go" for step 3.

## Owner

> Go

## Claude Code

Step 3 is the largest. First, Core's expression nodes, since `elaborate` builds calls, field reads and lambdas, and how `emit` names locals:

*ran: Read Core's Expr and where type-check is called*

*ran: See how locals are named in emit and the interpreter*

*ran: Read local-py*

*wrote: `src/cdy/elaborate.cdy`*

Simplifying `given-dicts` to take the position directly, then wiring `elaborate` into `cdyc.cdy`:

*ran: Fix given-dicts and call elaborate after type-check*

*ran: Import elaborate and build T1*

*ran: Run the spec file and several programs, both ways, with mypy*

*ran: Run requires, value operations, extra type variables, several constraints and modules*

*ran: Give dictionaries positive ids and per-variable names, rebuild, rerun*

That last run was the modules program; rerunning the one that failed:

*ran: Rerun the program with several constraints*

The Python reads as intended. Next, a test program for interfaces across modules, since the orphan rule needs more than one file. Checking how `tst/cdy/cdyc/` programs import from `lib/`:

*ran: See how a test program imports its modules*

*ran: See the import syntax for lib modules*

*ran: Write a test program with interfaces across modules*

*ran: Import units from beside geometry, rerun*

*ran: Fix string.join's argument order, rerun*

Both implementations agree and mypy passes. Now `spec/26-interfaces.md` becomes stable, and the orphan rule points at this program:

*ran: Make the spec file stable, rebuild bin, run all tests*

*ran: See which rule lacks an example*

The rule has its *Tested in*, but the line break split it in two. Rewrapping:

*ran: Rewrap the Tested in line and recheck*

Only Candy code lines run past 90, which the rule doesn't cover. Running the spec file's Python-side checks (each example translated, run and passed through `mypy --strict`), and the time:

*ran: Run the spec file's Python checks and time against step 1's bin*

Same speed as before. Recording step 3 in the HLD and on B272 (interfaces step 3: elaborate):

*ran: Record step 3 in the HLD and B272*

*ran: Show the hoisting problem*

*ran: Give the value a known type and rerun*

Confirmed. Rewriting `elaborate`'s ordering:

*ran: Place each instance where it is written, rebuild, rerun*

That works, both ways. Rechecking the program whose instances come in reverse order of `requires` (Solid, then Shape, then Named), then the full suite:

*ran: Check instances in reverse order, rebuild bin, run all tests*

*ran: Read a defect's repro format and run the case*

*ran: Read an open defect's repro section*

*ran: Read the def-order rule and its errors*

*ran: Read check-order and its messages*

*ran: Read order-errors and shown-name*

*ran: Read shown-name*

*ran: Check definition order after elaborate; try three cases*

Both cases are caught now, and a function that uses an operation can still come before the instance. "Used before its def" reads oddly for an instance, so I'll say "before the instance is written":

*ran: Word the instance's order error*

A program can write a name with `--` itself (`util--greet`), so that marker isn't safe. Macro code's names use `__` because no program can write it, so I'll switch to that (`Shape__Sq__area`):

*ran: Name instances with __, and check a program can't write it*

A program can't write `__`, but `gensym` makes names with it. Checking the form `gensym` uses, so the two can't be confused:

*ran: Find gensym's name format*

*ran: Name instances inst__I__T and recognise them*

*ran: Fix the sig lines, rebuild, rerun the order cases*

Both read well now. Fixing the comments I put in the wrong order, adding the rule and its errors to the spec, and correcting step 3's note:

*ran: Fix comment order, add the order rule to the spec, correct the HLD note*

*ran: Rebuild bin, run all tests, time, status*

Step 3, B272 (interfaces step 3: elaborate), is done and set to `review`. All 384 tests pass and `bin` is rebuilt; nothing is committed.

Programs that use interfaces now run, translated and on the interpreter, with the same output, and the generated Python passes `mypy --strict`.

**How `elaborate` turns interfaces into plain Core** (a new module, `src/cdy/elaborate.cdy`, run after every `type-check`, macro code included):
- **An interface** becomes a record with a field per operation, plus one per interface it requires.
- **An instance** becomes top-level functions (`inst__Shape__Sq__area`) and a dictionary value, `inst__Shape__Sq`. Programs can't write `__`, so these names can't clash with a program's own.
- **A constrained function** takes its dictionaries as extra first parameters. For `(where (Shape a) (Named b) (Shape b))`:
  ```python
  def f[a, b](dict_Shape_a: Shape[a], dict_Named_b: Named[b], dict_Shape_b: Shape[b], x: a, y: b) -> str:
  ```
- **Calls:** an operation at a known type calls its instance's function directly, so it costs nothing. In generic code it goes through the dictionary.
- **Order:** each instance stays where it's written. Its dictionary is held back until those it requires are made, so instances work in any order.

**Two changes since the first try:**
- **Instances are no longer hoisted.** Moving them above everything broke `(instance (Zero Sq) (def zero (Sq BASE)))` even with `BASE` defined above it.
- **Definition order covers instances.** The check runs again on the elaborated program, so using an instance at top level above where it's written is a translation error, not a crash: `the instance Shape for Sq is used before the instance is written` ([[interfaces.order]], a new rule).

**Tried:**
- `requires` chains, with instances in reverse order;
- value operations such as `zero` and `empty` in generic code;
- an operation with a type variable of its own;
- several constraints on one function;
- instances for `(Box b)`;
- operations and constrained functions used as values;
- tail recursion with dictionaries;
- across modules: `tst/cdy/cdyc/interfaces.cdy` is new, with an instance in the interface's module and one in the type's.

**Spec:** `spec/26-interfaces.md` is now stable, with 40 examples, all passing. It gains the `interfaces.order` rule.

**Speed:** the same as before. A program with no interfaces comes out exactly as it did, so the translator's own Python doesn't change.

Say "gawc" to commit. It gets `boot/126`.

## Owner

> def f[a, b](dict_Shape_a: Shape[a], dict_Named_b: Named[b], dict_Shape_b: Shape[b], x: a, y: b) -> str:.... Can you explain this python function definition syntax

## Claude Code

That line uses Python 3.12's type parameter syntax (PEP 695). This is how the translator spells every generic Candy function, not just ones with interfaces.

```python
def f[a, b](dict_Shape_a: Shape[a], dict_Named_b: Named[b], dict_Shape_b: Shape[b], x: a, y: b) -> str:
```

**`f[a, b]`** declares two type variables, `a` and `b`, that only this function sees. It's the same as Candy's `(sig f (Fn (a b) String) ...)`, where `a` and `b` are the sig's type variables. Before 3.12 you had to write `a = TypeVar("a")` at module level and use it in the signature. The brackets do that inline.

**`name: Type`** on each parameter is an annotation. Python ignores it when running; mypy checks it. So `x: a` says `x` has whatever type `a` is at this call.

**`Shape[a]`** is the interface's record type, applied to `a`. `elaborate` emits each interface as a generic `NamedTuple`, roughly:
```python
class Shape[a](NamedTuple):
    area: Callable[[a], float]
```
So `Shape[a]` means "a dictionary whose `area` takes an `a`". `dict_Shape_a: Shape[a]` is the parameter the `(where (Shape a))` constraint added.

**`-> str`** is the return type, Candy's `String`.

**Why mypy can check it:** at the call `f(inst__Shape__Sq, inst__Named__Sq, inst__Shape__Sq, Sq(1.0), Sq(2.0))`, mypy works out `a = Sq` from `x` and `b = Sq` from `y`. It then checks that each dictionary has the right type: `inst__Shape__Sq` is a `Shape[Sq]`, so it fits `Shape[a]`. Passing the wrong dictionary would be a mypy error. That's mypy's second check, on top of Candy's own checker.

When the program runs, the brackets and annotations do nothing. `f` is an ordinary function with five parameters, and `dict_Shape_a.area(x)` just calls the function stored in the record's `area` field.

## Owner

> Gawc step 3

## Claude Code

*ran: Commit step 3, check and tag boot/126*

Step 3 is committed as `0c8a4bf` on `interfaces`. The bootstrap check passed with no staging, and it's tagged `boot/126`. Nothing is pushed.

Next is step 4, B273 (interfaces step 4: the built-in constraints). It's the step that touches the translator itself:
- `system.cdy` declares `Number`, `Integer`, `Float`, `Comparable`, `Appendable` and `Equatable` as interfaces, and the operators are typed by them with `where`.
- `zero` and `one` come in, and `list.sum` and `math.abs` move onto them.
- Generic number code on Python is checked for overflow at each step.
- The constraint names (`number` and the rest) go: 8 library `sig`s and 17 spec examples are rewritten.

It will likely need staging (`old-library`), since the old `bin` reads `system.cdy` from beside it.

Say "go" for step 4.

## Owner

> Go

## Claude Code

Step 4 is the largest step, and it touches the translator's own `sig`s. First, how the constraint variables work today: `constraint-of`, where it's used, and how the built-ins' types are read:

*ran: Read constraint-of and find its uses*

*ran: Read emit's uses of constraints and system.cdy's constrained sigs*

*ran: Find Builtin and the readers of system.cdy*

*ran: Read read-builtins, declarations and with-system*

*ran: Find the matches on Builtin and how system.cdy is loaded*

Writing 4a-1:

*ran: Read read-type, all-declared and global-ref*

*ran: Read read-type and all-declared in full*

*ran: Find within and emit's type-variable spellings*

*ran: Write 4a-1: built-in interfaces as constraints*

T1 builds. Trying `where` with the built-in interfaces:

*ran: Try where with the built-in interfaces*

A built-in interface can't be called `Float`, since the `Float` type has that name and they share one namespace. I'll call it `Floating` for now and flag it to you:

*ran: Rename to Floating, rebuild, rerun*

*ran: Run the built-in interfaces without literals*

Every form works on both implementations and matches today's behaviour, including overflow checked at the result in generic code. Now the spec: the constraints rule in `25-checking.md`.

*ran: Read the constraints rule in the spec*

In 4a-1 both spellings work, so the section gets a paragraph and an example for `where`; 4a-2 rewrites the rest. The new errors go into `26-interfaces.md`:

*ran: Add where with built-in interfaces to the spec, and its errors*

Both spec files pass. Rebuilding `bin` and running the whole suite:

*ran: Rebuild bin and run all tests*

*ran: See the warning*

*ran: Record 4a-1 in the HLD and B273*

Step 4 was too big for one commit, so I've split it in three. Part 4a-1 is done: all 384 tests pass and `bin` is rebuilt. Nothing is committed, and B273 (interfaces step 4: the built-in constraints) is set to `in-progress`.

**The split:**
- **4a, the syntax:** `where` replaces the constraint names. It takes two bootstrap steps, as `patterns`' step 4 did, because the old and new translators each have to read the other's sources:
  - **4a-1 (done):** the built-in interfaces are declared in `system.cdy`, and `where` gives their constraints. The old constraint names still work.
  - **4a-2:** every `sig` is rewritten to `where` (19 in `system.cdy`, 8 in the library and translator, the spec's), and `number` and the rest become plain type variables.
- **4b:** `zero` and `one`, with `list.sum` and `math.abs` on them.
- **4c:** the built-in instances become dictionaries in generic number code, so overflow is checked at each step on Python.

**What 4a-1 does:** `system.cdy` declares six bodiless built-in interfaces: `Number`, `Integer`, `Floating`, `Comparable`, `Appendable` and `Equatable`. A `sig` can now say `(sig twice (Fn (a) a) (where (Number a)))`, which means what `(Fn (number) number)` does. Internally `a` becomes `a:number`, so the checker and `emit` keep their existing machinery until 4c. Python still gets `def twice[a: (int, float)](x: a) -> a`.
- Two built-in interfaces on one variable take the narrower: `(Number a) (Comparable a)` is `number`. Two that neither contains is an error: `sig f: a can't be both number and appendable`.
- User and built-in interfaces mix: `(where (Shape a) (Equatable a))` works.
- An instance of a built-in interface, or `requires` of one, is an error for now. The built-in types' instances are the spelling's.

**Decision for you:** the HLD named the interface for `/` `Float`, but types, values and interfaces share one namespace, so it would clash with the `Float` type. I called it `Floating` (Haskell's word is `Fractional`). Tell me if you'd prefer another name.

**Spec:** `checking.constraints` gets a paragraph, an example and three error rows for `where`. `26-interfaces.md` gets the two built-in-interface errors.

**Bootstrap:** this commit needs staging `old-library`, because the old `bin` can't read the new `system.cdy`. The suite warns as expected. After committing I'll add the hash to `STAGING`, then run `--step` and tag `boot/127`.

Say "gawc" to commit 4a-1.

## Owner

> Gawc

## Claude Code

*ran: Read the STAGING table*

*ran: Commit 4a-1, stage it old-library, check the step*

*ran: Tag boot/127*

4a-1 is committed as `3598166` on `interfaces`. The bootstrap check passed staged `old-library`, and it's tagged `boot/127` (staging: old-library). Nothing is pushed.

The `STAGING` line for this commit in `script/bootstrap.py` is uncommitted. It can't go in the commit it names, so as before it'll go in with the next commit.

Next is 4a-2:
- every `sig` that uses a constraint name is rewritten to `where`: the 19 in `system.cdy`, the 8 in the library and the translator (`math.abs`, `min`, `max`, `list.sort`, `merge`, `sum`, the prelude's `index-of`, the interpreter's `cmp`), and the spec's examples;
- `number`, `comparable` and the rest become ordinary type variables;
- the interface rule that a type variable can't be a constraint's name goes.

Say "go" for 4a-2.

## Owner

> Go

## Claude Code

4a-2. Finding every place a constraint name is used as a type variable, in the sources, the tests and the spec:

*ran: Find the constraint names in sigs and types*

Rewriting the `sig`s needs a small script: it finds each `(sig ...)`, gives each constraint name a letter of its own and adds the `where`. Some uses aren't in a `sig`, so listing those first:

*ran: List spec uses of constraint names outside a sig*

I'll rewrite `sig`s in place, adding the `where`. For a type written alone in backticks (a table cell, say), I'll put the `where` inside the same code span. The prose gets rewritten by hand.

*ran: Rewrite the constraint names to where, and show the sig changes*

*ran: Guard the script and rerun on the rest*

The library and `system.cdy` came out right. `40-expressions.md` and `60-library.md` weren't rewritten, though; checking why:

*ran: Check the spec files' state*

The backtick matching got out of step at the code fences (```` ``` ````). I'll match spans line by line instead:

*ran: Rerun on the spec line by line, and show the table changes*

*ran: Read constraint-of and the deft rule*

*ran: Read the two rules' clauses*

*ran: Make constraint-of read only a:number; drop the two rules*

The script also rewrote a `sig` inside an `interface` row in `26-interfaces.md`, a row this step deletes anyway. Checking every other `25`/`26` change, and the spec rows tied to the dropped rules:

*ran: Review the spec rewrite and the rows to change*

Now the hand edits: drop the two rules' rows and the naming table's clause, and find the prose that still describes the constraint names:

*ran: Drop the rules' rows and find the remaining prose*

*ran: Read the prose to rewrite*

Rewriting the constraints section around `where`, with the interfaces table replacing the variables table, and fixing the other three passages:

*ran: Rewrite the constraints section and the other passages*

*ran: Build T1 and run the whole spec*

In a declaration module, a `sig` with a `where` is taken for a bodiless declaration, because the check counts three items. Fixing it:

*ran: Count a where'd sig as a definition's, rebuild, run the spec*

Four messages now name the `sig`'s variable, `a`, rather than its old constraint name, as they should. Updating those rows:

*ran: Update the four messages; check a program can't write a:number*

The spec passes. But a program can write `a:number` itself and get the constraint, a back door into the internal encoding. Making `:` in a type variable's name an error:

*ran: Read check-type*

*ran: Reject : in a written type variable, rebuild, retry*

Still accepted. Seeing how the reader takes `a:number`:

*ran: See how a:number is read*

*ran: Read check-types and top-sig's start*

*ran: Check string.contains's argument order*

Its arguments are the other way round: `(string.contains part s)`. The same mistake is in `instance-name` earlier, `(string.contains n "__")`, which I've since replaced; checking for any other:

*ran: Fix the argument order, rebuild, retry*

Caught now. Adding it to the spec, then rebuilding `bin` and running everything:

*ran: Add the spec row, rebuild bin, run all tests*

*ran: See the warning, the diff size, and time it*

*ran: Record 4a-2 in the HLD and B273*

One prose line I edited runs to 91 characters; rewrapping:

*ran: Rewrap the line and recheck the links*

*ran: Check the rewrapped lines' lengths*

*ran: Read the paragraph to rewrap*

*ran: Rewrap the operators paragraph*

*ran: Rewrap the paragraph's end and rerun its spec file*

4a-2 is done: all 384 tests pass and `bin` is rebuilt. Nothing is committed.

The constraint names are gone. Every `sig` that used one now says it with `where`:
```
(sig + (Fn (a a (Rest a)) a) (where (Number a)))
(sig sum (Fn ((List a)) a) (where (Number a)))
(sig index-of (Fn (a (List a)) (Maybe Int)) (where (Equatable a)))
```

**What changed:**
- **Rewritten by a script:** the 19 in `system.cdy`; 8 in the library and translator (`math.abs`, `min`, `max`, `list.sort`, `merge`, `sum`, the prelude's `index-of`, the interpreter's `cmp`); the spec's examples, and the types in its tables.
- **`number` and the rest are ordinary type variables now.** So the rules that kept them out of a `deft`'s or an interface's type variables are gone, with their spec rows.
- **Error messages:**
  - A `sig`'s own variable is named as written: `expected a, got Int`, where it used to say `expected number, got Int`.
  - A fresh constrained variable is still named by its constraint, lowercase: `expected number, got String`.
- **`checking.constraints` is rewritten around `where`:** the table lists the six interfaces and the types each takes.

**Two bugs found and fixed on the way:**
- **A `sig` with a `where` in a declaration module** (`math.cdy`, `list.cdy`) was taken for a bodiless built-in declaration. It's now counted as the definition's `sig`.
- **A program could write `a:number` itself** and get the constraint through the translator's internal naming. That's now an error: `a:number isn't a type variable's name: a constraint is (where (Number a))`. Finding this also turned up a mistake of mine: I had `string.contains`'s arguments the wrong way round (it's `(string.contains part s)`).

**Speed:** the same as before.

**Bootstrap:** staged `old-library` again, because `boot/127` has the declaration-module bug above. The `STAGING` line for 4a-1 is in this diff, as planned, and I'll add this commit's after it.

Say "gawc" to commit 4a-2. It gets `boot/128`.

## Owner

> Gawc

## Claude Code

*ran: Commit 4a-2, stage it, check and tag boot/128*

4a-2 is committed as `5ef02c8` on `interfaces`. The bootstrap check passed staged `old-library`, and it's tagged `boot/128` (staging: old-library). Its `STAGING` line in `script/bootstrap.py` is uncommitted and goes in with the next commit. Nothing is pushed.

Next is 4b, the rest of B216 (a number type variable has no zero):
- `Number` gets `zero` and `one`, values whose type is chosen by what's expected: `(sig zero a) (where (Number a))`.
- `list.sum` starts from `zero`, so an empty list sums to it instead of panicking.
- `math.abs` compares with `zero` instead of writing `(- x x)`.

There's a catch, which 4c is meant to fix. In generic code a lone `zero` can't know its size until dictionaries carry it. Python can use a plain `0` for every number type. The interpreter's values carry their size, though, so a generic `zero` there has no size to take. I see two ways:
1. **Do 4c first** (the dictionaries), then `zero` falls out: it's a field of the `Number` dictionary, the same on both implementations.
2. **Special-case `zero` for now:** a bare `0` that takes its size from the first number it meets, in the interpreter only.

I recommend 1: swap the order, dictionaries (4c) next and `zero` after. Option 2 would be a hack that 4c then removes.

Say "go" to do 4c (dictionaries) next, or tell me which you'd prefer.

## Owner

> Go

## Claude Code

4c: the built-in number interfaces become dictionaries in generic code. Two things to check before designing it: how a number literal is held in Core, and whether `emit` already spells an operator as its size-checked function when it's a value at a known type:

*ran: Read Form, and see how + as a value is spelled*

*ran: Re-read elaborate's entry, elab-top and the call case*

*ran: Read elab-top, elab and constrained-call as they stand*

Writing 4c:

*ran: Write 4c's number dictionaries in elaborate, build T1*

A `def` can only use functions defined above it. Moving `NUMBER_TOPS` to the end of the file:

*ran: Move NUMBER_TOPS last and rebuild T1*

*ran: Run generic number code both ways, with mypy and overflow*

*ran: Find the result check and the spec's words on it*

*ran: Read the result check and where it's wired*

Removing the result check:

*ran: Find the Env field and its construction*

*ran: Drop emit's result check and its Env field, rebuild T1*

Now the spec's words on overflow in generic code:

*ran: Find the overflow rule's generic clause and run the spec*

*ran: Read the overflow rule*

*ran: Rewrite the overflow rule's generic clause, add its example*

That passes. Rebuilding `bin`, running everything, and checking whether the translator's own Python now carries the number dictionaries:

*ran: Rebuild bin, run all tests, time it*

*ran: Find the translator's number-generic functions*

Only `math.abs`. The number dictionaries go first, so they can't change the definition order; the second check is needed only with user interfaces. Running it only then:

*ran: Skip the second order check without user interfaces, time it*

Still 1.98 s, so the second check wasn't the cost. Profiling where the time goes:

*ran: Profile the passes*

*ran: Add a cheap check before elaborating a definition, time it*

Back to 1.81 s, the old `bin`'s time. Rebuilding `bin` and running everything:

*ran: Rebuild bin, run all tests, time, rerun earlier programs*

*ran: Find numbers.md's for-now note*

*ran: Record 4c in the HLDs and B273*

4c is done: generic number code now checks overflow at each step. All 384 tests pass, `bin` is rebuilt, and nothing is committed. I did it before 4b, as you agreed, since a generic `zero` needs its dictionary.

**What it does:** a function generic over a number, such as `(where (Number a))`, now gets its type's operations as a dictionary, the same way a user interface does:
- **Three records,** with names no program can write:
  - `iface__Number`: `add`, `sub`, `mul`, `zero`, `one`;
  - `iface__Integer`: those, plus `quot` and `mod`;
  - `iface__Floating`: those, plus `div`.
- **An instance per number type,** `inst__Number__Int` and the rest. Each field is the operator typed at that type, so it's the already size-checked function on Python and the interpreter's own on the other. There's also an `Any` instance for gradual code.
- **They're added only to programs that have such a function,** at the start.
- **A generic `+` becomes the dictionary's `add`,** folded over three or more arguments.
- **An `Integer` function calling a `Number` one passes its dictionary rebuilt as a `Number` one.**
- **Comparisons, `++` and `=` take no dictionary,** since they don't depend on a size.

**Result:** `(- (+ x x) x)` on 2000000000 now panics at the `+` on both implementations, `candy: +: Int overflow: 2000000000 + 2000000000`. Before, the Python target only checked the final value, which is in range. `Byte`, `Long`, `Float`/`Double` and `Integer`/`Floating` functions all work and pass mypy.

**Removed:** `emit`'s old check on a generic call's result (`numeric-functions`, `checked-result`) is now redundant and gone.

**Spec:** `expr.overflow`'s "for now, the result only" clause is rewritten, with a new panic example. `numbers.md` Question 2 is marked done.

**Speed:** the translator's one such function is `math.abs`. At first that made it 10% slower (1.82 → 2.03 s), because `elaborate` rebuilt the whole program. A cheap first walk now skips definitions that use nothing needing a dictionary, so the speed is back to the old `bin`'s (1.82 vs 1.84 s).

**Bootstrap:** the bootstrap test gives no warning this time, so no staging is expected. 4a-2's `STAGING` line goes in with this commit.

Say "gawc" to commit 4c. It gets `boot/129`. Then 4b (`zero` and `one`) is next.

## Owner

> Gawc

## Claude Code

*ran: Commit 4c, check and tag boot/129*

4c is committed as `3d2c9c8` on `interfaces`. The bootstrap check passed with no staging, and it's tagged `boot/129`. Nothing is pushed.

Next is 4b, the rest of B216 (a number type variable has no zero):
- **New built-ins:** `zero` and `one`, `(sig zero a (where (Number a)))`, their size chosen by the expected type. At a known type they're a literal (`0`, `0l`, `0.0f`, ...); in generic code they're the dictionary's field.
- **`list.sum`** starts from `zero`, so an empty list sums to it instead of panicking.
- **`math.abs`** compares with `zero` instead of writing `(- x x)`.
- **B216 closes**, and the spec's two *for now* notes about it go.

Say "go" for 4b.

## Owner

> Go

## Claude Code

4b. Seeing how a built-in value such as `empty-list` is spelled and given to the interpreter, and the current `list.sum` and `math.abs`:

*ran: Read how a built-in value is declared and spelled, and sum and abs*

*ran: See the interpreter's built-in values and math.abs's comment*

*ran: Read the spelling entries, system.cdy's values and B216*

*ran: Find where the number built-ins are spelled and declared*

*ran: Declare zero and one, spell them, and have elaborate write them*

Removing the `(if false ...)` I left as a placeholder:

*ran: Read elaborate's entry*

*ran: Tidy elaborate, rewrite list.sum and math.abs, build T1*

*ran: Read the staging kinds*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

*ran: Find the spelling check*

*ran: Read the spelling check both ways*

*ran: Find the other direction of the check*

*ran: See where the spellings are checked and used*

*ran: Find where a sig needs a spelling*

*ran: Find the declared-needs-spelling check*

Exempting `zero` and `one` from the declared-needs-a-spelling check:

*ran: Read the check's lines*

*ran: Exempt zero and one from the spelling check, build T1*

T1 builds. Now testing `zero`, `one`, `list.sum` and `math.abs` on both implementations:

*ran: Run zero, one, sum and abs on both implementations*

Both implementations agree and mypy passes. One message leaks the internal name `t14:number`, so I'll find where it's written:

*ran: Find the show error and tvar-base*

A `zero` whose type is never known should be an error in `elaborate`, worded like an interface's, rather than an Int that `emit` can't show:

*ran: Make an unknown zero an error, rebuild, try the edge cases*

The edge cases are right. Now the spec: a rule `expr.zero`, `zero` and `one` in the built-ins' index, and the two B216 notes:

*ran: Read the B216 notes and the index's number rows*

*ran: Check whether in_range is still used; find math.abs's row*

`in_range` no longer has a caller since 4c, so it goes too. Now the spec and doc edits:

*ran: Read the context of each edit*

*ran: Add expr.zero to the spec and drop B216's notes*

*ran: Read list.sum's examples*

*ran: Turn the empty-sum panic into a run example, run the spec*

Both failures are in my examples, not the translator. `(cube (+ one one))` really has a type that's never known, and the `the` message has its own wording. Fixing the examples:

*ran: Fix the two examples and rerun the spec*

The spec passes. Rebuilding `bin`, running all tests and timing it, while I write up the backlog and the HLD:

*ran: Rebuild bin, run all tests, time it*

*ran: Read B216 and the HLD's zero section*

*ran: Find where to add 4b's notes*

*ran: See how a fixed field is written*

*ran: Close B216 for review, note 4b in B273 and the HLD*

Those three long lines were already there. Waiting for the tests.

*used ReadNotifications*

*used ToolSearch*

The rebuild and the full test run are still going in the background. I'll report when they finish.

## Owner

> <task-notification>
> <task-id>bu4nia7k6</task-id>
> <tool-use-id>toolu_017d5DGFkNe2f7WbNWue1rf2</tool-use-id>
> <output-file>/tmp/claude-1000/-home-skerrj-dev-exp-candy/6c70cbd1-66b3-43e2-8d60-e7953bc0be8c/tasks/bu4nia7k6.output</output-file>
> <status>completed</status>
> <summary>Background command "Rebuild bin, run all tests, time it" completed (exit code 0)</summary>
> </task-notification>

## Claude Code

*ran: Read the test and timing results*

*ran: Read the warning*

*ran: Find the warning text*

The warning's text got cut off, so I'll find which test emits one:

*ran: Find tests that warn*

*ran: Rerun the two warning tests to see the warning*

4b is done: `zero` and `one` work on both implementations, and B216 (a number type variable has no zero) is fixed. All 384 tests and the spec's 542 examples pass, mypy passes, and speed is unchanged (1.79–1.82 s against 1.81–1.82 s). `bin` is rebuilt; nothing is committed.

**What changed:**
- **`zero` and `one`** are new built-ins in `system.cdy`, `(sig zero a (where (Number a)))`. They take the type they're used as: `(the Long zero)` is `0l`, `(def b one)` with `b` a `Byte` is `1b`.
  - At a known type, `elaborate` writes the type's literal. In generic code it reads the dictionary's `zero` field, which 4c's records already had.
  - A type that's never known is an error: `zero: the number type it is used at is never known`.
  - With `Any`, they're an `Int`'s 0 and 1.
- **No Python spelling:** `elaborate` always replaces them, so a new list, `ELABORATED` in `core.cdy`, exempts them from the check against `spelling.py`.
- **`list.sum`** is now `(fold + zero xs)`. An empty list sums to its type's zero instead of panicking; that spec example changed from a panic to `0l`.
- **`math.abs`** is three clauses comparing with `zero`, replacing the `(- x x)` and `(* x x)` workarounds. Infinity, NaN and -0.0 give the same results as before.
- **Runtime:** `in_range` in `primitives.py` had no caller left after 4c, so it's gone.
- **Spec:** a new rule, `expr.zero`, in `40-expressions.md`, with run and error examples, and a row in the built-ins' index. B216's *for now* notes in `checking.constraints` and `library.list` are gone.
- **Records:** B216 (a number type variable has no zero) is set to `review` with `fixed: interfaces`. 4b's notes are in B273 and the HLD.

**The commit needs staging.** I'd hoped it wouldn't, but the bootstrap test warns that `boot/129` can't read the new `system.cdy`: it wants a Python spelling for `zero`. So after the commit I'll add `old-library` to `STAGING` for it, as in 4a, and that line goes in with the next commit.

Say "gawc" to commit 4b. It gets `boot/130`. Then step 5 is next: opaque host types (B274, which closes B49).

## Owner

> Gawc

## Claude Code

*ran: Commit 4b, stage it, check and tag boot/130*

4b is committed as `e6b1948` and tagged `boot/130`. The bootstrap step passed with `old-library` staging. Its `STAGING` line in `script/bootstrap.py` is uncommitted and goes in with the next commit. Nothing is pushed.

With 4a, 4b and 4c done, step 4 is complete. I'll set B273 (the built-in constraints) to `review` in step 5's commit, alongside B270–B272.

Next is step 5, opaque host types (B274, which closes B49): a bodiless `deft` in a declaration module, such as `(deft HostFn)`, makes a type only the host creates and uses. `module-dir` becomes `(Fn (HostFn) String)`, and `=` or `show` on such a value is an error. Say "go" for step 5.

## Owner

> Go

## Claude Code

Step 5. Reading B49, B274, the HLD's step and how host values are typed today:

*ran: Read B49, B274, the HLD's step 5 and translator.cdy*

*ran: Find module-dir's uses, its runtime, and how built-in types are read and spelled*

Built-in types are keyed by bare name and visible to every file, but this type has to belong to `translator`. Checking how a declaration module's values become visible to its importers:

*ran: Read Builtin, Entry and declaration module exports*

*ran: Read declaration-exports and the uses of Declared*

*ran: Read module-exports*

Now how a type name in a `sig` resolves to a `TCon`:

*ran: Find type resolution*

*ran: Read the type-name resolution paths*

*ran: Find TCon module assignment, show and = checks, and declarations*

*ran: List type functions, read equatable, show and is-declaration-form*

*ran: Find where a type's module is resolved*

*ran: Read emit-type*

`emit-type` spells only `system` types from `spelling.py`. Now `has-fn` in the checker, which `=` uses, and what `Ctx` knows about built-ins:

*ran: Read has-fn, Ctx and bind-equatable*

*ran: See how Ctx is built and whether builtins reach the checker*

*ran: Read self_host's entry points and the staging code*

*ran: See how test-runner added a built-in, and build_with*

test-runner added two built-ins in one commit with no staging, so the old `bin` may cope. Writing it and trying:

*ran: Read module_dir, translator spellings and library-dir*

*ran: Read read-sigs' head, has-fn's users and field-holds-fn*

*ran: Read builtin-key and find spelling-kind*

*ran: Write opaque host types, try building T1 with bin*

*ran: Split out 5a, build T1 with the parent's runtime*

T1 built. `build_bin` would rebuild T1 with the live runtime, so I'll run its remaining steps from this T1 directly:

*ran: Rebuild bin from the staged T1, then check bin builds T1 normally*

`bin` is now 5a's, and it builds T1 with the live runtime. Trying a host type in a program:

*ran: Try HostFn: use, =, show, put, wrong types*

*ran: Read declaring-module*

`BType` carries no module, so a host type's owner comes from its key (`translator.HostFn`). Extending `declaring-module`, using it in `check-type`, and fixing my test:

*ran: Name the module in the unknown-type error, retry*

*ran: Find module-dir in the spec and test, and the types rules*

*ran: Read the library intro, translator paragraph and types table*

*ran: See how the link test treats translator's built-ins*

Translator built-ins are exempt from the link test. Writing the rule and the library's words:

*ran: Add types.host and update library's words, run the spec*

The spec passes. 5a's spec mustn't claim what only 5b does, though, so I'll hold `module-dir takes it` and the library intro's change until 5b:

*ran: Keep 5a's spec to what 5a does*

`bin` predates the `declaring-module` change, so I'll rebuild it, now the normal way, and run everything:

*ran: Rebuild bin, run all tests with warnings, time it*

*ran: See the failures, and why the old bin stopped working*

*ran: Read spelling-kind and the Map spelling*

*ran: Reproduce the Map show error*

*ran: Find the failing spec example*

*ran: Fix the host-type test in emit, find the library-errors case*

*ran: Update the library-errors case, read the bootstrap test*

*ran: Read the bootstrap library test*

*ran: Read run_step and the bridge*

*ran: Read the bridge function*

*ran: Add the old-both staging and teach the test it*

Rebuilding with the `emit` fix and running everything, with lint over the script and test I touched:

*ran: Rebuild bin, run all tests and the linters*

*ran: See which file needs formatting, and whether it did before*

*ran: Format the test file, time old against new*

The old `bin` now stops at once because it can't read the live `spelling.py`, so I'll time it on its own runtime:

*ran: Time the old bin on its runtime against the new*

Speed is unchanged. Recording 5a in B274, the HLD and B273 (step 4 done, so `review`):

*ran: Note 5a in B274, B273 and the HLD*

*ran: Write the notes with the right file name, check them*

5a is ready: host types work, with `HostFn` declared in `translator.cdy`. All 384 tests pass, along with the spec's 549 examples, ruff, mypy, pyright and pylint. Speed is unchanged (1.84 s against 1.82–1.94 s). Nothing is committed.

**Why step 5 is two commits.** One bootstrap step can't both add a built-in and have the translator use it, because the translator before reads its own library and the live `spelling.py`. So:
- **5a (this one):** declares `HostFn` and `host-fn`. `module-dir` stays typed `Any`.
- **5b (next, no staging):** types `module-dir` as `(Fn (HostFn) String)`, and `include.cdy` passes `(host-fn sym-name)`.

**What 5a does:**
- **Declaring:** any declaration module can declare a type with a bodiless `deft`, such as `(deft HostFn)`. It's keyed by its module (`translator.HostFn`), and only that module's importers see it. A file that doesn't import the module is told which one declares it.
- **Spelling:** `spelling.py` spells it as `_cdy_Callable[..., object]`, and `host-fn` makes one from a function. Generated code passes mypy.
- **Not data:** `=` on one is an error, inside a list too (`=: a host's value can't be compared, got HostFn`), and so is showing or `put`-ting one.
- **Spec:** a new rule, `types.host`, in `20-types.md`, with seven error examples, and a row in the types table. A test's expected error changed: a `deft` in `translator.cdy` used to be rejected outright, and now it needs a spelling.
- **Fixed along the way:** my first version called a plain `Map` a host's value in `show`, which caught 3 spec tests. It now tests that the type's key names its module.

**Bootstrap needs a new staging kind.** The translator before (`boot/130`) can read neither the new library nor the new runtime, and none of the three existing kinds covers both. So I added `old-both` to `script/bootstrap.py`: the bridge runs with the parent's library and runtime, then the step's own library goes back. I built `bin` that way by hand. `test_bootstrap.py` now recognises the case and warns for it, instead of failing with "two steps are needed".

**Backlog:**
- B273 (the built-in constraints) is set to `review`, since step 4 is done.
- B274 (opaque host types) is `in-progress`, with the plan noted, as is the HLD.
- 4b's `STAGING` line goes in with this commit.

Say "gawc" to commit 5a. It gets `boot/131`, and then I'll add its `old-both` `STAGING` line and do 5b.

## Owner

> Can you list all the current host-fn sigs, defn, calls ect

## Claude Code

*ran: List every mention of host-fn and HostFn*

`host-fn` has no `defn` and no calls in the translator yet: it's a bodiless `sig` whose body is the runtime's. Everything is in the 5a working tree:

**Declarations, in `src/cdy/translator.cdy:40-41` (copied to `bin/py/translator.cdy`):**
```candy
(deft HostFn)
(sig host-fn (Fn ((Fn (a) b)) HostFn))
```

**Runtime:**
- `src/cdy_rt/spelling.py:224-225`:
  - `"translator.HostFn": type_("_cdy_Callable[..., object]")`
  - `"translator.host-fn": primitive("host_fn")`
- `src/cdy_rt/primitives.py:889`: `def host_fn(fn: Callable[..., object]) -> Callable[..., object]`, which returns `fn`.

**Calls:**
- **In the translator: none.** 5b adds the one call: `src/cdy/include.cdy:39`, `(defn library-dir (_) (module-dir sym-name))`, becomes `(module-dir (host-fn sym-name))`. `bin/py/cdy_translator.py` has no `host_fn` either.
- **Spec only:** five error examples in `spec/20-types.md:258-264` call `(host-fn not)` or name `HostFn`.

**The one place that will take a `HostFn`:** `src/cdy/translator.cdy`'s `(sig module-dir (Fn (Any) String))`, which becomes `(Fn (HostFn) String)` in 5b. On Python it's `primitives.module_dir(fn: Callable[..., object])`.

**Code that handles host types in general (none of it calls `host-fn`):**
- `core.cdy`:
  - `declaring-module`, around line 1232, finds a host type's module from its key.
  - `read-sigs` reads a bodiless `deft` in any declaration module.
  - `own-types`, around line 1386, names the module's own types in its `sig`s.
  - `is-host-type` tells a host type.
  - `check-type` names the module to import for one.
- `check.cdy`: `has-host` makes `=` on one an error.
- `emit.cdy`: `is-host-key`, around line 626, is used by `emit-type` (the spelling) and `show-type` (the error).

**Docs:** `doc/hl_rqmt/interfaces.md:130-132` (the design) and `:277-285` (5a's notes), `spec/60-library.md:53-55`, and B274's note.

So after 5b, `host-fn` will have exactly one call in the translator, `include.cdy`'s `library-dir`. Its only other uses will be the spec's error examples.

## Owner

> Gawc

## Claude Code

*ran: Commit 5a, stage it old-both, check and tag boot/131*

5a is committed as `ad295f9` and tagged `boot/131`. Its bootstrap step passed with the new `old-both` staging. Now 5b:

*ran: Type module-dir with HostFn and call host-fn*

*ran: Read the checking.any reference to B49*

*ran: Close B49 and B274 for review, build T1*

*ran: Rebuild bin, run all tests, time it*

*ran: See the failure*

*ran: Find the list of staging kinds the test checks*

A test lists the staging kinds and misses the new `old-both`. It only fails now because the `STAGING` entry is new. Fixing it and rerunning the bootstrap tests:

*ran: Add old-both to the test's kinds, rerun*

5b is ready: `module-dir` now takes a `HostFn` instead of `Any`. The full suite passed except one bootstrap test, which I fixed; that test and the link and backlog tests pass on a rerun. Speed is unchanged (1.84 s). Nothing is committed.

**What changed:**
- **`translator.cdy`:** `(sig module-dir (Fn (HostFn) String))`.
- **`include.cdy`:** `library-dir` is `(module-dir (host-fn sym-name))`, the translator's one call of `host-fn`. On Python it's `module_dir(host_fn(form__sym_name))`.
- **Spec:**
  - `types.host` now says `module-dir` takes a `HostFn`.
  - `checking.any` and the library's intro now say no built-in is typed `Any`.
- **Backlog:**
  - B49 (host objects have no Candy type) is set to `review`, `fixed: interfaces`.
  - B274 (opaque host types) is set to `review`.
  - The HLD's step 5 is marked "As built".
- **A test fix from 5a:** `test_staging_names_steps` lists the staging kinds and didn't know `old-both`. It only failed now, once 5a's `STAGING` entry existed. I added the kind; that line goes in with this commit, along with 5a's `STAGING` line.

**Bootstrap:** the test gives no warning, so 5b needs no staging, as planned.

Say "gawc" to commit 5b. It gets `boot/132`. Then step 6 is last: docs (B275, CLAUDE.md and "Looking back").

## Owner

> Gawc

## Claude Code

*ran: Commit 5b, check and tag boot/132*

5b is committed as `8875ed5` and tagged `boot/132`. The bootstrap check passed with no staging, and the working tree is clean. Nothing is pushed.

Step 5 is done, and no built-in is typed `Any` any more. B49 (host objects have no Candy type), B273 (the built-in constraints) and B274 (opaque host types) are in `review`, alongside B270–B272 and B216 (a number type variable has no zero).

Last is step 6, the docs (B275):
- **CLAUDE.md:** interfaces, `elaborate`, host types and `zero`/`one` in "How the translator works", and the branch in the history paragraph.
- **The epic:** the twelfth branch marked done in `python_complete.md`.
- **"Looking back":** a section in the HLD.

Say "go" for step 6. After it, the branch is ready for your review ticks, then `pytest -m bootstrap` and the merge.

## Owner

> Go

## Claude Code

Step 6. Seeing how an earlier branch wrote its "Looking back" and how the epic marks a branch done:

*ran: Read a Looking back section and the epic's branch list*

*ran: Read B275 and the HLD's outline and step 1-4 notes*

*ran: Read the HLD's status, the epic's items 11-12 and patterns' status*

The HLD's status line, the epic's item 12 and CLAUDE.md need updating. First, checking whether the "not yet" limits found along the way have backlog items:

*ran: Look for items on the branch's for-now limits*

*ran: Read B268's layout and the unlinked for-nows*

*ran: File B276 and B277 and link the for-nows to them*

Now the HLD's status and "Looking back", the epic's item 12, and CLAUDE.md. A few facts for them first:

*ran: List the branch's commits and sizes*

*ran: Write Looking back, mark the HLD and the epic's item done*

*ran: Read the epic's item table rows for this branch*

*ran: Mark the epic's table rows done*

Now CLAUDE.md. Pulling the exact passages to change:

*ran: Locate each CLAUDE.md passage to change*

*ran: Update CLAUDE.md for the branch*

CLAUDE.md is updated. Setting B275 to review and checking the links:

*ran: B275 to review, check links and line lengths*

Two long lines are mine, so I'll rewrap them:

*ran: Rewrap the two lines, rerun the spec file and links*

Step 6, the docs, is ready; it changes no code. The spec file and the link and backlog tests pass. Nothing is committed.

**What changed:**
- **CLAUDE.md:**
  - `elaborate.cdy` is in the list of the translator's files.
  - A paragraph for `interfaces`, the epic's twelfth branch, is added to the history.
  - A new "Interfaces" bullet in "How the translator works" covers the declarations, the checker and `elaborate`.
  - The built-ins bullet shows `(sig - (Fn (a a (Rest a)) a) (where (Number a)))` and counts eight `translator` built-ins, `host-fn` and `HostFn` included.
  - The type-checking bullet describes constraints through `where`.
- **The HLD (`interfaces.md`):** its status is now *done* (2026-12-03), with a "Looking back" section of seven lessons, including:
  - the pass after the checker kept the back ends unchanged;
  - an instance is a definition in its place;
  - the built-in constraints moved in two steps, syntax first;
  - the 10% cost a whole-program pass had until `needs-elab`;
  - a built-in the translator uses takes two bootstrap steps.
- **The epic (`python_complete.md`):** item 12 is marked *Done*, and its table's rows for B34, B49 and B216 are updated.
- **New backlog items:** the spec and the HLD had *for now*s with no item, so I filed two features (low priority) and linked them:
  - B276: an instance can't constrain its type's arguments, like `(instance (Show (List a)) (where (Show a)))`.
  - B277: a built-in interface can't have a program's instance or be required.
- **B275** (the docs step) is set to `review`.

Say "gawc" to commit step 6. It doesn't change `bin`, so it gets no boot tag. That finishes the branch's steps.

Then the branch needs your review ticks for B270–B275, B216 and B49. After that, `pytest -m bootstrap`, the merge into master, and the `interfaces` tag, each when you say. Master's two earlier commits and the branch are still unpushed.

## Owner

> Is there a way you can step thru the whole `HostFn` pipeline... An instance of it

## Claude Code

I'll trace one real program through each stage. To show actual values rather than describe them, I'll call the translator's own functions on it from Python:

*ran: Find the pipeline's entry functions*

*ran: Read translate-ready, the stage sequence*

The translator is Candy compiled to Python, so I can load T1 and call each stage directly. A probe script on a small program that uses `HostFn`:

*ran: Find the stage functions, write a demo program*

*ran: Run the demo through T1 stage by stage*

*ran: Fix the probe's stage 2 and rerun*

*ran: Print the def form and the remaining stages*

Every stage printed. Last, running the result, and trying the interpreter, which has no `translator` built-ins:

*ran: Run the demo on Python, mypy it, and try the interpreter*

*ran: Check the old bin on translator built-ins, and the backlog*

*ran: Read B217*

*ran: Get line numbers for each stage's code*

Here is one `HostFn` value traced through every stage, from my own demo program to Python. Every value below was printed by the translator's own functions (T1, loaded from Python and called stage by stage), not described from the code.

**The program (`tmp/c7/host/demo.cdy`):**
```candy
(import translator)
(import string ())

(sig shout (Fn (String) String))
(defn shout (s) (++ s "!"))

(sig here HostFn)
(def here (host-fn shout))

(put (> (string.len (module-dir here)) 0))
```

**0. The declaration** (`src/cdy/translator.cdy:40`, and `src/cdy_rt/spelling.py:224` for the spelling):
```candy
(deft HostFn)
(sig host-fn (Fn ((Fn (a) b)) HostFn))
(sig module-dir (Fn (HostFn) String))
```
`spelling.py` has `"translator.HostFn": type_("_cdy_Callable[..., object]")` and `"translator.host-fn": primitive("host_fn")`.

**1. The built-ins are read** (`library-builtins`, `expand.cdy:396`, then `read-sigs`, `core.cdy:1340`). It runs once per translation, before any program is read:
```
'translator.HostFn':     BType(arity=0)
'translator.host-fn':    Typed(TFn((TFn((TVar a),) -> TVar b),) -> TCon('translator','HostFn')), module='translator')
'translator.module-dir': Typed(TFn((TCon('translator','HostFn'),) -> TCon('system','String')), module='translator')
```
- **`read-type`** (`core.cdy:1408`) keys the type by its module, `translator.HostFn`, and checks that `spelling.py` spells it as a type.
- **`own-types`** (`core.cdy:1389`) handles the `sig`s, which `analyse-type` reads as `TCon('system','HostFn')`. It renames that to `TCon('translator','HostFn')`, the name an importer will use.

**2. The program is read; `(import translator)` brings in the names** (`declared-names`, `core.cdy:1502`):
```
'HostFn':     Declared(module='translator', name='HostFn')
'host-fn':    Declared(module='translator', name='host-fn')
'module-dir': Declared(module='translator', name='module-dir')
```
A file without the import has none of these entries. That's how `(sig h HostFn)` there gets `HostFn is declared by translator, which this file doesn't import` (`declaring-module`, `core.cdy:1234`).

**3. Analysis into Core:**
- **The `sig`'s type:** `HostFn` in `(sig here HostFn)` is checked by `check-type` (`core.cdy:2123`): its `Declared` entry is a `BType` with arity 0. `rename-type` (`core.cdy:1803`) makes it `TCon('translator','HostFn')`.
- **The call:** `host-fn` in the `def` resolves to a primitive (`resolve`, `core.cdy:398`).
- **Result:**
  ```
  TDef(module='', name='here',
       init=Call(Prim('translator.host-fn', t=Any), (Global('', 'shout', t=Any),), t=Any),
       t=TCon('translator','HostFn'))
  ```
  Every expression's type is still `Any`; the checker fills them in.

**4. Type check** (`check.cdy`): the checker unifies `host-fn`'s type with its argument. `(Fn (a) b)` meets `shout`'s `(Fn (String) String)`, so `a` and `b` are `String`:
```
Prim('translator.host-fn', t=TFn((TFn((String,) -> String),) -> TCon('translator','HostFn')))
Global('', 'shout',        t=TFn((String,) -> String))
Call(...,                  t=TCon('translator','HostFn'))
```
The call's type matches the `def`'s `HostFn`, and `module-dir here` checks the same way.

If the program compared two (`(= h h)`), `check-compared` (`check.cdy:842`) would call `has-host` (`check.cdy:857`). That walks the type and its arguments, so `(List HostFn)` is caught too, and gives `=: a host's value can't be compared`. A `HostFn` is opaque only because nothing in Candy can take one apart: it has no constructor, no fields and no `=`.

**5. `elaborate`:** nothing changes. The probe printed `tops before / after: 14 14; all the same objects: True`. `needs-elab` (`elaborate.cdy:287`) finds no interface or number dictionary to pass, so each definition is returned as it is.

**6. Emit** (`emit-type`, `emit.cdy:603`):
- **The annotation:** `is-host-key` (`emit.cdy:628`) sees a type whose module isn't `system` or `""` and whose key `spelling.py` spells as a type. So `emit-type` writes `spelling.py`'s text for `translator.HostFn`.
- **The calls:** `host-fn` and `module-dir` are written as their primitives.
- **Result:**
  ```python
  def shout(s: str) -> str:
  here: _cdy_Callable[..., object] = cdy_rt.primitives.host_fn(shout)
  print(cdy_rt.primitives.show((len(cdy_rt.primitives.module_dir(here)) > 0), 'Bool'))
  ```
  If the program showed `here`, `show-type` (`emit.cdy:406`) would stop there with `show: a host's value can't be shown, got HostFn`.

**7. The runtime** (`primitives.py:889`, `:895`):
- `host_fn(fn)` returns `fn` unchanged. It's a no-op that only changes the static type.
- `module_dir(fn)` reads `fn.__globals__["__file__"]` and gives its directory.

**Result:** the demo printed `true`, and `mypy --strict demo.py` passed.

**In the translator itself,** the same path gives `include__library_dir`: `module_dir(host_fn(form__sym_name))`. The function is only a handle; `module_dir` uses it to find where the translator's code lives, and so its library.

**One gap, older than this branch:** on the interpreter, a program that calls any `translator` built-in stops with `internal error: interp: no built-in translator.host-fn`. The pre-branch `bin` does the same for `fresh-name`. The interpreter leaves out `translator`'s built-ins on purpose, but a program shouldn't be able to reach an internal error. The fix is an error at the front end for those built-ins on the interpreter. B217 (parts of the translator on the interpreter) is about something else, so nothing tracks this. I can file it as a defect when you say.

The probe is `tmp/c7/host/probe.py`. Running `python tmp/c7/host/probe.py` from the repo root prints all of the above, and you can edit `demo.cdy` to trace something else.

Step 6 (docs) is still waiting for "gawc".

## Owner

> Can we just summarize it's motivation

## Claude Code

`HostFn` exists to take `Any` off the last built-in that had it.

**The problem:** the translator has to find its own directory, because its library files (`system.cdy`, the prelude and the rest) sit next to it. The runtime does that by asking Python which file defines one of the translator's functions (`module_dir(sym_name)`). So `module-dir` takes a function, but only as a handle for the host to look into; Candy never calls it. Candy had no type for "a value only the host understands", so `module-dir` was typed `(Fn (Any) String)`. `Any` turns checking off, so anything could be passed and nothing was caught. That was B49 (host objects have no Candy type), open since `system-prelude`, and the epic wanted every built-in typed before a second target.

**The fix:** an opaque type, declared in a declaration module with no body, `(deft HostFn)`:
- **It's checked:** passing an `Int` or a plain function where a `HostFn` is expected is a type error. You get one only from `host-fn`.
- **It's not data:** `=` and `show` on one are errors, because Candy can't know what's inside. That's also what keeps it opaque, since nothing can take one apart.
- **It's typed on Python too:** `spelling.py` spells it `Callable[..., object]`, so mypy checks it rather than seeing `Any`.
- **It's scoped:** only files that import its module see it.

**Why a mechanism, not a one-off:** earlier, the regular expressions were dropped (B32) partly because their match objects could only be typed `Any`. Any future host value, such as a file handle, a regex or another target's objects, can now be a bodiless `deft` in its declaration module instead of `Any`.

## Owner

> I'm thinking we can reword it better

## Claude Code

The obvious place is `types.host` in `spec/20-types.md`, the text a reader meets. Here it is now:

> A declaration module may declare a type with no definition, `(deft HostFn)` (since `interfaces`; before, a host's value was typed `Any`, [[B49]]): a host type, whose values only the host makes and takes, with no constructor and no fields. A file that imports the module sees it, as it does the module's built-ins ([[programs.import]]). It isn't data: `=` on one is an error, and so is showing one, in a list too. `translator`'s `HostFn`, a function as the host's (`host-fn`), is the one so far: `module-dir` takes it.

It says what a host type is, not why it exists, and "a function as the host's" is hard to read. Here's a version that leads with the reason:

> Some values belong to the host: Candy passes them along but never looks inside. A declaration module declares the type of such a value with no definition, `(deft HostFn)`: a host type (since `interfaces`; before, such a value was typed `Any`, which checks nothing, [[B49]]). It has no constructor and no fields, so only the module's built-ins make one or take one, and a file sees it only if it imports the module ([[programs.import]]). Since Candy can't see what's inside, a host value isn't data: comparing one with `=` is an error, and so is showing one, in a list too.
>
> `translator`'s `HostFn` is the one so far. The translator finds its own directory, where its library is, by asking the host where one of its functions is defined: `(module-dir (host-fn sym-name))`. `host-fn` makes a function into a `HostFn`, a handle for the host to look at, not a function to call.

The matching code comment in `translator.cdy` would become:
```candy
;; A function as a handle for the host to look at, not to call (types.host): the
;; translator finds its library's directory by where one of its functions is defined.
(deft HostFn)
```

Tell me if this is what you meant, or which text you had in mind (the HLD or CLAUDE.md, say), and how you'd change the tone. I'll put the agreed wording into step 6's commit.

## Owner

> That works

## Claude Code

*ran: Put in the agreed wording, rebuild bin, run the tests*

I put the new wording in `types.host` (`spec/20-types.md`) and the new comment above `(deft HostFn)` in `translator.cdy`. The spec file's 57 examples, the link tests and the self-hosting tests all pass. Nothing is committed.

The comment is in a library file, and `bin/py` keeps a copy of the library, so `bin/py/translator.cdy` changes with it. The translator itself (`cdy_translator.py`) doesn't change. Under the rule that a commit touching `bin/` gets the next boot tag, step 6 now gets `boot/133`. It should need no staging, and I'll check that after the commit.

Say "gawc" to commit step 6: the docs, B276 and B277, and this wording.

## Owner

> Gawc

## Claude Code

*ran: Commit step 6, check and tag boot/133*

Step 6 is committed as `7f2719a` and tagged `boot/133`. The bootstrap check passed with no staging, and the working tree is clean. Nothing is pushed.

All six steps of `interfaces` are done. What's left before the merge:

1. **Your review ticks:** B270–B275 (the six steps), B216 (a number type variable has no zero) and B49 (host objects have no Candy type). Say "tick" with the ids, or "tick all". B276 and B277 are new open features, not for this branch.
2. **`pytest -m bootstrap`:** the whole chain, about 30–40 minutes, which I run before the merge.
3. **The merge into master and the annotated tag `interfaces`:** a commit, so it needs your "gawc".
4. **Push, when you say:** master's two earlier commits, the branch, and the new tags (`boot/124`–`boot/133`, then `interfaces`).

One possible defect is still unfiled: a program calling a `translator` built-in on the interpreter reaches an internal error. Say if you want it filed.

## Owner

> File it, tick all

## Claude Code

Login expired · Please run /login

Filing the defect first. A defect's `candy run` block is run as a strict expected failure, so I'll check whether a block runs on both implementations before giving this one one:

*ran: See how defect repros run, and whether one may have none*

A repro block runs on both implementations under one strict mark, and this one passes on Python, so it would break the test. Defects without a block exist, so I'll put the repro in a `text` block:

*ran: File B278 and tick the eight items done*

B270–B272 write their `fixed:` field with a date, but the ones I filled in don't. Making them match, from each item's last commit date:

*ran: Get the fixing commits' dates*

*ran: Date the fixed fields, regenerate the index*

Ticks and B278 are written. Meanwhile I'm starting `pytest -m bootstrap` in the background; it checks only the committed steps, so these backlog edits don't affect it.

*ran: Run the whole bootstrap chain*

B278 is filed and all eight items are ticked. Nothing is committed yet.

- **B278 (a translator built-in on the interpreter is an internal error):** a low-priority defect. Its repro is a `text` block rather than a `candy run` block, because a run block executes on both implementations under one strict mark, and Python passes it.
- **Ticked:** B49 (host objects have no Candy type), B216 (a number type variable has no zero) and B270–B275 (the six steps) are now `done`, each with "2026-12-04, the owner: ticked in review."
- **Dates:** I added the date to the five `fixed:` fields I'd written without one, so they match B270–B272's style.
- **Checks:** the backlog and link tests pass.

`pytest -m bootstrap` is running in the background. It took 30–40 minutes on earlier branches.

Say "gawc" to commit the ticks and B278. Once the bootstrap run passes, the merge into master and the annotated `interfaces` tag need another "gawc".

## Owner

> <task-notification>
> <task-id>bwojp6pal</task-id>
> <tool-use-id>toolu_015pmXLZuQosqYvksJaMVaK3</tool-use-id>
> <output-file>/tmp/claude-1000/-home-skerrj-dev-exp-candy/6c70cbd1-66b3-43e2-8d60-e7953bc0be8c/tasks/bwojp6pal.output</output-file>
> <status>completed</status>
> <summary>Background command "Run the whole bootstrap chain" completed (exit code 0)</summary>
> </task-notification>

## Claude Code

*ran: Read the bootstrap result*

`pytest -m bootstrap` passed: the whole chain, through `boot/133`, in 11 minutes. That includes the new `old-both` staging at `boot/131`.

The ticks and B278 are still uncommitted. When you say "gawc", I'll commit them, then merge `interfaces` into master and add the annotated `interfaces` tag. Or say "gawc" for the commit alone if you'd rather do the merge separately. Nothing is pushed.
