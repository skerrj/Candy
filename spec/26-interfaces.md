# Interfaces

status: stable, since: interfaces

An interface declares operations over a type; an instance gives them for one type; and
a `sig`'s `where` constrains its type variables to types that have an instance
(`doc/hl_rqmt/interfaces.md`). A generic function may use an operation of an interface
its type variable is constrained by, and a call of it needs the instance for the type it
is called at. An instance is chosen by the types, as the program is translated, so a
call at a known type costs no more than a plain function's.

```candy
(interface (Name tvar) (requires (Interface tvar)+)? (sig op Type)+)
(instance (Interface Type) (defn op (arg+) body)+ (def op init)*)
(sig name Type (where (Interface tvar)+))
```

<a id="interfaces.declare"></a>
## Declaring an interface

`(interface (Name a) (sig op Type) ...)` names one type variable, `a`, and declares at
least one operation, each a `sig` whose type holds `a` (a value too: `(sig zero a)`).
Each operation is a top-level name of the module, as a `defn`'s is, so it can't be
defined again there, and an importer writes it qualified, `geo.area`, as any name. An
interface's name is Capitalised, its type variable lowercase and not a constraint's
name; `interface` is top level only.

```candy run
(interface (Shape a)
  (sig area (Fn (a) Double))
  (sig label (Fn (a) String)))

(deft Square ((side Double)))
(instance (Shape Square)
  (defn area (s) (* (get s side) (get s side)))
  (defn label (_) "square"))

(put-line (format "{(label (Square 2.0))}: {(area (Square 2.0))}"))
```
```expect
square: 4.0
```

```candy errors
(interface (shape a) (sig area (Fn (a) Double))) => interface: names are Capitalised, not shape
(interface (Shape A) (sig area (Fn (A) Double))) => interface Shape: A must be a type variable
(interface (Shape number) (sig area (Fn (number) Double))) => interface Shape: number is a constraint's name; use another
(interface (Shape a)) => interface Shape: needs at least one operation, (sig op Type)
(interface (Shape a) (sig area (Fn (Int) Double))) => interface Shape: the type of area doesn't hold a
(interface (Shape a) (sig area (Fn (a) Double)) (defn f (x) 1.0)) => interface Shape: expected (sig op Type) or (requires (Interface a) ...)
(interface (Shape a) (sig area (Fn (a) Double))) (sig area (Fn (Int) Int)) (defn area (x) x) => defined more than once: area
(sig f (Fn (Int) Int)) (defn f (x) (do (interface (Shape a) (sig area (Fn (a) Double))) x)) => interface is only allowed at top level
```

<a id="interfaces.requires"></a>
An interface may require others, `(requires (Number a))`: a type has it only if it has
those too, and a constraint `(Integer a)` gives their operations as well.

```candy run
(interface (Named a) (sig label (Fn (a) String)))
(interface (Shape a) (requires (Named a)) (sig area (Fn (a) Double)))

(deft Square ((side Double)))
(instance (Named Square) (defn label (_) "square"))
(instance (Shape Square) (defn area (s) (* (get s side) (get s side))))

(sig describe (Fn (a) String) (where (Shape a)))
(defn describe (x) (format "{(label x)}: {(area x)}"))

(put-line (describe (Square 3.0)))
```
```expect
square: 9.0
```

```candy errors
(interface (Shape a) (sig area (Fn (a) Double))) (interface (Solid a) (requires (Shape b)) (sig vol (Fn (a) Double))) => interface Solid: requires: b isn't its type variable, a
(interface (Solid a) (requires (Int a)) (sig vol (Fn (a) Double))) => Int is not an interface
(interface (Ord a) (requires (Comparable a)) (sig cmp (Fn (a a) Int))) => interface Ord: requires Comparable, a built-in interface: not yet
(interface (Named a) (sig label (Fn (a) String))) (interface (Shape a) (requires (Named a)) (sig area (Fn (a) Double))) (deft Sq ((s Double))) (instance (Shape Sq) (defn area (x) 1.0)) => instance Shape for Sq: needs an instance of Named for Sq, which Shape requires
```

<a id="interfaces.instance"></a>
## Instances

`(instance (Interface Type) ...)` gives each of the interface's operations for `Type`,
once, a `defn` or a `def`, typed as the interface's `sig` says with `Type` for its type
variable. `Type` is a named type, its arguments, if any, type variables, each once
(`(instance (Shape (Box a)) ...)`; an instance that needs a constraint on them is later,
*for now*). A type has at most one instance of an interface in a program.

