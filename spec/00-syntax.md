# Syntax

status: stable, since: imvp-py-translator

How text becomes forms: lists, names and literals, and comments. The reader
(`src/cdy/read.cdy`) is the authority *for now* (`doc/hl_rqmt/executable_spec.md`,
question 6: a grammar file comes when a second reader needs one); this file says what it
accepts, and every error it gives.

```candy
form    = list | literal | name
list    = "(" form* ")"
literal = int | long | byte | double | float | bool | char | string
```

<a id="syntax.forms"></a>
## Forms

A program is a sequence of forms. A list is forms between parentheses, separated by
whitespace; a name or a literal runs up to the next delimiter. Line breaks are whitespace,
so a form can span lines. `()` reads, but isn't code: it is an empty form.

```candy run
(put
  (+ 1
     2))
(put (* 2 (+ 3 4)))
```
```expect
3
14
```

```candy errors
(put (+ 1 2) => ( is never closed
(put 1)) => unexpected )
) => unexpected )
(put ()) => empty form
```

<a id="syntax.comments"></a>
## Comments

`;` starts a comment, to the end of the line. By convention, `;` is a comment beside code,
`;;` one on a line of its own, and `;;;` a section's header; the reader treats them all
alike.

```candy run
;;; A section.
;; A comment on its own line.
(put 1) ; and one beside code
(put 2);no space needed
```
```expect
1
2
```

<a id="syntax.literals"></a>
## Literals

| Literal | Type | Written |
|---|---|---|
| `100`, `-7` | `Int` | digits, after an optional `-` |
| `1500l` | `Long` | an `Int`, then `l` |
| `1b` | `Byte` | an `Int`, then `b` |
| `10.0`, `-0.5`, `1.5e-3` | `Double` | digits, `.`, digits, then maybe `e`, an optional `-` and digits |
| `3.14f` | `Float` | a `Double`, then `f` |
| `true`, `false` | `Bool` | |
| `\e` | `Char` | `\` and one character that isn't whitespace |
| `"text\n"` | `String` | between `"`s, with escapes |

A literal must end at a delimiter: whitespace, a parenthesis, `;`, or the end of the text.
`nil` (the `Unit` value) is a name, not a literal.

```candy run
(put 100 -7 1500l 1b)
(put 10.0 -0.5 3.14f 1.5e-3 2.5e20f)
(put (if true 1 0) (if false 1 0))
```
```expect
100 -7 1500l 1b
10.0 -0.5 3.14f 0.0015 2.5e20f
1 0
```

<a id="syntax.numbers"></a>
A number has digits on both sides of its `.`, its exponent has digits, and its suffix
comes last; anything else that starts with a digit is an error. A word that starts with
`-` and isn't a number is a name (`-x`); one that starts with `.` isn't a number either,
but a qualified name with no module ([[programs.qualified]]), and one like a number with
no digit before its `.` says so:

```candy errors
(put 12x) => unexpected 1
(put 1.5l) => unexpected 1
(put 1.) => unexpected 1
(put 1e5) => unexpected 1
(put 1.0e) => unexpected 1
(put 1.0e+5) => unexpected 1
(put .5) => .5: a number needs a digit before its . (0.5)
(put -.5) => -.5: a number needs a digit before its . (-0.5)
(put .x) => .x: a qualified name is m.name
```

The number types have sizes, *lasting*, as Java's and Kotlin's: a `Byte` is 8 bits,
unsigned (0 to 255), an `Int` 32 bits and a `Long` 64, signed, a `Float` 32 bits and a
`Double` 64 (IEEE 754). A literal out of its type's range is an error. Arithmetic that
overflows panics ([[expr.overflow]]). A `Float` is 32 bits on every target (since
`numbers`): a `Float` literal, each `Float` operation's result and a conversion to
`Float` are rounded to the nearest 32-bit float, past the largest to infinity, as IEEE 754
rounds; `show` writes the fewest digits that round back to it.

```candy run
(put 0.1f (+ 0.1f 0.2f) (/ 1.0f 3.0f) (+ 16777216.0f 1.0f) (* 3.14f 2.0f))
(put (to-float 0.1) (to-double 0.1f) (to-double (/ 1.0f 3.0f)) 3.4028234663852886e38f)
```
```expect
0.1f 0.3f 0.33333334f 16777216.0f 6.28f
0.1f 0.10000000149011612 0.3333333432674408 3.4028235e38f
```

```candy run
(put -2147483648 2147483647 255b 0b)
(put -9223372036854775808l 9223372036854775807l)
(put 3.0e38f 1.0e308)
(put 007 0002147483647 -0b)
```
```expect
-2147483648 2147483647 255b 0b
-9223372036854775808l 9223372036854775807l
3.0e38f 1.0e308
7 2147483647 0b
```

```candy errors
(put 300b) => 300b is out of range: a Byte is 0 to 255
(put -1b) => -1b is out of range: a Byte is 0 to 255
(put 2147483648) => 2147483648 is out of range: an Int is -2147483648 to 2147483647
(put -2147483649) => an Int is -2147483648 to 2147483647
(put 9223372036854775808l) => a Long is -9223372036854775808 to 9223372036854775807
(put 0002147483648) => 0002147483648 is out of range: an Int is
(put 256b) => a Byte is 0 to 255
(put 1.0e39f) => a Float is -3.4028234663852886e38 to 3.4028234663852886e38
(put 1.0e309) => a Double is -1.7976931348623157e308 to 1.7976931348623157e308
```

