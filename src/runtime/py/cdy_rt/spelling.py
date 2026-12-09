"""The Python spellings of Candy's built-ins: what each translates to in Python. What a
built-in is (special form, operator, or function or value with a type) is declared in
Candy, in ``src/cdy/special.cdy`` and ``src/cdy/system.cdy``, which the translator checks
against these spellings both ways (``doc/hl_rqmt/symbol_table.md``). Each is keyed by its
declaration module and name, ``translator.fresh-name``, except ``system``'s, which keep
their own names (``len``); the modules these keys name are the declaration modules
(``include.cdy``, ``declaration-modules``; ``doc/hl_rqmt/stdlib.md``, step 1).

Modelled on schmuz's ``src/py_smz/table.py`` (``OP_TABLE``). Differences from schmuz:

- Entries are typed ``Spelling`` records instead of dicts, and ``kind`` says how the
  translator renders the symbol (operator, call, value). Special forms have no entry.
- The spellings are immutable, and cover only the built-ins: a program's own names are in the
  translator's scope (``doc/hl_rqmt/symbol_table.md``).
- No arity: a built-in's arity comes from its type in ``src/cdy/system.cdy``. Calls render
  every argument (schmuz rendered only ``arity`` of them, defaulting to 1).
- Generated code refers to primitives through ``PRIMITIVES_MODULE`` and ``SPELLING_MODULE``,
  so changing where they live is a one-line change here.
- Candy literals (``true``/``false``, chars, string escapes) replace schmuz's ``true``,
  ``false``, ``LF``, ``DQ``, ``BS``, ``ES``, ... symbols.
"""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Literal, NamedTuple

# Modules the generated code refers to, by name (py_emit.cdy's PY_IMPORTS lists the imports).
# ``PRIMITIVES_MODULE`` holds the primitives (``primitives.py``); ``SPELLING_MODULE`` is
# this module, which the translator needs for ``spellings``.
PRIMITIVES_MODULE = "cdy_rt.primitives"
KERNEL_MODULE = "cdy_rt.kernel"
SPELLING_MODULE = "cdy_rt.spelling"

# How the translator renders a symbol:
#   binop    - arithmetic, ``a + b``; folds left with more than two arguments
#   compare  - comparison, ``a < b``; chains with more than two arguments
#   boolop   - ``and`` / ``or``; short-circuits
#   unary    - prefix operator, ``not a``
#   call     - a function call, ``py(args...)``
#   value    - a Python expression, used as is (``math.pi``, ``None``)
#   index    - indexing: ``py``, the runtime helper, which checks the bounds and says so
#              in Candy's words (spec/60-library.md, library.bounds), a literal index too
#   type     - a built-in type, ``tuple[{}, ...]``: its arguments, joined, replace ``{}``
Kind = Literal["binop", "compare", "boolop", "unary", "call", "value", "index", "type"]


class Spelling(NamedTuple):
    """What one Candy symbol translates to: an operator's ``value`` is the Python function
    it is as a value (``(fold + 0 xs)``; spec/40-expressions.md, expr.operator-values), or
    ``""`` if it can't be one."""

    py: str
    kind: Kind
    value: str = ""


Spellings = Mapping[str, Spelling]


def call(py: str) -> Spelling:
    """An entry for a function call to the Python name ``py``."""
    return Spelling(py, "call")


def primitive(name: str) -> Spelling:
    """An entry for a call to a primitive in ``primitives.py``."""
    return call(f"{PRIMITIVES_MODULE}.{name}")


def kernel(name: str) -> Spelling:
    """An entry for a call to a function of the kernel's, in ``kernel.py``."""
    return call(f"{KERNEL_MODULE}.{name}")


def value(py: str) -> Spelling:
    """An entry for a Python expression used as a value."""
    return Spelling(py, "value")


def operator(py: str, kind: Kind, name: str = "") -> Spelling:
    """An operator's entry: ``py`` infix (or prefix), and as a value the primitive
    ``name`` in ``primitives.py`` (none if ``name`` is empty)."""
    return Spelling(py, kind, f"{PRIMITIVES_MODULE}.{name}" if name else "")


def type_(py: str) -> Spelling:
    """An entry for a built-in type, its arguments in place of ``{}``."""
    return Spelling(py, "type")