```candy errors
(interface (Shape a) (sig area (Fn (a) Double)))
(deft Sq ((s Double)))
---
(instance (Shape Sq)) => instance Shape for Sq: no definition of area
(instance (Shape Sq) (defn area (x) 1.0) (defn foo (x) 1.0)) => instance Shape for Sq: foo is not an operation of the interface
(instance (Shape Sq) (defn area (x) 1.0) (defn area (x) 2.0)) => instance Shape for Sq: area is defined twice
(instance (Shape Sq) (defn area (x) 1.0)) (instance (Shape Sq) (defn area (x) 2.0)) => instance Shape for Sq: there is one already
(instance (Sq Sq) (defn area (x) 1.0)) => Sq is not an interface
(instance (Shape b) (defn area (x) 1.0)) => instance Shape: the type must be a named type
(instance (Shape (List Int)) (defn area (x) 1.0)) => instance Shape for List: the type's arguments are type variables, each once
(instance (Shape Sq) (defn area () 1.0)) => instance Shape for Sq: at least one argument is needed
(instance (Shape Sq) (sig area (Fn (Sq) Double))) => instance Shape for Sq: expected (defn op (args+) body) or (def op init)
(instance (Shape Sq) (defn area (x) "big")) => defn area: expected Double, got String
(instance (Shape Sq) (defn area (x y) 1.0)) => instance Shape for Sq: area takes 1 argument(s), as the interface says
(instance (Comparable Sq) (defn cmp (x) 1)) => instance Comparable: Comparable is built in; its instances are the built-in types'
```

<a id="interfaces.order"></a>
**An instance is a definition in its place** ([[programs.def-order]]): a `def`'s initial
value or a top-level expression that uses it, through an operation or a function
constrained by its interface, must come after it; an instance's `def` may use the values
defined before it. The body of a function that nothing runs at the start may use any
instance, as it may any name.

```candy run
(deft Sq ((s Double)))
(sig BASE Double)
(def BASE 2.0)
(interface (Zero a) (sig zero a))
(instance (Zero Sq) (def zero (Sq BASE)))
(put (the Sq zero))
```
```expect
(Sq 2.0)
```

```candy errors
(interface (Shape a) (sig area (Fn (a) Double)))
(deft Sq ((s Double)))
(sig f (Fn (a) Double) (where (Shape a)))
(defn f (x) (area x))
---
(put (area (Sq 1.0))) (instance (Shape Sq) (defn area (x) 1.0)) => area of the instance Shape for Sq is used before the instance is written
(put (f (Sq 1.0))) (instance (Shape Sq) (defn area (x) 1.0)) => the instance Shape for Sq is used before the instance is written
```

<a id="interfaces.orphan"></a>
**Where an instance is:** in the module that defines the interface, or in the one that
defines the type (as Rust's orphan rule): so a program has at most one place to look for
an instance, and two modules can't give one type two. An instance elsewhere is an error,
`instance Shape for Sq: an instance is defined with its interface or its type`.
*Tested in* `tst/cdy/cdyc/interfaces.cdy`, since a rule about modules needs more than
one file.

<a id="interfaces.where"></a>
## Constrained functions: where

`(sig name Type (where (Interface a) ...))` constrains `Type`'s type variables, each by
one or more interfaces. The function's body may use the operations of the interfaces its
type variables are constrained by, on values of those types; and a call of it is checked
once the calling definition is, for the instance at each type: a type with none is an
error, and so is one never known, or `Any` (an instance is chosen by the type, so it
must be known). Used on a type variable of the definition it is in, it needs that
variable constrained in the definition's `sig`, by the interface or by one that requires
it.

```candy run
(interface (Shape a)
  (sig area (Fn (a) Double)))

(deft Square ((side Double)))
(deft Circle ((r Double)))
(instance (Shape Square) (defn area (s) (* (get s side) (get s side))))
(instance (Shape Circle) (defn area (c) (* 3.0 (get c r) (get c r))))

(sig total (Fn ((List a)) Double) (where (Shape a)))
(defn total (xs) (fold (fn (acc x) (+ acc (area x))) 0.0 xs))

(put (total (List (Square 1.0) (Square 2.0))))
(put (total (List (Circle 1.0))))
```
```expect
5.0
3.0
```

```candy errors
(interface (Shape a) (sig area (Fn (a) Double)))
---
(sig f (Fn (a) Double) (where (Shape b))) (defn f (x) 1.0) => where: b isn't one of the sig's type variables
(sig f (Fn (a) Double) (where (Int a))) (defn f (x) 1.0) => Int is not an interface
(sig f (Fn (a) Double) (where Shape)) (defn f (x) 1.0) => where: a constraint is (Interface a)
(sig f (Fn (a) Double) (foo (Shape a))) (defn f (x) 1.0) => sig: expected (sig name Type (where (Interface a) ...))
(put (area "x")) => area: no instance of Shape for String
(sig f (Fn (a) Double)) (defn f (x) (area x)) => area: needs Shape of a: add (where (Shape a)) to the sig
(sig f (Fn (a) Double) (where (Shape a))) (defn f (x) (area x)) (sig g (Fn (b) Double)) (defn g (y) (f y)) => f: needs Shape of b: add (where (Shape b)) to the sig
(sig f (Fn (Int) Int)) (defn f (n) (do (fn (y) (area y)) n)) => area: the type it is used at is never known, and needs an instance of Shape
(sig g Any) (def g 1) (put (area g)) => area: needs an instance of Shape, but its type is Any
```
