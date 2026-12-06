"""The primitives that translated Candy code calls (``spelling.py``'s entries point here).

Started from schmuz's ``src/py_smz/smztils.py``. Differences from schmuz:

- No ``bop_table`` copy or renamed imports.
- Names that clash with Python built-ins or keywords get a trailing ``_``: ``slice_``.
  ``join_it`` is now ``join``, and ``in_`` is ``str_contains`` (a list's is
  ``list_contains``).
- ``spit`` takes ``(path, text)`` and writes a string, like Clojure's ``spit``.
- ``slurp`` reads the path it is given, with no search, and panics if it can't, instead of
  calling ``exit()``.
- Dropped the ``m_table_*`` functions (the translator reads ``spelling.py``'s spellings as
  Candy data), the ``parse_string_help*`` leftovers (schmuz's own ``parse.scm`` defined the
  one it used) and commented-out experiments.
"""

import contextlib
import functools
import io
import itertools
import math
import os
import re
import struct
import subprocess
import sys
import threading
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from types import TracebackType
from typing import Any, NoReturn, cast

# --- the operators as values (spec/40-expressions.md, expr.operator-values) ---

# An operator used as a value is the function of its two arguments (one for ``not``), each
# typed as its Candy ``sig`` (system.cdy) with the constraint variable a constrained type
# variable; a call is still Python's operator (spelling.py).


def add[T: (int, float)](a: T, b: T) -> T:
    """``+``: numbers."""
    return a + b


def append[T: (str, tuple[Any, ...])](a: T, b: T) -> T:
    """``++``: strings or lists (``appendable``)."""
    return a + b


def sub[T: (int, float)](a: T, b: T) -> T:
    """``-``."""
    return a - b


def mul[T: (int, float)](a: T, b: T) -> T:
    """``*``."""
    return a * b


def div(a: float, b: float) -> float:
    """``/``, on a ``Float`` or ``Double``, as a value (double_div)."""
    return double_div(a, b)


def double_div(a: float, b: float) -> float:
    """``/`` as IEEE 754 says: by zero, infinity with the two signs' sign, or not a number
    for zero, or not a number, divided by zero (Python raises ``ZeroDivisionError``)."""
    try:
        return a / b
    except ZeroDivisionError:
        if a == 0.0 or math.isnan(a):
            return math.nan
        return math.copysign(math.inf, a) * math.copysign(1.0, b)


def quot(a: int, b: int) -> int:
    """``quot``: rounding down; by zero a panic (spec/60-library.md, library.errors). A
    ``Byte``'s, generic code's, and ``quot`` as a value."""
    try:
        return a // b
    except ZeroDivisionError:
        raise CandyFail("quot: division by zero") from None


def mod(a: int, b: int) -> int:
    """``mod``: with the divisor's sign; by zero a panic."""
    try:
        return a % b
    except ZeroDivisionError:
        raise CandyFail("mod: division by zero") from None


# --- overflow (spec/40-expressions.md, expr.overflow) ---
#
# An integer operation whose result is out of its type's range panics. The translator
# spells `+`, `-`, `*` and `quot` on a known integer type as these (`int_add`: `Int`'s
# `+`), and a generic number function is passed them in its type's dictionary
# (`elaborate.cdy`). `mod` can't overflow, and a `Byte`'s `quot` can't either.


def _overflow(op: str, ty: str, a: int, b: int) -> CandyFail:
    """The panic for ``a op b`` out of ``ty``'s range."""
    return CandyFail(f"{op}: {ty} overflow: {a} {op} {b}")


def int_add(a: int, b: int) -> int:
    """An ``Int``'s ``+``."""
    n = a + b
    if -2147483648 <= n <= 2147483647:
        return n
    raise _overflow("+", "Int", a, b)


def int_sub(a: int, b: int) -> int:
    """An ``Int``'s ``-``."""
    n = a - b
    if -2147483648 <= n <= 2147483647:
        return n
    raise _overflow("-", "Int", a, b)


def int_mul(a: int, b: int) -> int:
    """An ``Int``'s ``*``."""
    n = a * b
    if -2147483648 <= n <= 2147483647:
        return n
    raise _overflow("*", "Int", a, b)


def int_quot(a: int, b: int) -> int:
    """An ``Int``'s ``quot``: only the least ``Int`` divided by -1 overflows; by zero
    a panic."""
    n = quot(a, b)
    if n <= 2147483647:
        return n
    raise _overflow("quot", "Int", a, b)


