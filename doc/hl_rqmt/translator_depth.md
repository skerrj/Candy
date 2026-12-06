# The translator's depth, and trigonometry at infinity (HLD)

**Status: done (2026-12-06), accepted (2026-12-06) with the answers to its questions, as
proposed (tasks [[B289]] to [[B291]]); branch `translator-depth`. After tag
`porting-surface` (and `python-complete`, the epic done).** Two defects found in
`porting-surface`, fixed before the turnkey HLD ([[B269]]) and the Rust epic: the
translator overflows the host's stack on a deeply nested program ([[B288]]), and
`math.sin`, `math.cos` and `math.tan` of an infinity are a Python error ([[B286]]).

## Where things stand

**[[B288]]: depth.** Every pass of the translator walks a program's tree by recursion,
so the host's stack bounds how deep a program can nest. On Python (1000 frames by
default) the checked-in translator, from the command line:

| Program | Translates | Overflows |
|---|---|---|
| a `cond` | 120 clauses | 150 |
| a `let`, its bindings sequential | 350 bindings | 500 |
| a call nested in a call, `(+ (+ ... 1) 1)` | 120 deep | 200 |

A `cond` is the shortest, since each clause is a nested `if` and costs each pass that
many levels. Measured on a `cond`, the frames a clause costs, each pass's deepest:

| Pass | Frames a clause | At 150 clauses |
|---|---|---|
| analysis (`core.cdy`) | 7 | 1092 |
| expansion (`cond` as a macro, run on the interpreter) | 6 | 934 |
| `py_emit` | 3 | 458 |
| the checker, `lower` | 2 each | about 350 |
| `elaborate` | 1 | 182 |

So analysis fails first, and expansion next, at about 165; [[B288]]'s text says
expansion is not where, which was only that it is second. The frames are how the
translator's Candy is written (each function one Python function, and `map-acc`'s
`fn` through the runtime), not Python's; Python only sets the limit. Tests passed for
weeks because mypy's API, run in pytest's process, raised the limit to 16384 for the
session; `test_long_cond` raises it itself now.

A program's own depth is another matter: the spec makes it an implementation's, *lasting*
([[expr.tail-calls]]: about 1000 calls on the Python target, about 130 on the
interpreter). This HLD is about the translator's.

**[[B286]]: trigonometry.** `math.sin`, `math.cos` and `math.tan` are spelled as Python's
(`spelling.py`: `call("math.sin")`), which raise `ValueError: expected a finite input`
for an infinity, a Python error with its traceback; IEEE 754 gives not a number
([[expr.floats]]). The interpreter's table hands them to the same functions, so both
implementations fail alike.

## Goals

- **The translator reads any program a person writes**, a `cond` of thousands of
  clauses, a `let` of thousands of bindings, nesting thousands deep, on any host: its
  depth is no longer the host's default.
- **`math.sin`, `math.cos` and `math.tan` are IEEE 754's** at an infinity: not a number,
  on both implementations.

## Not goals

- **A program's own depth** ([[expr.tail-calls]], [[B37]]): unchanged, an
  implementation's.
- **Python's own nesting limit on what the translator writes** ([[B13]]: a `cond` of about
  200 clauses used as a value becomes nested conditional expressions, past Python's 200
  parentheses): the Python backend's, a separate item. With this branch the translator
  gets that far; Python's parser may not.
- **Fewer frames a level** (inlining `map-acc` in `py_emit`, walking a chain of `else`s
  in a loop): speed, or a per-form fix; not needed once the stack is deep.

## Proposal

### A deep stack for the translator (Question 1)

The translator runs on a deep stack, whatever its host: a new built-in in
`translator.cdy`,

```candy
;; `f` applied to nil on the host's deepest stack: the translator's own depth is not a
;; program's, and a program it reads may nest far.
(sig deeply (Fn ((Fn (Unit) a)) a))
```

and the driver's entry points (`translate-file`, `translate-text`, the spec's runner)
run their work through it. On Python, `primitives.deeply` runs `f` in a thread with a
large stack (`threading.stack_size`) and a raised recursion limit, restored after, and
returns its value or re-raises its panic. A Rust host would do the same with a thread of
its own stack size. The translator's passes stay as they are.

How deep (Question 2): enough that a `cond` of 5000 clauses translates, which a test
checks (a `let` of 5000 bindings, and nesting 2000 deep, too). On Python that is a
recursion limit of about 100 000 and a stack of 512 MB (address space, not memory
used: the pages are touched only as deep as the translation goes).

### What runs on it (Question 3)

Translation, macros included (they run on the interpreter while translating), and the
spec's runner. Not `--interpret`'s program: its depth is the interpreter's
([[expr.tail-calls]]: about 130), and a deep stack would change that number, a separate
decision.

### Trigonometry

`math.sin`, `math.cos` and `math.tan` become the runtime's own (`primitives.sin` and the
rest): not a number for an infinity, else Python's. The interpreter's table calls the
same built-ins, so it changes with them. [[B286]]'s repro becomes an example in
[[library.math]].

## Pros and cons

- **For:** one change fixes every form of depth, not only `cond`, and every pass at
  once, the macros' run on the interpreter included; a second host does the same in its
  own words. The trigonometry is three small functions.
- **Against:** a thread per translation (a fraction of a millisecond); 512 MB of address
  space reserved while it runs. The translator's frames a level stay as they are, so
  its speed on deep programs doesn't improve.
