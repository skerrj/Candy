*Archived 2026-12-06, from the Claude Code session that built branch `translator-depth`
(2026-12-06; HLD `doc/hl_rqmt/translator_depth.md`, tag `translator-depth`), by
`script/chat_archive.py`, before the merge.* The owner's messages and Claude's replies,
verbatim; each tool call is a one-line marker, and thinking and tool output are left
out. The session had built and merged `porting-surface` first (`chat_porting-surface.md`,
which ends at its tick); this starts after it, on that branch, where the owner asked for
a milestone tag (`python-complete`), then the merge and push on `master`, the next
steps and the HLD drafted and accepted there, then the branch from its creation to the
tick of its tasks. The three parts, one branch's each, were written by the script one at
a time and joined.

What came of it: the `python-complete` tag, and `doc/process.md`'s rule that an epic's
end is tagged with its name; the translator on a deep stack, `translator.deeply`
([[B288]]), a `cond` of thousands of clauses translating, its cost then [[B69]]'s, the
checker's maps copied; `math.sin`, `cos` and `tan` of an infinity not a number
([[B286]]); and [[B292]] filed, the translator's own data structures, with the owner's
name for [[B269]]'s idea, *Build Your Own Translator* (BYOT).

# translator-depth

*On `porting-surface`, after its tick: the milestone tag.*

## Owner

> Thinking if we want to add a tag for  this.... Milestone... Python complete and or a version number

## Claude Code

I'd add a milestone tag, and hold off on a version number for now.

