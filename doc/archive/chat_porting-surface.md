*Archived 2026-12-06, from the Claude Code session that built branch `porting-surface`
(2026-12-05 to 2026-12-06; HLD `doc/hl_rqmt/porting_surface.md`, tag `porting-surface`),
by `script/chat_archive.py`, before the merge.* The owner's messages and Claude's
replies, verbatim; each tool call is a one-line marker, and thinking and tool output are
left out. The session had built and merged `interfaces` first (`chat_interfaces.md`);
this starts where the owner asked for the next branch, on `master`, where the HLD was
drafted and accepted, then the branch from its creation to the tick of its tasks. The
session's context was summarized on the way (the harness's, not shown). The two parts,
`master`'s and the branch's, were written by the script one branch at a time and joined.

What came of it: the epic `python_complete.md` done, its exit test checked. Every type
error reported, an operator as a value of any arity, three defects fixed; `Any`, the
collections' own operations, tail calls and a not a number in a structure decided
*lasting* (the last against the plan, its premise found wrong); the runtime under
`src/runtime/py/cdy_rt/`, `py_emit.cdy`, `translator.spellings`; mypy behind the
driver's `--check`; and `doc/porting.md`, its counts tested. Found: [[B286]], [[B288]];
filed: [[B287]].

# porting-surface

*On `master`: the HLD, drafted and accepted.*

## Owner

> Go

## Claude Code

Next is `porting-surface`, the epic's last branch. As with earlier branches, the HLD comes first, drafted on master. Reading the epic's entry for it, its questions and the items it names:

*ran: Find porting-surface in the epic*

*ran: Read the exit test, the porting surface, item 13, the questions and the item table*

The exit test's second condition needs every open item in the S, T and M groups fixed or decided *lasting*. Listing the open backlog to see what's left:

*ran: List the open backlog items*

Of the 62 open items, the exit test's second condition concerns the S, T and M ones. Reading those and the porting-surface items (B97, B125), and counting what's left of `Any`:

*ran: Read the S/T items and the porting items*

*ran: Count the sigs that still use Any*

*ran: Search for Any written as a type in Candy code*

*ran: Count the porting surface's parts*

*ran: Read multi_target's outline and what's Python-specific in shared files*

Two rules to read before proposing anything about B37 and B246:

*ran: Read the tail-call rule and the macro defects' titles*

I have what I need. Writing the draft HLD, `doc/hl_rqmt/porting_surface.md`:

*wrote: `doc/hl_rqmt/porting_surface.md`*

Checking the draft's links and line lengths:

*ran: Check the draft's line lengths and links*

I've drafted the HLD for `porting-surface`, the epic's last branch: `doc/hl_rqmt/porting_surface.md`. It's on master and not committed. The link test passes.

**Where the exit test stands:**
1. **The spec runs on two implementations with the same output:** done since `interpreter`.
2. **No open S, T or M item:** nine are open. The draft proposes fixing five and deciding four as *lasting*.
3. **The porting surface written down:** each built-in has its spec rule, but no single document lists everything a target supplies. Today that's:
   - 23 special forms;
   - 55 `system` sigs, 12 built-in types and 6 interfaces;
   - 40 sigs across `math`, `string` and `map`, and 10 in `translator`, counting `HostFn`;
   - on Python, 104 spellings and 115 runtime functions;
   - 77 entries in the interpreter's table.
4. **Target-only code in its own modules:** mostly true. Python's names remain in shared code: `py-spellings`, `emit.cdy`, and `src/cdy_rt/`, the Python runtime under a name that names no target.

