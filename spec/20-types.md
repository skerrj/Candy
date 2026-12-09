# Types, definitions and records

status: stable, since: imvp-py-translator

The type names, `sig` and `def`, records (`deft` with one field list) with `get` and
`assoc`, and tuples. Functions (`defn`, `fn`) are in `40-expressions.md`, and sum types
in `30-match.md`.

```candy
(sig name Type)
(def name init)
(deft Name ((field Type)*))
(deft (Name tvar+) ((field Type)*))
(get expr field)
(assoc expr field value (field value)*)
(Tup expr+)
```

<a id="types.table"></a>
## Types

| Type | Values |
|---|---|
| `Int`, `Long`, `Byte` | whole numbers: 32 and 64 bits signed, 8 unsigned ([[syntax.numbers]]) |
| `Float`, `Double` | floating-point numbers: 32 and 64 bits |
| `Bool` | `true`, `false` |
| `Char`, `String` | a character, text |
| `Unit` | `nil` only |
| `(List a)` | a list of `a`s, of any length |
| `(Tup a b ...)` | a fixed-size tuple: an `a`, then a `b`, ... |
| `(Map k v)` | a map from `k`s to `v`s |
| `(Maybe a)` | `(Some v)`, with an `a`, or `None`: the prelude's sum ([[library.maybe]]) |
| `(Result a e)` | `(Ok v)`, with an `a`, or `(Err err)`, with an `e`: the prelude's sum ([[library.errors]]) |
| `(Fn (a b ...) r)` | a function from an `a`, a `b`, ... to an `r` |
| `(Fn (a (Rest b)) r)` | in a `sig`, a function from an `a` and any number of `b`s ([[expr.rest]]) |
| `Name`, `(Name a ...)` | a `deft` type, possibly generic |
| `HostFn` | a host's value, which only the host looks into ([[types.host]]) |
| `Any` | anything: an escape hatch, which turns checking off |

Type names are Capitalised; lowercase names in a type are type variables (`a`, `b`), so a
function can be generic:

```candy run
(sig id (Fn (a) a))
(defn id (v) v)
(put (id 3) (id "three"))
```
```expect
3 three
```

<a id="types.exist"></a>
Every type a program writes must exist, with as many arguments as it takes: a built-in
type (declared in `src/cdy/system.cdy`, each as a bodiless `deft`: `(deft (List a))` takes
one), one the file defines or imports, or `Tup`, which takes any number. A type
variable needs no declaration. A sum's variants are its constructors, not types, and a
value isn't a type either, nor a sum's name a value (its variants are).

```candy errors
(sig x Foo) (def x 1) => unknown type Foo
(sig x (List)) (def x 1) => List takes 1 type argument(s), got 0
(sig x (Maybe Int Int)) (def x 1) => Maybe takes 1 type argument(s), got 2
(sig x (Int String)) (def x 1) => Int takes 0 type argument(s), got 1
(deft Shape (Circle ((r Double)))) (sig s (Shape Int)) (def s (Circle 1.0)) => Shape takes 0 type argument(s), got 1
(deft (Box a) ((item a))) (sig b Box) (def b (Box 1)) => Box takes 1 type argument(s), got 0
(deft P ((x Foo))) => unknown type Foo
(deft S (A ((x Int))) (B ((y Int)))) (sig a A) (def a (A 1)) => A is a variant of S, not a type
(sig X Int) (def X 1) (sig a X) (def a 1) => X is a value, not a type
(deft S (A) (B)) (put S) => S is a type, not a value
```

<a id="types.checking"></a>
**Types are checked by the translator**, before it writes any Python: a type error is the
translator's error, at the form where it is found (the rules are in `25-checking.md`). It
checks that each type exists, with its number of arguments ([[types.exist]]), and a
type's shape where it needs it (a function type for `defn`, below). A target may have a
static checker of its own, which the translator runs on what it wrote when asked
(`--check`; since `porting-surface`, *lasting*: [[B125]]): on Python, each type becomes a
Python annotation, and `mypy --strict` checks the translation, which checks that the
translator writes well-typed Python. *Tested in* `tst/py_cdy/test_spec.py`'s
`test_target_check`, which runs on every example.

<a id="types.sig"></a>
## sig and def

`(sig name Type)` gives a top-level name its type. Every top-level `def` and `defn` needs
one, anywhere before its definition, one per name. `(def name init)` defines a value; the
initial value is required. Both are top level only (`10-programs.md`), and a name is
defined once. A `def` is a constant (*lasting*, [[programs.top-level]]).
A `sig` may end with `(where (Interface a) ...)`, constraining its type variables
([[interfaces.where]]).

