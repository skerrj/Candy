# Interfaces: the mechanism (HLD)

**Status: done (2026-12-03), accepted (2026-12-01) with the answers to its questions, as
proposed (tasks [[B270]] to [[B275]]); branch `interfaces`. Epic:
`python_complete.md` (its twelfth branch). After tag `patterns`.** Interfaces as a
mechanism of the language: an interface declares operations over a type, an instance
gives them for one type, and a `sig` constrains its type variables with `where`. The
built-in constraints (`number`, `integer`, `float`, `comparable`, `appendable`) become
interfaces; a number type's zero ([[B216]]); generic number code checked at each step on
Python (`numbers.md`, Question 2); opaque host types ([[B49]]). A `Collection` interface
([[B34]]) is not in it: the per-collection modules stay, *for now*, and the question waits
for the kernel ([[B269]]).

## Where things stand

- **Constraint variables** (`collections`; [[checking.constraints]]): a type variable
  named for a constraint, `number` (or `number2`), takes only the types `CONSTRAINTS`
  lists (`core.cdy`): `number` the five number types, `integer` and `float` their
  halves, `comparable` the numbers, `String` and `Char`, `appendable` `String` and
  lists, `equatable` every type but one that is or holds a function. The constraint is
  in the variable's name, one per variable; the checker carries it as `?N:number`.
- **Where they are used:** 19 `sig`s in `system.cdy` (the operators and comparisons),
  8 in the library and the translator (`math.abs`, `math.min`, `math.max`, `list.sort`,
  `list.merge`, `list.sum`, the prelude's `index-of`, the interpreter's `cmp`), and 17
  in the spec.
- **Generic code on Python** (`numbers`): an operator on a type variable is spelled by
  `spelling.py`'s generic function, so a `number`'s `+` can't check its size, and the
  result is checked where a call gives it a known type (*for now*, `numbers.md`,
  Question 2: "until the interfaces branch passes the number's operations"). The
  interpreter's values carry their size, so it checks every step.
- **No zero** ([[B216]]): a literal `0` is an `Int`, so `list.sum` of an empty list
  panics (it starts from the first item) and `math.abs` writes `(- x x)`.
- **Host objects** ([[B49]]): `translator.module-dir` takes a host function, typed
  `Any`.
- **What can't be said:** a program can't declare a constraint of its own (an ordering on
  its records, a `show` of its own), nor give a built-in constraint to its own type.

## Goals

- An interface and its instances, declared in Candy, checked by the checker, the same
  on both implementations.
- `where` on a `sig`, several constraints on one variable.
- The built-in constraints written as interfaces in `system.cdy`, the operators typed by
  them; a number's zero.
- Generic number code on Python checked at each step, as the interpreter's is.
- Opaque host types.

## Not goals

- **`Collection`** ([[B34]]): one name for each collection's operations needs higher
  kinds (`map` changes the item type), and `String` and `Map` don't fit `(f a)`; with
  the kernel ([[B269]]) the library can try it without touching the translator. Left
  open, *for now*.
- **Higher kinds, associated types, default methods, instances for type constructors
  with constraints of their own** (`(instance (Ord (List a)) (where (Ord a)))`): later,
  each its own item (Question 7).