<a id="syntax.chars"></a>
A char is `\` and exactly one character, which may be a delimiter's (`\(` is the char
`(`), then a delimiter. A `Char` is its own type, never a `String` (*lasting*; Python
spells both `str`, a target's choice); `string.at` reads one from a string
([[library.strings]]):

```candy run
(put \e)
(put \( \; \))
```
```expect
e
( ; )
```

```candy errors
(put \ab) => a char is \ and one character, then a delimiter
(put \ x) => a char is \ and one character, then a delimiter
(put \) => ( is never closed
(put (= \a "a")) => =: expected Char, got String
```

<a id="syntax.strings"></a>
A string's escapes are `\"`, `\\`, `\/`, `\b`, `\f`, `\n`, `\r`, `\t`, and `\u` with four
hex digits. A string can span lines.

```candy run
(put "say \"hi\"")
(put "a\tb")
(put "café \\ \/")
(put "two
lines")
```
```expect
say "hi"
a	b
café \ /
two
lines
```

```candy errors
(put "abc) => string is never closed
(put "\q") => bad escape sequence
(put "\u00g1") => bad escape sequence
```

<a id="syntax.names"></a>
## Names

A name is any word that isn't a literal and doesn't start with a digit, `'`, `#`, `"` or
`\`. It runs up to a delimiter, or a `'`, `"` or `\`. So names can hold punctuation that
other languages reserve: `set-x!`, `empty?`, `->`, `a#b`. A name can't hold a `.`:
`m.name` is a qualified name, a name a module defines ([[programs.qualified]]), so a name
a program defines has none. Nor can it hold a `/`, reserved, *for now* (`/` on its own is
the division operator).

```candy run
(sig empty? (Fn (Int) Int))
(defn empty? (n) (if (= n 0) 1 0))
(sig ->str (Fn (Int) String))
(defn ->str (n) (format "<{n}>"))
(put (empty? 0) (->str 5))
```
```expect
1 <5>
```

```candy errors
(sig a.b Int) (def a.b 1) => a.b: a name can't hold a .
(put (let ((a.b 1)) a.b)) => a.b: a name can't hold a .
(deft V ((a.b Int))) => deft V: a.b: a name can't hold a .
(deft S (A) (x.B)) => x.B: a name can't hold a .
(sig a/b Int) (def a/b 1) => a/b: a name can't hold a /, which is reserved
(put (let ((a/b 1)) a/b)) => a/b: a name can't hold a /
(deft V ((a/b Int))) => deft V: a/b: a name can't hold a /
```

<a id="syntax.python-names"></a>
In Python a name is spelled with only letters, digits and `_` (`-` becomes `_`, `?` `_p`,
`!` `_x`, a Python keyword or built-in gets a trailing `_`), so two names can be spelled
alike: two top-level names that would be one Python name are an error (*lasting*:
`doc/hl_rqmt/name_checks.md`), as are a module's name and a name of the file importing
it that is spelled like the module's prefix (`util--greet`, against `util`'s `greet`).
Locals never clash: they are renamed apart.

```candy errors
(sig a-b Int) (def a-b 1) (sig a_b Int) (def a_b 2) => a-b and a_b are one name in Python (a_b)
(sig print_ Int) (def print_ 1) (sig print Int) (def print 2) => print_ and print are one name in Python (print_)
```

```candy run
(sig f (Fn (Int) Int))
(defn f (x) (let ((a-b 1) (a_b 2)) (+ a-b a_b x)))
(put (f 0))
```
```expect
3
```

<a id="syntax.reserved"></a>
`'` is reserved for a quote shorthand (a reader macro, later), and a name can't start
with `#`. A name can't contain `__`: only `gensym` makes such names, for macros, so they
can't clash with a program's.

```candy errors
(put 'a) => unexpected '
(put a'b) => unexpected '
(put #a) => unexpected #
(put b__c) => a name can't contain __ (only gensym makes such names)
```

## Naming rules, in one place

An index only: each rule is where its feature is, with its examples, and this table links
to it.

| What | Rule | Where |
|---|---|---|
| A name's characters | any word that isn't a literal and doesn't start with a digit, `'`, `#`, `"` or `\`; it ends at a delimiter, `'`, `"` or `\` | [[syntax.names]] |
| `.` | no name a program defines holds one; `m.name` is a qualified name | [[syntax.names]], [[programs.qualified]] |
| `/` | reserved in names, *for now*; `/` on its own is division | [[syntax.names]] |
| `'`, `#`, `__` | `'` reserved (a quote shorthand, later); no name starts with `#`; only `gensym` makes a name with `__` | [[syntax.reserved]] |
| Types | Capitalised; a lowercase name in a type is a type variable | [[types.table]] |
| Type variables | different within one `deft`; not a constraint's name (`number`, `comparable`, ...) | [[types.records]], [[checking.constraints]] |
| Variants | Capitalised | [[match.namespace]] |
| Fields | different within one record or variant | [[types.records]] |
| Pattern names | different within one pattern | [[match.clauses]] |
| One namespace | a module's types, values and variants share one; a record's name is its type and its constructor | [[programs.namespace]], [[match.namespace]] |
| Defined once | a top-level name is defined once, and a macro | [[programs.top-level]], [[macros.binding]] |
| Special forms | can't be bound, defined or made a macro | [[expr.let]], [[macros.binding]] |
| Macros | no local, value, function, type or variant has the same name as a macro | [[macros.binding]] |
| `main` | a `defn` typed `(Fn ((List String)) Int)` | [[programs.main]] |
| Shadowing | a local, then the file's own, then an import's, then a built-in or the prelude's; a qualified name never | [[programs.shadowing]], [[expr.let]] |
| Visibility | `(private ...)`; an import's name list | [[programs.private]], [[programs.import]] |
| Target | see the target's spellings (Python, *for now*) | [[syntax.python-names]], [[types.records]] |