A top-level function can call one defined after it, but a value is only there once its
`def` has run (forms run in order), so using it earlier is an error
([[programs.def-order]]).

```candy run
(sig double (Fn (Int) Int))
(sig quad (Fn (Int) Int))
(defn quad (n) (double (double n)))
(defn double (n) (* n 2))

(sig x Int)
(def x (quad 3))
(put x)
```
```expect
12
```

```candy errors
(def x 1) => x needs a (sig x Type)
(sig x) => sig: expected (sig Name Type [Form])
(sig 1 Int) => sig: expected (sig Name Type [Form])
(sig y Int) => sig for y, but no def or defn of y in this file
(sig x Int) (def x 1) (sig x Int) => sig for x comes after its definition
(sig x Int) (sig x Int) (def x 1) => more than one sig
(sig x Int) (def x 1) (def x 2) => defined more than once: x
(sig x Int) (def x) => def: expected (def Name Expr)
(def (x) 1) => def: expected (def Name Expr)
(sig x (Fn Int)) (def x 1) => bad function type: expected (Fn (Arg+) Ret)
(sig f Int) (defn f (x) x) => its sig must be a function type with one type per argument
(sig f (Fn (Int) Int)) (defn f (x y) x) => one type per argument
(sig x (Rest Int)) (def x 1) => (Rest t) is only for the last argument of a sig's or a the's function type
(deft R ((xs (Rest Int)))) => (Rest t) is only for the last argument of a sig's or a the's function type
```

<a id="types.records"></a>
## Records

A record is a `deft` with one field list: each field a name and its type. The type's
name is also its constructor, taking the fields in order. `get` reads a field, and
`assoc` makes a copy with fields replaced, written as flat `field value` pairs; neither
evaluates the field's name. A record's (or a variant's) fields have different names, and
so do a type's type variables (*lasting*); a constraint is on the functions that need it
([[checking.constraints]]), not on the type. Two fields can't be one name in Python (`a-b`
and `a_b`, as for top-level names, `[[syntax.python-names]]`), and a field can't start
with `_` in Python (`_x`, `-x`; *for now*: [[B113]]). A record is immutable (*for now*:
`doc/hl_rqmt/mutation_optimization.md`). A record can be generic.

```candy run
(deft Vec ((x Int) (y Int)))

(sig v Vec)
(def v (Vec 1 2))
(sig w Vec)
(def w (assoc v x 3 y 4))
(put (get v x) (get v y))
(put (get w x) (get w y))

(deft (Box a) ((item a)))
(put (get (Box "boxed") item))
```
```expect
1 2
3 4
boxed
```

```candy errors
(deft V) => deft: expected (deft Name ((field Type)+))
(deft v ((x Int))) => deft: type names are Capitalised, not v
(deft s (A) (B)) => deft: type names are Capitalised, not s
(deft V ((x))) => deft: field must be (name Type)
(deft V ((x Int))) (deft V ((y Int))) => defined more than once: V
(deft V ((x Int) (x Int))) => deft V: field names must be different (x)
(deft S (A ((x Int) (y Int) (x Int))) (B)) => deft S, variant A: field names must be different (x)
(deft (P a a) ((x a))) => deft P: type variables must be different (a)
(deft V ((a-b Int) (a_b Int))) => deft V: fields a-b and a_b are one name in Python (a_b)
(deft V ((_x Int))) => deft V: field _x can't start with _ in Python (_x)
(deft S (A) (B ((-x Int)))) => deft S, variant B: field -x can't start with _ in Python (_x)
(put (get 1)) => get: expected (get Expr Name)
(put (assoc 1 x)) => assoc: expected (assoc Expr Name Expr Expr*)
(put (assoc 1 x 2 y)) => expected (assoc obj field value
```

A record constructor's arguments, and the fields `get` and `assoc` name, are checked with
the types ([[checking.records]]).

<a id="types.tuples"></a>
## Tuples

`(Tup expr+)` makes a fixed-size tuple of at least one item, typed `(Tup a b ...)`
([[types.constructors]]). A tuple is taken apart with a `Tup` pattern, in `match` or a
`let` binding (`30-match.md`), and only so, *lasting*: `at` takes a list, not a tuple,
since a tuple item's type depends on its position, and a tuple's size is its type's, so
`len` takes a list too.

