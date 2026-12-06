# Expressions and functions

status: stable, since: imvp-py-translator

Names and calls, the operators, `do`, `if`, `cond`, `let`, `fn` and `defn`, and `Unit`.

```candy
(f arg*)
(do expr*)
(if test then else?)
(cond (test expr)+ (else expr)?)
(let ((name init)*) expr)
(fn (arg+) expr)
(defn name (arg+) expr)
```

<a id="expr.calls"></a>
## Names and calls

A name is a local (a `let` binding, an argument, a pattern's), a top-level definition, an
import's, the prelude's or a built-in. `(f arg ...)` calls `f` with the arguments,
evaluated first, left to right. A special form (`if`, `let`, ...) isn't a value: it can't
be passed, or bound to another meaning. A built-in's arity comes from its type
(`src/cdy/system.cdy`); `put` is a prelude macro ([[library.put]]), so it takes any
number of arguments, and writes them with a space between.

```candy run
(import string ())
(put (string.len "four") (+ 1 2))
```
```expect
4 3
```

```candy errors
(put nope) => unknown name nope
(put (f 1)) => unknown name f
(put if) => special form, not a value
(put (let ((if 1)) if)) => let name must be a name, not a special form
(put (len 1 2)) => takes 1 argument(s), got 2
```

<a id="expr.arithmetic"></a>
## Operators

The operators are typed built-ins, declared in `src/cdy/system.cdy`
([[checking.operators]]). `+`, `-`, `*`, `/`, `quot` and `mod` take two or more numbers
and fold left; `+` adds numbers only, and `++` joins strings and lists
([[expr.append]]). Their arguments have one type, and the number types don't mix
([[checking.operators]]). `/`
divides a `Float` or `Double`, giving the same type, *lasting* (`(/ 7 2)` is an error).
`quot` divides whole numbers rounding down, toward minus infinity, as Haskell's `div` and
Python's `//` do (*lasting*: [[B24]]; a target whose division truncates spells it
otherwise), and `mod` is its remainder, so that `a` is `(+ (* b (quot a b)) (mod a b))`:
it takes `b`'s sign, as Haskell's `mod` (*lasting*). There is no unary minus: a negative
number is a literal (`-5`), and `(- 0 x)` negates (*lasting*: [[B33]]). An integer
result out of its type's range panics ([[expr.overflow]]; [[syntax.numbers]] has the
sizes).

| Operators | Type |
|---|---|
| `+`, `-`, `*` | `(Fn (a a (Rest a)) a) (where (Number a))` |
| `/` | `(Fn (a a (Rest a)) a) (where (Floating a))` |
| `quot`, `mod` | `(Fn (a a (Rest a)) a) (where (Integer a))` |
| `++` ([[expr.append]]) | `(Fn (a a (Rest a)) a) (where (Appendable a))` |
| `=`, `!=` ([[expr.equality]]) | `(Fn (a a (Rest a)) Bool) (where (Equatable a))` |
| `<`, `>`, `<=`, `>=` ([[expr.comparisons]]) | `(Fn (a a (Rest a)) Bool) (where (Comparable a))` |
| `and`, `or` ([[expr.logic]]) | `(Fn (Bool Bool (Rest Bool)) Bool)` |
| `not` | `(Fn (Bool) Bool)` |

```candy run
(put (- 10 2 3) (* 2 3 4) (+ 1 2 3))
(put (/ 7.0 2.0) (/ 1.0f 4.0f) (quot 7 2) (quot -7 2))
(put (mod 7 2) (mod -7 2) (mod 7 -2) (mod 7l 4l))
```
```expect
5 24 6
3.5 0.25f 3 -4
1 1 -1 3l
```

```candy errors
(put (/ 7 2)) => argument 1 of /: expected float, got Int
(put (quot 7.0 2.0)) => argument 1 of quot: expected integer, got Double
(put (mod 1.0f 2.0f)) => argument 1 of mod: expected integer, got Float
(put (+ "a" "b")) => argument 1 of +: expected number, got String
```