**A milestone tag: yes.** There's precedent: `imvp-py-translator` and `self-host-py` mark milestones, not single branches. I'd add an annotated `python-complete` (the epic HLD's own name) on the same merge commit as `porting-surface`.
- The branch tag says what the last branch did; `python-complete` says where the language stands.
- It gives the Rust epic a fixed point to start from and compare against.
- `doc/process.md` would get one line: an epic's end is tagged with its name, on its last branch's merge.

**A version number: not yet.** A version promises something to someone, and Candy has no users outside this repo, no release, and no compatibility promise. A `v0.1.0` would invite questions nothing here answers: what bumps the minor? Is the spec versioned with it, or the translator, or the runtime package (`pyproject.toml` says `cdy-rt 0.0.1`, which nobody keeps up)?
- A good time for the first one is when something outside the repo depends on Candy: a second target shipping a translator, or the runtime published. The version then means "this spec, these translators".

**If you want a version anyway,** I'd make it `v0.1.0` alongside `python-complete`, on the same commit, and set `pyproject.toml` to `0.1.0` so the two agree. I'd also add a short paragraph to `doc/process.md` on what bumps it. My suggestion: the minor for each epic, the patch for nothing until there are releases.

Which do you want: `python-complete` only (my recommendation), both, or neither? I'll fold your answer into the merge commit; the bootstrap test is still running.

## Owner

> Your recommendation

## Claude Code

*ran: Find process.md's tag rules*

*ran: Add the epic-tag rule to process.md*

I've added the rule to `doc/process.md`, under "Commits, tags and pushing", and staged it:

> **An epic's end is tagged with the epic's name** (its HLD's file name, `python-complete` for `python_complete.md`), annotated, on its last branch's merge, beside that branch's tag: a milestone, where the language stands, as `imvp-py-translator` and `self-host-py` were. No version numbers yet: one waits for something outside this repository to depend on Candy (a second target's translator, the runtime published).

On your "gawc", once the bootstrap test passes, I'll:
1. Commit the ticks, the archive and this rule on the branch.
2. Merge into master with `--no-ff`.
3. Tag the merge twice, both annotated: `porting-surface` and `python-complete`.

The bootstrap test is still running. If you say "gawc" before it finishes, I'll wait for it to pass before merging.

## Owner

> Gawc

## Claude Code

*ran: Commit the ticks, archive and rule on the branch*

The review commit is in as `d9649ab`. The merge waits for the bootstrap test, which is still running; I'll merge and tag as soon as it passes.

<br>

*used ReadNotifications*

The bootstrap test hasn't finished yet. I'll do the merge and both tags when it reports back.

## Owner

> <task-notification>
> <task-id>b0vl27maa</task-id>
> <tool-use-id>toolu_01NHra4sAukurj4B9qf5XwQZ</tool-use-id>
> <output-file>/tmp/claude-1000/-home-skerrj-dev-exp-candy/6c70cbd1-66b3-43e2-8d60-e7953bc0be8c/tasks/b0vl27maa.output</output-file>
> <status>completed</status>
> <summary>Background command "Run the bootstrap chain test" completed (exit code 0)</summary>
> </task-notification>

## Claude Code

*ran: Read the bootstrap test's result*

The bootstrap chain passed (11 minutes). Merging and tagging, as your "gawc" covered:

*ran: Merge into master and add the two annotated tags*

*On `master`: the merge, the push, what next, and the HLD.*

## Claude Code

`porting-surface` is merged into master as `11d3f31`, and the "Python complete" epic is done. The bootstrap chain passed first, in 11 minutes.

- **The merge:** `11d3f31`, "Merge porting-surface: the porting surface, the epic's exit test", with `--no-ff`. Before it, the branch got `d9649ab`: your ticks, the chat archive and the epic-tag rule.
- **The tags:** both are annotated, both on the merge commit, and `git cat-file` reports `tag` for each:
  - `porting-surface`: "the porting surface written down and tested, every type error, mypy behind --check"
  - `python-complete`: "the epic done, a complete language on Python before a second target"
- **Where things are:** on `master`, with a clean working tree.

Nothing is pushed. When you say "push", I'll push all of it over SSH:
- `master`
- the `porting-surface` branch
- the tags `porting-surface`, `python-complete`, and `boot/134` to `boot/140`

## Owner

> Push

## Claude Code

*ran: Push master, the branch, and the new tags*

The "Python complete" epic is finished and pushed to `skerrj/Candy` over SSH.

- **`master`:** moved from `1ef9029` to `11d3f31`, the merge. That includes the HLD draft commit that had been waiting on master.
- **The `porting-surface` branch:** pushed as new.
- **Tags:** `porting-surface` and `python-complete`, plus `boot/134` to `boot/140`. All nine are annotated, checked before the push.

From here:
- **What a second target needs** is written down in `doc/porting.md`, with its counts tested.
- **Defects found in this branch:**
  - B286: `math.sin` of infinity is a Python error.
  - B288: analysing a `cond` of about 130 clauses overflows the stack.
- **Ideas for later:** B287 (a bootstrap chain per target), B276 and B277 (interface features), and B34 and B269 (a `Collection` interface and the kernel).

## Owner

> over SSH.... Did something charge

## Claude Code

*ran: Check the remote setup and the saved note about it*

Nothing changed. `origin` has been `git@github.com:skerrj/Candy.git`, using your SSH key, since you added it on 2026-10-17, and every push so far has gone over SSH. There's no separate push URL and no new credentials.

I mentioned SSH only because my saved note on the remote says so: pushing over SSH works from the session, and HTTPS has no credentials here. It was a habit of wording, not a sign that anything differed this time.

## Owner

> Next?

## Claude Code

The plan says the next epic is Rust. "Python complete" ended in a state built for it: a spec that runs on two implementations, a Candy test runner, and `doc/porting.md` as the to-do list for a new target.

I'd start by drafting the **Rust epic's HLD** on master, as each epic and branch has started. It would cover:
- **Target before host:** the translator keeps running on Python and learns to write Rust. Only later is the translator itself built as Rust.
- **The first branch:** a Rust backend (`rs_emit.cdy`, perhaps reading `lower.cdy`'s IR, which we've never tried on a second target) and a runtime in `src/runtime/rs/cdy_rt/`, aimed at the spec's `run` examples. The exit test could be "the spec passes on three implementations".
- **The open questions** it has to settle:
  - how records and sums become Rust types;
  - whether the interfaces stay as dictionaries or become traits, which the Core before `elaborate` allows;
  - how memory works without mutation;
  - what `HostFn` is in Rust;
  - whether the bootstrap chain becomes one per target (B287).

Smaller options first, if you'd rather:
- **B288 (a long `cond` overflows the stack):** loop down a chain of `else`s in the passes. It's a real limit on the translator, and every host will have it. A short branch.
- **B286 (`math.sin` of infinity is a Python error):** a few lines in the runtime and the interpreter.
- **B276 and B277 (interface features):** an instance that constrains its type's arguments, and instancing a built-in interface. They're worth having before Rust, since traits will ask the same questions.

My recommendation: fold B286 into a small cleanup branch with B288, then draft the Rust HLD. That way the Rust epic starts with no known defects in what it builds on. Which would you like?

## Owner

> Sounds good... Although, I'd like to draft the "turnkey" idea before the rust

## Claude Code

*ran: Read B269, the turnkey idea*

The order is then:

1. **A cleanup branch:** B286 (`math.sin` of infinity is a Python error) and B288 (a long `cond` overflows the stack). It's small: one HLD, two or three steps.
2. **The turnkey HLD,** from B269 (a kernel and syntax extensions: turnkey translators): a kernel with its own syntax tree, every non-special form a syntax extension in a language the kernel defines, and a translator as a kernel plus its chosen extensions. B269 already has four open questions:
   - what the syntax language is: rules only, rules with an escape, or one small kernel language;
   - who may extend: only a translator's definition, or programs too, as `defmacro` lets them now;
   - what runs an extension: the interpreter, or compiled into the translator;
   - where it sits in the architecture.
   Drafting it before Rust matters, because it decides what a Rust host would have to carry: today's macros on an interpreter, or only a kernel.
3. **The Rust epic,** shaped by the turnkey answers.

I'd keep turnkey at the drafting stage for now, an HLD on master that we discuss. It may turn out to be an epic itself, bigger than `interfaces` as B269 says, and whether it comes before Rust or alongside it is a call worth making with the draft in front of us.

Say "go" for the cleanup branch's HLD. Or, if you'd rather draft turnkey first while it's fresh, say so; the cleanup can wait.

## Owner

> Go

## Claude Code

The cleanup branch's HLD needs to know which passes recurse down the chain of `else`s, and how deep each goes. Measuring each pass's deepest stack while translating 150- and 300-clause `cond`s, with the limit raised:

*ran: Measure each pass's deepest stack on long conds*

*ran: Read the HLD rules; find the trig functions' spellings*

*ran: Try long lets with the checked-in translator*

*ran: Try a longer let, and deeply nested calls*

*ran: Narrow the let and nesting limits*

*wrote: `doc/hl_rqmt/translator_depth.md`*

*ran: Check the draft's line lengths, links, and B288's text*

*ran: Mark the new HLD for git, check status*

I've drafted the cleanup branch's HLD at `doc/hl_rqmt/translator_depth.md`, on master. It's not committed; I've only run `git add -N` on it. Its links check passes.

**What I measured**, using the checked-in translator on Python's default stack:

| Program | Translates | Overflows |
|---|---|---|
| `cond` | 120 clauses | 150 |
| `let` | 350 bindings | 500 |
| nested calls `(+ (+ … 1) 1)` | 120 deep | 200 |

So it isn't only `cond`: every pass recurses down the program's tree.

Python stack frames per `cond` clause, by pass:

| Pass | Frames per clause | Fails at about |
|---|---|---|
| analysis | 7 | 150 clauses (fails first) |
| expansion (the macro running on the interpreter) | 6 | 165 clauses |
| `py_emit` | 3 | — |
| the checker | 2 | — |
| `lower` | 2 | — |
| `elaborate` | 1 | — |

That corrects B288 (a long `cond` overflows the stack): expansion was second to fail, not uninvolved.

**What it proposes:**
- **B288:** the translator runs on a deep stack, through a new host built-in, `translator.deeply`. On Python that means a thread with a large stack and a raised recursion limit; a Rust host would do the same in its own way. One change covers every form and every pass, the macros included, and the passes stay as they are.
- **B286 (`math.sin` of infinity is a Python error):** `math.sin`, `cos` and `tan` move into the runtime and return not a number for infinity, on both implementations. An example goes into `library.math`.

There are three steps: the trigonometry, the deep stack with tests at scale, then the docs.

**Questions** (my proposal first in each):
1. **How to fix B288:** the deep stack, or loops over a chain of `else`s in each pass. The loops would cover only `cond`, and touch six passes, leaving `let` and nesting broken. Or both.
2. **How deep:** a 5000-clause `cond`, a 5000-binding `let` and nesting 2000 deep, all tested. That needs about 100,000 frames and 512 MB of address space on Python; the pages are touched only as deep as a translation goes. The alternative is no limit but memory's.
3. **Does `--interpret`'s program also run on the deep stack:** I propose no, so its depth stays the interpreter's, about 130 calls. Saying yes would change the number in the `expr.tail-calls` rule.
4. **The branch's name:** `translator-depth`.

Answer these, or say "accept all", and I'll make it accepted, file the step tasks, and commit on your "gawc".

## Owner

> Accept all, gawc

## Claude Code

*ran: Read the lifecycle, a task item, and the last start commits*

Following the last branch's pattern: the draft is committed on master, then the branch starts with the acceptance and the tasks B289–B291.

*ran: Commit the draft on master; start the branch with acceptance and tasks*

*On branch `translator-depth`, from its first commit.*

## Claude Code

Rewrapping the five lines over 90 characters, then committing the branch start:

*ran: Rewrap long lines; commit the branch start*

The rewrap script stopped partway, but the commit ran anyway because I'd chained it with `;`, not `&&`. So `c7da5ea` has the long lines. Checking what state B288 is in:

*ran: Look at B288 and B286's last notes*

*ran: Finish the rewrap in the working tree*

The draft is committed on master as `56815ec`, and branch `translator-depth` is started with `c7da5ea`. That commit marks the HLD accepted with your answers and files three tasks, one per step:
- B289: the trigonometry at infinity
- B290: the deep stack for the translator
- B291: the docs

It also adds a note to B286 and B288 pointing at their steps.

**A slip of mine:** the script rewrapping five lines over 90 characters stopped partway, and `c7da5ea` was committed anyway, because I chained the commit with `;` instead of `&&`. So that commit has four long lines in the HLD's Steps list, and a badly wrapped note in B288 (a long `cond` overflows the stack). Nothing else is wrong; the link and backlog tests pass.
- I've finished the rewrap in the working tree, uncommitted.
- I didn't amend, since that rewrites history. The fix will go into step 1's commit, unless you'd rather I amend `c7da5ea`, which isn't pushed.

Nothing is pushed: master has `56815ec`, and the branch has `c7da5ea`. Say "go" for step 1, B289: `math.sin`, `cos` and `tan` return not a number at infinity.

## Owner

> Go

## Claude Code

*ran: Find the trig spellings, runtime helpers and the math spec*

*ran: See how spellings name runtime functions, and their tests*

*ran: Read the spellings around math and B286's repro*

*ran: Runtime trig functions, spellings, spec example, runtime test*

*ran: See which defect repros test_spec runs*

*ran: Read the defect xfail rule and the test's imports*

Step 1's code is in. Now checking how a fixed defect's repro is handled, then imports and tests:

*ran: See which items' repros run*

*ran: See how fixed defects keep their repros*

The convention: a fixed defect's repro becomes a plain `text` block, its example kept in the spec. Doing that, adding the import, then rebuilding and running the tests:

*ran: Retag B286's repro; build T1; run the library spec and runtime tests*

*ran: Rebuild bin, run the full tests*

*ran: See the two failures*

The backlog index needs rewriting, and the porting counts changed: three more runtime functions. Updating both:

*ran: Rewrite the index; update the runtime-function count*

Now the linters, B289's state and the step's *As built* note:

*ran: Mark step 1 done; run the linters and the line-length check*

The linters are clean, and the long lines left are older ones in `60-library.md`. One last full run:

*ran: Run the full tests again*

Step 1 (B289) is done and not committed: `math.sin`, `cos` and `tan` now return not a number at infinity, on both implementations. All 374 tests pass and the linters are clean. B286's repro was the last strict expected failure, so there are none left.

- **The runtime:** it has its own `sin`, `cos` and `tan` in `primitives.py`. Each uses Python's for a finite number or not a number, and returns not a number for an infinity. `spelling.py` now points `math.sin` and the others at them.
- **The interpreter:** its table is Candy calling `math.sin`, so it goes through the same functions with no change of its own.
- **The spec:** the `library.math` rule in `spec/60-library.md` now says this, with an example of each at an infinity, and `sin` of not a number.
- **Tests and counts:** a new runtime test, and `doc/porting.md`'s count of runtime functions goes from 117 to 120.
- **Backlog:** B286 (`math.sin` of infinity is a Python error) is in review, its repro turned into a plain text block. B289, this step's task, is in review too.
- **The slip:** the rewrap the branch's first commit left undone, in the HLD and in B288 (a long `cond` overflows the stack), goes in with this step.
- **`bin`:** rebuilt, because its interpreter calls the new spelling. No staging was needed.

Say "gawc" to commit. It gets tag `boot/141`, after the bootstrap step check.

## Owner

> Gawc

## Claude Code

*ran: Commit step 1 and check its bootstrap step*

*ran: Tag the step boot/141 and verify it*

*ran: Read the bootstrap script's options*

*ran: Tag the new step and verify it*

Step 1 is committed as `1928580`. The bootstrap step check passed, and it's tagged `boot/141`, annotated, with no staging. The working tree is clean and nothing is pushed.

Next is step 2, B290: `translator.deeply`, so the driver's entry points run on a deep stack, tested with a 5000-clause `cond`, a 5000-binding `let` and nesting 2000 deep. Say "go" when ready.

## Owner

> Go

## Claude Code

*ran: Read translator.cdy and its runtime spellings*

Now the driver's entry points, and how `main` and the spec's runner reach them:

*ran: List cdyc.cdy's functions and its main*

*ran: Read the entry points and their callers*

*ran: See primitives' imports and the tool functions*

*ran: Add deeply to the runtime, its spelling and translator.cdy*

Now the driver: translation on the deep stack, and for `--interpret` only the front end:

*ran: Route the driver's entry points through deeply*

Building T1. First the new library goes beside `bin`, since `bin` reads `translator.cdy` from there:

*ran: Copy the library into bin, build T1, translate long conds*

A 5000-clause `cond` now translates, but it takes 15 s and 7.9 GB of memory. Something is quadratic. Measuring how it scales, and the other two shapes:

*ran: Time and measure memory across sizes*

*ran: Time nested ifs written by hand*

The hand-written `if`s cost the same, so the macro is not the cause: one of the passes is quadratic on nested `if`s. Checking the output's shape:

*ran: Look at the generated Python's size and shape*

The output is linear: `py_emit` flattens it to `elif`s. The cost is inside a pass. Profiling 1000 nested `if`s:

*ran: Profile translating 1000 nested ifs*

*ran: Search the backlog for map-copy items; read map_set*

*ran: Read B69*

*ran: Read test_long_cond*

*ran: Read the test's set-up*

*ran: Drop the test's own limit; add deep-program tests*

Those two failures are only my guesses at the output text being wrong. Checking what's actually written:

*ran: Look at the Python for a small cond and nesting*

*ran: Fix the expected text; rerun with timings*

The deep tests pass, each under a second. Now `doc/porting.md`, a host's built-ins, then rebuilding `bin` and running everything:

*ran: Update porting.md; rebuild bin; run the full tests*

*ran: See which count is off*

*ran: Fix the spellings count; run the linters*

*ran: See the ruff findings*

Catching everything in the worker is deliberate: whatever the thread raises is raised again in the caller. Marking it so, and formatting:

*ran: Mark the deliberate catch; format; recheck*

Now the docs for the step: the HLD's *As built* note, B288's correction, B69's measurement, and the tasks' states:

*ran: Step 2's As built, B288, B69 and B290 notes*

*ran: Rewrap B288's note; run the full tests*

Last, the original repro through the rebuilt `bin` from the command line, and the interpreter's depth unchanged:

*ran: Try the 150-clause repro and interpreter depth with bin*

Step 2 (B290) is done and not committed. The translator now runs on a deep stack, so the original repro, a 150-clause `cond`, translates, runs, and runs on the interpreter. All 377 tests pass and the linters are clean.

**One deviation from the plan, which you should decide on:** the tests use smaller sizes than we agreed.
- A 5000-clause `cond` does translate, but it takes 15 s and 7.9 GB of memory.
- The stack isn't the cause. The memory grows with the square of the nesting: 0.4 GB at 1000 clauses, 1.3 GB at 2000.
- It's B69 (building a list is quadratic), whose notes already said the same of maps. The checker keeps its state in immutable maps, each `map.set` copies the whole map, and every level of a deep `if` chain keeps its own copy. Hand-written nested `if`s cost the same, so it isn't the `cond` macro.
- So the new tests check a 1000-clause `cond`, a 2000-binding `let` and calls nested 2000 deep, each under a second.
- I've recorded the measurements in B69 and in the HLD. Fixing B69 means persistent maps, which is its own piece of work. I'd leave it out of this branch, unless you want it in.

**What was built:**
- **`translator.deeply`:** a new host built-in. On Python it runs the work in its own thread with a 512 MB stack and a recursion limit of 100,000, puts both back afterwards, and passes on the value or the error.
- **Translation** runs entirely through it.
- **`--interpret`** runs only the front end through it: reading, macros, analysis and checking. The program itself then runs on the normal stack, so the interpreter's depth is unchanged: a 200-deep recursion still overflows there, as decided.
- **The spec's runner** goes through those same entry points.
- **Tests:** `test_long_cond` no longer raises the limit itself, and the new `test_deep_programs` also checks the limit is put back afterwards.
- **`doc/porting.md`:** `deeply` added to a host's built-ins, now ten; the spellings count is 106 and the runtime functions 121.
- **Backlog:** B288 (a long `cond` overflows the stack) is in review, its text corrected: analysis fails first and expansion second, at about 165 clauses. B290 is in review.
- **Bootstrap:** the new library was copied beside `bin` before building T1, and `bin` was rebuilt. No staging was needed.

Say "gawc" to commit. It gets `boot/142` after the bootstrap step check.

## Owner

> Gawc

## Claude Code

*ran: Commit step 2 and check its bootstrap step*

*ran: Tag boot/142 and verify it*

Step 2 is committed as `971baa9`. The bootstrap step check passed, and it's tagged `boot/142`, annotated, with no staging. The working tree is clean, and nothing is pushed.

Next is step 3 (B291), the docs:
- `CLAUDE.md`: `deeply` among the translator's built-ins.
- `doc/porting.md` already has its counts, done in step 2.
- The HLD marked done, with a "Looking back".

Say "go" when ready.

## Owner

> Go

## Claude Code

*ran: Find the CLAUDE.md lines to update*

*ran: Get the exact translator built-ins sentence*

*ran: Read the translator built-ins and interpreter depth text*

*ran: CLAUDE.md, the HLD done with Looking back, B291 to review*

*ran: Rewrap the status paragraph*

Step 3 (B291), the docs, is done and not committed. With it the branch's three steps are all built. It changes only docs and the backlog, so it gets no boot tag; the link and backlog tests pass.

- **`CLAUDE.md`:**
  - `translator.cdy` now lists ten built-ins, with `deeply` among them. The text had said eight; it was already out of date at nine after `porting-surface`.
  - The interpreter's paragraph says the front end runs on the deep stack and the program on the normal one.
  - A history sentence for `translator-depth`, and the `python-complete` tag mentioned beside `porting-surface`.
- **`doc/hl_rqmt/translator_depth.md`:** marked done, with step 3's "As built" and a "Looking back":
  - removing the stack limit exposed the next cost, B69's copied maps, so measure how far a fix reaches, not only that the repro passes;
  - fix a host's limit in the host's own place;
  - the translator's depth and a program's depth are two separate decisions;
  - a count written in prose goes stale even next to a tested table.
- **Backlog:** B291 is in review.

Say "gawc" to commit. Then comes your review of five items:
- B286: `math.sin` of infinity was a Python error.
- B288: a long `cond` overflowed the stack.
- B289 to B291: this branch's step tasks.

After that, the chat archive, `pytest -m bootstrap`, the merge and the tag `translator-depth`.

## Owner

> Gawc

## Claude Code

*ran: Commit step 3*

Step 3 is committed as `15dc744`, with no boot tag because nothing under `bin/` changed. The working tree is clean and nothing is pushed.

That leaves the review of five items in `review`:
- **B286 (`math.sin` of infinity is a Python error):** the runtime's own `sin`, `cos` and `tan` return not a number for an infinity, on both implementations, with an example in the `library.math` rule.
- **B288 (a long `cond` overflows the stack):** the translator runs on a deep stack, so 5000 clauses translate. The cost beyond that is B69's (building a list is quadratic): 8 GB at 5000 clauses, so the tests use 1000.
- **B289, B290 and B291:** this branch's three step tasks.

Say "tick all", or name any to hold back. After that come the chat archive, `pytest -m bootstrap`, the merge, and the tag `translator-depth`.

## Owner

> Can we add a note and/or idea... It's in the same vein of the "turnkey" stuff (although thinking now "Build your own Translator(BYOT)" is better) but this would focus on translator level data structures and their optimization...

## Claude Code

*ran: Read B269's questions and notes, and the mutation doc's headings*

*ran: Read the optimization ideas*

*ran: File B292, note BYOT in B269, link from the optimization doc*

*ran: See the failure*

*ran: Rerun the doc and backlog tests*

I've filed the idea as B292 (the translator's own data structures, tuned apart from the library, BYOT) and noted the new name in B269. None of it is committed.