def long_add(a: int, b: int) -> int:
    """A ``Long``'s ``+``."""
    n = a + b
    if -9223372036854775808 <= n <= 9223372036854775807:
        return n
    raise _overflow("+", "Long", a, b)


def long_sub(a: int, b: int) -> int:
    """A ``Long``'s ``-``."""
    n = a - b
    if -9223372036854775808 <= n <= 9223372036854775807:
        return n
    raise _overflow("-", "Long", a, b)


def long_mul(a: int, b: int) -> int:
    """A ``Long``'s ``*``."""
    n = a * b
    if -9223372036854775808 <= n <= 9223372036854775807:
        return n
    raise _overflow("*", "Long", a, b)


def long_quot(a: int, b: int) -> int:
    """A ``Long``'s ``quot``: only the least ``Long`` divided by -1 overflows; by zero
    a panic."""
    n = quot(a, b)
    if n <= 9223372036854775807:
        return n
    raise _overflow("quot", "Long", a, b)


def byte_add(a: int, b: int) -> int:
    """A ``Byte``'s ``+``."""
    n = a + b
    if n <= 255:
        return n
    raise _overflow("+", "Byte", a, b)


def byte_sub(a: int, b: int) -> int:
    """A ``Byte``'s ``-``: below 0 overflows, a ``Byte`` being unsigned."""
    n = a - b
    if n >= 0:
        return n
    raise _overflow("-", "Byte", a, b)


def byte_mul(a: int, b: int) -> int:
    """A ``Byte``'s ``*``."""
    n = a * b
    if n <= 255:
        return n
    raise _overflow("*", "Byte", a, b)


# --- a Float's 32 bits (spec/00-syntax.md, syntax.numbers) ---
#
# A ``Float`` is a Python ``float`` rounded to the nearest 32-bit float after each
# operation. A ``+``, ``-``, ``*`` or ``/`` of two 32-bit floats done in 64 bits and then
# rounded is the 32-bit operation's own result, as 64 bits hold more than twice 24.

_F32 = struct.Struct("f")


def to_f32(x: float) -> float:
    """``x`` rounded to the nearest 32-bit float; past the largest, infinity (IEEE 754)."""
    try:
        return cast(float, _F32.unpack(_F32.pack(x))[0])
    except OverflowError:
        return math.copysign(math.inf, x)


def float_add(a: float, b: float) -> float:
    """A ``Float``'s ``+``."""
    return to_f32(a + b)


def float_sub(a: float, b: float) -> float:
    """A ``Float``'s ``-``."""
    return to_f32(a - b)


def sin(x: float) -> float:
    """``math.sin``: not a number for an infinity, as IEEE 754 says (Python's raises)."""
    return math.sin(x) if math.isfinite(x) or math.isnan(x) else math.nan


def cos(x: float) -> float:
    """``math.cos``: not a number for an infinity."""
    return math.cos(x) if math.isfinite(x) or math.isnan(x) else math.nan


def tan(x: float) -> float:
    """``math.tan``: not a number for an infinity."""
    return math.tan(x) if math.isfinite(x) or math.isnan(x) else math.nan


def float_mul(a: float, b: float) -> float:
    """A ``Float``'s ``*``."""
    return to_f32(a * b)


def float_div(a: float, b: float) -> float:
    """A ``Float``'s ``/``."""
    return to_f32(double_div(a, b))


def show_float32(x: float) -> str:
    """A ``Float`` as Candy writes it: the fewest digits that round back to it, so that
    ``0.1f`` is ``0.1``, not the ``0.10000000149011612`` it is held as."""
    for digits in range(1, 10):
        text = f"{x:.{digits}g}"
        if to_f32(float(text)) == x:
            return show_float(float(text))
    return show_float(x)


def eq[T](a: T, b: T) -> bool:
    """``=``: by structure and class (each record's and variant's ``__eq__``)."""
    return a == b


def ne[T](a: T, b: T) -> bool:
    """``!=``."""
    return a != b


def lt[T: (int, float, str)](a: T, b: T) -> bool:
    """``<``."""
    return a < b


def gt[T: (int, float, str)](a: T, b: T) -> bool:
    """``>``."""
    return a > b


def le[T: (int, float, str)](a: T, b: T) -> bool:
    """``<=``."""
    return a <= b


