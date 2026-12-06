# Type checking

status: stable, since: type-checker

The translator checks a program's types before it writes any Python
(`doc/hl_rqmt/type_checker.md`): every top-level name has its `sig` (`20-types.md`),
every built-in its type (`src/cdy/system.cdy`), and the types of locals are inferred. A
type error is the translator's error, at the form where it is found. The target's own
checker, mypy on Python, checks what the translator writes when asked (`--check`,
[[types.checking]]).

<a id="checking.errors"></a>
**Every type error is reported** (since `porting-surface`, [[B134]]), each on its own
line, in the order the checker finds them, and then the translation fails. A mistake is
reported once: where two types don't fit, what neither had settled is taken as `Any`
([[checking.any]]) from then on, so the places that meet it later aren't errors of their
own. The definition order ([[programs.def-order]]) is checked only once the types are
right, and its errors are all reported too.

```candy error
(sig f (Fn (Int) Int))
(defn f (n) (+ n "x"))
(sig k (Fn ((List Int)) Int))
(defn k (xs) (fold (fn (a b) (++ a b)) 0 xs))
(sig h String)
(def h (f 1))
```
```expect-error
line 2, column 18: argument 2 of +: expected Int, got String
line 4, column 34: argument 1 of ++: expected appendable, got Int
line 6, column 8: def h: expected String, got Int
```

<a id="checking.calls"></a>
## Calls

A call's arguments have its function's parameter types, and the call has its return
type. Calling something that isn't a function is an error.

```candy run
(sig twice (Fn (Int) Int))
(defn twice (n) (* 2 n))
(put (twice 21))
```
```expect
42
```

```candy errors
(import string ()) (put (string.to-int 1)) => argument 1 of string.to-int: expected String, got Int
(sig twice (Fn (Int) Int)) (defn twice (n) (* 2 n)) (put (twice "a")) => argument 1 of twice: expected Int, got String
(sig one Int) (def one 1) (put (one 2)) => expected a function, got Int
```

<a id="checking.definitions"></a>
## Definitions

A `def`'s value has its `sig`'s type, and a `defn`'s body its return type, its
parameters the parameter types. A type error is reported at the expression it is in,
literals and names too:

```candy error
(sig x Int)
(def x
  "a")
```
```expect-error
line 3, column 3: def x: expected Int, got String
```

```candy errors
(sig x Int) (def x "a") => def x: expected Int, got String
(sig f (Fn (Int) String)) (defn f (n) n) => defn f: expected String, got Int
(sig f (Fn (String) Int)) (defn f (s) (++ s 1)) => argument 2 of ++: expected String, got Int
```

<a id="checking.generics"></a>
## Generic functions

A `sig` with type variables (`(Fn (a a Bool) a)`) is generic: each use gives its type
variables fresh types, so one function works on `Int`s in one call and `String`s in the
next. Inside its own body a type variable is one fixed, unknown type, so the body can't
treat it as an `Int`, nor add or compare it, unless a built-in interface constrains it
([[checking.constraints]]).

```candy run
(sig pick (Fn (a a Bool) a))
(defn pick (x y left) (if left x y))
(put (pick 1 2 true) (pick "a" "b" false))
```
```expect
1 b
```

```candy errors
(sig f (Fn (a) a)) (defn f (x) (+ x 1)) => argument 1 of +: expected number, got a
(sig pick (Fn (a a Bool) a)) (defn pick (x y left) (if left x y)) (put (pick 1 "a" true)) => argument 2 of pick: expected Int, got String
```

<a id="checking.locals"></a>
## Locals

A local (a `let` binding, a `fn`'s parameter, a pattern's name) has no written type: the
checker infers it from how it is made and used. A local has one type, so a `fn` bound by
`let` isn't generic (*for now*: [[B133]]); a top-level `defn` with a generic `sig` is.