<a id="expr.overflow"></a>
## Overflow

An integer operation whose result is out of its type's range ([[syntax.numbers]])
panics, naming the operator, the type and the operands, on every target (since
`numbers`; *lasting* as the default: a translation may one day choose a wrap instead,
one Candy defines, [[B238]]). `+`, `-`, `*` and `quot` can overflow (`quot` only the least
`Int` or `Long` divided by -1); a `Byte` is unsigned, so below 0 overflows too; `mod`
can't. So does `string.to-int` (and `string.to-long`) of a number out of range, in the
words a conversion uses ([[expr.conversions]]). A function generic over a number type,
`(where (Number a))` (`list.sum`, `math.abs`), checks each step too, at the type it is
called at (since `interfaces`, which passes it the type's operations,
[[interfaces.where]]): a step that overflows is a panic even if the result is in range.

```candy run
(put (+ 2147483646 1) (- -2147483647 1) (* 65536 32767) (quot -2147483647 -1))
(put (+ 9223372036854775806l 1l) (- 255b 255b) (* 15b 17b) (fold + 0 (List 2147483646 1)))
```
```expect
2147483647 -2147483648 2147418112 2147483647
9223372036854775807l 0b 255b 2147483647
```

```candy panic
(put (+ 2147483647 1))
```
```expect-panic
candy: +: Int overflow: 2147483647 + 1
```

```candy panic
(put (* 4611686018427387904l 2l))
```
```expect-panic
candy: *: Long overflow: 4611686018427387904 * 2
```

```candy panic
(sig there-and-back (Fn (a) a) (where (Number a)))
(defn there-and-back (x) (- (+ x x) x))
(put (there-and-back 1) (there-and-back 1.5))
(put (there-and-back 2000000000))
```
```expect-panic
candy: +: Int overflow: 2000000000 + 2000000000
```

```candy panic
(put (- 0b 1b))
```
```expect-panic
candy: -: Byte overflow: 0 - 1
```

```candy panic
(put (quot -2147483648 -1))
```
```expect-panic
candy: quot: Int overflow: -2147483648 quot -1
```

```candy panic
(put (fold * 1 (List 65536 65536)))
```
```expect-panic
candy: *: Int overflow: 65536 * 65536
```

```candy panic
(import list)
(put (list.sum (List 2147483647 1)))
```
```expect-panic
Int overflow
```

```candy panic
(import string ())
(put (string.to-int "2147483648"))
```
```expect-panic
candy: string.to-int: 2147483648 is out of range: an Int is -2147483648 to 2147483647
```

<a id="expr.floats"></a>
## Floats

A `Float` or `Double` is an IEEE 754 number, *lasting* ([[syntax.numbers]]), on every
target (since `numbers`): `/` by zero is infinity, with the sign of the two operands'
signs, and zero by zero is not a number; arithmetic past the largest number is infinity;
a comparison with not a number is false, `=` too, so it isn't equal to itself, and `!=`
true. Neither has a literal: `math.INF` and `math.NAN` are their `Double`s
([[library.math]]), negative infinity `(- 0.0 math.INF)`, and `show` writes them so
([[library.show]]).

```candy run
(import math ())
(put (/ 1.0 0.0) (/ -1.0 0.0) (/ 1.0 -0.0) (/ 0.0 0.0) (* 1.0e300 1.0e300) (/ 1.0f 0.0f))
(put (= math.NAN math.NAN) (!= math.NAN math.NAN) (< math.NAN 1.0) (<= math.NAN 1.0) (>= math.NAN 1.0))
(put (= math.INF (/ 1.0 0.0)) (< 1.0e308 math.INF) (fold / 1.0 (List 0.0)))
```
```expect
math.INF (- 0.0 math.INF) (- 0.0 math.INF) math.NAN math.INF (to-float math.INF)
false true false false false
true true math.INF
```

<a id="expr.zero"></a>
## A number type's zero and one