def ge[T: (int, float, str)](a: T, b: T) -> bool:
    """``>=``."""
    return a >= b


def and_(a: bool, b: bool) -> bool:
    """``and``: both arguments are values already, so nothing is left to short-circuit."""
    return a and b


def or_(a: bool, b: bool) -> bool:
    """``or``."""
    return a or b


def not_(a: bool) -> bool:
    """``not``."""
    return not a


# --- showing values (spec/60-library.md, library.show) ---

# A type as ``show`` reads it, written by the translator from the value's static type: a
# type's name (``"Int"``), or a tuple of the name and its arguments (``("List", "Int")``);
# in a record's field types, ``"'a"`` is its type variable ``a``.
type ShowType = str | tuple[ShowType, ...]

# Each record's and variant's class: its Candy name, the type variables of its type (a
# variant's are its sum's), and its fields' types, registered by the translated program.
_TYPES: dict[type, tuple[str, tuple[str, ...], tuple[ShowType, ...]]] = {}

_ESCAPES = {
    '"': '\\"',
    "\\": "\\\\",
    "\b": "\\b",
    "\f": "\\f",
    "\n": "\\n",
    "\r": "\\r",
    "\t": "\\t",
}


def register_type(
    cls: type, name: str, tvars: tuple[str, ...], fields: tuple[ShowType, ...]
) -> None:
    """Register a record's or variant's class for ``show``."""
    _TYPES[cls] = (name, tvars, fields)


def show(value: Any, ty: ShowType) -> str:
    """``value``, of Candy type ``ty``, as an expression that evaluates to it: a literal,
    or a constructor applied to its parts. (``value`` is ``Any``, not ``object``, so that
    mypy infers the type of a call passed as ``value`` from its own arguments.)"""
    name, args = (ty, ()) if isinstance(ty, str) else (cast(str, ty[0]), ty[1:])
    literal = _SHOW_LITERAL.get(name)
    if literal is not None:
        return literal(value)
    return _SHOW_BUILT.get(name, show_record)(value, args)


def show_list(value: Sequence[object], args: tuple[ShowType, ...]) -> str:
    """A list, ``(List item ...)``."""
    return show_items("List", [show(x, args[0]) for x in value])


def show_tup(value: Sequence[object], args: tuple[ShowType, ...]) -> str:
    """A tuple, ``(Tup item ...)``, each item of its own type."""
    return show_items("Tup", [show(x, t) for x, t in zip(value, args, strict=True)])


def show_map(value: Mapping[object, object], args: tuple[ShowType, ...]) -> str:
    """A map, ``(Map (Tup key value) ...)`` (*for now*, until a map literal)."""
    pairs = [f"(Tup {show(k, args[0])} {show(v, args[1])})" for k, v in value.items()]
    return show_items("Map", pairs)


def show_fn(_value: object, _args: tuple[ShowType, ...]) -> str:
    """A function, which can't be shown (a field's: the translator refuses the rest)."""
    raise CandyFail("show: a function can't be shown")


def show_record(value: object, args: tuple[ShowType, ...]) -> str:
    """A record or variant, as its constructor applied to its fields."""
    name, tvars, fields = _TYPES[type(value)]
    if not fields:
        return name
    subst = dict(zip(tvars, args, strict=False))
    items = cast(Sequence[object], value)
    return show_items(name, [show(x, bind(t, subst)) for x, t in zip(items, fields, strict=True)])


def bind(ty: ShowType, subst: Mapping[str, ShowType]) -> ShowType:
    """``ty`` with its type variables (``"'a"``) replaced by ``subst``'s types (``Any``
    for one ``subst`` lacks)."""
    if isinstance(ty, str):
        return subst.get(ty[1:], "Any") if ty.startswith("'") else ty
    return tuple(bind(t, subst) for t in ty)


def show_items(head: str, items: Sequence[str]) -> str:
    """``(head item ...)``."""
    return "(" + " ".join((head, *items)) + ")"


def show_float(x: float) -> str:
    """A float as Candy writes it, digits on both sides of its ``.`` and an exponent with
    no ``+`` or leading zeros (``1.0e20``, ``1.5e-5``); infinity and not a number, which
    have no literal, as Candy that evaluates to them (spec/60-library.md, library.math)."""
    if math.isnan(x):
        return "math.NAN"
    if math.isinf(x):
        return "math.INF" if x > 0 else "(- 0.0 math.INF)"
    text = repr(x)
    if "e" not in text:
        return text
    mantissa, exponent = text.split("e")
    if "." not in mantissa:
        mantissa += ".0"
    sign = "-" if exponent.startswith("-") else ""
    return f"{mantissa}e{sign}{exponent.lstrip('+-').lstrip('0') or '0'}"