```candy run
(import string ())
(put (let ((n 3) (m (* n n))) (+ m 1)))
(put (string.join (map (fn (s) (++ s "!")) (List "hi")) ""))
(put (let ((sq (fn (x) (* x x)))) (sq 3)))
```
```expect
10
hi!
9
```

```candy errors
(put (let ((n 1)) (+ n "a"))) => argument 2 of +: expected Int, got String
(put (let ((id (fn (x) x))) (do (id 1) (id "a")))) => argument 1 of id: expected Int, got String
```

<a id="checking.if"></a>
## if

An `if`'s test is a `Bool` (no other value counts as true or false), and its two
branches have one type, the `if`'s. With no `else`, the `then` is a `Unit`, and so is the
`if`: it is for an effect, `(if loud (put x))` (*for now*: [[B138]]); a `cond` with no
`else` clause likewise ([[macros.cond]]: its last clause is an `if` with no `else`, which
the message names, *for now*, [[B156]]). A value that may be missing is a `(Maybe t)`
([[checking.maybe]]).

```candy run
(sig half (Fn (Int) (Maybe Int)))
(defn half (n) (if (= (* 2 (quot n 2)) n) (Some (quot n 2)) None))
(put (half 8) (half 7))
(sig loud Bool)
(def loud true)
(if loud (put "loud"))
```
```expect
(Some 4) None
loud
```

```candy errors
(put (if 1 2 3)) => if: the test is Int, not Bool
(put (if "" 2 3)) => if: the test is String, not Bool
(put (if true 1 "a")) => if: the branches are Int and String
(put (if true 1)) => if: with no else, the then is Int, not Unit
(put (cond (false 1))) => if: with no else, the then is Int, not Unit
```

<a id="checking.constraints"></a>
## Constraints: the built-in interfaces (since `collections`)

A type variable that a built-in interface constrains, `(where (Number a))` in its `sig`
([[interfaces.where]]), takes only the types the interface lists, *lasting*, as Elm's
constraint variables do. `system.cdy` declares the six:

| Interface | Takes |
|---|---|
| `Number` | `Int`, `Long`, `Byte`, `Float`, `Double` |
| `Integer` | `Int`, `Long`, `Byte` |
| `Floating` | `Float`, `Double` (the type `Float` has that name) |
| `Comparable` | the numbers, `String`, `Char` |
| `Appendable` | `String`, `(List a)` |
| `Equatable` (since `collections-2`) | every type but one that is or holds a function |