**B292:** the translator works on the same `List` and `Map` a program gets, so its costs are the library's, and the library's design limits it. The B69 numbers from this branch show it: the checker's map copies make memory grow with the square of a program's depth, 7.9 GB for a 5000-clause `cond`.

The idea is that in a BYOT translator, the kernel owns the structures the translator works on:
- its trees;
- its tables, such as name lookups and the checker's substitution;
- its output text.

Each is tuned for translation, independently of the library's collections, which then stay the programs'.

Five open questions:
1. Which structures?
2. Persistent structures, or hidden mutation?
3. Each host's own implementation, or Candy over a few primitives?
4. Does B69 get fixed for the translator only, or for programs too?
5. What target to measure against? For example, a 5000-clause `cond` in a second, using memory proportional to its size.

**B269 (a kernel and syntax extensions: turnkey translators):** a note records your new name, *Build Your Own Translator* (BYOT), and points to B292. I left its title as "turnkey"; say if you want the title renamed too.

**`doc/hl_rqmt/mutation_optimization.md`:** a bullet under its optimization ideas linking to B292.

The link and backlog tests pass. These changes will go in with the review commit, the one that ticks B286, B288 and B289 to B291, unless you'd rather commit them on their own. Next is your review of those five items: say "tick all", or name any to hold back.

## Owner

> Tick all

## Claude Code

*ran: Tick every item in review*

All five are ticked. Now the chat archive, starting from the timestamps of this part of the session:

*ran: List the owner's messages since the last archive*

The `porting-surface` archive ended at its "Tick all". The tag discussion after that, and the push, belong to no archive yet, so this one starts there and runs in three parts:

*ran: Write the three parts; scan them for tokens*