def show_string(text: str) -> str:
    """A string literal: quoted, with Candy's escapes (spec/00-syntax.md, syntax.strings)."""
    out = [_ESCAPES.get(c, c if c >= " " else f"\\u{ord(c):04x}") for c in text]
    return '"' + "".join(out) + '"'


def show_any(value: object) -> str:
    """A value whose Candy type is ``Any``, shown from its Python value: exact but for a
    ``Char`` (shown as a ``String``), a ``Long`` or ``Byte`` (as an ``Int``), a ``Float``
    (as a ``Double``), a ``Tup`` (as a ``List``), and a missing value (as ``nil``)."""
    if value is None:
        return "nil"
    if type(value) in _TYPES:
        return show_record(value, ())
    for py, ty in _ANY_TYPES:  # bool before int: a bool is an int in Python
        if isinstance(value, py):
            return show(value, ty)
    return show(value, ("List", "Any")) if isinstance(value, tuple) else repr(value)


def text_any(value: Any) -> str:
    """A value of type ``Any`` as ``put`` and ``format`` write it: a string as its text."""
    return value if isinstance(value, str) else show_any(value)


# How ``show`` writes each built-in type without parts, and each with them.
_SHOW_LITERAL: dict[str, Callable[[Any], str]] = {
    "Int": str,
    "Long": lambda x: f"{x}l",
    "Byte": lambda x: f"{x}b",
    "Float": lambda x: show_float32(x) + "f" if math.isfinite(x) else f"(to-float {show_float(x)})",
    "Double": show_float,
    "Bool": lambda x: "true" if x else "false",
    "Unit": lambda _: "nil",
    "Char": lambda x: "\\" + x,
    "String": show_string,
    "Any": show_any,
}
_ANY_TYPES: tuple[tuple[type, ShowType], ...] = (
    (bool, "Bool"),
    (int, "Int"),
    (float, "Double"),
    (str, "String"),
    (dict, ("Map", "Any", "Any")),
)
_SHOW_BUILT: dict[str, Callable[[Any, tuple[ShowType, ...]], str]] = {
    "List": show_list,
    "Tup": show_tup,
    "Map": show_map,
    "Fn": show_fn,
}

# --- collections ---


def at[T](coll: Sequence[T], i: int) -> T:
    """The item at index ``i``, which must be ``0 <= i < len(coll)`` (spec/60-library.md,
    library.bounds): a negative index doesn't count from the end."""
    if 0 <= i < len(coll):
        return coll[i]
    raise CandyFail(f"at: index out of range: {i}, for length {len(coll)}")


def slice_[S: Sequence[Any]](coll: S, i: int, j: int) -> S:
    """Items ``i`` up to (not including) ``j``, which must be ``0 <= i <= j <= len(coll)``:
    neither counts from the end, and the slice isn't cut short. A string's slice is a
    string, a tuple's a tuple."""
    if 0 <= i <= j <= len(coll):
        return cast(S, coll[i:j])
    raise CandyFail(f"slice: index out of range: {i} to {j}, for length {len(coll)}")


def char_at(s: str, i: int) -> str:
    """The character at index ``i`` of ``s``, as ``at`` (a ``Char``, which Python spells
    ``str``)."""
    if 0 <= i < len(s):
        return s[i]
    raise CandyFail(f"string.at: index out of range: {i}, for length {len(s)}")


def substring(s: str, i: int, j: int) -> str:
    """Characters ``i`` up to (not including) ``j`` of ``s``, as ``slice_``."""
    if 0 <= i <= j <= len(s):
        return s[i:j]
    raise CandyFail(f"string.slice: index out of range: {i} to {j}, for length {len(s)}")


def join(coll: Sequence[str], delim: str) -> str:
    """The strings in ``coll`` joined with ``delim``."""
    return delim.join(coll)


def list_map[A, B](f: Callable[[A], B], xs: Sequence[A]) -> tuple[B, ...]:
    """``f`` of each item of ``xs``. A built-in, not Candy, for speed: Candy adds to a list
    by copying it (doc/hl_rqmt/system_prelude.md, step 5)."""
    return tuple(map(f, xs))