`zero` and `one` are a number type's 0 and 1, of the type expected where they are
(since `interfaces`; a literal `0` is an `Int`, [[syntax.numbers]]): `(the Long zero)`
is `0l`. So a function generic over a number type, `(where (Number a))`, can write them,
each its type's, passed in its dictionary ([[interfaces.where]]). A type never known is
an error, since the value depends on it.

```candy run
(sig cube (Fn (a) a) (where (Number a)))
(defn cube (x) (* x x x))
(sig sum-from-zero (Fn ((List a)) a) (where (Number a)))
(defn sum-from-zero (xs) (fold + zero xs))
(sig b Byte)
(def b one)
(put (the Int zero) (the Double one) b (+ zero 2))
(put (sum-from-zero (List 1.5f 2.5f)) (cube (the Int (+ one one))) (cube 3l))
```
```expect
0 1.0 1b 2
4.0f 8 27l
```

```candy errors
(put zero) => zero: the number type it is used at is never known
(sig f (Fn (Int) Int)) (defn f (n) (do (fn (y) (+ y one)) n)) => one: the number type it is used at is never known
(sig f (Fn (a) a)) (defn f (x) (+ x one)) => argument 1 of +: expected number, got a
(put (the String zero)) => the: the expression: expected String, got number
```

<a id="expr.conversions"></a>
## Conversions

A number changes type only by a conversion (since `numbers`; the number types don't mix,
[[checking.operators]]): `to-int`, `to-long`, `to-byte`, `to-float` and `to-double`, each
from any number type, *lasting*. A conversion to a wider type is exact; to a narrower one,
a value out of the type's range ([[syntax.numbers]]) panics, naming the conversion, the
value and the range; a float converted to an integer is truncated toward zero, and an
infinite one or not a number panics. `to-float` rounds to 32 bits ([[syntax.numbers]]).

| Call | Type | Gives |
|---|---|---|
| `(to-int x)` | `(Fn (a) Int) (where (Number a))` | `x` as an `Int` |
| `(to-long x)` | `(Fn (a) Long) (where (Number a))` | `x` as a `Long` |
| `(to-byte x)` | `(Fn (a) Byte) (where (Number a))` | `x` as a `Byte` |
| `(to-float x)` | `(Fn (a) Float) (where (Number a))` | `x` as a `Float` |
| `(to-double x)` | `(Fn (a) Double) (where (Number a))` | `x` as a `Double` |

```candy run
(put (to-long 7) (to-int 7l) (to-byte 200) (to-int 200b) (to-double 3) (to-float 2))
(put (to-int 2.9) (to-int -2.9) (to-long 1.0e18) (to-int 0.5f) (to-double 0.5f))
(put (+ (to-long 2147483647) 1l) (* (to-double 7) 0.5))
```
```expect
7l 7 200b 200 3.0 2.0f
2 -2 1000000000000000000l 0 0.5
2147483648l 3.5
```

```candy panic
(put (to-int 3000000000l))
```
```expect-panic
candy: to-int: 3000000000 is out of range: an Int is -2147483648 to 2147483647
```

```candy panic
(put (to-byte -1))
```
```expect-panic
candy: to-byte: -1 is out of range: a Byte is 0 to 255
```

```candy panic
(put (to-int 1.0e10))
```
```expect-panic
candy: to-int: 10000000000.0 is out of range: an Int is -2147483648 to 2147483647
```

```candy errors
(put (to-int "7")) => argument 1 of to-int: expected number, got String
(put (+ (to-long 1) 1)) => Long
```

<a id="expr.append"></a>
`++` (since `collections`) joins two strings or more, or two lists or more, of one type,
folding left: an `appendable` ([[checking.constraints]]). `+` is only for numbers,
*lasting*: joining isn't adding, and a target's `+` may not join (Rust's doesn't, on a
`Vec`).

```candy run
(put (++ "a" "b" "c") (++ (List 1) (List 2 3)) (len (++ (List 1) (List 2))))
```
```expect
abc (List 1 2 3) 2
```

