# Patterns and match

status: stable, since: self-host-py

Sum types, and the patterns that take values apart: a sum type lists its variants, and
`match` takes a value of it apart, by patterns, nested (since `patterns`): tuples,
records and literals too. Records (`deft` with one field list), `get`, `assoc` and `Tup`
are in `20-types.md`.

```candy
(deft Name (Variant ((field Type)*)?)+)
(deft (Name tvar+) (Variant ((field Type)*)?)+)
(match expr (pattern expr)+ (else expr)?)
pattern ::= name | _ | literal | (Tup pattern+) | (Name pattern*) | Name
```

<a id="match.sum-types"></a>
## Declaring a sum type

`deft` with one or more variants, each a Capitalised name and, unless it has none, its
fields. Each variant is also its constructor, taking the fields in order; a variant with
no fields is a value, not a call. `deft` is top level only.

```candy run
(deft Shape (Circle ((r Int))) (Rect ((w Int) (h Int))) (Dot))

(sig area (Fn (Shape) Int))
(defn area (s) (match s ((Circle r) (* 3 r r)) ((Rect w h) (* w h)) ((Dot) 0)))

(put (area (Circle 2)))
(put (area (Rect 2 5)))
(put (area Dot))
```
```expect
12
10
0
```

A variant's fields are named, as a record's are, but a variant's constructor gives the
sum (a `Shape`, not a `Rect`), so `get` reads only a field that every variant has, with
one type ([[checking.records]]); any other field is read in its variant's clause of a
`match`, by the clause's names or, if the subject is a local, by `get` on it
([[checking.narrowing]]):

```candy run
(deft Shape (Circle ((id String) (r Int))) (Rect ((id String) (w Int) (h Int))))
(put (get (Rect "a" 4 5) id) (match (Rect "a" 4 5) ((Rect _ _ h) h) (else 0)))
```
```expect
a 5
```

A sum can be generic and recursive:

```candy run
(deft (Tree a) (Leaf) (Node ((left (Tree a)) (val a) (right (Tree a)))))

(sig size (Fn ((Tree Int)) Int))
(defn size (t) (match t ((Leaf) 0) ((Node l _ r) (+ 1 (size l) (size r)))))

(put (size (Node (Node Leaf 1 Leaf) 2 (Node Leaf 3 Leaf))))
```
```expect
3
```