def list_filter[A](keep: Callable[[A], bool], xs: Sequence[A]) -> tuple[A, ...]:
    """The items of ``xs`` for which ``keep`` is true (a built-in for speed, as ``list_map``)."""
    return tuple(x for x in xs if keep(x))


def list_fold[A, B](f: Callable[[B, A], B], acc: B, xs: Sequence[A]) -> B:
    """``f`` applied to ``acc`` and each item of ``xs`` in turn (a built-in for speed)."""
    return functools.reduce(f, xs, acc)


def list_map_acc[S, A, B](
    f: Callable[[S, A], tuple[S, B]], state: S, xs: Sequence[A]
) -> tuple[S, tuple[B, ...]]:
    """``f`` of the state and each item of ``xs`` in turn, giving the next state and the
    item's result: the last state, and the results (a built-in for speed, as ``list_map``)."""
    results: list[B] = []
    for x in xs:
        state, y = f(state, x)
        results.append(y)
    return state, tuple(results)


def map_get[K, V](m: Mapping[K, V], key: K, ty: ShowType | None = None) -> V:
    """The value for ``key``, which must be in ``m``: else a panic, writing the key as
    ``show`` does, by its type ``ty`` (from the value, if its type isn't known)."""
    try:
        return m[key]
    except KeyError:
        shown = show_any(key) if ty is None else show(key, ty)
        raise CandyFail(f"map.at: no key {shown}") from None


def map_has[K, V](m: Mapping[K, V], key: K) -> bool:
    """Whether ``key`` is in ``m``."""
    return key in m


def map_set[K, V](m: Mapping[K, V], key: K, val: V) -> Mapping[K, V]:
    """A new map: ``m`` with ``key`` set to ``val``."""
    return {**m, key: val}


def map_keys[K, V](m: Mapping[K, V]) -> tuple[K, ...]:
    """The keys of ``m``, in the order they were first set."""
    return tuple(m)


def str_contains(part: str, s: str) -> bool:
    """Whether ``part`` is in ``s``."""
    return part in s


# The library's list operations (doc/hl_rqmt/library.md, "Built-in or prelude"): a list is
# the host's tuple, so its operations are the host's.


def list_any[A](pred: Callable[[A], bool], xs: Sequence[A]) -> bool:
    """Whether ``pred`` is true of some item of ``xs``."""
    return any(pred(x) for x in xs)


def list_all[A](pred: Callable[[A], bool], xs: Sequence[A]) -> bool:
    """Whether ``pred`` is true of every item of ``xs``."""
    return all(pred(x) for x in xs)


def list_find_index[A](pred: Callable[[A], bool], xs: Sequence[A]) -> int:
    """The index of the first item of ``xs`` that ``pred`` is true of, or -1."""
    return next((i for i, x in enumerate(xs) if pred(x)), -1)


def list_reverse[A](xs: Sequence[A]) -> tuple[A, ...]:
    """The items of ``xs``, last first."""
    return tuple(reversed(xs))


def list_range(start: int, end: int) -> tuple[int, ...]:
    """The integers from ``start`` up to (not including) ``end``."""
    return tuple(range(start, end))


def list_take[A](n: int, xs: Sequence[A]) -> tuple[A, ...]:
    """The first ``n`` items of ``xs`` (all of them if it has fewer)."""
    return tuple(xs[: max(n, 0)])


def list_drop[A](n: int, xs: Sequence[A]) -> tuple[A, ...]:
    """``xs`` without its first ``n`` items."""
    return tuple(xs[max(n, 0) :])


def list_concat[A](xss: Sequence[Sequence[A]]) -> tuple[A, ...]:
    """The lists in ``xss``, one after another."""
    return tuple(itertools.chain.from_iterable(xss))


def list_zip[A, B](xs: Sequence[A], ys: Sequence[B]) -> tuple[tuple[A, B], ...]:
    """Pairs of the items of ``xs`` and ``ys`` at the same index, as many as the shorter."""
    return tuple(zip(xs, ys, strict=False))


def list_contains[A](x: A, xs: Sequence[A]) -> bool:
    """Whether ``xs`` has an item equal to ``x``."""
    return x in xs


def map_from[K, V](pairs: Sequence[tuple[K, V]]) -> Mapping[K, V]:
    """A map of ``pairs`` (key, value); a later pair wins over an earlier one."""
    return dict(pairs)


