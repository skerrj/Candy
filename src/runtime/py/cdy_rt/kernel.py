"""The kernel's data structures, the Python host's (doc/hl_rqmt/kernel_structures.md): the
translator's own, apart from the library's ``List`` and ``Map``, which a program uses
(``primitives.py``). Standard library only, as the rest of the runtime."""

from collections.abc import Callable, Mapping, Sequence
from typing import Any, Generic, TypeVar

from cdy_rt.primitives import CandyFail, show_any
from cdy_rt.spelling import SPELLINGS as _SPELLINGS
from cdy_rt.spelling import Spelling

# --- the kernel's sequence (seq.cdy): a tuple; the rest are the list's primitives ---


def seq_of[T](*items: T) -> tuple[T, ...]:
    """``(seq.of a b c)``: a sequence of its arguments."""
    return items


# --- the kernel's map (table.cdy) ---
#
# A small table, of at most ``SMALL`` keys, is a dict copied whole at each ``set``: as cheap
# as a copy gets, and read as fast as Python reads. A larger one is a hash array mapped
# trie: persistent, so ``table_set`` makes a new table sharing all but one path with the old
# one, which stays as it was. A node is a bitmap of which of its 32 slots are used and a
# tuple of them, each an entry, ``(key, value, order)``, or a node a level down; a key's
# hash picks its slot five bits a level. Two keys whose whole hashes are equal share a
# ``_Collision``. ``order`` numbers a key when it is first set, so ``keys`` and ``values``
# keep that order, as a dict's do.

SMALL = 8
_HASH_BITS = 64
_MASK = (1 << _HASH_BITS) - 1
_LEVEL = 5

type _Entry = tuple[Any, Any, int]


class _Node:  # pylint: disable=too-few-public-methods
    """A trie node: ``bitmap``'s bit ``i`` says slot ``i`` is used; ``items`` the used
    slots, in order, each an entry or a node."""

    __slots__ = ("bitmap", "items")

    def __init__(self, bitmap: int, items: tuple[Any, ...]) -> None:
        self.bitmap = bitmap
        self.items = items


class _Collision:  # pylint: disable=too-few-public-methods
    """The entries of keys whose hashes are equal."""

    __slots__ = ("entries",)

    def __init__(self, entries: tuple[_Entry, ...]) -> None:
        self.entries = entries


_K = TypeVar("_K")
_V_co = TypeVar("_V_co", covariant=True)


class Table(Generic[_K, _V_co]):  # noqa: UP046  # pylint: disable=too-few-public-methods
    """The kernel's map: ``small``, its dict while it is small, else ``None`` and ``root``
    its trie; its number of keys; and the next key's order (in the trie). Covariant in its
    values, as ``Mapping`` is: a table is never changed, so a table of tuples is a table of
    ``Sequence``s, as Python spells a ``(List a)`` parameter. (Type parameters, ``[K, V]``,
    can't say so: they infer it, and the slots are writable.)"""

    __slots__ = ("next", "root", "size", "small")

    def __init__(self, small: Mapping[_K, _V_co] | None, root: Any, size: int, next_: int) -> None:
        self.small = small
        self.root = root
        self.size = size
        self.next = next_

    def __repr__(self) -> str:
        return f"Table({dict(zip(table_keys(self), table_values(self), strict=True))!r})"


def _find(node: Any, key: object) -> _Entry | None:
    """The entry for ``key`` in the trie ``node``, or ``None``."""
    h = hash(key) & _MASK
    shift = 0
    while True:
        if node.__class__ is _Collision:
            return next((e for e in node.entries if e[0] == key), None)
        bitmap = node.bitmap
        bit = 1 << ((h >> shift) & 31)
        if not bitmap & bit:
            return None
        item = node.items[(bitmap & (bit - 1)).bit_count()]
        if item.__class__ is tuple:
            return item if item[0] == key else None
        node = item
        shift += _LEVEL


def _pair(a: _Entry, ha: int, b: _Entry, hb: int, shift: int) -> Any:
    """A node holding the entries ``a`` and ``b`` (hashes ``ha``, ``hb``), from ``shift``."""
    if shift >= _HASH_BITS:
        return _Collision((a, b))
    ia, ib = (ha >> shift) & 31, (hb >> shift) & 31
    if ia == ib:
        return _Node(1 << ia, (_pair(a, ha, b, hb, shift + _LEVEL),))
    return _Node((1 << ia) | (1 << ib), (a, b) if ia < ib else (b, a))