Until `interfaces`, a `sig` named the variable for its constraint, `(Fn (number) number)`;
now `number` is an ordinary type variable, and a message names a constraint as those
variables were named, lowercase: `expected number, got String`. Each constrained
variable is one type in a `sig`: `(sig add (Fn (a a) a) (where (Number a)))` takes two
numbers of one type, and two independent ones are two variables, `(where (Number a)
(Number b))`. A variable with two takes the narrower's types (`(Number a) (Comparable
a)` is a number), and two that neither is within are an error. So a generic function can
add or compare its arguments; inside its body, a `Number`'s variable is one unknown
number type, so it isn't an `Int` (a literal is, so `(+ x 1)` on one is an error); it
writes its type's `zero` and `one` ([[expr.zero]]), as `math.abs` and `list.sum` do. Any
other type variable takes any type.

```candy run
(sig twice (Fn (a) a) (where (Number a)))
(defn twice (x) (+ x x))
(sig biggest (Fn (a a) a) (where (Comparable a)))
(defn biggest (x y) (if (> x y) x y))
(sig grow (Fn (a a) a) (where (Number a) (Comparable a)))
(defn grow (x y) (if (< x y) (+ x y) y))
(put (twice 3) (twice 1.5) (biggest "ab" "b") (grow 1 2))
```
```expect
6 3.0 b 3
```

```candy errors
(sig f (Fn (a) a) (where (Number a))) (defn f (x) (++ x x)) => argument 1 of ++: expected appendable, got a
(sig f (Fn (a) a) (where (Number a) (Appendable a))) (defn f (x) x) => sig f: a can't be both number and appendable
(sig f (Fn (a) a) (where (Number a))) (defn f (x) x) (put (f "s")) => argument 1 of f: expected number, got String
(sig f (Fn (number) number)) (defn f (x) (+ x x)) => argument 1 of +: expected number, got number
(sig f (Fn (a:number) a)) (defn f (x) x) => a:number isn't a type variable's name: a constraint is (where (Number a))
```

`equatable` is what `=` and `!=` take ([[expr.equality]]), and the built-ins that compare
(`contains`, the prelude's `index-of`): a function, a list of them, or a
record or variant with one among its fields is no `equatable`. A generic function that
compares its arguments says so in its `sig`; an ordinary type variable, which takes any
type, can't be compared. Every other constraint's types are `equatable` but
`appendable`'s, whose lists may hold functions. Each use's type is checked once the
definition's types are known, so the error is at the use: `=: a function can't be
compared`, or the generic function's name.

```candy run
(sig total (Fn ((List a) a) a) (where (Number a)))
(defn total (xs zero) (fold (fn (a b) (+ a b)) zero xs))
(sig biggest (Fn (a a) a) (where (Comparable a)))
(defn biggest (a b) (if (> a b) a b))
(sig scale (Fn (a b) a) (where (Number a) (Number b)))
(defn scale (x n) x)
(put (total (List 1 2 3) 0) (total (List 1.5 2.5) 0.0) (biggest "ab" "b") (biggest 3 2) (scale 1 2.0))
(sig same (Fn (a a) Bool) (where (Equatable a)))
(defn same (x y) (= x y))
(put (same (List 1 2) (List 1 2)) (same "a" "b") (same (Some 1) (Some 1)))
```
```expect
6 4.0 b 3 1
true false true
```

```candy errors
(sig total (Fn ((List a) a) a) (where (Number a))) (defn total (xs z) z) (put (total (List "a") "b")) => argument 1 of total: expected (List number), got (List String)
(sig big (Fn (a a) a) (where (Comparable a))) (defn big (a b) a) (put (big true false)) => argument 1 of big: expected comparable, got Bool
(sig f (Fn (a) a) (where (Number a))) (defn f (x) (+ x 1)) => argument 2 of +: expected a, got Int
(sig f (Fn (a) a)) (defn f (x) (+ x x)) => argument 1 of +: expected number, got a
(sig f (Fn (a) Int) (where (Comparable a))) (defn f (x) (quot x 2)) => argument 1 of quot: expected integer, got a
(sig f (Fn (a Int) Bool) (where (Number a))) (defn f (x n) (< x n)) => argument 2 of <: expected a, got Int
(sig f (Fn (a) Bool) (where (Appendable a))) (defn f (x) (= x x)) => argument 1 of =: expected equatable, got a
(sig same (Fn (a a) Bool) (where (Equatable a))) (defn same (x y) (= x y)) (sig inc (Fn (Int) Int)) (defn inc (n) (+ n 1)) (put (same inc inc)) => same: a function can't be compared, got (Fn (Int) Int)
(sig has (Fn (a (List a)) Bool) (where (Equatable a))) (defn has (x xs) (contains x xs)) (sig fs (List (Fn (Int) Int))) (def fs empty-list) (put (has fs (List fs))) => has: a function can't be compared, got (List (Fn (Int) Int))
```

A generic function's `=` on an ordinary type variable is an error ([[B173]], fixed):

```candy error
(sig same (Fn (a a) Bool))
(defn same (x y) (= x y))
(sig inc (Fn (Int) Int))
(defn inc (n) (+ n 1))
(put (same inc inc))
```
```expect-error
argument 1 of =: expected equatable, got a
```

<a id="checking.operators"></a>
## Operators

The operators are typed built-ins, as any function, with built-in interfaces and rest
parameters ([[expr.rest]]), declared in `src/cdy/system.cdy`; Candy has no overloading.
`+`, `-` and `*` take a `Number`, `/` a `Floating`, `quot` and `mod` an `Integer`,
and `++` an `Appendable`, a `String` or a list ([[expr.append]]). The comparisons take
arguments of one type and give a `Bool`: `=` and `!=` any type but a function's
([[expr.equality]]), the orderings (`<`, `>`, `<=`, `>=`) a `Comparable` (lists and
records aren't ordered, *lasting*; [[B34]]). `and` and `or` take two
`Bool`s or more, and `not` one. Each argument is checked as a function's is, and its
error is at it. The number types don't mix: `(+ 1 1.0)` is an error.

```candy run
(put (+ 1 2) (++ "a" "b") (/ 7.0 2.0) (if (< 1 2 3) "yes" "no") (< "ab" "b") (< \a \b))
(put (len (++ (List 1) (List 2) (List 3))))
```
```expect
3 ab 3.5 yes true true
3
```

```candy errors
(put (+ 1 "a")) => argument 2 of +: expected Int, got String
(put (+ 1 1.0)) => argument 2 of +: expected Int, got Double
(put (- "a" "b")) => argument 1 of -: expected number, got String
(put (< 1 "a")) => argument 2 of <: expected Int, got String
(put (/ 7 2)) => argument 1 of /: expected float, got Int
(put (quot 1.0 2.0)) => argument 1 of quot: expected integer, got Double
(put (< true false)) => argument 1 of <: expected comparable, got Bool
(put (> (List 1) (List 2))) => argument 1 of >: expected comparable, got (List Int)
(deft V ((x Int))) (put (<= (V 1) (V 2))) => argument 1 of <=: expected comparable, got V
(put (>= nil nil)) => argument 1 of >=: expected comparable, got Unit
(put (and 1 true)) => argument 1 of and: expected Bool, got Int
(put (not "a")) => argument 1 of not: expected Bool, got String
(put (+ 1 2 (- 3 "x"))) => argument 2 of -: expected Int, got String
```

The error is at the argument, not the call ([[B135]]):

```candy error
(sig x Int)
(def x 1)
(put (+ x
  "b"))