# --- strings ---


def starts_with(text: str, prefix: str) -> bool:
    """Whether ``text`` starts with ``prefix``."""
    return text.startswith(prefix)


def ends_with(text: str, suffix: str) -> bool:
    """Whether ``text`` ends with ``suffix``."""
    return text.endswith(suffix)


def split(text: str, sep: str) -> tuple[str, ...]:
    """The parts of ``text`` between occurrences of ``sep``; an empty ``sep`` a panic."""
    if sep == "":
        raise CandyFail("string.split: an empty separator")
    return tuple(text.split(sep))


def code(text: str) -> int:
    """The code point of ``text``, one character; else a panic."""
    if len(text) != 1:
        raise CandyFail(f"string.code: not one character: {show_string(text)}")
    return ord(text)


def repeat(text: str, n: int) -> str:
    """``text`` ``n`` times over (empty if ``n`` is not positive)."""
    return text * max(n, 0)


def isspace(text: str) -> bool:
    """Whether ``text`` is all whitespace (and not empty)."""
    return text.isspace()


# The text `string.to-int` and `string.to-float` read: a sign, then ASCII digits; a float's
# with a `.` or an exponent (Python's `int` and `float` take more: spaces, `_`, `inf`, and
# other scripts' digits).
_INT_TEXT = re.compile(r"[+-]?[0-9]+")
_FLOAT_TEXT = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)([eE][+-]?[0-9]+)?")


def _read_int(name: str, what: str, text: str) -> int:
    """``text`` as an integer, for ``name``; if it isn't one, a panic."""
    if _INT_TEXT.fullmatch(text) is None:
        raise CandyFail(f"{name}: not {what}: {show_string(text)}")
    return int(text)


def to_int(text: str) -> int:
    """``text`` parsed as an ``Int``; not one, or out of its range, a panic."""
    n = _read_int("string.to-int", "an Int", text)
    if -2147483648 <= n <= 2147483647:
        return n
    raise CandyFail(f"string.to-int: {text} is out of range: an Int is -2147483648 to 2147483647")


def to_long(text: str) -> int:
    """``text`` parsed as a ``Long``; not one, or out of its range, a panic."""
    n = _read_int("string.to-long", "a Long", text)
    if -(2**63) <= n <= 2**63 - 1:
        return n
    raise CandyFail(
        f"string.to-long: {text} is out of range: a Long is -9223372036854775808 to "
        "9223372036854775807"
    )


def to_float(text: str) -> float:
    """``text`` parsed as a ``Double``; not a number, a panic."""
    if _FLOAT_TEXT.fullmatch(text) is None:
        raise CandyFail(f"string.to-float: not a number: {show_string(text)}")
    return float(text)


# --- the conversions (spec/40-expressions.md, expr.conversions) ---

# Each integer type's name and range (spec/00-syntax.md, syntax.numbers).
_INT_RANGES = {
    "to-int": ("an Int", -(2**31), 2**31 - 1),
    "to-long": ("a Long", -(2**63), 2**63 - 1),
    "to-byte": ("a Byte", 0, 255),
}


def _to_integer(name: str, x: float) -> int:
    """The number ``x`` as the integer type ``name`` converts to, a float truncated toward
    zero; a panic if it is out of that type's range, or not a finite number."""
    what, least, most = _INT_RANGES[name]
    shown = show_float(x) if isinstance(x, float) else str(x)
    if isinstance(x, float) and not math.isfinite(x):
        raise CandyFail(f"{name}: {shown} is out of range: {what} is {least} to {most}")
    n = int(x)
    if not least <= n <= most:
        raise CandyFail(f"{name}: {shown} is out of range: {what} is {least} to {most}")
    return n


def num_to_int(x: float) -> int:
    """``(to-int x)``: ``x`` as an ``Int``."""
    return _to_integer("to-int", x)


def num_to_long(x: float) -> int:
    """``(to-long x)``: ``x`` as a ``Long``."""
    return _to_integer("to-long", x)


def num_to_byte(x: float) -> int:
    """``(to-byte x)``: ``x`` as a ``Byte``."""
    return _to_integer("to-byte", x)


def num_to_float(x: float) -> float:
    """``(to-float x)``: ``x`` as a ``Float``, rounded to 32 bits."""
    return to_f32(float(x))