```candy errors
(put (++ 1 2)) => argument 1 of ++: expected appendable, got Int
(put (++ "a" (List "b"))) => argument 2 of ++: expected String, got (List String)
(put (++ (List 1) (List "b"))) => argument 2 of ++: expected (List Int), got (List String)
```

<a id="expr.comparisons"></a>
The comparisons, `=`, `!=`, `<`, `>`, `<=` and `>=`, take two or more and chain:
`(< a b c)` is `a < b` and `b < c`.

```candy run
(sig yes (Fn (Bool) String))
(defn yes (b) (if b "yes" "no"))
(sig one Int)
(def one 1)
(sig two Int)
(def two 2)
(put (yes (< one two 3)) (yes (< one 3 two)) (yes (= two two 2)) (yes (!= one two)))
(put (yes (<= one one two)) (yes (<= two one)))
```
```expect
yes no yes yes
yes no
```

<a id="expr.equality"></a>
`=` and `!=` compare two values of one type ([[checking.operators]]) by their structure,
*lasting*: two lists with equal items, two tuples, two records of one type with equal
fields, two maps with equal pairs; two variants only if they are the same variant, with
equal fields. `Float`s and `Double`s compare as IEEE 754 does (`0.0` is `-0.0`, and not a
number isn't equal to anything, itself too: [[expr.floats]]). In a list, tuple, map or
record, whether a not-a-number item equals another is an implementation's, *lasting*
([[B246]]): on Python, `math.NAN` and the not a number `/` gives are one value, which a
structure takes as equal to itself, and one another operation makes (`(- math.INF
math.INF)`) is not.
Functions can't be compared, nor values holding one (a list of functions, or a record or
variant with one among its fields): an error when translated, a generic function's
comparison too, its arguments `equatable` ([[checking.constraints]]). Ordering (`<` and the
rest) is only for numbers, `String`s (by their characters' code points, as a `Char`) and
`Char`s ([[checking.operators]]).

```candy run
(import map ())
(deft S (A ((x Int))) (B ((x Int))) (C))
(deft V ((x Int) (y Int)))
(sig a S)
(def a (A 1))
(put (= a (A 1)) (= a (B 1)) (!= a (B 1)) (= C C) (= (V 1 2) (V 1 2)) (= (V 1 2) (V 2 1)))
(put (= (List 1 2) (List 1 2)) (= (Tup 1 "a") (Tup 1 "b")) (= 0.0 -0.0))
(put (contains (B 1) (List a (B 1))) (map.at (map.from (List (Tup a "a") (Tup (B 1) "b"))) (B 1)))
```
```expect
true false true true true false
true false true
true b
```

```candy errors
(sig f (Fn (Int) Int)) (defn f (n) n) (put (= f f)) => =: a function can't be compared, got (Fn (Int) Int)
(sig fs (List (Fn (Int) Int))) (def fs empty-list) (put (!= fs fs)) => !=: a function can't be compared
(deft F ((f (Fn (Int) Int)))) (deft S (A ((f F))) (B)) (put (= B B)) => =: a function can't be compared, got S
```

<a id="expr.logic"></a>
`and` and `or` take two or more and short-circuit: they stop at the first argument that
decides the result, and don't evaluate the rest, even when one needs statements first
(a `do`, whose earlier forms run for effect). `not` takes one. Their arguments are
`Bool`s, so the result is a `Bool` (*lasting*): Python's `or`, which gives an operand,
can't be seen.

```candy run
(sig yes (Fn (Bool) String))
(defn yes (b) (if b "yes" "no"))
(sig loud (Fn (String Bool) Bool))
(defn loud (msg val) (do (put msg) val))

(put (yes (and false (loud "and: never" true))))
(put (yes (or true (loud "or: never" false))))
(put (yes (and true (loud "and: second" true) (loud "and: third" false) (loud "and: never" true))))
(put (yes (or false (loud "or: second" false) (loud "or: third" true) (loud "or: never" true))))
(put (yes (not (and (loud "and: first" true) (do (put "and: last") true)))))

(sig check (Fn (Int) String))
(defn check (n) (if (or (< n 0) (do (put "  checking") (> n 10))) "out" "in"))
(put (check -1))
(put (check 5))
```
```expect
no
yes
and: second
and: third
no
or: second
or: third
yes
and: first
and: last
no
out
  checking
in
```

```candy errors
(put (or 1 5)) => or: expected Bool, got Int
(put (and true 5)) => and: expected Bool, got Int
```

<a id="expr.operator-arity"></a>
Each operator takes the number of arguments its type says: two or more, a rest parameter
([[expr.rest]]), and one for `not`.

```candy errors
(put (+ 1)) => (+ ...) takes at least 2 argument(s), got 1
(put (- 5)) => (- ...) takes at least 2 argument(s), got 1
(put (and true)) => (and ...) takes at least 2 argument(s), got 1
(put (not 1 2)) => (not ...) takes 1 argument(s), got 2
```

<a id="expr.operator-values"></a>
**An operator as a value** (since `collections`) is its function of two arguments, the
ones before its rest parameter ([[expr.rest]]), and `not` of one: `+` is an `(Fn (number
number) number)` ([[checking.operators]]), so `(fold + 0 xs)` adds. Where the type
expected asks for more, it takes them, as any function with a rest parameter does
(since `porting-surface`, [[B266]]): `(on3 +)` below passes an `(Fn (Int Int Int) Int)`,
and `<` of three is a chained comparison. `and` and `or` as
values evaluate both arguments, as any function does; only a call written out
short-circuits. `=` and `!=` as values are `(Fn (a a) Bool) (where (Equatable a))`, so a
function can't be compared through one either ([[checking.constraints]]).

```candy run
(put (fold + 0 (List 1 2 3)) (fold * 1.0 (List 2.0 3.0)) (fold ++ "" (List "a" "b")))
(put (fold quot 100 (List 2 5)) (fold and true (List true false)) (map not (List true false)))
(sig check (Fn ((Fn (Int Int) Bool) Int Int) Bool))
(defn check (f a b) (f a b))
(put (check < 1 2) (check >= 1 2) (check = 2 2) (check != 2 2) (let ((plus +)) (plus 1 2)))
(sig on3 (Fn ((Fn (Int Int Int) a) Int Int Int) a))
(defn on3 (f a b c) (f a b c))
(put (on3 + 1 2 3) (on3 - 10 2 3) (on3 < 1 2 3) (on3 < 1 3 2) ((the (Fn (String String String) String) ++) "a" "b" "c"))
```
```expect
6 6.0 ab
10 false (List false true)
true false true false 3
6 5 true false abc
```

```candy errors
(put (map + (List 1))) => got (Fn (number number) number)
(put ((the (Fn (Int) Int) +) 1)) => expected (Fn (Int) Int), got (Fn (number number) number)
(sig f (Fn (Int) Int)) (defn f (n) n) (put (let ((eq =)) (eq f f))) => =: a function can't be compared, got (Fn (Int) Int)
```

<a id="expr.conditionals"></a>
## do, if and cond

`(do expr ...)` evaluates its forms in order; its value is the last one's. `(if test then
else)` evaluates `then` or `else`; with no `else` the `then` is a `Unit`, an effect, and a
false test gives `nil`. The test is a `Bool`, and the branches have one type
([[checking.if]]).

`cond` is a macro (in `src/cdy/prelude_macros.cdy`, which every file gets), expanding into
nested `if`s: the first clause whose test is true gives the value. The last clause may be
`(else expr)`; with no `else`, the clauses are `Unit`s, and with no match the value is
`nil`.

```candy run
(sig sign (Fn (Int) String))
(defn sign (n) (cond ((< n 0) "negative") ((= n 0) "zero") (else "positive")))
(put (do (put "first") (sign -5)))
(put (if (> 2 1) "then" "else") (sign 0) (sign 7))
```
```expect
first
negative
then zero positive
```

```candy errors
(put (if 1)) => if: expected (if Expr Expr [Expr])
(put (if 1 2 3 4)) => if: expected (if Expr Expr [Expr])
(put (cond)) => cond: needs at least one (test expr) clause
(put (cond (else 1) (true 2))) => must be the last clause
```

<a id="expr.let"></a>
## let

`(let ((name init) ...) expr)` binds each name to its `init`'s value, in order, so an
`init` sees the names bound before it (like Scheme's `let*`), then evaluates `expr`. A
binding shadows an outer name of the same name, *lasting*: an outer local, or a top-level
one (a `def`, a `defn`, a built-in), which inside the `let` is the local and outside it
is unchanged (a `def` is a constant, [[programs.top-level]]). So does a function's
parameter, and a `match` clause's name. A binding's name can be a pattern
([[match.patterns]]) that matches every value of its type, an irrefutable one, which
takes the value apart: `((Tup q r) init)`, `((Vec x y) init)` (since `patterns`). One
that may not match, a literal or a variant of a sum, is an error: that is a `match`'s.
The old `((a b ...) init)`, a list of names, is an error since `patterns`: a tuple's
pattern is `(Tup a b ...)`.

```candy run
(sig x Int)
(def x 100)
(put (let ((x 1) (y (+ x 1))) (* x y)))
(put x)
(put (let (((Tup q r) (Tup 17 5))) (- q r)))
(deft Vec ((x Int) (y Int)))
(put (let (((Tup q (Vec a b)) (Tup 2 (Vec 3 4)))) (* q (+ a b))))
(sig f (Fn (Int) Int))
(defn f (x) (* x 2))
(put (f 3) (let ((map 7) (f 1)) (+ map f)) (f 3) x)
```
```expect
2
100
12
14
6 8 6 100
```

```candy errors
(put (let ((x)) x)) => let: expected (let ((Pattern Expr)*) Expr)
(put (let (x 1) x)) => let: expected (let ((Pattern Expr)*) Expr)
(put (let (((a b))) a)) => let: expected (let ((Pattern Expr)*) Expr)
(put (let (((q r) (Tup 17 5))) q)) => let: a tuple's pattern is (Tup q r), not a list of names
(put (let ((x 1)) 1 2)) => let: expected (let ((Pattern Expr)*) Expr)
(put (let (((Some v) (Some 1))) v)) => let: the pattern doesn't match every value: take it apart with match
(put (let (((Tup 0 b) (Tup 0 1))) b)) => let: the pattern doesn't match every value
(put (let (((Tup a a) (Tup 0 1))) a)) => let: names in a pattern must be different
(put (let (((Tup a b) 3)) a)) => a Tup pattern takes a tuple, not a Int
```

<a id="expr.functions"></a>
## fn and defn

`(fn (arg ...) expr)` is a function, closing over the names it uses. `(defn name (arg
...) expr)` defines a top-level function; its `sig` must be a function type with one type
per argument (`20-types.md`). Both take at least one argument, and their body is exactly
one form (`do` for more). A function with no real input takes a `Unit` argument, as in
ML: `(defn run (_) ...)`, called as `(run nil)`. `defn` may become a macro over `def` and
`fn` (*for now*, a special form). A parameter can be an irrefutable pattern, as a `let`
binding's name can, which takes its argument apart (since `patterns`); the names of all
the parameters are bound once each.

```candy run
(sig adder (Fn (Int) (Fn (Int) Int)))
(defn adder (n) (fn (m) (+ n m)))
(put ((adder 2) 3))
(put ((fn (x) (* x 2)) 4))