# The built-in types (system.cdy's bodiless defts). ``_cdy_Any`` and ``_cdy_Mapping`` are
# what every generated file imports ``Any`` and ``Mapping`` as.
TYPES: Spellings = {
    "Int": type_("int"),
    "Long": type_("int"),
    "Byte": type_("int"),
    "Float": type_("float"),
    "Double": type_("float"),
    "Bool": type_("bool"),
    "Char": type_("str"),
    "String": type_("str"),
    "Unit": type_("None"),
    "Any": type_("_cdy_Any"),
    "List": type_("tuple[{}, ...]"),
    "Map": type_("_cdy_Mapping[{}]"),
}

# The math module's built-ins (src/cdy/math.cdy), keyed ``math.``; and the operators.
MATH: Spellings = {
    "math.PI": value("math.pi"),
    "math.INF": value("math.inf"),
    "math.NAN": value("math.nan"),
    "math.sin": primitive("sin"),
    "math.cos": primitive("cos"),
    "math.tan": primitive("tan"),
    "+": operator("+", "binop", "add"),
    "++": operator("+", "binop", "append"),  # strings or lists (tuples)
    "-": operator("-", "binop", "sub"),
    "*": operator("*", "binop", "mul"),
    "/": operator("/", "binop", "div"),
    "quot": operator("//", "binop", "quot"),  # integer division, rounding down
    "mod": operator("%", "binop", "mod"),  # its remainder, with the divisor's sign
    "to-int": primitive("num_to_int"),
    "to-long": primitive("num_to_long"),
    "to-byte": primitive("num_to_byte"),
    "to-float": primitive("num_to_float"),
    "to-double": primitive("num_to_double"),
}

BOOL: Spellings = {
    "=": operator("==", "compare", "eq"),
    "!=": operator("!=", "compare", "ne"),
    "<": operator("<", "compare", "lt"),
    ">": operator(">", "compare", "gt"),
    "<=": operator("<=", "compare", "le"),
    ">=": operator(">=", "compare", "ge"),
    "and": operator("and", "boolop", "and_"),
    "or": operator("or", "boolop", "or_"),
    "not": operator("not", "unary", "not_"),
    "nil": value("None"),
}

IO: Spellings = {
    "put-line": call("print"),
    # ``emit`` writes ``text`` and ``show`` by the argument's static type; as a value (or
    # for a translator that doesn't), ``text`` goes by the Python value.
    "text": primitive("text_any"),
    "show": primitive("show"),
    "put-err": primitive("put_err"),
    "slurp": primitive("slurp"),
    "spit": primitive("spit"),
    "file-exists": primitive("file_exists"),
    "make-dirs": primitive("make_dirs"),
    "path-stem": primitive("path_stem"),
    "path-dir": primitive("path_dir"),
    "path-join": primitive("path_join"),
    "path-resolve": primitive("path_resolve"),
}

COLLECTION: Spellings = {
    "len": call("len"),
    "empty-list": value("()"),
    # Rendered as ``coll[i]``, which mypy types precisely (``t[0]`` of a ``tuple[str, int]``
    # is a ``str``); ``primitives.at`` would type it as the join of the element types.
    "at": Spelling(f"{PRIMITIVES_MODULE}.at", "index"),
    "slice": primitive("slice_"),
    # Writable in Candy (the prelude), but built in for speed: Candy adds to a list by
    # copying it, so its own map would take quadratic time.
    "map": primitive("list_map"),
    "filter": primitive("list_filter"),
    "fold": primitive("list_fold"),
    "map-acc": primitive("list_map_acc"),
    # The map module's built-ins (src/cdy/map.cdy), keyed ``map.``: ``map.set`` returns a
    # new map. Each keeps its Python function from before (``map_get``).
    "map.empty": value("{}"),
    "map.at": primitive("map_get"),
    "map.has": primitive("map_has"),
    "map.set": primitive("map_set"),
    "map.keys": primitive("map_keys"),
    "map.from": primitive("map_from"),
    "map.size": call("len"),
    # The library (doc/hl_rqmt/library.md): a list is the host's tuple, so its operations
    # are built-ins.
    "any": primitive("list_any"),
    "all": primitive("list_all"),
    "find-index": primitive("list_find_index"),
    "reverse": primitive("list_reverse"),
    "range": primitive("list_range"),
    "take": primitive("list_take"),
    "drop": primitive("list_drop"),
    "concat": primitive("list_concat"),
    "zip": primitive("list_zip"),
    "contains": primitive("list_contains"),
}