def num_to_double(x: float) -> float:
    """``(to-double x)``: ``x`` as a ``Double``."""
    return float(x)


def is_decimal(text: str) -> bool:
    """Whether ``text`` is all ASCII decimal digits (and not empty), the digits ``to_int``
    reads (Python's ``isdecimal`` takes other scripts' digits too)."""
    return text.isascii() and text.isdecimal()


def hex_char(text: str) -> str:
    """The character whose code is ``text`` in hexadecimal: ``hex_char("41")`` is ``"A"``."""
    return chr(int(text, 16))


def replace(text: str, old: str, new: str) -> str:
    """``text`` with the first ``old`` replaced by ``new``."""
    return text.replace(old, new, 1)


# --- files ---


def slurp(path: str) -> str:
    """The whole text of the file at ``path``; one it can't read is a panic (spec/60-library.md,
    library.errors)."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as err:
        raise CandyFail(f"slurp: can't read {path}") from err


def put_err(text: str) -> None:
    """Print ``text`` on standard error."""
    print(text, file=sys.stderr)


def spit(path: str, text: str) -> None:
    """Write ``text`` to ``path``, replacing its contents; one it can't write is a panic."""
    try:
        Path(path).write_text(text, encoding="utf-8")
    except OSError as err:
        raise CandyFail(f"spit: can't write {path}") from err


def file_exists(path: str) -> bool:
    """Whether ``path`` is a file (``slurp`` would otherwise search for it)."""
    return Path(path).is_file()


def make_dirs(path: str) -> None:
    """Create the directory ``path``, and any missing parents, unless it exists."""
    Path(path).mkdir(parents=True, exist_ok=True)


def path_stem(path: str) -> str:
    """The file name in ``path`` without its extension: ``src/x/prog.cdy`` -> ``prog``."""
    return Path(path).stem


def path_dir(path: str) -> str:
    """The directory part of ``path``."""
    return str(Path(path).parent)


def path_join(directory: str, name: str) -> str:
    """``name`` inside ``directory``."""
    return str(Path(directory) / name)


def path_resolve(path: str) -> str:
    """``path`` made absolute, with symbolic links and ``..`` resolved."""
    return str(Path(path).resolve())


# --- infra ---


class CandyFail(Exception):
    """Raised by ``fail`` and the bounds checks: a panic, which a Candy program can't catch
    (spec/60-library.md, library.errors)."""


def fail(msg: str) -> NoReturn:
    """Panic with the message ``msg``: the program stops."""
    raise CandyFail(msg)


def panic_message(err: BaseException) -> str | None:
    """The panic ``err`` is, as its message (spec/60-library.md, library.errors): a
    ``CandyFail``, or a recursion too deep; ``None`` for any other error, a bug in the
    translator or the runtime."""
    if isinstance(err, CandyFail):
        return str(err)
    if isinstance(err, RecursionError):
        return "stack overflow"
    return None


def panic_hook(kind: type[BaseException], err: BaseException, trace: TracebackType | None) -> None:
    """``sys.excepthook`` for a Candy program: a panic nothing caught prints ``candy:
    <message>``, and Python then exits with 1; any other error, a bug, keeps Python's
    traceback, and so does a panic if ``CANDY_TRACEBACK=1``, for debugging."""
    message = panic_message(err)
    if message is None or os.environ.get("CANDY_TRACEBACK") == "1":
        sys.__excepthook__(kind, err, trace)
    else:
        print(f"candy: {message}", file=sys.stderr)


def stop_on_panic() -> None:
    """Make a panic stop the program with its message, not a traceback (``panic_hook``);
    every translated program calls it first."""
    sys.excepthook = panic_hook


def get_args() -> tuple[str, ...]:
    """The command-line arguments, without the program name."""
    return tuple(sys.argv[1:])


def run_main(main: Callable[[tuple[str, ...]], int]) -> NoReturn:
    """Run a Candy program's ``main`` with the command-line arguments and exit with its
    result. A ``fail``, or a file that can't be read, prints ``candy: <error>`` and exits
    with 1."""
    try:
        status = main(get_args())
    except (CandyFail, OSError) as err:
        print(f"candy: {err}", file=sys.stderr)
        status = 1
    sys.exit(status)


# --- macros (doc/hl_rqmt/macros.md) ---

# Counts the names fresh_name makes; restart_fresh_names restarts it, so a program's
# translation doesn't depend on what was translated before it.
_FRESH = [itertools.count(1)]