- **Why now:** before turnkey and Rust, so neither inherits a translator that a
  150-clause `cond` breaks.

## Bootstrap

`deeply` is a new translator built-in, declared and spelled together, which the
translator before reads with the step's own library and runtime, as `target-check` was
(`porting-surface` step 5): no staging expected. `math.sin`'s spelling changes from
Python's to the runtime's: the translator before writes the old one, the step's
translation the new, an ordinary step.

## Steps

1. **[[B289]] [[B286]]:** the runtime's `sin`, `cos` and `tan`; the example in
   [[library.math]].
   *Done. As built:* `primitives.sin`, `cos` and `tan`, Python's for a finite number or
   not a number, else not a number; `spelling.py` spells `math.sin` and the rest as
   them, and the interpreter's table, Candy calling `math.sin`, goes through them too.
   [[library.math]] says so, with an example of each at an infinity (and `sin` of not a
   number); B286's repro is a `text` block. A runtime test; `doc/porting.md`'s runtime
   functions 120. Bootstrap: `bin` rebuilt, as its interpreter calls the new spelling;
   no staging. The step also rewraps four of the Steps' lines and a note in [[B288]],
   left long by the branch's first commit.
2. **[[B290]] [[B288]]:** `translator.deeply`, the driver's entry points through it;
   tests of a 5000-clause `cond`, a 5000-binding `let` and nesting 2000 deep;
   `test_long_cond` without its own limit; [[B288]]'s text corrected (expansion is
   second, not innocent).
   *Done. As built:* `translator.deeply`, Python's `primitives.deeply`: `f` in a thread
   named `cdy-deeply` with a 512 MB stack and a recursion limit of 100 000, both put back
   after, its value returned or what it raised raised again (already on one, `f` runs in
   place). `translate-text` and `translate-file` run through it; `interpret-file` and
   `interpret-text` run only their front end through it (`interpretable`), the program
   after it on the host's own stack (`run-ready`), so the interpreter's depth is as it
   was; the spec's runner goes through those four. Macros run on the interpreter while
   expanding, so on the deep stack.
   *Differs from the plan:* the tests' sizes. A `cond` of 5000 clauses translates, but in
   15 s and 7.9 GB: memory grows with the square of the nesting, 0.4 GB at 1000 clauses
   and 1.3 GB at 2000. That is not the stack. The checker threads its state through
   immutable maps, `map.set` copying the whole dict, and each level of a deep `if` holds
   its own copy ([[B69]], whose notes said so of maps; the same with nested `if`s written
   by hand, so not the macro). `test_deep_programs` checks a `cond` of 1000 clauses, a
   `let` of 2000 bindings and calls nested 2000 deep, each under a second, and that the
   recursion limit is put back; a `let` of 5000 takes 4 s and 0.5 GB, nesting 2000 deep
   0.5 s. `test_long_cond` no longer raises the limit itself. `doc/porting.md`: a host's
   built-ins ten, the spellings 106, the runtime functions 121. Bootstrap: the new
   library copied beside `bin` before T1 was built, as for `target-check`; `bin`
   rebuilt.
3. **[[B291]] Docs:** CLAUDE.md, `doc/porting.md` (a host's built-ins: ten), the HLD
   *done*.
   *Done. As built:* CLAUDE.md (`translator.cdy`'s ten built-ins, `deeply` among them,
   stale at eight since `porting-surface`; the interpreter's front end on the deep
   stack; the branch, and the `python-complete` tag); `doc/porting.md`'s counts were
   step 2's; the HLD *done*, with "Looking back".

## Looking back

What the branch taught, and what a later one will meet again:

- **A limit hides the next one.** The stack stopped the translator at 150 clauses;
  with it gone, the cost behind it showed: the checker's maps, copied at each `set`
  and held at each level, memory with the square of the depth ([[B69]]). Measure the
  far end of a fix, not only that the repro passes.
- **Fix the host's limit in the host's place.** One built-in gives every pass, the
  macros' run included, the depth a translation needs; each pass stays the plain
  recursion it was, and a Rust host does the same with a thread of its own size.
- **Two depths, two decisions.** The translator's depth is a tool's; a program's is the
  spec's ([[expr.tail-calls]]). Splitting `interpret-file` into its front end and its
  run kept the interpreter's number where the spec says it is.
- **A count in prose drifts even beside a tested table:** CLAUDE.md said eight
  translator built-ins since `porting-surface` made them nine.
- **Left open:** [[B69]] (persistent maps, or mutation behind the language), now with
  numbers; [[B13]] (Python's own nesting limit on what it is given).

## Questions

Answered by the owner (2026-12-06): each as proposed.

1. **How to fix [[B288]]:** a deep stack for the translator, `translator.deeply`
   (proposed: every form and pass at once, a host's own way); or each pass walks a
   chain of `else`s in a loop (`cond` only, six passes, `let` and nesting left); or
   both.
2. **How deep:** a 5000-clause `cond` and nesting 2000 deep (proposed, about 100 000
   frames on Python); or no limit but memory's.
3. **`--interpret`'s program on the deep stack too:** no, its depth stays the
   interpreter's, about 130 calls (proposed); or yes, and [[expr.tail-calls]]'s number
   changes.
4. **The branch's name:** `translator-depth` (proposed).