def _put(node: Any, h: int, shift: int, entry: _Entry) -> tuple[Any, bool]:
    """``node`` with ``entry`` in it (a key already there keeps its order), and whether the
    key is new."""
    key = entry[0]
    if node.__class__ is _Collision:
        for i, e in enumerate(node.entries):
            if e[0] == key:
                kept = (key, entry[1], e[2])
                return _Collision(node.entries[:i] + (kept,) + node.entries[i + 1 :]), False
        return _Collision((*node.entries, entry)), True
    bit = 1 << ((h >> shift) & 31)
    idx = (node.bitmap & (bit - 1)).bit_count()
    items = node.items
    if not node.bitmap & bit:
        return _Node(node.bitmap | bit, items[:idx] + (entry,) + items[idx:]), True
    item = items[idx]
    if item.__class__ is tuple:
        if item[0] == key:
            new: Any = (key, entry[1], item[2])
            added = False
        else:
            new = _pair(item, hash(item[0]) & _MASK, entry, h, shift + _LEVEL)
            added = True
    else:
        new, added = _put(item, h, shift + _LEVEL, entry)
    return _Node(node.bitmap, items[:idx] + (new,) + items[idx + 1 :]), added


def _entries(node: Any) -> list[_Entry]:
    """The trie's entries, in no order."""
    out: list[_Entry] = []
    stack = [node]
    while stack:
        n = stack.pop()
        if n.__class__ is _Collision:
            out.extend(n.entries)
            continue
        for item in n.items:
            if item.__class__ is tuple:
                out.append(item)
            else:
                stack.append(item)
    return out


def _in_order(t: Table[Any, Any]) -> list[_Entry]:
    return sorted(_entries(t.root), key=lambda e: e[2])


TABLE_EMPTY: Table[Any, Any] = Table({}, None, 0, 0)


def table_at[K, V](t: Table[K, V], key: K) -> V:
    """The value at ``key``, which must be in ``t``: else a panic, as ``map.at``'s."""
    small = t.small
    if small is not None:
        if key in small:
            return small[key]
    else:
        e = _find(t.root, key)
        if e is not None:
            return e[1]  # type: ignore[no-any-return]
    raise CandyFail(f"table.at: no key {show_any(key)}")


def table_has[K, V](t: Table[K, V], key: K) -> bool:
    """Whether ``key`` is in ``t``."""
    small = t.small
    return key in small if small is not None else _find(t.root, key) is not None


def table_set[K, V](t: Table[K, V], key: K, val: V) -> Table[K, V]:
    """A new table: ``t`` with ``key``'s value ``val``; ``t`` unchanged."""
    small = t.small
    if small is not None:
        if key in small or len(small) < SMALL:
            grown = {**small, key: val}
            return Table(grown, None, len(grown), len(grown))
        root: Any = _Node(0, ())
        for i, (k, v) in enumerate(small.items()):
            root, _ = _put(root, hash(k) & _MASK, 0, (k, v, i))
        t = Table(None, root, len(small), len(small))
    root, added = _put(t.root, hash(key) & _MASK, 0, (key, val, t.next))
    return Table(None, root, t.size + 1, t.next + 1) if added else Table(None, root, t.size, t.next)


def table_update[K, V](t: Table[K, V], key: K, f: Callable[[V], V]) -> Table[K, V]:
    """``t`` with the value at ``key``, which must be in it, replaced by ``f`` of it."""
    return table_set(t, key, f(table_at(t, key)))


def table_keys[K, V](t: Table[K, V]) -> tuple[K, ...]:
    """The keys, in the order they were first set."""
    return tuple(t.small) if t.small is not None else tuple(e[0] for e in _in_order(t))


def table_values[K, V](t: Table[K, V]) -> tuple[V, ...]:
    """The values, in their keys' order."""
    if t.small is not None:
        return tuple(t.small.values())
    return tuple(e[1] for e in _in_order(t))


def table_from[K, V](pairs: Sequence[tuple[K, V]]) -> Table[K, V]:
    """A table of ``pairs`` (key, value); a later pair wins over an earlier one."""
    t: Table[K, V] = TABLE_EMPTY
    for key, val in pairs:
        t = table_set(t, key, val)
    return t


def table_size[K, V](t: Table[K, V]) -> int:
    """The number of keys in ``t``."""
    return t.size


# --- the spellings, as the translator reads them (translator.spellings) ---

SPELLINGS: Table[str, Spelling] = table_from(tuple(_SPELLINGS.items()))
"""``spelling.py``'s ``SPELLINGS``, made a table once, when the translator loads."""