def fresh_name(prefix: str) -> str:
    """A new name, ``prefix__N``, for a macro to introduce. The reader rejects ``__`` in a
    name, so no program can spell it."""
    return f"{prefix}__{next(_FRESH[0])}"


def run_caught[A](f: Callable[[None], A]) -> tuple[tuple[A, ...], str]:
    """``f(None)``, as ``((value,), "")``; or, if it panicked (``panic_message``), ``((),
    message)``. For tools that run the translator or a program in-process
    (``translator.catch-panic``)."""
    try:
        return (f(None),), ""
    except (CandyFail, RecursionError) as err:
        return (), cast(str, panic_message(err))


# The translator's stack (translator.deeply): enough for a ``cond`` of 5000 clauses, about
# seven frames a clause in analysis. The stack is address space, its pages touched only as
# deep as a translation goes.
DEEP_FRAMES = 100_000
DEEP_STACK = 512 * 1024 * 1024


def deeply[A](f: Callable[[None], A]) -> A:
    """``f(None)`` on a deep stack: a thread of its own with ``DEEP_STACK`` bytes, and
    Python's recursion limit ``DEEP_FRAMES`` meanwhile; its value, or what it raised,
    raised again here (``translator.deeply``: the translator's own depth isn't a
    program's). Already on one, ``f(None)`` here."""
    if threading.current_thread().name == "cdy-deeply":
        return f(None)
    done: list[A] = []
    raised: list[BaseException] = []

    def run() -> None:
        try:
            done.append(f(None))
        except BaseException as err:  # noqa: BLE001  # pylint: disable=broad-exception-caught
            raised.append(err)

    limit, size = sys.getrecursionlimit(), threading.stack_size()
    sys.setrecursionlimit(max(limit, DEEP_FRAMES))
    threading.stack_size(DEEP_STACK)
    try:
        worker = threading.Thread(target=run, name="cdy-deeply")
        worker.start()
        worker.join()
    finally:
        threading.stack_size(size)
        sys.setrecursionlimit(limit)
    if raised:
        raise raised[0]
    return done[0]


def capture_output[A](f: Callable[[None], A]) -> tuple[A, str]:
    """``f(None)``, and what it wrote to the standard output meanwhile, which is then not
    written (``translator.capture-output``)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        value = f(None)
    return value, out.getvalue()


def target_check(paths: Sequence[str]) -> str:
    """The Python target's checker on the files ``paths`` the translator wrote: ``mypy
    --strict``, all in one run, as a tool (not imported: the runtime needs only the
    standard library). ``""`` if they pass, else its report (``translator.target-check``,
    the driver's ``--check``)."""
    done = subprocess.run(
        (sys.executable, "-m", "mypy", "--strict", "--no-incremental", *paths),
        capture_output=True,
        text=True,
        check=False,
    )
    return "" if done.returncode == 0 else (done.stdout + done.stderr).strip() or "mypy failed"


def restart_fresh_names(_: None) -> None:
    """Restart the count of ``fresh_name``, as the translator does once per translation, so a
    program's translation depends on it alone (spec/50-macros.md, macros.gensym)."""
    _FRESH[0] = itertools.count(1)


def host_fn(fn: Callable[..., object]) -> Callable[..., object]:
    """``fn`` as a ``HostFn``, a value only the host looks into (spec/20-types.md,
    types.host)."""
    return fn


def module_dir(fn: Callable[..., object]) -> str:
    """The directory of the Python module that defines the function ``fn``."""
    return str(Path(module_globals(fn)["__file__"]).parent)


def module_globals(fn: Callable[..., object]) -> dict[str, Any]:
    """The namespace of the module that defines the function ``fn``. (Generated code types
    a Candy function as a ``Callable``, which has no ``__globals__``.)"""
    return cast(dict[str, Any], getattr(fn, "__globals__"))  # noqa: B009


def call_macro(macro: Any, args: Sequence[Any], where: str) -> Any:
    """``macro`` called on the forms ``args``. An error in it, a ``fail`` or a bug, starts
    with ``where`` (the call's position and the macro's name)."""
    try:
        return macro(args)
    except CandyFail as err:
        raise CandyFail(f"{where}{err}") from err
    except Exception as err:  # pylint: disable=broad-exception-caught
        raise CandyFail(f"{where}{type(err).__name__}: {err}") from err
