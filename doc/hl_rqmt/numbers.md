# Numbers past their size (HLD)

**Status: accepted (2026-11-25), with the answers to its questions, as proposed (tasks
[[B240]] to [[B245]]); for branch `numbers`. Epic: `python_complete.md` (its
ninth branch, re-planned 2026-11-25). After tag `test-runner`.** What a number does
past its type's size, as a rule every target keeps: arithmetic that overflows panics, a
`Float` is 32 bits, a float divided by zero is IEEE 754's infinity, and Python's own
errors are Candy panics with Candy's words. With them, the conversions between the number
types, which a program needs once overflow is a panic, and the translator's own numbers
typed by their size. It closes the epic's S group: [[B22]], [[B158]], [[B160]], and
[[B159]], already moot.

## Where things stand

- **Sizes are only the literals'** ([[syntax.numbers]], *lasting*: `Byte` 8 bits
  unsigned, `Int` 32 and `Long` 64 signed, `Float` 32 and `Double` 64, IEEE 754). The
  reader rejects a literal out of range (`300b`, `2147483648`); nothing checks a number
  made when the program runs ([[B22]]):
  - **on Python** every integer type is an `int`, so `(* 2147483647 2)` is `4294967294`,
    an `Int`, and `(string.to-int "99999999999")` too; a `Float` is a 64-bit `float`
    like a `Double`, and a `Float` literal isn't rounded to 32 bits;
  - **on the interpreter** (`interp.cdy`) each number has its size's variant (`VInt`,
    `VLong`, `VByte`, `VFloat`, `VDouble`, since `interpreter`), but a `VLong` and
    a `VByte` hold an `Int` and a `VFloat` a `Double`, and the arithmetic is the host's
    (`fold-num`, `interp_builtins.cdy:52`), so it overflows as Python does.
- **The translator leans on it.** A `LongLit` form holds an `Int` (`form.cdy`), as Core's
  literal does, and the reader checks a literal's range by parsing
  `"9223372036854775808"` with `string.to-int`, an `Int` (`read.cdy:207`). An `Int` that
  traps at 32 bits would stop the translator on its own range check.
- **No conversions:** nothing turns an `Int` into a `Long` or a `Double`, or back; a
  number's type is its literal's for good. Today it doesn't matter, as an `Int` never
  overflows on either implementation.
- **Floats** ([[B158]]): `(* 1.0e300 1.0e300)` is infinity, as IEEE 754 says, but Candy
  has no name for it, `show` writes Python's `inf` and `nan`, which don't read back, and
  `(/ 1.0 0.0)` stops with Python's `ZeroDivisionError`.
- **Python's errors** ([[B160]], [[library.errors]]): the runtime's `panic_hook` turns a
  `fail` (`CandyFail`) and Python's `IndexError` into `candy: msg`; anything else keeps
  Python's traceback: an integer divided by zero (`quot`, `mod`: `ZeroDivisionError`), a
  missing map key (`map.at`: `KeyError`), a recursion too deep (`RecursionError`), text
  `string.to-int` can't read (`ValueError`). And `(at xs 0)`, an index written as a
  number, is spelled `xs[0]`, so out of range it says Python's `tuple index out of
  range`, not `at: index out of range: 0, for length 0` ([[library.bounds]]).
- **[[B159]] is moot:** `isspace-at` and `is-neg-int`, the two string helpers that counted
  a negative index from the end, were dropped in `library-layers` (`db3c05a`); the string
  module's `space-at` checks its index.
- **What a check costs on Python:** an addition is 12 ns; with a range check, inline or a
  call, 37 to 39 ns. Translating the translator runs at most 3.8 million `+`, `-`, `*`,
  `//` and `%` (counted with `sys.monitoring`; strings' `++` is Python's `+` too, so
  fewer are integer ones), so a check on each costs at most about 0.1 s of its 1.27 s,
  under 8%.

## Goals

- **Overflow is a rule:** an integer operation whose result is out of its type's range
  panics, on every target, with the operation's name and the type
  (`*: Int overflow: 2147483647 * 2`), *lasting* (Question 1).
- **A `Float` is 32 bits:** each `Float` operation's result, and a `Float` literal,
  rounded to the nearest 32-bit float, on every target.
