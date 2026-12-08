*Archived 2026-12-07, from the Claude Code session that built branch `kernel-tree`
(2026-12-07; HLD `doc/hl_rqmt/kernel_tree.md`, tag `kernel-tree`), by
`script/chat_archive.py`, before the merge.* The owner's messages and Claude's replies,
verbatim; each tool call is a one-line marker, and thinking and tool output are left
out. The session had built and merged `translator-depth` first
(`chat_translator-depth.md`, which ends at its tick); this starts at that merge, on
`master`, where the BYOT epic was drafted, its questions answered and accepted, the
process rules for a long session written (the owner's words, nothing decided only in
chat), and the branch's HLD drafted and accepted; then the branch from its creation to
the tick of its tasks. The session's context was summarized on the way (the harness's,
not shown). The two parts, one branch's each, were written by the script one at a time
and joined.

What came of it: the epic `doc/hl_rqmt/byot.md` (*Build Your Own Translator*, from
[[B269]] and [[B292]]), its five branches and exit test, `format` kept frozen
([[B295]]); `doc/process.md`'s rules for the owner's words and a session per branch; and
the kernel's tree: `seq.cdy`'s `Seq` ([[B296]]), `node.cdy`'s `Node` with its comments,
the reader making nodes ([[B297]]), and the front end on them, a macro still on `Form`s
across `expand-call` ([[B298]]); on the way, a declaration module's generic type
exported, and [[B301]] (a pattern's lower-case name a binding), fixed as its own
bootstrap step; and the rule for where `Seq` stops, the rest left to branch 2.

# kernel-tree

*On `master`, from `translator-depth`'s merge: the BYOT epic, the process rules, the HLD.*

## Claude Code

The bootstrap chain passed (11 minutes). Merging and tagging, as your "gawc" covered:

*ran: Merge into master and tag translator-depth*

`translator-depth` is merged into master as `be6b252` and tagged `translator-depth`. The bootstrap chain passed first, in 11 minutes.

- **The merge:** a `--no-ff` merge commit, "Merge translator-depth: the translator on a deep stack, trigonometry at infinity". Before it, the branch got the review commit `cbf567b`: your ticks, the chat archive, and B292.
- **The tag:** annotated; `git cat-file` reports `tag`.
- **Where things are:** on `master`, with a clean working tree.

Nothing is pushed. On "push" I'll push all of it:
- `master`, which includes the HLD draft commit;
- the `translator-depth` branch;
- the tags `translator-depth`, `boot/141` and `boot/142`.

The next item on the agreed plan is the BYOT HLD (B269, the turnkey idea). B292, the translator's own data structures, would be part of it.

## Owner

> Push

## Claude Code

*ran: Push master, the branch, and its tags*

Everything from `translator-depth` is pushed to `skerrj/Candy`:
- **`master`:** now at `be6b252` (was `11d3f31`), including the HLD draft commit.
- **The `translator-depth` branch:** new on the remote.
- **Tags:** `translator-depth`, `boot/141` and `boot/142`, all annotated, which I checked before the push.

Next on the plan is the BYOT HLD, built from B269 (a kernel and syntax extensions: turnkey translators) and B292 (the translator's own data structures, tuned apart from the library). Say "go" and I'll draft it on master.

## Owner

> Does BYOT need an epic?

## Claude Code

Yes. I'd make it an epic, and draft its HLD to answer the open questions before fixing the branches.

**Why it's an epic and not one branch:**
- **It changes everything underneath the translator.** BYOT replaces `Form` with the kernel's own tree, replaces `defmacro` with syntax extensions, and splits the translator into a kernel plus extension sets. Every pass, every macro file and the bootstrap chain feel it.
- **It has several separable parts, each a branch-sized change:**
  1. **The kernel's tree:** its own node type and operations, and today's `Form` programs moved onto it.
  2. **The syntax language and rule-based extensions:** `cond`, `put`, `deftest` and `check` rewritten as rules.
  3. **Procedural extensions:** `format` moved out of the translator, then `defmacro` retired, or kept for a while beside them.
  4. **The translator's own data structures** (B292), with B69 fixed for the translator: persistent or hidden-mutable tables, and the checker's state.
  5. **The turnkey build:** a translator as the kernel plus a chosen extension set, the way Racket's `#lang` picks a language.
  6. **The library freed:** the `Collection` interface (B34), once the translator no longer depends on the library's `List` and `Map`.
- **Six questions are still open** (five in B269, plus how the kernel boots itself), and B292 adds five more. The answers decide which of those branches exist and in what order. For example, if the syntax language is rules plus an escape hatch, branches 2 and 3 might merge.

**What I'd put in the epic HLD:**
- **Step 1 is answering the questions,** perhaps with a small spike: one extension such as `cond`, written in a draft syntax language, to try the design before committing to branches.
- **An exit test,** for example:
  - a translator built as the kernel plus a chosen set of extensions passes the whole spec;
  - the kernel's code uses none of the library's `List` or `Map`;
  - a 5000-clause `cond` translates in about a second, with memory growing in proportion to its size.
- **Its place before Rust,** since it decides what a Rust host carries. Under BYOT, a host would supply only the kernel and its data structures, not today's macros running on the interpreter. That shrinks `doc/porting.md`'s host section.

**The case against an epic:** if the answers come out minimal, BYOT might fit in two or three branches. Even so, an epic HLD is cheap, and it's the right place to triage B269, B292, B69, B34 and the macro items, B256 and B257.

Say "go" and I'll draft `doc/hl_rqmt/byot.md` as an epic HLD on master, starting with the questions.

## Owner

> There's probably other stuff like  "runtime" specs and extension... But probably can leave out of this .... Anything else that you think might fit here

## Claude Code

*ran: List open items that might belong in BYOT*

Agreed, runtime specs and runtime extensions belong to a different axis, what a target supplies, so they're better left out. From the open backlog, this is what I think fits.

**At its core (the epic is mostly these):**
- B269 (a kernel and syntax extensions: turnkey translators) and B292 (the translator's own data structures).
- B268 (define a translator: the macros it writes itself): `format` as the first extension that computes.
- B257 (macros: one model of the two times, and the code shaped by it): the kernel's syntax language at translation time, the library's language at run time.
- B256 (nothing says whether a file is a macro file or a module): solved once an extension file is its own kind of file.
- B69 (building a list is quadratic), for the translator's side.

**Natural riders, small once the kernel exists:**
- **The `'` shorthand:** CLAUDE.md reserves it "as a Clojure-style reader macro". Reader-level extensions (a reader rule, not a form rule) are the same idea one layer down.
- **B170 (brackets for a list literal):** another reader extension, a test that the reader layer is extensible too.
- **B100 (`and` and `or` as macros):** two more extensions, shrinking the special forms.
- **B232 (a `quasi` template's special forms checked against their shapes):** the shapes in `special.cdy` become the kernel's type for syntax.
- **B156 (an error in a macro's expansion names the expansion's forms):** positions through extensions, part of the syntax language's design.
- **B104 (`up`, `down`, `down*` and `meta-template`):** keep or drop, depending on whether quoting survives in the syntax language.
- **B215 (`deftest` doesn't register its tests):** falls out if extensions can emit registrations.
- **B217 (parts of the translator on the interpreter):** answered by Question 3, what runs an extension.
- **B287 (the bootstrap chain is one target's)** and B269's Question 6 (how the kernel boots itself): the bootstrap story changes with a kernel.
- **B58 (the reader builds strings and lists one item at a time):** the reader becomes the kernel's, built on B292's structures.

**Things I'd leave out:**
- **The P group** (B55, B57, B76, B113) and the mypy defects (B184, B185): the Python target's, not the translator's architecture.
- **B133 (a `fn` bound by `let` isn't generic):** type-system work, independent of the kernel.
- **B276 and B277 (interface features):** they belong with the library's redesign (B34), which BYOT only unblocks.
- **B187 (`alias`), B195 (field syntax with `.`), B136 (a `match` pattern names every field):** language design. They could later become extensions, but none needs BYOT.
- **B13 (a `cond` of about 200 clauses used as a value doesn't compile):** Python's own nesting limit, a backend fix.
- **B34 (`Collection`):** the epic's payoff, but it's library work. I'd list it as "unblocked by", with its own branch or epic after.

One judgment call: the reader extensions (`'`, brackets). Including them makes the kernel's extensibility complete, reader plus forms, but adds a layer. I'd include them as one late, optional branch, so the epic can close without them.

Say "go" and I'll draft `doc/hl_rqmt/byot.md` with this triage, the questions first.

## Owner

> Let's stick with what you have in "at it's core"... I was thinking about stuff outside of candy's lifecycle

## Claude Code

Things outside the translator's own pipeline (read, expand, analyse, check, emit) that BYOT touches, or makes possible:

**Tools that would read the kernel's tree:**
- **The editor grammar:** `editors/vscode-candy` hard-codes the special forms, and `test_editor_grammar.py` checks it lists every one. Once forms come from a translator's chosen extensions, highlighting has to come from the translator, either a grammar generated per translator or a language server.
- **A language server:** completion, go-to-definition and errors as you type. A kernel with a stable tree and positions is what makes one possible.
- **A formatter:** printing the kernel's tree back as source needs comments kept, which the reader drops today.
- **A REPL:** the interpreter is already there; a kernel plus an extension set is what a REPL would load.

**Distributing a translator, once BYOT makes it a product:**
- **Packaging:** a translator is "its directory" today (`bin/py/` with the library beside it). A BYOT translator built from the kernel plus extensions needs a defined form, so someone else can build or use one.
- **Versioning:** we decided "no versions until something outside depends on Candy". A published kernel and extension sets would be the first such dependency, so this is where version numbers start to mean something, as compatibility between a kernel and its extensions.
- **The spec per translator:** which spec files a given translator passes. The spec is one language today; under BYOT it splits into the kernel's spec plus each extension's.

**Documentation:** generated from the extensions themselves, each extension's shape and examples. The spec's `library.builtins` index is a precedent.

My suggestion: keep all of these out of the epic's scope, but name them in the HLD under "After the epic" with one line each. Two of them affect the design now, so I'd keep them as constraints:
- **Keep comments and positions in the kernel's tree.** Otherwise a formatter or language server later means changing the tree again.
- **Make an extension set something a tool can list.** Then the editor grammar, docs and spec splitting can be generated, not hand-kept.

Are these the kind of thing you meant, or were you thinking of something else, such as the bootstrap or the repo's process?

## Owner

> No, all good ideas so let s note them... Go for the draft BYOT epic

## Claude Code

Reading the items the epic covers, and the last epic's layout, before drafting:

*ran: Read B257, B268, B256 and the last epic's headings*

A few numbers for "Where things stand":

*ran: Count the translator's lines, Form's definition, macros, list and map calls*

*wrote: `doc/hl_rqmt/byot.md`*

*ran: Check line lengths and links; note the epic in B269 and B292*

I've drafted the BYOT epic at `doc/hl_rqmt/byot.md`, on master and not committed. Its link and backlog tests pass, and B269 and B292 each have a note pointing to it.

**The idea it sets out:** a translator is a kernel plus a chosen set of syntax extensions.
- **The kernel:** the reader, a tree of its own, the special forms, the syntax language, and its own data structures.
- **The extensions:** every other form.
- **The library:** belongs to the programs, and the translator doesn't depend on it.

**Where things stand:**
- **The tree is the library's:** `Form` is built on `List`, and the passes make about 1,200 list calls and 360 map calls. That's why the `Collection` interface (B34) can't happen without touching every pass.
- **The translator's costs are the library's:** 7.9 GB for a 5000-clause `cond`.
- **There are three kinds of syntax, each handled its own way:** special forms, `format` written into the translator, and `defmacro`s.
- **Macro code loads three ways.**

**The exit test:**
1. The spec passes on a translator built as the kernel plus the standard extensions, on both implementations.
2. The kernel and the extensions use none of the library's `List` or `Map`.
3. A 5000-clause `cond` translates in about a second, in memory linear in its size.
4. An extension set is something a tool can list.

**Five branches, tentative until the questions are answered:**
1. The kernel's tree.
2. The translator's data structures (B292, and B69 for the translator).
3. The syntax language and rule-based extensions: `cond`, `put`, `deftest` and `check`, plus B256 and B257.
4. Extensions that compute: `format` (B268), and `defmacro` retired or kept.
5. A translator built from its definition; the exit test.

Branches 3 and 4 may merge, depending on Question 1.

**The triage table** holds only the core items, as you said: B269, B292, B69, B257, B256 and B268. B34 and the new-syntax items are listed under "Not goals".

**"After the epic"** notes your tool ideas, one line each: the editor grammar or a language server, a formatter, a REPL, packaging, versions, the spec per translator, generated docs, and runtime specs and extensions. Two of them are design constraints on the kernel now: keep comments and positions in its tree, and make an extension set listable.

**Questions** (my proposal first where I have one):
1. **What the syntax language is:** rules only, rules with a procedural escape, or one small kernel language for both.
2. **What runs an extension:** the interpreter, or compiled into the translator.
3. **Who extends:** only a translator's definition, or programs too. This decides whether `defmacro` stays.
4. **The kernel's tree:** its children's type.
5. **The translator's structures:** persistent, or mutable behind the language; and whether B69 is fixed for the library too.
6. **How the kernel boots itself.**
7. **The order against Rust:** this epic first, or the two side by side.

Step 1 of the epic is answering these, perhaps with a spike: `cond` written in a draft syntax language.

The questions are big, so I haven't proposed answers to 1 to 6; I'd rather we go through them together. Say "gawc" to commit the draft as it is, or start with whichever question you like.

## Owner

> Forgot to ask if we should move the `python-complete` tag to `translator-depth`

## Claude Code

I'd leave it where it is, on the `porting-surface` merge.

- **It marks the epic's end, and that's where the epic ended.** `python_complete.md` says it's done with tag `porting-surface`, and its exit test was checked there. `translator-depth` came after, as a cleanup outside the epic's scope; its HLD says "After tag `porting-surface` (and `python-complete`, the epic done)". Moving the tag would make those records wrong.
- **The two defects don't change the verdict.** B286 (`math.sin` of infinity was a Python error) and B288 (a long `cond` overflowed the stack) were found during the epic, but the exit test asked for no open item in the S, T and M groups. Neither was in those groups, and the epic HLD notes them as found, not as blockers.
- **The tag is already pushed.** Moving it would mean a force-push of the tag, which by your rules only you do, and anyone who fetched it would keep the old one. It's the kind of rewrite we avoid unless there's a real error to fix.

If you want a marker for "Python complete, with the known defects fixed", the clean way is a new tag, not a moved one. I don't think it's needed: `translator-depth` already marks that point.

## Owner

> Should we add the "levels of naming" to this epic

## Claude Code

*ran: Search for "levels of naming"*

*ran: Read macros_2's "two levels" and B253*

*ran: Read B253's notes and the spec README section*

Yes, I'd add it. It's at the heart of what BYOT builds.

B253 (one word at several levels) was done in `macros-2`. `spec/README.md`'s "Terms and types" now says a word is a term or a type, and `List`, `Tup` and `Rest` mean the same arrangement for a program's values and for forms. BYOT makes the forms' level a first-class part of the language:
- **The shapes become the syntax language's types.** `special.cdy`'s `(List (Tup Pattern Expr))` is already "a type whose values are forms". In BYOT, every extension declares one, so the two levels stop being something to explain and become the design.
- **The kernel's tree is the forms' level made its own.** Today a form is a value of the library's `Form`, built on the library's `List`. That's the collision the kernel removes, so Question 4 (the kernel's tree) is partly a naming question.
- **B253 left one question undecided:** `Expr` and `Form` as shape categories share their names with the translator's own types (Core's `Expr`, `form.cdy`'s `Form`). A kernel with its own tree has to settle that, by renaming one side or by making the categories the kernel's types.

How I'd add it:
- **The triage:** B253, marked done, with its remaining naming question under branches 1 and 3.
- **A constraint, beside the two from the tools:** one word means one arrangement at both levels. The syntax language uses `List`, `Tup` and `Rest` as the shapes do, so an extension's declared shape reads like a type.
- **Question 4:** names the `Expr`/`Form` collision.

The undecided naming question is inside a closed item, so I'd also file it as its own small idea, B293 (the shapes' categories share names with the translator's types). That way the triage points at something open.

Want me to make those edits to the draft? They'd go in the same "gawc" as the draft.

## Owner

> Yes

## Claude Code

*ran: Read the spec's "Terms and types" section*

*ran: File B293; add the levels to the BYOT draft*

The levels of naming are now in the BYOT draft, and I've filed B293. Nothing is committed yet.

**B293 (the shapes' categories share names with the translator's types)**, a low-priority idea:
- A shape's `Expr` means "a form written where an expression goes". Core's `Expr` is the translator's own type.
- A shape's `Form` and `form.cdy`'s `Form` collide the same way.
- It'll be settled in BYOT: either the categories become the kernel's kinds of node, or one side is renamed, for example Core's `Expr` as `Core`.
- B253 (one word at several levels) now has a note pointing to it.

**In `doc/hl_rqmt/byot.md`:**
- **"Where things stand":** a bullet on the two levels, the spec's "Terms and types", and the collision.
- **A new section, "One word, one arrangement, at both levels":**
  - the syntax language's types are the shapes, in the same words a program's types use (`List`, `Tup`, `Rest`, `Opt`), so an extension's declared shape reads like a type;
  - the kernel's tree is the forms' level made its own.
- **Branch 1, the kernel's tree:** now includes naming its kinds.
- **Question 4:** now asks about the kinds' names, the `Expr` and `Form` collision.
- **The triage:** B253 (done) and B293, under branches 1 and 3.

The link and backlog tests pass. One line over 90 characters showed up, in B253's old note, and it was already there.

Say "gawc" to commit the draft on master with these, or pick a question to start on.

## Owner

> Let's go thru the questions

## Claude Code

The questions depend on each other, so I'd take them in this order: who may extend (Question 3) decides most of what the syntax language (1) and what runs an extension (2) need to be. Here's each one with my leaning; we can take them one at a time.

**Q3. Who may extend?**
- **(a) Only a translator's definition:** a language is fixed per translator, like Racket's `#lang`, and `defmacro` goes.
- **(b) Programs too, as `defmacro` allows today.**
- **(c) Both, split by kind:** the definition fixes the language's forms, and a program may add *rule* extensions only (no computation), scoped to its own file.

My leaning is **(c)**. Every macro written so far (`cond`, `put`, `deftest`, `check`) is library-level, so (a) loses nothing in practice. But local rules are cheap, safe, and the thing people miss most when they're gone. Computing extensions such as `format` stay with the definition. That's also the natural answer to B257's "two times": a program's own syntax can't run code.

**Q1. What is the syntax language?**
- **(a) Rules only:** a shape and patterns on the left, a template on the right, like `syntax-rules`.
- **(b) Rules plus a procedural escape:** rules first, with an escape into the kernel's language for what rules can't do, like `syntax-case`.
- **(c) One small kernel language for both.**

My leaning is **(b)**. `cond`, `put` and `check` are rules. `deftest` is mostly a rule. `format` needs code: it scans a string and reads its holes. With (b), most extensions are declarative and easy to check, and the escape is reserved for translator definitions. That fits Q3 (c): programs get rules only.

**Q2. What runs an extension?**
- **(a) The interpreter,** cut down to the kernel's language.
- **(b) Compiled into the translator,** as `format` is today.

My leaning: rules are **matched by the kernel itself**, since a rule is data and needs no evaluator. Escapes are **compiled into the translator (b)**, since they belong to a translator's definition. A host then carries no interpreter for translation. That shrinks the Rust host considerably; the interpreter stays as a tool for running programs.

**Q4. The kernel's tree.**
- **Children:** a kernel-owned sequence type, not the library's `List`, so the library can change freely.
- **Each node carries** a kind, its position and any attached comments.
- **The kinds' names (B293):** I'd make the shape categories the kernel's kinds (`Name`, `Expr`, `Pattern`, `Type`, and `Node` for any) and rename Core's `Expr` to `CoreExpr` or similar. A shape then reads as a type over the kernel's tree.
- **Migration:** `Form` programs move the way the translator's loops moved in `collections-2`, mechanically, pass by pass.

**Q5. The translator's structures.**
- **(a) Persistent structures:** a hash array mapped trie (HAMT) for maps, a persistent vector for sequences. Pure, and the passes don't change shape.
- **(b) Mutation the language can't see:** in-place updates where the old value is unreachable (Perceus-style). That needs an ownership analysis.

My leaning is **(a)**, as kernel built-ins each host supplies: a Python HAMT, and Rust's `im` crate. Fix B69 for the translator only, and let the library choose later. (b) is a bigger research project and belongs with `mutation_optimization.md`.

**Q6. How does the kernel boot?**
- **Proposed:** from today's translator, step by step, as every change has been. Each branch is a series of `boot/NN` steps, and the kernel never has to build itself from nothing.
- **"Does it matter if it can't?"** Not for this epic. A kernel that can only be built by a previous translator is how every self-hosting compiler works. It matters only if we want a second bootstrap root (B287), which is Rust's question.

**Q7. The order against Rust.**
- **Proposed:** BYOT first. With Q2's answer, the Rust host supplies a kernel and its data structures, not an interpreter for macros.
- Rust's *target* side (writing Rust from Core) is independent, though. If you want to see Rust output sooner, a "Rust target" branch could run beside BYOT, with the Rust host after.

Where do you want to start: Q3 and Q1 together, since they decide the shape of everything else?

## Owner

> Q3: a... Next

## Claude Code

Q3: **(a)**. Only a translator's definition extends the language; programs can't, and `defmacro` goes.

That has consequences the epic must cover:
- `deftest` and `check` (`test_macros.cdy`) become extensions in the standard set, not something a program imports.
- The spec's macro rules (`spec/` on `defmacro`, `import-macros`, quoting, hygiene, macro code) become the syntax language's rules: written for whoever defines a translator, not for programs.
- The test programs and spec examples that define macros move to the extension level or are dropped.
- B256 (whether a file is a macro file or a module) goes away: a program file can't be a macro file.

**Q1, with (a) decided. What is the syntax language?**
- **(a) Rules only.**
- **(b) Rules plus a procedural escape.**
- **(c) One small kernel language for both,** with rules as a convenience written in it.

With (a) decided, my reason for keeping programs to rules is gone, since only translator authors write extensions. So it comes down to what a translator author is best served by. I still lean **(b)**:
- **Most extensions are rules:** `cond`, `put`, `check`, and `deftest` mostly. A rule's shape and template can be checked when the translator is built, and listed by tools (the exit test's fourth condition), with no code to run.
- **An escape covers the few that compute:** `format`'s string scanning, and `deftest`'s captured text if a rule can't do it. An escape is the kernel's language over the kernel's tree: ordinary Candy code, but restricted to the kernel's types.
- **(c) would be simpler to build, but weaker:** a rule becomes just code, so the shapes are no longer guaranteed to be declared and tools can't read them.

The one question inside (b): must an escape declare its shape like a rule does? I'd say yes, so every extension is listable, and only how it builds its output differs.

## Owner

> Q1, with (a) decided ... ?.... Q1, with Q3(a) decided

## Claude Code

Yes, that was ambiguous: I meant "Q1, with Q3 (a) decided". To avoid mixing up the letters, I'll prefix each option with its question's number from here on.

**Q1: what is the syntax language?** (Q3 is decided as 3a: only a translator's definition extends.)
- **1a, rules only:** a shape and patterns on the left, a template on the right.
- **1b, rules plus a procedural escape:** declarative rules for most extensions, and code in the kernel's language for the few that compute.
- **1c, one small kernel language for both,** with rules as a convenience written in it.

My leaning is **1b**, and **every extension declares its shape, an escape too**:
- **Most are rules:** `cond`, `put`, `check`, and `deftest` mostly. They can be checked when the translator is built and listed by tools, with no code to run.
- **Only `format` clearly needs code:** it scans a string. `deftest`'s captured text might too.
- **1c would be simpler to build,** but a rule would become just code, so tools could no longer read the shapes or the rewrites.

## Owner

> 1b

## Claude Code

Recorded: **1b**. The language is rules plus a procedural escape, and every extension, an escape too, declares its shape.

**Q2: what runs an extension?** (3a and 1b decided.)
- **2a, the interpreter:** the translator loads extensions at translation time and runs them on its interpreter, as it runs `defmacro`s today.
- **2b, compiled into the translator:** a translator's definition is translated together with the kernel, so its extensions are part of the translator's own code, as `format` is today.
- **2c, split by kind:** the kernel matches rules itself, since a rule is data (a shape, patterns and a template) and needs no evaluator. Escapes are compiled in, as in 2b.

My leaning is **2c**:
- **Rules as data:** they stay listable and checkable as they are, and applying one is a match and a substitution. It's the same machinery `match` patterns and quasi-templates already have, so no code runs.
- **Escapes compiled in:** they are few, and under 3a they change only when a translator's definition changes. That's a rebuild, which is when they're written anyway, and they run at the translator's own speed.
- **A host no longer needs the interpreter to translate.** This is the big payoff for Rust. The interpreter stays as a tool, for `--interpret` and the spec's second implementation.
- **The cost:** changing an escape means rebuilding the translator, a bootstrap step for the standard set. Rules can change without that, if a definition's rules are read as data at start-up, as the library is read from beside the translator today.

That last point raises one question inside 2c: is a definition's rule set read at start-up (rules change without rebuilding), or compiled in like the escapes (one artifact, simpler)? I'd read rules at start-up, like the library. That keeps "a translator is its directory", and a new rule needs no bootstrap step.

## Owner

> I'm leaning 2b for now... But want keep 2c as possible addition/option at some point

## Claude Code

Recorded: **2b for now**. Extensions, rules and escapes alike, are compiled into the translator. **2c is kept as a later option**: rules read as data at start-up, without rebuilding. Since the answer is marked *for now*, I'll file an idea for 2c when the HLD is accepted, so the answer can link to it.

What 2b means:
- **A rule is translated into a function** that matches its shape and builds its template. Its declared shape stays readable for tools, since 1b requires one.
- **Changing any extension means rebuilding the translator.**
- **A host runs no interpreter to translate,** so the Rust host stays small.

**Q4: the kernel's tree.** (3a, 1b and 2b decided.) Three parts:

**4.1, the children's type:**
- **4.1a, a kernel-owned sequence,** used only by the tree and the kernel. The library's `List` is then free to change.
- **4.1b, the target's list,** a tuple on Python, exactly as `List` is now, but under a kernel name, so the two can diverge later.

I lean **4.1a**: the reason for the epic is that the library and the translator stop sharing structures. B292's persistent vector could be this type.

**4.2, what a node carries:**
- its kind;
- its position;
- its comments, kept because the formatter and a language server need them;
- its children, or a leaf's value: a name, a string or a number.

The literal kinds stay as today (`IntLit` … `BoolLit`).

**4.3, the kinds' names (B293):** the shape categories (`Name`, `Expr`, `Pattern`, `Type`, plus a word for "any node") are the kernel's language for describing forms.
- **4.3a:** they become *types* over the tree, so a shape is literally a type, and Core's `Expr` is renamed (`CoreExpr`, or Core's nodes moved under a `core.` prefix, which `core.Expr` already is once qualified).
- **4.3b:** they stay as shape-only categories, and the tree has its own plain names (`Node`, `Leaf`).

I lean **4.3a**, but lightly. Since modules exist, `core.Expr` and a kernel `Expr` can live side by side as qualified names, so the "rename" may be nothing more than writing `core.Expr` where both are seen.

The migration I'd leave to the branch's HLD: mechanical, pass by pass, as `collections-2` moved the translator's loops.

## Owner

> 4.1a, 4.2, and 4.3a

## Claude Code

Recorded:
- **4.1a:** the children are a kernel-owned sequence, not the library's `List`.
- **4.2:** a node carries its kind, position, comments, and its children or value.
- **4.3a:** the shape categories are types over the tree. Core's `Expr` is written `core.Expr` where both are seen, or renamed if that reads badly.

**Q5: the translator's structures.** (B292; overlaps 4.1a, since the tree's sequence is one of them.) Four parts:

**5.1, which structures:**
- the tree's sequence (4.1a);
- the tables: scopes and names (`Entry`), the checker's `Ctx` and substitution, the expander's macro table;
- the output: text built once, not joined at each level (`indent`).

I'd take all three. The tables are where the 7.9 GB went.

**5.2, how:**
- **5.2a, persistent structures:** a HAMT for maps, a persistent vector (or a rope) for sequences. Pure, so the passes keep their shape: `map.set` returns a new map sharing most of the old one, which turns the quadratic memory into roughly n log n.
- **5.2b, mutation hidden from the language:** in-place updates where the old value is unreachable, as Perceus does. That needs ownership or reference counting the translator doesn't have; it's a research project.

I lean **5.2a**.

**5.3, whose:**
- **5.3a, each host's,** as kernel built-ins (like `translator.cdy`'s): Python gets a small HAMT in the runtime, Rust gets the `im` crate.
- **5.3b, Candy over a few primitives,** written once, every host the same, but slow on Python.

I lean **5.3a**. These are the kernel's performance-critical pieces, and the porting surface grows by a handful of operations, which `doc/porting.md` lists.

**5.4, B69 for the library too?**
- **5.4a, the translator only:** the library's `List` and `Map` stay as they are, and B34's redesign decides later.
- **5.4b, both:** the library's `Map` uses the kernel's HAMT as well.

I lean **5.4a**. It keeps the epic's promise that the library is free, and `Collection` (B34) is the right place to choose the library's structures.

The measure is the exit test's third condition: a 5000-clause `cond` in about a second, in memory linear in its size, tested.

## Owner

> For 5.1: what does this mean " the expander's macro table;"

## Claude Code

*ran: Find the expander's macro table*

*ran: Read the Macro and Expander types*

*ran: List the expander's types*

By "the expander's macro table" I meant the map the expander keeps from a macro's name to the macro itself: `Ready`'s `(macros (Map String Macro))` in `expand.cdy:49`.

**What it does today:**
- It's built per file, as the file is read. Each `defmacro` and each `import-macros` adds entries, and every file starts with the prelude's `cond` and `put`.
- For every form, the expander looks up the form's head in this map to decide whether it's a macro call to expand.
- A `Macro` holds the function the interpreter runs: `(Fn ((List Form)) Form)`.

**Under what we've decided, it doesn't belong in 5.1:**
- **With 3a,** programs can't add macros, so nothing is added while a file is read.
- **With 2b,** the extensions are compiled into the translator, so the table is fixed when the translator is built: a dozen or so entries, made once and only read.
- **It was never a cost.** It's a lookup, not something that grows with a program's size or depth; the 7.9 GB was the checker's state.

So I listed it wrongly. I'll drop it, and 5.1 becomes:
- the tree's sequence;
- the tables: scopes and names, the checker's `Ctx` and substitution;
- the output text.

The rest of Q5 stands as I put it: **5.2a** persistent structures, **5.3a** each host's own, **5.4a** for the translator only.

## Owner

> Agree with you for the rest.... Let's review, real quick, as it stands now

## Claude Code

Here's where the seven questions stand: five answered, two to go.

| Q | Answer | What it means |
|---|---|---|
| 3: who extends | **3a:** only a translator's definition | `defmacro` goes; `deftest` and `check` join the standard set; the spec's macro rules become the syntax language's; B256 disappears |
| 1: the syntax language | **1b:** rules plus a procedural escape | every extension declares its shape, an escape too; most are rules (`cond`, `put`, `check`), and `format` is an escape |
| 2: what runs an extension | **2b:** compiled into the translator, *for now* | changing an extension means rebuilding the translator; a host needs no interpreter to translate; **2c** (rules read as data at start-up) kept as an option, an idea to file |
| 4: the kernel's tree | **4.1a:** a kernel-owned sequence for children<br>**4.2:** a node carries its kind, position, comments, and children or value<br>**4.3a:** the shape categories are types over the tree | the library's `List` is free to change; `core.Expr` is written qualified where both are seen (B293) |
| 5: the translator's structures | **5.1:** the tree's sequence, the tables (scopes and names, the checker's `Ctx` and substitution), the output text<br>**5.2a:** persistent<br>**5.3a:** each host's own, as kernel built-ins<br>**5.4a:** B69 for the translator only | a HAMT and a persistent vector on Python; Rust's `im` crate; the porting surface grows by a handful of operations; the exit test's 5000-clause `cond` |

**Still open:**
- **Q6: how the kernel boots.** Proposed: from today's translator, step by step with `boot/NN` tags as always. It needn't build itself from nothing; a second bootstrap root (B287) is Rust's question.
- **Q7: the order against Rust.** Proposed: BYOT first. 2b keeps the Rust host small, which only pays off if BYOT comes first. A Rust *target* branch could still run beside BYOT, if you want Rust output sooner.

**Effects on the draft, once Q6 and Q7 are answered:**
- **The branches:** with 1b and 2b, branches 3 (rule extensions) and 4 (escapes) stay separate. Branch 4 also removes `defmacro`, `import-macros` and the interpreter's macro bridge (`interp_macros.cdy`).
- **The exit test:** a fifth condition, "the translator translates without its interpreter", to make 2b's payoff checkable.
- **The constraint "an extension set a tool can list":** already met by 1b's declared shapes, even with the extensions compiled in.

## Owner

> Your proposed for q6 and q7

## Claude Code

Recorded: **Q6** proposed (the kernel boots from today's translator, step by step) and **Q7** proposed (BYOT first). That answers all seven, so I'll write them into the draft and file the 2c idea:

*read: `doc/hl_rqmt/byot.md`*

*read: `doc/hl_rqmt/byot.md`*

*ran: Write the answers into the epic; file B294 for 2c*

I've written all seven answers into the epic HLD. It's now a **proposal**, its questions answered and waiting for your acceptance, not committed. The link and backlog tests pass.

**Filed B294 (a translator's rule extensions read as data at start-up),** an idea: the 2c option kept for later. Question 2's *for now* links to it.

**Changes to `doc/hl_rqmt/byot.md`:**
- **Questions:** each records its answer and the options not taken, taken in the order we went through them: who extends first.
- **Goals:**
  - only a translator's definition extends the language;
  - `defmacro`, `import-macros` and macro code go.
- **The exit test gains a fifth condition:** the translator translates without its interpreter.
- **The branches,** now settled:
  1. The kernel's tree, its kinds named.
  2. Persistent structures (HAMT, persistent vector), each host's own; the tables onto them; the output built once.
  3. The syntax language and rule extensions, each rule compiled into the translator: `cond`, `put`, `deftest` and `check`. A spike, if wanted, at this branch's start.
  4. Escapes, and macros gone:
     - `format` becomes an escape;
     - `defmacro`, `import-macros`, macro files and the interpreter's macro bridge come out;
     - the spec's macro rules become the syntax language's.
  5. A translator built from its definition; the exit test.
- **Pros and cons, "Against":**
  - a program can no longer define its own syntax;
  - changing an extension means rebuilding the translator, *for now* (B294).
- **The triage:**
  - B256 (whether a file is a macro file or a module) goes with macro files, under branch 4;
  - B257 (macros: one model of the two times) spans branches 3 and 4;
  - B294 is marked "after".
- **B269** has a note listing the answers.

Say "accept" (or "accept all") with "gawc" to commit it on master. Per the process, the epic's own HLD gets accepted, and each branch then gets its own HLD, starting with branch 1, the kernel's tree. Or tell me what to change first.

## Owner

> Looks good, thanks! .... Although, I do have some wonderings about `format`

## Claude Code

Go ahead. Here's where `format` stands, in case your wondering touches one of these:

- **Today it's a special form in name only.** `special.cdy` declares it, but it has no Core node: the expander rewrites `(format "x: {x}")` into `(system.++ "x: " (system.text x))`, reading each hole as a form at its place in the string (B268).
- **In the epic it's the one clear escape:** an extension that computes, because it scans a string. Rules can't do that.
- **Things it touches:**
  - **Positions inside holes:** a hole's column can be off (B131), and the kernel's tree carries positions.
  - **A hole is read from the string after its escapes,** so a `"` inside a hole is written `\"`, and char literals can't be used there.
  - **It could arguably be the reader's job,** like Scala's `s"..."` or Python's f-strings: string interpolation as reader syntax, not a form. That's the reader-extension layer we left out of scope.

What's on your mind?

## Owner

> Should we get rid of it for now... Thinking about string template libraries in general... Ie like your last point  "things it touches: It could arguably be..."

## Claude Code

How much uses `format` today, before weighing removing it:

*ran: Count format's uses in the translator, tests and spec*

I wouldn't get rid of it, at least not yet. But taking it out of the epic, and deciding string templates as their own question, makes sense.

**Why not remove it now:**
- **The translator uses it 319 times,** nearly all for error messages (`core.cdy` 104, `py_emit.cdy` 76, `check.cdy` 43). The tests and spec use it 45 more times.
- **Removing it means rewriting all of those** as `(++ "..." (text x) ...)`. That's mechanical but harder to read, and we'd likely want some form of interpolation back later anyway.

**What I'd do instead:**
- **Freeze `format` as it is:** the translator's own hard-coded form, no new features. It doesn't become the epic's escape showcase in branch 4.
- **File an idea: string templates,** deciding which kind Candy wants:
  - **interpolation in the reader** (`s"x: {x}"`, Python's f-strings): syntax, the reader-extension layer;
  - **a library template** (`(string.format "x: {} y: {}" (List (text x) (text y)))`): no syntax, runs at run time, but no expressions inline;
  - **an extension, as the epic planned:** an escape that scans the string.

  Each is a real choice with tradeoffs, as you say, and none needs to be decided for BYOT.

**One effect on the epic:** `format` was the main reason for 1b's escape. Without it, the remaining need is `check` (in `test_macros.cdy`), which writes a check's source text into its failure message. Turning a form back into a string is computation a rule template can't do. So escapes are still needed, with `check` as the first user, and 1b stands.

If you agree:
- branch 4 becomes "escapes (`check`'s text), and macros gone";
- `format` stays the translator's, frozen, linked to the new idea;
- B268 (the macros a translator writes itself) moves from "an escape" to "left as is, see the idea";
- I file the idea as B295 (string templates: in the reader, in the library, or an extension).

## Owner

> I agree

## Claude Code

*ran: Find format's mentions in the epic; confirm check's text*

`check` builds its failure text with `form-text`, which a rule template can't do, so 1b's escape stands. Making the edits and filing B295:

*ran: Read the lines to change*

*ran: File B295; take format out of the epic; note B268*

*ran: Read the goals bullet to rewrap*

*edited: `doc/hl_rqmt/byot.md`*

*ran: Recheck lengths and links*

`format` is out of the epic, and string templates are now their own idea. Nothing is committed yet.

**Filed B295 (string templates: in the reader, in the library, or an extension):**
- Its four options:
  - interpolation in the reader, which also fixes B131's off column in a hole and the `\"` inside holes;
  - a template function in the library, run at run time;
  - a BYOT escape extension;
  - no `format` at all, with its 364 uses rewritten.
- `format` stays frozen as it is until that's decided.
- B268 (the macros a translator writes itself) has a note pointing to it.

**In `doc/hl_rqmt/byot.md`:**
- **Goals:** every non-special form becomes an extension, except `format`, frozen as it is (B295).
- **Not goals:** string templates, with a link to B295.
- **Branch 4:** `check` is now the first escape. It writes its form back as failure text (`form-text`), which a rule's template can't build, so 1b's escape still has a reason.
- **Question 1's answer:** now names `check` where it named `format`.
- **"Where things stand":** notes `format`'s 319 uses in the translator.
- **The triage:** B268 is marked "left the translator's, frozen", and B295 is added, decided outside the epic.

The link and backlog tests pass, and no new line is over 90 characters.

Say "accept" and "gawc", and I'll mark the epic accepted and commit it on master.
- The commit holds the HLD and B293 to B295.
- It also notes B253, B268, B269 and B292.
- An epic gets no task items, since each branch files its own when its HLD is accepted.

After that, branch 1, the kernel's tree, gets its HLD.

## Owner

> Accept, gawc

## Claude Code

*ran: Mark the epic accepted*

*ran: Commit the accepted epic on master*

The BYOT epic is accepted and committed on master as `ce6b10b`. The working tree is clean, and nothing is pushed.

The commit holds:
- the epic HLD, `doc/hl_rqmt/byot.md`, marked accepted with your answers;
- three new ideas:
  - B293: the shapes' categories share names with the translator's types;
  - B294: a translator's rule extensions read as data at start-up;
  - B295: string templates;
- notes on B253, B268, B269 and B292.

Next is branch 1, the kernel's tree: its HLD drafted on master, covering the node type, the kernel's own sequence, the kinds named as types, and moving the reader and every pass's `Form` code onto it. Say "go" when ready, or "push" first.

## Owner

> One more thing before we start... Do we need a "context saturation" mechanism and should we do it now

## Claude Code

I take "context saturation" to mean my working context filling up over a long session. This one has already been compacted once, which compressed everything before it into a summary. If you meant something in the translator, say so.

**What already protects us:**
- **The process writes decisions down as they're made:** HLDs with *As built* notes, backlog items with dated notes, `CLAUDE.md`, the chat archive per branch. A summary or a fresh session can rebuild the state from the repository.
- **My memory files** hold the working rules: "gawc", git, the token warning, the no-questions-UI preference, and the rest.
- **The compaction summary** carried this session across, but it is lossy. It kept the facts, the git rules and the pending steps, but not your exact words or why.

**Where the gaps are:**
1. **Decisions made only in chat:** a question answered in conversation but not yet written into the HLD. Today we write them down quickly, but a compaction in between could lose the nuance.
2. **Long sessions:** this one ran from `stdlib` through five branches. Each compaction makes the next one lossier, and its chat archives have to be cut from one long transcript.
3. **Working rules that live only in the summary:** for example, "a merge needs gawc", the boot-tag steps, and the message-file location. Most are in `doc/process.md` or memory, but not all.

**What I'd do: yes, now, since it's cheap and the epic is long:**
- **A fresh session per branch.** The branch's HLD is the handoff, which the process already makes complete. That means an archive per session, less to compact, and a clean start for each BYOT branch. I'd start BYOT's branch 1 in a new session.
- **A rule in `doc/process.md`:** nothing is decided only in chat. An answer goes into its HLD or item in the same turn. (We mostly do this; writing it down makes it a check.)
- **Check my memory for the working rules the summary carried** (the boot-tag steps, the merge rules, message files in the job's tmp directory) and add any that are missing. Most are already in `doc/process.md`, so the memory would only point there.

What I wouldn't do is build a tool, such as an automatic state dump. The repository is already the state, and the rule above keeps it so.

Want me to do the process rule and the memory check now, before branch 1?

## Owner

> Perfect, let's do it (ie your "what I'd do"). Thanks

## Claude Code

*ran: List memory files; scan process.md for the working rules*

*ran: Read the rebuild rules, notes and working sections, and two memories*

*ran: Check which working words and rules process.md already has*

*ran: Read how staging is recorded*

*ran: Add the working rules to process.md*

Those long lines were already there. Now the memory: one new note pointing at the new rules, and the token note widened from archives to every commit:

*ran: Read the memory index and the token note*

*ran: Write the handoff memory; widen the token memory*

All three parts are done. The repository change, in `doc/process.md`, waits for your "gawc"; the memory is already saved, since it lives outside the repository.

**In `doc/process.md`:**
- **"Working with Claude Code"** gains four rules:
  - **Your working words, written down:**
    - "go" means start or continue, never commit;
    - "gawc" means commit, and a merge into master waits for it, and for `pytest -m bootstrap`;
    - "push";
    - "tick", with exactly what it sets;
    - "accept".
  - **Nothing is decided only in chat:** an answer, verdict or change of plan goes into its HLD or item in the same turn.
  - **A session per branch,** with the branch's HLD as the handoff. A session that spans branches gets its chat archived in parts, as I did this time.
  - **No secrets in commits:** the token check on every commit's diff, not only on chat archives.
- **"Rebuilding `bin`":** a step that needed staging is added to `STAGING` in `script/bootstrap.py` before `--tag`, which writes it into the tag's message. This was only in my working notes before.
- **The log** has an entry for 2026-12-06, which also covers the epic-tag rule from earlier today.

**In my memory:**
- **A new note, "session handoff":** a fresh session per branch, nothing decided only in chat, and a pointer to `doc/process.md` for the rules, so they're kept in one place.
- **The token note,** widened from "scrub chat archives" to "check every commit and every archive".

Say "gawc" to commit the process change on master. After that, I'd start BYOT's branch 1, the kernel's tree, in a fresh session: this one has run from `stdlib` through two branches today, and was summarized once already. The new session can start from `doc/hl_rqmt/byot.md` and `doc/process.md`.

## Owner

> Gawc

## Claude Code

*ran: Commit the process change on master*

The process change is committed on master as `f26c2fd`, and the working tree is clean.

Master has two commits not yet pushed: `ce6b10b`, the accepted BYOT epic, and `f26c2fd`, the process change. Say "push" if you want them on GitHub before the new session.

**To start BYOT's branch 1 (the kernel's tree):**
- Open a fresh Claude Code session in `~/dev/exp/candy` and ask for branch 1's HLD.
- The handoff is `doc/hl_rqmt/byot.md`: its answered questions, branch 1's scope, and the exit test.
- The new session also has `CLAUDE.md`, `doc/process.md` and my memory, which now points it at the process rules.

This session's chat is already archived up to `translator-depth`'s review. What came after (the BYOT questions, `format`, and the process change) is all written into the HLD, the backlog items and `doc/process.md`. The first archive in the new session can start from today's BYOT discussion, if you want it kept.

## Owner

> Go

## Claude Code

I'll start branch 1's HLD in this session, then: drafting it on master. If you'd rather, the new-session handoff still works from the draft, since it'll be committed. First, how the translator uses `Form` today:

*ran: Read form.cdy; count Form mentions per file*

*ran: Count list-items and Lst uses; how the reader treats comments*

*wrote: `doc/hl_rqmt/kernel_tree.md`*

*ran: Fix one sentence; check lengths and links*

I've drafted branch 1's HLD at `doc/hl_rqmt/kernel_tree.md`, on master and not committed. Its link check passes.

**What I found:**
- **The tree is `Form`:** ten variants, and a list form's items are the library's `List`.
- **It's used about 420 times, nearly all in the front end:**
  - `expand.cdy` (155)
  - `core.cdy`'s analysis (147)
  - the macro bridge (51)
  - the reader
  - `syntax.cdy` and `include.cdy`

  Past analysis, Core has its own nodes, and `check`, `lower` and `py_emit` see a form only for its position.
- **About 100 sites take a form's items apart** with the library's list operations.
- **The reader drops comments.**

**What it proposes:**
- **A declaration module, `kernel.cdy`,** like `translator.cdy`. It declares `Seq`, the kernel's own sequence, with the dozen operations the front end uses.
  - On Python a `Seq` is a tuple for now, spelled as the list's same primitives, so the type is separate but the structure is the same.
  - Branch 2 can then make it a persistent vector without touching any pass.
- **`Node`:** today's kinds, with `Lst` renamed `Group` since its items are no longer a list. Each node keeps its position and the comments written just before it.
- **The front end moves onto `Node` and `Seq`,** a file at a time: the reader, `syntax`, `include`, `expand`, `core`'s analysis, `cdyc` and the spec's runner.
- **Macros are unchanged for now:** macro code keeps `Form`, and the bridge converts `Node` to `Form` and back at each macro call, until branch 4 removes macros.
- **Four steps:**
  1. The kernel module.
  2. `Node` and the reader, with comments kept.
  3. The front end, with a test that no `(List Form)` is left there.
  4. The docs.

**Questions** (my proposal first in each):
1. **The module's name:** `kernel`, written qualified (`kernel.len`, `kernel.map`), so a reader sees at once that a node's children aren't a list. The alternative is `seq`.
2. **The node's kinds:** today's (`Sym`, `Group`, `Txt`, a literal of each size), or one `Lit` for all literals.
3. **Comments:** keep those before a node, and those before a `)` on its group. Drop a file's last comments for now, or keep them on the file.
4. **The shapes as types:** in branch 3, with the syntax language. This branch only names the tree, and B293 (the shapes' categories share names with the translator's types) is settled there.
5. **Macro code:** keeps `Form` with the bridge converting, for now. The alternative is moving macro code onto `Node` now, only to remove it in branch 4.
6. **The branch's name:** `kernel-tree`.

Answer them, or say "accept all", and I'll accept the HLD and commit it on master with "gawc". Then the branch can start, in a fresh session if you'd rather.

## Owner

> Not sure about `kernel` module name... Only because `kernel. len` (and it's map)... But don't have anything good to replace it with ... Was thinking how to shorten "kernel-syntax-tree" ..."kst".... Don't know... Thoughts?

## Claude Code

I'd drop the single module and name the modules by their type, the way the library does: `string.len`, `map.at`. "Kernel" then names the layer in the docs, not a module in the code.

- **`seq`** for the kernel's sequence: `(seq.len items)`, `(seq.map f items)`, `(seq.at items 0)`. These read as what they are, and they match `string.len`.
- **`node`** for the tree: `node.Node` (seen unqualified, as `Node`), and helpers such as `(node.pos n)`, `(node.items g)` and `(node.name s)`, in place of today's `form-pos`, `list-items` and `sym-name`.

**Why not `kst`:** an abbreviation every reader has to learn, and `kst.len` still says "the length of the tree", not "of this sequence". It has the same problem as `kernel.len`, just shorter. Candy's module names so far are plain words (`string`, `map`, `math`, `test`).

**Two costs to weigh:**
- **Declaration modules reserve their names.** `(import seq)` always finds the library's, so a program can't have its own `seq.cdy` or `node.cdy`. `node` especially is a name a user might want. The alternative is to prefix both, `kseq` and `knode`, which is safer but uglier.
- **`seq` may be a name the library wants later:** Clojure's sense, a sequence interface (B34's `Collection` question). If the kernel takes it first, the library's would be `Collection` or similar. I think that's fine, since `Collection` was the plan anyway.

My recommendation is **`seq` and `node`**, with the reserved names noted in the HLD. If reserving `node` bothers you, `syntax-node` would do, but it's long; or the node type can live in `seq`'s companion under a less common name, `tree`: `tree.Node`, `(tree.pos n)`.

Which way do you lean: `seq` and `node`, `seq` and `tree`, or prefixed?

## Owner

> seq and node.... Still reading

## Claude Code

I'll write that answer into the HLD now, so it isn't only in chat. One detail falls out in your favour: `node` doesn't need to be a declaration module. `Node` and its helpers are plain Candy, like `form.cdy` today. So only `seq`, which declares a host type, reserves its name, and a program can still have its own `node.cdy`.

*read: `doc/hl_rqmt/kernel_tree.md`*

*ran: Record Q1's answer in the branch HLD*

Recorded Question 1 in `kernel_tree.md`: **`seq` and `node`**, named by their type as the library's modules are. "Kernel" stays the layer's name in the docs.

- **`seq`** is a declaration module, so `seq` becomes a reserved name: a program can't have its own `seq.cdy`. The HLD notes that the library's future sequence interface is `Collection` (B34), so the two don't compete. Its operations read `(seq.len items)` and `(seq.map f items)`, with `seq.from` to make one from a list.
- **`node`** is plain Candy, like `form.cdy` today, so it reserves nothing. Its helpers are `node.name`, `node.items`, `node.pos` and `node.notes`, in place of `sym-name`, `list-items` and `form-pos`.

The remaining uses of "kernel" in the HLD name the layer. Steps 1 and 2 and the Bootstrap section now say `seq.cdy` and `node.cdy`. The links check.

Take your time reading. Questions 2 to 6 are still open; tell me when you're ready, or answer any as you go.

## Owner

> Accept all

## Claude Code

*ran: Read the questions; check the next ids are free*

*ran: Accept the HLD; file tasks B296-B299 and B300*

*ran: Rewrap two steps' lines*

`kernel_tree.md` is accepted, with your answers written in, and the tasks are filed. Nothing is committed yet: you said "accept all" without "gawc".

**The answers, as proposed:**
- **Q2:** today's node kinds: `Sym`, `Group` (renamed from `Lst`), `Txt`, and a literal of each size.
- **Q3:** comments are kept on the node they come before, and those before a `)` on its group. A file's last comments are dropped for now, tracked as B300 (a file's last comments are dropped), a low-priority tech-debt item.
- **Q4:** the shapes become types in branch 3. This branch only names the tree, and B293 waits until then.
- **Q5:** macro code keeps `Form`, with the bridge converting for now, until branch 4 removes macros.
- **Q6:** the branch is `kernel-tree`.

**Tasks, one per step:**
1. B296: `seq`.
2. B297: `node` and the reader.
3. B298: the front end onto `Node` and `Seq`.
4. B299: the docs.

**On "gawc"**, two commits, the same pattern as `translator-depth`:
1. The draft on master.
2. Branch `kernel-tree` started with the acceptance, the four tasks and B300.

Step 1 would then follow on "go". Given the new process rule, I'd suggest starting the branch's work in a fresh session after this commit. This session now spans two days and two branches. But it's your call.

## Owner

> Gawc

## Claude Code

*ran: Start branch kernel-tree with the accepted HLD and tasks*

*On `kernel-tree`, from its creation.*

## Claude Code

Branch `kernel-tree` is started, as `29b005a`. It holds the accepted HLD, the tasks B296 to B299, and B300 (a file's last comments are dropped). The working tree is clean.

**One change from what I said:** it's one commit, not two. The draft had already become the accepted version, with links to the new tasks, before anything was committed. Committing it to master alone would have put links there to items that only exist on the branch, failing the link test. The process allows this: committing the draft on master first is usual, not required.

**Not pushed:** master's two commits (the BYOT epic, the process change) and the new branch.

**Next is step 1, B296:** `seq.cdy`, the kernel's sequence and its operations, spelled on Python as the list's primitives. As the new process rule suggests, I'd start it in a fresh session: open one in `~/dev/exp/candy` on branch `kernel-tree` and say "go for step 1". `doc/hl_rqmt/kernel_tree.md` is the handoff. Or say "go" here, if you'd rather keep going in this session.

## Owner

> Go for step 1

## Claude Code

Looking at how a declaration module is set up today, with `string` as the model, and at which list operations the front end calls:

*ran: Read string.cdy, the spelling tables and translator's exclusions*

*ran: Read the interpreter's exclusion and the list built-ins*

*ran: Find ++'s spelling and how declaration modules are found*

*ran: Read declaration-module discovery, the library list, and the porting counts test*

*ran: Read translator spellings and where translator.cdy is listed*

*ran: Read the built-ins-are-specified test's exemption*

*wrote: `src/cdy/seq.cdy`*

I'll rename `seq.list` to `seq.to-list`, since `list` is also the name of a library module (`list.sum`). Now the spellings, the exclusions and the library list:

*ran: Spell seq's built-ins; exclude seq where translator is*

Copying the library beside `bin`, building T1, and trying a program over every operation:

*ran: Build T1; translate, check and run a program over seq*

*ran: See how HostFn is used and how built-ins' types are read*

*ran: Read how a declaration module's own types are named*

*ran: Read analyse-type*

*ran: Read read-type and is-builtin-type*

*ran: Inspect T1's built-ins for seq*

*ran: Read how a written type name is resolved*

*ran: Try translator.HostFn written qualified and unqualified*

`translator.HostFn` works both ways, but it takes no arguments, and `Seq` takes one. Trying `Seq` unqualified, and a smaller program:

*ran: Try Seq unqualified, and with no written type*

Without a written type it works, so the bug is in resolving a written, qualified, generic type. Reading `global-ref`:

*ran: Read global-ref*

*ran: Narrow the failing type form*

*ran: Find where built-in types enter the names table*

*ran: Read check-type and declared-name*

*ran: Find how the checker compares two named types*

*ran: List the checker's TCon cases*

*ran: Read the checker's type naming and unification*

*ran: Find Declared entries and entry-name*

*ran: Read where a declaration module's names become Declared entries*

*ran: Fix declared-names for a generic type; rebuild; retry*

The fix works: `Seq` now imports and resolves. The one remaining error is my test's own: `(seq.to-list seq.empty)` has no element type to show. Changing that line to `(seq.len seq.empty)`:

*ran: Translate, check with mypy, and run the seq program*

*ran: Rewrite the map-acc line; translate, check, run*

Every operation gives the right result, and the translation passes `mypy --strict`. Now the second design point: does the front end compare or show forms today?

*ran: Look for forms compared or shown in the front end*

*ran: Read the test helper that runs translated Python*

*ran: Add test_seq; porting.md's seq paragraph and rows; the count test*

*ran: Run the seq and porting tests*

I put the new block between `test_deep_programs` and its decorator. Moving it above the decorator:

*ran: Move the block above the decorator; rerun*

`test_seq` passes. Updating the spellings count (106 to 125: the type and its 18 operations), then rebuilding `bin` and running everything:

*ran: Fix the count; rebuild bin; run the full tests*

All 378 tests pass. Now the linters, then step 1's *As built* note, which also records the host-type consequence for step 2:

*ran: Run the linters*

*ran: Step 1's As built; B296 to review; checks*

*ran: Format, and mark the new files for git*

Step 1 (B296) is done and not committed: `seq`, the kernel's sequence, is in place. All 378 tests pass and the linters are clean.

**What's in it:**
- **`src/cdy/seq.cdy`:** a declaration module with the host type `(Seq a)` and 18 operations: the list's own, plus `from` and `to-list` to convert at the edges. I named the second `to-list`, not `list`, since `list` is a library module.
- **On Python** a `Seq` is a tuple, spelled with the list's own primitives, so nothing changes at run time yet.
- **Like `translator`'s built-ins, they're the translator's,** not the language's: the interpreter's table and the spec's built-in index leave them out.
- **`test_seq`** runs every operation through translation and `mypy --strict`, with the type written both qualified (`seq.Seq`) and imported unqualified (`(import seq (Seq))`).
- **`doc/porting.md`:** a paragraph on `seq`, its counts, and the spellings count, now 125.

**A latent defect, found and fixed:**
- **The bug:** a declaration module didn't export a generic type. `declared-names` in `core.cdy` read `(deft (Seq a))`'s name as empty, so `(import seq (Seq))` failed, and a written `seq.Seq` became a type of its own.
- **Why it hadn't shown:** no declaration module had declared a generic type before, only `HostFn`, which takes no arguments.
- **The fix:** a helper, `declared-name-of`, takes the head of `(Name a ...)`.

**A note for step 2, written into the HLD:** `Seq` is a host type, and host types can't be compared with `=` or shown. So a `Node` holding a `(Seq Node)` can't be either. As far as I can find, the front end doesn't compare or show forms today, and step 3's type check would point at any I missed. Macro code is unaffected, since it keeps `Form`.

`bin` is rebuilt. Say "gawc" to commit; it gets `boot/143` after the bootstrap step check.

## Owner

> `to-list` why not `to-seq`

## Claude Code

`to-list` goes the other way: it turns a `Seq` *into* a `List`. The two conversions are:
- **`seq.from`:** a `List` to a `Seq`, used where the front end receives a list;
- **`seq.to-list`:** a `Seq` to a `List`, used where it hands one on to the library or to Core.

If you mean naming the first `to-seq` instead of `from`, so the pair reads `to-seq`/`to-list`, it would be written `seq.to-seq` at every use, which stutters. I took `from` from the precedent `map.from` (a list of pairs to a `Map`), and `to-list` from the conversions `to-int` and `to-float`, which name what they produce.

If you'd like the pair symmetric and explicit, I'd suggest **`seq.from-list` and `seq.to-list`**: each names the list side, and neither stutters. Otherwise `from`/`to-list` stays as built. Which do you prefer?

## Owner

> No that's fine...I was confused

## Claude Code

No problem. `from` and `to-list` stay as built.

Step 1 (B296) is ready to commit. Say "gawc" and it goes in, tagged `boot/143` after the bootstrap step check.

## Owner

> Gawc

## Claude Code

*ran: Commit step 1 and check its bootstrap step*

*ran: Tag boot/143 and verify it*

Step 1 is committed as `ea7e3c3`. The bootstrap step check passed, and it's tagged `boot/143`, annotated, with no staging. The working tree is clean, and nothing is pushed.

Next is step 2, B297:
- `node.cdy`, with `Node`: `Sym`, `Group`, `Txt` and the literals, each with its position and the comments before it, plus its helpers.
- The reader moves to making `Node`s, with comments kept.
- Tests of where comments land.

Say "go" when ready.

## Owner

> Can we add to step 1 the original motivation for the translator getting it's own "tree" types... Maybe with a short example

## Claude Code

*ran: Find a real front-end example taking a list form apart*

*ran: Add step 1's motivation with an example to the HLD*

I've added a *Why a sequence of its own* paragraph to step 1 in `kernel_tree.md`, before its *As built* note. It uses a real line from `core.cdy`, the one that finds a form's head:

```candy
(match form ((Lst items _) (if (> (len items) 0) (sym-name (at items 0)) "")) ...)
```

- **Today** `items` is the library's `List`, so `len` and `at` are the library's. If the library redesigns `List` (a `Collection` interface, B34; a persistent vector; `at` returning a `Maybe`), this line and about 1,200 like it across the passes have to change with it. And if the translator needs faster lists (the 5000-clause `cond`'s 7.9 GB, B69), changing `List` changes every program's.
- **With the kernel's own sequence:**

  ```candy
  (match node ((Group items _ _) (if (> (seq.len items) 0) (node.name (seq.at items 0)) "")) ...)
  ```

  Now `items` is a `(Seq Node)`. The library can redesign `List` without touching this line, and branch 2 can make `Seq` a persistent vector without touching any program. Same operations, same names, kept apart.

The link check passes. It isn't committed. I'd fold it into step 2's commit, unless you want it committed on its own now.

## Owner

> Go for step 2

## Claude Code

Step 2 makes the reader produce `Node`s, but the front end still expects `Form`s until step 3. So, for this step only, the reader's existing entry points convert `Node` to `Form` at its edge. Reading the reader:

*read: `src/cdy/read.cdy`*

Before writing `node.cdy`, the rest of `form.cdy`, which keeps `Pos` and the helpers:

*ran: Read form.cdy's helpers and the reader's callers*

The reader is simple to change. I'll keep its internals as they are and add comment collection where it skips whitespace. Writing `node.cdy` first:

*wrote: `src/cdy/node.cdy`*

*ran: Make the reader produce Nodes with notes*

Candy has no char literal for a space (a char is `\` and one non-blank character), so `\space` is wrong. Comparing as text instead:

*ran: Fix the space test; build T1*

Binding a local named `notes` clashes with `node.notes`, an import's unlisted name. I'll rename the locals rather than question the rule here, and remove `skip`, which is now unused:

*ran: Rename the locals, drop skip; build T1*

T1 builds. That clash looks like a defect, though: the spec says a local shadows an import's names (`programs.shadowing`). Checking with a small program before moving on:

*ran: Bind a local named like an import's unlisted name, three ways*

*ran: Find where a pattern's name is looked up*

*ran: Read use-error and where it's called*

*ran: Read the use-error call sites in pattern analysis*

*ran: Repro in one file; find is-lower*

I'll file this as a defect rather than fix it inside step 2, which it doesn't block: I renamed the locals. Its repro runs as a strict expected failure until it's fixed:

*ran: File B301 with its repro; check it fails as expected*

The repro fails as expected, on both checks. Now a test of where comments land, through T1:

*ran: Read the candy() helper that reaches internals by Candy name*

*ran: Add tests of where comments land; run them*

*ran: Rebuild bin; run all tests and linters*

*ran: Read test_self_host's imports*

*ran: Move the branch's tests into test_kernel.py; lint and run*

The three tests pass in their new file, and the linters are clean. Now step 2's *As built* note, and B297 to review:

*ran: Step 2's As built; B297 to review; checks*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

*ran: Wrap the two new overlong comment lines*

*ran: Rebuild bin after the comment edits; spot-check*

Step 2 (B297, the kernel's nodes) is done, along with the motivation note you asked for, but not committed. The full suite passed (380, plus B301's 2 expected failures), and the linters are clean. I rebuilt `bin` after a last comment-only edit, it came out byte-identical, and a targeted rerun passed.

**`src/cdy/node.cdy` (new):**
- `Node` has the same ten kinds as `Form`, with `Lst` renamed `Group`, and each carries its position and `notes`, the comments just before it.
- A `Group` also has `end-notes`, the comments just before its `)`. This is a small change from the HLD's draft, which kept both in one field.
- There are helpers, plus `node.to-form` to turn a node back into a `Form`, dropping its comments.

**`read.cdy`:**
- It now builds `Node`s and keeps comments: a comment's text is stored without its `;`s and one following space.
- Comments after a file's last node are dropped, *for now* (B300, a file's last comments).
- The front end still reads `Form`s until step 3: `read-source` and the other entry points convert at the edge, so nothing downstream changed.

**Tests** are in a new file, `tst/py_cdy/test_kernel.py`:
- They check where comments land and that the forms read are unchanged.
- `test_seq` moved there too, because `test_self_host.py` went over pylint's 1000-line limit.

**Something to know:** a comment at the end of a line (`42 ; why`) becomes a note on the *next* node, not on the one before it. A formatter would want it on the node to its left. I wrote that down in the HLD for whenever a formatter is written.

**A defect I found and filed: B301 (a name bound in a pattern can't be an import's unlisted name).**
- `(let (((Tup trim n) ...)) ...)` after `(import string ())` fails with "trim: the import of string doesn't list it", though a local should shadow an import's names.
- I hit it because `read.cdy` had locals named `notes`, which clashed with `node.notes`; I renamed them `ns`.
- Its repro runs as a strict expected failure, and the item proposes a fix. I left the fix out of this step since it doesn't block anything.

**Also in this commit:** the step 1 motivation you asked for earlier, with the before/after example, is in `kernel_tree.md`.

Say "gawc" to commit; it gets `boot/144`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 2, check its bootstrap step, tag boot/144*

Step 2 is committed as `a73bffb` and tagged `boot/144`, after its bootstrap step check passed. The working tree is clean and nothing is pushed.

Next is step 3, B298: the front end moves onto `Node`s.
- **What changes:** `include`, `expand`, `syntax` and `core` read nodes instead of `Form`s. Macro calls convert at the bridge, and the conversions at `read.cdy`'s edge go away.
- **Size:** it touches most of the about 1,200 places that use `Form` across the passes, so it's the branch's big step.
- **Commits:** I'd do it in a few commits, pass by pass, each with `bin` rebuilt.

Say "go" when ready.

## Owner

> Go

## Claude Code

*ran: Read step 3's plan in the HLD and B298*

*ran: Read the HLD's proposal and step 3*

*ran: Measure Form use per file*

*ran: Find Form uses past the front end*

*ran: See the front end's module dependencies and syntax/include API*

Step 3 is underway. I'm still mapping the front end, file by file: which functions take forms, and where they're handed from pass to pass. Then I'll start converting, beginning with `syntax.cdy`.

*ran: Find the structures that carry forms between passes*

*ran: Find which core functions the other passes call*

*ran: List core's functions whose types mention Form*

*ran: Count list operations per front-end file*

*ran: Read core's quoting code*

*ran: Read form.cdy's head; count uses of its names*

*ran: Add node.from-form; find core's Lit and forms entry points*

*ran: Core functions with Form in their types used elsewhere*

*ran: Write the rename script; run it on core.cdy; inspect*

*ran: Fix core's Lit and imports; type-check the translator*

*ran: Look for a capitalisation rule for variants*

Variant and type names are checked to be capitalised, so a lower-case, unqualified name in a pattern can only be a binding. Fixing `analyse-pattern` to match:

*ran: Fix B301 in analyse-pattern; type-check again*

*ran: See core.cdy line 91*

*ran: Apply only the B301 fix; rebuild bin*

*ran: How a fixed defect's repro is treated*

*ran: Read the xfail rule and the process note*

Once a repro passes, process says it moves into its spec file. It goes under `programs.shadowing`:

*ran: Read the programs.shadowing rule*

*ran: Move B301's repro into the spec; B301 to review; check*

The fix and its spec example pass. Running everything before I ask you to commit it on its own:

*ran: Run the full tests with the B301 fix*

*ran: Note the first commit on B298*

I've stopped to ask for a commit. Fixing B301 (a name bound in a pattern can't be an import's unlisted name) turned out to be required, and the fix has to be committed on its own first.

**Why it blocked:**
- Once `core.cdy` reads `Node`s, it binds `items`, `name` and `pos` in patterns hundreds of times.
- `node` defines exactly those names, so every one of those bindings failed with B301's error.
- The checked-in translator has the same bug, so it can't translate a fixed `core.cdy`. The fix needs its own bootstrap step before the conversion.

**The fix, ready to commit:**
- In `core.cdy`'s `analyse-pattern`, a lower-case, unqualified name in a pattern is always a binding. That's safe because variant and record names are already required to be capitalised.
- B301's repro now passes, so it moved into `spec/10-programs.md` as an example under `programs.shadowing`, and B301 is in review.
- `bin` is rebuilt, the full suite passes (380), and the linters I ran are clean.

**The conversion itself:**
- I've already scripted the mechanical part for `core.cdy` and set the result aside: `Form` becomes `Node`, and the patterns and constructors are rewritten.
- After this commit I'll put it back and work through what the type checker reports.

Say "gawc" to commit the B301 fix; it gets `boot/145`.

## Owner

> Gawc

## Claude Code

*ran: Commit the B301 fix, check its step, tag boot/145*

Committed as `46caf76` and tagged `boot/145`. Now the conversion: restoring the converted `core.cdy` and `node.from-form`, then type-checking:

*ran: Restore the converted core; type-check the translator*

*ran: Find constructor or pattern sites the script missed*

*ran: Fix it; list remaining constructor sites to review*

*ran: Type-check again*

*ran: Auto-switch list ops on Seqs from the errors, in rounds*

*ran: Allow a newline after the head; more rounds; show what's left*

*ran: Show the first lines left to fix*

*ran: Wrap mismatched arguments by position*

*ran: Review the wraps*

*ran: Read read-sigs' fold and read-type's lines*

*ran: Read the start of read-sigs*

*ran: Fix read-sigs and read-type by hand; recheck*

*ran: Show the remaining core sites*

*ran: Read the ends of analyse-patterns and bind-params*

*ran: Read bind-params' end*

`core.cdy` is down to about a dozen sites, each a `seq.map` whose result goes back into Core's `List`s. Fixing those by hand:

*ran: Hand-fix the remaining core sites; recheck*

*ran: Fix core's last two; find reader callers and the macro call sites*

*ran: Rename the reader's entries; run the rename script on four files*

*ran: Set the four files' imports; type-check*

*ran: Find Lst sites the script missed*

*ran: List string and comment lines where Form became Node*

Thirteen lines, and all of them should keep `Form`: they describe macro code or the shape category `Form` in `special.cdy`. Reverting them:

*ran: Revert Node to Form in comments and strings; compare comments*

Comments are back to the originals; I'll update the ones that should now say `Node` at the end. Next, the remaining `Lst` constructors, converted with a paren-aware script:

*ran: Convert Lst constructions; type-check*

*ran: Add notes to two-argument constructions; type-check*

*ran: Find read-text's clash*

*ran: Rename read.cdy's read-text; type-check*

Down to 161 type errors, the same kind as before. Running the operation script in rounds:

*ran: Run the op fixer in rounds; show what's left*

Two more kinds now: `++` on two `Seq`s, which becomes `seq.append`, and `concat` of a `Seq` of `Seq`s. `seq` has no `concat`, so I'll add it, which makes 19 `seq` operations. Then the rest by hand:

*ran: Declare seq.concat; find concat's primitive*

*ran: Spell seq.concat; copy the library; teach the fixer ++ and concat*

*ran: Review the append/concat switches; recheck*

The remaining 38 need hand edits. Looking at each with its line:

*ran: Show each remaining error with its source line*

*ran: Find the macro runner's function types*

*ran: Macro bridge and literal fixes; start generalising the wrap script*

That rewrite left the script's tail outside its loop. Rewriting it cleanly, with the unwrap rule added:

*wrote: `~/.claude/jobs/6c70cbd1/tmp/wrapfix.py`*

*ran: Run both fixers in rounds*

*ran: Skip overlapping edits till the next round; run rounds*

Eleven left, all whole definitions. Doing them by hand:

*ran: Show the last eleven sites*

*ran: Hand-fix the last eleven; type-check*

*ran: Read stray-as*

*ran: Fix stray-as; type-check*

The whole translator type-checks and translates. Building T1 and running the quick checks:

*ran: Build T1; run the spec on it*

The spec passes on T1: 553 examples, none failed. Next I'll move the tests that call the reader's old entry points over to the new names:

*ran: Read the reader tests in test_self_host*

*ran: Read test_kernel's reader test*

*ran: List the Form types left in the front end's code*

Only the macro bridge's types (in `expand` and `cdyc`) and Core's `Lit` mention `Form` now. The new test pins that down, and I'm moving the reader tests to the new names:

*ran: Update reader tests; add the front-end test; rebuild bin*

*ran: Check the new test's patterns catch what they should*

Now the full suite, the linters and the porting counts, since `seq` gained `concat`:

*ran: Full tests and linters*

*ran: Read the failing test*

The bridge's test reads with the old entry point. It needs `Form`s, so it converts the nodes first:

*ran: Fix the bridge test; rerun*

All pass. Now the comments in the converted files that still say `Form` where they mean the front end's nodes:

*ran: List comments that mention Form*

Those all describe macro code's `Form`, which is still right. I'll add a comment at the bridge and at `Lit`, then update the docs for step 3:

*ran: Read the bridge call site and Lit*

*ran: Comment the bridge and Lit; find step 3 in the HLD*

*ran: Measure the change for the As built note*

*ran: Step 3's As built; B298 to review; checks*

*ran: Rebuild bin; full tests and linters again*

Step 3 (B298, the front end on `Node` and `Seq`) is done and ready to commit. Everything passes (380 tests) and the linters are clean. The front end now reads `Node`s throughout, with nothing a program can see changed.

**What's in it:**
- **The conversion:** `read`, `syntax`, `include`, `expand`, `core` and `cdyc`, about 600 sites, 1,350 lines changed. I did it mostly by script, with the type checker as the guide:
  - First, mechanical renames: `Form` to `Node`, `Lst` to `Group`, and each constructor given its notes.
  - Then each list operation the checker said was on a `Seq` became `seq`'s. About 50 sites needed judgment.
- **Lists stay where they belong:** wherever mapping over nodes produces types, Core expressions or names, the result goes back into a library `List`. So Core, the shapes and the tables are unchanged.
- **The macro bridge:** it sits at the one place a macro is called, `expand-call` in `expand.cdy`. That's not `interp_macros.cdy`, the HLD's plan. A macro's function still takes and returns `Form`s; the arguments cross as `Form`s and the result comes back as a `Node`.
- **Core's `Lit` still holds a `Form`:** the checker, interpreter and backend read it, so Core is unchanged, as proposed.
- **`seq.concat` added**, making 19 operations; one search in `expand.cdy` needed it.
- **The reader's entry points are renamed** for what they return: `read-nodes` (was `read-source`) and `read-text-nodes` (was `read-forms`).
- **A new test, `test_front_end_reads_nodes`:** no bare `Form` or `(List Node)` is left in the front end. `form.Form` appears only at the bridge and in `Lit`.
- **No slowdown:** the full test run takes about 106 s, the same as before.

The HLD's step 3 *As built* note records all of this, and B298 is in review.

Say "gawc" to commit; it gets `boot/146`. That leaves step 4 (B299), the docs.

## Owner

> Can we talk more about this: Lists stay where they belong

## Claude Code

Here is the rule I followed in step 3, why, and what it leaves for later.

**The rule:** `Seq` is for the tree itself, meaning a group's items and any sequence of nodes the front end passes around. Everything the front end *produces* from the tree stays a library `List`:
- **Core:** the `Expr`s of a call, a `match`'s `Pat`s, a type's arguments.
- **Shapes:** `Syntax` lists read from `special.cdy`.
- **Tables:** names, type variables, `Macro` lists, an import's names.

In code, this boundary is the 26 places a `seq.map` over nodes ends in `seq.to-list`. The reverse direction is the 27 places that build a node sequence from a list in place, `(seq.from (List a b))`.

**Why I drew the line there:**
- **Scope.** The kernel-tree HLD's subject is the tree. Its Proposal says "analysis takes `Node`s apart; Core unchanged".
- **What's downstream.** Core is consumed by the checker, `elaborate`, `lower`, the interpreter and `py_emit`. Moving Core onto `Seq` means converting all of those, which is a branch-sized change.
- **What the epic assigns.** Answer 5.1 lists what the kernel owns: the tree's sequence, the tables (scopes and names, the checker's Ctx and substitution) and the output. Branch 2, "the data structures", is where tables and output get kernel-owned structures (persistent vectors, a HAMT).
- **Cost.** The conversions are free on Python today: `tuple()` of a tuple returns the same object.

**The tension:**
- **The exit test says otherwise.** Its second condition is "the kernel and extensions use no library `List` or `Map`". So these `List`s are temporary, but neither HLD says so. The epic gives the tables and output to branch 2; whether Core is part of "the output" isn't written down anywhere.
- **The boundary lines are noise.** `seq.to-list` and `seq.from (List ...)` make the code wordier, and they mark exactly what a later branch will move.
- **Judgment calls.** Lists of names (`tvars`, `variant-names`) are tables, so I left them `List`. You could argue they belong with the tree's data.

**What I'd suggest:**
1. **Write the rule down in `kernel_tree.md`:** "`Seq` for the tree; Core, shapes and tables stay `List` till branch 2", *for now*.
2. **Make the leftovers explicit in branch 2:** add a line to the epic HLD's branch 2 saying it moves Core's, the shapes' and the tables' `List`s onto kernel structures. Otherwise exit test 2 would catch them only at the end.
3. **Optionally, add `seq.of`,** a rest-parameter constructor, so `(seq.from (List a b))` becomes `(seq.of a b)`. It's small, but it's another built-in, and branch 2 may reshape `seq` anyway, so I'd leave it.

The alternative is to push `Seq` into Core now. That's a much bigger step, roughly the checker and the three passes after it, and branch 2 would redo the same code with real persistent structures. I'd rather not.

Do you want 1 and 2, or did you have a different line in mind?

## Owner

> 1 and 2 sounds good...

## Claude Code

*ran: Find branch 2 in the epic HLD*

*ran: Read branch 2's entry and the kernel HLD's section*

*ran: Write the rule into both HLDs*

I've written both into the HLDs, so the decision isn't only in this chat:

1. **`kernel_tree.md`** has a new section, "Where `Seq` stops", in the Proposal before "What moves":
   - `Seq` is the tree's: a group's items and the front end's sequences of nodes.
   - Core, the shapes and the tables stay library `List`s *for now*, with `seq.to-list` and `seq.from` marking the boundary.
   - It explains why: Core is read by every pass after the front end.
   - It's dated as decided 2026-12-07, in step 3.
2. **`byot.md`**, branch 2 now also moves what branch 1 left on `List`:
   - Core's lists, the shapes and the tables' lists of names.
   - It links back to that section and names the exit test's second condition as the reason.

The link check passes. Both are in the uncommitted step 3 work, so "gawc" commits them together as `boot/146`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 3, check its step, tag boot/146*

Step 3 is committed as `3858cdd` and tagged `boot/146`. The bootstrap step check passed with no staging needed. The working tree is clean, and nothing is pushed.

That leaves step 4, B299 (the docs):
- `CLAUDE.md`: `seq` and `node`, the reader's new entry points, and the macro bridge.
- `doc/porting.md`, a check of what step 1 already added there.
- `spec/README.md`'s "Terms and types", for the tree.
- The epic's *Done* note for branch 1, and "Looking back".

After that come the branch review, the chat archive (scanned for tokens), `pytest -m bootstrap`, and the merge.

Say "go" for step 4.

## Owner

> Go

## Claude Code

*ran: Read B299, spec README's terms, the HLDs' sections*

*ran: See how a done HLD and its Looking back read*

*ran: Check B293's state and how kernel_tree refers to it*

*ran: Read B293's body*

B293 stays open for branch 3, as planned. Now the relevant parts of `CLAUDE.md`:

*ran: Find the CLAUDE.md lines to update*

*ran: Update CLAUDE.md: files, history, positions*

*ran: CLAUDE.md's macro bridge; spec README's tree paragraph*

Now the two HLDs: `kernel_tree.md` done with its "Looking back", and the epic's branch 1 note:

*ran: HLD done with Looking back; epic's branch 1 note; B299 to review*

*ran: Read the epic's status paragraph*

*ran: Rewrap the status paragraph*

*ran: Finish the rewrap; check*

*ran: Rewrap the rest of the paragraph; check*

Step 4 (B299, the docs) is done and not committed. It's docs only, so there's no `bin` change and no boot tag.

- **`CLAUDE.md`:**
  - `node.cdy` and `seq.cdy` in the code's file lists.
  - A history sentence: the BYOT epic and its first branch, `kernel-tree`.
  - Errors now say every *node* carries a `Pos`.
  - The macro bullet explains the bridge: a macro gets its arguments as `Form`s and its result comes back as a `Node`, comments dropped.
- **`spec/README.md`, "Terms and types":** a paragraph on the tree: `Node`, `Group` (what a form calls `Lst`), and comments kept. Macro code keeps `Form`, and the names are left to B293 (the shapes' categories share names with the translator's types), branch 3.
- **`kernel_tree.md`:** marked done, with step 4's note and a "Looking back". The main lessons:
  - The type checker, driven by small scripts, did most of the refactoring.
  - Making the sequence a type of its own exposed exactly where the front end hands things on, which is now branch 2's list.
  - The renames surfaced two latent defects (B301 and the generic-type export).
  - A rename script must leave strings and comments alone.
  - A `Node` can't be compared or shown.
  - Left open: B300 (a file's last comments are dropped) and the end-of-line comment rule.
- **`byot.md`:** branch 1 is marked done with a summary, and the status line now reads "branch 2, the data structures, next".
- **`doc/porting.md`:** already current since steps 1 and 3.
- **The backlog:** B299 is in review, and the doc-link and backlog checks pass.

Say "gawc" to commit. After that comes the branch review, where you tick B296–B299 and B301, which are all in review. Then the chat archive, scanned for tokens, `pytest -m bootstrap`, and the merge.

## Owner

> Gawc

## Claude Code

*ran: Commit step 4*

Step 4 is committed as `ed4b7c0`. It changed only docs, so it has no boot tag. The working tree is clean, and nothing is pushed.

All four steps of `kernel-tree` are done. Five items are waiting in review for you to tick:
- **B296:** `seq`, the kernel's sequence.
- **B297:** `node`, and the reader making nodes.
- **B298:** the front end onto `Node` and `Seq`.
- **B299:** the docs.
- **B301:** a name bound in a pattern can't be an import's unlisted name (fixed).

After your review and ticks come the chat archive (scanned for tokens), then `pytest -m bootstrap` (about 11 minutes), then the merge and the `kernel-tree` tag. Each commit along the way waits for your gawc.

## Owner

> Tick all

## Claude Code

*ran: Tick B296-B299 and B301*

All five are ticked: B296–B299 and B301 are done, with `fixed: kernel-tree, 2026-12-07` and the ticked note. Next is the chat archive, so checking how the script runs:

*ran: Read the archive script's usage and the last archive*

*ran: Read the last archive's header and the script's time options*

*ran: Get commit times around the branch's start*

*ran: Write the two parts of the archive to scratch*

*ran: Generate both parts; check their bounds*

*ran: Scan both parts for tokens; check the ends*

*ran: See how the last archive ended and joined its parts*