**The plan, in seven steps:**
1. **Fix the defects:** B254 (a template's prelude types aren't qualified), B255 (the "unknown name" message) and B278 (the interpreter's internal error).
2. **Fix two type items:** B134, so translation reports every type error, not just the first; and B266, so an operator as a value takes as many arguments as its type asks.
3. **Decide four as *lasting*, each written into the spec:**
   - B18: `Any` stays as the gradual escape hatch. No built-in uses it, and `read_sexpr.cdy` (B79) gets rewritten.
   - B34: each collection keeps its own operations. A shared `Collection` interface becomes an idea under the kernel (B269).
   - B37: only a self tail call is guaranteed to be a loop.
   - B246: `=` on a structure takes an item as equal to itself, so a list holding `math.NAN` equals itself.
4. **Rename for the target:** `src/cdy_rt/` → `src/cdy_py/`, `emit.cdy` → `py_emit.cdy`, and `py-spellings` → `spellings`. Each needs a bootstrap step of its own.
5. **mypy as an option:** the driver's `--check` runs the target's own checker (B125), and the tests check a spec file's programs in one run (B75).
6. **Write `doc/porting.md`,** with a test that checks its counts against the files.
7. **Docs:** CLAUDE.md, and the epic marked *done* with each exit-test condition checked.

**Five questions:**
1. Should the porting document be `doc/porting.md` (proposed), a spec file, or part of `multi_target.md`?
2. For the nine items, do you agree with the fix/decide split (proposed)? Alternatives: also fix B37 with trampolines, or fix B246 by comparing floats at every depth.
3. Should the three renames happen (proposed)? Or none, with the document naming which files are Python's? Or a directory per target?
4. mypy behind `--check` (proposed), or only when asked, or kept as it is now?
5. Should the P group (Python's own limits) stay, written down in the porting document (proposed)? Or should B113 and B114, the field-name limits, be fixed by mangling?

Answer the questions ("accept all" takes every proposal), and say "gawc" to commit the draft on master, as with `interfaces`.

## Owner

> Is there a clearer way to rename `src/cdy_rt/` for each target language

## Claude Code

Yes. Put the target in the path and leave the package name alone, the way `bin/` already does:

```
bin/py/cdy_translator.py         (already one directory per target)
src/runtime/py/cdy_rt/           the Python runtime: spelling.py, primitives.py
src/runtime/rs/cdy_rt/           later: a Rust crate, the same name
```

**Why this is clearer than `cdy_py`:**
- **One rule, already in use:** `bin/<target>/` and `src/runtime/<target>/`. The directory says which target, and the package says what it is.
- **The name stays target-neutral:** generated code imports `cdy_rt` on every target (`import cdy_rt.primitives` in Python, `use cdy_rt::...` in Rust).
- **Nothing generated changes:** the translator and every generated program still import `cdy_rt`, so there's no bootstrap staging. Renaming the package to `cdy_py` would change every generated program's import and what the translator before reads, so it would need extra bootstrap steps.
- **What does change is plumbing:**
  - `pyproject.toml`'s package path, then a reinstall;
  - `tst/cdy_rt/` → `tst/runtime/py/`;
  - `script/bootstrap.py`'s `old-runtime` staging, which reads the runtime's path. It has to be `src/cdy_rt` for commits before the move and the new path after;
  - the docs.

**Two smaller points in the same spirit:**
- **`src/py_cdy/`** is the Python *driver*, and it reads like a mirror of `cdy_rt`. Its name stays, since it's a host's driver, not a target's. The porting document should say which is which.
- **`emit.cdy`** can't move into a per-target directory: `import` finds a module beside the importing file or in the library, not under a path. So `py_emit.cdy` is still the clearest option there.

If you'd like this, I'll put `src/runtime/py/cdy_rt/` into the draft's layout proposal (Question 3) in place of `cdy_py`, and note that it needs no bootstrap staging.

## Owner

> Looks good

## Claude Code

Putting it into the draft:

*ran: Put the runtime layout into the draft*

The draft now proposes `src/runtime/py/cdy_rt/` in place of `cdy_py`. The link test still passes, and nothing is committed.

What changed in the draft:
- **"The layout":** the tree you approved, with the rule that the directory names the target and the package keeps the same name on every target. It also covers:
  - `tst/cdy_rt/` moving to `tst/runtime/py/`;
  - what the move does touch: `pyproject.toml`, `old-runtime` staging finding the runtime by commit, and the docs;
  - that `src/py_cdy/` stays, as the Python host's driver.
- **"Bootstrap":** the runtime's move needs no staging. Only the `py-spellings` rename needs `old-both` or two steps; `py_emit.cdy` is an ordinary step.
- **Question 3:** this layout is now the proposal. The package rename (`cdy_py`), no renames, and a backend directory per target remain as alternatives.
- **"Goals", "Where things stand" and "Pros and cons":** reworded to match.

The other four questions are unchanged. Answer them ("accept all" takes every proposal), and say "gawc" to commit the draft on master.

## Owner

> Accept all, gawc

## Claude Code

As with `interfaces`: the draft is committed on master, then the branch starts with the HLD accepted and a task filed per step. Looking at how `interfaces`' start commit did it:

*ran: Read the interfaces branch-start commit*

Committing the draft on master first:

*ran: Commit the draft on master and start the branch*

*On branch `porting-surface`, from its first commit.*

## Claude Code

Now the acceptance: the status, each question's answer, a task per step, a note on each item the plan names, and the epic's entry:

*ran: Accept the HLD, file B279-B285, note the items, plan the epic's entry*

Some lines I just wrote run over 90 characters. Rewrapping them:

*ran: Rewrap the long lines*

*ran: Commit the branch's start*

I committed the draft on master (`2cb3dc1`), then started branch `porting-surface` with the HLD accepted (`196766a`). Nothing is pushed.

- **The HLD** (`doc/hl_rqmt/porting_surface.md`) is *accepted* (2026-12-04). Each of the five questions has its answer, as proposed.
- **Seven tasks, B279–B285, one per step:**

  | Task | Step |
  |---|---|
  | B279 | the defects: B254, B255, B278 |
  | B280 | every type error reported (B134); an operator as a value takes as many arguments as its type asks (B266) |
  | B281 | the decisions: B18, B34, B37, B246 *lasting*; B79's test program rewritten; a test that no built-in is typed `Any` |
  | B282 | the layout: `src/runtime/py/cdy_rt/`, `py_emit.cdy`, `translator.spellings` |
  | B283 | the checker as an option, `--check` (B125, B75) |
  | B284 | `doc/porting.md`, with its counts tested |
  | B285 | docs and the exit test, the epic *done* |

- **Notes:** each item the plan names (B18, B34, B37, B79, B75, B125, B134, B246, B254, B255, B266, B278) has a note pointing to its step.
- **The epic:** item 13 in `python_complete.md` has its *Planned* paragraph.

Say "go" to start step 1, the three defects.

## Owner

> Go

## Claude Code

Step 1, the three defects. Reading B254 and B255:

*ran: Read B254 and B255*

*ran: Read module-name and is-prelude-value*

*ran: Qualify a template's prelude types and variants, test a clash*

A macro in a `sig`'s type isn't expanded, which is a separate matter, so that case goes. Putting the type inside a template's `the` instead:

*ran: Test the clash with and without the fix*

*ran: Read the hygiene rule*

*ran: Write the hygiene rule's new case and its example; B254 to review*

B254 is done, and the spec's macros file passes. Next, B255: the message when a file's own `defmacro` calls the file's own function. Reading how a file's own macros are loaded:

*ran: Read load-own-macros*

*ran: Find Elsewhere's uses and analyse-module's signature*

*ran: Read expand's load-own and Pass*

*ran: Read load-own-defs and Reader*

*ran: Find Pass's fields*

*ran: List expand's types*

*ran: Read the Expander's load-own field and kept's uses*

*ran: Find load-own-defs' callers and signature*

*ran: Give a file's defmacros its run-time names for the error, build T1*

The second replacement didn't match because the comment wraps differently, so only the first was applied. Running the rest with the comment's real text:

*ran: Read the comment's exact text*

*ran: Apply the remaining edits, build T1*

*ran: Test the new message and that the other cases still work*

The message is right, and a template's call, an unknown name and a local of the same name all behave as before. Adding the case to `macros.defmacro`'s errors:

*ran: Find macros.defmacro's errors block*

*ran: Read macros.macro-code*

*ran: Spec the new message; B255 to review*

*ran: See the two failures*

Two existing examples expected the old `unknown name` for exactly this case. Updating them to the new message:

*ran: Read the two rows*

Line 57 is the same case as the example I just added, so I'll drop mine and update the two existing rows:

*ran: Update the two rows, drop the duplicate example*

*ran: Check which rules hold the two rows; fix B255's note*

*ran: Point the text at the right rules*

*ran: Look for a Core walker, the interp error, and interpret-ready*

*ran: Read the interp's prim lookup and look for a names walk in check*

*ran: Read order-of and its expression walk*

*ran: Read check's uses walk*

*ran: Report a translator built-in before interpreting, build T1*

A `format` string can't hold an escaped quote. Computing the name outside it:

*ran: Fix the format, rebuild, try the three cases*

*ran: Read the line as it is in the file*

*edited: `src/cdy/interp.cdy`*

*ran: Rebuild T1, try the three cases*

*ran: Skip translator's own code, rebuild, retry*

*ran: Find the interpreter's tests*

*ran: Read test_interp.py*

Adding a test there, and the rule's words in `spec/60-library.md`, where the `translator` built-ins are listed:

*ran: Test B278 and write it into the library rule*

The new test and the link tests pass. Now the step's notes in B279 and the HLD, then `bin` rebuilt and all tests run:

*ran: Note step 1, rebuild bin, run all tests, time it*

*ran: See the failures*

*ran: Read MACRO_BUILTINS*

*ran: Read MACRO_BUILTINS' definition*

*ran: Run programs with fresh-name too, flag only what's missing, rebuild T1*

T1 builds. My test calls the list's `len` on a string, so I'll use `put-line` instead. The spec, B278 and HLD notes also need to say that `fresh-name` runs on the interpreter:

*ran: Fix the test, update the notes, rebuild bin, run everything*

*ran: Lint and type-check the test, check line lengths*

Two of the long lines are mine, where my edits joined text onto an existing line. Rewrapping them, and formatting the test file:

*ran: Rewrap the macros paragraph, format the test*

I'll refill both paragraphs whole rather than patch line by line:

*ran: Refill the two paragraphs and recheck*

The two remaining long lines were there before. A `*Tested in*` note has to stay on one line for the link test, so checking the refill didn't split it:

*ran: Check the Tested-in note's line*

The note is whole on one line, and the link test passes. The refill did split a code span, `` `candy errors` ``, across two lines, so I'll fix that by hand:

*ran: Read the lines around the split span*

*ran: Rejoin the code span and recheck links*

*ran: Rewrap the next line and recheck*

*ran: Read the last two lines of the paragraph*

*ran: Rewrap the last line and recheck*

Step 1 is ready: all three defects are fixed. All 385 tests pass, the bootstrap test gives no warning, and speed is unchanged (1.85 s). Nothing is committed.

- **B254 (a template's prelude types and variants weren't qualified):** a template now writes a prelude type or variant qualified, as it already did prelude values. So a program that defines its own `Some` doesn't change what `Some` means inside an imported macro. Before, that was a type error. There's a new example in `macros.hygiene`.
- **B255 (a `defmacro` calling the file's own function):** the message used to be just `unknown name dbl`. It now reads:
  `dbl is this file's run-time code, which its defmacros can't call while they expand: put it in a macro file (import-macros), or name it in the template`.
  Naming the function inside the template still works. Two spec examples that expected `unknown name` are updated.
- **B278 (a translator built-in on the interpreter was an internal error):** using a `translator` built-in the interpreter lacks is now an error at the use, before the program runs:
  `module-dir: a translator built-in, which runs only on the translator's host, not on the interpreter`.
  - The check is static, like a type error: a use in a function that's never called still counts.
  - My first version also rejected `form.cdy`'s `gensym`, which calls `fresh-name`, and that broke two tests. The interpreter already has `fresh-name` for macro code, so programs now run with that same table, and `gensym` works on both implementations.
  - The spec can't show this error, because a `candy errors` example is checked by translating, and on Python these programs translate fine. So it's tested in `test_interp.py`, and `spec/60-library.md` says so.

B254, B255, B278 and B279 (the step's task) are in `review`, and the HLD has step 1's "As built" note.

Say "gawc" to commit step 1. It gets `boot/134`. Next is step 2: every type error reported (B134), and an operator's arity as a value (B266).

## Owner

> "or name it in the template." B255... Can you expand in this

## Claude Code

There are two different things a macro can do with a function, and the message points at both.

**1. Call it while expanding.** The macro runs `dbl` itself, during translation, and uses the result to build code:

```candy
(sig dbl (Fn (Int) Int))
(defn dbl (n) (* 2 n))
(defmacro m (x) (dbl x))     ; error: dbl runs only when the program runs
```

This can't work. `dbl` is run-time code: it exists only when the program runs, and the macro runs earlier, while the program is being translated. (Here it's also a type error, since a macro gets `Form`s, not `Int`s.) A function a macro calls while expanding has to be macro code itself, so it goes in a macro file:

```candy
;; helpers.cdy, a macro file
(defn twice-form (f) (Lst (List (Sym "*" NOWHERE) (IntLit 2 NOWHERE) f) NOWHERE))
(defmacro m (x) (twice-form x))

;; the program
(import-macros helpers)
(put (m 4))                  ; expands to (* 2 4)
```

**2. Name it in the template.** The macro doesn't run `dbl`; it writes a call to it into the code it produces:

```candy
(sig dbl (Fn (Int) Int))
(defn dbl (n) (* 2 n))
(defmacro m (x) (quasi (dbl (unq x))))
(put (m 4))                  ; expands to (put (dbl 4)), which prints 8
```

`(m 4)` becomes `(dbl 4)` in the program, and `dbl` runs at run time, where it exists. Inside `quasi`, `dbl` is just a name being written, not a call being made.

**Which one you want:**
- Use **the template** if the macro only wants the program to call the function.
- Use **a macro file** if the macro needs the function's result to decide what code to write.

The current message gives the remedies but not the reason behind them. A clearer version:

> `dbl is this file's run-time code, which a defmacro can't run while it expands: write a call to it in the template, (quasi (dbl ...)), to run it with the program; or put it in a macro file (import-macros) to run it while expanding`

Shall I use this wording? It's one string in `core.cdy` and the two spec rows, before the step 1 commit.

## Owner

> Yes, gawc step 1

## Claude Code

*ran: Put in the new wording, rebuild bin, run all tests*

*ran: Commit step 1, check and tag boot/134*

Step 1 is committed as `af7106a` and tagged `boot/134`. It went in with the new wording, which is now in `core.cdy` and the two spec examples:

> `dbl is this file's run-time code, which a defmacro can't run while it expands: write a call to it in the template, (quasi (dbl ...)), to run it with the program; or put it in a macro file (import-macros) to run it while expanding`

All 385 tests passed with it. The bootstrap check passed with no staging, and the working tree is clean. Nothing is pushed.

Next is step 2:
- **B134:** translation reports every type error, not just the first.
- **B266:** an operator used as a value takes as many arguments as its type asks for.

Say "go" for step 2.

## Owner

> Go

## Claude Code

Step 2, starting with B134. The checker already collects its errors in `St`; `type-check` then fails with only the first. First, what it collects today, for errors in two definitions and two in one:

*ran: Read check-program*

*(The context was summarised here; the turns before it are above.)*

## Claude Code

*ran: Read type-check and the error uses*

*ran: Report every collected error, try a program with several*

*ran: Retry with list len*

*ran: Look for cascades*

*ran: Find unification and call checking*

Every type error now gets reported (it was a one-line change); I'm checking the follow-on errors one mistake can cause.

*ran: Read expect and check-args*

*ran: Find a type-variable helper*

*ran: Read prune, resolve-type, and CType*

*ran: Read mark-any*

*ran: Solve a failed unification's open variables as Any, retry*

*ran: Join instance and order errors too, run the spec*

The spec still passes with every error reported. Next: how the spec runner matches an error, so I can add an example with several.

*ran: See how errors match, and where B134 is cited*

*ran: Read the checking spec's head*

*ran: Read the error comparison and an example*

*ran: Add the checking.errors rule with an example*

*ran: See the full message the runner got*

*ran: Use the runner's position form, rerun the spec*

B134 is done: the spec passes with a new `checking.errors` example. Now B266 (an operator as a value takes two arguments).

*ran: Fix type-check's comment, find B266's mentions*

*ran: Read B266, its spec text, and the checker's code*

*ran: Find the callers, and the runtime's operator functions*

*ran: See how operators are spelled*

*ran: Read the operator table and their value functions*

*ran: Find how emit writes an operator value*

*ran: Read emit's operator-value code*

*ran: Read emit-prim-call and the interpreter's +*

The interpreter's `+` already folds over any number of arguments, so only the checker and `emit` change.

*ran: Read check-expr's rest-value cases and Local's shape*

*ran: Type and write n-ary operator values, try them on both*

Both implementations agree, and mypy passes. Checking the Python uses the overflow-checked operation:

*ran: Look at the lambdas written*

Checked. Now the spec: `expr.rest`'s sentence and an example in `expr.operator-values`.

*ran: Read expr.operator-values*

*ran: Spec the n-ary operator value*

Spec passes. Now backlog notes and the HLD's "As built", then rebuild `bin` and run everything.

*ran: Notes, rebuild bin, run all tests, time it*

All 385 pass; speed unchanged. Line lengths and `bootstrap` staging check:

*ran: Check long lines and staging warnings*

*ran: Rewrap the paragraph, check staging and links*

Step 2 is ready: both items are fixed and nothing is committed. All 385 tests pass, the bootstrap test asks for no staging, and translation speed hasn't changed (1.85 s).

**B134 (translation stopped at the first type error):** a translation that fails now prints every type error, one per line, in the order the checker finds them. Instance errors and definition-order errors are all printed too.
- When two types don't fit, whatever neither side had settled is treated as `Any` from then on, so one mistake gives one error. For example, a wrong `++` inside a `fold`'s function used to give three errors (both arguments, then `fold`'s result) and now gives one.
- The order is the order found, not the order in the file. The checker reaches an inner expression before the one around it, so `4:28` can come before `4:23`. I left it that way; sorting by position is a small change if you want it.
- There's a new spec rule, `checking.errors`, with a three-error example. The spec runner already matches an error by "contains", so no existing example changed.

**B266 (an operator as a value took only two arguments):** where the expected type asks for more, an operator takes them, as a user's function with a rest parameter already does:
- `(on3 +)` passes an `(Fn (Int Int Int) Int)`.
- `<` of three is a chained comparison.
- `(the (Fn (String String String) String) ++)` works.
- Asking for one argument is still an error, since an operator takes at least two.

On Python, an operator value of more than two arguments is written as a small lambda that makes the call, using the overflow-checked operations on `Int`. So the runtime didn't change, and the interpreter's operators already took any number. The examples are in `expr.operator-values`, and `expr.rest` drops its *for now*.

B134, B266 and B280 (the step's task) are in `review`, and the HLD has step 2's "As built" note.

Say "gawc" to commit step 2; it gets `boot/135`. Next is step 3, the four items decided *lasting*: B18 (`Any`), B34 (no `Collection` interface), B37 (only self tail calls are loops) and B246 (`=` on a structure holding not a number).

## Owner

> Gawc

## Claude Code

*ran: Commit step 2, check and tag boot/135*

Step 2 is committed as `518496e` and tagged `boot/135`. The bootstrap check passed with no staging needed, and the working tree is clean. Nothing is pushed.

Next is step 3, the four items the HLD decides *lasting*:
- **B18 (`Any`):** stays as the escape hatch for code that can't be typed yet. B79's test program gets rewritten without it, and a new test checks that no built-in is typed `Any`.
- **B34 (no `Collection` interface):** each collection keeps its own operations, and the item becomes an `idea`.
- **B37 (only self tail calls are loops):** stays as it is.
- **B246 (`=` on a structure holding not a number):** `(= (List math.NAN) (List math.NAN))` stays `true`, and the spec now says so.

Say "go" for step 3.

## Owner

> Go

## Claude Code

*ran: Read the step's backlog items*

*ran: Read kept's meaning and the B79 program*

*ran: Find any Any left in the library and test programs*

Only `read_sexpr.cdy` writes `Any` now. Next I'll see how a test can read each built-in's type:

*ran: Read how a test gets the built-ins*

*ran: List the Python tests*

*ran: Find related tests in test_self_host*

*ran: Read the arity test*

Now the B79 rewrite, the no-`Any` test, and the spec's four *lasting* rules. First, what each rule says today:

*ran: Read the four rules*

*ran: Find where the four items are cited*

*ran: Read the B34 and B18 sentences*

*ran: Read each citation's context*

Before writing B246's rule, testing what `=` does with a not-a-number made at run time, which isn't one shared object the way `math.NAN` is:

*ran: Compare NaN in structures on both implementations*

*ran: Try NaNs made by other operations*

A side find: `(math.sin math.INF)` crashes with a Python `ValueError` traceback on both implementations, where IEEE 754 gives not a number. I'll file it. Without `sin`:

*ran: Retry without sin*

*ran: Rewrite read_sexpr.cdy with a sum, run it on both*

Both agree and mypy passes. The deft's raw form is a long line, so I'll show a small form instead:

*ran: Show a small form, write the expected output*

Now the test that no built-in is typed `Any`:

*ran: Add the no-Any test and run it*

*ran: See the failure*

*ran: Fix the field name, run, lint*

Checking the test fails when a built-in is typed `Any`, with a temporary `sig` in T1's copy of `math.cdy`:

*ran: Check the test catches an Any, then restore*

That passed because the tests' T1 is built fresh into its own directory, not from `output/t1`. Instead, the test now checks its walker on a type holding `Any`:

*ran: Test the walker on a type holding Any*

Now the three decisions in the spec, the comments and the backlog:

*ran: Write the decisions into the spec and backlog*

Now filing B286, the `sin` crash. First, how `show` writes not a number:

*ran: See how NaN shows, and a defect's layout*

*ran: Read NaN's shown form and library.math's place*

*ran: File B286 with its repro, check it runs as a strict xfail*

B286 runs as an expected failure on both implementations. Rebuilding `bin` (the `system.cdy` comment changed) and running everything:

*ran: Rebuild bin and run all tests*

The other three decisions and B79 are done, and all tests pass (386, plus the new defect's two expected failures). One thing needs your call before I finish the step.

**B246 (`=` on a structure holding not a number):** the HLD's decision rested on a claim I made that turns out to be wrong. It said both implementations already treat not a number inside a list as equal to itself. In fact Python compares the items by object identity, so the result depends on how the NaN was made:

| Expression | Python | Interpreter |
|---|---|---|
| `(= (List math.NAN) (List math.NAN))` | `true` | `true` |
| `/` by zero, the same | `true` | `true` |
| `(- math.INF math.INF)`, the same | `false` | `false` |

`math.NAN` and the runtime's `/` always hand back Python's one NaN object, so those compare equal. A NaN that Python's own arithmetic makes is a fresh object, so it doesn't. The two implementations agree today, but only because the interpreter hands the comparison to Python too.

The options:
1. **Leave it to the implementation, *lasting*.** The spec would say that whether a structure holding not a number equals another is the implementation's, as recursion depth is for B37 (only self tail calls are loops). It costs nothing, but it isn't a real rule: the answer depends on how the NaN was made.
2. **A NaN in a structure always equals itself.** That is the HLD's rule, made true by having every operation hand back the one NaN. It costs a function call on every `Double` and `Float` `+`, `-` and `*` on Python, which are plain infix operators now.
3. **Compare floats as floats at every depth,** so `(= (List math.NAN) (List math.NAN))` is `false`, matching two bare NaNs. It costs a custom structural `=` on Python, which slows every comparison of lists and records.

I recommend option 1. It's honest about what happens, costs nothing, and a comparison of structures holding NaN is rare. Option 3 is the cleaner rule if you'd rather pay for it.

The rest of the step:
- **B18 (`Any`):** `Any` stays as the escape hatch for code that can't be typed yet; the item is `kept`, and the spec's *for now*s about it now say *lasting*.
- **B79 (the test program typed as `Any`):** `read_sexpr.cdy` reads into a sum, `Sx`, and it was the last code to write `Any`. It runs the same on both implementations and passes mypy.
- **The new test:** `test_no_builtin_is_typed_any` checks no built-in's type holds `Any`. I couldn't plant an `Any` built-in to watch it fail, because the tests build their own T1; it checks its type walker on a made-up type instead.
- **B34 (no `Collection` interface):** each collection keeps its own operations, *lasting*, and the item is now kind `idea`, for the kernel.
- **B37 (only self tail calls are loops):** `kept`; how deep other recursion goes is up to the implementation, *lasting*.
- **B286 (`math.sin` of infinity is a Python error), filed:** `math.sin`, `math.cos` and `math.tan` of an infinity crash with a Python traceback on both implementations, where IEEE 754 gives not a number. I found it while testing B246. Its repro runs as an expected failure; it isn't fixed in this step.

`CLAUDE.md`'s line about each collection's own operations also says *lasting* now.

Say 1, 2 or 3 for B246, and I'll finish the step for "gawc".

## Owner

> 1, gawc

## Claude Code

*ran: Write B246's decision; check spec, links, line lengths*

*ran: Rewrap B79's note, recheck, status*

*ran: Commit step 3, check and tag boot/136*

Step 3 is committed as `cf6c09b` and tagged `boot/136`; the bootstrap check passed with no staging. Nothing is pushed.

B246 went in as option 1. The spec's `expr.equality` now says that in a list, tuple, map or record, whether a not-a-number item equals another is the implementation's, *lasting*. It also says what Python does: `math.NAN` and the NaN from `/` compare equal inside a structure, and one made by `(- math.INF math.INF)` doesn't. B246's note records the wrong premise and your choice, and the HLD's "As built" for step 3 says the answer went the other way from the proposal.

The full tests ran before that last edit to the spec wording; I re-ran that spec file and the link and backlog tests after it, and they pass.

Step 4 is next, the layout:
- `src/cdy_rt/` moves to `src/runtime/py/cdy_rt/`, with its tests and `pyproject.toml`, then a reinstall.
- `emit.cdy` becomes `py_emit.cdy`.
- `translator.py-spellings` becomes `translator.spellings`. That one is staged, probably over two bootstrap steps as `interfaces` step 5 was.

Say "go" for step 4.

## Owner

> Go

## Claude Code

Step 4 goes in three parts, each its own commit: the runtime's move, `emit.cdy`'s rename, then `py-spellings`'. First, everything that names `src/cdy_rt` or `tst/cdy_rt`:

*ran: Find references to the runtime's path*

*ran: Read pyproject, bootstrap's old-runtime staging, its test*

*ran: Find how bootstrap puts the runtime on the path*

*ran: Find other runtime path uses*

Doing the move and the plumbing:

*ran: Move the runtime and its tests*

*ran: Give bootstrap the runtime's path by commit; repoint packaging*

*ran: Reinstall the runtime from its new place*

Now the comments and docs that name the path. Old HLDs and closed backlog items stay as history; open items' `where:` lines and the living docs change:

*ran: List live backlog items that name the old path*

*ran: Repoint where lines, spec and comments; list doc mentions*

*ran: Repoint CLAUDE.md and README; run the checkers*

*ran: See pylint's message*

From step 3's test. Renaming the local:

*ran: Fix pylint, rebuild bin, run all tests*

All pass, the runtime's tests included. Last checks for 4a: any path left in the runtime's own files, then the HLD note:

*ran: Check for leftover old paths*

*ran: Note 4a in the HLD and B282*

Part 4a, the runtime's move, is ready. I haven't committed it; I staged the files so the moves show as renames.

- **What moved:** `src/cdy_rt/` is now `src/runtime/py/cdy_rt/`, and its tests went from `tst/cdy_rt/` to `tst/runtime/py/`. The package is still named `cdy_rt`, so the translator and every program it writes are unchanged.
- **Packaging:** `pyproject.toml` points at the new directory, and ruff's first-party path follows. I reinstalled the runtime, and `cdy_rt` now loads from the new place.
- **Bootstrap:** `bootstrap.py` looks up where a commit keeps its runtime, `src/runtime/py` or the old `src`. This covers a step's own build and the `old-runtime` staging, so the older `boot/NN` steps still check. `test_bootstrap.py` does the same.
- **Docs:** open backlog items' `where:` lines, the living docs and the library's comments give the new path. Closed items and older HLDs keep the old one, as history.

All 386 tests pass (the runtime's 264 included), along with mypy, pyright, ruff and pylint. Pylint caught a name clash in step 3's new test, which I fixed.

The library copies in `bin` changed (comments only), so this commit gets `boot/137`. Its `--step` check will also be the first real run of the new runtime lookup.

Say "gawc" to commit 4a. Then 4b renames `emit.cdy` to `py_emit.cdy`.

## Owner

> Gawc

## Claude Code

*ran: Commit 4a, check and tag boot/137*

4a is committed as `aadc866` and tagged `boot/137`; its step check passed using the new path. To confirm older steps still find the old path, re-checking `boot/136`:

*ran: Recheck an old ordinary step and an old-library staged one*

*ran: Recheck the old-both staged step*

Old steps, including the staged `boot/131`, still check. Now 4b, `emit.cdy` to `py_emit.cdy`. What names the module:

*ran: Find uses of the emit module*

*ran: Read each Python use*

*ran: See where self_host reaches emit by name*

Only T1 is reached through `emit__py_global_name`, never `bin`, so there's no bootstrap issue. Renaming:

*ran: Rename the module and its uses*

*ran: See the remaining mentions*

*ran: Update CLAUDE.md, the spelling comment, multi_target, list items*

*ran: Repoint the live items' where lines, build T1*

T1 builds. Rebuilding `bin` and running everything:

*ran: Rebuild bin, run all tests, check the Python names*

*ran: Note 4b; recheck; stage*

Part 4b, renaming `emit.cdy` to `py_emit.cdy`, is ready and staged but not committed.

- **What it changes:** `cdyc.cdy` and `expand.cdy` now `(import py_emit)`. In the generated translator its names are written `py_emit__x`, and the tests reach it as `py_emit.py-mangle` and so on.
- **The one Python lookup by name:** `self_host.py`'s `candy` helper finds a translator's names through `py_emit__py_global_name`. Only the tests use it, and always on T1, which is built from the new source, so the bootstrap isn't affected.
- **Docs:** `CLAUDE.md`, `multi_target.md`, the runtime's comment, and the `where:` lines of the 14 live backlog items that named it. Messages such as `internal error: emit:` keep the word, since `emit` is still the name of that stage.

All 386 tests pass, and the bootstrap test asks for no staging. `bin`'s translator changed, so this commit gets `boot/138`.

Say "gawc" to commit 4b. Then comes 4c, renaming `translator.py-spellings` to `translator.spellings`. That's the staged one, since `bin` reads the built-in by its old name.

## Owner

> Gawc

## Claude Code

*ran: Commit 4b, check and tag boot/138*

4b is committed as `ba3496c` and tagged `boot/138`. Now 4c. Where `py-spellings` appears:

*ran: Find py-spellings' uses*

`bin`'s code spells it as the runtime's `SPELLINGS` value, which doesn't change, so renaming the key and the `sig` together may need no staging. Trying:

*ran: Rename the built-in, build T1 with bin*

*ran: Build T1 with the old runtime; read the bin-from-T1 helper*

*ran: Copy the new library into bin, build T1, rebuild bin from it*

No staging needed after all. Checking the ordinary rebuild reproduces `bin`, then all tests:

*ran: Rebuild bin the normal way, compare, run all tests*

Now the docs and the HLD note, which predicted staging:

*ran: See CLAUDE.md's mentions*

*ran: Docs and notes for 4c; stage*

Part 4c, renaming `translator.py-spellings` to `translator.spellings`, is ready and staged but not committed. With it, step 4 (B282) is done and in `review`.

- **What changed:** the `sig` in `translator.cdy`, its key in `spelling.py`, the three places the translator reads it, one test, and the docs.
- **No bootstrap staging after all.** The HLD expected staging, but `bin`'s code reads the runtime's `SPELLINGS` by its Python name, which hasn't changed. A bootstrap step runs the previous translator with that step's own library and runtime, and those two agree.
- **The local rebuild:** the first failure came only from building with `bin`'s old library copy. Copying the new library beside `bin` first fixed it, and a normal `self_host.py` rebuild then reproduced the same `bin` byte for byte.
- **`bin`:** the generated translator didn't change at all; only `bin`'s copy of `translator.cdy` did. So this commit gets `boot/139`.

All 386 tests pass, the bootstrap test included, with no staging warning. The HLD's "As built" for 4c says why no staging was needed.

Say "gawc" to commit 4c. Then comes step 5: `--check`, which runs mypy on what the translator wrote (B125 and B75).

## Owner

> How many "scripts" are there right now?

## Claude Code

*ran: List the scripts*

The repo's `script/` directory has four, 935 lines in all:

- `bootstrap.py` checks the bootstrap chain (the `boot/NN` steps, staging, `--step`, `--tag`).
- `backlog.py` writes `backlog/README.md`, the backlog's index.
- `doc_links.py` reads the docs' fences, ids and `[[links]]`, for `test_doc_links.py`.
- `chat_archive.py` writes a branch's chat from a session transcript into `doc/archive/`.

My own scratch directory (`$CLAUDE_JOB_DIR/tmp`, outside the repo) also has six helpers I wrote along the way:

- `bin_from_t1.py`, used when a step needs a staged build, most recently checked in 4c.
- `count_ops.py`, `d2.py`, `d3.py`, `depth.py` and `rewrite_constraints.py`, one-off probes and rewrites from earlier branches.

`bin4c.py` sits there too, but it's a copy of the 4c translator I kept to compare against, not a script.

Did you mean something else by "scripts", such as the `src/py_cdy` drivers or the Candy test programs?

## Owner

> So `self_host.py` isn't one?

## Claude Code

It is, by what it does: you run it directly (`python src/py_cdy/self_host.py`) to rebuild `bin`. I left it out because it lives in `src/py_cdy/`, not `script/`, so I counted by directory rather than by use.

Counting everything you run directly, there are six:

| File | What it does |
|---|---|
| `src/py_cdy/main.py` | translates a file, and `--run` or `--interpret` runs it |
| `src/py_cdy/self_host.py` | builds T1 and T2, checks the fixpoint, rebuilds `bin` |
| `script/bootstrap.py` | checks the bootstrap chain |
| `script/backlog.py` | writes the backlog's index |
| `script/doc_links.py` | reads the docs' links, for the tests |
| `script/chat_archive.py` | archives a branch's chat |

The split follows a rule: `src/py_cdy/` is the Python host's driver, the code that runs the translator, while `script/` holds the repo's own tooling. The porting HLD keeps that: `src/py_cdy/` stays as the host's driver, and the porting document will say which is which.

`self_host.py` is also a library. The tests import it (`build_t1`, `candy`), and so does `bootstrap.py`, through each step's own checkout, so it isn't only something you run.

## Owner

> So, for `porting-surface` how are we accounting for these

## Claude Code

*ran: Size the scripts and find their Python-target ties*

Mostly they aren't accounted for. The HLD says only that `src/py_cdy/` is the Python host's driver, keeps its name, and that the porting document will say which is which. The three repo tools in `script/` aren't mentioned at all. Here's where each one sits:

**The host's driver, rewritten for each host.** A host is what the translator itself runs on (Python today); a target is what it writes. These matter only if the translator ever runs as something other than Python.
- `main.py` (79 lines) is a thin wrapper. The real driver is already Candy, `cdyc.cdy`'s `main`. `main.py` only picks a translator (`bin` or T1), chooses the output path, and runs the result.
- `self_host.py` (140 lines) is the Python host's build: T1, T2, the fixpoint and the copy into `bin/py`. It also runs `mypy --strict` on T2, which belongs to the Python target, not the host. Step 5 moves mypy behind `--check`, so `self_host.py` should call that instead of mypy directly. The HLD doesn't say this, and I'd add it to step 5.

**Tied to the one target.**
- `bootstrap.py` (355 lines) hard-codes `bin/py/cdy_translator.py`, and since 4a the runtime's paths too. Its chain is the Python translator's history. A second target that ships its own `bin/rs/` translator would need a chain of its own, or this script taught about targets. Neither is decided.

**Repo tooling, outside the porting surface.**
- `backlog.py`, `doc_links.py` and `chat_archive.py` (580 lines) are about the process: the backlog, the docs' links, the chat archive. They'd be the same whatever Candy targets, and Python is just the language they happen to be written in.
- One overlap: `doc_links.py` will check the porting document's counts in step 6.

**What I'd do:**
1. Give the porting document (step 6) a section on tools, sorting these six into the three groups above. Then it is accounted for, and "small" covers the host side too.
2. Add `self_host.py` and the tests calling `--check` to step 5.
3. File an idea for `bootstrap.py` with more than one target: one chain per `bin/<target>/`. It isn't needed until Rust exists.

The alternative is to move `main.py`'s path and run logic into `cdyc.cdy`, so a new host's driver shrinks to almost nothing. That's real work for a host that doesn't exist yet, so I'd leave it to the Rust epic.

Shall I add 1 and 2 to the HLD's steps and file 3? I'd do it as part of 4c's commit, or after it, as you prefer.

## Owner

> Yes

## Claude Code

*ran: Read the step 5 and 6 tasks*

*ran: Add the two steps' additions to the HLD and tasks; file B287*

I've made all three changes and staged them with 4c, so they'll go in that commit.

- **Step 5 (B283, the checker as an option):** `self_host.py` will check T2 through `--check` instead of calling mypy itself, so the host's build doesn't name the target's checker. The task's `where:` now lists `self_host.py`.
- **Step 6 (B284, the porting document):** the document gets a section on the tools, sorting the six scripts into three groups:
  - the host's driver, which a new host writes for itself: `main.py` and `self_host.py`;
  - the Python target's: `bootstrap.py`, whose chain is `bin/py`'s;
  - the repository's own, outside the surface: `backlog.py`, `doc_links.py` and `chat_archive.py`.
- **B287 (the bootstrap chain is one target's), filed** as a low-priority idea: one chain per `bin/<target>/`, with its own tags such as `boot/rs/NN`. It isn't needed until a second target ships a checked-in translator of its own.

The HLD's steps 5 and 6 each carry an "Added (2026-12-05, the owner)" note saying what changed. The backlog and link tests pass. Next id: B288.

Say "gawc" to commit 4c with these; it gets `boot/139`.

## Owner

> Gawc

## Claude Code

*ran: Commit 4c, check and tag boot/139*

4c is committed as `bbd34b7` and tagged `boot/139`. Its bootstrap check passed with no staging, which confirms what we found: a step's own library and runtime agree. That finishes step 4 (B282). Nothing is pushed.

Next is step 5 (B283, the checker as an option):
- The driver gets `--check`, which runs mypy on what it wrote, and `main.py` passes it through.
- The tests call it instead of mypy by hand, with one run per spec file (B75).
- `self_host.py` checks T2 through it too.

Say "go" for step 5.

## Owner

> Go

## Claude Code

Step 5 starts with what the driver, `main.py` and the tests do today, and B75 and B125:

*ran: Read B75, B125 and the driver's main*

*ran: Read main.py and the tests' mypy calls*

*ran: See the translator's built-ins and their primitives*

*ran: Read the translator spellings and nearby primitives*

*ran: Add the target-check hook: runtime, spelling, declaration*

*ran: See how cdyc reaches translator built-ins*

Now the driver:

*ran: Give the driver --check and check-outputs, build T1*

As in 4c, `bin` needs the new library beside it. Also, `cdyc.cdy` doesn't import `string` yet:

*ran: Build T1, try --check*

Both pass. A failing case needs a program Candy's checker accepts and mypy doesn't; B184 (a `fold` from a literal empty list fails mypy) is one:

*ran: Try --check on a program mypy rejects*

*ran: Try B184's own program*

`--check` catches it and exits 1. Next, `main.py` and `self_host.py`:

*ran: Read self_host.py*

*ran: Route self_host's and main.py's check through check-outputs*

Now the tests. Their mypy calls:

*ran: Read test_self_host's mypy tests*

*ran: Read test_spec's mypy test*

I'm making the tests call `check_outputs` and checking the test programs in one run (B75). Each program's file needs a distinct, valid module name for a combined mypy run:

*ran: Route the tests' checks through check-outputs; batch the programs*

Now tests for `--check` itself, in the driver and in `main.py`:

*ran: Read test_main and the driver's tests*

*ran: Add the check tests, rebuild bin, run them*

Both pass. The full run, timed against step 4's 102 s:

*ran: Run all tests and the checkers*

Two failures, and the run took 240 s instead of about 100. Looking at both:

*ran: See the failures and pylint's message*

*ran: Read test_long_cond*

*ran: Look for who raised the recursion limit*

*ran: Check whether mypy's api raises the limit*

*ran: Translate a 150-clause cond with the driver, before and after*

*ran: Check the working tree after the stash round trip*

All twelve files are intact. B13 (a long `cond` as a value) may be this same problem:

*ran: Read B13*

*ran: Find how many clauses the driver manages*

*ran: Give test_long_cond its limit explicitly, run it*

Now B288, and pylint's three complaints: `main.py` has one return too many, and two long lines in the tests.

*ran: File B288; fix pylint's complaints*

*ran: See how ruff wrote the line*

*ran: Share the program as a constant; recheck pylint*

The `main.py` part of that script never ran, since it stopped at the earlier mismatch. Running it now:

*ran: Split main.py's check out; run the checkers and all tests, timed*

All pass, in 97 s, a little faster than before thanks to the single mypy run for the test programs. Pylint still counts seven returns in `main`, so the last two become one:

*ran: Fold the last returns, recheck pylint*

*ran: Merge the check and run returns; recheck*

Now the docs. Where mypy and the driver's usage are described:

*ran: Find the docs that describe mypy and usage*

*ran: Read each passage to update*

*ran: Update spec, READMEs, CLAUDE.md, HLD and backlog for step 5*

Spec, links and backlog pass. A line-length check and the status:

*ran: Check line lengths, stage, status*

Step 5 (B283) is ready and staged but not committed. All 372 tests pass in 97 s, a bit faster than before; there are 14 fewer because the 17 per-program mypy tests are now one. mypy, pyright, ruff and pylint are clean.

**The hook:** one new translator built-in, `translator.target-check`. It runs the target's own checker on the files the translator wrote and returns `""` or the checker's report.
- On Python, the runtime runs `python -m mypy --strict` as a separate process, so the runtime still imports only the standard library.
- Adding the built-in needed no bootstrap staging, for the same reason as 4c.

**Who uses it:**
- **The driver:** `cdy_translator.py --check FILE.cdy [OUT.py]` translates, then checks, printing the report and exiting 1 if mypy fails. On B184's program (a fold from a literal empty list), it reports the `[arg-type]` error.
- **`main.py`:** `--check`; a failure stops it before `--run`.
- **`self_host.py`:** checks T2 through the translator's own `check-outputs`, so it no longer imports mypy.
- **The tests:** T1, T2, the spec examples and the test programs all go through `check-outputs`. The test programs are now checked in one run (B75), and a failure names `pNN_NAME.py`.

**Found: B288 (a `cond` of about 130 clauses overflows the stack).** Two tests failed when mypy moved out of pytest's process. mypy's API had been raising Python's recursion limit from 1,000 to 16,384 for the whole session, and leaving it raised. That hid a defect that was already there: translating a `cond` of about 130 clauses overflows the translator's stack. The checked-in translator manages 120 and fails at 150, from the command line too. I filed it as low priority, and `test_long_cond` now raises the limit itself, with a comment linking B288.

**Docs:** `types.checking` now says a target may have its own checker, run on `--check`, *lasting*. The READMEs and `CLAUDE.md` show the flag. B125 (the target's checker as an option) and B75 (mypy one program at a time) are in `review`, and the HLD has the "As built" note.

Say "gawc" to commit step 5; it gets `boot/140`. Step 6 is next: the porting document, `doc/porting.md`, with its counts tested and the tools section.

## Owner

> "translating a cond".... Where? Expanding the `cond` in the interpreter?

## Claude Code

I don't know yet; the message was only `stack overflow`. Checking with the traceback:

*ran: Count which functions fill the overflowing stack*

*ran: Correct B288, the HLD note and the test comment*

I've corrected B288's text and `where:` line, the HLD's note and the test's comment, so they say analysis rather than translation. All are staged with step 5.

The fix B288 now proposes: each pass loops over a chain of `else`s, or the driver raises Python's limit. I haven't looked at whether expanding a `cond` (the macro run on the interpreter, once per clause) also gets deep with longer chains. It got through 150 clauses, so it isn't the first limit.

Say "gawc" to commit step 5.

## Owner

> "each nested if costs about seven Python frames" stop this happens in python.... Regardless of our translated python code?

## Claude Code

No, Python only sets the limit. The seven frames come from our code: the translator's own Candy, translated one function to one Python function.

**What's ours:**
- **The recursion is in the Candy source.** `analyse-expr` walks a form tree recursively, as any recursive-descent analyser does, and a 150-deep `if` chain is a 150-deep tree. Any target would recurse as deep.
- **The seven frames per level are how that Candy is written.** Six are our Candy functions: `analyse-expr` → `analyse-list` → `analyse-special` → `an-if` → `analyse-all` → the `fn` passed to `map-acc`. The seventh is the runtime's `list_map_acc`, which calls that `fn`. `emit` writes each Candy function as one Python function and inlines nothing, so every call is a frame.

**What's Python's:**
- **The limit is 1,000 frames by default,** counted in calls, not bytes. A Rust build of the same translator would have about 8 MB of stack on its main thread, so the same chain would go far deeper there.

**Each can change, independently:**
1. **The Candy:** walk a chain of `else`s in a loop, so the depth stays flat. Calling the analyser directly instead of through `analyse-all` and `map-acc` would also save frames per level. That's B288's fix as written.
2. **The Python we write:** `emit` could inline `map-acc` as a loop instead of calling the runtime with a lambda, saving two frames per level everywhere. That costs effort in `emit` and helps only Python.
3. **The host:** the driver raises Python's limit, as `bootstrap.py` already does (20,000) and as `test_long_cond` now does. On Python 3.12 and later, calls between Python functions don't use the C stack, so a high limit is safe. It's one line in the runtime's `run_main`, but it would change how deep any translated program can recurse, which the spec gives as about 1,000 calls ([[expr.tail-calls]]).

So the overflow comes from our translator's recursion depth, how many frames our Candy spends per level, and Python's low default, all three together. For B288 I'd do 1. It's the honest fix and it carries to other targets. Shall I note this breakdown in B288 before the commit?

## Owner

> The seven frames per level are how that Candy is written. Six are our Candy.... This was what I was looking for

## Claude Code

I'll put that point in B288 so the item says where the cost comes from:

*ran: Note the frames' source in B288*

I've added a note to B288 (a long `cond` overflows the stack) saying where the cost comes from, staged with step 5. The seven frames per level are how the translator's own Candy is written: six of its functions, plus the runtime's `list_map_acc` calling the `fn` given to `map-acc`. Python only sets the limit. So the fix belongs in the Candy: loop down a chain of `else`s, and spend fewer calls per level.

Say "gawc" to commit step 5; it gets `boot/140`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 5, check and tag boot/140*

Step 5 is committed as `4ef697d` and tagged `boot/140`. Its bootstrap check passed with no staging, and the working tree is clean. Nothing is pushed.

Step 6 (B284) is next, the porting document `doc/porting.md`:
- **For a target:** the special forms its backend writes and the built-ins its runtime gives, each with its spec rule, and how the Python target does each.
- **For a host:** what the translator itself needs, the interpreter's table, and the optional checker (`translator.target-check`).
- **The tools:** the six scripts, sorted into the host's driver, the Python target's, and the repository's own.
- **The Python target's own limits,** the P group.
- **The counts,** checked by `test_doc_links.py` so they can't drift.

Say "go" for step 6.

## Owner

> Go

## Claude Code

Step 6 starts with the counts as they stand:

*ran: Count each part of the porting surface*

*ran: Count bodiless sigs; find the P group*

*ran: Read the groups and the P items' states*

*ran: List Core's node kinds and the special forms*

*ran: See which docs the link tests read*

Tracked documents get their links checked, so `doc/porting.md` will be once it's added. Writing it:

*wrote: `doc/porting.md`*

*ran: Check each linked id exists*

*ran: List the ids nearby*

*ran: Point at existing ids; run the link tests*

The links pass. Checking the document's claims about each module's Candy:

*ran: List each module's Candy definitions*

*ran: Correct the modules' rows*

Now the counts test, in `test_doc_links.py`. It reads each row of the document's table and counts the same thing from the files:

*ran: Read test_doc_links' head*

*ran: Add test_porting_counts and run it*

Two fixes: the type pattern misses `(deft (Map k v))`, and Core's sums are Python `type` aliases, whose union is `__value__`:

*ran: Fix the type count and the unions; run and lint*

The `len(...)` around each call stayed:

*ran: Drop the extra len, recheck everything*

The counts all match. Checking the test fails on a wrong count, with a temporary edit:

*ran: Break a count, see the test fail, restore*

Now the HLD note and B284, then a line-length check and the full tests:

*ran: Note step 6, check lines, run all tests*

One claim I made in that HLD note isn't verified: what added the two runtime functions since the draft. Rewording it to just the numbers:

*ran: Reword the note; stage*

Step 6 (B284) is ready and staged but not committed. The new reference is `doc/porting.md`:

1. **A target's backend:** what it reads is Core after `elaborate`. A table maps each Core node to the special forms it comes from, and lists the forms that leave nothing to write (`sig`, `import`, `defmacro`, `interface` and the others). It also names the spec rules a backend must keep: `=`, overflow, floats, self tail calls, `main`.
2. **The runtime:** what each declaration module asks a target to give, and the Candy each gets for free. The built-in interfaces need nothing extra, since `elaborate` writes their dictionaries.
3. **A checker of its own,** optional: `translator.target-check`.
4. **What only one target has:** a declaration module of its own. Python has none.
5. **A host's built-ins:** `translator.cdy`'s nine, each with what it's for.
6. **The driver and the six scripts,** each marked as the host's, the Python target's or the repository's.
7. **The Python target's own limits,** the P group:
   - two a program can see: a field can't start with `_` (B113) or be named like a tuple method (B114);
   - six it can't: records are `NamedTuple`s (B29), `match` is an `isinstance` chain (B55) on a temporary (B56), the translator's Python is plain (B57), its strings are close to `repr` (B74), and its reserved words are Python 3.14's (B76);
   - what the spec leaves to an implementation.

**The counts:** fifteen numbers, each checked by a new test, `test_porting_counts`. I made a count wrong on purpose, saw it fail, then restored it.
- The declaration modules' counts come from their files.
- Core's node kinds are read from T1's sums.
- The runtime's numbers come from `cdy_rt`, and the interpreter's table from T1.

Since the HLD's draft table, the runtime has grown to 105 spellings (from 104) and 117 functions (from 115), `target-check` among them.

All 373 tests pass, the doc's links included, and so do the linters. B284 is in `review`, and the HLD has its "As built" note.

Say "gawc" to commit step 6. Nothing under `bin/` changed, so it gets no boot tag. Step 7 is last:
- `CLAUDE.md`, including a pointer to `doc/porting.md`;
- the epic's HLD marked *done*, each exit condition checked, with "Looking back";
- then review, the chat archive and the merge.

## Owner

> "the counts"... What is this

## Claude Code

It's the last section of `doc/porting.md`: a table of how big each part of the porting surface is today, one number per row. It comes from the HLD's first goal, "the counts above, checked by a test so they can't drift", which serves the epic's exit condition 3: the porting surface is written down, specified and *small*. "Small" needs a number to be checkable.

**What the rows mean:**

| Rows | What they measure |
|---|---|
| special forms (23) | the forms a backend has to understand at all |
| `system` (55 built-ins, 12 types, 6 interfaces), `math` (6), `string` (17), `map` (7) | the built-ins a new target's runtime must give, each with its spec rule |
| `translator` (9 built-ins, 1 type) | what a new host must give the translator |
| Core (15 expressions, 5 patterns, 8 top-level forms) | the node kinds a backend's code reads |
| Python spellings (105), runtime functions (117) | how big the Python target's answer to all that is |
| interpreter table (77) | how many built-ins the interpreter implements itself |

**Why a test checks them:** a written count goes stale the first time someone adds a built-in. `test_porting_counts` counts each row from the files, so adding a `sig` to `string.cdy` without updating the table fails the tests. That holds the document to what the code is, and makes growth in the surface a visible change.

**Its limits:**
- The rows count declarations, not effort. `string`'s 17 are one-liners on most hosts, while `show` or `=` are real work.
- The last three rows aren't what a new target supplies. They're the Python target's size and the interpreter's, there for comparison.
- Of Core's 8 top-level forms, a backend sees only 5; `elaborate` removes the other 3. The table counts the sum's variants, and the text above it says which ones a backend gets.

If you'd rather the table hold only what a target or host supplies, I can drop the Python and interpreter rows, or move them to a second "the Python target's size" table. I'd keep them, moved to that second table, so the comparison stays but nobody reads 117 as "what you must write".

## Owner

> Looks good, gawc step 6

## Claude Code

*ran: Commit step 6*

Step 6 is committed as `fa6145d`, with no boot tag since nothing under `bin/` changed. The working tree is clean, and nothing is pushed.

I committed the counts table as it was, with the Python and interpreter rows still in it. If your "looks good" meant yes to moving those three rows into a separate table, that's a small change; I can make it in step 7.

Step 7 (B285) is last:
- **`CLAUDE.md`:** the `porting-surface` branch's summary, a pointer to `doc/porting.md`, `--check`, and the new paths.
- **The epic's HLD** (`python_complete.md`): status *done*, each of the four exit conditions checked against what's there, and "Looking back" over the epic's thirteen branches.
- **Then your review:** tick, archive the chat (scrubbed for tokens), merge into master after `pytest -m bootstrap`, and tag `porting-surface`.

Say "go" for step 7.

## Owner

> Go

## Claude Code

Step 7 starts with checking exit condition 2 against the backlog itself: every S, T or M item in the epic's triage table has to be done, dropped, kept or an idea.

*ran: List S, T and M items not yet closed*

*ran: Read the epic HLD's status, goals and outline*

*ran: Read the branches' end and the steps; find a Looking back model*

*ran: Read interfaces' Looking back; list the epic's tags and dates*

*ran: Count backlog states and kinds*

*ran: List the open leaks, defects and tasks, and the review items*

*ran: Find CLAUDE.md's places to update*

*ran: Read the driver and runtime lines*

*ran: Update CLAUDE.md's driver, runtime, history; find stale claims*

*ran: Fix the stale claims; list CLAUDE.md's remaining for-nows*

`CLAUDE.md` is done; the remaining *for now*s are items still open (B12, B132, B138). Now the two HLDs:

*ran: Mark the epic done: status, branch note, exit test, Looking back*

Checking two claims in that "Looking back" against the record: the number of staged steps, and what the interpreter found:

*ran: Count staged steps; read the interpreter's Looking back*

Both claims need correcting: twelve steps were staged, and the interpreter found only two differences, both about recursion depth. Fixing those lines:

*ran: Correct the claims; this branch's HLD done with Looking back; B285 to review*

*ran: Check the epic HLD's status lines*

The long lines in the epic HLD were already there. One is mine, in `porting_surface.md`'s status line; rewrapping it:

*ran: Rewrap the status paragraph*

Rewrapped. Every change in this step is to docs, and the link and backlog tests pass:

*ran: Recheck docs and backlog; stage*

Step 7 (B285) is ready and staged but not committed. With it, the epic is marked done.

**The epic's HLD** (`python_complete.md`) is now *done* (2026-12-05). Each exit condition is checked in "Steps":
1. **The spec on two implementations, with the same output:** met since `interpreter`.
2. **No open item in the S, T or M groups:** every item in the triage is done, dropped or kept, except B34, which is now an idea. B134, B254, B255, B266 and B278, filed after the triage, are fixed. What's open is the P group (Python's backend), defects, the translator's own items, and ideas.
   - B286 (`math.sin` of infinity is a Python error) is Python showing through, so I've noted it's filed as a defect rather than an undecided rule. Say if you'd rather count it against this condition.
3. **The porting surface written down, specified and small:** `doc/porting.md`, with its counts tested.
4. **What one target has, in its own files:** the runtime and `py_emit.cdy` are Python's, and the shared code names no Python. Whether `lower.cdy`'s IR suits a second target is untried, and I say so.

It also has a done note for `porting-surface` and a "Looking back" over the epic: sixteen branches in five weeks, 140 bootstrap steps (twelve staged), and the lessons for the Rust epic.

**This branch's HLD** (`porting_surface.md`) is *done*, with step 7's "As built" and its own "Looking back":
- check a plan's premise before building on it (B246);
- staging depends on which library and runtime meet, not on what changed;
- running a tool in-process shares its state (B288);
- counts in a document drift unless a test reads them.

**`CLAUDE.md`** now has:
- the branch's summary and the epic marked done;
- a pointer to `doc/porting.md`;
- `--check`;
- the runtime under `src/runtime/<target>/`;
- three stale claims fixed: the first type error only (B134), mypy as a second check (B125), and an operator value's two arguments (B266).

I checked two of my own "Looking back" claims against the record and corrected both: twelve steps were staged, not "a handful", and the interpreter found only two differences, both about recursion depth.

Say "gawc" to commit step 7; it gets no boot tag, since nothing under `bin/` changed. Then it's your review: tick the items in `review`, archive the chat, run `pytest -m bootstrap`, merge, and tag `porting-surface`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 7, list the branch's commits*

Step 7 is committed as `844692b`. The branch now has all seven steps, ten commits from its start, and the working tree is clean. Nothing is pushed. Master also has the HLD draft commit (`2cb3dc1`), not pushed either.

What's left for the branch, as last time:
- **Review:** 14 items are in `review`: the seven step tasks (B279–B285) and B75, B79, B125, B134, B254, B255 and B266. Say "tick" (or "tick all") and I'll mark them done.
- **The chat archive:** this branch's chat into `doc/archive/chat_porting-surface.md`, scrubbed for tokens, with you told what was found.
- **The merge:** `pytest -m bootstrap` first (about 11 minutes), then the merge into master on your "gawc", and the annotated tag `porting-surface`.
- **Push:** only when you say "push".

## Owner

> Let's review the 14 real quick

## Claude Code

There are 15, not 14: B285 went to `review` with step 7, and my list last time left out B278. Here they are, eight that change Candy and seven step tasks.

**Fixes**

| Item | What changed | How it's checked |
|---|---|---|
| B254 (a template's prelude types and variants aren't qualified) | a template writes them qualified (`prelude.Some`), so a file's own `Some` can't change it | a run example in `macros.hygiene` |
| B255 (a `defmacro` calling its own file's function) | the error says why, and what to do instead: name it in the template, or move it to a macro file | two spec rows that used to expect `unknown name` |
| B278 (a translator built-in on the interpreter) | an error at the use, before the program runs, not an internal error; `fresh-name` runs, for `gensym` | `test_translator_builtin_not_interpreted` (a spec example can't, since it would translate fine) |
| B134 (only the first type error) | every type error, one per line, in the order found; a mistake reported once | `checking.errors`, a three-error example |
| B266 (an operator value took two arguments) | an operator value takes as many as the expected type asks; on Python, a lambda | `expr.operator-values` examples, on both implementations and mypy |
| B79 (the test program typed as `Any`) | `read_sexpr.cdy` reads into a sum, `Sx` | same output on both implementations, mypy clean |
| B125 (the target's checker as an option) | `--check` in the driver and `main.py`, through `translator.target-check`; tests and `self_host.py` use it | `test_driver_check`, `test_main_check` |
| B75 (mypy one program at a time) | the test programs checked in one run | `test_programs_pass_the_target_check` |

**Step tasks:** B279 through B285 are steps 1 to 7, each done as its HLD "As built" note says. The only departures from the plan:
- **Step 3 (B281):** B246 was decided the other way, by your choice after its premise turned out wrong.
- **Step 4 (B282):** it needed no staging, though the HLD expected some.
- **Step 5 (B283):** it found B288 (a long `cond` overflows the stack).
- **Steps 5 and 6 (B283, B284):** each grew by the additions you asked for.

**Worth a second look before you tick:**
- **B134:** the order is the checker's, not the file's, so an inner error can come before an outer one (`4:28` before `4:23`). Sorting by position is easy if you want it.
- **B255:** I wrote the message long so it carries both remedies.
- **B278:** the check is static: a use in a function that's never called still counts as an error.

Say "tick all", or name any you'd rather hold back.

## Owner

> Tick all

## Claude Code

*ran: Tick every item in review*

All 15 are ticked: `state: done`, a `fixed:` date (B254, B255 and B278 keep their 2026-12-04, the day they were fixed), and the review note. Now the chat archive. How the script takes a range:

*ran: Read chat_archive.py's usage and the last archive's head*

*ran: Read the branch filter; list the owner's messages with times and branches*

*ran: Write both parts of the chat; scan them for tokens*