```candy run
(sig p (Tup Int String Int))
(def p (Tup 1 "two" 3))
(put (let (((Tup _ name _) p)) name))
```
```expect
two
```

```candy errors
(put (Tup)) => at least one item
(put (at (Tup 1 "two") 0)) => argument 1 of at: expected (List
(put (len (Tup 1 "two"))) => argument 1 of len: expected (List
```

<a id="types.constructors"></a>
## Constructors

A type's name is its constructor, *lasting*: a record's or variant's, taking its fields
in order ([[types.records]], [[match.sum-types]]), and the built-in types' too. `(List
item*)` is a list, its items one type (`(List)` is empty, and `(List x)` the one way to
make a list of one item: `to-list` is gone, [[B174]]), as if `List` had a rest
parameter, `(Fn ((Rest a)) (List a))` ([[expr.rest]]), and `(Tup item+)` a tuple. A
record's or variant's constructor is also a value, and so is `List` (since `patterns`):
a function with a rest parameter, which as a value takes as many items as the type
expected there asks for, `(map List xs)` one ([[expr.rest]]). `Tup` is no value,
*lasting*: its type is its number of items. A value is shown as its constructor applied
to its parts ([[library.show]]). Literals for the collections, as sugar over these, are
for later (`doc/hl_rqmt/python_complete.md`, `collections`).

```candy run
(sig xs (List Int))
(def xs (List 1 2 3))
(sig e (List String))
(def e (List))
(put xs e (len xs) (List (List 1) (List)))
(put (Tup 1 "a") (match (Tup 2 "b") ((Tup n s) (+ n 1))))
```
```expect
(List 1 2 3) (List) 3 (List (List 1) (List))
(Tup 1 "a") 3
```

```candy run
(put (map List (List 1 2)))
(put (map (fn ((Tup a b)) ((the (Fn (Int Int) (List Int)) List) a b)) (zip (List 1 2) (List 3 4))))
(let ((one List)) (put (the (List Int) (one))))
```
```expect
(List (List 1) (List 2))
(List (List 1 3) (List 2 4))
(List)
```

```candy errors
(put (List 1 "a")) => List: an item: expected Int, got String
(put List) => show: a function can't be shown
(put (len Tup)) => unknown name Tup
```

<a id="types.host"></a>
## Host types

Some values belong to the host: Candy passes them along but never looks inside. A
declaration module declares the type of such a value with no definition, `(deft
HostFn)`: a host type (since `interfaces`; before, such a value was typed `Any`, which
checks nothing, [[B49]]). It has no constructor and no fields, so only the module's
built-ins make one or take one, and a file sees it only if it imports the module
([[programs.import]]). Since Candy can't see what's inside, a host value isn't data:
comparing one with `=` is an error, in a list or a record's field too ([[B309]]), and so
is showing one.

A host type that is data, whose contents Candy reads through its module's built-ins, may
be given `=` by its module, with a bodiless `(instance (Equatable (Seq a)))` after its
`deft`: two of them are equal when their contents are, as two lists are (since
`kernel-structures`; the translator's `seq.Seq`, `doc/hl_rqmt/kernel_structures.md`). A
handle such as `HostFn` is given none.

`translator`'s `HostFn` is the one handle so far (the translator's own structures,
`seq.Seq` and `table.Table`, are host types too, but data). The translator finds its own
directory, where
its library is, by asking the host where one of its functions is defined: `(module-dir
(host-fn sym-name))`. `host-fn` makes a function into a `HostFn`, a handle for the host
to look at, not a function to call.

```candy errors
(import translator) (put (= (host-fn not) (host-fn not))) => =: a host's value can't be compared, got HostFn
(import translator) (put (= (List (host-fn not)) empty-list)) => =: a host's value can't be compared, got (List HostFn)
(import translator) (deft Box ((h HostFn))) (put (= (Box (host-fn not)) (Box (host-fn not)))) => =: a host's value can't be compared, got Box
(import translator) (put (host-fn not)) => show: a host's value can't be shown, got HostFn
(import translator) (sig h HostFn) (def h not) => def h: expected HostFn, got (Fn (Bool) Bool)
(sig h HostFn) (def h 1) => HostFn is declared by translator, which this file doesn't import: (import translator)
(import translator) (put (HostFn)) => HostFn is a type, not a value
(deft HostFn) => deft: expected (deft Name ((field Type)+))
```