# The string module's built-ins (src/cdy/string.cdy), keyed ``string.``. Each keeps its
# Python function from before (``substring``, ``isspace``), which a translator before the
# move still calls.
STRING: Spellings = {
    "string.len": call("len"),
    "string.at": Spelling(f"{PRIMITIVES_MODULE}.char_at", "index"),
    "string.slice": primitive("substring"),
    "string.contains": primitive("str_contains"),
    "string.to-int": primitive("to_int"),
    "string.to-long": primitive("to_long"),
    "string.to-float": primitive("to_float"),
    "string.is-decimal": primitive("is_decimal"),
    "string.hex-char": primitive("hex_char"),
    "string.starts-with": primitive("starts_with"),
    "string.ends-with": primitive("ends_with"),
    "string.split": primitive("split"),
    "string.join": primitive("join"),
    "string.repeat": primitive("repeat"),
    "string.code": primitive("code"),
    "string.replace": primitive("replace"),
    "string.is-space": primitive("isspace"),
}

# For the translator (translator.cdy's, so keyed ``translator.``): these spellings, which it
# reads as Candy data (each entry a pair, its text and kind; doc/hl_rqmt/symbol_table.md).
# schmuz read its table through ``op-tab-*`` functions.
TRANSLATOR: Spellings = {
    "translator.spellings": value(f"{KERNEL_MODULE}.SPELLINGS"),
}

# Macros (doc/hl_rqmt/host_macros.md): the translator calls a macro, which runs on the
# interpreter; ``fresh-name`` is behind ``gensym`` (form.cdy).
MACRO: Spellings = {
    "translator.call-macro": primitive("call_macro"),
    "translator.HostFn": type_("_cdy_Callable[..., object]"),
    "translator.host-fn": primitive("host_fn"),
    "translator.module-dir": primitive("module_dir"),
    "translator.fresh-name": primitive("fresh_name"),
    "translator.restart-fresh-names": primitive("restart_fresh_names"),
    # For tools that run the translator or a program in-process (the spec's runner).
    "translator.run-caught": primitive("run_caught"),
    "translator.capture-output": primitive("capture_output"),
    "translator.deeply": primitive("deeply"),
    # The target's checker on what the translator wrote (the driver's --check).
    "translator.target-check": primitive("target_check"),
}

# The kernel's sequence (seq.cdy, a declaration module only the translator imports;
# doc/hl_rqmt/kernel_tree.md): a tuple, as a list is, spelled as the list's primitives.
SEQ: Spellings = {
    "seq.Seq": type_("tuple[{}, ...]"),
    "seq.empty": value("()"),
    "seq.of": kernel("seq_of"),
    "seq.range": primitive("list_range"),
    "seq.from": call("tuple"),
    "seq.to-list": call("tuple"),
    "seq.append": operator("+", "binop", "append"),
    "seq.concat": primitive("list_concat"),
    "seq.len": call("len"),
    "seq.at": Spelling(f"{PRIMITIVES_MODULE}.at", "index"),
    "seq.slice": primitive("slice_"),
    "seq.take": primitive("list_take"),
    "seq.drop": primitive("list_drop"),
    "seq.reverse": primitive("list_reverse"),
    "seq.zip": primitive("list_zip"),
    "seq.map": primitive("list_map"),
    "seq.filter": primitive("list_filter"),
    "seq.fold": primitive("list_fold"),
    "seq.map-acc": primitive("list_map_acc"),
    "seq.any": primitive("list_any"),
    "seq.all": primitive("list_all"),
    "seq.find-index": primitive("list_find_index"),
    "seq.contains": primitive("list_contains"),
}

# The kernel's map (table.cdy, doc/hl_rqmt/kernel_structures.md): a persistent table,
# the Python host's in kernel.py.
TABLE: Spellings = {
    "table.Table": type_(f"{KERNEL_MODULE}.Table[{{}}]"),
    "table.empty": value(f"{KERNEL_MODULE}.TABLE_EMPTY"),
    "table.at": kernel("table_at"),
    "table.has": kernel("table_has"),
    "table.set": kernel("table_set"),
    "table.update": kernel("table_update"),
    "table.keys": kernel("table_keys"),
    "table.values": kernel("table_values"),
    "table.from": kernel("table_from"),
    "table.size": kernel("table_size"),
}

INFRA: Spellings = {
    "fail": primitive("fail"),
}

SPELLINGS: Spellings = MappingProxyType(
    {
        **TYPES,
        **MATH,
        **BOOL,
        **IO,
        **COLLECTION,
        **STRING,
        **TRANSLATOR,
        **SEQ,
        **TABLE,
        **MACRO,
        **INFRA,
    }
)