(sig seven (Fn (Unit) Int))
(defn seven (_) 7)
(put (seven nil))
```
```expect
5
8
7
```

```candy run
(deft Vec ((x Int) (y Int)))
(sig dot (Fn (Vec Vec) Int))
(defn dot ((Vec a b) (Vec c d)) (+ (* a c) (* b d)))
(put (dot (Vec 1 2) (Vec 3 4)) (map (fn ((Tup k v)) (* k v)) (List (Tup 2 3) (Tup 4 5))))
```
```expect
11 (List 6 20)
```

<a id="expr.rest"></a>
**A rest parameter** (since `collections`): a `defn` whose `sig`'s last argument type is
`(Rest t)` takes any number of `t`s there, zero or more, after the arguments before it,
*lasting*. The parameter carries no marker: the `sig` says which it is. In the body it is
a `(List t)` of the arguments from there on; each of those is checked against `t`, and
too few arguments is an error. A list isn't spread over it: `(sum (List 1 2))` passes one
argument (no `apply`, *for now*). `(Rest t)` is only for the last argument of a `sig`'s
function type, or a `the`'s, and a `fn` takes one under `the` ([[expr.the]]; since
`patterns`). Used as a value, a function with a rest parameter is the function of as
many arguments as the type expected there takes, if that is at least those before the
rest, the others going into the rest (since `patterns`): `(twice sum)` below passes an
`(Fn (Int) Int)`, `(on-pair sum)` an `(Fn (Int Int) Int)`. With no such type it is the
function of its arguments before the rest; an operator as a value too (since
`porting-surface`, [[B266]]; [[expr.operator-values]]).

```candy run
(sig sum (Fn (Int (Rest Int)) Int))
(defn sum (first more) (fold (fn (a b) (+ a b)) first more))
(sig names (Fn ((Rest String)) (List String)))
(defn names (ns) ns)
(sig twice (Fn ((Fn (Int) Int)) Int))
(defn twice (f) (f (f 1)))
(sig on-pair (Fn ((Fn (Int Int) Int)) Int))
(defn on-pair (f) (f 3 4))
(put (sum 1) (sum 1 2 3) (names) (names "a" "b") (twice sum) (on-pair sum))
```
```expect
1 6 (List) (List "a" "b") 1 7
```

```candy errors
(sig sum (Fn (Int (Rest Int)) Int)) (defn sum (n ns) n) (put (sum)) => (sum ...) takes at least 1 argument(s), got 0
(sig sum (Fn (Int (Rest Int)) Int)) (defn sum (n ns) n) (put (sum 1 2 "x")) => argument 3 of sum: expected Int, got String
(sig sum (Fn (Int (Rest Int)) Int)) (defn sum (n ns) n) (put (sum (List 1 2))) => argument 1 of sum: expected Int, got (List Int)
(sig f (Fn ((Rest Int) Int) Int)) (defn f (ns n) n) => (Rest t) is only for the last argument of a sig's or a the's function type
(sig f (Fn ((Fn ((Rest Int)) Int)) Int)) (defn f (g) 1) => (Rest t) is only for the last argument of a sig's or a the's function type
(sig f (Fn ((Rest Int Int)) Int)) (defn f (ns) 1) => bad rest type: expected (Rest Type)
(sig f (Fn ((Rest Int)) Int)) (def f 3) => def f: only a fn takes a rest parameter
(sig sum (Fn (Int Int (Rest Int)) Int)) (defn sum (a b ns) a) (put (map sum (List 1))) => got (Fn (Int Int) Int)
(put (map + (List 1 2))) => got (Fn (number number) number)
```

<a id="expr.the"></a>
## the

`(the Type expr)` is `expr`, checked as `Type` (Common Lisp's and Idris's `the`; since
`patterns`). Its type is written as a `sig`'s is, and its type variables are fresh at each
`the`, as a `sig`'s are where its name is used. Anywhere a type helps, it says one: `(the
(List Int) empty-list)`. A `fn` under `the` whose type's last argument is `(Rest t)`
takes a rest parameter ([[expr.rest]]), and so does a `def` whose `sig` says so, its
value a `fn`: called by its name, or as the `the` itself, it takes any number of `t`s
there; as a value, bound by `let` or passed on, it is the function of the arguments
before the rest, as a `defn`'s is.

```candy run
(sig total (Fn ((Rest Int)) Int))
(def total (the (Fn ((Rest Int)) Int) (fn (ns) (fold + 0 ns))))
(sig count (Fn ((Rest String)) Int))
(def count (fn (xs) (len xs)))
(sig on-five (Fn ((Fn (Int) Int)) Int))
(defn on-five (f) (f 5))