<a id="match.namespace"></a>
Types and values share one namespace, *lasting* ([[programs.namespace]]; so a type and a
variant can't both be named `Box`), and variant names must be Capitalised:

```candy errors
(deft Box (Box ((v Int)))) => defined more than once: Box
(deft S2 (A) (b)) => variant names are Capitalised
(deft S2 (A ())) => variant must be
```

<a id="match.constructors"></a>
Constructors take exactly their fields:

```candy errors
(deft Shape (Rect ((w Int) (h Int))) (Dot)) (put (Rect 1)) => takes 2 field
(deft Shape (Rect ((w Int) (h Int))) (Dot)) (put (Dot)) => it is a value
```

<a id="match.form"></a>
## Taking it apart: match

A clause is `(pattern expr)`. A pattern `(Variant name ...)` matches that variant and
binds its fields by position, in the order of the `deft`; `_` skips one. The names are new
locals, scoped to the clause, and shadow outer ones. `match` is an expression: its value
is the chosen clause's. The clauses are tried in order, and the first whose pattern
matches is taken (since `patterns`); a pattern can be more than names
([[match.patterns]]).

```candy run
(deft Shape (Circle ((r Int))) (Rect ((w Int) (h Int))))

(sig width (Fn (Shape) Int))
(defn width (s) (match s ((Circle r) (* 2 r)) ((Rect w _) w)))

(sig w Int)
(def w 100)
(put (+ (width (Circle 3)) (width (Rect 4 9))))
(put w)
```
```expect
10
100
```

<a id="match.exhaustive"></a> **Exhaustive:** without `else`, every value needs a clause
that matches it, and every clause can be reached; the optional last clause `(else expr)`
matches whatever is left. A clause matches all that is left if its pattern is
**irrefutable**, matching every value of its type: a name, `_`, and a `Tup`'s or a
record's whose parts all are. It matches all of a variant if it names the variant with
irrefutable patterns for the fields. A literal covers nothing, so a `match` on a number or
a string has an `else` or a name, *lasting* (since `patterns`; `doc/hl_rqmt/patterns.md`,
Question 3): the rule is simple, and a `match` it accepts is exhaustive, though it may ask
for an `else` it doesn't need. A clause after one that matches all it does is never
reached, an error, and so is an `else` after clauses that match every value.

```candy run
(deft Shape (Circle ((r Int))) (Rect ((w Int) (h Int))) (Dot))

(sig kind (Fn (Shape) String))
(defn kind (s) (match s ((Circle _) "round") (else "not round")))

(put (kind (Circle 1)))
(put (kind Dot))
```
```expect
round
not round
```

```candy error
(deft Shape (Circle ((r Int))) (Rect ((w Int) (h Int))) (Dot))
(put (match (Circle 1) ((Circle r) r)))
```
```expect-error
match on Shape: no clause for Rect, Dot (or add else)
```

<a id="match.clauses"></a>
The clauses, case by case:

```candy errors
(deft Shape (Circle ((r Int))) (Rect ((w Int) (h Int))) (Dot))
(sig s Shape)
(def s Dot)
---
(put (match s ((Circle r) r) ((Circle r) r) (else 1))) => this clause is never reached
(put (match s ((Circle) 1) (else 2))) => pattern needs that many names
(put (match s ((Rect a a) a) (else 2))) => must be different
(put (match s (else 1))) => after a pattern
(put (match s (else 1) ((Dot) 2))) => must be the last clause
(put (match s ((Nope x) x))) => not a variant
(put (match s ((1 2) 3) (else 0))) => a pattern is a name, _, a literal, (Tup p ...) or (Variant p ...)
(put (match s (x 1) ((Dot) 2))) => this clause is never reached
(put (match s ((Circle r) r) ((Rect w h) w) (Dot 0) (else 1))) => the else is never reached
(put (match 3 (1 "one"))) => match: no clause matches every value (or add else)
(put (match s)) => expected (match
(deft B (T) (F)) (put (match s ((Dot) 1) ((T) 2) (else 3))) => mix variants of Shape and B
```

<a id="match.patterns"></a><a id="match.flat-patterns"></a>
## Patterns

A **pattern** (since `patterns`; `doc/hl_rqmt/patterns.md`) is one of:

- a **name**, which matches any value and binds it, or `_`, which matches it and binds
  nothing;
- a **literal** (a number, a string, a `Char`, `true` or `false`), which matches a value
  `=` to it;
- `(Tup p ...)`, which matches a tuple of as many items, each by its pattern;
- `(Name p ...)`, a variant's or a record's, which matches a value built by `Name`, each
  field by its pattern, in the `deft`'s order; a variant with no fields is `Name` or
  `(Name)`.

Patterns nest, and a name is bound once in a pattern. Each pattern is checked against
the type of what it matches ([[checking.match]]). There are no guards, or-patterns or
`as`-patterns, and a pattern names every field ([[B136]]).

```candy run
(deft (Tree a) (Leaf) (Node ((l (Tree a)) (v a) (r (Tree a)))))
(sig leftmost (Fn ((Tree Int)) Int))
(defn leftmost (t)
  (match t
    ((Node Leaf v _) v)
    ((Node l _ _) (leftmost l))
    (Leaf 0)))

(deft Vec ((x Int) (y Int)))
(sig quadrant (Fn (Vec) String))
(defn quadrant (p) (match p ((Vec 0 0) "origin") ((Vec x y) (if (> (* x y) 0) "same" "mixed"))))

(sig name-of (Fn (Int) String))
(defn name-of (n) (match n (1 "one") (2 "two") (else "many")))

(put (leftmost (Node (Node Leaf 3 Leaf) 5 Leaf)) (leftmost Leaf))
(put (quadrant (Vec 0 0)) (quadrant (Vec 2 3)) (quadrant (Vec -1 4)))
(put (name-of 2) (name-of 7))
(put (match (Tup 1 (Some "a")) ((Tup 0 _) "zero") ((Tup _ (Some s)) s) ((Tup _ _) "none")))
```
```expect
3 0
origin same mixed
two many
a
```

```candy errors
(deft Shape (Circle ((r Int))) (Dot))
---
(put (match Dot ((Circle (x)) 1) (else 2))) => match: x is not a variant of a sum type
(put (match Dot ((Circle "a") 1) (else 2))) => match: a literal pattern is String, not Int
(put (match (Some 1) ((Some 1) 1) (None 0))) => match on Maybe: no clause for Some (or add else)
(deft Vec ((x Int) (y Int))) (put (match (Vec 1 2) ((Vec a) a))) => Vec has 2 field(s)
(put (match (Some (Tup 1 2)) ((Some (Tup a a)) a) (else 0))) => must be different
```

<a id="match.tup"></a>
## Taking a tuple apart

A `Tup` pattern matches a tuple's items by position, each by its pattern
([[match.patterns]]; `_` skips one), and it names as many items as the tuple has
([[checking.match]]). One whose items' patterns are all irrefutable matches every tuple,
so it is the last clause reached. It works wherever an expression goes, and in a `let`
binding or a parameter as any pattern does ([[expr.let]]), `((Tup a b) init)`.

```candy run
(sig divmod (Fn (Int Int) (Tup Int Int)))
(defn divmod (a b) (Tup (quot a b) (- a (* b (quot a b)))))

(put (match (divmod 17 5) ((Tup q r) (format "q={q} r={r}"))))
(put (+ 1 (match (divmod 17 5) ((Tup q _) q))))
(put (match (Tup "a" 2 "c") ((Tup _ _ last) last)))
```
```expect
q=3 r=2
4
c
```

Nested, the inner names shadow the outer ones:

```candy run
(sig swap-diff (Fn ((Tup Int Int)) Int))
(defn swap-diff (p) (match p ((Tup a b) (match (Tup b a) ((Tup a b) (- a b))))))
(put (swap-diff (Tup 10 3)))
```
```expect
-7
```

```candy errors
(put (match (Tup 1 2) ((Tup a b) a) (else 0))) => the else is never reached
(put (match (Tup 1 2) ((Tup a b) a) ((Tup c d) c))) => this clause is never reached
(deft Shape (Circle ((r Int))) (Dot)) (put (match (Circle 1) ((Circle r) r) ((Tup a b) a))) => a Tup pattern takes a tuple, not a Shape
(put (match (Tup 1 2) ((Tup) 1))) => needs at least one item
(put (match (Tup 1 2) ((Tup a a) a))) => must be different
(put (match (Tup 1 2) ((Tup a (b)) a))) => match: b is not a variant of a sum type
```