- **`equatable` as a user interface:** `=` stays structural on every type but functions,
  *lasting* (the epic's Question 12); it is a built-in interface no instance can be
  written for.
- **Overloaded literals** (Haskell's `fromInteger`): a literal keeps its type; generic
  code writes `zero` (Question 9).

## Proposal

### An interface and an instance

```candy
(interface (Shape a)
  (sig area (Fn (a) Double))
  (sig name (Fn (a) String)))

(deft Square ((side Double)))
(instance (Shape Square)
  (defn area (s) (* (get s side) (get s side)))
  (defn name (_) "square"))

(sig describe (Fn (a) String) (where (Shape a)))
(defn describe (x) (format "{(name x)}: {(area x)}"))
```

An `interface` names one type variable and declares its operations, each a `sig` (a
value too: `(sig zero a)`). An `instance` gives every operation for one type, a `defn`
or `def` each, checked against the interface's `sig` with the type put in. An
interface may require others (`(interface (Integer a) (requires (Number a)) ...)`), so
a `where (Integer a)` gives `Number`'s operations too. An operation is a top-level name
of the interface's module, `geometry.area` qualified, a call of it resolved by the type
of its arguments (or, for a value like `zero`, of what is expected).

### `where`

`(sig f T (where (I a) (J b) ...))`: each type variable of `T` may have constraints;
the checker checks the body with them (an operation of `I` on an `a` is allowed, and
nothing else is), and each call of `f` with them met, at the end of the calling
definition, when its types are known (as `check-compared` does for `equatable` today).
A call whose type stays a variable passes its own constraint on, or is an error
(`no instance of Shape for String`; an ambiguous one, `the type of x is never known: it
needs Shape`).

### The built-in constraints

`system.cdy` declares `Number` (`+`, `-`, `*`, `zero`, `one`; the conversions stay
built-ins, `to-int` and the rest, as conversions as an interface are later's),
`Integer` (`quot`, `mod`), `Float` (`/`), `Comparable` (the orderings), `Appendable`
(`++`), and their instances for the built-in types, bodiless (each spelled by
`spelling.py`, as a built-in is). The operators keep their names and their rest
parameters: `(sig + (Fn (a a (Rest a)) a) (where (Number a)))`. `equatable` is
`Equatable`, built in, with no instance written (above). Whether the constraint
variable names (`number`) stay as a shorthand is Question 5.

### Dictionaries, after the checker (Question 3)

A new pass, `elaborate` (after `type-check`, before `lower` and `interpret`), turns
interfaces into plain Core: an interface is a record type of its operations, an
instance a value of it (`Shape__Square`), a constrained function takes one more
parameter per constraint, and each call passes the instance its types chose, or its own
parameter in generic code. An operation on a known type is called directly, so
non-generic code pays nothing: `(+ a b)` on `Int`s is today's checked `int_add`.
`lower`, `emit` and the interpreter see only Core they know. On Python an instance is a
`NamedTuple` of functions; generic `+` is the instance's, and `Number__Int`'s `add` is
the checked one, so generic code checks each step. A Rust target would use traits
instead, from the same Core before `elaborate`.

### A number's zero ([[B216]])

`Number` has `zero` and `one`, values chosen by the expected type: `list.sum` starts
from `zero` (an empty list sums to it), `math.abs` compares with it.

### Opaque host types ([[B49]])

A bodiless `deft` in a declaration module, `(deft HostFn)`, is a type with no
constructor and no fields, whose values only the host makes and takes: `module-dir`
becomes `(Fn (HostFn) String)`. `=` and `show` on it are errors (it isn't data).

## Pros and cons

- **For:** the epic's type items close but `Collection`; one mechanism where there are
  five special names and a constraint table; programs get constraints of their own; the
  translator's generic code (few functions) checks overflow as the interpreter does;
  `elaborate` keeps the back ends unchanged, and a Rust target free to use traits.
- **Against:** the checker's biggest change since `type-checker`: predicates beside its
  substitution, solved at a definition's end, with new errors (no instance,
  ambiguous); dictionaries cost generic code a call per operation on Python (the
  translator has almost none, the step measures it); the spec's constraint rules and
  their 17 examples change; three new special forms.

## Bootstrap

Steps 1 to 3 add what a program can write, with nothing the translator's source uses:
one commit and one `boot/NN` each. Step 4 retypes `system.cdy`'s operators by the
interfaces, which the old `bin` reads from beside it: if the old `bin` can't read the
new `system.cdy`, the step is staged `old-library`. If the constraint names go
(Question 5), the library's 8 `sig`s and the translator's use are rewritten in the same
step, by hand.

## Steps

1. **Declarations:** `interface`, `instance` and `where`, their shapes in `special.cdy`;
   analysis into Core (`TInterface`, `TInstance`, a `sig`'s constraints); the checks an
   instance needs (every operation, typed as the interface says, one instance per type
   per interface, in the interface's module or the type's).
   *Done (2026-12-01). As built:* `special.cdy` declares `interface` and `instance`, and
   `sig` takes an optional last form, its `where`. Core has three new `Top`s,
   `TInterface` (its type variable, its `requires` and its operations' types),
   `TInstance` (the interface's key, the type, its definitions, a `TDef` or `TDefn` each,
   typed `Any` until the checker) and `TWhere` (a `sig`'s constraints, each a `Pred`, an
   interface's key and a type), and the table a new `Entry`, `Interface`; an operation is
   a `Value` of the interface's module. The checks are `core.cdy`'s (`top-interface`,
   `top-instance`, `where-preds`), but one instance per type per interface, which is the
   whole program's (`check-instances`, `check.cdy`). An instance's definitions typed as
   the interface says moves to step 2, which has the types. *For now* `type-check` sets
   the three aside after that check, so an operation is a name with no definition,
   until steps 2 and 3. `spec/26-interfaces.md` is new, a draft: its
   error tables pass, its `run` examples wait for step 3. `sig`'s shape message is
   `(sig Name Type [Form])`. The translator translates itself in 1.63 s (1.57 before).
2. **The checker:** constraints on a definition's type variables; an operation's call
   resolved by its type; the constraints of a call solved at the definition's end;
   errors for a missing instance and an ambiguous type.
   *Done (2026-12-01). As built:* the checker's `Ctx` has each constrained global's
   constraints (`wheres`: a `sig`'s `where`, and each operation's `(I a)`), the
   interfaces, the instances and what the definition being checked is given (its
   `where`, widened by `requires`, `given-of`); `St` has `wanted`. A use of a
   constrained name instantiates its type and its constraints together
   (`instantiate-wanted`), each a `Wanted` on the fresh type; once the definition is
   checked, `check-wanted` needs an instance for a named type, the definition's `where`
   for its own type variable, and reports a type never known, `Any` or a function. An
   instance's definitions are typed from the interface's `sig`s, its type put in
   (`type-instances`), and checked as definitions are, after their number of
   arguments; an instance needs the instances its interface requires
   (`required-errors`). The interface tops now stay in the typed program, for
   `elaborate`: step 3 recovers each use's types by matching the node's type (typed
   Core) against the name's `sig`, so the checker records nothing more. *For now* a
   program that calls an operation type-checks but can't run (`emit` and the
   interpreter find no definition) until step 3. An instance's type variables could
   clash with an operation's other type variables of the same name (none in the spec
   or the library); step 3 renames them if it needs to. No change in speed.
3. **`elaborate`:** dictionaries as plain Core; both implementations; spec examples
   (`spec/26-interfaces.md`, a new file) run on both and pass `mypy --strict`.
   *Done (2026-12-02). As built:* `elaborate.cdy`, a new module of the translator, runs
   on the typed program wherever `cdyc.cdy` type-checks one (translating, interpreting,
   and macro code). An interface is a record of its module named as it is, a field per
   operation (an operation's other type variables `Any` there, since a field has one
   type) and one per interface it requires, `requires-Named`; an instance is a function
   per definition, `inst__Shape__Sq__area`, and its dictionary, `inst__Shape__Sq`
   (`inst__Shape__geo_Sq` for a type of another module; no program can write `__`), a
   value of the record whose type's variables are `Any`. A constrained `defn` takes a
   dictionary per constraint, first, `dict-Shape-a`, with ids above any `analyse` makes;
   in its body a constraint on its type variable is that parameter, or a `requires-`
   field of one (`given-dicts`). A use finds its types by matching the node's type
   against the name's `sig` (`match-type`): an operation at a known type is its
   instance's function, called directly, and on a type variable the dictionary's field;
   a constrained function's call passes its dictionaries, and as a value it is a `fn`
   that does. With an interface in the program, the records go first, then the program
   in order, each instance where it is written, its dictionary held back until those of
   the instances its interface requires are made; a program with none is as it was, so
   the translator's own Python doesn't change. The definition order is checked again on
   the elaborated program, where an instance is definitions in its place: one used at
   the start before it is written is an error, `the instance Shape for Sq is used
   before the instance is written` ([[interfaces.order]]). A `def` with a `where` is an
   error (a value takes no dictionary). `spec/26-interfaces.md` is stable;
   `tst/cdy/cdyc/interfaces.cdy` has interfaces across modules (the orphan rule's
   *Tested in*). No change in speed.
4. **The built-in constraints as interfaces:** `system.cdy`'s `Number`, `Integer`,
   `Float`, `Comparable`, `Appendable`, `Equatable`; the operators typed by them;
   `zero` and `one`; `list.sum` and `math.abs` on them; generic code checked at each
   step on Python; `CONSTRAINTS` gone (or a shorthand, Question 5).
   *In progress (2026-12-02), in three parts:* **4a** the syntax, in two bootstrap steps
   (old and new translators read each other's sources): 4a-1 declares the built-in
   interfaces and makes `where` give their constraints, 4a-2 rewrites every `sig` and
   makes the constraint names plain variables; **4b** `zero` and `one`; **4c** the
   built-in instances as dictionaries in generic number code. *4a-1, as built:*
   `system.cdy` declares `(interface (Number a))` and the five others, bodiless, a new
   `Builtin`, `BIface`; the one for `/` is `Floating`, since the type `Float` has that
   name (types, values and interfaces share one table). `(where (Number a))` names `a`
   for its constraint, `a:number` (`with-constraints`), so the checker's constraint
   variables and `emit`'s bounds work as they did, *for now*, until 4c; two on one
   variable take the narrower, two that neither is within are an error; a built-in's
   `sig` in `system.cdy` may have a `where` too. An instance of a built-in interface,
   and `requires` of one, are errors (*for now*: the built-in types' instances are the
   spelling's; [[B277]]). The constraint names still work. Staged `old-library`: the old
   `bin` can't read the new `system.cdy`.
   *4a-2, as built:* every `sig` that named a constraint says it with `where` (a script:
   the 19 in `system.cdy`, eight in the library and the translator, the spec's, and the
   types in its tables, `(Fn (a a (Rest a)) a) (where (Number a))`); `number` and the rest
   are ordinary type variables, and the rules that kept them out of a `deft`'s and an
   interface's type variables are gone. `constraint-of` reads only the translator's own
   `a:number`, and a program that writes a `:` in a type variable is an error. A message
   names a constraint as the variables were named, lowercase (`expected number, got
   String`), and a `sig`'s variable by its own name (`expected a, got Int`). A `sig` with
   a `where` in a declaration module is a definition's, not a declaration (the old `bin`
   took it for one, so this step is staged `old-library` too). No change in speed.
   *4c, as built (done before 4b, since a generic `zero` needs its dictionary):* a
   `sig`'s variable a built-in number interface constrains (`a:number`, `a:integer`,
   `a:float`) is passed its dictionary, after a user interface's, by `elaborate`: a
   record per interface, `iface__Number` (`add`, `sub`, `mul`, `zero`, `one`),
   `iface__Integer` (and `quot`, `mod`) and `iface__Floating` (and `div`), and an
   instance per number type, `inst__Number__Int`, each field the operator typed at the
   type, so spelled as its checked function (and the interpreter's own), and one for
   `Any`, the generic spelling. They are made, first, only in a program with such a
   variable. A generic operator is its dictionary's field, folded left over its
   arguments; an `Integer`'s dictionary passed where a `Number`'s is wanted is rebuilt as
   one. The comparisons, `++` and `=` take no dictionary: they don't depend on a size.
   `emit`'s check of a generic call's result (`numeric-functions`) is gone. The
   translator's one such function is `math.abs`; a cheap walk (`needs-elab`) leaves a
   definition that uses nothing taking a dictionary as it is, so the translator's speed
   is unchanged (without it, 10% slower).
   *4b, as built:* `zero` and `one` are built-ins, `(sig zero a (where (Number a)))` in
   `system.cdy`, not operations a program sees in `Number` (which has none written): a
   value of the type expected ([[expr.zero]]), `elaborate` writing each as its type's
   literal, or in generic code its dictionary's `zero` field (4c's records hold them). So
   no target spells them (`ELABORATED` in `core.cdy` exempts them from `spelling.py`'s
   check, which also keeps the step unstaged). A type never known is an error, `zero:
   the number type it is used at is never known`; `Any` gives an `Int`'s, gradually.
   `list.sum` starts from `zero`, `math.abs` compares with it, and the runtime's
   `in_range` (4c left it unused) is gone. Closes [[B216]].
5. **Opaque host types** ([[B49]]).
   *As built (2026-12-03), in two commits:* **5a** a bodiless `deft` in any
   declaration module, `(deft HostFn)` in `translator.cdy`, keyed by its module
   (`translator.HostFn`, a `BType`), seen by its importers only; its own `sig`s name it as
   the module's (`own-types`); `spelling.py` spells it by its key, `_cdy_Callable[...,
   object]`; `host-fn` makes one from a function; `=` on one, in a list too, is an error
   (`has-host` in `check.cdy`), and so is showing one (`emit`'s `show-type`); a file
   that doesn't import its module is told which does. The rule is `types.host`. The
   translator before reads neither the new library nor the new runtime, so the step is
   staged `old-both`, a new kind (`script/bootstrap.py`; `test_bootstrap.py` tells it
   too). **5b** `module-dir` takes a `HostFn`, `include.cdy` passing `(host-fn
   sym-name)`, which 5a's translator can read: no staging.
6. **Docs:** CLAUDE.md, the epic's twelfth branch *done*; "Looking back".

## Looking back

What the branch taught, and what a later one will meet again:

- **A pass after the checker kept the back ends as they were.** `elaborate` turns
  interfaces into records, instances into functions and a dictionary, and a constrained
  function into one that takes dictionaries first: plain Core. `lower`, `emit` and the
  interpreter each needed only an `else` for the new tops, and the generated Python is
  ordinary generic Python (PEP 695 type parameters, a dictionary a `NamedTuple`), which
  `mypy --strict` checks as it did. A Rust target can still choose traits, from the
  Core before `elaborate`.
- **An instance is a definition in its place.** Hoisting the instances to the top broke
  an instance's `def` that used a value above it; written where they are, each
  dictionary held back until those it requires are made, the definition order is
  checked again after `elaborate`, so a use above an instance is an error, not Python's
  `NameError`.
- **Names a program can't write, and ids it can't reach.** The first instance names
  (`--`) could meet a program's; `inst__` can't, since a program can't write `__`. The
  first dictionary ids were negative, which made bad Python names.
- **The built-in constraints moved in two steps, the syntax first.** `(where (Number
  a))` names the variable `a:number`, so the checker's constraint variables and `emit`'s
  bounds stayed as they were through 4a; only 4c, the dictionaries, changed what code
  does. Doing 4c before 4b (`zero`) was the right order: a generic `zero` needs its
  dictionary, and the result-only overflow check (`numbers`' *for now*) went with it.
- **A whole-program pass costs, unless it can say "nothing here".** `elaborate` rebuilt
  every definition and made the translator 10% slower for its one generic number
  function (`math.abs`); a walk that builds nothing (`needs-elab`) leaves a definition
  that needs nothing as it is, and the speed came back (1.82 s, as before the branch).
- **A built-in the translator uses takes two bootstrap steps.** The translator before
  reads its own library and today's runtime: a new built-in spelled in `spelling.py` and
  declared in the library is read by neither, so 5a declared `HostFn` and `host-fn`
  (staged with a new kind, `old-both`) and 5b used them. `zero` and `one` needed no
  spelling (`elaborate` writes them), so 4b avoided it; four of the branch's nine steps
  were staged all the same.
- **Left open:** an instance that constrains its type's arguments ([[B276]]), a built-in
  interface a program can instance or require ([[B277]]), and `Collection` ([[B34]]),
  for the kernel ([[B269]]). `host-fn` takes a one-argument function, the one the
  translator has.

## Questions

1. **Scope:** the mechanism, the built-in constraints on it, `zero`, overflow at each
   step and opaque types, with `Collection` left for the kernel (proposed); or
   `Collection` too (higher kinds, and the translator's ~700 list calls); or the
   mechanism alone, the built-ins after.
   *Answer (2026-12-01, the owner): as proposed.*
2. **The model:** nominal interfaces with explicit instances, Haskell's classes and
   Rust's traits (proposed); or structural (Go: a type has an interface if it has its
   operations), which needs no instance but can't give a value like `zero` and checks
   by name.
   *Answer (2026-12-01, the owner): as proposed.*
3. **Implementation:** dictionaries passed by a pass after the checker (proposed: the
   back ends unchanged, generic code a call per operation); or each generic function
   made once per type it is used at (monomorphized: no cost at run time, more code, and
   a function used as a value at a variable type needs a dictionary anyway).
   *Answer (2026-12-01, the owner): as proposed.*
4. **Syntax:** `interface`, `instance` and `(where (I a))` (proposed); or
   `definterface` and `definstance`, as `defn`, `deft` and `defmacro` are named; or
   Rust's `trait` and `impl`.
   *Answer (2026-12-01, the owner): as proposed.*
5. **The constraint names:** `number`, `comparable` and the rest go, `where` the one way
   (proposed: one spelling; 8 library `sig`s and 17 spec examples rewritten); or kept as
   a shorthand for `(where (Number a))`, *lasting* (short, Elm's spelling).
   *Answer (2026-12-01, the owner): as proposed.*
6. **The operators:** built-ins typed by the interfaces, called directly at a known type
   and through the instance in generic code (proposed); or the interfaces' own
   operations, `+` a name of `Number` (simpler to say, but every `+` would resolve
   through the checker's instance search).
   *Answer (2026-12-01, the owner): as proposed.*
7. **Instances for parameterised types:** for a type constructor with no constraint of
   its own (`(instance (Shape (Box a)))`) in this branch, with constraints
   (`(instance (Comparable (List a)) (where (Comparable a)))`) later, *for now*
   (proposed; [[B276]]); or both now.
   *Answer (2026-12-01, the owner): as proposed.*
8. **Where an instance may be:** the interface's module or the type's (Rust's orphan
   rule, proposed: one instance per type, found without a search); or anywhere, the
   first imported winning.
   *Answer (2026-12-01, the owner): as proposed.*
9. **A number's zero:** `zero` and `one` in `Number`, values chosen by the expected
   type (proposed); or literals typed by what is expected, as Elm's `number` literals
   are (`0` a `Long` where a `Long` is expected), which changes every literal's rule.
   *Answer (2026-12-01, the owner): as proposed.*
10. **Opaque host types here** (proposed: small, and the epic lists them here); or left
    to `porting-surface`.
    *Answer (2026-12-01, the owner): as proposed.*