(put (total) (total 1 2 3) (count "a" "b"))
(put ((the (Fn (Int (Rest Int)) Int) (fn (a more) (+ a (len more)))) 10 1 1))
(put (on-five (the (Fn (Int (Rest Int)) Int) (fn (a more) (* a 2)))))
(put (len (the (List Int) empty-list)) (the Int 3))
```
```expect
0 6 2
12
10
0 3
```

```candy errors
(put (the Int "a")) => the: the expression: expected Int, got String
(put (the Int)) => the: expected (the Type Expr)
(put (the Nope 1)) => unknown type Nope
(put (the (Fn ((Rest Int)) Int) 3)) => the: only a fn takes a rest parameter, (Rest t)
(put (the (Fn ((Rest Int) Int) Int) (fn (a b) b))) => (Rest t) is only for the last argument of a sig's or a the's function type
(put ((the (Fn (Int (Rest Int)) Int) (fn (a m) a)) 1 "x")) => argument 2 of the function: expected Int, got String
(put (let ((g (the (Fn (Int (Rest Int)) Int) (fn (a m) a)))) (g 1 2))) => (g ...) takes 1 argument(s), got 2
```

<a id="expr.tail-calls"></a>
A `defn` that calls itself in tail position runs as a loop, so it can recur any number of
times, unless it has a rest parameter. Other recursion (not in tail position, mutual, in
a `defn` that makes a `fn`, or with a rest parameter) may use the host's stack, and how
deep it can go is an implementation's (since `interpreter`; *lasting*: [[B37]]): about
1000 calls on the Python target, about 130 on the interpreter, which spends a few of the
host's frames on a call but runs every tail call as a loop.

```candy run
(sig count (Fn (Int Int) Int))
(defn count (n acc) (if (= n 0) acc (count (- n 1) (+ acc 1))))
(put (count 100000 0))
```
```expect
100000
```

<a id="expr.function-shape"></a>
A `fn` or `defn` with no argument, or a body of more than one form, is an error:

```candy errors
(put (fn () 1)) => at least one
(put (fn (x) 1 2)) => fn: expected (fn (Pattern*) Expr)
(put ((fn (x x) x) 1 2)) => names in a pattern must be different: x is a parameter twice
(sig f (Fn (Int Int) Int)) (defn f (x x) x) => names in a pattern must be different: x is a parameter twice
(sig f (Fn ((Tup Int Int) Int) Int)) (defn f ((Tup a b) a) a) => names in a pattern must be different: a is a parameter twice
(sig f (Fn (Int (Tup Int Int)) Int)) (defn f (a (Tup a b)) a) => a parameter: names in a pattern must be different
(sig f (Fn ((Maybe Int)) Int)) (defn f ((Some v)) v) => a parameter's pattern doesn't match every value
(put ((fn (1) 1) 1)) => a parameter must be a name or a pattern
(sig f (Fn (Int) Int)) (defn f () 1) => defn f: at least one argument is needed
(sig f (Fn (Int) Int)) (defn f (x) 1 2) => defn: expected (defn Name (Pattern*) Expr)
```

<a id="expr.unit"></a>
## Unit and nil

`Unit` is the type with one value, `nil`: the value of an effect, such as `put`, of an
`if` with no `else` (whose `then` is a `Unit`, [[checking.if]]), of `(do)`, and of a
`def` form itself. A value
that may be missing is a `(Maybe a)`, whose missing value is `None`, not `nil`
([[checking.maybe]]).

```candy run
(sig loud Bool)
(def loud false)
(put (if loud (put "never")) (do))
(sig m (Maybe Int))
(def m None)
(put (= m None))
```
```expect
nil nil
true
```