```
```expect-error
line 4, column 3: argument 2 of +: expected Int, got String
```

<a id="checking.tup-lists"></a>
## Tuples aren't lists

A `(Tup t ...)` isn't a `(List t)`, even with its items all one type, *lasting*: a
tuple's size is its type's, a list's isn't. `(List item*)` writes a list, its items one
type ([[types.constructors]]). (Until `collections`, such a tuple was accepted as a list,
and `tup` wrote both.)

```candy run
(import string ())
(sig names (List String))
(def names (List "ann" "bo"))
(put (len names) (string.join names ","))
```
```expect
2 ann,bo
```

```candy errors
(sig xs (List String)) (def xs (Tup "ann" "bo")) => def xs: expected (List String), got (Tup String String)
(sig xs (List Int)) (def xs (Tup 1 "a")) => def xs: expected (List Int), got (Tup Int String)
```

<a id="checking.records"></a>
## Records

A record's constructor takes its fields' types, in order, and gives the record; `get`
names a field the record has, and has the field's type; `assoc` names fields it has,
each with a value of the field's type. A variant's constructor gives its sum, so `get` on
a sum names a field every variant has, with one type (*lasting*: a sum's value is one of
its variants, not known until it is matched, [[match.sum-types]]); in a `match` clause
on a local, the local is narrowed to the clause's variant ([[checking.narrowing]]).

```candy run
(deft V ((x Int) (y String)))
(put (get (V 1 "a") y))
(put (get (assoc (V 1 "a") x 2) x))
(deft (T a) (L ((v a))) (N ((v a) (n Int))))
(sig t (T Int))
(def t (N 3 4))
(put (+ (get t v) 1) (get (L "b") v))
```
```expect
a
2
4 b
```

```candy errors
(deft V ((x Int))) (put (get (V 1 2) x)) => (V ...) takes 1 field(s), got 2
(deft V ((x Int))) (put (V "a")) => argument 1 of V: expected Int, got String
(deft V ((x Int))) (put (get (V 1) z)) => get: V has no field z
(deft V ((x Int))) (put (get (assoc (V 1) x "a") x)) => assoc: field x of V: expected Int, got String
(put (get 1 x)) => get: Int has no fields
(deft S (A ((x Int))) (B ((y Int)))) (put (get (A 1) x)) => get: S has no field x
(deft S (A ((x Int))) (B)) (put (get (A 1) x)) => get: S has no field x
(deft S (A ((id Int) (x Int))) (B ((id String)))) (put (get (A 1 2) id)) => get: field id of S has different types in its variants
```

<a id="checking.narrowing"></a>
## Narrowing

In a `match` clause whose subject is a local, the local is of the clause's variant, so
`get` and `assoc` on it name the variant's own fields. Only the clauses narrow: not the
`else`, nor an `if` on a test (*for now*: [[B136]]); a subject that isn't a local isn't
narrowed (the clause's names read its fields). A variant isn't a type a program writes,
so where the local is passed or returned it is still of the sum.

```candy run
(import string ())
(deft S (A ((x Int) (id Int))) (B ((y String) (id Int))) (C))
(sig f (Fn (S) Int))
(defn f (s) (match s ((A _ _) (+ (get s x) (get s id))) ((B _ _) (string.len (get s y))) ((C) 0)))
(sig bump (Fn (S) S))
(defn bump (s) (match s ((A _ _) (assoc s x (+ (get s x) 1))) (else s)))
(put (f (A 1 2)) (f (B "abc" 1)) (f C) (bump (A 1 2)) (bump C))
(deft (T a) (L ((v a))) (N ((v a) (n Int))))
(sig g (Fn ((T Int)) Int))
(defn g (t) (match t ((N _ _) (+ (get t v) (get t n))) ((L _) (get t v))))
(put (g (N 1 5)) (g (L 3)))
```
```expect
3 3 0 (A 2 2) C
6 3
```

```candy errors
(deft S (A ((x Int))) (B ((y Int)))) (sig f (Fn (S) Int)) (defn f (s) (match s ((A _) (get s y)) (else 0))) => get: A has no field y
(deft S (A ((x Int))) (B ((y Int)))) (sig f (Fn (S) Int)) (defn f (s) (match s ((A _) 0) (else (get s x)))) => get: S has no field x
```

<a id="checking.order"></a>
## What is known when

The checker reads a call's arguments that aren't `fn`s first, then its `fn`s, so a
`fn`'s parameters already have types when its body is read: in `(map (fn (p) ...)
people)`, `p` is a person. A `get` or `assoc` on a value whose type isn't known yet is a
constraint on it, checked once its definition is: then the value's type must be known,
with the field, of the type the constraint found; one that met only `Any` is `Any`.

```candy run
(import string ())
(deft P ((name String)))
(put (string.join (map (fn (p) (get p name)) (List (P "ann"))) ","))
```
```expect
ann
```

```candy run
(deft P ((name String)))
(put (let ((name-of (fn (p) (get p name))) (rename (fn (p) (assoc p name "bo")))) (++ (name-of (P "ann")) (get (rename (P "x")) name))))
```
```expect
annbo
```

```candy errors
(put (fn (p) (get p name))) => get: the type of p isn't known here (name)
(deft P ((name String))) (put (let ((f (fn (p) (+ (get p name) 1)))) (f (P "a")))) => get: field name of P is String, not Int
(deft P ((name String))) (put (let ((f (fn (p) (assoc p name 1)))) (f (P "a")))) => assoc: field name of P is String, not Int
(deft P ((name String))) (put (let ((f (fn (p) (get p age)))) (f (P "a")))) => get: P has no field age
```

<a id="checking.match"></a>
## match

A `match`'s subject is of the sum its clauses take apart; each clause's names have their
fields' types; all the clauses (and the `else`) have one type, the `match`'s. A `Tup`
pattern takes a `(Tup ...)` with as many items as it has names, and only a tuple (or an
`Any`).

```candy run
(deft Shape (Circle ((r Int))) (Sq ((s Int))))
(sig size (Fn (Shape) Int))
(defn size (sh) (match sh ((Circle r) (* 3 r r)) ((Sq s) (* s s))))
(put (size (Circle 1)) (size (Sq 2)))
```
```expect
3 4
```

```candy errors
(deft S (A ((x Int))) (B)) (sig f (Fn (S) Int)) (defn f (s) (match s ((A x) x) ((B) "none"))) => match: the clauses are Int and String
(deft S (A) (B)) (put (match 1 ((A) 1) ((B) 2))) => match: the subject is Int, not S
(put (match (Tup 1 2) ((Tup a b c) a))) => a (Tup Int Int) has 2 items, not 3
(put (match (Tup 1 2 3) ((Tup a b) a))) => a (Tup Int Int Int) has 3 items, not 2
(deft P ((a Int) (b Int))) (put (let (((Tup x y) (P 1 2))) x)) => a Tup pattern takes a tuple, not a P
```

<a id="checking.maybe"></a>
## Maybe and nil

A `(Maybe t)` is the prelude's sum, `(Some v)` or `None` ([[library.maybe]]), checked as
any sum (*lasting*): a `t` isn't a `(Maybe t)`, nor is `nil`, which is only `Unit`'s
value; `match` takes one apart, `((Some v) ...)` naming the value, and `with-default`
gives the value or a fallback. A `(Maybe (Maybe t))` is two layers, `(Some None)` not
`None`.

```candy run
(sig some (Maybe Int))
(def some (Some 5))
(sig none (Maybe Int))
(def none None)
(put (with-default 0 some) (with-default 0 none) (match some ((Some v) (+ v 1)) ((None) 0)))
(sig two (Maybe (Maybe Int)))
(def two (Some None))
(put two (= two None))
```
```expect
5 0 6
(Some None) false
```

```candy errors
(sig m (Maybe Int)) (def m 5) => def m: expected (Maybe Int), got Int
(sig m (Maybe Int)) (def m nil) => def m: expected (Maybe Int), got Unit
(sig m (Maybe Int)) (def m (Some 1)) (put (+ m m)) => argument 1 of +: expected number, got (Maybe Int)
(sig n Int) (def n nil) => def n: expected Int, got Unit
(sig m (Maybe Int)) (def m (Some 1)) (put (+ 1 m)) => argument 2 of +: expected Int, got (Maybe Int)
```

<a id="checking.any"></a>
## Any

`Any` matches every type, both ways, and nothing passing through it is checked,
*lasting* ([[B18]]): it is the gradual escape hatch, for code that can't be typed yet.
No built-in is typed `Any` (since `interfaces`: a host's value has a host type,
[[types.host]]; *Tested in* `test_no_builtin_is_typed_any`), and neither the translator
nor the library writes it.

`Any` binds no type variable it meets, so a later use can still solve it; one that met
`Any` and nothing else is `Any` once its definition is checked, as gradual inference
defaults it (`(reverse a)` on an `a` typed `Any` is a `(List Any)`). One that met nothing
(a `fn` never called, an `empty-list` never added to) stays a type variable, which
Python writes `Any` (*for now*: [[B133]]). *Tested in* `test_unsolved_types` and
`test_every_node_is_typed` (`tst/py_cdy/test_self_host.py`): the type is in Core and the
Python annotations, not in what a program prints.

```candy run
(put (+ (at (List 41) 0) 1))
```
```expect
42
```