- **IEEE 754 for floats,** *lasting*: `(/ 1.0 0.0)` is infinity, `(/ 0.0 0.0)` not a
  number, with names for them that `show` writes and Candy reads back (Question 4).
- **Panics in Candy's words:** an integer divided by zero, a missing map key, text that
  isn't a number, and a recursion too deep each panic with a message the spec gives; an
  index as a literal says what `at` says. A Python traceback means a translator bug
  (Question 5).
- **Conversions:** `to-int`, `to-long`, `to-byte`, `to-float` and `to-double`, from any
  number type, out of range a panic (Question 6).
- **The translator's numbers typed by size:** a `Long` literal held as a `Long` in its
  form, in Core and on the interpreter, a `Float` as a `Float`; the reader's range check
  without an `Int` past its range.
- **Both implementations agree,** each rule with examples in the spec that run on both.

## Not goals

- **Wrapping or saturating arithmetic** (Rust's `wrapping_add`, `saturating_add`): an
  `idea` for later, if a program needs one ([[B238]]).
- **Arbitrary-size integers** (a `BigInt`): an `idea` too ([[B239]]); Python's `int` makes
  it cheap on this target, but not on the next.
- **Unsigned `Int` and `Long`, or more sizes:** the five types stay.
- **Faster checks** (a range proved, so its check left out): an optimization
  (`mutation_optimization.md`), once there is a reason.
- **Number syntax** (hex, `_` separators): the reader's, another branch.

## Proposal

### Overflow

`+`, `-`, `*`, `quot` and `mod` on an integer type, and `math.abs`, check their result
against the type's range ([[syntax.numbers]]) and panic outside it, naming the
operation, the type and the operands. `quot`'s only overflow is the least number divided
by -1; `mod` can't overflow, but by zero is a panic (below).

- **Python** (`emit.cdy`): the operator's Core type, which typed Core gives every node,
  picks the check: an `Int` `(+ a b)` is spelled `_cdy_i32(a + b, "+", a, b)` or its
  inline form, whichever measures faster, a `Long` `_cdy_i64`, a `Byte` `_cdy_u8`; a
  `(+ a b c)` checks after each step, as the fold is left. `primitives.py` holds the
  checks; `spelling.py` keeps the plain spelling for a float.
- **Generic code** (`(sig sum (Fn ((List number)) number))`): its body doesn't know the
  size on Python, where every integer is an `int`. Its *result* is checked where a call
  gives it a known type, so `(list.sum xs)` of `Int`s panics if the sum is out of range,
  but a step inside it that overflows and comes back in range isn't seen (*for now*: the
  interfaces branch passes a number type's operations to generic code, as it must for a
  zero, [[B216]]; Question 2). The interpreter, whose values carry their size, checks
  every step, generic or not.
- **The interpreter** (`interp_builtins.cdy`): `fold-num` gets one fold per size; a
  `VLong` holds a `Long` and a `VByte` a `Byte`, so the host's arithmetic on them is
  checked by the rule itself, once the translator that runs it is.
- **An operator as a value** (`(fold + 0 xs)`): `spelling.py`'s function for it is
  generic; its uses are checked as generic code's are.

### Floats

- **32 bits:** a `Float` operation's result, a `Float` literal and a conversion to
  `Float` are rounded to the nearest 32-bit float (Python: `struct`'s `f`, a value past
  the largest becoming infinity, as IEEE 754 rounds), on both implementations.
- **IEEE 754,** *lasting*: `/` by zero gives infinity or not a number, by the signs
  (Python: a helper for `/`, one call per division); `=` on not-a-number is false, even
  with itself, and `<` and the rest are false with it, as IEEE 754 and every target's
  hardware say; `show` writes them as Candy that reads back (Question 4).

### Panics in Candy's words

[[library.errors]] lists every panic a built-in can raise, with its message, and each has
an example on both implementations:

| Cause | Message |
|---|---|
| `quot` or `mod` by zero | `quot: division by zero` |
| `map.at` with no such key | `map.at: no key "k"` (the key as `show` writes it) |
| `string.to-int` or `string.to-float` on text that isn't one | `string.to-int: not an Int: "x"` |
| a conversion out of range | `to-int: out of range: 3.0e10` |
| a recursion too deep | `stack overflow` (the depth an implementation's, [[expr.tail-calls]]) |
| overflow | `+: Int overflow: 2147483647 + 1` |

The runtime checks each where it is raised (as `at` does), and the hook takes
`RecursionError` too; any other Python error keeps its traceback, a translator bug, and
`CANDY_TRACEBACK=1` keeps a panic's too, for debugging (Question 5). An `at` whose index
is a literal is spelled as the checked call, so its words are `at`'s.

### Conversions

`(to-long x)` and the rest (Question 6): from any number type, `(Fn (number) Long)`.
Widening is exact; narrowing panics out of range; a float to an integer truncates toward
zero, not-a-number a panic. Python: one primitive each, checked.

### The translator's own numbers

`form.cdy`'s `LongLit` holds a `Long` and `FloatLit` a `Float`, as do Core's literal
nodes and the interpreter's `VLong` and `VFloat`; the reader parses a `Long` literal with
`string.to-long` and checks an `Int`'s range as a `Long`. Done first, while nothing is
checked, so each step after it changes one thing.

## Pros and cons

- **For:** a program means the same on every target, which is the epic's point: a Rust
  or JVM target gets Candy's rule, not its own. A trap finds a bug where a wrap hides it.
- **For:** the check is cheap on Python (under 8% on the translator, counted), and free
  on a target whose hardware traps or that checks in its compiler (Rust's
  `checked_add`, Swift's default).
- **Against:** a program that wraps on purpose (a hash) has no way to, until the
  wrapping operations are wanted ([[B238]]).
- **Against:** generic code on Python checks only its result (*for now*, Question 2),
  so the two implementations can differ on a program whose generic step overflows and
  comes back.
- **Against:** the translator's own types change (`form.cdy`'s literals), which macros see
  through the bridge (`interp_macros.cdy`).

## Bootstrap

No staging is expected: `bin` translates the new sources without checks, and T1 then
builds T2 with them, as `semantics-2` did for the bounds. Step 1 changes `form.cdy`, a
library file: the library is copied next to `bin` first (`copy_library`). If the old
`bin`'s unchecked `Int` and the new `string.to-long` meet in the reader, step 1 adds
`string.to-long` first and uses it in a second commit.

## Steps

Each a task ([[B240]] to [[B245]]), each with its spec rules and examples,
on both implementations.

1. **The translator's numbers by size, and the conversions:** `form.cdy`'s, Core's and
   the interpreter's literals by size; `string.to-long`; the reader's range check;
   `to-int`, `to-long`, `to-byte`, `to-float`, `to-double`; [[B159]] closed as done by
   `library-layers`.
   *Done (2026-11-25). As built:* `form.cdy`'s `LongLit`, `ByteLit` and `FloatLit` hold
   a `Long`, a `Byte` and a `Float`, Core's quoting writes them as they are (its
   `field-literal` gone), and the interpreter's `VLong`, `VByte` and `VFloat` hold their
   own types; its `fold-num` takes the operator's name and folds in the value's own type
   (`int-op`, `float-op`, generic over `integer` and `float`, since a lambda can't be).
   A number's `text` has its suffix (`5l`), so the places that added one by hand don't
   (`emit-lit`, which takes it off for Python, `test_macros.cdy`, the interpreter's
   `show-value`, the test program `quoting.cdy`). The reader checks a literal's range on
   its text before making it (`fits`, digits compared, leading zeros allowed: `007`,
   `-0b`), a float's as a `Double` written as a literal, then makes it in its type
   (`string.to-long`, `to-byte`, `to-float`). The conversions are `system`'s (5 more
   built-ins, the interpreter's table 77): [[expr.conversions]], a new rule, with a
   panic out of range in the reader's words (`to-int: 3000000000 is out of range: an
   Int is -2147483648 to 2147483647`; a float as `show` writes it, `10000000000.0`);
   the interpreter converts through a `Long` or a `Double`, both exact, by the host's
   conversion. No staging: the library copied next to `bin` first. Checked against
   `boot/106`: the same output for all 110 programs (one seemed to differ, but only
   because the comparison puts today's library next to the old `bin`; with its own
   library and runtime it agrees); translating the translator as before, 1.27 s.
2. **Overflow:** the checks in `emit.cdy` and `primitives.py`, by the operator's Core
   type, and the interpreter's folds; generic code's results; `string.to-int`'s range;
   [[expr.arithmetic]]'s and [[syntax.numbers]]' *for now* answered; the cost measured on
   the translator and the test programs.
   *Done (2026-11-25). As built:* [[expr.overflow]], a new rule, with a panic example
   of each kind. `primitives.py` has a checked function for each operator that can
   overflow on each integer type (`int_add` to `byte_mul`; `mod` can't overflow, nor a
   `Byte`'s `quot`), each with the message `+: Int overflow: 2147483647 + 1`;
   `emit.cdy` spells `+`, `-`, `*` and `quot` on a known integer type (`int-size` of
   the first argument's Core type) as them, folded left, and an operator as a value on
   one (`(fold + 0 xs)`) as its checked function, from the value's own type. A
   function whose result is a `number` or `integer` variable (`numeric-functions`, in a
   new `Env` field) has its call's result checked where it is a known integer type
   (`in_range`, `list.sum: Int overflow: 2147483648`; Question 2). `string.to-int` and
   `string.to-long` check their range. The interpreter's integer arithmetic is three
   functions, one a type (`int-op`, `long-op`, `byte-op`), not one generic over
   `integer`: the host's arithmetic in them is then the checked one, so both
   implementations panic with the same words, and the interpreter checks each step of
   generic code too (where Python sees only the result: a spec example of
   `list.sum` matches `Int overflow` only). Two finds: the test program `loops.cdy`
   summed past an `Int`'s range (5000050000, and `fib 90`), working only on Python's
   unbounded `int`, now `Long`s; and the translator ran 957 frames deep already at
   `boot/106` (the default limit is 1000), in `check.cdy`'s `reach`, a tail call that
   made closures, so recursion, one level a name reached: its closures moved into
   helpers, it is a loop, and the deepest stack is 139. Cost, measured (Question 3):
   translating the translator 1.31 s to 1.49 s, about 13%, more than the 8% bound
   counted, since a call costs more in real code; inline measured the same, so a call
   it stays. Against `boot/107`: 68 programs' Python differs, every integer operation
   of a known type now a checked call; every test program's output and every spec
   example are the same on both implementations.

3. **`Float`'s 32 bits:** the rounding, in both implementations, and of a literal.
   *Done (2026-11-25). As built:* `primitives.py`'s `to_f32` (a `struct` of one `f`,
   past the largest infinity) and `float_add` to `float_div`, which `emit.cdy` spells
   for an operator on a `Float` as for the integers (`int-size` names `"float"` too;
   a 64-bit operation then rounded is the 32-bit one's result, 64 bits holding more
   than twice 24); a generic float function's result rounded where its type is known
   (`numeric-functions` counts `float` too). A `Float` literal is rounded by the reader
   (`to-float`) and emitted as its value's exact digits (`0.10000000149011612`), and
   `show` writes a `Float`'s fewest digits that round back to it (`show_float32`:
   `0.1f`, `0.33333334f`, `3.4028235e38f`). The interpreter's float arithmetic is two
   functions, `float-op` and `double-op`, as the integers' are. [[syntax.numbers]] says
   so, with an example on both implementations, and [[expr.conversions]]' *for now*
   is gone; [[B22]] done, to review. An overflow to infinity shows as `inff` until step
   4. Translating the translator as at step 2, 1.45 s.

4. **IEEE 754:** `/` by zero, the names for infinity and not-a-number, `show` and the
   reader, `=` and the comparisons; [[B158]].
   *Done (2026-11-26). As built:* [[expr.floats]], a new rule. `primitives.py`'s
   `double_div` gives IEEE 754's infinity or not a number on a zero divisor (`a / b`,
   or on `ZeroDivisionError` the signs' infinity, not a number for zero or not a number
   by zero), and `float_div` rounds it; `emit.cdy` spells every `/` with one of them,
   generic code's too (an unknown type's is `double_div`), and `/` as a value. `math`
   declares `INF` and `NAN`, `Double`s (Python's `math.inf` and `math.nan`); `show`
   writes them `math.INF`, `(- 0.0 math.INF)`, `math.NAN`, a `Float`'s inside
   `(to-float ...)` (Question 4), and a panic's message too (`to-int: math.NAN is out of
   range`). The interpreter compares by each comparison itself (`ordered`, through a
   generic `cmp`), not by a three-way `compare`, which made `(<= math.NAN 1.0)` true; and
   its `=` compares two floats as floats, since the host's `=` on two `VDouble`s goes
   through a tuple, which takes one `nan` object as equal to itself. That is a leak of
   both implementations for a structure holding not a number (`(= (List math.NAN) (List
   math.NAN))` is `true`), filed as [[B246]], *for now*. Found: `math.abs` of minus
   infinity was minus infinity (its zero, `(- x x)`, is not a number there), and of
   `-0.0` was `-0.0`; now it tests the sign as a `Double`, gives `(* x x)` for minus
   infinity and zero for minus zero, *for now* until a number type has a zero
   ([[B216]]). [[library.math]] and [[library.show]] say so; [[B158]] done.

5. **Panics in Candy's words:** the table above in [[library.errors]], each checked where
   it is raised; the hook and `CANDY_TRACEBACK`; a literal index as `at`; [[B160]].
   *Done (2026-11-26). As built:* [[library.errors]]' table, with an example of each on
   both implementations. The runtime checks each where it is raised: `quot` and `mod` (a
   `Byte`'s, generic code's and as values too; `emit.cdy` spells every one with the
   checked function), `map_get` (`emit.cdy` passes the key's type, for the message to
   show the key by; in the message, a type variable's key is shown from its value, *for
   now*, as `Any` is, [[B18]]), and
   `string.to-int`, `to-long` and `to-float`, which take only a sign, ASCII digits and a
   float's `.` or exponent (Python's `int` and `float` took spaces, `_`, `inf`, `nan` and
   other scripts' digits). `panic_message` names the panics, `CandyFail` and
   `RecursionError` (`stack overflow`), for the hook and `run_caught`; any other error
   keeps its traceback, and `CANDY_TRACEBACK=1` keeps a panic's. `IndexError` isn't a
   panic any more: every `at` on a list is the checked call, a literal index too; a
   `Tup` pattern's read stays a subscript (its arity checked), which keeps each part's
   type for mypy (the helper's `Sequence` loses it: T2 failed `mypy --strict` without
   it). The interpreter's `map.at` names the key as `show` does. Beyond the HLD's table,
   B160's other three: `string.code` of a string that isn't one character, `string.split`
   on `""`, and a file `spit` can't write. Found: `string.is-decimal` was Python's
   `isdecimal`, true of other scripts' digits, which `to-int` no longer reads; it is ASCII
   digits now, so the reader takes `٣٢` as a name, as it does `²`. [[B160]] done.

6. **Docs:** CLAUDE.md, the epic's ninth branch *done*; "Looking back".
   *Done (2026-11-26). As built:* CLAUDE.md's history and literals; the epic's ninth
   branch *done*; "Looking back", below.

## Looking back

What the branch taught, and what a later one will meet again:

- **A rule about values needs the translator's own values to keep it.** Before overflow
  could be a panic, the translator had to hold its own numbers by size (step 1): a
  `LongLit` holding an `Int`, or the interpreter's `VLong` one, would have overflowed in
  the translator, not in the program. A rule every target keeps is first a rule the
  translator keeps.
- **A check costs where it is spelled.** Overflow checks put a call round each
  operation: translating the translator went from about 1.31 s to 1.41 to 1.47 s at the
  branch's end, about a tenth. The check sits in `emit`, by the operation's type, so a
  target with sized numbers spells it as nothing.
- **Generic code is where the static type runs out.** `emit` picks the checked operation,
  `show` and a panic's message by the type, and a type variable has none: generic code
  is checked at its result, a key in a generic `map.at`'s message named from its value
  ([[B247]]), `math.abs` written round a missing zero ([[B216]]). Each is *for now*,
  until interfaces pass generic code its type's operations.
- **The host's shortcuts show at the edges of a rule.** Python's tuple equality takes an
  item as equal to itself, so not a number in a list equals itself ([[B246]]); its
  `isdecimal` and `int` read other scripts' digits; and `xs[i]` keeps a tuple's parts'
  types, which `mypy --strict` needs, where the checked helper loses them. Each was
  found by an example on both implementations, not by reading.
- **A three-way compare isn't IEEE 754.** The interpreter derived `<=` from `compare`,
  which answers 0 for not a number; each comparison is now the host's own. Any
  comparison derived from another will meet this again.

## Questions

1. **Overflow: trap or wrap.** A panic (Swift; Rust in a debug build; Ada), proposed; or
   two's-complement wrapping (Java, Kotlin, Go; Rust in a release build), with no check
   on targets whose hardware wraps; or each target's own (C), which the epic rules out.
   **Proposed: a panic,** *lasting*: a wrong number that goes on is worse than a stop,
   as an index out of range is a panic, not a wrap ([[library.bounds]]); wrapping can
   come later as operations of its own.
   *Answer (2026-11-25, the owner): a panic, *lasting* as the default:* a translation
   may later override it (as Rust's `overflow-checks` does, a panic in a debug build and
   a wrap in a release one, or Swift's `-Ounchecked`), chosen when translating, by a flag
   or per module, but only with a behaviour Candy defines (a wrap), never a target's
   own, so that two targets still agree on what a program means ([[B238]]).
2. **Generic number code on Python:** its result checked at a call of known type, *for
   now* until the interfaces branch passes the number's operations (proposed); or every
   generic number function made once per type it is called with (monomorphized) in this
   branch; or each integer a Python object that carries its size (slow, and every
   value). **Proposed: the result, for now:** two functions in the library are generic
   over `number` (`list.sum`, `math.abs`), and interfaces must pass the operations to
   them anyway ([[B216]]'s zero). The epic's interfaces branch says so too (its item
   12), and [[B216]]'s notes.
   *Answer (2026-11-25, the owner): the result, *for now*, until the interfaces branch.*
   *Done (2026-12-02), by `interfaces` step 4c: generic number code is passed its type's
   operations and checks each step (`interfaces.md`).*
3. **The check's spelling on Python:** a call (`_cdy_i32(a + b)`), proposed, or inline
   (`n if lo <= (n := a + b) <= hi else ...`), the same speed measured (37 and 39 ns).
   **Proposed: a call:** shorter Python, one place for the message; inline if step 2's
   measure says otherwise.
   *Answer (2026-11-25, the owner): a call, inline if step 2's measure says so.*
4. **Infinity and not-a-number:** values in `math` (`math.INF`, `math.NAN`, Doubles),
   proposed, which `show` writes as `math.INF`, `(- 0.0 math.INF)` and `math.NAN`, a
   `Float`'s inside `(to-float ...)`: Candy that reads back, and evaluates to the value;
   or literals the reader knows (`inf`, `nan`), taking two names from every program; or
   `show` writing `inf` and `nan`, which don't read back. **Proposed: values in `math`,**
   as `math.PI` is: no new syntax, and rare enough that a long form costs nothing.
   *Answer (2026-11-25, the owner): values in `math`, `math.INF` and `math.NAN`.*
5. **Which errors are panics:** those in the table, each with its message (proposed), and
   a traceback only for a translator bug, or behind `CANDY_TRACEBACK=1`; or every Python
   exception a panic with Python's words, hiding translator bugs. **Proposed: the
   table,** each a rule of the spec that a second target implements with the same words.
   *Answer (2026-11-25, the owner): the table, and `CANDY_TRACEBACK=1`.*
6. **The conversions:** five, `to-int`, `to-long`, `to-byte`, `to-float`, `to-double`,
   each from any number type, in `system` (proposed), where the operators are, every file
   seeing them; or in `math`, imported by name; or Rust's one form, `(as Long x)`, a
   special form. **Proposed: five built-ins in `system`:** a number program needs them as
   it needs `+`, and five names are fewer than a new form. Looking forward: their
   type, `(Fn (number) Long)`, is already generic over `number`, so when `number`
   becomes an interface the names and types stay and no program changes; a generic
   `convert` (Rust's `From`) can come on top, in the library. A conversion is something
   each target supplies (the hardware's), which is what `system` holds, the porting
   surface. Changing one later is a few files the checks keep in step (`system.cdy`,
   `spelling.py`, `primitives.py`, `interp_builtins.cdy`, `library.builtins`); dropping
   one is two commits, as `host-macros` dropped `load-macros`.
   *Answer (2026-11-25, the owner): five built-ins in `system`.*
