from __future__ import annotations

from collections.abc import Callable as _cdy_Callable, Mapping as _cdy_Mapping
from typing import Any as _cdy_Any, NamedTuple as _cdy_NamedTuple, cast as _cdy_cast
import math
import cdy_rt.spelling
import cdy_rt.primitives
import cdy_rt.kernel

cdy_rt.primitives.stop_on_panic()

class iface__Number[a](_cdy_NamedTuple):
    add: _cdy_Callable[[a, a], a]
    sub: _cdy_Callable[[a, a], a]
    mul: _cdy_Callable[[a, a], a]
    zero: a
    one: a
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(iface__Number, 'iface__Number', ('a',), ('Fn', 'Fn', 'Fn', "'a", "'a"))

class iface__Integer[a](_cdy_NamedTuple):
    add: _cdy_Callable[[a, a], a]
    sub: _cdy_Callable[[a, a], a]
    mul: _cdy_Callable[[a, a], a]
    quot: _cdy_Callable[[a, a], a]
    mod: _cdy_Callable[[a, a], a]
    zero: a
    one: a
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(iface__Integer, 'iface__Integer', ('a',), ('Fn', 'Fn', 'Fn', 'Fn', 'Fn', "'a", "'a"))

class iface__Floating[a](_cdy_NamedTuple):
    add: _cdy_Callable[[a, a], a]
    sub: _cdy_Callable[[a, a], a]
    mul: _cdy_Callable[[a, a], a]
    div: _cdy_Callable[[a, a], a]
    zero: a
    one: a
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(iface__Floating, 'iface__Floating', ('a',), ('Fn', 'Fn', 'Fn', 'Fn', "'a", "'a"))
inst__Number__Int: iface__Number[int] = iface__Number(cdy_rt.primitives.int_add, cdy_rt.primitives.int_sub, cdy_rt.primitives.int_mul, 0, 1)
inst__Number__Long: iface__Number[int] = iface__Number(cdy_rt.primitives.long_add, cdy_rt.primitives.long_sub, cdy_rt.primitives.long_mul, 0, 1)
inst__Number__Byte: iface__Number[int] = iface__Number(cdy_rt.primitives.byte_add, cdy_rt.primitives.byte_sub, cdy_rt.primitives.byte_mul, 0, 1)
inst__Number__Float: iface__Number[float] = iface__Number(cdy_rt.primitives.float_add, cdy_rt.primitives.float_sub, cdy_rt.primitives.float_mul, 0.0, 1.0)
inst__Number__Double: iface__Number[float] = iface__Number(cdy_rt.primitives.add, cdy_rt.primitives.sub, cdy_rt.primitives.mul, 0.0, 1.0)
inst__Number__Any: iface__Number[_cdy_Any] = iface__Number(cdy_rt.primitives.add, cdy_rt.primitives.sub, cdy_rt.primitives.mul, 0, 1)
inst__Integer__Int: iface__Integer[int] = iface__Integer(cdy_rt.primitives.int_add, cdy_rt.primitives.int_sub, cdy_rt.primitives.int_mul, cdy_rt.primitives.int_quot, cdy_rt.primitives.mod, 0, 1)
inst__Integer__Long: iface__Integer[int] = iface__Integer(cdy_rt.primitives.long_add, cdy_rt.primitives.long_sub, cdy_rt.primitives.long_mul, cdy_rt.primitives.long_quot, cdy_rt.primitives.mod, 0, 1)
inst__Integer__Byte: iface__Integer[int] = iface__Integer(cdy_rt.primitives.byte_add, cdy_rt.primitives.byte_sub, cdy_rt.primitives.byte_mul, cdy_rt.primitives.quot, cdy_rt.primitives.mod, 0, 1)
inst__Integer__Any: iface__Integer[_cdy_Any] = iface__Integer(cdy_rt.primitives.add, cdy_rt.primitives.sub, cdy_rt.primitives.mul, cdy_rt.primitives.quot, cdy_rt.primitives.mod, 0, 1)
inst__Floating__Float: iface__Floating[float] = iface__Floating(cdy_rt.primitives.float_add, cdy_rt.primitives.float_sub, cdy_rt.primitives.float_mul, cdy_rt.primitives.float_div, 0.0, 1.0)
inst__Floating__Double: iface__Floating[float] = iface__Floating(cdy_rt.primitives.add, cdy_rt.primitives.sub, cdy_rt.primitives.mul, cdy_rt.primitives.double_div, 0.0, 1.0)
inst__Floating__Any: iface__Floating[_cdy_Any] = iface__Floating(cdy_rt.primitives.add, cdy_rt.primitives.sub, cdy_rt.primitives.mul, cdy_rt.primitives.double_div, 0, 1)

def prelude__rest[a](xs: tuple[a, ...]) -> tuple[a, ...]:
    return cdy_rt.primitives.list_drop(1, xs)

class prelude__Some[a](_cdy_NamedTuple):
    v: a
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(prelude__Some, 'Some', ('a',), ("'a",))

class prelude__None(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(prelude__None, 'None', ('a',), ())
type prelude__Maybe[a] = prelude__Some[a] | prelude__None

class prelude__Ok[a](_cdy_NamedTuple):
    v: a
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(prelude__Ok, 'Ok', ('a', 'e'), ("'a",))

class prelude__Err[e](_cdy_NamedTuple):
    err: e
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(prelude__Err, 'Err', ('a', 'e'), ("'e",))
type prelude__Result[a, e] = prelude__Ok[a] | prelude__Err[e]

def prelude__find[a](keep: _cdy_Callable[[a], bool], xs: tuple[a, ...]) -> prelude__Maybe[a]:
    i = cdy_rt.primitives.list_find_index(keep, xs)
    if (i < 0):
        return prelude__None()
    else:
        return prelude__Some(cdy_rt.primitives.at(xs, i))

def prelude__index_of[a](x: a, xs: tuple[a, ...]) -> prelude__Maybe[int]:
    i = cdy_rt.primitives.list_find_index((lambda y: (y == x)), xs)
    if (i < 0):
        return prelude__None()
    else:
        return prelude__Some(i)

def prelude__with_default[a](fallback: a, m: prelude__Maybe[a]) -> a:
    _cdy_t0 = m
    if isinstance(_cdy_t0, prelude__Some):
        v: a = _cdy_t0.v
        return v
    elif isinstance(_cdy_t0, prelude__None):
        return fallback

def translator__catch_panic[a](f: _cdy_Callable[[None], a]) -> prelude__Result[a, str]:
    _cdy_t1 = cdy_rt.primitives.run_caught(f)
    done = _cdy_t1[0]
    msg = _cdy_t1[1]
    if (len(done) == 1):
        return prelude__Ok(cdy_rt.primitives.at(done, 0))
    else:
        return prelude__Err(msg)

class form__Pos(_cdy_NamedTuple):
    file: str
    line: int
    col: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__Pos, 'Pos', (), ('String', 'Int', 'Int'))
form__NOWHERE: form__Pos = form__Pos('', 0, 0)

class form__Sym(_cdy_NamedTuple):
    name: str
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__Sym, 'Sym', (), ('String', 'form.Pos'))

class form__Lst(_cdy_NamedTuple):
    items: tuple[form__Form, ...]
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__Lst, 'Lst', (), (('List', 'form.Form'), 'form.Pos'))

class form__Txt(_cdy_NamedTuple):
    val: str
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__Txt, 'Txt', (), ('String', 'form.Pos'))

class form__IntLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__IntLit, 'IntLit', (), ('Int', 'form.Pos'))

class form__LongLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__LongLit, 'LongLit', (), ('Long', 'form.Pos'))

class form__ByteLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__ByteLit, 'ByteLit', (), ('Byte', 'form.Pos'))

class form__FloatLit(_cdy_NamedTuple):
    val: float
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__FloatLit, 'FloatLit', (), ('Float', 'form.Pos'))

class form__DoubleLit(_cdy_NamedTuple):
    val: float
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__DoubleLit, 'DoubleLit', (), ('Double', 'form.Pos'))

class form__CharLit(_cdy_NamedTuple):
    val: str
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__CharLit, 'CharLit', (), ('Char', 'form.Pos'))

class form__BoolLit(_cdy_NamedTuple):
    val: bool
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__BoolLit, 'BoolLit', (), ('Bool', 'form.Pos'))
type form__Form = form__Sym | form__Lst | form__Txt | form__IntLit | form__LongLit | form__ByteLit | form__FloatLit | form__DoubleLit | form__CharLit | form__BoolLit

def form__sym_name(form: form__Form) -> str:
    _cdy_t2: object = form
    if isinstance(_cdy_t2, form__Sym):
        name = _cdy_t2.name
        return name
    else:
        return ''

def form__list_items(form: form__Form) -> tuple[form__Form, ...]:
    _cdy_t3: object = form
    if isinstance(_cdy_t3, form__Lst):
        items = _cdy_t3.items
        return items
    else:
        return ()

def form__form_pos(form: form__Form) -> form__Pos:
    _cdy_t4: object = form
    if isinstance(_cdy_t4, form__Sym):
        pos = _cdy_t4.pos
        return pos
    elif isinstance(_cdy_t4, form__Lst):
        _cdy_pos_6 = _cdy_t4.pos
        return _cdy_pos_6
    elif isinstance(_cdy_t4, form__Txt):
        _cdy_pos_7 = _cdy_t4.pos
        return _cdy_pos_7
    elif isinstance(_cdy_t4, form__IntLit):
        _cdy_pos_8 = _cdy_t4.pos
        return _cdy_pos_8
    elif isinstance(_cdy_t4, form__LongLit):
        _cdy_pos_9 = _cdy_t4.pos
        return _cdy_pos_9
    elif isinstance(_cdy_t4, form__ByteLit):
        _cdy_pos_10 = _cdy_t4.pos
        return _cdy_pos_10
    elif isinstance(_cdy_t4, form__FloatLit):
        _cdy_pos_11 = _cdy_t4.pos
        return _cdy_pos_11
    elif isinstance(_cdy_t4, form__DoubleLit):
        _cdy_pos_12 = _cdy_t4.pos
        return _cdy_pos_12
    elif isinstance(_cdy_t4, form__CharLit):
        _cdy_pos_13 = _cdy_t4.pos
        return _cdy_pos_13
    else:
        assert isinstance(_cdy_t4, form__BoolLit)
        _cdy_pos_14 = _cdy_t4.pos
        return _cdy_pos_14

def form__pos_text(pos: form__Pos) -> str:
    line = pos.line
    col = pos.col
    file = pos.file
    if (line == 0):
        return ''
    elif (file == ''):
        return ('line ' + str(line) + ', column ' + str(col) + ': ')
    else:
        return (file + ':' + str(line) + ':' + str(col) + ': ')

def form__gensym(prefix: str) -> form__Form:
    return form__Sym(cdy_rt.primitives.fresh_name(prefix), form__NOWHERE)

class form__Macro(_cdy_NamedTuple):
    name: str
    arity: int
    run: _cdy_Callable[[tuple[form__Form, ...]], form__Form]
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(form__Macro, 'Macro', (), ('String', 'Int', 'Fn', 'form.Pos'))

class node__Sym(_cdy_NamedTuple):
    name: str
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__Sym, 'Sym', (), ('String', 'form.Pos', ('seq.Seq', 'String')))

class node__Group(_cdy_NamedTuple):
    items: tuple[node__Node, ...]
    pos: form__Pos
    notes: tuple[str, ...]
    end_notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__Group, 'Group', (), (('seq.Seq', 'node.Node'), 'form.Pos', ('seq.Seq', 'String'), ('seq.Seq', 'String')))

class node__Txt(_cdy_NamedTuple):
    val: str
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__Txt, 'Txt', (), ('String', 'form.Pos', ('seq.Seq', 'String')))

class node__IntLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__IntLit, 'IntLit', (), ('Int', 'form.Pos', ('seq.Seq', 'String')))

class node__LongLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__LongLit, 'LongLit', (), ('Long', 'form.Pos', ('seq.Seq', 'String')))

class node__ByteLit(_cdy_NamedTuple):
    val: int
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__ByteLit, 'ByteLit', (), ('Byte', 'form.Pos', ('seq.Seq', 'String')))

class node__FloatLit(_cdy_NamedTuple):
    val: float
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__FloatLit, 'FloatLit', (), ('Float', 'form.Pos', ('seq.Seq', 'String')))

class node__DoubleLit(_cdy_NamedTuple):
    val: float
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__DoubleLit, 'DoubleLit', (), ('Double', 'form.Pos', ('seq.Seq', 'String')))

class node__CharLit(_cdy_NamedTuple):
    val: str
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__CharLit, 'CharLit', (), ('Char', 'form.Pos', ('seq.Seq', 'String')))

class node__BoolLit(_cdy_NamedTuple):
    val: bool
    pos: form__Pos
    notes: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(node__BoolLit, 'BoolLit', (), ('Bool', 'form.Pos', ('seq.Seq', 'String')))
type node__Node = node__Sym | node__Group | node__Txt | node__IntLit | node__LongLit | node__ByteLit | node__FloatLit | node__DoubleLit | node__CharLit | node__BoolLit

def node__name(n: node__Node) -> str:
    _cdy_t5: object = n
    if isinstance(_cdy_t5, node__Sym):
        s = _cdy_t5.name
        return s
    else:
        return ''

def node__items(n: node__Node) -> tuple[node__Node, ...]:
    _cdy_t6: object = n
    if isinstance(_cdy_t6, node__Group):
        xs = _cdy_t6.items
        return xs
    else:
        return ()

def node__pos(n: node__Node) -> form__Pos:
    return n.pos

def node__notes(n: node__Node) -> tuple[str, ...]:
    return n.notes

def node__with_notes(n: node__Node, ns: tuple[str, ...]) -> node__Node:
    _cdy_t7: object = n
    if isinstance(_cdy_t7, node__Sym):
        s = _cdy_t7.name
        p = _cdy_t7.pos
        return node__Sym(s, p, ns)
    elif isinstance(_cdy_t7, node__Group):
        xs = _cdy_t7.items
        _cdy_p_11 = _cdy_t7.pos
        end = _cdy_t7.end_notes
        return node__Group(xs, _cdy_p_11, ns, end)
    elif isinstance(_cdy_t7, node__Txt):
        v = _cdy_t7.val
        _cdy_p_14 = _cdy_t7.pos
        return node__Txt(v, _cdy_p_14, ns)
    elif isinstance(_cdy_t7, node__IntLit):
        _cdy_v_15 = _cdy_t7.val
        _cdy_p_16 = _cdy_t7.pos
        return node__IntLit(_cdy_v_15, _cdy_p_16, ns)
    elif isinstance(_cdy_t7, node__LongLit):
        _cdy_v_17 = _cdy_t7.val
        _cdy_p_18 = _cdy_t7.pos
        return node__LongLit(_cdy_v_17, _cdy_p_18, ns)
    elif isinstance(_cdy_t7, node__ByteLit):
        _cdy_v_19 = _cdy_t7.val
        _cdy_p_20 = _cdy_t7.pos
        return node__ByteLit(_cdy_v_19, _cdy_p_20, ns)
    elif isinstance(_cdy_t7, node__FloatLit):
        _cdy_v_21 = _cdy_t7.val
        _cdy_p_22 = _cdy_t7.pos
        return node__FloatLit(_cdy_v_21, _cdy_p_22, ns)
    elif isinstance(_cdy_t7, node__DoubleLit):
        _cdy_v_23 = _cdy_t7.val
        _cdy_p_24 = _cdy_t7.pos
        return node__DoubleLit(_cdy_v_23, _cdy_p_24, ns)
    elif isinstance(_cdy_t7, node__CharLit):
        _cdy_v_25 = _cdy_t7.val
        _cdy_p_26 = _cdy_t7.pos
        return node__CharLit(_cdy_v_25, _cdy_p_26, ns)
    else:
        assert isinstance(_cdy_t7, node__BoolLit)
        _cdy_v_27 = _cdy_t7.val
        _cdy_p_28 = _cdy_t7.pos
        return node__BoolLit(_cdy_v_27, _cdy_p_28, ns)

def node__to_form(n: node__Node) -> form__Form:
    _cdy_t8: object = n
    if isinstance(_cdy_t8, node__Sym):
        s = _cdy_t8.name
        p = _cdy_t8.pos
        return form__Sym(s, p)
    elif isinstance(_cdy_t8, node__Group):
        xs = _cdy_t8.items
        _cdy_p_33 = _cdy_t8.pos
        return form__Lst(tuple(cdy_rt.primitives.list_map(node__to_form, xs)), _cdy_p_33)
    elif isinstance(_cdy_t8, node__Txt):
        v = _cdy_t8.val
        _cdy_p_35 = _cdy_t8.pos
        return form__Txt(v, _cdy_p_35)
    elif isinstance(_cdy_t8, node__IntLit):
        _cdy_v_36 = _cdy_t8.val
        _cdy_p_37 = _cdy_t8.pos
        return form__IntLit(_cdy_v_36, _cdy_p_37)
    elif isinstance(_cdy_t8, node__LongLit):
        _cdy_v_38 = _cdy_t8.val
        _cdy_p_39 = _cdy_t8.pos
        return form__LongLit(_cdy_v_38, _cdy_p_39)
    elif isinstance(_cdy_t8, node__ByteLit):
        _cdy_v_40 = _cdy_t8.val
        _cdy_p_41 = _cdy_t8.pos
        return form__ByteLit(_cdy_v_40, _cdy_p_41)
    elif isinstance(_cdy_t8, node__FloatLit):
        _cdy_v_42 = _cdy_t8.val
        _cdy_p_43 = _cdy_t8.pos
        return form__FloatLit(_cdy_v_42, _cdy_p_43)
    elif isinstance(_cdy_t8, node__DoubleLit):
        _cdy_v_44 = _cdy_t8.val
        _cdy_p_45 = _cdy_t8.pos
        return form__DoubleLit(_cdy_v_44, _cdy_p_45)
    elif isinstance(_cdy_t8, node__CharLit):
        _cdy_v_46 = _cdy_t8.val
        _cdy_p_47 = _cdy_t8.pos
        return form__CharLit(_cdy_v_46, _cdy_p_47)
    else:
        assert isinstance(_cdy_t8, node__BoolLit)
        _cdy_v_48 = _cdy_t8.val
        _cdy_p_49 = _cdy_t8.pos
        return form__BoolLit(_cdy_v_48, _cdy_p_49)

def node__from_form(f: form__Form) -> node__Node:
    _cdy_t9: object = f
    if isinstance(_cdy_t9, form__Sym):
        s = _cdy_t9.name
        p = _cdy_t9.pos
        return node__Sym(s, p, ())
    elif isinstance(_cdy_t9, form__Lst):
        xs = _cdy_t9.items
        _cdy_p_54 = _cdy_t9.pos
        return node__Group(tuple(cdy_rt.primitives.list_map(node__from_form, xs)), _cdy_p_54, (), ())
    elif isinstance(_cdy_t9, form__Txt):
        v = _cdy_t9.val
        _cdy_p_56 = _cdy_t9.pos
        return node__Txt(v, _cdy_p_56, ())
    elif isinstance(_cdy_t9, form__IntLit):
        _cdy_v_57 = _cdy_t9.val
        _cdy_p_58 = _cdy_t9.pos
        return node__IntLit(_cdy_v_57, _cdy_p_58, ())
    elif isinstance(_cdy_t9, form__LongLit):
        _cdy_v_59 = _cdy_t9.val
        _cdy_p_60 = _cdy_t9.pos
        return node__LongLit(_cdy_v_59, _cdy_p_60, ())
    elif isinstance(_cdy_t9, form__ByteLit):
        _cdy_v_61 = _cdy_t9.val
        _cdy_p_62 = _cdy_t9.pos
        return node__ByteLit(_cdy_v_61, _cdy_p_62, ())
    elif isinstance(_cdy_t9, form__FloatLit):
        _cdy_v_63 = _cdy_t9.val
        _cdy_p_64 = _cdy_t9.pos
        return node__FloatLit(_cdy_v_63, _cdy_p_64, ())
    elif isinstance(_cdy_t9, form__DoubleLit):
        _cdy_v_65 = _cdy_t9.val
        _cdy_p_66 = _cdy_t9.pos
        return node__DoubleLit(_cdy_v_65, _cdy_p_66, ())
    elif isinstance(_cdy_t9, form__CharLit):
        _cdy_v_67 = _cdy_t9.val
        _cdy_p_68 = _cdy_t9.pos
        return node__CharLit(_cdy_v_67, _cdy_p_68, ())
    else:
        assert isinstance(_cdy_t9, form__BoolLit)
        _cdy_v_69 = _cdy_t9.val
        _cdy_p_70 = _cdy_t9.pos
        return node__BoolLit(_cdy_v_69, _cdy_p_70, ())

def string__trim(s: str) -> str:
    start = string__skip_space(s, 0, 1, len(s))
    end = string__skip_space(s, cdy_rt.primitives.int_sub(len(s), 1), -1, -1)
    if (start > end):
        return ''
    else:
        return cdy_rt.primitives.substring(s, start, cdy_rt.primitives.int_add(end, 1))

def string__skip_space(s: str, i: int, step: int, stop: int) -> int:
    while True:
        if ((i != stop) and string__space_at(s, i)):
            i = cdy_rt.primitives.int_add(i, step)
            continue
        else:
            return i

def string__space_at(s: str, i: int) -> bool:
    return cdy_rt.primitives.isspace(cdy_rt.primitives.substring(s, i, cdy_rt.primitives.int_add(i, 1)))

def string__lines(s: str) -> tuple[str, ...]:
    if (s == ''):
        return ()
    elif cdy_rt.primitives.ends_with(s, '\n'):
        return cdy_rt.primitives.split(cdy_rt.primitives.substring(s, 0, cdy_rt.primitives.int_sub(len(s), 1)), '\n')
    else:
        return cdy_rt.primitives.split(s, '\n')

def read__read_nodes(file: str, text: str) -> tuple[node__Node, ...]:
    return read__read_all(read__Source(file, read__line_starts(text, 0, (0,)), form__Pos(file, 1, 1)), text, 0, ())

def read__read_text_nodes(text: str) -> tuple[node__Node, ...]:
    return read__read_all(read__Source('', (), form__NOWHERE), text, 0, ())

def read__read_hole(text: str, where: form__Pos) -> tuple[node__Node, ...]:
    if (where.line == 0):
        return read__read_text_nodes(text)
    else:
        return read__read_all(read__Source(where.file, read__line_starts(text, 0, (0,)), where), text, 0, ())

class read__Source(_cdy_NamedTuple):
    file: str
    starts: tuple[int, ...]
    base: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(read__Source, 'Source', (), ('String', ('List', 'Int'), 'form.Pos'))

def read__line_starts(text: str, pos: int, acc: tuple[int, ...]) -> tuple[int, ...]:
    while True:
        if (pos >= len(text)):
            return acc
        elif (read__char_text(text, pos) == '\n'):
            pos, acc = (cdy_rt.primitives.int_add(pos, 1), (acc + (cdy_rt.primitives.int_add(pos, 1),)))
            continue
        else:
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue

def read__pos_at(src: read__Source, pos: int) -> form__Pos:
    starts = src.starts
    if (len(starts) == 0):
        return form__NOWHERE
    else:
        i = read__line_of(starts, pos, 0, len(starts))
        return form__Pos(src.file, cdy_rt.primitives.int_add(i, src.base.line), cdy_rt.primitives.int_add(cdy_rt.primitives.int_sub(pos, cdy_rt.primitives.at(starts, i)), (src.base.col if (i == 0) else 1)))

def read__line_of(starts: tuple[int, ...], pos: int, lo: int, hi: int) -> int:
    while True:
        if (cdy_rt.primitives.int_sub(hi, lo) <= 1):
            return lo
        else:
            mid = cdy_rt.primitives.int_quot(cdy_rt.primitives.int_add(lo, hi), 2)
            if (cdy_rt.primitives.at(starts, mid) <= pos):
                lo = mid
                continue
            else:
                hi = mid
                continue

def read__read_all(src: read__Source, text: str, pos: int, acc: tuple[node__Node, ...]) -> tuple[node__Node, ...]:
    while True:
        _cdy_t10 = read__skip_notes(text, pos, ())
        start = _cdy_t10[0]
        ns = _cdy_t10[1]
        if (start >= len(text)):
            return acc
        else:
            _cdy_t11 = read__read_form(src, text, start)
            n = _cdy_t11[0]
            next_ = _cdy_t11[1]
            pos, acc = (next_, (acc + tuple((node__with_notes(n, tuple(ns)),))))
            continue

def read__skip_notes(text: str, pos: int, acc: tuple[str, ...]) -> tuple[int, tuple[str, ...]]:
    while True:
        if (pos >= len(text)):
            return (pos, acc)
        elif cdy_rt.primitives.isspace(read__char_text(text, pos)):
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue
        elif (cdy_rt.primitives.char_at(text, pos) == ';'):
            end = read__line_end(text, pos)
            pos, acc = (end, (acc + (read__note_text(cdy_rt.primitives.substring(text, pos, end)),)))
            continue
        else:
            return (pos, acc)

def read__note_text(line: str) -> str:
    while True:
        if ((len(line) > 0) and (cdy_rt.primitives.char_at(line, 0) == ';')):
            line = cdy_rt.primitives.substring(line, 1, len(line))
            continue
        elif ((len(line) > 0) and (read__char_text(line, 0) == ' ')):
            return cdy_rt.primitives.substring(line, 1, len(line))
        else:
            return line

def read__line_end(text: str, pos: int) -> int:
    while True:
        if ((pos >= len(text)) or (read__char_text(text, pos) == '\n')):
            return pos
        else:
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue

def read__ends_at(text: str, pos: int) -> bool:
    return ((pos >= len(text)) or cdy_rt.primitives.isspace(read__char_text(text, pos)) or cdy_rt.primitives.str_contains(read__char_text(text, pos), '();'))

def read__word_end(text: str, pos: int) -> int:
    while True:
        if read__ends_at(text, pos):
            return pos
        else:
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue

def read__char_text(s: str, i: int) -> str:
    return cdy_rt.primitives.char_at(s, i)

def read__read_form(src: read__Source, text: str, pos: int) -> tuple[node__Node, int]:
    ch = cdy_rt.primitives.char_at(text, pos)
    if (ch == '('):
        return read__read_list(src, text, cdy_rt.primitives.int_add(pos, 1), (), pos)
    elif (ch == ')'):
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, 'unexpected )'))
    elif (ch == '"'):
        return read__read_str(src, text, cdy_rt.primitives.int_add(pos, 1), '', pos)
    elif (ch == '\\'):
        return read__read_char(src, text, pos)
    else:
        return read__read_atom(src, text, pos, read__word_end(text, pos))

def read__read_list(src: read__Source, text: str, pos: int, acc: tuple[node__Node, ...], start: int) -> tuple[node__Node, int]:
    while True:
        _cdy_t12 = read__skip_notes(text, pos, ())
        at = _cdy_t12[0]
        ns = _cdy_t12[1]
        if (at >= len(text)):
            return cdy_rt.primitives.fail(read__parse_error(src, text, start, '( is never closed'))
        elif (cdy_rt.primitives.char_at(text, at) == ')'):
            return (node__Group(acc, read__pos_at(src, start), (), tuple(ns)), cdy_rt.primitives.int_add(at, 1))
        else:
            _cdy_t13 = read__read_form(src, text, at)
            n = _cdy_t13[0]
            next_ = _cdy_t13[1]
            pos, acc = (next_, (acc + tuple((node__with_notes(n, tuple(ns)),))))
            continue

def read__read_char(src: read__Source, text: str, pos: int) -> tuple[node__Node, int]:
    if ((cdy_rt.primitives.int_add(pos, 1) < len(text)) and (not cdy_rt.primitives.isspace(read__char_text(text, cdy_rt.primitives.int_add(pos, 1)))) and read__ends_at(text, cdy_rt.primitives.int_add(pos, 2))):
        return (node__CharLit(cdy_rt.primitives.char_at(text, cdy_rt.primitives.int_add(pos, 1)), read__pos_at(src, pos), ()), cdy_rt.primitives.int_add(pos, 2))
    else:
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, 'a char is \\ and one character, then a delimiter'))

def read__read_atom(src: read__Source, text: str, pos: int, end: int) -> tuple[node__Node, int]:
    word = cdy_rt.primitives.substring(text, pos, end)
    kind = read__number_kind(word)
    if (kind != ''):
        return (read__number_form(src, text, pos, word, kind), end)
    elif (word == 'true'):
        return (node__BoolLit(True, read__pos_at(src, pos), ()), end)
    elif (word == 'false'):
        return (node__BoolLit(False, read__pos_at(src, pos), ()), end)
    elif read__symbol_start(read__char_text(text, pos)):
        stop = read__symbol_end(text, cdy_rt.primitives.int_add(pos, 1))
        name = cdy_rt.primitives.substring(text, pos, stop)
        if cdy_rt.primitives.str_contains('__', name):
            return cdy_rt.primitives.fail(read__parse_error(src, text, pos, "a name can't contain __ (only gensym makes such names)"))
        else:
            return (node__Sym(name, read__pos_at(src, pos), ()), stop)
    else:
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, ('unexpected ' + cdy_rt.primitives.char_at(text, pos))))

def read__symbol_start(ch: str) -> bool:
    return (not (cdy_rt.primitives.str_contains(ch, '\'#"\\') or cdy_rt.primitives.is_decimal(ch)))

def read__symbol_end(text: str, pos: int) -> int:
    while True:
        if ((pos >= len(text)) or cdy_rt.primitives.isspace(read__char_text(text, pos)) or cdy_rt.primitives.str_contains(read__char_text(text, pos), '()\'";\\')):
            return pos
        else:
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue

def read__digits_end(word: str, pos: int) -> int:
    while True:
        if ((pos < len(word)) and cdy_rt.primitives.is_decimal(read__char_text(word, pos))):
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue
        else:
            return pos

def read__number_kind(word: str) -> str:
    start = (1 if (cdy_rt.primitives.char_at(word, 0) == '-') else 0)
    i = read__digits_end(word, start)
    rest = cdy_rt.primitives.substring(word, i, len(word))
    if (i == start):
        return ''
    elif (rest == ''):
        return 'int'
    elif (rest == 'l'):
        return 'long'
    elif (rest == 'b'):
        return 'byte'
    elif (cdy_rt.primitives.char_at(rest, 0) == '.'):
        j = read__digits_end(word, cdy_rt.primitives.int_add(i, 1))
        tail = cdy_rt.primitives.substring(word, read__exponent_end(word, j), len(word))
        if ((j == cdy_rt.primitives.int_add(i, 1)) or (read__exponent_end(word, j) == 0)):
            return ''
        elif (tail == ''):
            return 'double'
        elif (tail == 'f'):
            return 'float'
        else:
            return ''
    else:
        return ''

def read__exponent_end(word: str, pos: int) -> int:
    if ((pos < len(word)) and (cdy_rt.primitives.char_at(word, pos) == 'e')):
        start = (cdy_rt.primitives.int_add(pos, 2) if ((cdy_rt.primitives.int_add(pos, 1) < len(word)) and (cdy_rt.primitives.char_at(word, cdy_rt.primitives.int_add(pos, 1)) == '-')) else cdy_rt.primitives.int_add(pos, 1))
        end = read__digits_end(word, start)
        if (end == start):
            return 0
        else:
            return end
    else:
        return pos

def read__number_form(src: read__Source, text: str, pos: int, word: str, kind: str) -> node__Node:
    body = (word if ((kind == 'int') or (kind == 'double')) else cdy_rt.primitives.substring(word, 0, cdy_rt.primitives.int_sub(len(word), 1)))
    where = read__pos_at(src, pos)
    range_ = read__number_range(kind, body)
    if (range_ != ''):
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, (word + ' is out of range: ' + range_)))
    elif (kind == 'int'):
        return node__IntLit(cdy_rt.primitives.to_int(body), where, ())
    elif (kind == 'long'):
        return node__LongLit(cdy_rt.primitives.to_long(body), where, ())
    elif (kind == 'byte'):
        return node__ByteLit(cdy_rt.primitives.num_to_byte(cdy_rt.primitives.to_int(body)), where, ())
    elif (kind == 'double'):
        return node__DoubleLit(cdy_rt.primitives.to_float(body), where, ())
    else:
        return node__FloatLit(cdy_rt.primitives.num_to_float(cdy_rt.primitives.to_float(body)), where, ())

def read__number_range(kind: str, body: str) -> str:
    if (kind == 'int'):
        if read__fits(body, '2147483648', '2147483647'):
            return ''
        else:
            return 'an Int is -2147483648 to 2147483647'
    elif (kind == 'long'):
        if read__fits(body, '9223372036854775808', '9223372036854775807'):
            return ''
        else:
            return 'a Long is -9223372036854775808 to 9223372036854775807'
    elif (kind == 'byte'):
        if read__fits(body, '0', '255'):
            return ''
        else:
            return 'a Byte is 0 to 255'
    elif (kind == 'float'):
        if (-3.4028234663852886e38 <= cdy_rt.primitives.to_float(body) <= 3.4028234663852886e38):
            return ''
        else:
            return 'a Float is -3.4028234663852886e38 to 3.4028234663852886e38'
    elif (-1.7976931348623157e308 <= cdy_rt.primitives.to_float(body) <= 1.7976931348623157e308):
        return ''
    else:
        return 'a Double is -1.7976931348623157e308 to 1.7976931348623157e308'

def read__fits(digits: str, least: str, most: str) -> bool:
    if (cdy_rt.primitives.char_at(digits, 0) == '-'):
        return read__not_above(read__no_zeros(cdy_rt.primitives.substring(digits, 1, len(digits))), least)
    else:
        return read__not_above(read__no_zeros(digits), most)

def read__not_above(a: str, b: str) -> bool:
    return ((len(a) < len(b)) or ((len(a) == len(b)) and (a <= b)))

def read__no_zeros(s: str) -> str:
    while True:
        if ((len(s) > 1) and (cdy_rt.primitives.char_at(s, 0) == '0')):
            s = cdy_rt.primitives.substring(s, 1, len(s))
            continue
        else:
            return s

def read__read_str(src: read__Source, text: str, pos: int, acc: str, start: int) -> tuple[node__Node, int]:
    while True:
        if (pos >= len(text)):
            return cdy_rt.primitives.fail(read__parse_error(src, text, start, 'string is never closed'))
        elif (cdy_rt.primitives.char_at(text, pos) == '"'):
            return (node__Txt(acc, read__pos_at(src, start), ()), cdy_rt.primitives.int_add(pos, 1))
        elif (cdy_rt.primitives.char_at(text, pos) == '\\'):
            _cdy_t14 = read__escape(src, text, pos)
            ch = _cdy_t14[0]
            next_ = _cdy_t14[1]
            pos, acc = (next_, (acc + ch))
            continue
        else:
            pos, acc = (cdy_rt.primitives.int_add(pos, 1), (acc + read__char_text(text, pos)))
            continue

def read__escape(src: read__Source, text: str, pos: int) -> tuple[str, int]:
    c = (read__char_text(text, cdy_rt.primitives.int_add(pos, 1)) if (cdy_rt.primitives.int_add(pos, 1) < len(text)) else '')
    if cdy_rt.primitives.list_contains(c, ('\\', '/', '"')):
        return (c, cdy_rt.primitives.int_add(pos, 2))
    elif (c == 'b'):
        return ('\x08', cdy_rt.primitives.int_add(pos, 2))
    elif (c == 'f'):
        return ('\x0c', cdy_rt.primitives.int_add(pos, 2))
    elif (c == 'n'):
        return ('\n', cdy_rt.primitives.int_add(pos, 2))
    elif (c == 'r'):
        return ('\r', cdy_rt.primitives.int_add(pos, 2))
    elif (c == 't'):
        return ('\t', cdy_rt.primitives.int_add(pos, 2))
    elif ((c == 'u') and (cdy_rt.primitives.int_add(pos, 6) <= len(text)) and read__all_hex(text, cdy_rt.primitives.int_add(pos, 2), cdy_rt.primitives.int_add(pos, 6))):
        return (cdy_rt.primitives.hex_char(cdy_rt.primitives.substring(text, cdy_rt.primitives.int_add(pos, 2), cdy_rt.primitives.int_add(pos, 6))), cdy_rt.primitives.int_add(pos, 6))
    else:
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, 'bad escape sequence'))

def read__all_hex(text: str, pos: int, end: int) -> bool:
    while True:
        if (pos >= end):
            return True
        elif cdy_rt.primitives.str_contains(read__char_text(text, pos), '0123456789abcdefABCDEF'):
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue
        else:
            return False

def read__parse_error(src: read__Source, text: str, pos: int, msg: str) -> str:
    _cdy_t15 = read__row_col(text, 0, pos, 1, 1)
    row = _cdy_t15[0]
    col = _cdy_t15[1]
    return (form__pos_text(form__Pos(src.file, row, col)) + 'parse error: ' + msg)

def read__row_col(text: str, i: int, pos: int, row: int, col: int) -> tuple[int, int]:
    while True:
        if (i >= pos):
            return (row, col)
        elif (read__char_text(text, i) == '\n'):
            i, row, col = (cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_add(row, 1), 1)
            continue
        else:
            i, col = (cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_add(col, 1))
            continue

def map__update[k, v](m: _cdy_Mapping[k, v], key: k, f: _cdy_Callable[[v], v]) -> _cdy_Mapping[k, v]:
    return cdy_rt.primitives.map_set(m, key, f(cdy_rt.primitives.map_get(m, key)))

def map__values[k, v](m: _cdy_Mapping[k, v]) -> tuple[v, ...]:
    return cdy_rt.primitives.list_map((lambda key: cdy_rt.primitives.map_get(m, key)), cdy_rt.primitives.map_keys(m))

def map__at_or[k, v](m: _cdy_Mapping[k, v], key: k, fallback: v) -> v:
    if cdy_rt.primitives.map_has(m, key):
        return cdy_rt.primitives.map_get(m, key)
    else:
        return fallback

class syntax__SynName(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynName, 'SynName', (), ())

class syntax__SynModName(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynModName, 'SynModName', (), ())

class syntax__SynType(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynType, 'SynType', (), ())

class syntax__SynPattern(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynPattern, 'SynPattern', (), ())

class syntax__SynExpr(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynExpr, 'SynExpr', (), ())

class syntax__SynForm(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynForm, 'SynForm', (), ())

class syntax__SynList(_cdy_NamedTuple):
    item: syntax__Syntax
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynList, 'SynList', (), ('syntax.Syntax',))

class syntax__SynTup(_cdy_NamedTuple):
    items: tuple[syntax__Syntax, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynTup, 'SynTup', (), (('List', 'syntax.Syntax'),))

class syntax__SynOpt(_cdy_NamedTuple):
    item: syntax__Syntax
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynOpt, 'SynOpt', (), ('syntax.Syntax',))

class syntax__SynRest(_cdy_NamedTuple):
    item: syntax__Syntax
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(syntax__SynRest, 'SynRest', (), ('syntax.Syntax',))
type syntax__Syntax = syntax__SynName | syntax__SynModName | syntax__SynType | syntax__SynPattern | syntax__SynExpr | syntax__SynForm | syntax__SynList | syntax__SynTup | syntax__SynOpt | syntax__SynRest

def syntax__read_shape(form: node__Node, where: str) -> tuple[syntax__Syntax, ...]:
    _cdy_t16: object = form
    if isinstance(_cdy_t16, node__Group):
        items = _cdy_t16.items
        shape = tuple(cdy_rt.primitives.list_map((lambda item: syntax__read_syntax(item, where)), items))
        last = cdy_rt.primitives.int_sub(len(shape), 1)
        if cdy_rt.primitives.list_any((lambda i: (syntax__is_opt(cdy_rt.primitives.at(shape, i)) and (i < last))), cdy_rt.primitives.list_range(0, len(shape))):
            return cdy_rt.primitives.fail((where + 'special.cdy: (Opt c) and (Rest c) may only be last'))
        else:
            return shape
    else:
        return cdy_rt.primitives.fail((where + 'special.cdy: a shape is a list of syntax categories, (ModName (Opt (List Name)))'))

def syntax__is_opt(c: syntax__Syntax) -> bool:
    _cdy_t17: object = c
    if isinstance(_cdy_t17, syntax__SynOpt):
        return True
    elif isinstance(_cdy_t17, syntax__SynRest):
        return True
    else:
        return False

def syntax__read_syntax(form: node__Node, where: str) -> syntax__Syntax:
    items = node__items(form)
    head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    if (node__name(form) == 'Name'):
        return syntax__SynName()
    elif (node__name(form) == 'ModName'):
        return syntax__SynModName()
    elif (node__name(form) == 'Type'):
        return syntax__SynType()
    elif (node__name(form) == 'Pattern'):
        return syntax__SynPattern()
    elif (node__name(form) == 'Expr'):
        return syntax__SynExpr()
    elif (node__name(form) == 'Form'):
        return syntax__SynForm()
    elif ((head == 'List') and (len(items) == 2)):
        return syntax__SynList(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    elif ((head == 'Tup') and (len(items) > 1)):
        return syntax__SynTup(tuple(cdy_rt.primitives.list_map((lambda i: syntax__read_syntax(i, where)), cdy_rt.primitives.list_drop(1, items))))
    elif ((head == 'Opt') and (len(items) == 2)):
        return syntax__SynOpt(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    elif ((head == 'Rest') and (len(items) == 2)):
        return syntax__SynRest(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    else:
        return cdy_rt.primitives.fail((where + 'special.cdy: a syntax category is Name, ModName, Type, Pattern, Expr, Form, (List c), (Tup c ...), (Opt c) or (Rest c)'))

def syntax__fits_shape(shape: tuple[syntax__Syntax, ...], args: tuple[node__Node, ...]) -> bool:
    if (len(shape) == 0):
        return (len(args) == 0)
    else:
        _cdy_t18: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t18, syntax__SynOpt):
            item = _cdy_t18.item
            return ((len(args) == 0) or syntax__fits_shape(((item,) + prelude__rest(shape)), args))
        elif isinstance(_cdy_t18, syntax__SynRest):
            _cdy_item_16 = _cdy_t18.item
            return cdy_rt.primitives.list_all((lambda f: syntax__fits_syntax(_cdy_item_16, f)), args)
        else:
            return ((len(args) > 0) and syntax__fits_syntax(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0)) and syntax__fits_shape(prelude__rest(shape), cdy_rt.primitives.list_drop(1, args)))

def syntax__fits_syntax(c: syntax__Syntax, form: node__Node) -> bool:
    _cdy_t19: object = c
    if isinstance(_cdy_t19, syntax__SynName):
        return (node__name(form) != '')
    elif isinstance(_cdy_t19, syntax__SynModName):
        return (node__name(form) != '')
    elif isinstance(_cdy_t19, syntax__SynList):
        item = _cdy_t19.item
        _cdy_t20: object = form
        if isinstance(_cdy_t20, node__Group):
            items = _cdy_t20.items
            return cdy_rt.primitives.list_all((lambda f: syntax__fits_syntax(item, f)), items)
        else:
            return False
    elif isinstance(_cdy_t19, syntax__SynTup):
        _cdy_items_23 = _cdy_t19.items
        _cdy_t21: object = form
        if isinstance(_cdy_t21, node__Group):
            parts = _cdy_t21.items
            return syntax__fits_shape(_cdy_items_23, parts)
        else:
            return False
    elif isinstance(_cdy_t19, syntax__SynOpt):
        _cdy_item_25 = _cdy_t19.item
        return syntax__fits_syntax(_cdy_item_25, form)
    elif isinstance(_cdy_t19, syntax__SynRest):
        _cdy_item_26 = _cdy_t19.item
        return syntax__fits_syntax(_cdy_item_26, form)
    else:
        return True

def syntax__shape_text(name: str, shape: tuple[syntax__Syntax, ...]) -> str:
    return ('(' + cdy_rt.primitives.join(((name,) + cdy_rt.primitives.list_map(syntax__syntax_text, shape)), ' ') + ')')

def syntax__syntax_text(c: syntax__Syntax) -> str:
    _cdy_t22: object = c
    if isinstance(_cdy_t22, syntax__SynName):
        return 'Name'
    elif isinstance(_cdy_t22, syntax__SynModName):
        return 'ModName'
    elif isinstance(_cdy_t22, syntax__SynType):
        return 'Type'
    elif isinstance(_cdy_t22, syntax__SynPattern):
        return 'Pattern'
    elif isinstance(_cdy_t22, syntax__SynExpr):
        return 'Expr'
    elif isinstance(_cdy_t22, syntax__SynForm):
        return 'Form'
    elif isinstance(_cdy_t22, syntax__SynList):
        item = _cdy_t22.item
        return ('(' + syntax__syntax_text(item) + '*)')
    elif isinstance(_cdy_t22, syntax__SynTup):
        items = _cdy_t22.items
        return ('(' + cdy_rt.primitives.join(cdy_rt.primitives.list_map(syntax__syntax_text, items), ' ') + ')')
    elif isinstance(_cdy_t22, syntax__SynOpt):
        _cdy_item_32 = _cdy_t22.item
        return ('[' + syntax__syntax_text(_cdy_item_32) + ']')
    else:
        assert isinstance(_cdy_t22, syntax__SynRest)
        _cdy_item_33 = _cdy_t22.item
        return (syntax__syntax_text(_cdy_item_33) + '*')

def syntax__declared_shapes(decls: tuple[node__Node, ...]) -> cdy_rt.kernel.Table[str, tuple[syntax__Syntax, ...]]:
    def _cdy_t23(acc: cdy_rt.kernel.Table[str, tuple[syntax__Syntax, ...]], form: node__Node) -> cdy_rt.kernel.Table[str, tuple[syntax__Syntax, ...]]:
        items = node__items(form)
        if ((len(items) == 3) and (node__name(cdy_rt.primitives.at(items, 0)) == 'special')):
            return cdy_rt.kernel.table_set(acc, node__name(cdy_rt.primitives.at(items, 1)), syntax__read_shape(cdy_rt.primitives.at(items, 2), form__pos_text(node__pos(form))))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t23, cdy_rt.kernel.TABLE_EMPTY, decls)

class include__Module(_cdy_NamedTuple):
    path: str
    key: str
    stem: str
    forms: tuple[node__Node, ...]
    imports: tuple[include__Imp, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(include__Module, 'Module', (), ('String', 'String', 'String', ('seq.Seq', 'node.Node'), ('List', 'include.Imp')))

class include__Imp(_cdy_NamedTuple):
    key: str
    pos: form__Pos
    only: prelude__Maybe[tuple[node__Node, ...]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(include__Imp, 'Imp', (), ('String', 'form.Pos', ('prelude.Maybe', ('seq.Seq', 'node.Node'))))

def include__prelude_module(key: str) -> tuple[tuple[str, include__Imp], ...]:
    _cdy_path_1 = include__library_path('prelude.cdy')
    prelude = cdy_rt.primitives.path_resolve(_cdy_path_1)
    if ((prelude == key) or include__is_declaration(key)):
        return ()
    else:
        return ((_cdy_path_1, include__Imp(prelude, form__NOWHERE, prelude__None())),)

def include__library_dir(_: None) -> str:
    return cdy_rt.primitives.module_dir(cdy_rt.primitives.host_fn(node__name))

def include__library_path(name: str) -> str:
    dir_ = include__library_dir(None)
    _cdy_path_6 = cdy_rt.primitives.path_join(dir_, name)
    if cdy_rt.primitives.file_exists(_cdy_path_6):
        return _cdy_path_6
    else:
        return cdy_rt.primitives.fail(('the translator needs ' + name + ' next to it, in ' + dir_))

def include__cycle_text(stack: tuple[str, ...], key: str) -> str:
    cycle = cdy_rt.primitives.list_drop(cdy_rt.primitives.list_find_index((lambda k: (k == key)), stack), stack)
    return (cdy_rt.primitives.join(cdy_rt.primitives.list_map(cdy_rt.primitives.path_stem, cycle), ' -> ') + ' -> ' + cdy_rt.primitives.path_stem(key))

def include__unique_stems(modules: tuple[include__Module, ...], start: cdy_rt.kernel.Table[str, str]) -> bool:
    def _cdy_t24(seen: cdy_rt.kernel.Table[str, str], m: include__Module) -> cdy_rt.kernel.Table[str, str]:
        stem = m.stem
        if cdy_rt.kernel.table_has(seen, stem):
            return cdy_rt.primitives.fail(('import: two modules are named ' + stem + ': ' + cdy_rt.kernel.table_at(seen, stem) + ' and ' + m.path))
        else:
            return cdy_rt.kernel.table_set(seen, stem, m.path)
    _seen = cdy_rt.primitives.list_fold(_cdy_t24, start, modules)
    return True

def include__macro_import(form: node__Node, dir_: str) -> node__Node:
    items = node__items(form)
    pos = node__pos(form)
    if ((len(items) == 0) or (node__name(cdy_rt.primitives.at(items, 0)) != 'import-macros')):
        return form
    elif ((len(items) == 2) and (node__name(cdy_rt.primitives.at(items, 1)) != '')):
        return node__Group(tuple((cdy_rt.primitives.at(items, 0), node__Txt(include__import_path('import-macros', dir_, node__name(cdy_rt.primitives.at(items, 1)), pos), pos, ()))), pos, (), ())
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + 'import-macros: expected (import-macros name)'))

def include__is_import(form: node__Node) -> bool:
    items = node__items(form)
    return ((len(items) > 0) and (node__name(cdy_rt.primitives.at(items, 0)) == 'import'))
path = include__library_path('special.cdy')
include__SHAPES: cdy_rt.kernel.Table[str, tuple[syntax__Syntax, ...]] = syntax__declared_shapes(read__read_nodes(path, cdy_rt.primitives.slurp(path)))

def include__import_shape(_: None) -> tuple[syntax__Syntax, ...]:
    return cdy_rt.kernel.table_at(include__SHAPES, 'import')

def include__import_parts(shape: tuple[syntax__Syntax, ...], form: node__Node) -> tuple[str, prelude__Maybe[tuple[node__Node, ...]]]:
    args = cdy_rt.primitives.list_drop(1, node__items(form))
    if (not syntax__fits_shape(shape, args)):
        return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'import: expected ' + syntax__shape_text('import', shape)))
    elif (len(args) == 1):
        return (node__name(cdy_rt.primitives.at(args, 0)), prelude__None())
    else:
        return (node__name(cdy_rt.primitives.at(args, 0)), prelude__Some(node__items(cdy_rt.primitives.at(args, 1))))

def include__declaration_modules(_: None) -> tuple[str, ...]:
    def _cdy_t25(acc: tuple[str, ...], key: str) -> tuple[str, ...]:
        parts = cdy_rt.primitives.split(key, '.')
        if ((len(parts) != 2) or (cdy_rt.primitives.at(parts, 0) == '') or cdy_rt.primitives.list_contains(cdy_rt.primitives.at(parts, 0), acc)):
            return acc
        else:
            return (acc + (cdy_rt.primitives.at(parts, 0),))
    return cdy_rt.primitives.list_fold(_cdy_t25, (), tuple(cdy_rt.kernel.table_keys(cdy_rt.kernel.SPELLINGS)))

def include__is_declaration_name(name: str) -> bool:
    return cdy_rt.primitives.list_contains(name, include__declaration_modules(None))

def include__is_declaration(key: str) -> bool:
    return cdy_rt.primitives.list_any((lambda name: (key == cdy_rt.primitives.path_resolve(include__library_path((name + '.cdy'))))), include__declaration_modules(None))
include__NOT_MODULES: tuple[str, ...] = ('special', 'prelude_macros')

def include__import_path(what: str, dir_: str, name: str, pos: form__Pos) -> str:
    file = (name + '.cdy')
    _cdy_path_40 = cdy_rt.primitives.path_join(dir_, file)
    lib = cdy_rt.primitives.path_join(include__library_dir(None), file)
    if (cdy_rt.primitives.path_stem(name) == 'system'):
        return cdy_rt.primitives.fail((form__pos_text(pos) + what + ': every file imports system, implicitly'))
    elif include__is_declaration_name(name):
        return include__library_path(file)
    elif cdy_rt.primitives.file_exists(_cdy_path_40):
        return _cdy_path_40
    elif cdy_rt.primitives.list_contains(name, include__NOT_MODULES):
        return cdy_rt.primitives.fail((form__pos_text(pos) + what + ': ' + name + " is the translator's, not a module"))
    elif cdy_rt.primitives.file_exists(lib):
        return lib
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + what + ": can't find " + file + ' in ' + dir_ + ' or the library'))

class core__TCon(_cdy_NamedTuple):
    module: str
    name: str
    args: tuple[core__CType, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TCon, 'TCon', (), ('String', 'String', ('List', 'core.CType')))

class core__TVar(_cdy_NamedTuple):
    name: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TVar, 'TVar', (), ('String',))

class core__TFn(_cdy_NamedTuple):
    params: tuple[core__CType, ...]
    ret: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TFn, 'TFn', (), (('List', 'core.CType'), 'core.CType'))
type core__CType = core__TCon | core__TVar | core__TFn

class core__Lit(_cdy_NamedTuple):
    form: form__Form
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Lit, 'Lit', (), ('form.Form', 'core.CType'))

class core__Local(_cdy_NamedTuple):
    name: str
    id_: int
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Local, 'Local', (), ('String', 'Int', 'form.Pos', 'core.CType'))

class core__Global(_cdy_NamedTuple):
    module: str
    name: str
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Global, 'Global', (), ('String', 'String', 'form.Pos', 'core.CType'))

class core__Prim(_cdy_NamedTuple):
    name: str
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Prim, 'Prim', (), ('String', 'form.Pos', 'core.CType'))

class core__Call(_cdy_NamedTuple):
    callee: core__Expr
    args: tuple[core__Expr, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Call, 'Call', (), ('core.Expr', ('List', 'core.Expr'), 'form.Pos', 'core.CType'))

class core__If(_cdy_NamedTuple):
    test: core__Expr
    then: core__Expr
    other: core__Expr
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__If, 'If', (), ('core.Expr', 'core.Expr', 'core.Expr', 'form.Pos', 'core.CType'))

class core__Do(_cdy_NamedTuple):
    body: tuple[core__Expr, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Do, 'Do', (), (('List', 'core.Expr'), 'form.Pos', 'core.CType'))

class core__Lambda(_cdy_NamedTuple):
    params: tuple[core__Expr, ...]
    body: core__Expr
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Lambda, 'Lambda', (), (('List', 'core.Expr'), 'core.Expr', 'form.Pos', 'core.CType'))

class core__Tuple(_cdy_NamedTuple):
    items: tuple[core__Expr, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Tuple, 'Tuple', (), (('List', 'core.Expr'), 'form.Pos', 'core.CType'))

class core__ListOf(_cdy_NamedTuple):
    items: tuple[core__Expr, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__ListOf, 'ListOf', (), (('List', 'core.Expr'), 'form.Pos', 'core.CType'))

class core__Field(_cdy_NamedTuple):
    obj: core__Expr
    field: str
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Field, 'Field', (), ('core.Expr', 'String', 'form.Pos', 'core.CType'))

class core__Assoc(_cdy_NamedTuple):
    obj: core__Expr
    fields: tuple[tuple[str, core__Expr], ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Assoc, 'Assoc', (), ('core.Expr', ('List', ('Tup', 'String', 'core.Expr')), 'form.Pos', 'core.CType'))

class core__MatchE(_cdy_NamedTuple):
    subject: core__Expr
    clauses: tuple[core__Clause, ...]
    default: tuple[core__Expr, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__MatchE, 'MatchE', (), ('core.Expr', ('List', 'core.Clause'), ('List', 'core.Expr'), 'form.Pos', 'core.CType'))

class core__The(_cdy_NamedTuple):
    type_: core__CType
    expr: core__Expr
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__The, 'The', (), ('core.CType', 'core.Expr', 'form.Pos', 'core.CType'))

class core__Temp(_cdy_NamedTuple):
    id_: int
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Temp, 'Temp', (), ('Int', 'core.CType'))
type core__Expr = core__Lit | core__Local | core__Global | core__Prim | core__Call | core__If | core__Do | core__Lambda | core__Tuple | core__ListOf | core__Field | core__Assoc | core__MatchE | core__The | core__Temp
core__SYSTEM: str = 'system'
core__ANY: core__CType = core__TCon(core__SYSTEM, 'Any', ())

class core__PBind(_cdy_NamedTuple):
    local: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__PBind, 'PBind', (), ('core.Expr',))

class core__PWild(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__PWild, 'PWild', (), ())

class core__PLit(_cdy_NamedTuple):
    lit: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__PLit, 'PLit', (), ('core.Expr',))

class core__PTup(_cdy_NamedTuple):
    items: tuple[core__Pat, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__PTup, 'PTup', (), (('List', 'core.Pat'),))

class core__PCon(_cdy_NamedTuple):
    module: str
    name: str
    record: bool
    fields: tuple[str, ...]
    args: tuple[core__Pat, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__PCon, 'PCon', (), ('String', 'String', 'Bool', ('List', 'String'), ('List', 'core.Pat')))
type core__Pat = core__PBind | core__PWild | core__PLit | core__PTup | core__PCon

class core__Clause(_cdy_NamedTuple):
    pat: core__Pat
    body: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Clause, 'Clause', (), ('core.Pat', 'core.Expr'))

def core__clause_module(c: core__Clause) -> str:
    _cdy_t26: object = c.pat
    if isinstance(_cdy_t26, core__PCon):
        m = _cdy_t26.module
        return m
    else:
        return ''

def core__clause_variant(c: core__Clause) -> str:
    _cdy_t27: object = c.pat
    if isinstance(_cdy_t27, core__PCon):
        v = _cdy_t27.name
        return v
    else:
        return ''

def core__clause_binds(c: core__Clause) -> tuple[tuple[str, core__Expr], ...]:
    _cdy_t28: object = c.pat
    if isinstance(_cdy_t28, core__PCon):
        fields = _cdy_t28.fields
        args = _cdy_t28.args
        def _cdy_t31(fa: tuple[str, core__Pat]) -> tuple[tuple[str, core__Expr], ...]:
            _cdy_t29 = fa
            f = _cdy_t29[0]
            a = _cdy_t29[1]
            _cdy_t30: object = a
            if isinstance(_cdy_t30, core__PBind):
                loc = _cdy_t30.local
                return ((f, loc),)
            else:
                return ()
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t31, cdy_rt.primitives.list_zip(fields, args)))
    else:
        return ()

def core__pat_locals(p: core__Pat) -> tuple[core__Expr, ...]:
    _cdy_t32: object = p
    if isinstance(_cdy_t32, core__PBind):
        loc = _cdy_t32.local
        return (loc,)
    elif isinstance(_cdy_t32, core__PTup):
        items = _cdy_t32.items
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__pat_locals, items))
    elif isinstance(_cdy_t32, core__PCon):
        args = _cdy_t32.args
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__pat_locals, args))
    else:
        return ()

class core__Variant(_cdy_NamedTuple):
    name: str
    fields: tuple[tuple[str, core__CType], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Variant, 'Variant', (), ('String', ('List', ('Tup', 'String', 'core.CType'))))

class core__Pred(_cdy_NamedTuple):
    iface: str
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Pred, 'Pred', (), ('String', 'core.CType'))

class core__TDeft(_cdy_NamedTuple):
    module: str
    name: str
    tvars: tuple[str, ...]
    fields: tuple[tuple[str, core__CType], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TDeft, 'TDeft', (), ('String', 'String', ('List', 'String'), ('List', ('Tup', 'String', 'core.CType'))))

class core__TDeftSum(_cdy_NamedTuple):
    module: str
    name: str
    tvars: tuple[str, ...]
    variants: tuple[core__Variant, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TDeftSum, 'TDeftSum', (), ('String', 'String', ('List', 'String'), ('List', 'core.Variant')))

class core__TDef(_cdy_NamedTuple):
    module: str
    name: str
    init: core__Expr
    t: core__CType
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TDef, 'TDef', (), ('String', 'String', 'core.Expr', 'core.CType', 'form.Pos'))

class core__TDefn(_cdy_NamedTuple):
    module: str
    name: str
    params: tuple[core__Expr, ...]
    body: core__Expr
    t: core__CType
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TDefn, 'TDefn', (), ('String', 'String', ('List', 'core.Expr'), 'core.Expr', 'core.CType', 'form.Pos'))

class core__TExpr(_cdy_NamedTuple):
    expr: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TExpr, 'TExpr', (), ('core.Expr',))

class core__TInterface(_cdy_NamedTuple):
    module: str
    name: str
    tvar: str
    requires: tuple[core__Pred, ...]
    ops: tuple[tuple[str, core__CType], ...]
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TInterface, 'TInterface', (), ('String', 'String', 'String', ('List', 'core.Pred'), ('List', ('Tup', 'String', 'core.CType')), 'form.Pos'))

class core__TInstance(_cdy_NamedTuple):
    module: str
    iface: str
    t: core__CType
    defs: tuple[core__Top, ...]
    pos: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TInstance, 'TInstance', (), ('String', 'String', 'core.CType', ('List', 'core.Top'), 'form.Pos'))

class core__TWhere(_cdy_NamedTuple):
    module: str
    name: str
    preds: tuple[core__Pred, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__TWhere, 'TWhere', (), ('String', 'String', ('List', 'core.Pred')))
type core__Top = core__TDeft | core__TDeftSum | core__TDef | core__TDefn | core__TExpr | core__TInterface | core__TInstance | core__TWhere
core__NIL: core__Expr = core__Prim('nil', form__NOWHERE, core__ANY)

class core__Scope(_cdy_NamedTuple):
    env: cdy_rt.kernel.Table[str, core__Expr]
    here: form__Pos
    macros: cdy_rt.kernel.Table[str, form__Macro]
    quoting: bool
    names: cdy_rt.kernel.Table[str, core__Entry]
    qualifiers: cdy_rt.kernel.Table[str, bool]
    builtins: cdy_rt.kernel.Table[str, core__Builtin]
    marks: cdy_rt.kernel.Table[str, bool]
    helpers: str
    module: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Scope, 'Scope', (), (('table.Table', 'String', 'core.Expr'), 'form.Pos', ('table.Table', 'String', 'form.Macro'), 'Bool', ('table.Table', 'String', 'core.Entry'), ('table.Table', 'String', 'Bool'), ('table.Table', 'String', 'core.Builtin'), ('table.Table', 'String', 'Bool'), 'String', 'String'))

def core__at_pos(scope: core__Scope, pos: form__Pos) -> core__Scope:
    if (pos.line == 0):
        return scope
    else:
        return scope._replace(here=pos)

def core__located(scope: core__Scope, msg: str) -> str:
    return (form__pos_text(scope.here) + msg)

def core__bind_local(scope: core__Scope, name: str, loc: core__Expr) -> core__Scope:
    if cdy_rt.kernel.table_has(scope.macros, name):
        return cdy_rt.primitives.fail(core__located(scope, (name + " is a macro, so it can't be bound")))
    elif (core__name_error(name) != ''):
        return cdy_rt.primitives.fail(core__located(scope, core__name_error(name)))
    else:
        return scope._replace(env=cdy_rt.kernel.table_set(scope.env, name, loc))

def core__has_dot(name: str) -> bool:
    return cdy_rt.primitives.str_contains('.', name)

def core__name_error(name: str) -> str:
    if core__has_dot(name):
        return (name + ": a name can't hold a ., which qualifies a name with its module (m.name)")
    elif ((name != '/') and cdy_rt.primitives.str_contains('/', name)):
        return (name + ": a name can't hold a /, which is reserved")
    else:
        return ''

def core__bare_name(name: str) -> str:
    parts = cdy_rt.primitives.split(name, '.')
    if (core__has_dot(name) and (len(parts) == 2)):
        return cdy_rt.primitives.at(parts, 1)
    else:
        return name

def core__qualified_error(name: str, scope: core__Scope) -> str:
    parts = cdy_rt.primitives.split(name, '.')
    if (not core__has_dot(name)):
        return ''
    elif (core__number_hint(name) != ''):
        return (name + ': a number needs a digit before its . (' + core__number_hint(name) + ')')
    elif ((len(parts) != 2) or (cdy_rt.primitives.at(parts, 0) == '') or (cdy_rt.primitives.at(parts, 1) == '')):
        return (name + ': a qualified name is m.name, one . between a module (its file name, without its path) and a name')
    elif (not cdy_rt.kernel.table_has(scope.qualifiers, cdy_rt.primitives.at(parts, 0))):
        return (name + ": this file doesn't import a module " + cdy_rt.primitives.at(parts, 0))
    else:
        return (name + ': ' + cdy_rt.primitives.at(parts, 0) + " doesn't define " + cdy_rt.primitives.at(parts, 1))

def core__number_hint(name: str) -> str:
    sign = ('-' if cdy_rt.primitives.starts_with(name, '-') else '')
    body = cdy_rt.primitives.substring(name, len(sign), len(name))
    if (cdy_rt.primitives.starts_with(body, '.') and (len(body) > 1) and cdy_rt.primitives.str_contains(cdy_rt.primitives.substring(body, 1, 2), '0123456789')):
        return (sign + ('0' + body))
    else:
        return ''

def core__use_error(name: str, scope: core__Scope) -> str:
    if (cdy_rt.kernel.table_has(scope.names, name) and (not core__gives_way(name, scope))):
        _cdy_t33: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t33, core__Clash):
            modules = _cdy_t33.modules
            qualified = cdy_rt.primitives.list_map((lambda _cdy_m_35: (_cdy_m_35 + ('.' + name))), modules)
            return (name + ' is defined by ' + cdy_rt.primitives.join(modules, ' and ') + ': write ' + cdy_rt.primitives.join(qualified, ' or '))
        elif isinstance(_cdy_t33, core__Unlisted):
            m = _cdy_t33.module
            return (name + ': the import of ' + m + " doesn't list it: write " + m + '.' + name)
        elif isinstance(_cdy_t33, core__Private):
            _cdy_m_38 = _cdy_t33.module
            if core__has_dot(name):
                return (name + ': ' + core__bare_name(name) + ' is private to ' + _cdy_m_38)
            else:
                return (name + ' is private to ' + _cdy_m_38)
        else:
            return ''
    else:
        return ''

def core__gives_way(name: str, scope: core__Scope) -> bool:
    builtins = scope.builtins
    _cdy_t36 = (core__is_everyones(name, builtins) or core__is_builtin_type(name, builtins))
    if _cdy_t36:
        _cdy_t35: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t35, core__Unlisted):
            _cdy_t34 = True
        elif isinstance(_cdy_t35, core__Private):
            _cdy_t34 = True
        else:
            _cdy_t34 = False
        _cdy_t36 = _cdy_t34
    return _cdy_t36

class core__Value(_cdy_NamedTuple):
    module: str
    name: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Value, 'Value', (), ('String', 'String'))

class core__Declared(_cdy_NamedTuple):
    module: str
    name: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Declared, 'Declared', (), ('String', 'String'))

class core__Record(_cdy_NamedTuple):
    module: str
    name: str
    arity: int
    fields: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Record, 'Record', (), ('String', 'String', 'Int', ('List', 'String')))

class core__Sum(_cdy_NamedTuple):
    module: str
    name: str
    arity: int
    variants: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Sum, 'Sum', (), ('String', 'String', 'Int', ('List', 'String')))

class core__VariantOf(_cdy_NamedTuple):
    module: str
    name: str
    sum_: str
    fields: tuple[str, ...]
    all_: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__VariantOf, 'VariantOf', (), ('String', 'String', 'String', ('List', 'String'), ('List', 'String')))

class core__Elsewhere(_cdy_NamedTuple):
    module: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Elsewhere, 'Elsewhere', (), ('String',))

class core__Unlisted(_cdy_NamedTuple):
    module: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Unlisted, 'Unlisted', (), ('String',))

class core__Private(_cdy_NamedTuple):
    module: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Private, 'Private', (), ('String',))

class core__Clash(_cdy_NamedTuple):
    modules: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Clash, 'Clash', (), (('List', 'String'),))

class core__Interface(_cdy_NamedTuple):
    module: str
    name: str
    tvar: str
    ops: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Interface, 'Interface', (), ('String', 'String', 'String', ('List', 'String')))
type core__Entry = core__Value | core__Declared | core__Record | core__Sum | core__VariantOf | core__Elsewhere | core__Unlisted | core__Private | core__Clash | core__Interface

def core__entry_name(e: core__Entry) -> str:
    _cdy_t37: object = e
    if isinstance(_cdy_t37, core__Value):
        g = _cdy_t37.name
        return g
    elif isinstance(_cdy_t37, core__Declared):
        _cdy_g_44 = _cdy_t37.name
        return _cdy_g_44
    elif isinstance(_cdy_t37, core__Record):
        _cdy_g_45 = _cdy_t37.name
        return _cdy_g_45
    elif isinstance(_cdy_t37, core__Sum):
        _cdy_g_46 = _cdy_t37.name
        return _cdy_g_46
    elif isinstance(_cdy_t37, core__VariantOf):
        _cdy_g_47 = _cdy_t37.name
        return _cdy_g_47
    elif isinstance(_cdy_t37, core__Interface):
        _cdy_g_48 = _cdy_t37.name
        return _cdy_g_48
    else:
        return ''

def core__entry_module(e: core__Entry) -> str:
    _cdy_t38: object = e
    if isinstance(_cdy_t38, core__Value):
        m = _cdy_t38.module
        return m
    elif isinstance(_cdy_t38, core__Declared):
        _cdy_m_51 = _cdy_t38.module
        return _cdy_m_51
    elif isinstance(_cdy_t38, core__Record):
        _cdy_m_52 = _cdy_t38.module
        return _cdy_m_52
    elif isinstance(_cdy_t38, core__Sum):
        _cdy_m_53 = _cdy_t38.module
        return _cdy_m_53
    elif isinstance(_cdy_t38, core__VariantOf):
        _cdy_m_54 = _cdy_t38.module
        return _cdy_m_54
    elif isinstance(_cdy_t38, core__Elsewhere):
        _cdy_m_55 = _cdy_t38.module
        return _cdy_m_55
    elif isinstance(_cdy_t38, core__Unlisted):
        _cdy_m_56 = _cdy_t38.module
        return _cdy_m_56
    elif isinstance(_cdy_t38, core__Private):
        _cdy_m_57 = _cdy_t38.module
        return _cdy_m_57
    elif isinstance(_cdy_t38, core__Interface):
        _cdy_m_58 = _cdy_t38.module
        return _cdy_m_58
    else:
        assert isinstance(_cdy_t38, core__Clash)
        return ''

def core__is_top_value(name: str, scope: core__Scope) -> bool:
    _cdy_t41 = cdy_rt.kernel.table_has(scope.names, name)
    if _cdy_t41:
        _cdy_t40: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t40, core__Value):
            _cdy_t39 = True
        elif isinstance(_cdy_t40, core__Record):
            _cdy_t39 = True
        elif isinstance(_cdy_t40, core__VariantOf):
            _cdy_t39 = True
        else:
            _cdy_t39 = False
        _cdy_t41 = _cdy_t39
    return _cdy_t41

def core__is_sum(name: str, scope: core__Scope) -> bool:
    _cdy_t44 = cdy_rt.kernel.table_has(scope.names, name)
    if _cdy_t44:
        _cdy_t43: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t43, core__Sum):
            _cdy_t42 = True
        else:
            _cdy_t42 = False
        _cdy_t44 = _cdy_t42
    return _cdy_t44

def core__type_arity(name: str, scope: core__Scope) -> int:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t45: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t45, core__Record):
            arity = _cdy_t45.arity
            return arity
        elif isinstance(_cdy_t45, core__Sum):
            _cdy_arity_66 = _cdy_t45.arity
            return _cdy_arity_66
        else:
            return -1
    else:
        return -1

def core__declared_name(name: str, scope: core__Scope) -> str:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t46: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t46, core__Declared):
            m = _cdy_t46.module
            g = _cdy_t46.name
            return core__builtin_key(m, g)
        else:
            return ''
    else:
        return ''

def core__elsewhere_module(name: str, scope: core__Scope) -> str:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t47: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t47, core__Elsewhere):
            stem = _cdy_t47.module
            return stem
        else:
            return ''
    else:
        return ''

def core__is_variant(name: str, scope: core__Scope) -> bool:
    _cdy_t50 = cdy_rt.kernel.table_has(scope.names, name)
    if _cdy_t50:
        _cdy_t50 = (not cdy_rt.kernel.table_has(scope.env, name))
        if _cdy_t50:
            _cdy_t49: object = cdy_rt.kernel.table_at(scope.names, name)
            if isinstance(_cdy_t49, core__VariantOf):
                _cdy_t48 = True
            else:
                _cdy_t48 = False
            _cdy_t50 = _cdy_t48
    return _cdy_t50

def core__variant_fields(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t51: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t51, core__VariantOf):
            fields = _cdy_t51.fields
            return fields
        else:
            return ()
    else:
        return ()

def core__variant_sum(name: str, scope: core__Scope) -> str:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t52: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t52, core__VariantOf):
            sum_ = _cdy_t52.sum_
            return sum_
        else:
            return ''
    else:
        return ''

def core__sibling_variants(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t53: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t53, core__VariantOf):
            all_ = _cdy_t53.all_
            return all_
        else:
            return ()
    else:
        return ()

def core__analyse_expr(form: node__Node, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t54: object = form
    if isinstance(_cdy_t54, node__Sym):
        name = _cdy_t54.name
        pos = _cdy_t54.pos
        if core__is_list_value(name, scope):
            return core__list_value(pos, n)
        else:
            return (core__resolve(name, core__at_pos(scope, pos)), n)
    elif isinstance(_cdy_t54, node__Group):
        items = _cdy_t54.items
        _cdy_pos_91 = _cdy_t54.pos
        return core__analyse_list(items, core__at_pos(scope, _cdy_pos_91), n)
    else:
        return (core__Lit(node__to_form(form), core__ANY), n)

def core__is_list_value(name: str, scope: core__Scope) -> bool:
    return ((not cdy_rt.kernel.table_has(scope.env, name)) and (((name == 'List') and (not cdy_rt.kernel.table_has(scope.names, name))) or (name == 'system.List')))

def core__list_value(pos: form__Pos, n: int) -> tuple[core__Expr, int]:
    items = core__Local('items', n, pos, core__ANY)
    a = core__TVar('a')
    t = core__TFn((core__TCon(core__SYSTEM, 'Rest', (a,)),), core__TCon(core__SYSTEM, 'List', (a,)))
    return (core__The(t, core__Lambda((items,), items, pos, core__ANY), pos, core__ANY), cdy_rt.primitives.int_add(n, 1))

def core__analyse_all(forms: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[tuple[core__Expr, ...], int]:
    def _cdy_t56(k: int, form: node__Node) -> tuple[int, core__Expr]:
        _cdy_t55 = core__analyse_expr(form, scope, k)
        e = _cdy_t55[0]
        k1 = _cdy_t55[1]
        return (k1, e)
    _cdy_t57 = cdy_rt.primitives.list_map_acc(_cdy_t56, n, forms)
    n1 = _cdy_t57[0]
    es = _cdy_t57[1]
    return (tuple(es), n1)

def core__resolve(name: str, scope: core__Scope) -> core__Expr:
    if cdy_rt.kernel.table_has(scope.env, name):
        return core__at_use(cdy_rt.kernel.table_at(scope.env, name), scope.here)
    elif (core__use_error(name, scope) != ''):
        return cdy_rt.primitives.fail(core__located(scope, core__use_error(name, scope)))
    elif core__is_builtin_type(core__declared_name(name, scope), scope.builtins):
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is a type, not a value')))
    elif (core__declared_name(name, scope) != ''):
        return core__Prim(core__declared_name(name, scope), scope.here, core__ANY)
    elif (core__is_variant(name, scope) and (len(core__variant_fields(name, scope)) == 0)):
        return core__Call(core__global_of(name, scope), (), scope.here, core__ANY)
    elif core__is_top_value(name, scope):
        return core__global_of(name, scope)
    elif core__is_sum(name, scope):
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is a type, not a value')))
    elif core__is_special(name, scope.builtins):
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is a special form, not a value')))
    elif core__is_everyones(name, scope.builtins):
        return core__Prim(name, scope.here, core__ANY)
    elif (core__declaring_module(name, scope.builtins) != ''):
        m = core__declaring_module(name, scope.builtins)
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is declared by ' + m + ", which this file doesn't import: (import " + m + ')')))
    elif (core__elsewhere_module(name, scope) == core__RUN_TIME):
        return cdy_rt.primitives.fail(core__located(scope, (name + " is this file's run-time code, which a defmacro can't run while it expands: write a call to it in the template, (quasi (" + name + ' ...)), to run it with the program; or put it in a macro file (import-macros) to run it while expanding')))
    elif (core__elsewhere_module(name, scope) != ''):
        stem = core__elsewhere_module(name, scope)
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is not defined here; ' + stem + " defines it, but this file doesn't import " + stem)))
    elif core__has_dot(name):
        return cdy_rt.primitives.fail(core__located(scope, core__qualified_error(name, scope)))
    else:
        return cdy_rt.primitives.fail(core__located(scope, ('unknown name ' + name)))
core__RUN_TIME: str = '(run-time)'

def core__at_use(e: core__Expr, pos: form__Pos) -> core__Expr:
    _cdy_t58: object = e
    if isinstance(_cdy_t58, core__Local):
        name = _cdy_t58.name
        id_ = _cdy_t58.id_
        return core__Local(name, id_, pos, core__ANY)
    else:
        return e

def core__global_of(name: str, scope: core__Scope) -> core__Expr:
    _cdy_t59 = core__global_ref(name, scope.names)
    module = _cdy_t59[0]
    own = _cdy_t59[1]
    return core__Global(module, own, scope.here, core__ANY)

def core__global_ref(name: str, names: cdy_rt.kernel.Table[str, core__Entry]) -> tuple[str, str]:
    e = (cdy_rt.kernel.table_at(names, name) if cdy_rt.kernel.table_has(names, name) else core__Clash(()))
    if (core__entry_name(e) == ''):
        return (core__SYSTEM, name)
    else:
        return (core__entry_module(e), core__entry_name(e))

def core__global_key(module: str, name: str) -> str:
    if (module == ''):
        return name
    else:
        return (module + '.' + name)

def core__builtin_key(module: str, name: str) -> str:
    if (module == core__SYSTEM):
        return name
    else:
        return core__global_key(module, name)

def core__is_special_head(name: str, scope: core__Scope) -> bool:
    return ((not cdy_rt.kernel.table_has(scope.env, name)) and (core__is_special(name, scope.builtins) or cdy_rt.primitives.list_contains(name, core__BUILTIN_CONSTRUCTORS)))
core__BUILTIN_CONSTRUCTORS: tuple[str, ...] = ('List', 'Tup')

def core__analyse_list(items: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(items) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'empty form (): use empty-list for an empty list'))
    else:
        head = node__name(cdy_rt.primitives.at(items, 0))
        if core__is_special_head(head, scope):
            return core__analyse_special(head, cdy_rt.primitives.list_drop(1, items), scope, n)
        else:
            checked = core__check_variant_call(head, cdy_rt.primitives.int_sub(len(items), 1), scope)
            _cdy_t60 = core__analyse_expr(cdy_rt.primitives.at(items, 0), scope, n)
            callee = _cdy_t60[0]
            n1 = _cdy_t60[1]
            _cdy_t61 = core__analyse_all(cdy_rt.primitives.list_drop(1, items), scope, n1)
            args = _cdy_t61[0]
            n2 = _cdy_t61[1]
            arity_ok = core__check_call(callee, len(args), scope)
            return (core__Call(callee, args, scope.here, core__ANY), n2)

def core__check_call(callee: core__Expr, count: int, scope: core__Scope) -> bool:
    _cdy_t62: object = callee
    if isinstance(_cdy_t62, core__Prim):
        name = _cdy_t62.name
        builtin = cdy_rt.kernel.table_at(scope.builtins, name)
        _cdy_t64: object = builtin
        if isinstance(_cdy_t64, core__Typed):
            type_ = _cdy_t64.type_
            _cdy_t63 = core__is_variadic(type_)
        else:
            _cdy_t63 = False
        rest_of_type = _cdy_t63
        _cdy_t66: object = builtin
        if isinstance(_cdy_t66, core__Typed):
            _cdy_type__146 = _cdy_t66.type_
            _cdy_t65 = core__fn_arity(_cdy_type__146)
        else:
            _cdy_t65 = -1
        arity = _cdy_t65
        if rest_of_type:
            if (count < cdy_rt.primitives.int_sub(arity, 1)):
                return cdy_rt.primitives.fail(core__located(scope, ('(' + name + ' ...) takes at least ' + str(cdy_rt.primitives.int_sub(arity, 1)) + ' argument(s), got ' + str(count))))
            else:
                return True
        elif ((arity >= 0) and (arity != count)):
            return cdy_rt.primitives.fail(core__located(scope, ('(' + name + ' ...) takes ' + str(arity) + ' argument(s), got ' + str(count))))
        else:
            return True
    else:
        return True

def core__check_variant_call(name: str, count: int, scope: core__Scope) -> bool:
    if (not core__is_variant(name, scope)):
        return True
    elif (len(core__variant_fields(name, scope)) == 0):
        return cdy_rt.primitives.fail(core__located(scope, (name + ' has no fields, so it is a value: write ' + name + ', not (' + name + ')')))
    elif (count != len(core__variant_fields(name, scope))):
        return cdy_rt.primitives.fail(core__located(scope, ('(' + name + ' ...) takes ' + str(len(core__variant_fields(name, scope))) + ' field(s), got ' + str(count))))
    else:
        return True

def core__analyse_special(head: str, args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (head == 'if'):
        return core__an_if(args, scope, n)
    elif (head == 'do'):
        return core__an_do(args, scope, n)
    elif (head == 'let'):
        return core__an_let(args, scope, n)
    elif (head == 'fn'):
        return core__an_fn(args, scope, n)
    elif (head == 'the'):
        return core__an_the(args, scope, n)
    elif (head == 'Tup'):
        return core__an_tup(args, scope, n)
    elif (head == 'List'):
        return core__an_list(args, scope, n)
    elif (head == 'get'):
        return core__an_get(args, scope, n)
    elif (head == 'assoc'):
        return core__an_assoc(args, scope, n)
    elif (head == 'match'):
        return core__an_match(args, scope, n)
    elif (head == 'quo'):
        return core__an_quo(args, scope, n)
    elif (head == 'quasi'):
        return core__an_quasi(args, scope, n)
    elif cdy_rt.primitives.list_contains(head, ('unq', 'unq-sp')):
        return cdy_rt.primitives.fail(core__located(scope, (head + ': only inside quasi')))
    elif cdy_rt.primitives.list_contains(head, ('def', 'defn', 'deft', 'sig', 'private', 'import', 'import-macros', 'defmacro', 'interface', 'instance')):
        return cdy_rt.primitives.fail(core__located(scope, (head + ' is only allowed at top level')))
    else:
        return cdy_rt.primitives.fail(core__located(scope, (head + ' is not supported by the Candy translator yet')))

def core__an_if(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t67 = core__analyse_all(args, scope, n)
    parts = _cdy_t67[0]
    n1 = _cdy_t67[1]
    if (len(parts) == 2):
        return (core__If(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), core__NIL, scope.here, core__ANY), n1)
    elif (len(parts) == 3):
        return (core__If(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), cdy_rt.primitives.at(parts, 2), scope.here, core__ANY), n1)
    else:
        return cdy_rt.primitives.fail(core__located(scope, 'if: expected (if test then else?)'))

def core__is_else(form: node__Node) -> bool:
    return (node__name(form) == 'else')

def core__an_do(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t68 = core__analyse_all(args, scope, n)
    body = _cdy_t68[0]
    n1 = _cdy_t68[1]
    if (len(body) == 0):
        return (core__NIL, n1)
    elif (len(body) == 1):
        return (cdy_rt.primitives.at(body, 0), n1)
    else:
        return (core__Do(body, scope.here, core__ANY), n1)

def core__an_let(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if ((len(args) != 2) or (not core__is_list_form(cdy_rt.primitives.at(args, 0)))):
        return cdy_rt.primitives.fail(core__located(scope, 'let: expected (let ((name init)*) body)'))
    else:
        return core__let_nest(node__items(cdy_rt.primitives.at(args, 0)), cdy_rt.primitives.at(args, 1), scope, n)

def core__is_list_form(form: node__Node) -> bool:
    _cdy_t69: object = form
    if isinstance(_cdy_t69, node__Group):
        return True
    else:
        return False

def core__let_nest(bindings: tuple[node__Node, ...], body: node__Node, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(bindings) == 0):
        return core__analyse_expr(body, scope, n)
    else:
        items = node__items(cdy_rt.primitives.at(bindings, 0))
        pos = scope.here
        if (len(items) != 2):
            return cdy_rt.primitives.fail(core__located(scope, 'let: binding must be (name init)'))
        else:
            _cdy_t70 = core__analyse_expr(cdy_rt.primitives.at(items, 1), scope, n)
            init = _cdy_t70[0]
            n1 = _cdy_t70[1]
            target = cdy_rt.primitives.at(items, 0)
            _cdy_t71: object = target
            if isinstance(_cdy_t71, node__Group):
                names = _cdy_t71.items
                head = (node__name(cdy_rt.primitives.at(names, 0)) if (len(names) > 0) else '')
                if ((head != '') and (not core__is_pattern_head(head, scope))):
                    return cdy_rt.primitives.fail(core__located(scope, ("let: a tuple's pattern is (Tup " + cdy_rt.primitives.join(tuple(cdy_rt.primitives.list_map(node__name, names)), ' ') + '), not a list of names')))
                else:
                    _cdy_t72 = core__analyse_pattern(target, scope, n1, 'let', core__NO_NAMES)
                    pat = _cdy_t72[0]
                    inner = _cdy_t72[1]
                    _cdy_n2_183 = _cdy_t72[2]
                    _seen = _cdy_t72[3]
                    checked = core__must_match_all(pat, 'let: the pattern', target)
                    _cdy_t73 = core__let_nest(cdy_rt.primitives.list_drop(1, bindings), body, inner, _cdy_n2_183)
                    _cdy_more_186 = _cdy_t73[0]
                    n3 = _cdy_t73[1]
                    return (core__MatchE(init, (core__Clause(pat, _cdy_more_186),), (), pos, core__ANY), n3)
            else:
                name = node__name(target)
                loc = core__Local(name, n1, node__pos(target), core__ANY)
                if ((name == '') or core__is_special(name, scope.builtins)):
                    return cdy_rt.primitives.fail(core__located(scope, 'let name must be a name, not a special form'))
                else:
                    _cdy_t74 = core__let_nest(cdy_rt.primitives.list_drop(1, bindings), body, core__bind_local(scope, name, loc), cdy_rt.primitives.int_add(n1, 1))
                    more = _cdy_t74[0]
                    n2 = _cdy_t74[1]
                    return (core__Call(core__Lambda((loc,), more, pos, core__ANY), (init,), pos, core__ANY), n2)
core__NO_NAMES: tuple[str, ...] = ()

def core__is_pattern_head(head: str, scope: core__Scope) -> bool:
    return ((head == 'Tup') or core__is_variant(head, scope) or core__is_record(head, scope))

def core__must_match_all(pat: core__Pat, what: str, form: node__Node) -> bool:
    return (core__irrefutable(pat) or cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + what + " doesn't match every value: take it apart with match")))

def core__an_fn(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) != 2):
        return cdy_rt.primitives.fail(core__located(scope, 'fn: expected (fn (args+) body), with exactly one body form'))
    else:
        _cdy_t75 = core__bind_params(node__items(cdy_rt.primitives.at(args, 0)), scope, n)
        params = _cdy_t75[0]
        inner = _cdy_t75[1]
        n1 = _cdy_t75[2]
        wraps = _cdy_t75[3]
        _cdy_t76 = core__analyse_expr(cdy_rt.primitives.at(args, 1), inner, n1)
        body = _cdy_t76[0]
        n2 = _cdy_t76[1]
        if (len(params) == 0):
            return cdy_rt.primitives.fail(core__located(scope, 'fn arguments: at least one is needed'))
        else:
            return (core__Lambda(params, core__with_param_pats(wraps, body, scope.here), scope.here, core__ANY), n2)

def core__an_the(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    written = core__analyse_type(cdy_rt.primitives.at(args, 0))
    checked = core__check_sig_type(written, scope)
    t = core__rename_type(written, scope.names)
    _cdy_t77 = core__analyse_expr(cdy_rt.primitives.at(args, 1), scope, n)
    e = _cdy_t77[0]
    n1 = _cdy_t77[1]
    if (core__is_variadic(t) and (not core__is_fn_expr(e))):
        return cdy_rt.primitives.fail(core__located(scope, 'the: only a fn takes a rest parameter, (Rest t)'))
    else:
        return (core__The(t, e, scope.here, core__ANY), n1)

def core__is_fn_expr(e: core__Expr) -> bool:
    while True:
        _cdy_t78: object = e
        if isinstance(_cdy_t78, core__Lambda):
            return True
        elif isinstance(_cdy_t78, core__The):
            inner = _cdy_t78.expr
            e = inner
            continue
        else:
            return False

def core__an_tup(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'Tup: needs at least one item'))
    else:
        _cdy_t79 = core__analyse_all(args, scope, n)
        items = _cdy_t79[0]
        n1 = _cdy_t79[1]
        return (core__Tuple(items, scope.here, core__ANY), n1)

def core__an_list(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t80 = core__analyse_all(args, scope, n)
    items = _cdy_t80[0]
    n1 = _cdy_t80[1]
    return (core__ListOf(items, scope.here, core__ANY), n1)

def core__an_get(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if ((len(args) != 2) or (node__name(cdy_rt.primitives.at(args, 1)) == '')):
        return cdy_rt.primitives.fail(core__located(scope, 'get: expected (get obj field)'))
    else:
        _cdy_t81 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        obj = _cdy_t81[0]
        n1 = _cdy_t81[1]
        return (core__Field(obj, node__name(cdy_rt.primitives.at(args, 1)), scope.here, core__ANY), n1)

def core__an_assoc(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) < 3):
        return cdy_rt.primitives.fail(core__located(scope, 'assoc: expected (assoc obj field value ...)'))
    else:
        _cdy_t82 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        obj = _cdy_t82[0]
        n1 = _cdy_t82[1]
        _cdy_t83 = core__assoc_fields(cdy_rt.primitives.list_drop(1, args), scope, n1, ())
        fields = _cdy_t83[0]
        n2 = _cdy_t83[1]
        return (core__Assoc(obj, fields, scope.here, core__ANY), n2)

def core__assoc_fields(forms: tuple[node__Node, ...], scope: core__Scope, n: int, acc: tuple[tuple[str, core__Expr], ...]) -> tuple[tuple[tuple[str, core__Expr], ...], int]:
    while True:
        if (len(forms) == 0):
            return (acc, n)
        elif (len(forms) == 1):
            return cdy_rt.primitives.fail(core__located(scope, 'assoc: expected (assoc obj field value ...)'))
        else:
            field = node__name(cdy_rt.primitives.at(forms, 0))
            _cdy_t84 = core__analyse_expr(cdy_rt.primitives.at(forms, 1), scope, n)
            val = _cdy_t84[0]
            n1 = _cdy_t84[1]
            if (field == ''):
                return cdy_rt.primitives.fail(core__located(scope, 'assoc field must be a name'))
            else:
                forms, n, acc = (cdy_rt.primitives.list_drop(2, forms), n1, (acc + ((field, val),)))
                continue

def core__an_match(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) < 2):
        return cdy_rt.primitives.fail(core__located(scope, 'match: expected (match subject (pattern expr)+ (else expr)?)'))
    else:
        _cdy_t85 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        subject = _cdy_t85[0]
        n1 = _cdy_t85[1]
        _cdy_t86 = core__match_clauses(cdy_rt.primitives.list_drop(1, args), scope, n1, core__MatchE(subject, (), (), scope.here, core__ANY), '')
        m = _cdy_t86[0]
        n2 = _cdy_t86[1]
        checked = core__check_coverage(cdy_rt.primitives.list_drop(1, args), m, scope)
        return (m, n2)
core__PATTERN_HELP: str = 'a pattern is a name, _, a literal, (Tup p ...) or (Variant p ...)'

def core__analyse_pattern(form: node__Node, scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[core__Pat, core__Scope, int, tuple[str, ...]]:
    _cdy_t87: object = form
    if isinstance(_cdy_t87, node__Sym):
        name = _cdy_t87.name
        pos = _cdy_t87.pos
        if (name == '_'):
            return (core__PWild(), scope, n, seen)
        elif ((not core__is_binding_name(name)) and (core__use_error(name, scope) != '')):
            return cdy_rt.primitives.fail(core__located(scope, core__use_error(name, scope)))
        elif (core__is_variant(name, scope) or core__is_record(name, scope)):
            return core__con_pattern(name, (), scope, n, what, seen)
        elif cdy_rt.primitives.list_contains(name, seen):
            return cdy_rt.primitives.fail(core__located(scope, (what + ': names in a pattern must be different')))
        elif core__is_special(name, scope.builtins):
            return cdy_rt.primitives.fail(core__located(scope, (what + ' name must be a name, not a special form')))
        else:
            loc = core__Local(name, n, pos, core__ANY)
            return (core__PBind(loc), core__bind_local(scope, name, loc), cdy_rt.primitives.int_add(n, 1), (seen + (name,)))
    elif isinstance(_cdy_t87, node__Group):
        items = _cdy_t87.items
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        if (head == 'Tup'):
            if (len(items) == 1):
                return cdy_rt.primitives.fail(core__located(scope, (what + ': a (Tup p+) pattern needs at least one item')))
            else:
                _cdy_t88 = core__analyse_patterns(cdy_rt.primitives.list_drop(1, items), scope, n, what, seen)
                pats = _cdy_t88[0]
                sc = _cdy_t88[1]
                k = _cdy_t88[2]
                sn = _cdy_t88[3]
                return (core__PTup(pats), sc, k, sn)
        elif (head == ''):
            return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + core__PATTERN_HELP)))
        elif (core__use_error(head, scope) != ''):
            return cdy_rt.primitives.fail(core__located(scope, core__use_error(head, scope)))
        elif (core__is_variant(head, scope) or core__is_record(head, scope)):
            return core__con_pattern(head, cdy_rt.primitives.list_drop(1, items), scope, n, what, seen)
        else:
            return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + head + ' is not a variant of a sum type')))
    else:
        return (core__PLit(core__Lit(node__to_form(form), core__ANY)), scope, n, seen)

def core__analyse_patterns(forms: tuple[node__Node, ...], scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[tuple[core__Pat, ...], core__Scope, int, tuple[str, ...]]:
    def _cdy_t91(state: tuple[core__Scope, int, tuple[str, ...]], f: node__Node) -> tuple[tuple[core__Scope, int, tuple[str, ...]], core__Pat]:
        _cdy_t89 = state
        _cdy_sc_274 = _cdy_t89[0]
        _cdy_k_275 = _cdy_t89[1]
        _cdy_sn_276 = _cdy_t89[2]
        _cdy_t90 = core__analyse_pattern(f, _cdy_sc_274, _cdy_k_275, what, _cdy_sn_276)
        p = _cdy_t90[0]
        sc1 = _cdy_t90[1]
        k1 = _cdy_t90[2]
        sn1 = _cdy_t90[3]
        return ((sc1, k1, sn1), p)
    _cdy_t92 = cdy_rt.primitives.list_map_acc(_cdy_t91, (scope, n, seen), forms)
    last = _cdy_t92[0]
    pats = _cdy_t92[1]
    _cdy_t93 = last
    sc = _cdy_t93[0]
    k = _cdy_t93[1]
    sn = _cdy_t93[2]
    return (tuple(pats), sc, k, sn)

def core__con_pattern(name: str, args: tuple[node__Node, ...], scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[core__Pat, core__Scope, int, tuple[str, ...]]:
    record = core__is_record(name, scope)
    fields = (core__record_fields(name, scope) if record else core__variant_fields(name, scope))
    if (len(args) != len(fields)):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + name + ' has ' + str(len(fields)) + ' field(s), so the pattern needs that many names')))
    else:
        _cdy_t94 = core__analyse_patterns(args, scope, n, what, seen)
        pats = _cdy_t94[0]
        sc = _cdy_t94[1]
        k = _cdy_t94[2]
        sn = _cdy_t94[3]
        _cdy_t95 = core__global_ref(name, scope.names)
        module = _cdy_t95[0]
        own = _cdy_t95[1]
        return (core__PCon(module, own, record, fields, pats), sc, k, sn)

def core__is_record(name: str, scope: core__Scope) -> bool:
    _cdy_t98 = cdy_rt.kernel.table_has(scope.names, name)
    if _cdy_t98:
        _cdy_t98 = (not cdy_rt.kernel.table_has(scope.env, name))
        if _cdy_t98:
            _cdy_t97: object = cdy_rt.kernel.table_at(scope.names, name)
            if isinstance(_cdy_t97, core__Record):
                _cdy_t96 = True
            else:
                _cdy_t96 = False
            _cdy_t98 = _cdy_t96
    return _cdy_t98

def core__record_fields(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.kernel.table_has(scope.names, name):
        _cdy_t99: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t99, core__Record):
            fields = _cdy_t99.fields
            return fields
        else:
            return ()
    else:
        return ()

def core__irrefutable(p: core__Pat) -> bool:
    _cdy_t100: object = p
    if isinstance(_cdy_t100, core__PBind):
        return True
    elif isinstance(_cdy_t100, core__PWild):
        return True
    elif isinstance(_cdy_t100, core__PTup):
        items = _cdy_t100.items
        return cdy_rt.primitives.list_all(core__irrefutable, items)
    elif isinstance(_cdy_t100, core__PCon):
        record = _cdy_t100.record
        args = _cdy_t100.args
        return (record and cdy_rt.primitives.list_all(core__irrefutable, args))
    else:
        return False

def core__pattern_variant(form: node__Node, scope: core__Scope) -> str:
    _cdy_t102: object = form
    if isinstance(_cdy_t102, node__Group):
        items = _cdy_t102.items
        _cdy_t101 = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    else:
        _cdy_t101 = node__name(form)
    head = _cdy_t101
    if core__is_variant(head, scope):
        return head
    else:
        return ''

def core__check_coverage(forms: tuple[node__Node, ...], m: core__Expr, scope: core__Scope) -> bool:
    _cdy_t103: object = m
    if isinstance(_cdy_t103, core__MatchE):
        clauses = _cdy_t103.clauses
        default = _cdy_t103.default
        pairs = cdy_rt.primitives.list_zip(cdy_rt.primitives.list_take(len(clauses), forms), tuple(clauses))
        def _cdy_t106(state: tuple[bool, tuple[str, ...]], fc: tuple[node__Node, core__Clause]) -> tuple[bool, tuple[str, ...]]:
            _cdy_t104 = state
            all_done = _cdy_t104[0]
            cov = _cdy_t104[1]
            _cdy_t105 = fc
            f = _cdy_t105[0]
            c = _cdy_t105[1]
            p = c.pat
            v = core__pattern_variant(core__first_item(f), scope)
            if (all_done or ((v != '') and cdy_rt.primitives.list_contains(core__bare_name(v), cov))):
                return cdy_rt.primitives.fail((form__pos_text(node__pos(f)) + 'match: this clause is never reached: a clause above it matches all it does'))
            elif core__irrefutable(p):
                return (True, cov)
            elif ((v != '') and cdy_rt.primitives.list_all(core__irrefutable, core__con_args(p))):
                return (False, (cov + (core__bare_name(v),)))
            else:
                return state
        _cdy_t107 = cdy_rt.primitives.list_fold(_cdy_t106, (False, core__NO_NAMES), pairs)
        done = _cdy_t107[0]
        covered = _cdy_t107[1]
        def _cdy_t108(acc: str, f: node__Node) -> str:
            if (acc == ''):
                return core__pattern_variant(core__first_item(f), scope)
            else:
                return acc
        first_v = cdy_rt.primitives.list_fold(_cdy_t108, '', cdy_rt.primitives.list_take(len(clauses), forms))
        siblings = (() if (first_v == '') else core__sibling_variants(first_v, scope))
        missing = cdy_rt.primitives.list_filter((lambda s: (not cdy_rt.primitives.list_contains(core__bare_name(s), covered))), siblings)
        if ((len(default) > 0) and (done or ((len(siblings) > 0) and (len(missing) == 0)))):
            return cdy_rt.primitives.fail(core__located(scope, 'match: the else is never reached: the clauses above it match every value'))
        elif (done or (len(default) > 0)):
            return True
        elif (len(missing) > 0):
            return cdy_rt.primitives.fail(core__located(scope, ('match on ' + core__variant_sum(first_v, scope) + ': no clause for ' + cdy_rt.primitives.join(missing, ', ') + ' (or add else)')))
        elif (len(siblings) > 0):
            return True
        else:
            return cdy_rt.primitives.fail(core__located(scope, 'match: no clause matches every value (or add else)'))
    else:
        return True

def core__con_args(p: core__Pat) -> tuple[core__Pat, ...]:
    _cdy_t109: object = p
    if isinstance(_cdy_t109, core__PCon):
        args = _cdy_t109.args
        return args
    else:
        return ()

def core__match_clauses(forms: tuple[node__Node, ...], scope: core__Scope, n: int, m: core__Expr, sum_: str) -> tuple[core__Expr, int]:
    while True:
        if (len(forms) == 0):
            return (m, n)
        else:
            items = node__items(cdy_rt.primitives.at(forms, 0))
            if (len(items) != 2):
                return cdy_rt.primitives.fail(core__located(scope, 'match: clause must be (pattern expr)'))
            elif core__is_else(cdy_rt.primitives.at(items, 0)):
                if ((len(forms) > 1) or (len(core__match_clause_list(m)) == 0)):
                    return cdy_rt.primitives.fail(core__located(scope, 'match: (else expr) must be the last clause, after a pattern'))
                else:
                    _cdy_t110 = core__analyse_expr(cdy_rt.primitives.at(items, 1), scope, n)
                    e = _cdy_t110[0]
                    n1 = _cdy_t110[1]
                    return (core__set_default(m, e), n1)
            else:
                v = core__pattern_variant(cdy_rt.primitives.at(items, 0), scope)
                vsum = ('' if (v == '') else core__variant_sum(v, scope))
                mixed = (cdy_rt.primitives.fail(core__located(scope, ('match: clauses mix variants of ' + sum_ + ' and ' + vsum))) if ((sum_ != '') and (vsum != '') and (sum_ != vsum)) else True)
                _cdy_t111 = core__analyse_pattern(cdy_rt.primitives.at(items, 0), scope, n, 'match', core__NO_NAMES)
                pat = _cdy_t111[0]
                inner = _cdy_t111[1]
                _cdy_n1_350 = _cdy_t111[2]
                _seen = _cdy_t111[3]
                _cdy_t112 = core__analyse_expr(cdy_rt.primitives.at(items, 1), inner, _cdy_n1_350)
                body = _cdy_t112[0]
                n2 = _cdy_t112[1]
                forms, n, m, sum_ = (cdy_rt.primitives.list_drop(1, forms), n2, core__add_clause(m, core__Clause(pat, body)), (sum_ if (vsum == '') else vsum))
                continue

def core__match_clause_list(m: core__Expr) -> tuple[core__Clause, ...]:
    _cdy_t113: object = m
    if isinstance(_cdy_t113, core__MatchE):
        clauses = _cdy_t113.clauses
        return clauses
    else:
        return ()

def core__add_clause(m: core__Expr, clause: core__Clause) -> core__Expr:
    _cdy_t114: object = m
    if isinstance(_cdy_t114, core__MatchE):
        subject = _cdy_t114.subject
        clauses = _cdy_t114.clauses
        default = _cdy_t114.default
        pos = _cdy_t114.pos
        return core__MatchE(subject, (clauses + (clause,)), default, pos, core__ANY)
    else:
        return m

def core__set_default(m: core__Expr, e: core__Expr) -> core__Expr:
    _cdy_t115: object = m
    if isinstance(_cdy_t115, core__MatchE):
        subject = _cdy_t115.subject
        clauses = _cdy_t115.clauses
        pos = _cdy_t115.pos
        return core__MatchE(subject, clauses, (e,), pos, core__ANY)
    else:
        return m

def core__an_quo(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    checked = core__needs_form('quo', scope)
    if (len(args) != 1):
        return cdy_rt.primitives.fail(core__located(scope, 'quo: expected (quo form)'))
    else:
        return (core__quoted(cdy_rt.primitives.at(args, 0)), n)

def core__an_quasi(args: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    checked = core__needs_form('quasi', scope)
    if (len(args) != 1):
        return cdy_rt.primitives.fail(core__located(scope, 'quasi: expected (quasi form)'))
    else:
        return core__quasi_form(cdy_rt.primitives.at(args, 0), scope, n)

def core__needs_form(what: str, scope: core__Scope) -> bool:
    if scope.quoting:
        return True
    else:
        return cdy_rt.primitives.fail(core__located(scope, (what + ': only in macro code')))
core__FORM: str = 'form'

def core__quoted(form: node__Node) -> core__Expr:
    _cdy_t116: object = form
    if isinstance(_cdy_t116, node__Sym):
        name = _cdy_t116.name
        return core__Call(core__Global(core__FORM, 'Sym', form__NOWHERE, core__ANY), (core__Lit(form__Txt(name, form__NOWHERE), core__ANY), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)
    elif isinstance(_cdy_t116, node__Group):
        items = _cdy_t116.items
        return core__Call(core__Global(core__FORM, 'Lst', form__NOWHERE, core__ANY), (core__form_list(tuple(cdy_rt.primitives.list_map(core__quoted, items))), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)
    else:
        return core__Call(core__Global(core__FORM, core__literal_variant(form), form__NOWHERE, core__ANY), (core__Lit(node__to_form(form), core__ANY), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)

def core__form_list(items: tuple[core__Expr, ...]) -> core__Expr:
    if (len(items) == 0):
        return core__Prim('empty-list', form__NOWHERE, core__ANY)
    else:
        return core__ListOf(items, form__NOWHERE, core__ANY)

def core__literal_variant(form: node__Node) -> str:
    _cdy_t117: object = form
    if isinstance(_cdy_t117, node__Txt):
        return 'Txt'
    elif isinstance(_cdy_t117, node__IntLit):
        return 'IntLit'
    elif isinstance(_cdy_t117, node__LongLit):
        return 'LongLit'
    elif isinstance(_cdy_t117, node__ByteLit):
        return 'ByteLit'
    elif isinstance(_cdy_t117, node__FloatLit):
        return 'FloatLit'
    elif isinstance(_cdy_t117, node__DoubleLit):
        return 'DoubleLit'
    elif isinstance(_cdy_t117, node__CharLit):
        return 'CharLit'
    elif isinstance(_cdy_t117, node__BoolLit):
        return 'BoolLit'
    else:
        return cdy_rt.primitives.fail('quo: not a literal')

def core__head_name(form: node__Node) -> str:
    return node__name(core__first_item(form))

def core__quasi_form(form: node__Node, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    head = core__head_name(form)
    here = core__at_pos(scope, node__pos(form))
    if (head == 'unq'):
        return core__unq_arg(form, here, n)
    elif (head == 'unq-sp'):
        return cdy_rt.primitives.fail(core__located(here, 'unq-sp: only inside a list in quasi'))
    elif (head == 'quasi'):
        return cdy_rt.primitives.fail(core__located(here, "quasi: a quasi inside a quasi isn't supported yet"))
    elif core__is_list_form(form):
        return core__quasi_list(node__items(form), here, n)
    else:
        return (core__quoted(core__hygienic(form, scope)), n)

def core__hygienic(form: node__Node, scope: core__Scope) -> node__Node:
    _cdy_t118: object = form
    if isinstance(_cdy_t118, node__Sym):
        name = _cdy_t118.name
        pos = _cdy_t118.pos
        names = scope.names
        if core__names_own(name, names):
            return core__module_name(form, cdy_rt.kernel.table_at(names, name), scope)
        elif (core__is_everyones(name, scope.builtins) and (not cdy_rt.kernel.table_has(scope.macros, name))):
            return node__Sym(('system.' + name), pos, ())
        else:
            return form
    else:
        return form

def core__names_own(name: str, names: cdy_rt.kernel.Table[str, core__Entry]) -> bool:
    _cdy_t121 = cdy_rt.kernel.table_has(names, name)
    if _cdy_t121:
        _cdy_t120: object = cdy_rt.kernel.table_at(names, name)
        if isinstance(_cdy_t120, core__Unlisted):
            _cdy_t119 = False
        elif isinstance(_cdy_t120, core__Elsewhere):
            _cdy_t119 = False
        else:
            _cdy_t119 = True
        _cdy_t121 = _cdy_t119
    return _cdy_t121

def core__module_name(form: node__Node, e: core__Entry, scope: core__Scope) -> node__Node:
    m = core__entry_module(e)
    name = node__name(form)
    pos = node__pos(form)
    if core__is_prelude_name(e):
        return node__Sym(('prelude.' + name), pos, ())
    elif ((scope.helpers != '') and (m == scope.helpers)):
        return cdy_rt.primitives.fail((form__pos_text(pos) + name + ': a helper of ' + m + ", which runs only while translating, can't be in a template; unquote its result"))
    elif cdy_rt.kernel.table_has(scope.marks, m):
        return node__Sym(('__' + (m + ('.' + core__entry_name(e)))), pos, ())
    else:
        return form

def core__is_prelude_name(e: core__Entry) -> bool:
    _cdy_t122: object = e
    if isinstance(_cdy_t122, core__Value):
        m = _cdy_t122.module
        return (m == core__PRELUDE)
    elif isinstance(_cdy_t122, core__Record):
        _cdy_m_403 = _cdy_t122.module
        return (_cdy_m_403 == core__PRELUDE)
    elif isinstance(_cdy_t122, core__Sum):
        _cdy_m_404 = _cdy_t122.module
        return (_cdy_m_404 == core__PRELUDE)
    elif isinstance(_cdy_t122, core__VariantOf):
        _cdy_m_405 = _cdy_t122.module
        return (_cdy_m_405 == core__PRELUDE)
    else:
        return False
core__PRELUDE: str = 'prelude'

def core__unq_arg(form: node__Node, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    items = node__items(form)
    if (len(items) != 2):
        return cdy_rt.primitives.fail(core__located(scope, (core__head_name(form) + ': expected (' + core__head_name(form) + ' expr)')))
    else:
        return core__analyse_expr(cdy_rt.primitives.at(items, 1), scope, n)

def core__quasi_list(items: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t123 = core__quasi_parts(items, scope, n, (), ())
    parts = _cdy_t123[0]
    n1 = _cdy_t123[1]
    here = scope.here
    return (core__Call(core__Global(core__FORM, 'Lst', form__NOWHERE, core__ANY), (core__join_parts(parts, here), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), here, core__ANY), n1)

def core__quasi_parts(items: tuple[node__Node, ...], scope: core__Scope, n: int, run: tuple[core__Expr, ...], parts: tuple[core__Expr, ...]) -> tuple[tuple[core__Expr, ...], int]:
    while True:
        if (len(items) == 0):
            return (core__close_run(run, parts, scope.here), n)
        else:
            item = cdy_rt.primitives.at(items, 0)
            if (core__head_name(item) == 'unq-sp'):
                _cdy_t124 = core__unq_arg(item, core__at_pos(scope, node__pos(item)), n)
                e = _cdy_t124[0]
                n1 = _cdy_t124[1]
                items, n, run, parts = (cdy_rt.primitives.list_drop(1, items), n1, (), (core__close_run(run, parts, scope.here) + (e,)))
                continue
            else:
                _cdy_t125 = core__quasi_form(item, scope, n)
                _cdy_e_424 = _cdy_t125[0]
                _cdy_n1_425 = _cdy_t125[1]
                items, n, run = (cdy_rt.primitives.list_drop(1, items), _cdy_n1_425, (run + (_cdy_e_424,)))
                continue

def core__close_run(run: tuple[core__Expr, ...], parts: tuple[core__Expr, ...], pos: form__Pos) -> tuple[core__Expr, ...]:
    if (len(run) == 0):
        return parts
    else:
        return (parts + (core__ListOf(run, pos, core__ANY),))

def core__join_parts(parts: tuple[core__Expr, ...], pos: form__Pos) -> core__Expr:
    if (len(parts) == 0):
        return core__Prim('empty-list', pos, core__ANY)
    elif (len(parts) == 1):
        return cdy_rt.primitives.at(parts, 0)
    else:
        return core__Call(core__Prim('++', pos, core__ANY), parts, pos, core__ANY)

def core__is_lower(name: str) -> bool:
    return ((len(name) > 0) and (cdy_rt.primitives.substring(name, 0, 1) >= 'a') and (cdy_rt.primitives.substring(name, 0, 1) <= 'z'))

def core__analyse_type(form: node__Node) -> core__CType:
    _cdy_t126: object = form
    if isinstance(_cdy_t126, node__Sym):
        name = _cdy_t126.name
        if (core__is_lower(name) and (not core__has_dot(name))):
            return core__TVar(name)
        else:
            return core__TCon(core__SYSTEM, name, ())
    elif isinstance(_cdy_t126, node__Group):
        items = _cdy_t126.items
        if (len(items) == 0):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'bad type ()'))
        elif (node__name(cdy_rt.primitives.at(items, 0)) == 'Fn'):
            if (len(items) == 3):
                return core__TFn(tuple(cdy_rt.primitives.list_map(core__analyse_type, node__items(cdy_rt.primitives.at(items, 1)))), core__analyse_type(cdy_rt.primitives.at(items, 2)))
            else:
                return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'bad function type: expected (Fn (Arg+) Ret)'))
        elif (node__name(cdy_rt.primitives.at(items, 0)) == 'Rest'):
            if (len(items) == 2):
                return core__TCon(core__SYSTEM, 'Rest', (core__analyse_type(cdy_rt.primitives.at(items, 1)),))
            else:
                return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'bad rest type: expected (Rest Type)'))
        else:
            return core__TCon(core__SYSTEM, node__name(cdy_rt.primitives.at(items, 0)), tuple(cdy_rt.primitives.list_map(core__analyse_type, cdy_rt.primitives.list_drop(1, items))))
    else:
        return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'bad type'))
core__CONSTRAINTS: cdy_rt.kernel.Table[str, tuple[str, ...]] = cdy_rt.kernel.table_from(tuple((('number', ('Int', 'Long', 'Byte', 'Float', 'Double')), ('integer', ('Int', 'Long', 'Byte')), ('float', ('Float', 'Double')), ('comparable', ('Int', 'Long', 'Byte', 'Float', 'Double', 'String', 'Char')), ('appendable', ('String', 'List')), ('equatable', ()))))

def core__constraint_of(name: str) -> str:
    parts = cdy_rt.primitives.split(name, ':')
    if ((len(parts) == 2) and cdy_rt.kernel.table_has(core__CONSTRAINTS, cdy_rt.primitives.at(parts, 1))):
        return cdy_rt.primitives.at(parts, 1)
    else:
        return ''

def core__within(a: str, b: str) -> bool:
    if (b == 'equatable'):
        return (a != 'appendable')
    elif (a == 'equatable'):
        return False
    else:
        return cdy_rt.primitives.list_all((lambda x: cdy_rt.primitives.list_contains(x, cdy_rt.kernel.table_at(core__CONSTRAINTS, b))), cdy_rt.kernel.table_at(core__CONSTRAINTS, a))
core__IFACE_CONSTRAINTS: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.table_from(tuple((('Number', 'number'), ('Integer', 'integer'), ('Floating', 'float'), ('Comparable', 'comparable'), ('Appendable', 'appendable'), ('Equatable', 'equatable'))))

def core__tvar_base(name: str) -> str:
    return cdy_rt.primitives.at(cdy_rt.primitives.split(name, ':'), 0)

def core__with_constraints(t: core__CType, cs: tuple[tuple[str, str], ...], what: str) -> core__CType:
    def _cdy_t128(acc: tuple[str, ...], c: tuple[str, str]) -> tuple[str, ...]:
        _cdy_t127 = c
        _c = _cdy_t127[0]
        v = _cdy_t127[1]
        if cdy_rt.primitives.list_contains(v, acc):
            return acc
        else:
            return (acc + (v,))
    vars_ = cdy_rt.primitives.list_fold(_cdy_t128, core__NO_NAMES, cs)
    def _cdy_t133(acc: cdy_rt.kernel.Table[str, str], v: str) -> cdy_rt.kernel.Table[str, str]:
        def _cdy_t130(c: tuple[str, str]) -> str:
            _cdy_t129 = c
            k = _cdy_t129[0]
            _v = _cdy_t129[1]
            return k
        def _cdy_t132(c: tuple[str, str]) -> bool:
            _cdy_t131 = c
            _k = _cdy_t131[0]
            v2 = _cdy_t131[1]
            return (v2 == v)
        mine = cdy_rt.primitives.list_map(_cdy_t130, cdy_rt.primitives.list_filter(_cdy_t132, cs))
        narrow = cdy_rt.primitives.list_filter((lambda k: cdy_rt.primitives.list_all((lambda o: core__within(k, o)), mine)), mine)
        if (len(narrow) == 0):
            return cdy_rt.primitives.fail((what + ': ' + v + " can't be both " + cdy_rt.primitives.at(mine, 0) + ' and ' + cdy_rt.primitives.at(mine, 1)))
        else:
            return cdy_rt.kernel.table_set(acc, v, (v + ':' + cdy_rt.primitives.at(narrow, 0)))
    renames = cdy_rt.primitives.list_fold(_cdy_t133, core__NO_RENAMES, vars_)
    return core__rename_tvars(t, renames)
core__NO_RENAMES: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.TABLE_EMPTY

def core__rename_tvars(t: core__CType, names: cdy_rt.kernel.Table[str, str]) -> core__CType:
    _cdy_t134: object = t
    if isinstance(_cdy_t134, core__TVar):
        v = _cdy_t134.name
        if cdy_rt.kernel.table_has(names, v):
            return core__TVar(cdy_rt.kernel.table_at(names, v))
        else:
            return t
    elif isinstance(_cdy_t134, core__TCon):
        m = _cdy_t134.module
        n = _cdy_t134.name
        args = _cdy_t134.args
        return core__TCon(m, n, cdy_rt.primitives.list_map((lambda a: core__rename_tvars(a, names)), args))
    else:
        assert isinstance(_cdy_t134, core__TFn)
        ps = _cdy_t134.params
        r = _cdy_t134.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: core__rename_tvars(p, names)), ps), core__rename_tvars(r, names))

class core__Prog(_cdy_NamedTuple):
    out: tuple[core__Top, ...]
    sigs: cdy_rt.kernel.Table[str, core__CType]
    n: int
    defs: cdy_rt.kernel.Table[str, bool]
    defined: cdy_rt.kernel.Table[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Prog, 'Prog', (), (('List', 'core.Top'), ('table.Table', 'String', 'core.CType'), 'Int', ('table.Table', 'String', 'Bool'), ('table.Table', 'String', 'Bool')))

def core__top_names(forms: tuple[node__Node, ...]) -> cdy_rt.kernel.Table[str, bool]:
    def _cdy_t135(acc: cdy_rt.kernel.Table[str, bool], form: node__Node) -> cdy_rt.kernel.Table[str, bool]:
        items = node__items(form)
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            return core__add_name(node__name(cdy_rt.primitives.at(items, 1)), node__pos(cdy_rt.primitives.at(items, 1)), acc)
        elif ((head == 'deft') and core__is_sum_body(cdy_rt.primitives.list_drop(2, items))):
            return core__add_names(core__variant_names(cdy_rt.primitives.list_drop(2, items)), node__pos(cdy_rt.primitives.at(items, 1)), cdy_rt.kernel.table_set(core__add_name(core__deft_name(cdy_rt.primitives.at(items, 1)), node__pos(cdy_rt.primitives.at(items, 1)), acc), core__deft_name(cdy_rt.primitives.at(items, 1)), False))
        elif (head == 'deft'):
            return core__add_name(core__deft_name(cdy_rt.primitives.at(items, 1)), node__pos(cdy_rt.primitives.at(items, 1)), acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t135, cdy_rt.kernel.TABLE_EMPTY, forms)

def core__add_name(name: str, pos: form__Pos, acc: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    if cdy_rt.kernel.table_has(acc, name):
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('defined more than once: ' + name)))
    else:
        return cdy_rt.kernel.table_set(acc, name, True)

def core__add_names(names: tuple[str, ...], pos: form__Pos, start: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, name: core__add_name(name, pos, acc)), start, names)

def core__is_sum_body(body: tuple[node__Node, ...]) -> bool:
    return ((len(body) > 0) and core__all_variant_forms(body))

def core__all_variant_forms(body: tuple[node__Node, ...]) -> bool:
    while True:
        if (len(body) == 0):
            return True
        elif (node__name(core__first_item(cdy_rt.primitives.at(body, 0))) == ''):
            return False
        else:
            body = cdy_rt.primitives.list_drop(1, body)
            continue

def core__first_item(form: node__Node) -> node__Node:
    items = node__items(form)
    if (len(items) == 0):
        return node__Group((), form__NOWHERE, (), ())
    else:
        return cdy_rt.primitives.at(items, 0)

def core__variant_names(body: tuple[node__Node, ...]) -> tuple[str, ...]:
    return tuple(cdy_rt.primitives.list_map((lambda v: node__name(core__first_item(v))), body))

def core__field_names(fields: tuple[node__Node, ...]) -> tuple[str, ...]:
    return tuple(cdy_rt.primitives.list_map((lambda field: node__name(core__first_item(field))), fields))

def core__deft_name(form: node__Node) -> str:
    _cdy_t136: object = form
    if isinstance(_cdy_t136, node__Group):
        items = _cdy_t136.items
        if (len(items) == 0):
            return ''
        else:
            return node__name(cdy_rt.primitives.at(items, 0))
    else:
        return node__name(form)

class core__Special(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Special, 'Special', (), ())

class core__Typed(_cdy_NamedTuple):
    type_: core__CType
    module: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Typed, 'Typed', (), ('core.CType', 'String'))

class core__BType(_cdy_NamedTuple):
    arity: int
    equatable: bool
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__BType, 'BType', (), ('Int', 'Bool'))

class core__BIface(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__BIface, 'BIface', (), ())
type core__Builtin = core__Special | core__Typed | core__BType | core__BIface

def core__is_everyones(name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> bool:
    _cdy_t139 = cdy_rt.kernel.table_has(builtins, name)
    if _cdy_t139:
        _cdy_t138: object = cdy_rt.kernel.table_at(builtins, name)
        if isinstance(_cdy_t138, core__Typed):
            m = _cdy_t138.module
            _cdy_t137 = (m == 'system')
        else:
            _cdy_t137 = False
        _cdy_t139 = _cdy_t137
    return _cdy_t139

def core__declaring_module(name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> str:
    def _cdy_t141(_cdy_key_500: str) -> str:
        _cdy_t140: object = cdy_rt.kernel.table_at(builtins, _cdy_key_500)
        if isinstance(_cdy_t140, core__Typed):
            m = _cdy_t140.module
            return m
        elif isinstance(_cdy_t140, core__BType):
            if core__has_dot(_cdy_key_500):
                return cdy_rt.primitives.at(cdy_rt.primitives.split(_cdy_key_500, '.'), 0)
            else:
                return core__SYSTEM
        else:
            return core__SYSTEM
    owner = _cdy_t141
    found = prelude__find((lambda _cdy_key_503: ((owner(_cdy_key_503) != core__SYSTEM) and (_cdy_key_503 == core__global_key(owner(_cdy_key_503), name)))), tuple(cdy_rt.kernel.table_keys(builtins)))
    _cdy_t142 = found
    if isinstance(_cdy_t142, prelude__Some):
        key: str = _cdy_t142.v
        return owner(key)
    elif isinstance(_cdy_t142, prelude__None):
        return ''

def core__is_builtin_type(name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> bool:
    _cdy_t145 = cdy_rt.kernel.table_has(builtins, name)
    if _cdy_t145:
        _cdy_t144: object = cdy_rt.kernel.table_at(builtins, name)
        if isinstance(_cdy_t144, core__BType):
            _cdy_t143 = True
        else:
            _cdy_t143 = False
        _cdy_t145 = _cdy_t143
    return _cdy_t145

def core__is_special(name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> bool:
    _cdy_t148 = cdy_rt.kernel.table_has(builtins, name)
    if _cdy_t148:
        _cdy_t147: object = cdy_rt.kernel.table_at(builtins, name)
        if isinstance(_cdy_t147, core__Special):
            _cdy_t146 = True
        else:
            _cdy_t146 = False
        _cdy_t148 = _cdy_t146
    return _cdy_t148

def core__read_builtins(decls: tuple[node__Node, ...], files: tuple[tuple[str, tuple[node__Node, ...]], ...], spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    def _cdy_t150(acc: cdy_rt.kernel.Table[str, core__Builtin], file: tuple[str, tuple[node__Node, ...]]) -> cdy_rt.kernel.Table[str, core__Builtin]:
        _cdy_t149 = file
        name = _cdy_t149[0]
        forms = _cdy_t149[1]
        return core__read_sigs(name, forms, spellings, acc)
    builtins = cdy_rt.primitives.list_fold(_cdy_t150, core__read_decls(decls, spellings), files)
    _cdy_t153 = tuple(cdy_rt.kernel.table_keys(spellings))
    def _cdy_t152(f: tuple[str, tuple[node__Node, ...]]) -> str:
        _cdy_t151 = f
        name = _cdy_t151[0]
        return name
    checked = core__all_declared(_cdy_t153, builtins, cdy_rt.primitives.list_map(_cdy_t152, files))
    return builtins

def core__spelling_py(spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.kernel.table_has(spellings, name):
        _cdy_t154 = cdy_rt.kernel.table_at(spellings, name)
        py = _cdy_t154[0]
        _kind = _cdy_t154[1]
        _value = _cdy_t154[2]
        return py
    else:
        return ''

def core__spelling_kind(spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.kernel.table_has(spellings, name):
        _cdy_t155 = cdy_rt.kernel.table_at(spellings, name)
        _py = _cdy_t155[0]
        kind = _cdy_t155[1]
        _value = _cdy_t155[2]
        return kind
    else:
        return ''

def core__spelling_value(spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.kernel.table_has(spellings, name):
        _cdy_t156 = cdy_rt.kernel.table_at(spellings, name)
        _py = _cdy_t156[0]
        _kind = _cdy_t156[1]
        value = _cdy_t156[2]
        return value
    else:
        return ''
core__SPECIAL_KINDS: tuple[str, ...] = ('',)
core__TYPED_KINDS: tuple[str, ...] = ('call', 'value', 'index')
core__OPERATOR_KINDS: tuple[str, ...] = ('binop', 'compare', 'boolop', 'unary')
core__TYPE_KINDS: tuple[str, ...] = ('type',)

def core__read_decls(forms: tuple[node__Node, ...], spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    def _cdy_t158(acc: cdy_rt.kernel.Table[str, core__Builtin], form: node__Node) -> cdy_rt.kernel.Table[str, core__Builtin]:
        items = node__items(form)
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        name = (node__name(cdy_rt.primitives.at(items, 1)) if (len(items) > 1) else '')
        where = form__pos_text(node__pos(form))
        decl = (('', core__Special()) if (name == '') else (('special', core__Special()) if ((head == 'special') and (len(items) == 2)) else (('special', core__Special()) if ((head == 'special') and (len(items) == 3) and core__shape_read(cdy_rt.primitives.at(items, 2), where)) else ('', core__Special()))))
        _cdy_t157 = decl
        class_ = _cdy_t157[0]
        kind = _cdy_t157[1]
        if (class_ == ''):
            return cdy_rt.primitives.fail((where + 'special.cdy: expected (special name) or (special name shape)'))
        elif cdy_rt.kernel.table_has(acc, name):
            return cdy_rt.primitives.fail((where + 'special.cdy: ' + name + ' is declared more than once'))
        elif (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, name), core__kinds_of(class_))):
            return cdy_rt.primitives.fail(((where + 'special.cdy: ' + name + " is a special form, so spelling.py can't spell it") if (class_ == 'special') else (where + 'special.cdy: ' + name + ' has no ' + class_ + ' entry in spelling.py')))
        else:
            return cdy_rt.kernel.table_set(acc, name, kind)
    return cdy_rt.primitives.list_fold(_cdy_t158, cdy_rt.kernel.TABLE_EMPTY, forms)

def core__shape_read(form: node__Node, where: str) -> bool:
    return (len(syntax__read_shape(form, where)) >= 0)

def core__kinds_of(class_: str) -> tuple[str, ...]:
    if (class_ == 'special'):
        return core__SPECIAL_KINDS
    else:
        return core__TYPED_KINDS

def core__read_sigs(file: str, all_: tuple[node__Node, ...], spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]], start: cdy_rt.kernel.Table[str, core__Builtin]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    def _cdy_t159(acc: cdy_rt.kernel.Table[str, core__Builtin], form: node__Node) -> cdy_rt.kernel.Table[str, core__Builtin]:
        items = node__items(form)
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        name = (node__name(cdy_rt.primitives.at(items, 1)) if (cdy_rt.primitives.list_contains(len(items), (3, 4)) and (head == 'sig')) else '')
        key = core__builtin_key(cdy_rt.primitives.path_stem(file), name)
        where = (form__pos_text(node__pos(form)) + file)
        if ((head == 'deft') and (file == 'system.cdy')):
            return core__read_type(form, items, where, spellings, '', acc)
        elif ((head == 'interface') and (file == 'system.cdy')):
            return core__read_iface(items, where, acc)
        elif (head == 'deft'):
            return core__read_type(form, items, where, spellings, cdy_rt.primitives.path_stem(file), acc)
        elif ((head == 'instance') and (file != 'system.cdy')):
            return core__read_equatable(form, items, where, cdy_rt.primitives.path_stem(file), acc)
        elif ((name == '') and (file == 'system.cdy')):
            return cdy_rt.primitives.fail((where + ': expected (sig name Type) or (deft Name)'))
        elif (name == ''):
            return cdy_rt.primitives.fail((where + ': expected (sig name Type)'))
        elif cdy_rt.kernel.table_has(acc, key):
            return cdy_rt.primitives.fail((where + ': ' + name + ' is already declared'))
        elif ((not cdy_rt.primitives.list_contains(key, core__ELABORATED)) and (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, key), (core__TYPED_KINDS + core__OPERATOR_KINDS)))):
            return cdy_rt.primitives.fail((where + ': ' + key + ' has no Python mapping in spelling.py'))
        elif (len(items) == 4):
            return cdy_rt.kernel.table_set(acc, key, core__Typed(core__own_types(core__builtin_where(core__analyse_type(cdy_rt.primitives.at(items, 2)), cdy_rt.primitives.at(items, 3), where, acc), cdy_rt.primitives.path_stem(file), acc), cdy_rt.primitives.path_stem(file)))
        else:
            return cdy_rt.kernel.table_set(acc, key, core__Typed(core__own_types(core__analyse_type(cdy_rt.primitives.at(items, 2)), cdy_rt.primitives.path_stem(file), acc), cdy_rt.primitives.path_stem(file)))
    return cdy_rt.primitives.list_fold(_cdy_t159, start, (all_ if (file == 'system.cdy') else core__declarations(all_)))

def core__declarations(forms: tuple[node__Node, ...]) -> tuple[node__Node, ...]:
    defined = core__def_names(forms)
    return cdy_rt.primitives.list_filter((lambda form: core__is_declaration_form(form, defined)), forms)

def core__definitions(forms: tuple[node__Node, ...]) -> tuple[node__Node, ...]:
    defined = core__def_names(forms)
    return cdy_rt.primitives.list_filter((lambda form: (not core__is_declaration_form(form, defined))), forms)

def core__is_declaration_form(form: node__Node, defined: cdy_rt.kernel.Table[str, bool]) -> bool:
    items = node__items(form)
    head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    if (head == 'sig'):
        return (not (cdy_rt.primitives.list_contains(len(items), (3, 4)) and cdy_rt.kernel.table_has(defined, node__name(cdy_rt.primitives.at(items, 1)))))
    elif (head == 'deft'):
        return (len(items) == 2)
    elif (head == 'instance'):
        return (len(items) == 2)
    else:
        return False

def core__own_types(t: core__CType, stem: str, acc: cdy_rt.kernel.Table[str, core__Builtin]) -> core__CType:
    _cdy_t160: object = t
    if isinstance(_cdy_t160, core__TCon):
        m = _cdy_t160.module
        n = _cdy_t160.name
        args = _cdy_t160.args
        key = core__builtin_key(stem, n)
        own = ((m == core__SYSTEM) and (stem != core__SYSTEM) and core__is_builtin_type(key, acc))
        parts = cdy_rt.primitives.split(n, '.')
        other = ((m == core__SYSTEM) and core__has_dot(n) and (len(parts) == 2))
        owned_args = cdy_rt.primitives.list_map((lambda a: core__own_types(a, stem, acc)), args)
        if other:
            return core__TCon(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), owned_args)
        else:
            return core__TCon((stem if own else m), n, owned_args)
    elif isinstance(_cdy_t160, core__TFn):
        ps = _cdy_t160.params
        r = _cdy_t160.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: core__own_types(p, stem, acc)), ps), core__own_types(r, stem, acc))
    else:
        return t

def core__is_host_type(module: str, name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> bool:
    return ((module != core__SYSTEM) and core__is_builtin_type(core__global_key(module, name), builtins))

def core__is_equatable_host(module: str, name: str, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> bool:
    key = core__global_key(module, name)
    _cdy_t163 = cdy_rt.kernel.table_has(builtins, key)
    if _cdy_t163:
        _cdy_t162: object = cdy_rt.kernel.table_at(builtins, key)
        if isinstance(_cdy_t162, core__BType):
            eq = _cdy_t162.equatable
            _cdy_t161 = eq
        else:
            _cdy_t161 = False
        _cdy_t163 = _cdy_t161
    return _cdy_t163

def core__read_equatable(form: node__Node, items: tuple[node__Node, ...], where: str, stem: str, acc: cdy_rt.kernel.Table[str, core__Builtin]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    pred = (node__items(cdy_rt.primitives.at(items, 1)) if (len(items) == 2) else ())
    target = (cdy_rt.primitives.at(pred, 1) if (len(pred) == 2) else form)
    _cdy_t165: object = target
    if isinstance(_cdy_t165, node__Group):
        xs = _cdy_t165.items
        _cdy_t164 = (node__name(cdy_rt.primitives.at(xs, 0)) if (len(xs) > 0) else '')
    else:
        _cdy_t164 = node__name(target)
    name = _cdy_t164
    key = core__global_key(stem, name)
    if ((len(pred) != 2) or (node__name(cdy_rt.primitives.at(pred, 0)) != 'Equatable') or (name == '')):
        return cdy_rt.primitives.fail((where + ': expected (instance (Equatable (Name a ...))), a host type given ='))
    elif (not (cdy_rt.kernel.table_has(acc, key) and core__is_builtin_type(key, acc))):
        return cdy_rt.primitives.fail((where + ': ' + name + " isn't a host type this module declares above"))
    else:
        _cdy_t166: object = cdy_rt.kernel.table_at(acc, key)
        if isinstance(_cdy_t166, core__BType):
            n = _cdy_t166.arity
            return cdy_rt.kernel.table_set(acc, key, core__BType(n, True))
        else:
            return acc

def core__read_type(form: node__Node, items: tuple[node__Node, ...], where: str, spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]], stem: str, acc: cdy_rt.kernel.Table[str, core__Builtin]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    header = (cdy_rt.primitives.at(items, 1) if (len(items) == 2) else form)
    _cdy_t168: object = header
    if isinstance(_cdy_t168, node__Group):
        xs = _cdy_t168.items
        _cdy_t167 = xs
    elif isinstance(_cdy_t168, node__Sym):
        _cdy_t167 = tuple((header,))
    else:
        _cdy_t167 = ()
    parts = _cdy_t167
    name = (node__name(cdy_rt.primitives.at(parts, 0)) if (len(parts) > 0) else '')
    key = (name if (stem == '') else core__global_key(stem, name))
    tvars = (cdy_rt.primitives.list_drop(1, parts) if (len(parts) > 0) else ())
    if ((name == '') or core__is_lower(name) or (not core__all_lower(tvars))):
        return cdy_rt.primitives.fail((where + ': expected (deft Name) or (deft (Name a ...))'))
    elif cdy_rt.kernel.table_has(acc, key):
        return cdy_rt.primitives.fail((where + ': ' + name + ' is already declared'))
    elif (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, key), core__TYPE_KINDS)):
        return cdy_rt.primitives.fail((where + ': ' + key + ' has no Python type in spelling.py'))
    else:
        return cdy_rt.kernel.table_set(acc, key, core__BType(len(tvars), False))

def core__read_iface(items: tuple[node__Node, ...], where: str, acc: cdy_rt.kernel.Table[str, core__Builtin]) -> cdy_rt.kernel.Table[str, core__Builtin]:
    head = (node__items(cdy_rt.primitives.at(items, 1)) if (len(items) == 2) else ())
    name = (node__name(cdy_rt.primitives.at(head, 0)) if (len(head) == 2) else '')
    if (not cdy_rt.kernel.table_has(core__IFACE_CONSTRAINTS, name)):
        return cdy_rt.primitives.fail((where + ': expected (interface (Name a)), a built-in interface'))
    elif cdy_rt.kernel.table_has(acc, name):
        return cdy_rt.primitives.fail((where + ': ' + name + ' is already declared'))
    else:
        return cdy_rt.kernel.table_set(acc, name, core__BIface())

def core__builtin_where(t: core__CType, form: node__Node, where: str, acc: cdy_rt.kernel.Table[str, core__Builtin]) -> core__CType:
    items = node__items(form)
    if ((len(items) > 1) and (node__name(cdy_rt.primitives.at(items, 0)) == 'where')):
        def _cdy_t169(p: node__Node) -> tuple[str, str]:
            ps = node__items(p)
            iface = (node__name(cdy_rt.primitives.at(ps, 0)) if (len(ps) == 2) else '')
            if (cdy_rt.kernel.table_has(core__IFACE_CONSTRAINTS, iface) and cdy_rt.kernel.table_has(acc, iface)):
                return (cdy_rt.kernel.table_at(core__IFACE_CONSTRAINTS, iface), node__name(cdy_rt.primitives.at(ps, 1)))
            else:
                return cdy_rt.primitives.fail((where + ": a built-in's where names built-in interfaces declared above it"))
        _cdy_t170 = cdy_rt.primitives.list_map(_cdy_t169, cdy_rt.primitives.list_drop(1, items))
    else:
        _cdy_t170 = cdy_rt.primitives.fail((where + ': expected (sig name Type (where (Interface a) ...))'))
    cs = _cdy_t170
    return core__with_constraints(t, tuple(cs), where)

def core__all_lower(forms: tuple[node__Node, ...]) -> bool:
    while True:
        if (len(forms) == 0):
            return True
        elif (not core__is_lower(node__name(cdy_rt.primitives.at(forms, 0)))):
            return False
        else:
            forms = cdy_rt.primitives.list_drop(1, forms)
            continue
core__ELABORATED: tuple[str, ...] = ('zero', 'one')

def core__all_declared(names: tuple[str, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin], files: tuple[str, ...]) -> bool:
    while True:
        if (len(names) == 0):
            return True
        elif (not cdy_rt.kernel.table_has(builtins, cdy_rt.primitives.at(names, 0))):
            return cdy_rt.primitives.fail(('spelling.py: ' + cdy_rt.primitives.at(names, 0) + ' is declared in none of special.cdy, ' + cdy_rt.primitives.join(files, ', ')))
        else:
            names = prelude__rest(names)
            continue

class core__Exports(_cdy_NamedTuple):
    stem: str
    names: cdy_rt.kernel.Table[str, core__Entry]
    privates: cdy_rt.kernel.Table[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Exports, 'Exports', (), ('String', ('table.Table', 'String', 'core.Entry'), ('table.Table', 'String', 'Bool')))

def core__module_exports(forms: tuple[node__Node, ...], stem: str) -> core__Exports:
    names = core__module_names(forms, stem)
    return core__Exports(stem, names, core__private_names(forms, names, cdy_rt.kernel.TABLE_EMPTY))

def core__declared_exports(forms: tuple[node__Node, ...], stem: str) -> core__Exports:
    return core__Exports(stem, core__declared_names(core__declarations(forms), stem, cdy_rt.kernel.TABLE_EMPTY), cdy_rt.kernel.TABLE_EMPTY)

def core__with_declared(own: core__Exports, forms: tuple[node__Node, ...], stem: str) -> core__Exports:
    return own._replace(names=core__declared_names(core__declarations(forms), stem, own.names))

def core__declared_names(forms: tuple[node__Node, ...], stem: str, start: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    def _cdy_t171(acc: cdy_rt.kernel.Table[str, core__Entry], form: node__Node) -> cdy_rt.kernel.Table[str, core__Entry]:
        name = core__declared_name_of(cdy_rt.primitives.at(node__items(form), 1))
        return cdy_rt.kernel.table_set(acc, name, core__Declared(stem, name))
    return cdy_rt.primitives.list_fold(_cdy_t171, start, cdy_rt.primitives.list_filter((lambda form: (node__name(cdy_rt.primitives.at(node__items(form), 0)) != 'instance')), forms))

def core__declared_name_of(form: node__Node) -> str:
    _cdy_t172: object = form
    if isinstance(_cdy_t172, node__Group):
        items = _cdy_t172.items
        if (len(items) > 0):
            return node__name(cdy_rt.primitives.at(items, 0))
        else:
            return ''
    else:
        return node__name(form)

def core__private_names(forms: tuple[node__Node, ...], names: cdy_rt.kernel.Table[str, core__Entry], start: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    def _cdy_t173(acc: cdy_rt.kernel.Table[str, bool], form: node__Node) -> cdy_rt.kernel.Table[str, bool]:
        items = node__items(form)
        if ((len(items) > 0) and (node__name(cdy_rt.primitives.at(items, 0)) == 'private')):
            return cdy_rt.primitives.list_fold((lambda acc1, item: core__add_private(item, names, acc1)), acc, cdy_rt.primitives.list_drop(1, items))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t173, start, forms)

def core__add_private(item: node__Node, names: cdy_rt.kernel.Table[str, core__Entry], acc: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    name = node__name(item)
    where = form__pos_text(node__pos(item))
    if (name == ''):
        return cdy_rt.primitives.fail((where + 'private: expected (private name ...)'))
    elif (not cdy_rt.kernel.table_has(names, name)):
        return cdy_rt.primitives.fail((where + 'private: ' + name + " isn't defined in this file"))
    elif cdy_rt.kernel.table_has(acc, name):
        return cdy_rt.primitives.fail((where + 'private: ' + name + ' is listed twice'))
    else:
        _cdy_t174: object = cdy_rt.kernel.table_at(names, name)
        if isinstance(_cdy_t174, core__VariantOf):
            sum_ = _cdy_t174.sum_
            return cdy_rt.primitives.fail((where + 'private: ' + name + ' is a variant, private only with its type: (private ' + sum_ + ')'))
        elif isinstance(_cdy_t174, core__Sum):
            variants = _cdy_t174.variants
            return cdy_rt.primitives.list_fold((lambda a, v: cdy_rt.kernel.table_set(a, v, True)), cdy_rt.kernel.table_set(acc, name, True), variants)
        else:
            return cdy_rt.kernel.table_set(acc, name, True)

def core__module_names(forms: tuple[node__Node, ...], stem: str) -> cdy_rt.kernel.Table[str, core__Entry]:
    def _cdy_t175(acc: cdy_rt.kernel.Table[str, core__Entry], form: node__Node) -> cdy_rt.kernel.Table[str, core__Entry]:
        items = node__items(form)
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            name = node__name(cdy_rt.primitives.at(items, 1))
            return core__add_entry(name, node__pos(cdy_rt.primitives.at(items, 1)), core__Value(stem, name), acc)
        elif (head == 'deft'):
            return core__add_deft(items, stem, acc)
        elif (head == 'interface'):
            return core__add_interface(items, stem, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t175, cdy_rt.kernel.TABLE_EMPTY, forms)

def core__add_interface(items: tuple[node__Node, ...], stem: str, acc: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    head = node__items(cdy_rt.primitives.at(items, 1))
    name = (node__name(cdy_rt.primitives.at(head, 0)) if (len(head) == 2) else '')
    tvar = (node__name(cdy_rt.primitives.at(head, 1)) if (len(head) == 2) else '')
    ops = core__interface_ops(cdy_rt.primitives.list_drop(2, items))
    pos = node__pos(cdy_rt.primitives.at(items, 1))
    if (name == ''):
        return acc
    else:
        return cdy_rt.primitives.list_fold((lambda a, op: core__add_entry(op, pos, core__Value(stem, op), a)), core__add_entry(name, pos, core__Interface(stem, name, tvar, ops), acc), ops)

def core__interface_ops(forms: tuple[node__Node, ...]) -> tuple[str, ...]:
    def _cdy_t176(f: node__Node) -> tuple[str, ...]:
        items = node__items(f)
        if ((len(items) == 3) and (node__name(cdy_rt.primitives.at(items, 0)) == 'sig') and (node__name(cdy_rt.primitives.at(items, 1)) != '')):
            return (node__name(cdy_rt.primitives.at(items, 1)),)
        else:
            return ()
    return cdy_rt.primitives.list_concat(tuple(cdy_rt.primitives.list_map(_cdy_t176, forms)))

def core__add_deft(items: tuple[node__Node, ...], stem: str, acc: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    name = core__deft_name(cdy_rt.primitives.at(items, 1))
    pos = node__pos(cdy_rt.primitives.at(items, 1))
    _cdy_t178: object = cdy_rt.primitives.at(items, 1)
    if isinstance(_cdy_t178, node__Group):
        xs = _cdy_t178.items
        _cdy_t177 = cdy_rt.primitives.int_sub(len(xs), 1)
    else:
        _cdy_t177 = 0
    arity = _cdy_t177
    body = cdy_rt.primitives.list_drop(2, items)
    if core__is_sum_body(body):
        def _cdy_t179(acc1: cdy_rt.kernel.Table[str, core__Entry], v: node__Node) -> cdy_rt.kernel.Table[str, core__Entry]:
            v_items = node__items(v)
            vname = node__name(cdy_rt.primitives.at(v_items, 0))
            fields = (core__field_names(node__items(cdy_rt.primitives.at(v_items, 1))) if (len(v_items) == 2) else ())
            return core__add_entry(vname, pos, core__VariantOf(stem, vname, name, fields, core__variant_names(body)), acc1)
        return cdy_rt.primitives.list_fold(_cdy_t179, core__add_entry(name, pos, core__Sum(stem, name, arity, core__variant_names(body)), acc), body)
    else:
        return core__add_entry(name, pos, core__Record(stem, name, arity, core__record_field_names(body)), acc)

def core__record_field_names(body: tuple[node__Node, ...]) -> tuple[str, ...]:
    if (len(body) == 1):
        return core__field_names(node__items(cdy_rt.primitives.at(body, 0)))
    else:
        return ()

def core__add_entry(name: str, pos: form__Pos, e: core__Entry, acc: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    if (core__name_error(name) != ''):
        return cdy_rt.primitives.fail((form__pos_text(pos) + core__name_error(name)))
    elif cdy_rt.kernel.table_has(acc, name):
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('defined more than once: ' + name)))
    else:
        return cdy_rt.kernel.table_set(acc, name, e)

def core__analyse_program(forms: tuple[node__Node, ...], imports: tuple[core__Import, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin], macros: cdy_rt.kernel.Table[str, form__Macro], quoting: bool) -> tuple[core__Top, ...]:
    return core__analyse_module(forms, core__module_exports(forms, ''), imports, cdy_rt.kernel.TABLE_EMPTY, builtins, macros, quoting, '')

class core__Import(_cdy_NamedTuple):
    exports: core__Exports
    pos: form__Pos
    only: prelude__Maybe[tuple[node__Node, ...]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Import, 'Import', (), ('core.Exports', 'form.Pos', ('prelude.Maybe', ('seq.Seq', 'node.Node'))))

def core__analyse_module(forms: tuple[node__Node, ...], own: core__Exports, imports: tuple[core__Import, ...], elsewhere: cdy_rt.kernel.Table[str, str], builtins: cdy_rt.kernel.Table[str, core__Builtin], macros: cdy_rt.kernel.Table[str, form__Macro], quoting: bool, helpers: str) -> tuple[core__Top, ...]:
    names = core__with_own(core__with_imports(imports, core__with_system(builtins, core__elsewhere_entries(elsewhere))), own)
    qualifiers = core__qualifiers_of(imports, cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, core__SYSTEM, True))
    scope = core__Scope(cdy_rt.kernel.TABLE_EMPTY, form__NOWHERE, macros, quoting, names, qualifiers, builtins, core__marks_of(quoting, own, imports, helpers), helpers, own.stem)
    prog = core__analyse_tops(forms, scope, core__Prog((), cdy_rt.kernel.TABLE_EMPTY, 0, core__def_names(forms), cdy_rt.kernel.TABLE_EMPTY))
    return core__rename_tops(prog.out, names)

def core__marks_of(quoting: bool, own: core__Exports, imports: tuple[core__Import, ...], helpers: str) -> cdy_rt.kernel.Table[str, bool]:
    if quoting:
        stem = own.stem
        written = cdy_rt.primitives.list_filter((lambda imp: (imp.pos.line != 0)), imports)
        start = (cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, stem, True) if ((helpers == '') and (stem != '')) else cdy_rt.kernel.TABLE_EMPTY)
        return core__qualifiers_of(written, start)
    else:
        return cdy_rt.kernel.TABLE_EMPTY

def core__qualifiers_of(imports: tuple[core__Import, ...], start: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, imp: cdy_rt.kernel.table_set(acc, imp.exports.stem, True)), start, imports)

def core__with_system(builtins: cdy_rt.kernel.Table[str, core__Builtin], names: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    def _cdy_t180(acc: cdy_rt.kernel.Table[str, core__Entry], name: str) -> cdy_rt.kernel.Table[str, core__Entry]:
        if (core__is_everyones(name, builtins) or core__is_builtin_type(name, builtins)):
            return cdy_rt.kernel.table_set(acc, (core__SYSTEM + ('.' + name)), core__Declared(core__SYSTEM, name))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t180, names, tuple(cdy_rt.kernel.table_keys(builtins)))

def core__elsewhere_entries(elsewhere: cdy_rt.kernel.Table[str, str]) -> cdy_rt.kernel.Table[str, core__Entry]:
    return cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.kernel.table_set(acc, name, core__Elsewhere(cdy_rt.kernel.table_at(elsewhere, name)))), cdy_rt.kernel.TABLE_EMPTY, tuple(cdy_rt.kernel.table_keys(elsewhere)))

def core__with_imports(imports: tuple[core__Import, ...], names: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    return cdy_rt.primitives.list_fold((lambda acc, imp: core__import_names(imp, acc)), names, imports)

def core__import_names(imp: core__Import, start: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    ex = imp.exports
    stem = ex.stem
    listed = core__listed_names(imp)
    qualified = cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.kernel.table_set(acc, (stem + ('.' + name)), (core__Private(stem) if cdy_rt.kernel.table_has(ex.privates, name) else cdy_rt.kernel.table_at(ex.names, name)))), start, tuple(cdy_rt.kernel.table_keys(ex.names)))
    def _cdy_t181(acc: cdy_rt.kernel.Table[str, core__Entry], name: str) -> cdy_rt.kernel.Table[str, core__Entry]:
        if cdy_rt.kernel.table_has(ex.privates, name):
            return core__hidden_entry(name, core__Private(stem), acc)
        elif cdy_rt.primitives.list_contains(name, listed):
            return core__import_entry(name, cdy_rt.kernel.table_at(ex.names, name), stem, acc)
        else:
            return core__hidden_entry(name, core__Unlisted(stem), acc)
    return cdy_rt.primitives.list_fold(_cdy_t181, qualified, tuple(cdy_rt.kernel.table_keys(ex.names)))

def core__listed_names(imp: core__Import) -> tuple[str, ...]:
    ex = imp.exports
    _cdy_t182 = imp.only
    if isinstance(_cdy_t182, prelude__Some):
        forms: tuple[node__Node, ...] = _cdy_t182.v
        def _cdy_t183(acc: tuple[str, ...], form: node__Node) -> tuple[str, ...]:
            name = node__name(form)
            where = form__pos_text(node__pos(form))
            if (not cdy_rt.kernel.table_has(ex.names, name)):
                return cdy_rt.primitives.fail((where + 'import: ' + ex.stem + " doesn't define " + name))
            elif cdy_rt.kernel.table_has(ex.privates, name):
                return cdy_rt.primitives.fail((where + 'import: ' + name + ' is private to ' + ex.stem))
            elif cdy_rt.primitives.list_contains(name, acc):
                return cdy_rt.primitives.fail((where + 'import: ' + name + ' is listed twice'))
            else:
                return (acc + (name,))
        return cdy_rt.primitives.list_fold(_cdy_t183, (), forms)
    elif isinstance(_cdy_t182, prelude__None):
        return cdy_rt.primitives.list_filter((lambda name: (not cdy_rt.kernel.table_has(ex.privates, name))), tuple(cdy_rt.kernel.table_keys(ex.names)))

def core__hidden_entry(name: str, e: core__Entry, acc: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    if cdy_rt.kernel.table_has(acc, name):
        _cdy_t184: object = cdy_rt.kernel.table_at(acc, name)
        if isinstance(_cdy_t184, core__Elsewhere):
            return cdy_rt.kernel.table_set(acc, name, e)
        else:
            return acc
    else:
        return cdy_rt.kernel.table_set(acc, name, e)

def core__import_entry(name: str, e: core__Entry, stem: str, acc: cdy_rt.kernel.Table[str, core__Entry]) -> cdy_rt.kernel.Table[str, core__Entry]:
    if cdy_rt.kernel.table_has(acc, name):
        old = cdy_rt.kernel.table_at(acc, name)
        _cdy_t185: object = old
        if isinstance(_cdy_t185, core__Elsewhere):
            return cdy_rt.kernel.table_set(acc, name, e)
        elif isinstance(_cdy_t185, core__Unlisted):
            return cdy_rt.kernel.table_set(acc, name, e)
        elif isinstance(_cdy_t185, core__Private):
            return cdy_rt.kernel.table_set(acc, name, e)
        elif isinstance(_cdy_t185, core__Clash):
            modules = _cdy_t185.modules
            return cdy_rt.kernel.table_set(acc, name, (old if cdy_rt.primitives.list_contains(stem, modules) else core__Clash((modules + (stem,)))))
        else:
            return cdy_rt.kernel.table_set(acc, name, (e if (core__entry_module(old) == stem) else core__Clash((core__entry_module(old), stem))))
    else:
        return cdy_rt.kernel.table_set(acc, name, e)

def core__with_own(names: cdy_rt.kernel.Table[str, core__Entry], own: core__Exports) -> cdy_rt.kernel.Table[str, core__Entry]:
    return core__put_all(own.names, tuple(cdy_rt.kernel.table_keys(own.names)), names)

def core__put_all[a](m: cdy_rt.kernel.Table[str, a], keys: tuple[str, ...], start: cdy_rt.kernel.Table[str, a]) -> cdy_rt.kernel.Table[str, a]:
    return cdy_rt.primitives.list_fold((lambda acc, key: cdy_rt.kernel.table_set(acc, key, cdy_rt.kernel.table_at(m, key))), start, keys)

def core__elsewhere_names(exports: tuple[core__Exports, ...]) -> cdy_rt.kernel.Table[str, str]:
    def _cdy_t186(acc: cdy_rt.kernel.Table[str, str], ex: core__Exports) -> cdy_rt.kernel.Table[str, str]:
        public = cdy_rt.primitives.list_filter((lambda name: (not cdy_rt.kernel.table_has(ex.privates, name))), tuple(cdy_rt.kernel.table_keys(ex.names)))
        return core__put_all(core__stems_for(public, ex.stem), public, acc)
    return cdy_rt.primitives.list_fold(_cdy_t186, cdy_rt.kernel.TABLE_EMPTY, exports)

def core__stems_for(names: tuple[str, ...], stem: str) -> cdy_rt.kernel.Table[str, str]:
    return cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.kernel.table_set(acc, name, stem)), cdy_rt.kernel.TABLE_EMPTY, names)

def core__rename_tops(tops: tuple[core__Top, ...], names: cdy_rt.kernel.Table[str, core__Entry]) -> tuple[core__Top, ...]:
    return cdy_rt.primitives.list_map((lambda top: core__rename_top(top, names)), tops)

def core__rename_top(top: core__Top, names: cdy_rt.kernel.Table[str, core__Entry]) -> core__Top:
    _cdy_t187: object = top
    if isinstance(_cdy_t187, core__TDeft):
        name = _cdy_t187.name
        tvars = _cdy_t187.tvars
        fields = _cdy_t187.fields
        return core__TDeft(core__top_module(name, names), name, tvars, core__rename_fields(fields, names))
    elif isinstance(_cdy_t187, core__TDeftSum):
        _cdy_name_798 = _cdy_t187.name
        _cdy_tvars_799 = _cdy_t187.tvars
        variants = _cdy_t187.variants
        return core__TDeftSum(core__top_module(_cdy_name_798, names), _cdy_name_798, _cdy_tvars_799, core__rename_variants(variants, names))
    elif isinstance(_cdy_t187, core__TDef):
        _cdy_name_801 = _cdy_t187.name
        init = _cdy_t187.init
        t = _cdy_t187.t
        pos = _cdy_t187.pos
        return core__TDef(core__top_module(_cdy_name_801, names), _cdy_name_801, init, core__rename_type(t, names), pos)
    elif isinstance(_cdy_t187, core__TDefn):
        _cdy_name_805 = _cdy_t187.name
        params = _cdy_t187.params
        body = _cdy_t187.body
        _cdy_t_808 = _cdy_t187.t
        _cdy_pos_809 = _cdy_t187.pos
        return core__TDefn(core__top_module(_cdy_name_805, names), _cdy_name_805, params, body, core__rename_type(_cdy_t_808, names), _cdy_pos_809)
    elif isinstance(_cdy_t187, core__TExpr):
        return top
    elif isinstance(_cdy_t187, core__TInterface):
        _cdy_name_810 = _cdy_t187.name
        tvar = _cdy_t187.tvar
        requires = _cdy_t187.requires
        ops = _cdy_t187.ops
        _cdy_pos_814 = _cdy_t187.pos
        return core__TInterface(core__top_module(_cdy_name_810, names), _cdy_name_810, tvar, requires, ops, _cdy_pos_814)
    elif isinstance(_cdy_t187, core__TInstance):
        return top
    else:
        assert isinstance(_cdy_t187, core__TWhere)
        _cdy_name_815 = _cdy_t187.name
        preds = _cdy_t187.preds
        return core__TWhere(core__top_module(_cdy_name_815, names), _cdy_name_815, preds)

def core__rename_variants(variants: tuple[core__Variant, ...], names: cdy_rt.kernel.Table[str, core__Entry]) -> tuple[core__Variant, ...]:
    return cdy_rt.primitives.list_map((lambda v: core__Variant(v.name, core__rename_fields(v.fields, names))), variants)

def core__top_module(name: str, names: cdy_rt.kernel.Table[str, core__Entry]) -> str:
    _cdy_t188 = core__global_ref(name, names)
    module = _cdy_t188[0]
    _own = _cdy_t188[1]
    return module

def core__rename_fields(fields: tuple[tuple[str, core__CType], ...], names: cdy_rt.kernel.Table[str, core__Entry]) -> tuple[tuple[str, core__CType], ...]:
    def _cdy_t190(field: tuple[str, core__CType]) -> tuple[str, core__CType]:
        _cdy_t189 = field
        name = _cdy_t189[0]
        t = _cdy_t189[1]
        return (name, core__rename_type(t, names))
    return cdy_rt.primitives.list_map(_cdy_t190, fields)

def core__rename_type(t: core__CType, names: cdy_rt.kernel.Table[str, core__Entry]) -> core__CType:
    _cdy_t191: object = t
    if isinstance(_cdy_t191, core__TCon):
        name = _cdy_t191.name
        args = _cdy_t191.args
        _cdy_t192 = core__global_ref(name, names)
        module = _cdy_t192[0]
        own = _cdy_t192[1]
        return core__TCon(module, own, core__rename_types(args, names))
    elif isinstance(_cdy_t191, core__TVar):
        return t
    else:
        assert isinstance(_cdy_t191, core__TFn)
        params = _cdy_t191.params
        ret = _cdy_t191.ret
        return core__TFn(core__rename_types(params, names), core__rename_type(ret, names))

def core__rename_types(types: tuple[core__CType, ...], names: cdy_rt.kernel.Table[str, core__Entry]) -> tuple[core__CType, ...]:
    return cdy_rt.primitives.list_map((lambda t: core__rename_type(t, names)), types)

def core__def_names(forms: tuple[node__Node, ...]) -> cdy_rt.kernel.Table[str, bool]:
    def _cdy_t193(acc: cdy_rt.kernel.Table[str, bool], form: node__Node) -> cdy_rt.kernel.Table[str, bool]:
        items = node__items(form)
        head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            return cdy_rt.kernel.table_set(acc, node__name(cdy_rt.primitives.at(items, 1)), True)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t193, cdy_rt.kernel.TABLE_EMPTY, forms)

def core__analyse_tops(forms: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    while True:
        if (len(forms) == 0):
            return prog
        else:
            forms, prog = (cdy_rt.primitives.list_drop(1, forms), core__analyse_top(cdy_rt.primitives.at(forms, 0), scope, prog))
            continue

def core__add_top(prog: core__Prog, top: core__Top, n: int) -> core__Prog:
    return prog._replace(out=(prog.out + (top,)), n=n)

def core__mark_defined(prog: core__Prog, name: str) -> core__Prog:
    return prog._replace(defined=cdy_rt.kernel.table_set(prog.defined, name, True))

def core__analyse_top(form: node__Node, scope: core__Scope, prog: core__Prog) -> core__Prog:
    items = node__items(form)
    head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    here = core__at_pos(scope, node__pos(form))
    if (cdy_rt.primitives.list_contains(head, ('def', 'defn')) and (len(items) > 1) and cdy_rt.kernel.table_has(scope.macros, node__name(cdy_rt.primitives.at(items, 1)))):
        return cdy_rt.primitives.fail(core__located(here, (node__name(cdy_rt.primitives.at(items, 1)) + " is a macro, so it can't be defined")))
    elif ((head == 'deft') and (len(items) > 1) and (core__macro_named(core__deft_names(items), scope) != '')):
        return cdy_rt.primitives.fail(core__located(here, (core__macro_named(core__deft_names(items), scope) + " is a macro, so it can't be defined")))
    elif (head == 'sig'):
        return core__top_sig(items, here, prog)
    elif (head == 'def'):
        return core__top_def(items, here, prog)
    elif (head == 'defn'):
        return core__top_defn(items, here, prog)
    elif (head == 'deft'):
        return core__top_deft(items, here, prog)
    elif (head == 'interface'):
        return core__top_interface(items, here, prog)
    elif (head == 'instance'):
        return core__top_instance(items, here, prog)
    elif (head == 'private'):
        return prog
    else:
        _cdy_t194 = core__analyse_expr(form, here, prog.n)
        e = _cdy_t194[0]
        n = _cdy_t194[1]
        return core__add_top(prog, core__TExpr(e), n)

def core__deft_names(items: tuple[node__Node, ...]) -> tuple[str, ...]:
    body = cdy_rt.primitives.list_drop(2, items)
    return ((core__deft_name(cdy_rt.primitives.at(items, 1)),) + (core__variant_names(body) if core__is_sum_body(body) else ()))

def core__macro_named(names: tuple[str, ...], scope: core__Scope) -> str:
    found = cdy_rt.primitives.list_filter((lambda name: cdy_rt.kernel.table_has(scope.macros, name)), names)
    if (len(found) == 0):
        return ''
    else:
        return cdy_rt.primitives.at(found, 0)

def core__top_sig(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    name = (node__name(cdy_rt.primitives.at(items, 1)) if cdy_rt.primitives.list_contains(len(items), (3, 4)) else '')
    if (name == ''):
        return cdy_rt.primitives.fail(core__located(scope, 'sig: expected (sig name Type)'))
    elif (not cdy_rt.kernel.table_has(prog.defs, name)):
        return cdy_rt.primitives.fail(core__located(scope, ('sig for ' + name + ', but no def or defn of ' + name + ' in this file')))
    elif cdy_rt.kernel.table_has(prog.defined, name):
        return cdy_rt.primitives.fail(core__located(scope, ('sig for ' + name + ' comes after its definition')))
    elif cdy_rt.kernel.table_has(prog.sigs, name):
        return cdy_rt.primitives.fail(core__located(scope, ('more than one sig for ' + name)))
    else:
        t = core__analyse_type(cdy_rt.primitives.at(items, 2))
        checked = core__check_sig_type(t, scope)
        with_sig = prog._replace(sigs=cdy_rt.kernel.table_set(prog.sigs, name, t))
        if (len(items) == 4):
            preds = core__where_preds(cdy_rt.primitives.at(items, 3), core__type_var_names(t), scope)
            builtin = cdy_rt.primitives.list_filter(core__is_builtin_pred, preds)
            renames = core__constraint_renames(t, builtin, ('sig ' + name), scope)
            users = cdy_rt.primitives.list_map((lambda p: core__Pred(p.iface, core__rename_tvars(p.t, renames))), cdy_rt.primitives.list_filter((lambda p: (not core__is_builtin_pred(p))), preds))
            sigs = with_sig._replace(sigs=cdy_rt.kernel.table_set(with_sig.sigs, name, core__rename_tvars(t, renames)))
            if (len(users) == 0):
                return sigs
            else:
                return core__add_top(sigs, core__TWhere('', name, users), prog.n)
        else:
            return with_sig

def core__is_builtin_pred(p: core__Pred) -> bool:
    return core__is_builtin_key(p.iface)

def core__is_builtin_key(key: str) -> bool:
    return cdy_rt.primitives.starts_with(key, (core__SYSTEM + '.'))

def core__constraint_renames(t: core__CType, preds: tuple[core__Pred, ...], what: str, scope: core__Scope) -> cdy_rt.kernel.Table[str, str]:
    cs = cdy_rt.primitives.list_map((lambda p: (cdy_rt.kernel.table_at(core__IFACE_CONSTRAINTS, core__key_base(p.iface)), core__tvar_of(p.t))), preds)
    def _cdy_t196(c: tuple[str, str]) -> core__CType:
        _cdy_t195 = c
        _c = _cdy_t195[0]
        v = _cdy_t195[1]
        return core__TVar(v)
    renamed = core__with_constraints(core__TFn(cdy_rt.primitives.list_map(_cdy_t196, cs), t), cs, core__located(scope, what))
    _cdy_t197: object = renamed
    if isinstance(_cdy_t197, core__TFn):
        ps = _cdy_t197.params
        def _cdy_t199(acc: cdy_rt.kernel.Table[str, str], i: int) -> cdy_rt.kernel.Table[str, str]:
            _cdy_t198 = cdy_rt.primitives.at(cs, i)
            _c = _cdy_t198[0]
            v = _cdy_t198[1]
            return cdy_rt.kernel.table_set(acc, v, core__tvar_of(cdy_rt.primitives.at(ps, i)))
        return cdy_rt.primitives.list_fold(_cdy_t199, core__NO_RENAMES, cdy_rt.primitives.list_range(0, len(cs)))
    else:
        return core__NO_RENAMES

def core__key_base(key: str) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    return cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))

def core__tvar_of(t: core__CType) -> str:
    _cdy_t200: object = t
    if isinstance(_cdy_t200, core__TVar):
        v = _cdy_t200.name
        return v
    else:
        return ''

def core__where_preds(form: node__Node, scope_tvars: tuple[str, ...], scope: core__Scope) -> tuple[core__Pred, ...]:
    items = node__items(form)
    if ((len(items) < 2) or (node__name(cdy_rt.primitives.at(items, 0)) != 'where')):
        return cdy_rt.primitives.fail(core__located(scope, 'sig: expected (sig name Type (where (Interface a) ...))'))
    else:
        return tuple(cdy_rt.primitives.list_map((lambda p: core__pred_of(p, scope_tvars, 'where', "one of the sig's type variables", scope)), cdy_rt.primitives.list_drop(1, items)))

def core__pred_of(form: node__Node, tvars: tuple[str, ...], what: str, whose: str, scope: core__Scope) -> core__Pred:
    items = node__items(form)
    iface = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) == 2) else '')
    tvar = (node__name(cdy_rt.primitives.at(items, 1)) if (len(items) == 2) else '')
    if ((iface == '') or (tvar == '')):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': a constraint is (Interface a)')))
    elif (not cdy_rt.primitives.list_contains(tvar, tvars)):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + tvar + " isn't " + whose)))
    else:
        return core__Pred(core__interface_key(iface, scope), core__TVar(tvar))

def core__interface_key(name: str, scope: core__Scope) -> str:
    if (core__builtin_iface(name, scope) != ''):
        return core__global_key(core__SYSTEM, core__builtin_iface(name, scope))
    elif (core__use_error(name, scope) != ''):
        return cdy_rt.primitives.fail(core__located(scope, core__use_error(name, scope)))
    elif core__is_interface(name, scope):
        _cdy_t201 = core__global_ref(name, scope.names)
        m = _cdy_t201[0]
        own = _cdy_t201[1]
        return core__global_key(m, own)
    else:
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is not an interface')))

def core__builtin_iface(name: str, scope: core__Scope) -> str:
    parts = cdy_rt.primitives.split(name, '.')
    base = cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))
    qualified = ((len(parts) == 2) and (cdy_rt.primitives.at(parts, 0) == core__SYSTEM))
    _cdy_t204 = (qualified or ((len(parts) == 1) and (not cdy_rt.kernel.table_has(scope.names, name))))
    if _cdy_t204:
        _cdy_t204 = cdy_rt.kernel.table_has(scope.builtins, base)
        if _cdy_t204:
            _cdy_t203: object = cdy_rt.kernel.table_at(scope.builtins, base)
            if isinstance(_cdy_t203, core__BIface):
                _cdy_t202 = True
            else:
                _cdy_t202 = False
            _cdy_t204 = _cdy_t202
    if _cdy_t204:
        return base
    else:
        return ''

def core__is_interface(name: str, scope: core__Scope) -> bool:
    _cdy_t207 = cdy_rt.kernel.table_has(scope.names, name)
    if _cdy_t207:
        _cdy_t206: object = cdy_rt.kernel.table_at(scope.names, name)
        if isinstance(_cdy_t206, core__Interface):
            _cdy_t205 = True
        else:
            _cdy_t205 = False
        _cdy_t207 = _cdy_t205
    return _cdy_t207

def core__type_var_names(t: core__CType) -> tuple[str, ...]:
    def _cdy_t208(acc: tuple[str, ...], v: str) -> tuple[str, ...]:
        if cdy_rt.primitives.list_contains(v, acc):
            return acc
        else:
            return (acc + (v,))
    return cdy_rt.primitives.list_fold(_cdy_t208, core__NO_NAMES, core__all_type_vars(t))

def core__all_type_vars(t: core__CType) -> tuple[str, ...]:
    _cdy_t209: object = t
    if isinstance(_cdy_t209, core__TVar):
        v = _cdy_t209.name
        return (v,)
    elif isinstance(_cdy_t209, core__TCon):
        args = _cdy_t209.args
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__all_type_vars, args))
    else:
        assert isinstance(_cdy_t209, core__TFn)
        params = _cdy_t209.params
        ret = _cdy_t209.ret
        return (cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__all_type_vars, params)) + core__all_type_vars(ret))

def core__top_interface(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    head = node__items(cdy_rt.primitives.at(items, 1))
    name = (node__name(cdy_rt.primitives.at(head, 0)) if (len(head) == 2) else '')
    tvar = (node__name(cdy_rt.primitives.at(head, 1)) if (len(head) == 2) else '')
    body = cdy_rt.primitives.list_drop(2, items)
    if ((name == '') or (tvar == '')):
        return cdy_rt.primitives.fail(core__located(scope, 'interface: expected (interface (Name a) (sig op Type) ...)'))
    elif (not core__is_upper(name)):
        return cdy_rt.primitives.fail(core__located(scope, ('interface: names are Capitalised, not ' + name)))
    elif (not core__is_lower(tvar)):
        return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': ' + tvar + ' must be a type variable')))
    elif (len(core__interface_ops(body)) == 0):
        return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': needs at least one operation, (sig op Type)')))
    else:
        requires = cdy_rt.primitives.list_concat(tuple(cdy_rt.primitives.list_map((lambda f: core__interface_requires(f, name, tvar, scope)), body)))
        ops = cdy_rt.primitives.list_concat(tuple(cdy_rt.primitives.list_map((lambda f: core__interface_op(f, name, tvar, scope)), body)))
        return core__add_top(prog, core__TInterface('', name, tvar, requires, ops, scope.here), prog.n)

def core__interface_requires(form: node__Node, name: str, tvar: str, scope: core__Scope) -> tuple[core__Pred, ...]:
    items = node__items(form)
    head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    if (head == 'sig'):
        return ()
    elif ((head == 'requires') and (len(items) > 1)):
        def _cdy_t210(p: node__Node) -> core__Pred:
            pr = core__pred_of(p, (tvar,), ('interface ' + name + ': requires'), ('its type variable, ' + tvar), scope)
            if core__is_builtin_key(pr.iface):
                return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': requires ' + core__key_base(pr.iface) + ', a built-in interface: not yet')))
            else:
                return pr
        return tuple(cdy_rt.primitives.list_map(_cdy_t210, cdy_rt.primitives.list_drop(1, items)))
    else:
        return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': expected (sig op Type) or (requires (Interface ' + tvar + ') ...)')))

def core__interface_op(form: node__Node, name: str, tvar: str, scope: core__Scope) -> tuple[tuple[str, core__CType], ...]:
    items = node__items(form)
    if (node__name(cdy_rt.primitives.at(items, 0)) == 'requires'):
        return ()
    else:
        op = (node__name(cdy_rt.primitives.at(items, 1)) if (len(items) == 3) else '')
        t = (core__ANY if (op == '') else core__analyse_type(cdy_rt.primitives.at(items, 2)))
        checked = ((op != '') and core__check_sig_type(t, scope))
        if (op == ''):
            return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': expected (sig op Type)')))
        elif (not cdy_rt.primitives.list_contains(tvar, core__type_var_names(t))):
            return cdy_rt.primitives.fail(core__located(scope, ('interface ' + name + ': the type of ' + op + " doesn't hold " + tvar)))
        else:
            return ((op, core__rename_type(t, scope.names)),)

def core__top_instance(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    head = node__items(cdy_rt.primitives.at(items, 1))
    iname = (node__name(cdy_rt.primitives.at(head, 0)) if (len(head) == 2) else '')
    if (iname == ''):
        return cdy_rt.primitives.fail(core__located(scope, 'instance: expected (instance (Interface Type) (defn op ...) ...)'))
    else:
        key = core__interface_key(iname, scope)
        builtin = (cdy_rt.primitives.fail(core__located(scope, ('instance ' + iname + ': ' + iname + " is built in; its instances are the built-in types'"))) if core__is_builtin_key(key) else True)
        entry = cdy_rt.kernel.table_at(scope.names, iname)
        _cdy_t212: object = entry
        if isinstance(_cdy_t212, core__Interface):
            ops = _cdy_t212.ops
            _cdy_t211 = ops
        else:
            _cdy_t211 = ()
        _cdy_ops_970 = _cdy_t211
        written = core__analyse_type(cdy_rt.primitives.at(head, 1))
        checked = core__check_type(written, scope)
        t = core__rename_type(written, scope.names)
        tname = core__instance_type_name(t, iname, scope)
        what = ('instance ' + iname + ' for ' + tname)
        orphan = (True if ((core__entry_module(entry) == scope.module) or (core__tcon_module(t) == scope.module)) else cdy_rt.primitives.fail(core__located(scope, (what + ': an instance is defined with its interface or its type'))))
        _cdy_t213 = core__instance_defs(cdy_rt.primitives.list_drop(2, items), _cdy_ops_970, what, scope, prog.n)
        defs = _cdy_t213[0]
        n1 = _cdy_t213[1]
        return core__add_top(prog, core__TInstance(scope.module, key, t, defs, scope.here), n1)

def core__instance_type_name(t: core__CType, iname: str, scope: core__Scope) -> str:
    _cdy_t214: object = t
    if isinstance(_cdy_t214, core__TCon):
        name = _cdy_t214.name
        args = _cdy_t214.args
        def _cdy_t216(a: core__CType) -> bool:
            _cdy_t215: object = a
            if isinstance(_cdy_t215, core__TVar):
                return True
            else:
                return False
        vars_ = cdy_rt.primitives.list_filter(_cdy_t216, args)
        if ((len(vars_) == len(args)) and (len(core__type_var_names(t)) == len(args))):
            return name
        else:
            return cdy_rt.primitives.fail(core__located(scope, ('instance ' + iname + ' for ' + name + ": the type's arguments are type variables, each once")))
    else:
        return cdy_rt.primitives.fail(core__located(scope, ('instance ' + iname + ': the type must be a named type, not a type variable or a function')))

def core__tcon_module(t: core__CType) -> str:
    _cdy_t217: object = t
    if isinstance(_cdy_t217, core__TCon):
        m = _cdy_t217.module
        return m
    else:
        return ''

def core__instance_defs(forms: tuple[node__Node, ...], ops: tuple[str, ...], what: str, scope: core__Scope, n: int) -> tuple[tuple[core__Top, ...], int]:
    def _cdy_t218(f: node__Node) -> str:
        items = node__items(f)
        if (len(items) > 1):
            return node__name(cdy_rt.primitives.at(items, 1))
        else:
            return ''
    names = cdy_rt.primitives.list_map(_cdy_t218, forms)
    unknown = cdy_rt.primitives.list_filter((lambda x: (not cdy_rt.primitives.list_contains(x, ops))), names)
    twice = cdy_rt.primitives.list_filter((lambda x: (len(cdy_rt.primitives.list_filter((lambda y: (y == x)), names)) > 1)), names)
    missing = cdy_rt.primitives.list_filter((lambda x: (not cdy_rt.primitives.list_contains(x, tuple(names)))), ops)
    if (len(unknown) > 0):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + cdy_rt.primitives.at(unknown, 0) + ' is not an operation of the interface')))
    elif (len(twice) > 0):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + cdy_rt.primitives.at(twice, 0) + ' is defined twice')))
    elif (len(missing) > 0):
        return cdy_rt.primitives.fail(core__located(scope, (what + ': no definition of ' + cdy_rt.primitives.at(missing, 0))))
    else:
        def _cdy_t220(_cdy_k_1003: int, f: node__Node) -> tuple[int, core__Top]:
            _cdy_t219 = core__instance_def(f, what, scope, _cdy_k_1003)
            d = _cdy_t219[0]
            k1 = _cdy_t219[1]
            return (k1, d)
        _cdy_t221 = cdy_rt.primitives.list_map_acc(_cdy_t220, n, forms)
        k = _cdy_t221[0]
        defs = _cdy_t221[1]
        return (tuple(defs), k)

def core__instance_def(form: node__Node, what: str, scope: core__Scope, n: int) -> tuple[core__Top, int]:
    items = node__items(form)
    head = (node__name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    here = core__at_pos(scope, node__pos(form))
    if ((head == 'defn') and (len(items) == 4)):
        _cdy_t222 = core__bind_params(node__items(cdy_rt.primitives.at(items, 2)), here, n)
        params = _cdy_t222[0]
        inner = _cdy_t222[1]
        n1 = _cdy_t222[2]
        wraps = _cdy_t222[3]
        _cdy_t223 = core__analyse_expr(cdy_rt.primitives.at(items, 3), inner, n1)
        body0 = _cdy_t223[0]
        n2 = _cdy_t223[1]
        if (len(params) == 0):
            return cdy_rt.primitives.fail(core__located(here, (what + ': at least one argument is needed')))
        else:
            return (core__TDefn(scope.module, node__name(cdy_rt.primitives.at(items, 1)), params, core__with_param_pats(wraps, body0, here.here), core__ANY, here.here), n2)
    elif ((head == 'def') and (len(items) == 3)):
        _cdy_t224 = core__analyse_expr(cdy_rt.primitives.at(items, 2), here, n)
        init = _cdy_t224[0]
        _cdy_n1_1023 = _cdy_t224[1]
        return (core__TDef(scope.module, node__name(cdy_rt.primitives.at(items, 1)), init, core__ANY, here.here), _cdy_n1_1023)
    else:
        return cdy_rt.primitives.fail(core__located(here, (what + ': expected (defn op (args+) body) or (def op init)')))

def core__check_sig_type(t: core__CType, scope: core__Scope) -> bool:
    if core__is_variadic(t):
        _cdy_t225: object = t
        if isinstance(_cdy_t225, core__TFn):
            params = _cdy_t225.params
            ret = _cdy_t225.ret
            last = cdy_rt.primitives.at(params, cdy_rt.primitives.int_sub(len(params), 1))
            return (core__check_types(cdy_rt.primitives.slice_(params, 0, cdy_rt.primitives.int_sub(len(params), 1)), scope) and core__check_types(core__rest_item(last), scope) and core__check_type(ret, scope))
        else:
            return core__check_type(t, scope)
    else:
        return core__check_type(t, scope)

def core__check_type(t: core__CType, scope: core__Scope) -> bool:
    _cdy_t226: object = t
    if isinstance(_cdy_t226, core__TVar):
        v = _cdy_t226.name
        if cdy_rt.primitives.str_contains(':', v):
            return cdy_rt.primitives.fail(core__located(scope, (v + " isn't a type variable's name: a constraint is (where (Number a))")))
        else:
            return True
    elif isinstance(_cdy_t226, core__TFn):
        params = _cdy_t226.params
        ret = _cdy_t226.ret
        return (core__check_types(params, scope) and core__check_type(ret, scope))
    else:
        assert isinstance(_cdy_t226, core__TCon)
        name = _cdy_t226.name
        args = _cdy_t226.args
        builtins = scope.builtins
        if (name == 'Tup'):
            _cdy_t231 = len(args)
        elif (core__use_error(name, scope) != ''):
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, core__use_error(name, scope)))
        elif (name == 'Rest'):
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, "(Rest t) is only for the last argument of a sig's or a the's function type"))
        elif (core__type_arity(name, scope) >= 0):
            _cdy_t231 = core__type_arity(name, scope)
        elif core__is_builtin_type(core__declared_name(name, scope), builtins):
            _cdy_t228: object = cdy_rt.kernel.table_at(builtins, core__declared_name(name, scope))
            if isinstance(_cdy_t228, core__BType):
                n = _cdy_t228.arity
                _cdy_t227 = n
            else:
                _cdy_t227 = 0
            _cdy_t231 = _cdy_t227
        elif (core__declared_name(name, scope) != ''):
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a value, not a type')))
        elif core__is_builtin_type(name, builtins):
            _cdy_t230: object = cdy_rt.kernel.table_at(builtins, name)
            if isinstance(_cdy_t230, core__BType):
                _cdy_n_1038 = _cdy_t230.arity
                _cdy_t229 = _cdy_n_1038
            else:
                _cdy_t229 = 0
            _cdy_t231 = _cdy_t229
        elif (core__variant_sum(name, scope) != ''):
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a variant of ' + core__variant_sum(name, scope) + ', not a type')))
        elif core__is_top_value(name, scope):
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a value, not a type')))
        elif (core__declaring_module(name, builtins) != ''):
            m = core__declaring_module(name, builtins)
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, (name + ' is declared by ' + m + ", which this file doesn't import: (import " + m + ')')))
        elif (core__elsewhere_module(name, scope) != ''):
            stem = core__elsewhere_module(name, scope)
            _cdy_t231 = cdy_rt.primitives.fail(core__located(scope, (name + ' is not defined here; ' + stem + " defines it, but this file doesn't import " + stem)))
        else:
            _cdy_t231 = (cdy_rt.primitives.fail(core__located(scope, core__qualified_error(name, scope))) if core__has_dot(name) else cdy_rt.primitives.fail(core__located(scope, ('unknown type ' + name))))
        arity = _cdy_t231
        if (arity != len(args)):
            return cdy_rt.primitives.fail(core__located(scope, (name + ' takes ' + str(arity) + ' type argument(s), got ' + str(len(args)))))
        else:
            return core__check_types(args, scope)

def core__check_types(ts: tuple[core__CType, ...], scope: core__Scope) -> bool:
    while True:
        if (len(ts) == 0):
            return True
        elif core__check_type(cdy_rt.primitives.at(ts, 0), scope):
            ts = prelude__rest(ts)
            continue
        else:
            return False

def core__top_deft(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    name = (core__deft_name(cdy_rt.primitives.at(items, 1)) if (len(items) > 1) else '')
    tvar_forms = (cdy_rt.primitives.list_drop(1, node__items(cdy_rt.primitives.at(items, 1))) if (len(items) > 1) else ())
    tvars = tuple(cdy_rt.primitives.list_map(node__name, tvar_forms))
    dup = core__repeated(tvar_forms, (), 0)
    body = cdy_rt.primitives.list_drop(2, items)
    field_forms = (node__items(cdy_rt.primitives.at(items, 2)) if (len(items) == 3) else ())
    if (name == ''):
        return cdy_rt.primitives.fail(core__located(scope, 'deft: expected (deft Name ((field Type)+)) or (deft Name variant+)'))
    elif (not core__is_upper(name)):
        return cdy_rt.primitives.fail(core__located(scope, ('deft: type names are Capitalised, not ' + name)))
    elif (dup >= 0):
        return cdy_rt.primitives.fail((form__pos_text(node__pos(cdy_rt.primitives.at(tvar_forms, dup))) + ('deft ' + name + ': type variables must be different (' + cdy_rt.primitives.at(tvars, dup) + ')')))
    elif core__is_sum_body(body):
        variants = core__deft_variants(name, body)
        checked = core__check_variants(variants, scope)
        return core__add_top(prog, core__TDeftSum('', name, tvars, variants), prog.n)
    elif (len(field_forms) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'deft: expected (deft Name ((field Type)+))'))
    else:
        fields = core__deft_fields(('deft ' + name), field_forms)
        _cdy_checked_1056 = core__check_fields(fields, scope)
        return core__add_top(prog, core__TDeft('', name, tvars, fields), prog.n)

def core__check_fields(fields: tuple[tuple[str, core__CType], ...], scope: core__Scope) -> bool:
    if (len(fields) == 0):
        return True
    else:
        _cdy_t232 = cdy_rt.primitives.at(fields, 0)
        _name = _cdy_t232[0]
        t = _cdy_t232[1]
        return (core__check_type(t, scope) and core__check_fields(prelude__rest(fields), scope))

def core__check_variants(variants: tuple[core__Variant, ...], scope: core__Scope) -> bool:
    while True:
        if (len(variants) == 0):
            return True
        elif core__check_fields(cdy_rt.primitives.at(variants, 0).fields, scope):
            variants = prelude__rest(variants)
            continue
        else:
            return False

def core__deft_variants(sum_: str, body: tuple[node__Node, ...]) -> tuple[core__Variant, ...]:
    def _cdy_t233(form: node__Node) -> core__Variant:
        v_items = node__items(form)
        name = node__name(cdy_rt.primitives.at(v_items, 0))
        if (not core__is_upper(name)):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + ('deft: variant names are Capitalised, not ' + name)))
        elif (len(v_items) == 1):
            return core__Variant(name, ())
        elif ((len(v_items) == 2) and (len(node__items(cdy_rt.primitives.at(v_items, 1))) > 0)):
            return core__Variant(name, core__deft_fields(('deft ' + sum_ + ', variant ' + name), node__items(cdy_rt.primitives.at(v_items, 1))))
        else:
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'deft: variant must be (Name) or (Name ((field Type)+))'))
    return tuple(cdy_rt.primitives.list_map(_cdy_t233, body))

def core__is_binding_name(name: str) -> bool:
    return ((not core__has_dot(name)) and (not core__is_upper(name)))

def core__is_upper(name: str) -> bool:
    return ((len(name) > 0) and (cdy_rt.primitives.substring(name, 0, 1) >= 'A') and (cdy_rt.primitives.substring(name, 0, 1) <= 'Z'))

def core__deft_fields(owner: str, forms: tuple[node__Node, ...]) -> tuple[tuple[str, core__CType], ...]:
    def _cdy_t234(acc: tuple[tuple[str, core__CType], ...], form: node__Node) -> tuple[tuple[str, core__CType], ...]:
        items = node__items(form)
        if ((len(items) != 2) or (node__name(cdy_rt.primitives.at(items, 0)) == '')):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'deft: field must be (name Type)'))
        elif (core__name_error(node__name(cdy_rt.primitives.at(items, 0))) != ''):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + (owner + ': ' + core__name_error(node__name(cdy_rt.primitives.at(items, 0))))))
        elif core__has_field(node__name(cdy_rt.primitives.at(items, 0)), acc):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + (owner + ': field names must be different (' + node__name(cdy_rt.primitives.at(items, 0)) + ')')))
        else:
            return (acc + ((node__name(cdy_rt.primitives.at(items, 0)), core__analyse_type(cdy_rt.primitives.at(items, 1))),))
    return cdy_rt.primitives.list_fold(_cdy_t234, (), forms)

def core__has_field(name: str, fields: tuple[tuple[str, core__CType], ...]) -> bool:
    def _cdy_t236(f: tuple[str, core__CType]) -> bool:
        _cdy_t235 = f
        field = _cdy_t235[0]
        _t = _cdy_t235[1]
        return (field == name)
    return cdy_rt.primitives.list_any(_cdy_t236, fields)

def core__repeated(forms: tuple[node__Node, ...], seen: tuple[str, ...], i: int) -> int:
    while True:
        if (i == len(forms)):
            return -1
        elif cdy_rt.primitives.list_contains(node__name(cdy_rt.primitives.at(forms, i)), seen):
            return i
        else:
            seen, i = ((seen + (node__name(cdy_rt.primitives.at(forms, i)),)), cdy_rt.primitives.int_add(i, 1))
            continue

def core__needs_sig(name: str, prog: core__Prog, scope: core__Scope) -> core__CType:
    if cdy_rt.kernel.table_has(prog.sigs, name):
        return cdy_rt.kernel.table_at(prog.sigs, name)
    else:
        return cdy_rt.primitives.fail(core__located(scope, (name + ' needs a (sig ' + name + ' Type) before its definition')))

def core__top_def(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    if (len(items) != 3):
        return cdy_rt.primitives.fail(core__located(scope, 'def: expected (def name init); the initial value is required'))
    else:
        name = node__name(cdy_rt.primitives.at(items, 1))
        t = core__needs_sig(name, prog, scope)
        _cdy_t237 = core__analyse_expr(cdy_rt.primitives.at(items, 2), scope, prog.n)
        init = _cdy_t237[0]
        n = _cdy_t237[1]
        if (core__is_variadic(t) and (not core__is_fn_expr(init))):
            return cdy_rt.primitives.fail(core__located(scope, ('def ' + name + ': only a fn takes a rest parameter, (Rest t)')))
        else:
            return core__mark_defined(core__add_top(prog, core__TDef('', name, init, t, scope.here), n), name)

def core__top_defn(items: tuple[node__Node, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    if (len(items) != 4):
        return cdy_rt.primitives.fail(core__located(scope, 'defn: expected (defn name (args+) body), with exactly one body form'))
    else:
        name = node__name(cdy_rt.primitives.at(items, 1))
        t = core__needs_sig(name, prog, scope)
        arg_forms = node__items(cdy_rt.primitives.at(items, 2))
        _cdy_t238 = core__bind_params(arg_forms, scope, prog.n)
        params = _cdy_t238[0]
        inner = _cdy_t238[1]
        n1 = _cdy_t238[2]
        wraps = _cdy_t238[3]
        _cdy_t239 = core__analyse_expr(cdy_rt.primitives.at(items, 3), inner, n1)
        body0 = _cdy_t239[0]
        n2 = _cdy_t239[1]
        body = core__with_param_pats(wraps, body0, scope.here)
        if (len(params) == 0):
            return cdy_rt.primitives.fail(core__located(scope, ('defn ' + name + ': at least one argument is needed')))
        elif (len(params) != core__fn_arity(t)):
            return cdy_rt.primitives.fail(core__located(scope, ('defn ' + name + ': its sig must be a function type with one type per argument')))
        else:
            return core__mark_defined(core__add_top(prog, core__TDefn('', name, params, body, t, scope.here), n2), name)

def core__fn_arity(t: core__CType) -> int:
    _cdy_t240: object = t
    if isinstance(_cdy_t240, core__TFn):
        params = _cdy_t240.params
        return len(params)
    else:
        return -1

def core__is_variadic(t: core__CType) -> bool:
    _cdy_t241: object = t
    if isinstance(_cdy_t241, core__TFn):
        params = _cdy_t241.params
        return ((len(params) > 0) and core__is_rest(cdy_rt.primitives.at(params, cdy_rt.primitives.int_sub(len(params), 1))))
    else:
        return False

def core__is_rest(t: core__CType) -> bool:
    _cdy_t242: object = t
    if isinstance(_cdy_t242, core__TCon):
        module = _cdy_t242.module
        name = _cdy_t242.name
        return ((module == core__SYSTEM) and (name == 'Rest'))
    else:
        return False

def core__rest_item(t: core__CType) -> tuple[core__CType, ...]:
    _cdy_t243: object = t
    if isinstance(_cdy_t243, core__TCon):
        module = _cdy_t243.module
        name = _cdy_t243.name
        args = _cdy_t243.args
        if ((module == core__SYSTEM) and (name == 'Rest')):
            return args
        else:
            return ()
    else:
        return ()

def core__bind_params(forms: tuple[node__Node, ...], scope: core__Scope, n: int) -> tuple[tuple[core__Expr, ...], core__Scope, int, tuple[tuple[core__Expr, core__Pat], ...]]:
    def _cdy_t247(s: tuple[core__Scope, int, tuple[str, ...]], form: node__Node) -> tuple[tuple[core__Scope, int, tuple[str, ...]], tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]]:
        _cdy_t244 = s
        _cdy_sc_1122 = _cdy_t244[0]
        _cdy_k_1123 = _cdy_t244[1]
        seen = _cdy_t244[2]
        _cdy_t245: object = form
        if isinstance(_cdy_t245, node__Group):
            _cdy_loc_1125 = core__Local(('_arg' + str(_cdy_k_1123)), _cdy_k_1123, node__pos(form), core__ANY)
            _cdy_t246 = core__analyse_pattern(form, _cdy_sc_1122, cdy_rt.primitives.int_add(_cdy_k_1123, 1), 'a parameter', seen)
            p = _cdy_t246[0]
            sc1 = _cdy_t246[1]
            k1 = _cdy_t246[2]
            seen1 = _cdy_t246[3]
            checked = core__must_match_all(p, "a parameter's pattern", form)
            return ((sc1, k1, seen1), (_cdy_loc_1125, ((_cdy_loc_1125, p),)))
        else:
            name = node__name(form)
            loc = core__Local(name, _cdy_k_1123, node__pos(form), core__ANY)
            if (name == ''):
                return cdy_rt.primitives.fail(core__located(_cdy_sc_1122, 'a parameter must be a name or a pattern'))
            elif ((name != '_') and cdy_rt.primitives.list_contains(name, seen)):
                return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + ('names in a pattern must be different: ' + name + ' is a parameter twice')))
            else:
                return ((core__bind_local(_cdy_sc_1122, name, loc), cdy_rt.primitives.int_add(_cdy_k_1123, 1), (seen if (name == '_') else (seen + (name,)))), (loc, core__NO_PARAM_PATS))
    _cdy_t248 = cdy_rt.primitives.list_map_acc(_cdy_t247, (scope, n, core__NO_NAMES), forms)
    last = _cdy_t248[0]
    out = _cdy_t248[1]
    _cdy_t249 = last
    sc = _cdy_t249[0]
    k = _cdy_t249[1]
    _seen = _cdy_t249[2]
    def _cdy_t251(o: tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]) -> core__Expr:
        _cdy_t250 = o
        l = _cdy_t250[0]
        _ps = _cdy_t250[1]
        return l
    _cdy_t254 = tuple(cdy_rt.primitives.list_map(_cdy_t251, out))
    def _cdy_t253(o: tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]) -> tuple[tuple[core__Expr, core__Pat], ...]:
        _cdy_t252 = o
        _l = _cdy_t252[0]
        ps = _cdy_t252[1]
        return ps
    return (_cdy_t254, sc, k, cdy_rt.primitives.list_concat(tuple(cdy_rt.primitives.list_map(_cdy_t253, out))))
core__NO_PARAM_PATS: tuple[tuple[core__Expr, core__Pat], ...] = ()

def core__with_param_pats(wraps: tuple[tuple[core__Expr, core__Pat], ...], body: core__Expr, pos: form__Pos) -> core__Expr:
    def _cdy_t256(acc: core__Expr, lp: tuple[core__Expr, core__Pat]) -> core__Expr:
        _cdy_t255 = lp
        loc = _cdy_t255[0]
        p = _cdy_t255[1]
        return core__MatchE(loc, (core__Clause(p, acc),), (), pos, core__ANY)
    return cdy_rt.primitives.list_fold(_cdy_t256, body, cdy_rt.primitives.list_reverse(wraps))
core__MAIN_TYPE: core__CType = core__TFn((core__TCon(core__SYSTEM, 'List', (core__TCon(core__SYSTEM, 'String', ()),)),), core__TCon(core__SYSTEM, 'Int', ()))

def core__has_main(tops: tuple[core__Top, ...], top: str) -> bool:
    while True:
        if (len(tops) == 0):
            return False
        elif core__is_main(cdy_rt.primitives.at(tops, 0), top):
            return True
        else:
            tops = prelude__rest(tops)
            continue

def core__is_main(t0: core__Top, top: str) -> bool:
    _cdy_t257: object = t0
    if isinstance(_cdy_t257, core__TDefn):
        module = _cdy_t257.module
        name = _cdy_t257.name
        t = _cdy_t257.t
        pos = _cdy_t257.pos
        if ((module != top) or (name != 'main')):
            return False
        elif (t == core__MAIN_TYPE):
            return True
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + 'main must be typed (Fn ((List String)) Int)'))
    elif isinstance(_cdy_t257, core__TDef):
        _cdy_module_1159 = _cdy_t257.module
        _cdy_name_1160 = _cdy_t257.name
        _cdy_pos_1161 = _cdy_t257.pos
        if ((_cdy_module_1159 == top) and (_cdy_name_1160 == 'main')):
            return cdy_rt.primitives.fail((form__pos_text(_cdy_pos_1161) + 'main must be a defn'))
        else:
            return False
    else:
        return False

class lower__SRecord(_cdy_NamedTuple):
    module: str
    name: str
    tvars: tuple[str, ...]
    fields: tuple[tuple[str, core__CType], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SRecord, 'SRecord', (), ('String', 'String', ('List', 'String'), ('List', ('Tup', 'String', 'core.CType'))))

class lower__SSum(_cdy_NamedTuple):
    module: str
    name: str
    tvars: tuple[str, ...]
    variants: tuple[core__Variant, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SSum, 'SSum', (), ('String', 'String', ('List', 'String'), ('List', 'core.Variant')))

class lower__SMatch(_cdy_NamedTuple):
    temp: core__Expr
    subject: core__Expr
    cases: tuple[lower__Case, ...]
    default: tuple[tuple[lower__Stmt, ...], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SMatch, 'SMatch', (), ('core.Expr', 'core.Expr', ('List', 'lower.Case'), ('List', ('List', 'lower.Stmt'))))

class lower__SAssign(_cdy_NamedTuple):
    target: core__Expr
    val: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SAssign, 'SAssign', (), ('core.Expr', 'core.Expr'))

class lower__SDefAssign(_cdy_NamedTuple):
    module: str
    name: str
    val: core__Expr
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SDefAssign, 'SDefAssign', (), ('String', 'String', 'core.Expr', 'core.CType'))

class lower__SExpr(_cdy_NamedTuple):
    expr: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SExpr, 'SExpr', (), ('core.Expr',))

class lower__SReturn(_cdy_NamedTuple):
    val: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SReturn, 'SReturn', (), ('core.Expr',))

class lower__SIf(_cdy_NamedTuple):
    test: core__Expr
    then: tuple[lower__Stmt, ...]
    other: tuple[lower__Stmt, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SIf, 'SIf', (), ('core.Expr', ('List', 'lower.Stmt'), ('List', 'lower.Stmt')))

class lower__SFunc(_cdy_NamedTuple):
    module: str
    name: str
    params: tuple[core__Expr, ...]
    body: tuple[lower__Stmt, ...]
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SFunc, 'SFunc', (), ('String', 'String', ('List', 'core.Expr'), ('List', 'lower.Stmt'), 'core.CType'))

class lower__SLocalFunc(_cdy_NamedTuple):
    target: core__Expr
    params: tuple[core__Expr, ...]
    body: tuple[lower__Stmt, ...]
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SLocalFunc, 'SLocalFunc', (), ('core.Expr', ('List', 'core.Expr'), ('List', 'lower.Stmt'), 'core.CType'))

class lower__SLoop(_cdy_NamedTuple):
    body: tuple[lower__Stmt, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SLoop, 'SLoop', (), (('List', 'lower.Stmt'),))

class lower__SRebind(_cdy_NamedTuple):
    targets: tuple[core__Expr, ...]
    vals: tuple[core__Expr, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SRebind, 'SRebind', (), (('List', 'core.Expr'), ('List', 'core.Expr')))

class lower__SContinue(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__SContinue, 'SContinue', (), ())
type lower__Stmt = lower__SRecord | lower__SSum | lower__SMatch | lower__SAssign | lower__SDefAssign | lower__SExpr | lower__SReturn | lower__SIf | lower__SFunc | lower__SLocalFunc | lower__SLoop | lower__SRebind | lower__SContinue

class lower__Case(_cdy_NamedTuple):
    pat: core__Pat
    body: tuple[lower__Stmt, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__Case, 'Case', (), ('core.Pat', ('List', 'lower.Stmt')))

class lower__Low(_cdy_NamedTuple):
    stmts: tuple[lower__Stmt, ...]
    expr: core__Expr
    n: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(lower__Low, 'Low', (), (('List', 'lower.Stmt'), 'core.Expr', 'Int'))

def lower__is_simple(e: core__Expr) -> bool:
    _cdy_t258: object = e
    if isinstance(_cdy_t258, core__Lit):
        return True
    elif isinstance(_cdy_t258, core__Local):
        return True
    elif isinstance(_cdy_t258, core__Global):
        return True
    elif isinstance(_cdy_t258, core__Prim):
        return True
    elif isinstance(_cdy_t258, core__Temp):
        return True
    else:
        return False

def lower__is_applied(e: core__Expr) -> bool:
    _cdy_t259: object = e
    if isinstance(_cdy_t259, core__Call):
        callee = _cdy_t259.callee
        args = _cdy_t259.args
        _cdy_t260: object = callee
        if isinstance(_cdy_t260, core__Lambda):
            params = _cdy_t260.params
            return (len(params) == len(args))
        else:
            return False
    else:
        return False

def lower__bind_applied(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], core__Expr, int]:
    _cdy_t261: object = e
    if isinstance(_cdy_t261, core__Call):
        callee = _cdy_t261.callee
        args = _cdy_t261.args
        _cdy_t262: object = callee
        if isinstance(_cdy_t262, core__Lambda):
            params = _cdy_t262.params
            body = _cdy_t262.body
            _cdy_t263 = lower__value_seq(args, n)
            stmts = _cdy_t263[0]
            vals = _cdy_t263[1]
            n1 = _cdy_t263[2]
            return ((stmts + lower__assigns(params, vals, ())), body, n1)
        else:
            return cdy_rt.primitives.fail('internal error: lower: not an applied fn')
    else:
        return cdy_rt.primitives.fail('internal error: lower: not an applied fn')

def lower__assigns(targets: tuple[core__Expr, ...], vals: tuple[core__Expr, ...], acc: tuple[lower__Stmt, ...]) -> tuple[lower__Stmt, ...]:
    while True:
        if (len(targets) == 0):
            return acc
        else:
            targets, vals, acc = (prelude__rest(targets), prelude__rest(vals), (acc + (lower__SAssign(cdy_rt.primitives.at(targets, 0), cdy_rt.primitives.at(vals, 0)),)))
            continue

def lower__value(e: core__Expr, n: int) -> lower__Low:
    while True:
        if lower__is_applied(e):
            _cdy_t264 = lower__bind_applied(e, n)
            stmts = _cdy_t264[0]
            body = _cdy_t264[1]
            n1 = _cdy_t264[2]
            low = lower__value(body, n1)
            return lower__Low((stmts + low.stmts), low.expr, low.n)
        else:
            _cdy_t265: object = e
            if isinstance(_cdy_t265, core__Call):
                callee = _cdy_t265.callee
                args = _cdy_t265.args
                pos = _cdy_t265.pos
                ty = _cdy_t265.t
                return lower__value_call(callee, args, pos, ty, n)
            elif isinstance(_cdy_t265, core__If):
                test = _cdy_t265.test
                then = _cdy_t265.then
                other = _cdy_t265.other
                _cdy_pos_30 = _cdy_t265.pos
                _cdy_ty_31 = _cdy_t265.t
                return lower__value_if(test, then, other, _cdy_pos_30, _cdy_ty_31, n)
            elif isinstance(_cdy_t265, core__Do):
                _cdy_body_32 = _cdy_t265.body
                return lower__value_do(_cdy_body_32, n)
            elif isinstance(_cdy_t265, core__Lambda):
                params = _cdy_t265.params
                _cdy_body_34 = _cdy_t265.body
                _cdy_pos_35 = _cdy_t265.pos
                _cdy_ty_36 = _cdy_t265.t
                return lower__value_fn(params, _cdy_body_34, _cdy_pos_35, _cdy_ty_36, n)
            elif isinstance(_cdy_t265, core__Tuple):
                items = _cdy_t265.items
                _cdy_pos_38 = _cdy_t265.pos
                _cdy_ty_39 = _cdy_t265.t
                _cdy_t266 = lower__value_seq(items, n)
                _cdy_stmts_40 = _cdy_t266[0]
                vals = _cdy_t266[1]
                _cdy_n1_42 = _cdy_t266[2]
                return lower__Low(_cdy_stmts_40, core__Tuple(vals, _cdy_pos_38, _cdy_ty_39), _cdy_n1_42)
            elif isinstance(_cdy_t265, core__ListOf):
                _cdy_items_43 = _cdy_t265.items
                _cdy_pos_44 = _cdy_t265.pos
                _cdy_ty_45 = _cdy_t265.t
                _cdy_t267 = lower__value_seq(_cdy_items_43, n)
                _cdy_stmts_46 = _cdy_t267[0]
                _cdy_vals_47 = _cdy_t267[1]
                _cdy_n1_48 = _cdy_t267[2]
                return lower__Low(_cdy_stmts_46, core__Tuple(_cdy_vals_47, _cdy_pos_44, _cdy_ty_45), _cdy_n1_48)
            elif isinstance(_cdy_t265, core__Field):
                obj = _cdy_t265.obj
                field = _cdy_t265.field
                _cdy_pos_51 = _cdy_t265.pos
                _cdy_ty_52 = _cdy_t265.t
                _cdy_low_53 = lower__value(obj, n)
                return lower__Low(_cdy_low_53.stmts, core__Field(_cdy_low_53.expr, field, _cdy_pos_51, _cdy_ty_52), _cdy_low_53.n)
            elif isinstance(_cdy_t265, core__Assoc):
                _cdy_obj_54 = _cdy_t265.obj
                fields = _cdy_t265.fields
                _cdy_pos_56 = _cdy_t265.pos
                _cdy_ty_57 = _cdy_t265.t
                _cdy_t268 = lower__value_seq(((_cdy_obj_54,) + lower__field_vals(fields)), n)
                _cdy_stmts_58 = _cdy_t268[0]
                _cdy_vals_59 = _cdy_t268[1]
                _cdy_n1_60 = _cdy_t268[2]
                return lower__Low(_cdy_stmts_58, core__Assoc(cdy_rt.primitives.at(_cdy_vals_59, 0), lower__refill(fields, prelude__rest(_cdy_vals_59), ()), _cdy_pos_56, _cdy_ty_57), _cdy_n1_60)
            elif isinstance(_cdy_t265, core__The):
                x = _cdy_t265.expr
                e = x
                continue
            elif isinstance(_cdy_t265, core__MatchE):
                _cdy_ty_62 = _cdy_t265.t
                tmp = core__Temp(n, _cdy_ty_62)
                _cdy_t269 = lower__lower_match(e, 'value', tmp, cdy_rt.primitives.int_add(n, 1))
                _cdy_stmts_64 = _cdy_t269[0]
                _cdy_n1_65 = _cdy_t269[1]
                return lower__Low(_cdy_stmts_64, tmp, _cdy_n1_65)
            else:
                return lower__Low((), e, n)

def lower__lower_match(e: core__Expr, mode: str, tmp: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t270: object = e
    if isinstance(_cdy_t270, core__MatchE):
        subject = _cdy_t270.subject
        clauses = _cdy_t270.clauses
        default = _cdy_t270.default
        low = lower__value(subject, n)
        temp = core__Temp(low.n, core__ANY)
        _cdy_t271 = lower__lower_cases(clauses, mode, tmp, cdy_rt.primitives.int_add(low.n, 1))
        cases = _cdy_t271[0]
        n2 = _cdy_t271[1]
        _cdy_t272 = lower__lower_default(default, mode, tmp, n2)
        default_stmts = _cdy_t272[0]
        n3 = _cdy_t272[1]
        return ((low.stmts + (lower__SMatch(temp, low.expr, cases, default_stmts),)), n3)
    else:
        return cdy_rt.primitives.fail('internal error: lower: not a match')

def lower__lower_default(default: tuple[core__Expr, ...], mode: str, tmp: core__Expr, n: int) -> tuple[tuple[tuple[lower__Stmt, ...], ...], int]:
    if (len(default) == 0):
        return ((), n)
    else:
        _cdy_t273 = lower__lower_body(cdy_rt.primitives.at(default, 0), mode, tmp, n)
        stmts = _cdy_t273[0]
        n1 = _cdy_t273[1]
        return ((stmts,), n1)

def lower__lower_cases(clauses: tuple[core__Clause, ...], mode: str, tmp: core__Expr, n: int) -> tuple[tuple[lower__Case, ...], int]:
    def _cdy_t275(k: int, clause: core__Clause) -> tuple[int, lower__Case]:
        _cdy_t274 = lower__lower_body(clause.body, mode, tmp, k)
        body = _cdy_t274[0]
        k1 = _cdy_t274[1]
        return (k1, lower__Case(clause.pat, body))
    _cdy_t276 = cdy_rt.primitives.list_map_acc(_cdy_t275, n, clauses)
    n1 = _cdy_t276[0]
    cases = _cdy_t276[1]
    return (cases, n1)

def lower__lower_body(e: core__Expr, mode: str, tmp: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    if (mode == 'tail'):
        return lower__tail(e, n)
    elif (mode == 'effect'):
        return lower__effect(e, n)
    else:
        low = lower__value(e, n)
        return ((low.stmts + (lower__SAssign(tmp, low.expr),)), low.n)

def lower__value_fn(params: tuple[core__Expr, ...], body: core__Expr, pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    _cdy_t277 = lower__tail(body, n)
    stmts = _cdy_t277[0]
    n1 = _cdy_t277[1]
    _cdy_t278: object = (cdy_rt.primitives.at(stmts, 0) if (len(stmts) == 1) else lower__SExpr(core__NIL))
    if isinstance(_cdy_t278, lower__SReturn):
        result = _cdy_t278.val
        return lower__Low((), core__Lambda(params, result, pos, ty), n1)
    else:
        return lower__Low((lower__SLocalFunc(core__Temp(n1, ty), params, stmts, ty),), core__Temp(n1, ty), cdy_rt.primitives.int_add(n1, 1))

def lower__field_vals(fields: tuple[tuple[str, core__Expr], ...]) -> tuple[core__Expr, ...]:
    def _cdy_t280(field: tuple[str, core__Expr]) -> core__Expr:
        _cdy_t279 = field
        v = _cdy_t279[1]
        return v
    return cdy_rt.primitives.list_map(_cdy_t280, fields)

def lower__refill(fields: tuple[tuple[str, core__Expr], ...], vals: tuple[core__Expr, ...], acc: tuple[tuple[str, core__Expr], ...]) -> tuple[tuple[str, core__Expr], ...]:
    while True:
        if (len(fields) == 0):
            return acc
        else:
            _cdy_t281 = cdy_rt.primitives.at(fields, 0)
            f = _cdy_t281[0]
            fields, vals, acc = (prelude__rest(fields), prelude__rest(vals), (acc + ((f, cdy_rt.primitives.at(vals, 0)),)))
            continue

def lower__value_call(callee: core__Expr, args: tuple[core__Expr, ...], pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    if cdy_rt.primitives.list_contains(lower__prim_name(callee), ('and', 'or')):
        return lower__value_boolop(callee, args, pos, ty, n)
    else:
        _cdy_t282 = lower__value_seq(((callee,) + args), n)
        stmts = _cdy_t282[0]
        items = _cdy_t282[1]
        n1 = _cdy_t282[2]
        return lower__Low(stmts, core__Call(cdy_rt.primitives.at(items, 0), prelude__rest(items), pos, ty), n1)

def lower__prim_name(e: core__Expr) -> str:
    _cdy_t283: object = e
    if isinstance(_cdy_t283, core__Prim):
        name = _cdy_t283.name
        return name
    else:
        return ''

def lower__value_boolop(op: core__Expr, args: tuple[core__Expr, ...], pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    _cdy_t284 = lower__low_all(args, n)
    lows = _cdy_t284[0]
    n1 = _cdy_t284[1]
    first = cdy_rt.primitives.at(lows, 0)
    later = prelude__rest(lows)
    if lower__has_stmts(later):
        tmp = core__Temp(n1, ty)
        return lower__Low((first.stmts + (lower__SAssign(tmp, first.expr),) + (lower__guard(op, tmp, lower__guarded(op, later, tmp)),)), tmp, cdy_rt.primitives.int_add(n1, 1))
    else:
        return lower__Low(first.stmts, core__Call(op, lower__low_exprs(lows), pos, ty), n1)

def lower__guarded(op: core__Expr, lows: tuple[lower__Low, ...], tmp: core__Expr) -> tuple[lower__Stmt, ...]:
    low = cdy_rt.primitives.at(lows, 0)
    assign = (low.stmts + (lower__SAssign(tmp, low.expr),))
    if (len(lows) == 1):
        return assign
    else:
        return (assign + (lower__guard(op, tmp, lower__guarded(op, prelude__rest(lows), tmp)),))

def lower__guard(op: core__Expr, tmp: core__Expr, body: tuple[lower__Stmt, ...]) -> lower__Stmt:
    return lower__SIf((tmp if (lower__prim_name(op) == 'and') else core__Call(core__Prim('not', form__NOWHERE, core__ANY), (tmp,), form__NOWHERE, core__ANY)), body, ())

def lower__low_exprs(lows: tuple[lower__Low, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.list_map((lambda low: low.expr), lows)

def lower__value_seq(exprs: tuple[core__Expr, ...], n: int) -> tuple[tuple[lower__Stmt, ...], tuple[core__Expr, ...], int]:
    _cdy_t285 = lower__low_all(exprs, n)
    lows = _cdy_t285[0]
    n1 = _cdy_t285[1]
    return lower__seq_build(lows, n1, (), ())

def lower__low_all(exprs: tuple[core__Expr, ...], n: int) -> tuple[tuple[lower__Low, ...], int]:
    def _cdy_t286(k: int, e: core__Expr) -> tuple[int, lower__Low]:
        low = lower__value(e, k)
        return (low.n, low)
    _cdy_t287 = cdy_rt.primitives.list_map_acc(_cdy_t286, n, exprs)
    n1 = _cdy_t287[0]
    lows = _cdy_t287[1]
    return (lows, n1)

def lower__has_stmts(lows: tuple[lower__Low, ...]) -> bool:
    while True:
        if (len(lows) == 0):
            return False
        elif (len(cdy_rt.primitives.at(lows, 0).stmts) > 0):
            return True
        else:
            lows = prelude__rest(lows)
            continue

def lower__seq_build(lows: tuple[lower__Low, ...], n: int, stmts: tuple[lower__Stmt, ...], out: tuple[core__Expr, ...]) -> tuple[tuple[lower__Stmt, ...], tuple[core__Expr, ...], int]:
    while True:
        if (len(lows) == 0):
            return (stmts, out, n)
        else:
            low = cdy_rt.primitives.at(lows, 0)
            later = prelude__rest(lows)
            if (lower__has_stmts(later) and (not lower__is_simple(low.expr))):
                lows, n, stmts, out = (later, cdy_rt.primitives.int_add(n, 1), (stmts + low.stmts + (lower__SAssign(core__Temp(n, low.expr.t), low.expr),)), (out + (core__Temp(n, low.expr.t),)))
                continue
            else:
                lows, stmts, out = (later, (stmts + low.stmts), (out + (low.expr,)))
                continue

def lower__value_if(test: core__Expr, then: core__Expr, other: core__Expr, pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    t = lower__value(test, n)
    a = lower__value(then, t.n)
    b = lower__value(other, a.n)
    if ((len(a.stmts) == 0) and (len(b.stmts) == 0)):
        return lower__Low(t.stmts, core__If(t.expr, a.expr, b.expr, pos, ty), b.n)
    elif lower__is_if_into(b.stmts, b.expr):
        tmp = b.expr
        return lower__Low((t.stmts + (lower__SIf(t.expr, (a.stmts + (lower__SAssign(tmp, a.expr),)), b.stmts),)), tmp, b.n)
    else:
        _cdy_tmp_173 = core__Temp(b.n, ty)
        return lower__Low((t.stmts + (lower__SIf(t.expr, (a.stmts + (lower__SAssign(_cdy_tmp_173, a.expr),)), (b.stmts + (lower__SAssign(_cdy_tmp_173, b.expr),))),)), _cdy_tmp_173, cdy_rt.primitives.int_add(b.n, 1))

def lower__is_if_into(stmts: tuple[lower__Stmt, ...], e: core__Expr) -> bool:
    _cdy_t292 = (len(stmts) == 1)
    if _cdy_t292:
        _cdy_t289: object = cdy_rt.primitives.at(stmts, 0)
        if isinstance(_cdy_t289, lower__SIf):
            _cdy_t288 = True
        else:
            _cdy_t288 = False
        _cdy_t292 = _cdy_t288
        if _cdy_t292:
            _cdy_t291: object = e
            if isinstance(_cdy_t291, core__Temp):
                _cdy_t290 = True
            else:
                _cdy_t290 = False
            _cdy_t292 = _cdy_t290
    return _cdy_t292

def lower__all_but_last(exprs: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.slice_(exprs, 0, cdy_rt.primitives.int_sub(len(exprs), 1))

def lower__last_of(exprs: tuple[core__Expr, ...]) -> core__Expr:
    return cdy_rt.primitives.at(exprs, cdy_rt.primitives.int_sub(len(exprs), 1))

def lower__value_do(body: tuple[core__Expr, ...], n: int) -> lower__Low:
    _cdy_t293 = lower__effect_all(lower__all_but_last(body), n)
    stmts = _cdy_t293[0]
    n1 = _cdy_t293[1]
    low = lower__value(lower__last_of(body), n1)
    return lower__Low((stmts + low.stmts), low.expr, low.n)

def lower__tail(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    if lower__is_applied(e):
        _cdy_t294 = lower__bind_applied(e, n)
        stmts = _cdy_t294[0]
        body = _cdy_t294[1]
        n1 = _cdy_t294[2]
        _cdy_t295 = lower__tail(body, n1)
        more = _cdy_t295[0]
        n2 = _cdy_t295[1]
        return ((stmts + more), n2)
    else:
        return lower__tail_plain(e, n)

def lower__tail_plain(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t296: object = e
    if isinstance(_cdy_t296, core__If):
        test = _cdy_t296.test
        then = _cdy_t296.then
        other = _cdy_t296.other
        t = lower__value(test, n)
        _cdy_t297 = lower__tail(then, t.n)
        a = _cdy_t297[0]
        n1 = _cdy_t297[1]
        _cdy_t298 = lower__tail(other, n1)
        b = _cdy_t298[0]
        n2 = _cdy_t298[1]
        return ((t.stmts + (lower__SIf(t.expr, a, b),)), n2)
    elif isinstance(_cdy_t296, core__Do):
        body = _cdy_t296.body
        _cdy_t299 = lower__effect_all(lower__all_but_last(body), n)
        stmts = _cdy_t299[0]
        _cdy_n1_202 = _cdy_t299[1]
        _cdy_t300 = lower__tail(lower__last_of(body), _cdy_n1_202)
        last = _cdy_t300[0]
        _cdy_n2_204 = _cdy_t300[1]
        return ((stmts + last), _cdy_n2_204)
    elif isinstance(_cdy_t296, core__MatchE):
        return lower__lower_match(e, 'tail', core__NIL, n)
    else:
        low = lower__value(e, n)
        return ((low.stmts + (lower__SReturn(low.expr),)), low.n)

def lower__effect(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    if lower__is_applied(e):
        _cdy_t301 = lower__bind_applied(e, n)
        stmts = _cdy_t301[0]
        body = _cdy_t301[1]
        n1 = _cdy_t301[2]
        _cdy_t302 = lower__effect(body, n1)
        more = _cdy_t302[0]
        n2 = _cdy_t302[1]
        return ((stmts + more), n2)
    else:
        return lower__effect_plain(e, n)

def lower__effect_plain(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t303: object = e
    if isinstance(_cdy_t303, core__If):
        test = _cdy_t303.test
        then = _cdy_t303.then
        other = _cdy_t303.other
        t = lower__value(test, n)
        _cdy_t304 = lower__effect(then, t.n)
        a = _cdy_t304[0]
        n1 = _cdy_t304[1]
        _cdy_t305 = lower__effect(other, n1)
        b = _cdy_t305[0]
        n2 = _cdy_t305[1]
        return ((t.stmts + (lower__SIf(t.expr, a, b),)), n2)
    elif isinstance(_cdy_t303, core__Do):
        body = _cdy_t303.body
        return lower__effect_all(body, n)
    elif isinstance(_cdy_t303, core__MatchE):
        return lower__lower_match(e, 'effect', core__NIL, n)
    else:
        if lower__is_simple(e):
            return ((), n)
        else:
            low = lower__value(e, n)
            return ((low.stmts + (lower__SExpr(low.expr),)), low.n)

def lower__effect_all(exprs: tuple[core__Expr, ...], n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    def _cdy_t307(k: int, e: core__Expr) -> tuple[int, tuple[lower__Stmt, ...]]:
        _cdy_t306 = lower__effect(e, k)
        stmts = _cdy_t306[0]
        k1 = _cdy_t306[1]
        return (k1, stmts)
    _cdy_t308 = cdy_rt.primitives.list_map_acc(_cdy_t307, n, exprs)
    n1 = _cdy_t308[0]
    parts = _cdy_t308[1]
    return (cdy_rt.primitives.list_concat(parts), n1)

def lower__returns_unit(t: core__CType) -> bool:
    _cdy_t309: object = t
    if isinstance(_cdy_t309, core__TFn):
        ret = _cdy_t309.ret
        _cdy_t310: object = ret
        if isinstance(_cdy_t310, core__TCon):
            m = _cdy_t310.module
            name = _cdy_t310.name
            return ((m == core__SYSTEM) and (name == 'Unit'))
        else:
            return False
    else:
        return False

def lower__lower_top(top: core__Top, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t311: object = top
    if isinstance(_cdy_t311, core__TDeft):
        m = _cdy_t311.module
        name = _cdy_t311.name
        tvars = _cdy_t311.tvars
        fields = _cdy_t311.fields
        return ((lower__SRecord(m, name, tvars, fields),), n)
    elif isinstance(_cdy_t311, core__TDeftSum):
        _cdy_m_243 = _cdy_t311.module
        _cdy_name_244 = _cdy_t311.name
        _cdy_tvars_245 = _cdy_t311.tvars
        variants = _cdy_t311.variants
        return ((lower__SSum(_cdy_m_243, _cdy_name_244, _cdy_tvars_245, variants),), n)
    elif isinstance(_cdy_t311, core__TDef):
        _cdy_m_247 = _cdy_t311.module
        _cdy_name_248 = _cdy_t311.name
        init = _cdy_t311.init
        t = _cdy_t311.t
        low = lower__value(init, n)
        return ((low.stmts + (lower__SDefAssign(_cdy_m_247, _cdy_name_248, low.expr, t),)), low.n)
    elif isinstance(_cdy_t311, core__TDefn):
        _cdy_m_252 = _cdy_t311.module
        _cdy_name_253 = _cdy_t311.name
        params = _cdy_t311.params
        body = _cdy_t311.body
        _cdy_t_256 = _cdy_t311.t
        _cdy_t312 = (lower__effect(body, n) if lower__returns_unit(_cdy_t_256) else lower__tail(body, n))
        stmts = _cdy_t312[0]
        n1 = _cdy_t312[1]
        return ((lower__SFunc(_cdy_m_252, _cdy_name_253, params, (stmts if core__is_variadic(_cdy_t_256) else lower__loop_tail_calls(core__global_key(_cdy_m_252, _cdy_name_253), params, stmts, lower__returns_unit(_cdy_t_256))), _cdy_t_256),), n1)
    elif isinstance(_cdy_t311, core__TExpr):
        e = _cdy_t311.expr
        return lower__effect(e, n)
    else:
        return (lower__NO_STMTS, n)
lower__NO_STMTS: tuple[lower__Stmt, ...] = ()

def lower__loop_tail_calls(name: str, params: tuple[core__Expr, ...], body: tuple[lower__Stmt, ...], unit: bool) -> tuple[lower__Stmt, ...]:
    if lower__stmts_have_closure(body):
        return body
    else:
        looped = lower__retail_all(body, name, params)
        if (looped == body):
            return body
        else:
            return (lower__SLoop(((looped + (lower__SReturn(core__NIL),)) if unit else looped)),)

def lower__retail_all(stmts: tuple[lower__Stmt, ...], name: str, params: tuple[core__Expr, ...]) -> tuple[lower__Stmt, ...]:
    if (len(stmts) == 0):
        return stmts
    else:
        return (cdy_rt.primitives.slice_(stmts, 0, cdy_rt.primitives.int_sub(len(stmts), 1)) + lower__retail(cdy_rt.primitives.at(stmts, cdy_rt.primitives.int_sub(len(stmts), 1)), name, params))

def lower__retail(s: lower__Stmt, name: str, params: tuple[core__Expr, ...]) -> tuple[lower__Stmt, ...]:
    _cdy_t313: object = s
    if isinstance(_cdy_t313, lower__SReturn):
        val = _cdy_t313.val
        if lower__is_self_call(val, name, params):
            return lower__jump(params, lower__call_args(val))
        else:
            return (s,)
    elif isinstance(_cdy_t313, lower__SExpr):
        e = _cdy_t313.expr
        if lower__is_self_call(e, name, params):
            return lower__jump(params, lower__call_args(e))
        else:
            return (s,)
    elif isinstance(_cdy_t313, lower__SIf):
        test = _cdy_t313.test
        then = _cdy_t313.then
        other = _cdy_t313.other
        return (lower__SIf(test, lower__retail_all(then, name, params), lower__retail_all(other, name, params)),)
    elif isinstance(_cdy_t313, lower__SMatch):
        temp = _cdy_t313.temp
        subject = _cdy_t313.subject
        cases = _cdy_t313.cases
        default = _cdy_t313.default
        return (lower__SMatch(temp, subject, lower__retail_cases(cases, name, params), lower__retail_lists(default, name, params)),)
    else:
        return (s,)

def lower__retail_cases(cases: tuple[lower__Case, ...], name: str, params: tuple[core__Expr, ...]) -> tuple[lower__Case, ...]:
    return cdy_rt.primitives.list_map((lambda c: c._replace(body=lower__retail_all(c.body, name, params))), cases)

def lower__retail_lists(lists: tuple[tuple[lower__Stmt, ...], ...], name: str, params: tuple[core__Expr, ...]) -> tuple[tuple[lower__Stmt, ...], ...]:
    return cdy_rt.primitives.list_map((lambda stmts: lower__retail_all(stmts, name, params)), lists)

def lower__is_self_call(e: core__Expr, name: str, params: tuple[core__Expr, ...]) -> bool:
    _cdy_t314: object = e
    if isinstance(_cdy_t314, core__Call):
        callee = _cdy_t314.callee
        args = _cdy_t314.args
        _cdy_t315: object = callee
        if isinstance(_cdy_t315, core__Global):
            m = _cdy_t315.module
            g = _cdy_t315.name
            return ((core__global_key(m, g) == name) and (len(args) == len(params)))
        else:
            return False
    else:
        return False

def lower__call_args(e: core__Expr) -> tuple[core__Expr, ...]:
    _cdy_t316: object = e
    if isinstance(_cdy_t316, core__Call):
        args = _cdy_t316.args
        return args
    else:
        return ()

def lower__jump(params: tuple[core__Expr, ...], args: tuple[core__Expr, ...]) -> tuple[lower__Stmt, ...]:
    _cdy_t317 = lower__changed(params, args, (), ())
    targets = _cdy_t317[0]
    vals = _cdy_t317[1]
    if (len(targets) == 0):
        return (lower__SContinue(),)
    else:
        return ((lower__SRebind(targets, vals),) + (lower__SContinue(),))

def lower__same_local(param: core__Expr, e: core__Expr) -> bool:
    _cdy_t318: object = param
    if isinstance(_cdy_t318, core__Local):
        name = _cdy_t318.name
        id_ = _cdy_t318.id_
        _cdy_t319: object = e
        if isinstance(_cdy_t319, core__Local):
            other = _cdy_t319.name
            oid = _cdy_t319.id_
            return ((name == other) and (id_ == oid))
        else:
            return False
    else:
        return False

def lower__changed(params: tuple[core__Expr, ...], args: tuple[core__Expr, ...], targets: tuple[core__Expr, ...], vals: tuple[core__Expr, ...]) -> tuple[tuple[core__Expr, ...], tuple[core__Expr, ...]]:
    while True:
        if (len(params) == 0):
            return (targets, vals)
        elif lower__same_local(cdy_rt.primitives.at(params, 0), cdy_rt.primitives.at(args, 0)):
            params, args = (prelude__rest(params), prelude__rest(args))
            continue
        else:
            params, args, targets, vals = (prelude__rest(params), prelude__rest(args), (targets + (cdy_rt.primitives.at(params, 0),)), (vals + (cdy_rt.primitives.at(args, 0),)))
            continue

def lower__stmts_have_closure(stmts: tuple[lower__Stmt, ...]) -> bool:
    while True:
        if (len(stmts) == 0):
            return False
        elif lower__stmt_has_closure(cdy_rt.primitives.at(stmts, 0)):
            return True
        else:
            stmts = prelude__rest(stmts)
            continue

def lower__stmt_has_closure(s: lower__Stmt) -> bool:
    _cdy_t320: object = s
    if isinstance(_cdy_t320, lower__SLocalFunc):
        return True
    elif isinstance(_cdy_t320, lower__SAssign):
        target = _cdy_t320.target
        val = _cdy_t320.val
        return (lower__has_lambda(target) or lower__has_lambda(val))
    elif isinstance(_cdy_t320, lower__SDefAssign):
        _cdy_val_315 = _cdy_t320.val
        return lower__has_lambda(_cdy_val_315)
    elif isinstance(_cdy_t320, lower__SExpr):
        e = _cdy_t320.expr
        return lower__has_lambda(e)
    elif isinstance(_cdy_t320, lower__SReturn):
        _cdy_val_317 = _cdy_t320.val
        return lower__has_lambda(_cdy_val_317)
    elif isinstance(_cdy_t320, lower__SIf):
        test = _cdy_t320.test
        then = _cdy_t320.then
        other = _cdy_t320.other
        return (lower__has_lambda(test) or lower__stmts_have_closure(then) or lower__stmts_have_closure(other))
    elif isinstance(_cdy_t320, lower__SMatch):
        subject = _cdy_t320.subject
        cases = _cdy_t320.cases
        default = _cdy_t320.default
        return (lower__has_lambda(subject) or lower__cases_have_closure(cases) or lower__lists_have_closure(default))
    elif isinstance(_cdy_t320, lower__SLoop):
        body = _cdy_t320.body
        return lower__stmts_have_closure(body)
    elif isinstance(_cdy_t320, lower__SRebind):
        vals = _cdy_t320.vals
        return lower__any_lambda(vals)
    else:
        return False

def lower__cases_have_closure(cases: tuple[lower__Case, ...]) -> bool:
    while True:
        if (len(cases) == 0):
            return False
        elif lower__stmts_have_closure(cdy_rt.primitives.at(cases, 0).body):
            return True
        else:
            cases = prelude__rest(cases)
            continue

def lower__lists_have_closure(lists: tuple[tuple[lower__Stmt, ...], ...]) -> bool:
    while True:
        if (len(lists) == 0):
            return False
        elif lower__stmts_have_closure(cdy_rt.primitives.at(lists, 0)):
            return True
        else:
            lists = prelude__rest(lists)
            continue

def lower__any_lambda(exprs: tuple[core__Expr, ...]) -> bool:
    while True:
        if (len(exprs) == 0):
            return False
        elif lower__has_lambda(cdy_rt.primitives.at(exprs, 0)):
            return True
        else:
            exprs = prelude__rest(exprs)
            continue

def lower__has_lambda(e: core__Expr) -> bool:
    while True:
        _cdy_t321: object = e
        if isinstance(_cdy_t321, core__Lambda):
            return True
        elif isinstance(_cdy_t321, core__Call):
            callee = _cdy_t321.callee
            args = _cdy_t321.args
            return (lower__has_lambda(callee) or lower__any_lambda(args))
        elif isinstance(_cdy_t321, core__If):
            test = _cdy_t321.test
            then = _cdy_t321.then
            other = _cdy_t321.other
            return (lower__has_lambda(test) or lower__has_lambda(then) or lower__has_lambda(other))
        elif isinstance(_cdy_t321, core__Do):
            body = _cdy_t321.body
            return lower__any_lambda(body)
        elif isinstance(_cdy_t321, core__Tuple):
            items = _cdy_t321.items
            return lower__any_lambda(items)
        elif isinstance(_cdy_t321, core__ListOf):
            _cdy_items_337 = _cdy_t321.items
            return lower__any_lambda(_cdy_items_337)
        elif isinstance(_cdy_t321, core__Field):
            obj = _cdy_t321.obj
            e = obj
            continue
        elif isinstance(_cdy_t321, core__Assoc):
            _cdy_obj_339 = _cdy_t321.obj
            fields = _cdy_t321.fields
            return (lower__has_lambda(_cdy_obj_339) or lower__any_lambda(lower__field_vals(fields)))
        elif isinstance(_cdy_t321, core__MatchE):
            subject = _cdy_t321.subject
            e = subject
            continue
        elif isinstance(_cdy_t321, core__The):
            x = _cdy_t321.expr
            e = x
            continue
        else:
            return False

def lower__lower_program(tops: tuple[core__Top, ...], n: int) -> tuple[lower__Stmt, ...]:
    def _cdy_t323(k: int, top: core__Top) -> tuple[int, tuple[lower__Stmt, ...]]:
        _cdy_t322 = lower__lower_top(top, k)
        stmts = _cdy_t322[0]
        k1 = _cdy_t322[1]
        return (k1, stmts)
    _cdy_t324 = cdy_rt.primitives.list_map_acc(_cdy_t323, n, tops)
    last = _cdy_t324[0]
    parts = _cdy_t324[1]
    return cdy_rt.primitives.list_concat(parts)

class py_emit__Env(_cdy_NamedTuple):
    globals_: cdy_rt.kernel.Table[str, str]
    locals_: cdy_rt.kernel.Table[int, str]
    taken: cdy_rt.kernel.Table[str, bool]
    generic: cdy_rt.kernel.Table[str, tuple[str, ...]]
    spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]]
    narrowed: cdy_rt.kernel.Table[int, tuple[str, tuple[str, ...]]]
    fields: cdy_rt.kernel.Table[str, tuple[core__CType, ...]]
    top: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(py_emit__Env, 'Env', (), (('table.Table', 'String', 'String'), ('table.Table', 'Int', 'String'), ('table.Table', 'String', 'Bool'), ('table.Table', 'String', ('List', 'String')), ('table.Table', 'String', ('Tup', 'String', 'String', 'String')), ('table.Table', 'Int', ('Tup', 'String', ('List', 'String'))), ('table.Table', 'String', ('List', 'core.CType')), 'String'))
py_emit__HEADER: str = 'from __future__ import annotations\n\nfrom collections.abc import Callable as _cdy_Callable, Mapping as _cdy_Mapping\nfrom typing import Any as _cdy_Any, NamedTuple as _cdy_NamedTuple, cast as _cdy_cast\n'

def py_emit__comma_join(strs: tuple[str, ...]) -> str:
    return cdy_rt.primitives.join(strs, ', ')

def py_emit__line(level: int, text: str) -> str:
    return (py_emit__indent(level) + text + '\n')
py_emit__INDENT_STEP: str = '    '

def py_emit__indent(level: int) -> str:
    if (level <= 0):
        return ''
    else:
        return (py_emit__INDENT_STEP + py_emit__indent(cdy_rt.primitives.int_sub(level, 1)))
py_emit__PY_IMPORTS: tuple[str, ...] = ('math', 'cdy_rt.spelling', 'cdy_rt.primitives', 'cdy_rt.kernel')

def py_emit__name_set(names: tuple[str, ...]) -> cdy_rt.kernel.Table[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, n: cdy_rt.kernel.table_set(acc, n, True)), cdy_rt.kernel.TABLE_EMPTY, names)
py_emit__PY_RESERVED: cdy_rt.kernel.Table[str, bool] = py_emit__name_set((('ArithmeticError', 'AssertionError', 'AttributeError', 'BaseException', 'BaseExceptionGroup', 'BlockingIOError', 'BrokenPipeError', 'BufferError', 'BytesWarning', 'ChildProcessError', 'ConnectionAbortedError', 'ConnectionError', 'ConnectionRefusedError', 'ConnectionResetError', 'DeprecationWarning', 'EOFError', 'Ellipsis', 'EncodingWarning', 'EnvironmentError', 'Exception', 'ExceptionGroup', 'False', 'FileExistsError', 'FileNotFoundError', 'FloatingPointError', 'FutureWarning', 'GeneratorExit', 'IOError', 'ImportError', 'ImportWarning', 'IndentationError', 'IndexError', 'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 'LookupError', 'MemoryError', 'ModuleNotFoundError', 'NameError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedError', 'OSError', 'OverflowError', 'PendingDeprecationWarning', 'PermissionError', 'ProcessLookupError', 'PythonFinalizationError', 'RecursionError', 'ReferenceError', 'ResourceWarning', 'RuntimeError', 'RuntimeWarning', 'StopAsyncIteration', 'StopIteration', 'SyntaxError', 'SyntaxWarning', 'SystemError', 'SystemExit', 'TabError', 'TimeoutError', 'True', 'TypeError', 'UnboundLocalError', 'UnicodeDecodeError', 'UnicodeEncodeError', 'UnicodeError', 'UnicodeTranslateError', 'UnicodeWarning', 'UserWarning', 'ValueError', 'Warning', 'ZeroDivisionError', '_IncompleteInputError', '__build_class__', '__debug__', '__doc__', '__import__', '__loader__', '__name__', '__package__', '__spec__', 'abs', 'aiter', 'all', 'and', 'anext', 'any', 'as', 'ascii', 'assert', 'async', 'await', 'bin', 'bool', 'break', 'breakpoint', 'bytearray', 'bytes', 'callable', 'chr', 'class', 'classmethod', 'compile', 'complex', 'continue', 'copyright', 'credits', 'def', 'del', 'delattr', 'dict', 'dir', 'divmod', 'elif', 'else', 'enumerate', 'eval', 'except', 'exec', 'exit', 'filter', 'finally', 'float', 'for', 'format', 'from', 'frozenset', 'getattr', 'global', 'globals', 'hasattr', 'hash', 'help', 'hex', 'id', 'if', 'import', 'in', 'input', 'int', 'is', 'isinstance', 'issubclass', 'iter', 'lambda', 'len', 'license', 'list', 'locals', 'map', 'max', 'memoryview', 'min', 'next', 'nonlocal', 'not', 'object', 'oct', 'open', 'or', 'ord', 'pass', 'pow', 'print', 'property', 'quit', 'raise', 'range', 'repr', 'return', 'reversed', 'round', 'set', 'setattr', 'slice', 'sorted', 'staticmethod', 'str', 'sum', 'super', 'try', 'tuple', 'type', 'vars', 'while', 'with', 'yield', 'zip') + ('math', 'cdy_rt')))
py_emit__MANGLED: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.table_set(cdy_rt.kernel.table_set(cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, '-', '_'), '?', '_p'), '!', '_x')

def py_emit__py_mangle(name: str) -> str:
    out = py_emit__mangle_chars(name, 0, '')
    if (cdy_rt.kernel.table_has(py_emit__PY_RESERVED, out) or cdy_rt.primitives.starts_with(out, '_cdy_')):
        return (out + '_')
    else:
        return out

def py_emit__mangle_chars(name: str, i: int, acc: str) -> str:
    while True:
        if (i == len(name)):
            return acc
        else:
            i, acc = (cdy_rt.primitives.int_add(i, 1), (acc + py_emit__mangle_char(cdy_rt.primitives.substring(name, i, cdy_rt.primitives.int_add(i, 1)))))
            continue

def py_emit__mangle_char(ch: str) -> str:
    if (('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9') or (ch == '_')):
        return ch
    elif cdy_rt.kernel.table_has(py_emit__MANGLED, ch):
        return cdy_rt.kernel.table_at(py_emit__MANGLED, ch)
    else:
        return ('_u' + py_emit__hex(cdy_rt.primitives.code(ch), 4))
py_emit__HEX_DIGITS: str = '0123456789abcdef'

def py_emit__hex(n: int, width: int) -> str:
    digit = cdy_rt.primitives.substring(py_emit__HEX_DIGITS, cdy_rt.primitives.int_sub(n, cdy_rt.primitives.int_mul(16, cdy_rt.primitives.int_quot(n, 16))), cdy_rt.primitives.int_add(cdy_rt.primitives.int_sub(n, cdy_rt.primitives.int_mul(16, cdy_rt.primitives.int_quot(n, 16))), 1))
    if ((n < 16) and (width <= 1)):
        return digit
    else:
        return (py_emit__hex(cdy_rt.primitives.int_quot(n, 16), cdy_rt.primitives.int_sub(width, 1)) + digit)

def py_emit__py_str(s: str) -> str:
    q = ('"' if (cdy_rt.primitives.str_contains("'", s) and (not cdy_rt.primitives.str_contains('"', s))) else "'")
    return (q + py_emit__escape_chars(s, q, 0, '') + q)

def py_emit__escape_chars(s: str, q: str, i: int, acc: str) -> str:
    while True:
        if (i == len(s)):
            return acc
        else:
            i, acc = (cdy_rt.primitives.int_add(i, 1), (acc + py_emit__escape_char(cdy_rt.primitives.substring(s, i, cdy_rt.primitives.int_add(i, 1)), q)))
            continue

def py_emit__escape_char(ch: str, q: str) -> str:
    code = cdy_rt.primitives.code(ch)
    if ((ch == q) or (ch == '\\')):
        return ('\\' + ch)
    elif (ch == '\n'):
        return '\\n'
    elif (ch == '\r'):
        return '\\r'
    elif (ch == '\t'):
        return '\\t'
    elif ((code < 32) or (127 <= code <= 160)):
        return ('\\x' + py_emit__hex(code, 2))
    else:
        return ch

def py_emit__spelled_in(module: str, name: str, top: str) -> str:
    if ((module == '') or (module == top)):
        return name
    else:
        return (module + '__' + name)

def py_emit__spelled(module: str, name: str, env: py_emit__Env) -> str:
    return py_emit__spelled_in(module, name, env.top)

def py_emit__py_global_name(module: str, name: str, top: str) -> str:
    return py_emit__py_mangle(py_emit__spelled_in(module, name, top))

def py_emit__global_py(module: str, name: str, env: py_emit__Env) -> str:
    return cdy_rt.kernel.table_at(env.globals_, core__global_key(module, name))

def py_emit__global_names(tops: tuple[core__Top, ...], start: py_emit__Env) -> py_emit__Env:
    return cdy_rt.primitives.list_fold((lambda env, top: py_emit__add_globals(py_emit__top_module_of(top), py_emit__top_names_of(top), env)), start, tops)

def py_emit__add_globals(module: str, names: tuple[str, ...], start: py_emit__Env) -> py_emit__Env:
    def _cdy_t325(env: py_emit__Env, name: str) -> py_emit__Env:
        key = core__global_key(module, name)
        py = py_emit__py_global_name(module, name, env.top)
        if (cdy_rt.kernel.table_has(env.taken, py) and (not cdy_rt.kernel.table_has(env.globals_, key))):
            return cdy_rt.primitives.fail((py_emit__candy_name(py_emit__holder(py, tuple(cdy_rt.kernel.table_keys(env.globals_)), env.globals_), env) + ' and ' + py_emit__candy_name(key, env) + ' are one name in Python (' + py + ')'))
        else:
            return env._replace(globals_=cdy_rt.kernel.table_set(env.globals_, key, py), taken=cdy_rt.kernel.table_set(env.taken, py, True))
    return cdy_rt.primitives.list_fold(_cdy_t325, start, names)

def py_emit__holder(py: str, names: tuple[str, ...], globals_: cdy_rt.kernel.Table[str, str]) -> str:
    return prelude__with_default(py, prelude__find((lambda n: (cdy_rt.kernel.table_at(globals_, n) == py)), names))

def py_emit__candy_name(key: str, env: py_emit__Env) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    name = cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))
    if ((len(parts) == 1) or (cdy_rt.primitives.at(parts, 0) == env.top)):
        return name
    else:
        return (name + ' (from module ' + cdy_rt.primitives.at(parts, 0) + ')')

def py_emit__top_names_of(top: core__Top) -> tuple[str, ...]:
    _cdy_t326: object = top
    if isinstance(_cdy_t326, core__TDeftSum):
        name = _cdy_t326.name
        variants = _cdy_t326.variants
        return ((name,) + py_emit__variant_list_names(variants))
    else:
        if (py_emit__top_name(top) == ''):
            return ()
        else:
            return (py_emit__top_name(top),)

def py_emit__variant_list_names(variants: tuple[core__Variant, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda v: v.name), variants)

def py_emit__top_name(top: core__Top) -> str:
    _cdy_t327: object = top
    if isinstance(_cdy_t327, core__TDeft):
        name = _cdy_t327.name
        return name
    elif isinstance(_cdy_t327, core__TDef):
        _cdy_name_63 = _cdy_t327.name
        return _cdy_name_63
    elif isinstance(_cdy_t327, core__TDefn):
        _cdy_name_64 = _cdy_t327.name
        return _cdy_name_64
    else:
        return ''

def py_emit__top_module_of(top: core__Top) -> str:
    _cdy_t328: object = top
    if isinstance(_cdy_t328, core__TDeft):
        m = _cdy_t328.module
        return m
    elif isinstance(_cdy_t328, core__TDeftSum):
        _cdy_m_67 = _cdy_t328.module
        return _cdy_m_67
    elif isinstance(_cdy_t328, core__TDef):
        _cdy_m_68 = _cdy_t328.module
        return _cdy_m_68
    elif isinstance(_cdy_t328, core__TDefn):
        _cdy_m_69 = _cdy_t328.module
        return _cdy_m_69
    else:
        return ''

def py_emit__generic_variants(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, tuple[str, ...]]:
    return cdy_rt.primitives.list_fold((lambda m, top: py_emit__generic_sum(top, m)), cdy_rt.kernel.TABLE_EMPTY, tops)

def py_emit__generic_sum(top: core__Top, acc: cdy_rt.kernel.Table[str, tuple[str, ...]]) -> cdy_rt.kernel.Table[str, tuple[str, ...]]:
    _cdy_t329: object = top
    if isinstance(_cdy_t329, core__TDeftSum):
        module = _cdy_t329.module
        tvars = _cdy_t329.tvars
        variants = _cdy_t329.variants
        if (len(tvars) == 0):
            return acc
        else:
            return cdy_rt.primitives.list_fold((lambda m, v: cdy_rt.kernel.table_set(m, core__global_key(module, v.name), py_emit__generic_fields(v.fields))), acc, variants)
    else:
        return acc

def py_emit__deft_field_types(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, tuple[core__CType, ...]]:
    return cdy_rt.primitives.list_fold((lambda m, top: py_emit__top_field_types(top, m)), cdy_rt.kernel.TABLE_EMPTY, tops)

def py_emit__top_field_types(top: core__Top, acc: cdy_rt.kernel.Table[str, tuple[core__CType, ...]]) -> cdy_rt.kernel.Table[str, tuple[core__CType, ...]]:
    _cdy_t330: object = top
    if isinstance(_cdy_t330, core__TDeft):
        module = _cdy_t330.module
        name = _cdy_t330.name
        fields = _cdy_t330.fields
        return cdy_rt.kernel.table_set(acc, core__global_key(module, name), py_emit__field_types(fields))
    elif isinstance(_cdy_t330, core__TDeftSum):
        _cdy_module_88 = _cdy_t330.module
        _cdy_name_89 = _cdy_t330.name
        variants = _cdy_t330.variants
        return cdy_rt.primitives.list_fold((lambda m, v: cdy_rt.kernel.table_set(m, core__global_key(_cdy_module_88, v.name), py_emit__field_types(v.fields))), cdy_rt.kernel.table_set(acc, core__global_key(_cdy_module_88, _cdy_name_89), cdy_rt.primitives.list_map((lambda v: core__TCon(_cdy_module_88, v.name, ())), variants)), variants)
    else:
        return acc

def py_emit__generic_fields(fields: tuple[tuple[str, core__CType], ...]) -> tuple[str, ...]:
    def _cdy_t332(f: tuple[str, core__CType]) -> str:
        _cdy_t331 = f
        name = _cdy_t331[0]
        _t = _cdy_t331[1]
        return name
    def _cdy_t334(f: tuple[str, core__CType]) -> bool:
        _cdy_t333 = f
        _name = _cdy_t333[0]
        t = _cdy_t333[1]
        return (len(py_emit__type_vars((t,), ())) > 0)
    return cdy_rt.primitives.list_map(_cdy_t332, cdy_rt.primitives.list_filter(_cdy_t334, fields))

def py_emit__local_py(name: str, id_: int, env: py_emit__Env) -> str:
    if cdy_rt.kernel.table_has(env.locals_, id_):
        return cdy_rt.kernel.table_at(env.locals_, id_)
    else:
        return cdy_rt.primitives.fail(('internal error: emit: local ' + name + ' has no Python name'))

def py_emit__bind_locals(locs: tuple[core__Expr, ...], start: py_emit__Env) -> py_emit__Env:
    def _cdy_t336(env: py_emit__Env, loc: core__Expr) -> py_emit__Env:
        _cdy_t335: object = loc
        if isinstance(_cdy_t335, core__Local):
            name = _cdy_t335.name
            id_ = _cdy_t335.id_
            if cdy_rt.kernel.table_has(env.locals_, id_):
                return env
            else:
                base = py_emit__py_mangle(name)
                py = (('_cdy_' + base + '_' + str(id_)) if cdy_rt.kernel.table_has(env.taken, base) else base)
                return env._replace(locals_=cdy_rt.kernel.table_set(env.locals_, id_, py), taken=cdy_rt.kernel.table_set(env.taken, py, True))
        else:
            return env
    return cdy_rt.primitives.list_fold(_cdy_t336, start, locs)

def py_emit__bound_locals(stmts: tuple[lower__Stmt, ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    def _cdy_t339(acc: tuple[core__Expr, ...], stmt: lower__Stmt) -> tuple[core__Expr, ...]:
        _cdy_t337: object = stmt
        if isinstance(_cdy_t337, lower__SAssign):
            target = _cdy_t337.target
            _cdy_t338: object = target
            if isinstance(_cdy_t338, core__Local):
                return (acc + (target,))
            else:
                return acc
        elif isinstance(_cdy_t337, lower__SIf):
            then = _cdy_t337.then
            other = _cdy_t337.other
            return py_emit__bound_locals(other, py_emit__bound_locals(then, acc))
        elif isinstance(_cdy_t337, lower__SMatch):
            cases = _cdy_t337.cases
            default = _cdy_t337.default
            return py_emit__bound_in_cases(cases, py_emit__bound_in_lists(default, acc))
        elif isinstance(_cdy_t337, lower__SLoop):
            body = _cdy_t337.body
            return py_emit__bound_locals(body, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t339, start, stmts)

def py_emit__bound_in_cases(cases: tuple[lower__Case, ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.list_fold((lambda acc, c: py_emit__bound_locals(c.body, (acc + core__pat_locals(c.pat)))), start, cases)

def py_emit__bound_in_lists(lists: tuple[tuple[lower__Stmt, ...], ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.list_fold((lambda acc, stmts: py_emit__bound_locals(stmts, acc)), start, lists)

def py_emit__emit_expr(e: core__Expr, env: py_emit__Env) -> str:
    while True:
        _cdy_t340: object = e
        if isinstance(_cdy_t340, core__Lit):
            form = _cdy_t340.form
            return py_emit__emit_lit(form)
        elif isinstance(_cdy_t340, core__Local):
            name = _cdy_t340.name
            id_ = _cdy_t340.id_
            return py_emit__local_py(name, id_, env)
        elif isinstance(_cdy_t340, core__Global):
            module = _cdy_t340.module
            _cdy_name_136 = _cdy_t340.name
            return py_emit__global_py(module, _cdy_name_136, env)
        elif isinstance(_cdy_t340, core__Prim):
            _cdy_name_137 = _cdy_t340.name
            pos = _cdy_t340.pos
            t = _cdy_t340.t
            return py_emit__emit_prim(_cdy_name_137, pos, t, env)
        elif isinstance(_cdy_t340, core__Call):
            callee = _cdy_t340.callee
            args = _cdy_t340.args
            return py_emit__emit_call(callee, args, env)
        elif isinstance(_cdy_t340, core__If):
            test = _cdy_t340.test
            then = _cdy_t340.then
            other = _cdy_t340.other
            return ('(' + py_emit__emit_expr(then, env) + ' if ' + py_emit__emit_expr(test, env) + ' else ' + py_emit__emit_expr(other, env) + ')')
        elif isinstance(_cdy_t340, core__Do):
            return cdy_rt.primitives.fail('internal error: emit: a do inside an expression (lower should have removed it)')
        elif isinstance(_cdy_t340, core__MatchE):
            return cdy_rt.primitives.fail('internal error: emit: a match inside an expression (lower should have removed it)')
        elif isinstance(_cdy_t340, core__The):
            return cdy_rt.primitives.fail('internal error: emit: a the (lower should have removed it)')
        elif isinstance(_cdy_t340, core__Lambda):
            params = _cdy_t340.params
            body = _cdy_t340.body
            _cdy_t_147 = _cdy_t340.t
            inner = py_emit__bind_locals(params, env)
            names = py_emit__emit_exprs(params, inner)
            ps = ((cdy_rt.primitives.list_take(cdy_rt.primitives.int_sub(len(names), 1), names) + (('*' + cdy_rt.primitives.at(names, cdy_rt.primitives.int_sub(len(names), 1))),)) if core__is_variadic(_cdy_t_147) else names)
            return ('(lambda ' + py_emit__comma_join(ps) + ': ' + py_emit__emit_expr(body, inner) + ')')
        elif isinstance(_cdy_t340, core__Tuple):
            items = _cdy_t340.items
            strs = py_emit__emit_exprs(items, env)
            if (len(strs) == 1):
                return ('(' + cdy_rt.primitives.at(strs, 0) + ',)')
            else:
                return ('(' + py_emit__comma_join(strs) + ')')
        elif isinstance(_cdy_t340, core__ListOf):
            _cdy_items_153 = _cdy_t340.items
            _cdy_pos_154 = _cdy_t340.pos
            _cdy_t_155 = _cdy_t340.t
            e = core__Tuple(_cdy_items_153, _cdy_pos_154, _cdy_t_155)
            continue
        elif isinstance(_cdy_t340, core__Field):
            obj = _cdy_t340.obj
            field = _cdy_t340.field
            _cdy_t_158 = _cdy_t340.t
            return py_emit__emit_get(obj, field, _cdy_t_158, env)
        elif isinstance(_cdy_t340, core__Assoc):
            _cdy_obj_159 = _cdy_t340.obj
            fields = _cdy_t340.fields
            return (py_emit__emit_obj(_cdy_obj_159, env) + '._replace(' + py_emit__comma_join(py_emit__emit_fields(fields, env)) + ')')
        else:
            assert isinstance(_cdy_t340, core__Temp)
            _cdy_id__161 = _cdy_t340.id_
            return ('_cdy_t' + str(_cdy_id__161))

def py_emit__emit_obj(obj: core__Expr, env: py_emit__Env) -> str:
    _cdy_t341: object = obj
    if isinstance(_cdy_t341, core__Local):
        id_ = _cdy_t341.id_
        if cdy_rt.kernel.table_has(env.narrowed, id_):
            _cdy_t342 = cdy_rt.kernel.table_at(env.narrowed, id_)
            tmp = _cdy_t342[0]
            _fields = _cdy_t342[1]
            return tmp
        else:
            return py_emit__emit_expr(obj, env)
    else:
        return py_emit__emit_expr(obj, env)

def py_emit__emit_get(obj: core__Expr, field: str, t: core__CType, env: py_emit__Env) -> str:
    text = (py_emit__emit_obj(obj, env) + '.' + py_emit__py_mangle(field))
    _cdy_t343: object = obj
    if isinstance(_cdy_t343, core__Local):
        id_ = _cdy_t343.id_
        _cdy_t346 = cdy_rt.kernel.table_has(env.narrowed, id_)
        if _cdy_t346:
            _cdy_t345 = cdy_rt.kernel.table_at(env.narrowed, id_)
            _tmp = _cdy_t345[0]
            fields = _cdy_t345[1]
            _cdy_t344 = cdy_rt.primitives.list_contains(field, fields)
            _cdy_t346 = _cdy_t344
        if _cdy_t346:
            return ("_cdy_cast('" + py_emit__emit_type(t, env) + "', " + text + ')')
        else:
            return text
    else:
        return text

def py_emit__emit_text(e: core__Expr, pos: form__Pos, env: py_emit__Env) -> str:
    return py_emit__text_of(py_emit__emit_expr(e, env), e.t, pos, env)

def py_emit__text_of(x: str, t: core__CType, pos: form__Pos, env: py_emit__Env) -> str:
    _cdy_t348: object = t
    if isinstance(_cdy_t348, core__TCon):
        m = _cdy_t348.module
        name = _cdy_t348.name
        _cdy_t347 = (name if (m == core__SYSTEM) else '')
    else:
        _cdy_t347 = ''
    _cdy_name_184 = _cdy_t347
    if cdy_rt.primitives.list_contains(_cdy_name_184, ('String', 'Char')):
        return x
    elif (_cdy_name_184 == 'Int'):
        return ('str(' + x + ')')
    elif (_cdy_name_184 == 'Any'):
        return ('cdy_rt.primitives.text_any(' + x + ')')
    else:
        return py_emit__show_call(x, t, pos, env)

def py_emit__show_call(x: str, t: core__CType, pos: form__Pos, env: py_emit__Env) -> str:
    return ('cdy_rt.primitives.show(' + x + ', ' + py_emit__show_type(t, pos, env) + ')')

def py_emit__show_type(t: core__CType, pos: form__Pos, env: py_emit__Env) -> str:
    _cdy_t349: object = t
    if isinstance(_cdy_t349, core__TCon):
        m = _cdy_t349.module
        name = _cdy_t349.name
        args = _cdy_t349.args
        key = core__global_key(m, name)
        shown = py_emit__py_str(py_emit__show_name(m, name))
        if py_emit__is_host_key(m, key, env):
            return cdy_rt.primitives.fail((form__pos_text(pos) + ("show: a host's value can't be shown, got " + name)))
        elif py_emit__holds_fn(key, env, (key,)):
            return cdy_rt.primitives.fail((form__pos_text(pos) + ("show: a function can't be shown, and " + name + ' holds one')))
        elif (len(args) == 0):
            return shown
        else:
            return ('(' + py_emit__comma_join(((shown,) + cdy_rt.primitives.list_map((lambda a: py_emit__show_type(a, pos, env)), args))) + ')')
    elif isinstance(_cdy_t349, core__TFn):
        return cdy_rt.primitives.fail((form__pos_text(pos) + "show: a function can't be shown"))
    else:
        assert isinstance(_cdy_t349, core__TVar)
        _cdy_name_198 = _cdy_t349.name
        _cdy_shown_199 = (('t' + cdy_rt.primitives.substring(_cdy_name_198, 1, len(_cdy_name_198))) if cdy_rt.primitives.starts_with(_cdy_name_198, '?') else _cdy_name_198)
        return cdy_rt.primitives.fail((form__pos_text(pos) + ("show: can't show a value of type " + _cdy_shown_199 + ', a type variable')))

def py_emit__show_name(m: str, name: str) -> str:
    if (m == core__SYSTEM):
        return name
    else:
        return (m + ('.' + name))

def py_emit__holds_fn(name: str, env: py_emit__Env, seen: tuple[str, ...]) -> bool:
    return (cdy_rt.kernel.table_has(env.fields, name) and cdy_rt.primitives.list_any((lambda t: py_emit__field_holds_fn(t, env, seen)), cdy_rt.kernel.table_at(env.fields, name)))

def py_emit__field_holds_fn(t: core__CType, env: py_emit__Env, seen: tuple[str, ...]) -> bool:
    _cdy_t350: object = t
    if isinstance(_cdy_t350, core__TFn):
        return True
    elif isinstance(_cdy_t350, core__TCon):
        m = _cdy_t350.module
        n = _cdy_t350.name
        args = _cdy_t350.args
        key = core__global_key(m, n)
        return (cdy_rt.primitives.list_any((lambda a: py_emit__field_holds_fn(a, env, seen)), args) or ((not cdy_rt.primitives.list_contains(key, seen)) and py_emit__holds_fn(key, env, (seen + (key,)))))
    else:
        return False

def py_emit__field_show_type(t: core__CType, env: py_emit__Env) -> str:
    _cdy_t351: object = t
    if isinstance(_cdy_t351, core__TCon):
        m = _cdy_t351.module
        name = _cdy_t351.name
        args = _cdy_t351.args
        shown = py_emit__py_str(py_emit__show_name(m, name))
        if (len(args) == 0):
            return shown
        else:
            return ('(' + py_emit__comma_join(((shown,) + cdy_rt.primitives.list_map((lambda a: py_emit__field_show_type(a, env)), args))) + ')')
    elif isinstance(_cdy_t351, core__TFn):
        return py_emit__py_str('Fn')
    else:
        assert isinstance(_cdy_t351, core__TVar)
        _cdy_name_221 = _cdy_t351.name
        return py_emit__py_str(("'" + _cdy_name_221))

def py_emit__register_line(module: str, name: str, tvars: tuple[str, ...], fields: tuple[tuple[str, core__CType], ...], level: int, env: py_emit__Env) -> str:
    _cdy_t354 = py_emit__global_py(module, name, env)
    _cdy_t355 = py_emit__py_str(name)
    _cdy_t356 = py_emit__py_tuple(cdy_rt.primitives.list_map(py_emit__py_str, tvars))
    def _cdy_t353(f: tuple[str, core__CType]) -> str:
        _cdy_t352 = f
        _name = _cdy_t352[0]
        t = _cdy_t352[1]
        return py_emit__field_show_type(t, env)
    return py_emit__line(level, ('cdy_rt.primitives.register_type(' + _cdy_t354 + ', ' + _cdy_t355 + ', ' + _cdy_t356 + ', ' + py_emit__py_tuple(cdy_rt.primitives.list_map(_cdy_t353, fields)) + ')'))

def py_emit__py_tuple(items: tuple[str, ...]) -> str:
    if (len(items) == 1):
        return ('(' + cdy_rt.primitives.at(items, 0) + ',)')
    else:
        return ('(' + py_emit__comma_join(items) + ')')

def py_emit__emit_fields(fields: tuple[tuple[str, core__Expr], ...], env: py_emit__Env) -> tuple[str, ...]:
    def _cdy_t358(fv: tuple[str, core__Expr]) -> str:
        _cdy_t357 = fv
        f = _cdy_t357[0]
        v = _cdy_t357[1]
        return (py_emit__py_mangle(f) + '=' + py_emit__emit_expr(v, env))
    return cdy_rt.primitives.list_map(_cdy_t358, fields)

def py_emit__emit_exprs(exprs: tuple[core__Expr, ...], env: py_emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda e: py_emit__emit_expr(e, env)), exprs)

def py_emit__no_suffix(s: str) -> str:
    return cdy_rt.primitives.substring(s, 0, cdy_rt.primitives.int_sub(len(s), 1))

def py_emit__emit_lit(form: form__Form) -> str:
    _cdy_t359: object = form
    if isinstance(_cdy_t359, form__Txt):
        v = _cdy_t359.val
        return py_emit__py_str(v)
    elif isinstance(_cdy_t359, form__CharLit):
        _cdy_v_243 = _cdy_t359.val
        return py_emit__py_str(_cdy_v_243)
    elif isinstance(_cdy_t359, form__IntLit):
        _cdy_v_244 = _cdy_t359.val
        return str(_cdy_v_244)
    elif isinstance(_cdy_t359, form__LongLit):
        _cdy_v_245 = _cdy_t359.val
        return py_emit__no_suffix(cdy_rt.primitives.show(_cdy_v_245, 'Long'))
    elif isinstance(_cdy_t359, form__ByteLit):
        _cdy_v_246 = _cdy_t359.val
        return py_emit__no_suffix(cdy_rt.primitives.show(_cdy_v_246, 'Byte'))
    elif isinstance(_cdy_t359, form__FloatLit):
        _cdy_v_247 = _cdy_t359.val
        return cdy_rt.primitives.show(cdy_rt.primitives.num_to_double(_cdy_v_247), 'Double')
    elif isinstance(_cdy_t359, form__DoubleLit):
        _cdy_v_248 = _cdy_t359.val
        return cdy_rt.primitives.show(_cdy_v_248, 'Double')
    elif isinstance(_cdy_t359, form__BoolLit):
        _cdy_v_249 = _cdy_t359.val
        if _cdy_v_249:
            return 'True'
        else:
            return 'False'
    else:
        return cdy_rt.primitives.fail('internal error: emit: not a literal')

def py_emit__emit_prim(name: str, pos: form__Pos, t: core__CType, env: py_emit__Env) -> str:
    if (name == 'show'):
        _cdy_t360: object = t
        if isinstance(_cdy_t360, core__TFn):
            params = _cdy_t360.params
            return ('(lambda _cdy_x: ' + py_emit__show_call('_cdy_x', cdy_rt.primitives.at(params, 0), pos, env) + ')')
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + "show: its type isn't known here"))
    elif (name == 'text'):
        _cdy_t361: object = t
        if isinstance(_cdy_t361, core__TFn):
            _cdy_params_255 = _cdy_t361.params
            return ('(lambda _cdy_x: ' + py_emit__text_of('_cdy_x', cdy_rt.primitives.at(_cdy_params_255, 0), pos, env) + ')')
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + "text: its type isn't known here"))
    elif cdy_rt.primitives.list_contains(core__spelling_kind(env.spellings, name), core__TYPED_KINDS):
        return core__spelling_py(env.spellings, name)
    elif (py_emit__value_arity(t) > 2):
        return py_emit__operator_lambda(name, t, env)
    elif (py_emit__checked_op(name, py_emit__value_size(t)) != ''):
        return py_emit__checked_op(name, py_emit__value_size(t))
    elif (core__spelling_value(env.spellings, name) != ''):
        return core__spelling_value(env.spellings, name)
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('the operator ' + name + " can't be used as a value, for now; wrap it in a fn")))

def py_emit__int_size(t: core__CType) -> str:
    _cdy_t362: object = t
    if isinstance(_cdy_t362, core__TCon):
        m = _cdy_t362.module
        name = _cdy_t362.name
        if (m != core__SYSTEM):
            return ''
        elif (name == 'Int'):
            return 'int'
        elif (name == 'Long'):
            return 'long'
        elif (name == 'Byte'):
            return 'byte'
        elif (name == 'Float'):
            return 'float'
        elif (name == 'Double'):
            return 'double'
        else:
            return ''
    else:
        return ''

def py_emit__checked_op(name: str, size: str) -> str:
    op = ('add' if (name == '+') else ('sub' if (name == '-') else ('mul' if (name == '*') else ('quot' if (name == 'quot') else ('mod' if (name == 'mod') else ('div' if (name == '/') else ''))))))
    if (op == 'div'):
        if (size == 'float'):
            return 'cdy_rt.primitives.float_div'
        else:
            return 'cdy_rt.primitives.double_div'
    elif (op == 'mod'):
        return 'cdy_rt.primitives.mod'
    elif ((op == 'quot') and (not cdy_rt.primitives.list_contains(size, ('int', 'long')))):
        return 'cdy_rt.primitives.quot'
    elif ((op == '') or (size == '') or (size == 'double')):
        return ''
    else:
        return ('cdy_rt.primitives.' + size + '_' + op)

def py_emit__value_arity(t: core__CType) -> int:
    _cdy_t363: object = t
    if isinstance(_cdy_t363, core__TFn):
        params = _cdy_t363.params
        return len(params)
    else:
        return 0

def py_emit__operator_lambda(name: str, t: core__CType, env: py_emit__Env) -> str:
    _cdy_t364: object = t
    if isinstance(_cdy_t364, core__TFn):
        params = _cdy_t364.params
        names = cdy_rt.primitives.list_map((lambda i: ('_cdy_a' + str(i))), cdy_rt.primitives.list_range(0, len(params)))
        args = cdy_rt.primitives.list_map((lambda p: core__Local('_', 0, form__NOWHERE, p)), params)
        return ('(lambda ' + py_emit__comma_join(names) + ': ' + py_emit__emit_prim_call(name, args, names, env) + ')')
    else:
        return cdy_rt.primitives.fail("internal error: emit: an operator's value that isn't a function")

def py_emit__value_size(t: core__CType) -> str:
    _cdy_t365: object = t
    if isinstance(_cdy_t365, core__TFn):
        params = _cdy_t365.params
        if (len(params) > 0):
            return py_emit__int_size(cdy_rt.primitives.at(params, 0))
        else:
            return ''
    else:
        return ''

def py_emit__emit_call(callee: core__Expr, args: tuple[core__Expr, ...], env: py_emit__Env) -> str:
    strs = py_emit__emit_exprs(args, env)
    _cdy_t366: object = callee
    if isinstance(_cdy_t366, core__Prim):
        name = _cdy_t366.name
        pos = _cdy_t366.pos
        if (name == 'text'):
            return py_emit__emit_text(cdy_rt.primitives.at(args, 0), pos, env)
        elif (name == 'show'):
            return py_emit__show_call(cdy_rt.primitives.at(strs, 0), cdy_rt.primitives.at(args, 0).t, pos, env)
        else:
            return py_emit__emit_prim_call(name, args, strs, env)
    else:
        return (py_emit__emit_expr(callee, env) + '(' + py_emit__comma_join(strs) + ')')

def py_emit__is_tup(t: core__CType) -> bool:
    _cdy_t367: object = t
    if isinstance(_cdy_t367, core__TCon):
        m = _cdy_t367.module
        name = _cdy_t367.name
        return ((m == 'system') and (name == 'Tup'))
    else:
        return False

def py_emit__key_type(t: core__CType, env: py_emit__Env) -> str:
    if py_emit__showable(t, env):
        return (', ' + py_emit__show_type(t, form__NOWHERE, env))
    else:
        return ''

def py_emit__showable(t: core__CType, env: py_emit__Env) -> bool:
    _cdy_t368: object = t
    if isinstance(_cdy_t368, core__TCon):
        m = _cdy_t368.module
        name = _cdy_t368.name
        args = _cdy_t368.args
        return ((not py_emit__holds_fn(core__global_key(m, name), env, (core__global_key(m, name),))) and cdy_rt.primitives.list_all((lambda a: py_emit__showable(a, env)), args))
    else:
        return False

def py_emit__emit_prim_call(name: str, args: tuple[core__Expr, ...], strs: tuple[str, ...], env: py_emit__Env) -> str:
    kind = core__spelling_kind(env.spellings, name)
    py = core__spelling_py(env.spellings, name)
    op = (' ' + py + ' ')
    if ((len(args) > 0) and (py_emit__checked_op(name, py_emit__int_size(cdy_rt.primitives.at(args, 0).t)) != '')):
        f = py_emit__checked_op(name, py_emit__int_size(cdy_rt.primitives.at(args, 0).t))
        return cdy_rt.primitives.list_fold((lambda acc, s: (f + '(' + acc + ', ' + s + ')')), cdy_rt.primitives.at(strs, 0), cdy_rt.primitives.list_drop(1, strs))
    elif cdy_rt.primitives.list_contains(kind, ('binop', 'compare', 'boolop')):
        return ('(' + cdy_rt.primitives.join(strs, op) + ')')
    elif (kind == 'unary'):
        return ('(' + py + ' ' + cdy_rt.primitives.at(strs, 0) + ')')
    elif (name == 'map.at'):
        return (py + '(' + py_emit__comma_join(strs) + py_emit__key_type(cdy_rt.primitives.at(args, 1).t, env) + ')')
    elif ((kind == 'index') and py_emit__is_tup(cdy_rt.primitives.at(args, 0).t)):
        return (cdy_rt.primitives.at(strs, 0) + '[' + cdy_rt.primitives.at(strs, 1) + ']')
    else:
        return (py + '(' + py_emit__comma_join(strs) + ')')

def py_emit__emit_type(t: core__CType, env: py_emit__Env) -> str:
    _cdy_t369: object = t
    if isinstance(_cdy_t369, core__TVar):
        name = _cdy_t369.name
        if cdy_rt.primitives.starts_with(name, '?'):
            return '_cdy_Any'
        elif (core__constraint_of(name) == 'integer'):
            return 'int'
        elif (core__constraint_of(name) == 'float'):
            return 'float'
        else:
            return py_emit__py_mangle(core__tvar_base(name))
    elif isinstance(_cdy_t369, core__TFn):
        params = _cdy_t369.params
        ret = _cdy_t369.ret
        if core__is_variadic(t):
            return ('_cdy_Callable[..., ' + py_emit__emit_type(ret, env) + ']')
        else:
            return ('_cdy_Callable[[' + py_emit__comma_join(py_emit__emit_types(params, env)) + '], ' + py_emit__emit_type(ret, env) + ']')
    else:
        assert isinstance(_cdy_t369, core__TCon)
        m = _cdy_t369.module
        _cdy_name_307 = _cdy_t369.name
        args = _cdy_t369.args
        if (m == core__SYSTEM):
            return py_emit__emit_tcon(_cdy_name_307, py_emit__emit_types(args, env), env.spellings)
        elif py_emit__is_host_key(m, core__global_key(m, _cdy_name_307), env):
            return py_emit__emit_tcon(core__global_key(m, _cdy_name_307), py_emit__emit_types(args, env), env.spellings)
        else:
            return py_emit__emit_tcon(py_emit__spelled(m, _cdy_name_307, env), py_emit__emit_types(args, env), cdy_rt.kernel.TABLE_EMPTY)

def py_emit__is_host_key(m: str, key: str, env: py_emit__Env) -> bool:
    return ((m != core__SYSTEM) and (m != '') and (core__spelling_kind(env.spellings, key) == 'type'))

def py_emit__emit_types(types: tuple[core__CType, ...], env: py_emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda t: py_emit__emit_type(t, env)), types)

def py_emit__emit_tcon(name: str, args: tuple[str, ...], spellings: cdy_rt.kernel.Table[str, tuple[str, str, str]]) -> str:
    if (core__spelling_kind(spellings, name) == 'type'):
        return cdy_rt.primitives.replace(core__spelling_py(spellings, name), '{}', py_emit__comma_join(args))
    elif (name == 'Tup'):
        return ('tuple[' + py_emit__comma_join(args) + ']')
    elif (len(args) == 0):
        return py_emit__py_mangle(name)
    else:
        return (py_emit__py_mangle(name) + '[' + py_emit__comma_join(args) + ']')

def py_emit__type_vars(types: tuple[core__CType, ...], start: tuple[str, ...]) -> tuple[str, ...]:
    def _cdy_t371(acc: tuple[str, ...], t: core__CType) -> tuple[str, ...]:
        _cdy_t370: object = t
        if isinstance(_cdy_t370, core__TVar):
            name = _cdy_t370.name
            if cdy_rt.primitives.list_contains(name, acc):
                return acc
            else:
                return (acc + (name,))
        elif isinstance(_cdy_t370, core__TCon):
            args = _cdy_t370.args
            return py_emit__type_vars(args, acc)
        else:
            assert isinstance(_cdy_t370, core__TFn)
            params = _cdy_t370.params
            ret = _cdy_t370.ret
            return py_emit__type_vars((params + (ret,)), acc)
    return cdy_rt.primitives.list_fold(_cdy_t371, start, types)

def py_emit__emit_stmt(s: lower__Stmt, level: int, env: py_emit__Env) -> str:
    _cdy_t372: object = s
    if isinstance(_cdy_t372, lower__SRecord):
        m = _cdy_t372.module
        name = _cdy_t372.name
        tvars = _cdy_t372.tvars
        fields = _cdy_t372.fields
        checked = py_emit__check_py_fields(('deft ' + py_emit__candy_name(core__global_key(m, name), env)), fields, cdy_rt.kernel.TABLE_EMPTY)
        return ('\n' + py_emit__line(level, ('class ' + py_emit__global_py(m, name, env) + py_emit__type_params(tvars) + '(_cdy_NamedTuple):')) + py_emit__emit_record_fields(fields, cdy_rt.primitives.int_add(level, 1), env) + py_emit__eq_methods(cdy_rt.primitives.int_add(level, 1)) + py_emit__register_line(m, name, tvars, fields, level, env))
    elif isinstance(_cdy_t372, lower__SSum):
        _cdy_m_334 = _cdy_t372.module
        _cdy_name_335 = _cdy_t372.name
        _cdy_tvars_336 = _cdy_t372.tvars
        variants = _cdy_t372.variants
        return (py_emit__emit_variants(_cdy_m_334, _cdy_name_335, variants, _cdy_tvars_336, level, env) + py_emit__line(level, ('type ' + py_emit__global_py(_cdy_m_334, _cdy_name_335, env) + py_emit__type_params(_cdy_tvars_336) + ' = ' + cdy_rt.primitives.join(py_emit__variant_refs(_cdy_m_334, variants, _cdy_tvars_336, env), ' | '))))
    elif isinstance(_cdy_t372, lower__SMatch):
        temp = _cdy_t372.temp
        subject = _cdy_t372.subject
        cases = _cdy_t372.cases
        default = _cdy_t372.default
        t = py_emit__emit_expr(temp, env)
        val = py_emit__emit_expr(subject, env)
        generic = cdy_rt.kernel.table_has(env.generic, py_emit__case_key(cdy_rt.primitives.at(cases, 0)))
        typed = (generic or cdy_rt.primitives.list_any((lambda c: (py_emit__case_key(c) == '')), cases))
        return (py_emit__line(level, ((t + ' = ' + val) if typed else (t + ': object = ' + val))) + py_emit__emit_match(t, cases, default, ((not typed) and (len(default) == 0)), 'if', level, env, subject, 0))
    elif isinstance(_cdy_t372, lower__SLoop):
        body = _cdy_t372.body
        return (py_emit__line(level, 'while True:') + py_emit__emit_block(body, cdy_rt.primitives.int_add(level, 1), env))
    elif isinstance(_cdy_t372, lower__SRebind):
        targets = _cdy_t372.targets
        vals = _cdy_t372.vals
        return py_emit__line(level, ((py_emit__emit_expr(cdy_rt.primitives.at(targets, 0), env) + ' = ' + py_emit__emit_expr(cdy_rt.primitives.at(vals, 0), env)) if (len(targets) == 1) else (py_emit__comma_join(py_emit__emit_exprs(targets, env)) + ' = (' + py_emit__comma_join(py_emit__emit_exprs(vals, env)) + ')')))
    elif isinstance(_cdy_t372, lower__SContinue):
        return py_emit__line(level, 'continue')
    elif isinstance(_cdy_t372, lower__SAssign):
        target = _cdy_t372.target
        _cdy_val_351 = _cdy_t372.val
        return py_emit__line(level, (py_emit__emit_expr(target, env) + py_emit__lambda_annotation(target, _cdy_val_351, env) + ' = ' + py_emit__emit_expr(_cdy_val_351, env)))
    elif isinstance(_cdy_t372, lower__SDefAssign):
        _cdy_m_352 = _cdy_t372.module
        _cdy_name_353 = _cdy_t372.name
        _cdy_val_354 = _cdy_t372.val
        _cdy_t_355 = _cdy_t372.t
        return py_emit__line(level, (py_emit__global_py(_cdy_m_352, _cdy_name_353, env) + ': ' + py_emit__emit_type(_cdy_t_355, env) + ' = ' + py_emit__emit_expr(_cdy_val_354, env)))
    elif isinstance(_cdy_t372, lower__SExpr):
        e = _cdy_t372.expr
        return py_emit__line(level, py_emit__emit_expr(e, env))
    elif isinstance(_cdy_t372, lower__SReturn):
        _cdy_e_357 = _cdy_t372.val
        return py_emit__line(level, ('return ' + py_emit__emit_expr(_cdy_e_357, env)))
    elif isinstance(_cdy_t372, lower__SIf):
        test = _cdy_t372.test
        then = _cdy_t372.then
        other = _cdy_t372.other
        return py_emit__emit_if('if', test, then, other, level, env)
    elif isinstance(_cdy_t372, lower__SFunc):
        _cdy_m_361 = _cdy_t372.module
        _cdy_name_362 = _cdy_t372.name
        params = _cdy_t372.params
        _cdy_body_364 = _cdy_t372.body
        _cdy_t_365 = _cdy_t372.t
        return py_emit__emit_func(_cdy_m_361, _cdy_name_362, params, _cdy_body_364, _cdy_t_365, level, env)
    else:
        assert isinstance(_cdy_t372, lower__SLocalFunc)
        _cdy_target_366 = _cdy_t372.target
        _cdy_params_367 = _cdy_t372.params
        _cdy_body_368 = _cdy_t372.body
        _cdy_t_369 = _cdy_t372.t
        inner = py_emit__bind_locals((_cdy_params_367 + py_emit__bound_locals(_cdy_body_368, ())), env)
        _cdy_t373: object = _cdy_t_369
        if isinstance(_cdy_t373, core__TFn):
            types = _cdy_t373.params
            ret = _cdy_t373.ret
            return (py_emit__line(level, ('def ' + py_emit__emit_expr(_cdy_target_366, env) + '(' + py_emit__comma_join(py_emit__emit_params(_cdy_params_367, types, inner, ())) + ') -> ' + py_emit__emit_type(ret, env) + ':')) + py_emit__emit_block(_cdy_body_368, cdy_rt.primitives.int_add(level, 1), inner))
        else:
            return (py_emit__line(level, ('def ' + py_emit__emit_expr(_cdy_target_366, env) + '(' + py_emit__comma_join(py_emit__emit_any_params(_cdy_params_367, inner)) + ') -> _cdy_Any:')) + py_emit__emit_block(_cdy_body_368, cdy_rt.primitives.int_add(level, 1), inner))

def py_emit__lambda_annotation(target: core__Expr, val: core__Expr, env: py_emit__Env) -> str:
    _cdy_t374: object = target
    if isinstance(_cdy_t374, core__Local):
        _cdy_t375: object = val
        if isinstance(_cdy_t375, core__Lambda):
            t = _cdy_t375.t
            _cdy_t376: object = t
            if isinstance(_cdy_t376, core__TFn):
                return (': ' + py_emit__emit_type(t, env))
            else:
                return ''
        else:
            return ''
    else:
        return ''

def py_emit__emit_if(keyword: str, test: core__Expr, then: tuple[lower__Stmt, ...], other: tuple[lower__Stmt, ...], level: int, env: py_emit__Env) -> str:
    _cdy_t380 = py_emit__line(level, (keyword + ' ' + py_emit__emit_expr(test, env) + ':'))
    _cdy_t381 = py_emit__emit_block(then, cdy_rt.primitives.int_add(level, 1), env)
    if (len(other) == 0):
        _cdy_t379 = ''
    elif (len(other) == 1):
        _cdy_t378: object = cdy_rt.primitives.at(other, 0)
        if isinstance(_cdy_t378, lower__SIf):
            test2 = _cdy_t378.test
            then2 = _cdy_t378.then
            other2 = _cdy_t378.other
            _cdy_t377 = py_emit__emit_if('elif', test2, then2, other2, level, env)
        else:
            _cdy_t377 = (py_emit__line(level, 'else:') + py_emit__emit_block(other, cdy_rt.primitives.int_add(level, 1), env))
        _cdy_t379 = _cdy_t377
    else:
        _cdy_t379 = (py_emit__line(level, 'else:') + py_emit__emit_block(other, cdy_rt.primitives.int_add(level, 1), env))
    return (_cdy_t380 + _cdy_t381 + _cdy_t379)

def py_emit__emit_any_params(params: tuple[core__Expr, ...], env: py_emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda p: (py_emit__emit_expr(p, env) + ': _cdy_Any')), params)

def py_emit__type_params(tvars: tuple[str, ...]) -> str:
    params = cdy_rt.primitives.list_filter((lambda v: (not cdy_rt.primitives.list_contains(core__constraint_of(v), ('integer', 'float')))), tvars)
    if (len(params) == 0):
        return ''
    else:
        return ('[' + py_emit__comma_join(cdy_rt.primitives.list_map(py_emit__type_param, params)) + ']')

def py_emit__type_param(v: str) -> str:
    c = core__constraint_of(v)
    takes = ('(int, float)' if (c == 'number') else ('(int, float, str)' if (c == 'comparable') else ('(str, tuple[_cdy_Any, ...])' if (c == 'appendable') else '')))
    if (takes == ''):
        return py_emit__py_mangle(core__tvar_base(v))
    else:
        return (py_emit__py_mangle(core__tvar_base(v)) + ': ' + takes)

def py_emit__eq_methods(level: int) -> str:
    return (py_emit__line(level, 'def __eq__(self, other: object) -> bool:') + py_emit__line(cdy_rt.primitives.int_add(level, 1), 'return type(self) is type(other) and tuple.__eq__(self, other)') + py_emit__line(level, 'def __ne__(self, other: object) -> bool:') + py_emit__line(cdy_rt.primitives.int_add(level, 1), 'return not self == other') + py_emit__line(level, 'def __hash__(self) -> int:') + py_emit__line(cdy_rt.primitives.int_add(level, 1), 'return hash((type(self), tuple(self)))'))

def py_emit__emit_record_fields(fields: tuple[tuple[str, core__CType], ...], level: int, env: py_emit__Env) -> str:
    def _cdy_t383(ft: tuple[str, core__CType]) -> str:
        _cdy_t382 = ft
        f = _cdy_t382[0]
        t = _cdy_t382[1]
        return py_emit__line(level, (py_emit__py_mangle(f) + ': ' + py_emit__emit_type(t, env)))
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map(_cdy_t383, fields), '')

def py_emit__check_py_fields(owner: str, fields: tuple[tuple[str, core__CType], ...], start: cdy_rt.kernel.Table[str, str]) -> bool:
    def _cdy_t385(seen: cdy_rt.kernel.Table[str, str], ft: tuple[str, core__CType]) -> cdy_rt.kernel.Table[str, str]:
        _cdy_t384 = ft
        f = _cdy_t384[0]
        _t = _cdy_t384[1]
        py = py_emit__py_mangle(f)
        if cdy_rt.kernel.table_has(seen, py):
            return cdy_rt.primitives.fail((owner + ': fields ' + cdy_rt.kernel.table_at(seen, py) + ' and ' + f + ' are one name in Python (' + py + ')'))
        elif (cdy_rt.primitives.substring(py, 0, 1) == '_'):
            return cdy_rt.primitives.fail((owner + ': field ' + f + " can't start with _ in Python (" + py + ')'))
        else:
            return cdy_rt.kernel.table_set(seen, py, f)
    _seen = cdy_rt.primitives.list_fold(_cdy_t385, start, fields)
    return True

def py_emit__used_tvars(tvars: tuple[str, ...], used: tuple[str, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_filter((lambda v: cdy_rt.primitives.list_contains(v, used)), tvars)

def py_emit__field_types(fields: tuple[tuple[str, core__CType], ...]) -> tuple[core__CType, ...]:
    def _cdy_t387(f: tuple[str, core__CType]) -> core__CType:
        _cdy_t386 = f
        t = _cdy_t386[1]
        return t
    return cdy_rt.primitives.list_map(_cdy_t387, fields)

def py_emit__variant_tvars(v: core__Variant, tvars: tuple[str, ...]) -> tuple[str, ...]:
    return py_emit__used_tvars(tvars, py_emit__type_vars(py_emit__field_types(v.fields), ()))

def py_emit__emit_variants(module: str, sum_: str, variants: tuple[core__Variant, ...], tvars: tuple[str, ...], level: int, env: py_emit__Env) -> str:
    def _cdy_t388(v: core__Variant) -> str:
        checked = py_emit__check_py_fields(('deft ' + py_emit__candy_name(core__global_key(module, sum_), env) + ', variant ' + v.name), v.fields, cdy_rt.kernel.TABLE_EMPTY)
        head = ('class ' + py_emit__global_py(module, v.name, env) + py_emit__type_params(py_emit__variant_tvars(v, tvars)) + '(_cdy_NamedTuple):')
        body = (py_emit__emit_record_fields(v.fields, cdy_rt.primitives.int_add(level, 1), env) + py_emit__eq_methods(cdy_rt.primitives.int_add(level, 1)))
        register = py_emit__register_line(module, v.name, tvars, v.fields, level, env)
        return ('\n' + py_emit__line(level, head) + body + register)
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map(_cdy_t388, variants), '')

def py_emit__variant_refs(module: str, variants: tuple[core__Variant, ...], tvars: tuple[str, ...], env: py_emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda v: (py_emit__global_py(module, v.name, env) + py_emit__type_params(py_emit__variant_tvars(v, tvars)))), variants)

def py_emit__case_key(c: lower__Case) -> str:
    _cdy_t389: object = c.pat
    if isinstance(_cdy_t389, core__PCon):
        m = _cdy_t389.module
        v = _cdy_t389.name
        record = _cdy_t389.record
        if record:
            return ''
        else:
            return core__global_key(m, v)
    else:
        return ''

def py_emit__emit_match(subj: str, cases: tuple[lower__Case, ...], default: tuple[tuple[lower__Stmt, ...], ...], assert_last: bool, keyword: str, level: int, env: py_emit__Env, subject: core__Expr, k: int) -> str:
    if (len(cases) == 0):
        if (len(default) == 0):
            return ''
        else:
            return (py_emit__line(level, 'else:') + py_emit__emit_block(cdy_rt.primitives.at(default, 0), cdy_rt.primitives.int_add(level, 1), env))
    else:
        c = cdy_rt.primitives.at(cases, 0)
        _cdy_t390 = py_emit__emit_pat(c.pat, subj, True, subj, False, k, env)
        tests = _cdy_t390[0]
        binds = _cdy_t390[1]
        k1 = _cdy_t390[2]
        cenv = py_emit__case_env(subject, subj, py_emit__case_key(c), env)
        conj = cdy_rt.primitives.join(tests, ' and ')
        if (len(tests) == 0):
            if (keyword == 'if'):
                return py_emit__emit_case(binds, c.body, level, cenv)
            else:
                return (py_emit__line(level, 'else:') + py_emit__emit_case(binds, c.body, cdy_rt.primitives.int_add(level, 1), cenv))
        elif (assert_last and (len(cases) == 1)):
            inner = (level if (keyword == 'if') else cdy_rt.primitives.int_add(level, 1))
            return (('' if (keyword == 'if') else py_emit__line(level, 'else:')) + py_emit__line(inner, ('assert ' + conj)) + py_emit__emit_case(binds, c.body, inner, cenv))
        else:
            return (py_emit__line(level, (keyword + ' ' + conj + ':')) + py_emit__emit_case(binds, c.body, cdy_rt.primitives.int_add(level, 1), cenv) + py_emit__emit_match(subj, prelude__rest(cases), default, assert_last, 'elif', level, env, subject, k1))

def py_emit__emit_case(binds: tuple[str, ...], body: tuple[lower__Stmt, ...], level: int, env: py_emit__Env) -> str:
    text = (cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda b: py_emit__line(level, b)), binds), '') + py_emit__emit_stmts(body, level, env))
    if (text == ''):
        return py_emit__line(level, 'pass')
    else:
        return text

def py_emit__emit_pat(p: core__Pat, at: str, simple: bool, temp: str, ann: bool, k: int, env: py_emit__Env) -> tuple[tuple[str, ...], tuple[str, ...], int]:
    _cdy_t391: object = p
    if isinstance(_cdy_t391, core__PBind):
        loc = _cdy_t391.local
        note = ((': ' + py_emit__emit_type(loc.t, env)) if ann else '')
        return ((), ((py_emit__emit_expr(loc, env) + note + ' = ' + at),), k)
    elif isinstance(_cdy_t391, core__PLit):
        lit = _cdy_t391.lit
        return (((at + ' == ' + py_emit__emit_expr(lit, env)),), (), k)
    elif isinstance(_cdy_t391, core__PTup):
        items = _cdy_t391.items
        return py_emit__emit_sub_pats(items, cdy_rt.primitives.list_map((lambda i: (at + '[' + str(i) + ']')), cdy_rt.primitives.list_range(0, len(items))), temp, False, k, env)
    elif isinstance(_cdy_t391, core__PCon):
        m = _cdy_t391.module
        v = _cdy_t391.name
        record = _cdy_t391.record
        fields = _cdy_t391.fields
        args = _cdy_t391.args
        cls = py_emit__global_py(m, v, env)
        named = (simple or record)
        w = (at if named else (temp + '_' + str(k)))
        k1 = (k if named else cdy_rt.primitives.int_add(k, 1))
        test = (() if record else ((('isinstance(' + at + ', ' + cls + ')'),) if simple else (('isinstance((' + w + ' := ' + at + '), ' + cls + ')'),)))
        _cdy_t392 = py_emit__emit_sub_pats(args, cdy_rt.primitives.list_map((lambda f: (w + '.' + py_emit__py_mangle(f))), fields), temp, cdy_rt.kernel.table_has(env.generic, core__global_key(m, v)), k1, env)
        ts = _cdy_t392[0]
        bs = _cdy_t392[1]
        k2 = _cdy_t392[2]
        return ((test + ts), bs, k2)
    else:
        return ((), (), k)

def py_emit__emit_sub_pats(ps: tuple[core__Pat, ...], ats: tuple[str, ...], temp: str, ann: bool, k: int, env: py_emit__Env) -> tuple[tuple[str, ...], tuple[str, ...], int]:
    def _cdy_t396(acc: tuple[tuple[str, ...], tuple[str, ...], int], pa: tuple[core__Pat, str]) -> tuple[tuple[str, ...], tuple[str, ...], int]:
        _cdy_t393 = acc
        ts = _cdy_t393[0]
        bs = _cdy_t393[1]
        n = _cdy_t393[2]
        _cdy_t394 = pa
        p = _cdy_t394[0]
        at = _cdy_t394[1]
        _cdy_t395 = py_emit__emit_pat(p, at, False, temp, ann, n, env)
        ts1 = _cdy_t395[0]
        bs1 = _cdy_t395[1]
        n1 = _cdy_t395[2]
        return ((ts + ts1), (bs + bs1), n1)
    return cdy_rt.primitives.list_fold(_cdy_t396, (py_emit__NO_TEXT, py_emit__NO_TEXT, k), cdy_rt.primitives.list_zip(ps, ats))
py_emit__NO_TEXT: tuple[str, ...] = ()

def py_emit__case_env(subject: core__Expr, subj: str, variant: str, env: py_emit__Env) -> py_emit__Env:
    _cdy_t397: object = subject
    if isinstance(_cdy_t397, core__Local):
        id_ = _cdy_t397.id_
        if (variant == ''):
            return env
        else:
            fields = (cdy_rt.kernel.table_at(env.generic, variant) if cdy_rt.kernel.table_has(env.generic, variant) else ())
            return env._replace(narrowed=cdy_rt.kernel.table_set(env.narrowed, id_, (subj, fields)))
    else:
        return env

def py_emit__emit_stmts(stmts: tuple[lower__Stmt, ...], level: int, env: py_emit__Env) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda st: py_emit__emit_stmt(st, level, env)), stmts), '')

def py_emit__emit_block(stmts: tuple[lower__Stmt, ...], level: int, env: py_emit__Env) -> str:
    if (len(stmts) == 0):
        return py_emit__line(level, 'pass')
    else:
        return py_emit__emit_stmts(stmts, level, env)

def py_emit__emit_params(params: tuple[core__Expr, ...], types: tuple[core__CType, ...], env: py_emit__Env, acc: tuple[str, ...]) -> tuple[str, ...]:
    while True:
        if (len(params) == 0):
            return acc
        else:
            params, types, acc = (prelude__rest(params), prelude__rest(types), (acc + (py_emit__emit_param(cdy_rt.primitives.at(params, 0), cdy_rt.primitives.at(types, 0), env),)))
            continue

def py_emit__emit_param(param: core__Expr, t: core__CType, env: py_emit__Env) -> str:
    if core__is_rest(t):
        return ('*' + py_emit__emit_expr(param, env) + ': ' + py_emit__emit_type(cdy_rt.primitives.at(core__rest_item(t), 0), env))
    else:
        return (py_emit__emit_expr(param, env) + ': ' + py_emit__emit_type(t, env))

def py_emit__emit_func(module: str, name: str, params: tuple[core__Expr, ...], body: tuple[lower__Stmt, ...], t: core__CType, level: int, env: py_emit__Env) -> str:
    _cdy_t398: object = t
    if isinstance(_cdy_t398, core__TFn):
        types = _cdy_t398.params
        ret = _cdy_t398.ret
        inner = py_emit__bind_locals((params + py_emit__bound_locals(body, ())), env._replace(locals_=cdy_rt.kernel.TABLE_EMPTY))
        tvars = py_emit__type_vars((types + (ret,)), ())
        tparams = py_emit__type_params(tvars)
        args = py_emit__comma_join(py_emit__emit_params(params, types, inner, ()))
        return ('\n' + py_emit__line(level, ('def ' + py_emit__global_py(module, name, env) + tparams + '(' + args + ') -> ' + py_emit__emit_type(ret, env) + ':')) + py_emit__emit_block(body, cdy_rt.primitives.int_add(level, 1), inner))
    else:
        return cdy_rt.primitives.fail(('defn ' + name + ': its sig must be a function type'))

def py_emit__emit_imports(modules: tuple[str, ...]) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda m: ('import ' + m + '\n')), modules), '')

def py_emit__emit_main(env: py_emit__Env) -> str:
    name = py_emit__global_py(env.top, 'main', env)
    return ('\n\nif __name__ == "__main__":\n' + py_emit__indent(1) + 'cdy_rt.primitives.run_main(' + name + ')\n')

class expand__Loaded(_cdy_NamedTuple):
    key: str
    exports: core__Exports
    tops: tuple[core__Top, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Loaded, 'Loaded', (), ('String', 'core.Exports', ('List', 'core.Top')))

class expand__MacroFile(_cdy_NamedTuple):
    key: str
    macros: tuple[form__Macro, ...]
    modules: tuple[expand__Loaded, ...]
    uses: tuple[tuple[str, str], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__MacroFile, 'MacroFile', (), ('String', ('List', 'form.Macro'), ('List', 'expand.Loaded'), ('List', ('Tup', 'String', 'String'))))

class expand__Imports(_cdy_NamedTuple):
    macros: tuple[form__Macro, ...]
    files: tuple[expand__MacroFile, ...]
    seen: cdy_rt.kernel.Table[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Imports, 'Imports', (), (('List', 'form.Macro'), ('List', 'expand.MacroFile'), ('table.Table', 'String', 'Bool')))

class expand__Ready(_cdy_NamedTuple):
    module: include__Module
    forms: tuple[node__Node, ...]
    macros: cdy_rt.kernel.Table[str, form__Macro]
    exports: core__Exports
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Ready, 'Ready', (), ('include.Module', ('seq.Seq', 'node.Node'), ('table.Table', 'String', 'form.Macro'), 'core.Exports'))

class expand__Reading(_cdy_NamedTuple):
    done: tuple[expand__Ready, ...]
    seen: cdy_rt.kernel.Table[str, bool]
    ex: expand__Expander
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Reading, 'Reading', (), (('List', 'expand.Ready'), ('table.Table', 'String', 'Bool'), 'expand.Expander'))

class expand__Pass(_cdy_NamedTuple):
    queue: tuple[node__Node, ...]
    kept: tuple[node__Node, ...]
    imports: tuple[include__Imp, ...]
    imported: expand__Imports
    own: tuple[form__Macro, ...]
    macros: cdy_rt.kernel.Table[str, form__Macro]
    defs: tuple[node__Node, ...]
    fresh: bool
    r: expand__Reading
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Pass, 'Pass', (), (('seq.Seq', 'node.Node'), ('seq.Seq', 'node.Node'), ('List', 'include.Imp'), 'expand.Imports', ('List', 'form.Macro'), ('table.Table', 'String', 'form.Macro'), ('seq.Seq', 'node.Node'), 'Bool', 'expand.Reading'))

class expand__Expander(_cdy_NamedTuple):
    builtins: cdy_rt.kernel.Table[str, core__Builtin]
    load_file: _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]]
    load_own: _cdy_Callable[[tuple[node__Node, ...], tuple[expand__MacroFile, ...], tuple[str, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]
    prelude: expand__Imports
    loaded: cdy_rt.kernel.Table[str, expand__MacroFile]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Expander, 'Expander', (), (('table.Table', 'String', 'core.Builtin'), 'Fn', 'Fn', 'expand.Imports', ('table.Table', 'String', 'expand.MacroFile')))

def expand__new_expander(builtins: cdy_rt.kernel.Table[str, core__Builtin], load_file: _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]], load_own: _cdy_Callable[[tuple[node__Node, ...], tuple[expand__MacroFile, ...], tuple[str, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]) -> expand__Expander:
    bare = expand__Expander(builtins, load_file, load_own, expand__Imports((), (), cdy_rt.kernel.TABLE_EMPTY), cdy_rt.kernel.TABLE_EMPTY)
    _cdy_path_4 = include__library_path('prelude_macros.cdy')
    form = node__Group(tuple((node__Sym('import-macros', form__NOWHERE, ()), node__Txt(_cdy_path_4, form__NOWHERE, ()))), form__NOWHERE, (), ())
    _cdy_t399 = expand__import_file(form, bare, (), bare.prelude)
    imports = _cdy_t399[0]
    ex = _cdy_t399[1]
    return ex._replace(prelude=imports)

def expand__read_program(_cdy_path_8: str, ex: expand__Expander) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    return expand__finished(expand__expand_module(_cdy_path_8, cdy_rt.primitives.path_resolve(_cdy_path_8), read__read_nodes(_cdy_path_8, cdy_rt.primitives.slurp(_cdy_path_8)), cdy_rt.primitives.path_dir(_cdy_path_8), (), expand__Reading((), cdy_rt.kernel.TABLE_EMPTY, ex)))

def expand__read_text(text: str, ex: expand__Expander) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    return expand__finished(expand__expand_module('', '', read__read_nodes('', text), '.', (), expand__Reading((), cdy_rt.kernel.TABLE_EMPTY, ex)))

def expand__finished(r: expand__Reading) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    done = r.done
    checked = include__unique_stems(cdy_rt.primitives.list_map((lambda d: d.module), cdy_rt.primitives.list_take(cdy_rt.primitives.int_sub(len(done), 1), done)), cdy_rt.kernel.TABLE_EMPTY)
    return (done, r.ex)

def expand__expand_module(_cdy_path_16: str, key: str, forms: tuple[node__Node, ...], dir_: str, stack: tuple[str, ...], r: expand__Reading) -> expand__Reading:
    declaring = include__is_declaration(key)
    p = expand__run_module(key, (core__definitions(forms) if declaring else forms), dir_, stack, False, (), r)
    kept = p.kept
    macros = p.macros
    checked = expand__no_stray_calls(kept, macros)
    stem = cdy_rt.primitives.path_stem(_cdy_path_16)
    own = core__module_exports(kept, stem)
    exports = (core__with_declared(own, forms, stem) if declaring else own)
    module = include__Module(_cdy_path_16, key, stem, kept, p.imports)
    r1 = p.r
    return r1._replace(done=(r1.done + (expand__Ready(module, kept, macros, exports),)))

def expand__run_module(key: str, forms: tuple[node__Node, ...], dir_: str, stack: tuple[str, ...], macro_file: bool, loading: tuple[str, ...], r: expand__Reading) -> expand__Pass:
    ex = r.ex
    prelude = ex.prelude
    start = expand__Pass(forms, (), (), prelude, (), expand__macro_map(prelude.macros, cdy_rt.kernel.TABLE_EMPTY), (), False, r._replace(seen=cdy_rt.kernel.table_set(r.seen, key, True)))
    inside = (stack + (key,))
    def _cdy_t401(acc: expand__Pass, i: tuple[str, include__Imp]) -> expand__Pass:
        _cdy_t400 = i
        _cdy_path_45 = _cdy_t400[0]
        imp = _cdy_t400[1]
        return expand__with_import(acc, _cdy_path_45, imp, inside)
    p = cdy_rt.primitives.list_fold(_cdy_t401, start, include__prelude_module(key))
    if macro_file:
        return expand__run_pass(p, dir_, inside, True, loading)
    else:
        return expand__load_own(expand__run_pass(p, dir_, inside, False, loading))

def expand__run_pass(p: expand__Pass, dir_: str, inside: tuple[str, ...], macro_file: bool, loading: tuple[str, ...]) -> expand__Pass:
    while True:
        if (len(p.queue) == 0):
            return p
        else:
            p = expand__step(p, dir_, inside, macro_file, loading)
            continue

def expand__step(p: expand__Pass, dir_: str, inside: tuple[str, ...], macro_file: bool, loading: tuple[str, ...]) -> expand__Pass:
    form = cdy_rt.primitives.at(p.queue, 0)
    p0 = p._replace(queue=cdy_rt.primitives.list_drop(1, p.queue))
    if (expand__head_of(form) == 'defmacro'):
        return expand__add_def(p0, form)
    else:
        p1 = (p0 if macro_file else expand__load_own(p0))
        return expand__top_form(p1, expand__expand_top(form, p1.macros), dir_, inside, loading)

def expand__top_form(p: expand__Pass, form: node__Node, dir_: str, inside: tuple[str, ...], loading: tuple[str, ...]) -> expand__Pass:
    head = expand__head_of(form)
    if (head == 'defmacro'):
        return expand__add_def(p, form)
    elif (head == 'do'):
        return p._replace(queue=(cdy_rt.primitives.list_drop(1, node__items(form)) + p.queue))
    elif (head == 'import'):
        return expand__add_import(p, form, dir_, inside)
    elif (head == 'import-macros'):
        return expand__add_macro_file(p, include__macro_import(form, dir_), loading)
    else:
        return expand__kept_form(p, expand__expand_form(form, p.macros), inside)

def expand__kept_form(p: expand__Pass, form: node__Node, inside: tuple[str, ...]) -> expand__Pass:
    stems = expand__marked_stems(form)
    p1 = cdy_rt.primitives.list_fold((lambda acc, stem: expand__with_use(acc, stem, inside)), p, stems)
    return p1._replace(kept=(p1.kept + tuple(((form if (len(stems) == 0) else expand__unmarked(form)),))))

def expand__marked_stems(form: node__Node) -> tuple[str, ...]:
    _cdy_t402: object = form
    if isinstance(_cdy_t402, node__Sym):
        name = _cdy_t402.name
        if expand__is_marked(name):
            return (cdy_rt.primitives.at(cdy_rt.primitives.split(cdy_rt.primitives.substring(name, 2, len(name)), '.'), 0),)
        else:
            return ()
    elif isinstance(_cdy_t402, node__Group):
        items = _cdy_t402.items
        return cdy_rt.primitives.list_concat(tuple(cdy_rt.primitives.list_map(expand__marked_stems, items)))
    else:
        return ()

def expand__unmarked(form: node__Node) -> node__Node:
    _cdy_t403: object = form
    if isinstance(_cdy_t403, node__Sym):
        name = _cdy_t403.name
        pos = _cdy_t403.pos
        if expand__is_marked(name):
            return node__Sym(cdy_rt.primitives.substring(name, 2, len(name)), pos, ())
        else:
            return form
    elif isinstance(_cdy_t403, node__Group):
        items = _cdy_t403.items
        _cdy_pos_81 = _cdy_t403.pos
        return node__Group(cdy_rt.primitives.list_map(expand__unmarked, items), _cdy_pos_81, (), ())
    else:
        return form

def expand__is_marked(name: str) -> bool:
    return (cdy_rt.primitives.starts_with(name, '__') and cdy_rt.primitives.str_contains('.', name))

def expand__with_use(p: expand__Pass, stem: str, inside: tuple[str, ...]) -> expand__Pass:
    uses = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.uses), p.imported.files))
    def _cdy_t405(u: tuple[str, str]) -> bool:
        _cdy_t404 = u
        s = _cdy_t404[0]
        _path = _cdy_t404[1]
        return (s == stem)
    found = cdy_rt.primitives.list_filter(_cdy_t405, uses)
    if (len(found) == 0):
        return cdy_rt.primitives.fail(('internal error: expand: no module ' + stem + " for a template's name"))
    else:
        _cdy_t406 = cdy_rt.primitives.at(found, 0)
        _s = _cdy_t406[0]
        _cdy_path_93 = _cdy_t406[1]
        key = cdy_rt.primitives.path_resolve(_cdy_path_93)
        if cdy_rt.primitives.list_any((lambda imp: (imp.key == key)), p.imports):
            return p
        else:
            return expand__with_import(p, _cdy_path_93, include__Imp(key, form__NOWHERE, prelude__Some(())), inside)

def expand__head_of(form: node__Node) -> str:
    items = node__items(form)
    if (len(items) == 0):
        return ''
    else:
        return node__name(cdy_rt.primitives.at(items, 0))

def expand__expand_top(form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> node__Node:
    while True:
        head = expand__head_of(form)
        if cdy_rt.kernel.table_has(macros, head):
            form = expand__expand_call(cdy_rt.kernel.table_at(macros, head), cdy_rt.primitives.list_drop(1, node__items(form)), node__pos(form))
            continue
        else:
            return form

def expand__add_def(p: expand__Pass, form: node__Node) -> expand__Pass:
    d = expand__expand_form(form, expand__macro_map(p.imported.macros, cdy_rt.kernel.TABLE_EMPTY))
    return p._replace(defs=(p.defs + tuple((d,))))._replace(fresh=True)

def expand__load_own(p: expand__Pass) -> expand__Pass:
    if p.fresh:
        own = expand__load_own_defs(p.defs, p.imported.files, expand__run_time_names(p.kept), p.r.ex)
        return p._replace(own=own)._replace(fresh=False)._replace(macros=expand__macro_map(own, expand__macro_map(p.imported.macros, cdy_rt.kernel.TABLE_EMPTY)))
    else:
        return p

def expand__add_import(p: expand__Pass, form: node__Node, dir_: str, inside: tuple[str, ...]) -> expand__Pass:
    _cdy_t407 = include__import_parts(include__import_shape(None), form)
    name = _cdy_t407[0]
    only = _cdy_t407[1]
    pos = node__pos(form)
    _cdy_path_113 = include__import_path('import', dir_, name, pos)
    return expand__with_import(p, _cdy_path_113, include__Imp(cdy_rt.primitives.path_resolve(_cdy_path_113), pos, only), inside)

def expand__with_import(p: expand__Pass, _cdy_path_115: str, imp: include__Imp, inside: tuple[str, ...]) -> expand__Pass:
    key = imp.key
    r = p.r
    r1 = (cdy_rt.primitives.fail((form__pos_text(imp.pos) + 'import: cycle ' + include__cycle_text(inside, key))) if cdy_rt.primitives.list_contains(key, inside) else (r if cdy_rt.kernel.table_has(r.seen, key) else expand__expand_module(_cdy_path_115, key, read__read_nodes(_cdy_path_115, cdy_rt.primitives.slurp(_cdy_path_115)), cdy_rt.primitives.path_dir(_cdy_path_115), inside, r)))
    return p._replace(imports=(p.imports + (imp,)))._replace(r=r1)

def expand__add_macro_file(p: expand__Pass, form: node__Node, loading: tuple[str, ...]) -> expand__Pass:
    r = p.r
    _cdy_t408 = expand__import_file(form, r.ex, loading, p.imported)
    _cdy_imported_125 = _cdy_t408[0]
    ex1 = _cdy_t408[1]
    return p._replace(imported=_cdy_imported_125)._replace(r=r._replace(ex=ex1))._replace(macros=expand__macro_map(p.own, expand__macro_map(_cdy_imported_125.macros, cdy_rt.kernel.TABLE_EMPTY)))

def expand__no_stray_calls(forms: tuple[node__Node, ...], macros: cdy_rt.kernel.Table[str, form__Macro]) -> bool:
    stray = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_calls(f, macros)), forms))
    if (len(stray) == 0):
        return True
    else:
        call = cdy_rt.primitives.at(stray, 0)
        name = expand__head_of(call)
        return cdy_rt.primitives.fail((form__pos_text(node__pos(call)) + name + ': a macro is used only below the defmacro or import-macros that makes it one'))

def expand__stray_calls(form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> tuple[node__Node, ...]:
    _cdy_t409: object = form
    if isinstance(_cdy_t409, node__Group):
        items = _cdy_t409.items
        head = expand__head_of(form)
        if cdy_rt.kernel.table_has(macros, head):
            return tuple((form,))
        elif cdy_rt.kernel.table_has(include__SHAPES, head):
            return expand__stray_by(cdy_rt.kernel.table_at(include__SHAPES, head), cdy_rt.primitives.list_drop(1, items), macros)
        else:
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_calls(f, macros)), items))
    else:
        return ()

def expand__stray_by(shape: tuple[syntax__Syntax, ...], args: tuple[node__Node, ...], macros: cdy_rt.kernel.Table[str, form__Macro]) -> tuple[node__Node, ...]:
    if (len(args) == 0):
        return ()
    elif (len(shape) == 0):
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda a: expand__stray_calls(a, macros)), args))
    else:
        _cdy_t410: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t410, syntax__SynOpt):
            item = _cdy_t410.item
            return expand__stray_by(((item,) + prelude__rest(shape)), args, macros)
        elif isinstance(_cdy_t410, syntax__SynRest):
            _cdy_item_143 = _cdy_t410.item
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda a: expand__stray_as(_cdy_item_143, a, macros)), args))
        else:
            return (expand__stray_as(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0), macros) + expand__stray_by(prelude__rest(shape), cdy_rt.primitives.list_drop(1, args), macros))

def expand__stray_as(c: syntax__Syntax, form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> tuple[node__Node, ...]:
    _cdy_t411: object = c
    if isinstance(_cdy_t411, syntax__SynExpr):
        return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t411, syntax__SynList):
        item = _cdy_t411.item
        _cdy_t412: object = form
        if isinstance(_cdy_t412, node__Group):
            items = _cdy_t412.items
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_as(item, f, macros)), items))
        else:
            return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t411, syntax__SynTup):
        cats = _cdy_t411.items
        _cdy_t413: object = form
        if isinstance(_cdy_t413, node__Group):
            _cdy_items_152 = _cdy_t413.items
            return expand__stray_by(cats, _cdy_items_152, macros)
        else:
            return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t411, syntax__SynOpt):
        _cdy_item_153 = _cdy_t411.item
        return expand__stray_as(_cdy_item_153, form, macros)
    elif isinstance(_cdy_t411, syntax__SynRest):
        _cdy_item_154 = _cdy_t411.item
        return expand__stray_as(_cdy_item_154, form, macros)
    else:
        return ()

def expand__macro_map(macros: tuple[form__Macro, ...], start: cdy_rt.kernel.Table[str, form__Macro]) -> cdy_rt.kernel.Table[str, form__Macro]:
    def _cdy_t414(acc: cdy_rt.kernel.Table[str, form__Macro], macro: form__Macro) -> cdy_rt.kernel.Table[str, form__Macro]:
        name = macro.name
        if cdy_rt.kernel.table_has(acc, name):
            return cdy_rt.primitives.fail((form__pos_text(macro.pos) + 'defmacro: ' + name + ' is already a macro'))
        else:
            return cdy_rt.kernel.table_set(acc, name, macro)
    return cdy_rt.primitives.list_fold(_cdy_t414, start, macros)

def expand__import_file(form: node__Node, ex: expand__Expander, loading: tuple[str, ...], acc: expand__Imports) -> tuple[expand__Imports, expand__Expander]:
    _cdy_path_164 = expand__macro_path(form)
    key = cdy_rt.primitives.path_resolve(_cdy_path_164)
    if cdy_rt.kernel.table_has(acc.seen, key):
        return (acc, ex)
    elif cdy_rt.primitives.list_contains(key, loading):
        return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'import-macros: ' + _cdy_path_164 + ' imports itself'))
    else:
        _cdy_t415 = ((cdy_rt.kernel.table_at(ex.loaded, key), ex) if cdy_rt.kernel.table_has(ex.loaded, key) else expand__load_new(_cdy_path_164, key, ex, loading))
        file = _cdy_t415[0]
        ex1 = _cdy_t415[1]
        return (expand__Imports((acc.macros + file.macros), expand__add_files((file,), acc.files), cdy_rt.kernel.table_set(acc.seen, key, True)), ex1)

def expand__load_new(_cdy_path_168: str, key: str, ex: expand__Expander, loading: tuple[str, ...]) -> tuple[expand__MacroFile, expand__Expander]:
    _cdy_t416 = ex.load_file(_cdy_path_168, ex, (loading + (key,)))
    file = _cdy_t416[0]
    ex1 = _cdy_t416[1]
    return (file, ex1._replace(loaded=cdy_rt.kernel.table_set(ex1.loaded, key, file)))

def expand__macro_path(form: node__Node) -> str:
    _cdy_t417: object = cdy_rt.primitives.at(node__items(form), 1)
    if isinstance(_cdy_t417, node__Txt):
        _cdy_path_175 = _cdy_t417.val
        return _cdy_path_175
    else:
        return cdy_rt.primitives.fail((form__pos_text(node__pos(form)) + 'import-macros: expected (import-macros name)'))

def expand__add_files(files: tuple[expand__MacroFile, ...], start: tuple[expand__MacroFile, ...]) -> tuple[expand__MacroFile, ...]:
    def _cdy_t418(acc: tuple[expand__MacroFile, ...], f: expand__MacroFile) -> tuple[expand__MacroFile, ...]:
        if cdy_rt.primitives.list_any((lambda g: (g.key == f.key)), acc):
            return acc
        else:
            return (acc + (f,))
    return cdy_rt.primitives.list_fold(_cdy_t418, start, files)

def expand__run_time_names(kept: tuple[node__Node, ...]) -> tuple[str, ...]:
    _cdy_t420 = (lambda form: node__name(cdy_rt.primitives.at(node__items(form), 1)))
    def _cdy_t419(form: node__Node) -> bool:
        items = node__items(form)
        return ((len(items) > 1) and cdy_rt.primitives.list_contains(node__name(cdy_rt.primitives.at(items, 0)), ('def', 'defn')))
    return tuple(cdy_rt.primitives.list_map(_cdy_t420, cdy_rt.primitives.list_filter(_cdy_t419, kept)))

def expand__load_own_defs(defs: tuple[node__Node, ...], files: tuple[expand__MacroFile, ...], run_time: tuple[str, ...], ex: expand__Expander) -> tuple[form__Macro, ...]:
    builtins = ex.builtins
    checked = expand__unique_names(defs, builtins, cdy_rt.kernel.TABLE_EMPTY)
    run = ex.load_own(expand__macro_program(defs, builtins), files, run_time)
    return expand__macro_list(defs, run)

def expand__library_builtins(_: None) -> cdy_rt.kernel.Table[str, core__Builtin]:
    decls = include__library_path('special.cdy')
    _cdy_t422 = read__read_nodes(decls, cdy_rt.primitives.slurp(decls))
    def _cdy_t421(file: str) -> tuple[str, tuple[node__Node, ...]]:
        _cdy_path_195 = include__library_path(file)
        return (file, read__read_nodes(_cdy_path_195, cdy_rt.primitives.slurp(_cdy_path_195)))
    return core__read_builtins(_cdy_t422, cdy_rt.primitives.list_map(_cdy_t421, (('system.cdy',) + cdy_rt.primitives.list_map((lambda name: (name + '.cdy')), include__declaration_modules(None)))), cdy_rt.kernel.SPELLINGS)

def expand__macro_program(defs: tuple[node__Node, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[node__Node, ...]:
    def _cdy_t423(d: node__Node) -> tuple[node__Node, ...]:
        items = expand__defmacro_items(d, builtins)
        pos = node__pos(d)
        fname = node__Sym(expand__macro_fn(node__name(cdy_rt.primitives.at(items, 1))), pos, ())
        args = node__Sym('args__', pos, ())
        type_ = node__Group(tuple((node__Sym('Fn', pos, ()), node__Group(tuple((node__Group(tuple((node__Sym('List', pos, ()), node__Sym('Form', pos, ()))), pos, (), ()),)), pos, (), ()), node__Sym('Form', pos, ()))), pos, (), ())
        body = node__Group(tuple((node__Sym('let', pos, ()), node__Group(expand__param_binds(cdy_rt.primitives.at(items, 2), args, pos), pos, (), ()), cdy_rt.primitives.at(items, 3))), pos, (), ())
        return tuple((node__Group(tuple((node__Sym('sig', pos, ()), fname, type_)), pos, (), ()), node__Group(tuple((node__Sym('defn', pos, ()), fname, node__Group(tuple((args,)), pos, (), ()), body)), pos, (), ())))
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t423, defs))

def expand__defmacro_items(form: node__Node, builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[node__Node, ...]:
    items = node__items(form)
    where = form__pos_text(node__pos(form))
    if ((len(items) != 4) or (node__name(cdy_rt.primitives.at(items, 1)) == '')):
        return cdy_rt.primitives.fail((where + 'defmacro: expected (defmacro name (params) body) or (defmacro name args body)'))
    elif core__is_special(node__name(cdy_rt.primitives.at(items, 1)), builtins):
        return cdy_rt.primitives.fail((where + 'defmacro: ' + node__name(cdy_rt.primitives.at(items, 1)) + ' is a special form'))
    elif (not expand__params_ok(cdy_rt.primitives.at(items, 2))):
        return cdy_rt.primitives.fail((where + 'defmacro: a parameter must be a name'))
    else:
        return items

def expand__params_ok(params: node__Node) -> bool:
    _cdy_t424: object = params
    if isinstance(_cdy_t424, node__Sym):
        return True
    elif isinstance(_cdy_t424, node__Group):
        items = _cdy_t424.items
        return expand__all_names(items)
    else:
        return False

def expand__all_names(forms: tuple[node__Node, ...]) -> bool:
    return cdy_rt.primitives.list_all((lambda f: (node__name(f) != '')), forms)

def expand__param_binds(params: node__Node, args: node__Node, pos: form__Pos) -> tuple[node__Node, ...]:
    if (node__name(params) == ''):
        return expand__arg_binds(node__items(params), args, pos)
    else:
        return tuple((node__Group(tuple((params, args)), pos, (), ()),))

def expand__arg_binds(params: tuple[node__Node, ...], args: node__Node, pos: form__Pos) -> tuple[node__Node, ...]:
    def _cdy_t426(ip: tuple[int, node__Node]) -> node__Node:
        _cdy_t425 = ip
        i = _cdy_t425[0]
        p = _cdy_t425[1]
        return node__Group(tuple((p, node__Group(tuple((node__Sym('at', pos, ()), args, node__IntLit(i, pos, ()))), pos, (), ()))), pos, (), ())
    return cdy_rt.primitives.list_map(_cdy_t426, cdy_rt.primitives.list_zip(tuple(cdy_rt.primitives.list_range(0, len(params))), params))

def expand__macro_fn(name: str) -> str:
    return ('macro__' + name)

def expand__unique_names(defs: tuple[node__Node, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin], start: cdy_rt.kernel.Table[str, bool]) -> bool:
    def _cdy_t427(seen: cdy_rt.kernel.Table[str, bool], d: node__Node) -> cdy_rt.kernel.Table[str, bool]:
        name = node__name(cdy_rt.primitives.at(expand__defmacro_items(d, builtins), 1))
        if cdy_rt.kernel.table_has(seen, name):
            return cdy_rt.primitives.fail((form__pos_text(node__pos(d)) + 'defmacro: ' + name + ' is defined twice'))
        else:
            return cdy_rt.kernel.table_set(seen, name, True)
    _seen = cdy_rt.primitives.list_fold(_cdy_t427, start, defs)
    return True

def expand__macro_list(defs: tuple[node__Node, ...], run_of: _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]) -> tuple[form__Macro, ...]:
    def _cdy_t428(d: node__Node) -> form__Macro:
        items = node__items(d)
        name = node__name(cdy_rt.primitives.at(items, 1))
        params = cdy_rt.primitives.at(items, 2)
        arity = (len(node__items(params)) if (node__name(params) == '') else -1)
        run = run_of(expand__macro_fn(name))
        return form__Macro(name, arity, run, node__pos(d))
    return tuple(cdy_rt.primitives.list_map(_cdy_t428, defs))

def expand__expand_all(forms: tuple[node__Node, ...], macros: cdy_rt.kernel.Table[str, form__Macro]) -> tuple[node__Node, ...]:
    return cdy_rt.primitives.list_map((lambda f: expand__expand_form(f, macros)), forms)

def expand__expand_form(form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> node__Node:
    while True:
        _cdy_t429: object = form
        if isinstance(_cdy_t429, node__Group):
            items = _cdy_t429.items
            pos = _cdy_t429.pos
            head = ('' if (len(items) == 0) else node__name(cdy_rt.primitives.at(items, 0)))
            if cdy_rt.kernel.table_has(macros, head):
                form = expand__expand_call(cdy_rt.kernel.table_at(macros, head), cdy_rt.primitives.list_drop(1, items), pos)
                continue
            elif (head == 'format'):
                form = expand__format_form(cdy_rt.primitives.list_drop(1, items), pos)
                continue
            elif cdy_rt.kernel.table_has(include__SHAPES, head):
                shape = cdy_rt.kernel.table_at(include__SHAPES, head)
                if (not syntax__fits_shape(shape, cdy_rt.primitives.list_drop(1, items))):
                    return cdy_rt.primitives.fail((form__pos_text(pos) + head + ': expected ' + syntax__shape_text(head, shape)))
                elif (head == 'quasi'):
                    return node__Group(tuple((cdy_rt.primitives.at(items, 0), expand__expand_unqs(cdy_rt.primitives.at(items, 1), macros))), pos, (), ())
                else:
                    return node__Group((cdy_rt.primitives.list_take(1, items) + expand__expand_by(shape, cdy_rt.primitives.list_drop(1, items), macros)), pos, (), ())
            else:
                return node__Group(expand__expand_all(items, macros), pos, (), ())
        else:
            return form

def expand__expand_unqs(form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> node__Node:
    _cdy_t430: object = form
    if isinstance(_cdy_t430, node__Group):
        items = _cdy_t430.items
        pos = _cdy_t430.pos
        head = ('' if (len(items) == 0) else node__name(cdy_rt.primitives.at(items, 0)))
        if (cdy_rt.primitives.list_contains(head, ('unq', 'unq-sp')) and (len(items) == 2)):
            return node__Group(tuple((cdy_rt.primitives.at(items, 0), expand__expand_form(cdy_rt.primitives.at(items, 1), macros))), pos, (), ())
        else:
            return node__Group(cdy_rt.primitives.list_map((lambda f: expand__expand_unqs(f, macros)), items), pos, (), ())
    else:
        return form

def expand__format_form(args: tuple[node__Node, ...], pos: form__Pos) -> node__Node:
    _cdy_t431: object = (cdy_rt.primitives.at(args, 0) if (len(args) == 1) else node__Sym('', pos, ()))
    if isinstance(_cdy_t431, node__Txt):
        text = _cdy_t431.val
        where = _cdy_t431.pos
        parts = expand__format_parts(text, where, 0, '', pos, expand__NO_FORMS)
        if (len(parts) == 0):
            return node__Txt('', where, ())
        elif (len(parts) == 1):
            return cdy_rt.primitives.at(parts, 0)
        else:
            return node__Group((tuple((node__Sym('system.++', pos, ()),)) + parts), pos, (), ())
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + 'format: expected one string literal'))
expand__NO_FORMS: tuple[node__Node, ...] = ()

def expand__format_parts(text: str, where: form__Pos, i: int, acc: str, pos: form__Pos, parts: tuple[node__Node, ...]) -> tuple[node__Node, ...]:
    while True:
        c = (cdy_rt.primitives.substring(text, i, cdy_rt.primitives.int_add(i, 1)) if (i < len(text)) else '')
        next_ = (cdy_rt.primitives.substring(text, cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_add(i, 2)) if (cdy_rt.primitives.int_add(i, 1) < len(text)) else '')
        if (c == ''):
            return expand__add_text(parts, acc, where)
        elif ((c == '{') and (next_ == '{')):
            i, acc = (cdy_rt.primitives.int_add(i, 2), (acc + '{'))
            continue
        elif ((c == '}') and (next_ == '}')):
            i, acc = (cdy_rt.primitives.int_add(i, 2), (acc + '}'))
            continue
        elif (c == '}'):
            return cdy_rt.primitives.fail((form__pos_text(pos) + 'format: unmatched } (write }} for a brace)'))
        elif (c == '{'):
            end = expand__hole_end(text, cdy_rt.primitives.int_add(i, 1), pos)
            at_hole = expand__text_pos(text, cdy_rt.primitives.int_add(i, 1), where)
            forms = read__read_hole(cdy_rt.primitives.substring(text, cdy_rt.primitives.int_add(i, 1), end), at_hole)
            if (len(forms) != 1):
                return cdy_rt.primitives.fail((form__pos_text(pos) + 'format: a {hole} must hold exactly one form'))
            else:
                i, acc, parts = (cdy_rt.primitives.int_add(end, 1), '', (expand__add_text(parts, acc, where) + tuple((node__Group(tuple((node__Sym('system.text', at_hole, ()), cdy_rt.primitives.at(forms, 0))), at_hole, (), ()),))))
                continue
        else:
            i, acc = (cdy_rt.primitives.int_add(i, 1), (acc + c))
            continue

def expand__text_pos(text: str, i: int, where: form__Pos) -> form__Pos:
    if (where.line == 0):
        return where
    else:
        before = cdy_rt.primitives.substring(text, 0, i)
        lines = cdy_rt.primitives.split(before, '\n')
        last = cdy_rt.primitives.at(lines, cdy_rt.primitives.int_sub(len(lines), 1))
        if (len(lines) == 1):
            return form__Pos(where.file, where.line, cdy_rt.primitives.int_add(cdy_rt.primitives.int_add(where.col, 1), i))
        else:
            return form__Pos(where.file, cdy_rt.primitives.int_add(where.line, cdy_rt.primitives.int_sub(len(lines), 1)), cdy_rt.primitives.int_add(len(last), 1))

def expand__hole_end(text: str, i: int, pos: form__Pos) -> int:
    return expand__scan_hole(text, i, 0, False, pos)

def expand__scan_hole(text: str, i: int, depth: int, in_string: bool, pos: form__Pos) -> int:
    while True:
        c = (cdy_rt.primitives.substring(text, i, cdy_rt.primitives.int_add(i, 1)) if (i < len(text)) else '')
        if (c == ''):
            return cdy_rt.primitives.fail((form__pos_text(pos) + 'format: unmatched { (write {{ for a brace)'))
        elif (c == '\\'):
            i = cdy_rt.primitives.int_add(i, 2)
            continue
        elif (c == '"'):
            i, in_string = (cdy_rt.primitives.int_add(i, 1), (not in_string))
            continue
        elif in_string:
            i = cdy_rt.primitives.int_add(i, 1)
            continue
        elif (c == '{'):
            i, depth = (cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_add(depth, 1))
            continue
        elif ((c == '}') and (depth == 0)):
            return i
        elif (c == '}'):
            i, depth = (cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_sub(depth, 1))
            continue
        else:
            i = cdy_rt.primitives.int_add(i, 1)
            continue

def expand__add_text(parts: tuple[node__Node, ...], acc: str, where: form__Pos) -> tuple[node__Node, ...]:
    if (acc == ''):
        return parts
    else:
        return (parts + tuple((node__Txt(acc, where, ()),)))

def expand__expand_by(shape: tuple[syntax__Syntax, ...], args: tuple[node__Node, ...], macros: cdy_rt.kernel.Table[str, form__Macro]) -> tuple[node__Node, ...]:
    if (len(args) == 0):
        return args
    elif (len(shape) == 0):
        return expand__expand_all(args, macros)
    else:
        _cdy_t432: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t432, syntax__SynOpt):
            item = _cdy_t432.item
            return expand__expand_by(((item,) + prelude__rest(shape)), args, macros)
        elif isinstance(_cdy_t432, syntax__SynRest):
            _cdy_item_292 = _cdy_t432.item
            return cdy_rt.primitives.list_map((lambda a: expand__expand_as(_cdy_item_292, a, macros)), args)
        else:
            return (tuple((expand__expand_as(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0), macros),)) + expand__expand_by(prelude__rest(shape), cdy_rt.primitives.list_drop(1, args), macros))

def expand__expand_as(c: syntax__Syntax, form: node__Node, macros: cdy_rt.kernel.Table[str, form__Macro]) -> node__Node:
    _cdy_t433: object = c
    if isinstance(_cdy_t433, syntax__SynExpr):
        return expand__expand_form(form, macros)
    elif isinstance(_cdy_t433, syntax__SynList):
        item = _cdy_t433.item
        _cdy_t434: object = form
        if isinstance(_cdy_t434, node__Group):
            items = _cdy_t434.items
            p = _cdy_t434.pos
            return node__Group(cdy_rt.primitives.list_map((lambda f: expand__expand_as(item, f, macros)), items), p, (), ())
        else:
            return expand__expand_form(form, macros)
    elif isinstance(_cdy_t433, syntax__SynTup):
        cats = _cdy_t433.items
        _cdy_t435: object = form
        if isinstance(_cdy_t435, node__Group):
            _cdy_items_302 = _cdy_t435.items
            _cdy_p_303 = _cdy_t435.pos
            return node__Group(expand__expand_by(cats, _cdy_items_302, macros), _cdy_p_303, (), ())
        else:
            return expand__expand_form(form, macros)
    elif isinstance(_cdy_t433, syntax__SynOpt):
        _cdy_item_304 = _cdy_t433.item
        return expand__expand_as(_cdy_item_304, form, macros)
    elif isinstance(_cdy_t433, syntax__SynRest):
        _cdy_item_305 = _cdy_t433.item
        return expand__expand_as(_cdy_item_305, form, macros)
    else:
        return form

def expand__expand_call(macro: form__Macro, args: tuple[node__Node, ...], pos: form__Pos) -> node__Node:
    arity = macro.arity
    where = (form__pos_text(pos) + macro.name + ': ')
    if ((arity >= 0) and (arity != len(args))):
        return cdy_rt.primitives.fail((where + 'expected ' + str(arity) + ' argument(s), got ' + str(len(args))))
    else:
        return expand__stamp(node__from_form(cdy_rt.primitives.call_macro(macro.run, tuple(cdy_rt.primitives.list_map(node__to_form, args)), where)), pos)

def expand__stamp(form: node__Node, pos: form__Pos) -> node__Node:
    _cdy_t436: object = form
    if isinstance(_cdy_t436, node__Group):
        items = _cdy_t436.items
        p = _cdy_t436.pos
        return node__Group(expand__stamp_all(items, pos), (pos if (p.line == 0) else p), (), ())
    else:
        if (node__pos(form).line == 0):
            return expand__form_at(form, pos)
        else:
            return form

def expand__form_at(form: node__Node, pos: form__Pos) -> node__Node:
    _cdy_t437: object = form
    if isinstance(_cdy_t437, node__Sym):
        v = _cdy_t437.name
        return node__Sym(v, pos, ())
    elif isinstance(_cdy_t437, node__Txt):
        _cdy_v_318 = _cdy_t437.val
        return node__Txt(_cdy_v_318, pos, ())
    elif isinstance(_cdy_t437, node__IntLit):
        _cdy_v_319 = _cdy_t437.val
        return node__IntLit(_cdy_v_319, pos, ())
    elif isinstance(_cdy_t437, node__LongLit):
        _cdy_v_320 = _cdy_t437.val
        return node__LongLit(_cdy_v_320, pos, ())
    elif isinstance(_cdy_t437, node__ByteLit):
        _cdy_v_321 = _cdy_t437.val
        return node__ByteLit(_cdy_v_321, pos, ())
    elif isinstance(_cdy_t437, node__FloatLit):
        _cdy_v_322 = _cdy_t437.val
        return node__FloatLit(_cdy_v_322, pos, ())
    elif isinstance(_cdy_t437, node__DoubleLit):
        _cdy_v_323 = _cdy_t437.val
        return node__DoubleLit(_cdy_v_323, pos, ())
    elif isinstance(_cdy_t437, node__CharLit):
        _cdy_v_324 = _cdy_t437.val
        return node__CharLit(_cdy_v_324, pos, ())
    elif isinstance(_cdy_t437, node__BoolLit):
        _cdy_v_325 = _cdy_t437.val
        return node__BoolLit(_cdy_v_325, pos, ())
    else:
        return form

def expand__stamp_all(forms: tuple[node__Node, ...], pos: form__Pos) -> tuple[node__Node, ...]:
    return cdy_rt.primitives.list_map((lambda f: expand__stamp(f, pos)), forms)

class check__Ctx(_cdy_NamedTuple):
    globals_: cdy_rt.kernel.Table[str, core__CType]
    shapes: cdy_rt.kernel.Table[str, check__Shape]
    sums: cdy_rt.kernel.Table[str, check__Shape]
    builtins: cdy_rt.kernel.Table[str, core__Builtin]
    here: form__Pos
    env: cdy_rt.kernel.Table[str, core__CType]
    narrowed: cdy_rt.kernel.Table[str, str]
    wheres: cdy_rt.kernel.Table[str, tuple[core__Pred, ...]]
    ifaces: cdy_rt.kernel.Table[str, check__Iface]
    instances: cdy_rt.kernel.Table[str, bool]
    given: tuple[core__Pred, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Ctx, 'Ctx', (), (('table.Table', 'String', 'core.CType'), ('table.Table', 'String', 'check.Shape'), ('table.Table', 'String', 'check.Shape'), ('table.Table', 'String', 'core.Builtin'), 'form.Pos', ('table.Table', 'String', 'core.CType'), ('table.Table', 'String', 'String'), ('table.Table', 'String', ('List', 'core.Pred')), ('table.Table', 'String', 'check.Iface'), ('table.Table', 'String', 'Bool'), ('List', 'core.Pred')))

class check__Iface(_cdy_NamedTuple):
    tvar: str
    requires: tuple[core__Pred, ...]
    ops: tuple[tuple[str, core__CType], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Iface, 'Iface', (), ('String', ('List', 'core.Pred'), ('List', ('Tup', 'String', 'core.CType'))))

class check__Wanted(_cdy_NamedTuple):
    pred: core__Pred
    what: str
    here: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Wanted, 'Wanted', (), ('core.Pred', 'String', 'form.Pos'))

class check__Shape(_cdy_NamedTuple):
    tvars: tuple[str, ...]
    fields: tuple[tuple[str, core__CType], ...]
    sum_: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Shape, 'Shape', (), (('List', 'String'), ('List', ('Tup', 'String', 'core.CType')), 'String'))

class check__St(_cdy_NamedTuple):
    subst: cdy_rt.kernel.Table[str, core__CType]
    n: int
    errors: tuple[str, ...]
    types: cdy_rt.kernel.Table[str, core__CType]
    pending: cdy_rt.kernel.Table[int, check__Pending]
    compared: cdy_rt.kernel.Table[int, check__Compared]
    wanted: cdy_rt.kernel.Table[int, check__Wanted]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__St, 'St', (), (('table.Table', 'String', 'core.CType'), 'Int', ('List', 'String'), ('table.Table', 'String', 'core.CType'), ('table.Table', 'Int', 'check.Pending'), ('table.Table', 'Int', 'check.Compared'), ('table.Table', 'Int', 'check.Wanted')))

def check__log_add[a](log: cdy_rt.kernel.Table[int, a], items: tuple[a, ...]) -> cdy_rt.kernel.Table[int, a]:
    return cdy_rt.primitives.list_fold((lambda acc, x: cdy_rt.kernel.table_set(acc, cdy_rt.kernel.table_size(acc), x)), log, items)

def check__log_items[a](log: cdy_rt.kernel.Table[int, a]) -> tuple[a, ...]:
    return tuple(cdy_rt.kernel.table_values(log))

class check__Pending(_cdy_NamedTuple):
    obj: core__Expr
    field: str
    what: str
    on: core__CType
    t: core__CType
    here: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Pending, 'Pending', (), ('core.Expr', 'String', 'String', 'core.CType', 'core.CType', 'form.Pos'))

class check__Compared(_cdy_NamedTuple):
    var: str
    what: str
    here: form__Pos
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Compared, 'Compared', (), ('String', 'String', 'form.Pos'))

class check__Res(_cdy_NamedTuple):
    t: core__CType
    st: check__St
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Res, 'Res', (), ('core.CType', 'check.St'))

def check__tcon(name: str) -> core__CType:
    return core__TCon(core__SYSTEM, name, ())

def check__key_tcon(key: str, args: tuple[core__CType, ...]) -> core__CType:
    parts = cdy_rt.primitives.split(key, '.')
    if (len(parts) == 2):
        return core__TCon(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), args)
    else:
        return core__TCon('', key, args)

def check__type_check(tops0: tuple[core__Top, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[core__Top, ...]:
    tops = tops0
    instance_errors = check__check_instances(tops, check__top_ifaces(tops))
    checked_instances = (cdy_rt.primitives.fail(cdy_rt.primitives.join(instance_errors, '\n')) if (len(instance_errors) > 0) else True)
    _cdy_t438 = check__check_program(tops, builtins)
    typed_tops = _cdy_t438[0]
    errors = _cdy_t438[1]
    order_errors = (check__check_order(tops, check__order_of(tops), cdy_rt.kernel.TABLE_EMPTY) if (len(errors) == 0) else ())
    if (len(errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.join(errors, '\n'))
    elif (len(order_errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.join(order_errors, '\n'))
    else:
        return typed_tops

def check__check_instances(tops: tuple[core__Top, ...], ifaces: cdy_rt.kernel.Table[str, check__Iface]) -> tuple[str, ...]:
    have = check__top_instances(tops)
    def _cdy_t441(acc: tuple[cdy_rt.kernel.Table[str, str], tuple[str, ...]], top: core__Top) -> tuple[cdy_rt.kernel.Table[str, str], tuple[str, ...]]:
        _cdy_t439 = acc
        seen = _cdy_t439[0]
        errs = _cdy_t439[1]
        _cdy_t440: object = top
        if isinstance(_cdy_t440, core__TInstance):
            iface = _cdy_t440.iface
            t = _cdy_t440.t
            pos = _cdy_t440.pos
            key = (iface + ' ' + check__instance_key(t))
            if cdy_rt.kernel.table_has(seen, key):
                return (seen, (errs + ((form__pos_text(pos) + 'instance ' + check__key_name(iface) + ' for ' + check__key_name(check__instance_key(t)) + ': there is one already, at ' + cdy_rt.kernel.table_at(seen, key)),)))
            else:
                return (cdy_rt.kernel.table_set(seen, key, check__pos_text0(pos)), errs)
        else:
            return acc
    _cdy_t442 = cdy_rt.primitives.list_fold(_cdy_t441, (check__NO_SEEN, check__NO_ERRORS), tops)
    _seen = _cdy_t442[0]
    errors = _cdy_t442[1]
    return (errors + cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda top: check__required_errors(top, ifaces, have)), tops)))

def check__required_errors(top: core__Top, ifaces: cdy_rt.kernel.Table[str, check__Iface], have: cdy_rt.kernel.Table[str, bool]) -> tuple[str, ...]:
    _cdy_t443: object = top
    if isinstance(_cdy_t443, core__TInstance):
        iface = _cdy_t443.iface
        t = _cdy_t443.t
        pos = _cdy_t443.pos
        if cdy_rt.kernel.table_has(ifaces, iface):
            def _cdy_t444(p: core__Pred) -> tuple[str, ...]:
                if cdy_rt.kernel.table_has(have, check__instance_of(p.iface, t)):
                    return check__NO_ERRORS
                else:
                    return ((form__pos_text(pos) + 'instance ' + check__key_name(iface) + ' for ' + check__key_name(check__instance_key(t)) + ': needs an instance of ' + check__key_name(p.iface) + ' for ' + check__key_name(check__instance_key(t)) + ', which ' + check__key_name(iface) + ' requires'),)
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t444, cdy_rt.kernel.table_at(ifaces, iface).requires))
        else:
            return check__NO_ERRORS
    else:
        return check__NO_ERRORS

def check__instance_of(iface: str, t: core__CType) -> str:
    return (iface + ' ' + check__instance_key(t))

def check__top_instances(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, bool]:
    def _cdy_t446(acc: cdy_rt.kernel.Table[str, bool], top: core__Top) -> cdy_rt.kernel.Table[str, bool]:
        _cdy_t445: object = top
        if isinstance(_cdy_t445, core__TInstance):
            iface = _cdy_t445.iface
            t = _cdy_t445.t
            return cdy_rt.kernel.table_set(acc, check__instance_of(iface, t), True)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t446, check__NO_FLAGS, tops)
check__NO_FLAGS: cdy_rt.kernel.Table[str, bool] = cdy_rt.kernel.TABLE_EMPTY

def check__top_ifaces(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, check__Iface]:
    def _cdy_t448(acc: cdy_rt.kernel.Table[str, check__Iface], top: core__Top) -> cdy_rt.kernel.Table[str, check__Iface]:
        _cdy_t447: object = top
        if isinstance(_cdy_t447, core__TInterface):
            m = _cdy_t447.module
            name = _cdy_t447.name
            tvar = _cdy_t447.tvar
            requires = _cdy_t447.requires
            ops = _cdy_t447.ops
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), check__Iface(tvar, requires, ops))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t448, check__NO_IFACES, tops)
check__NO_IFACES: cdy_rt.kernel.Table[str, check__Iface] = cdy_rt.kernel.TABLE_EMPTY

def check__top_wheres(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, tuple[core__Pred, ...]]:
    def _cdy_t450(acc: cdy_rt.kernel.Table[str, tuple[core__Pred, ...]], top: core__Top) -> cdy_rt.kernel.Table[str, tuple[core__Pred, ...]]:
        _cdy_t449: object = top
        if isinstance(_cdy_t449, core__TWhere):
            m = _cdy_t449.module
            name = _cdy_t449.name
            preds = _cdy_t449.preds
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), preds)
        elif isinstance(_cdy_t449, core__TInterface):
            _cdy_m_59 = _cdy_t449.module
            _cdy_name_60 = _cdy_t449.name
            tvar = _cdy_t449.tvar
            ops = _cdy_t449.ops
            return cdy_rt.primitives.list_fold((lambda a, op: cdy_rt.kernel.table_set(a, core__global_key(_cdy_m_59, check__op_name(op)), (core__Pred(core__global_key(_cdy_m_59, _cdy_name_60), core__TVar(tvar)),))), acc, ops)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t450, check__NO_WHERES, tops)
check__NO_WHERES: cdy_rt.kernel.Table[str, tuple[core__Pred, ...]] = cdy_rt.kernel.TABLE_EMPTY
check__NO_PREDS: tuple[core__Pred, ...] = ()

def check__op_name(op: tuple[str, core__CType]) -> str:
    _cdy_t451 = op
    name = _cdy_t451[0]
    return name

def check__op_types(tops: tuple[core__Top, ...], start: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    def _cdy_t455(acc: cdy_rt.kernel.Table[str, core__CType], top: core__Top) -> cdy_rt.kernel.Table[str, core__CType]:
        _cdy_t452: object = top
        if isinstance(_cdy_t452, core__TInterface):
            m = _cdy_t452.module
            ops = _cdy_t452.ops
            def _cdy_t454(a: cdy_rt.kernel.Table[str, core__CType], op: tuple[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
                _cdy_t453 = op
                name = _cdy_t453[0]
                t = _cdy_t453[1]
                return cdy_rt.kernel.table_set(a, core__global_key(m, name), t)
            return cdy_rt.primitives.list_fold(_cdy_t454, acc, ops)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t455, start, tops)

def check__type_instances(tops: tuple[core__Top, ...], ifaces: cdy_rt.kernel.Table[str, check__Iface]) -> tuple[core__Top, ...]:
    def _cdy_t457(top: core__Top) -> core__Top:
        _cdy_t456: object = top
        if isinstance(_cdy_t456, core__TInstance):
            m = _cdy_t456.module
            iface = _cdy_t456.iface
            t = _cdy_t456.t
            defs = _cdy_t456.defs
            pos = _cdy_t456.pos
            if cdy_rt.kernel.table_has(ifaces, iface):
                i = cdy_rt.kernel.table_at(ifaces, iface)
                vars_ = cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, i.tvar, t)
                return core__TInstance(m, iface, t, cdy_rt.primitives.list_map((lambda d: check__typed_def(d, i.ops, vars_)), defs), pos)
            else:
                return top
        else:
            return top
    return cdy_rt.primitives.list_map(_cdy_t457, tops)

def check__typed_def(d: core__Top, ops: tuple[tuple[str, core__CType], ...], vars_: cdy_rt.kernel.Table[str, core__CType]) -> core__Top:
    def _cdy_t460(_cdy_name_91: str) -> core__CType:
        def _cdy_t459(op: tuple[str, core__CType]) -> core__CType:
            _cdy_t458 = op
            _n = _cdy_t458[0]
            t = _cdy_t458[1]
            return t
        return check__put_vars(cdy_rt.primitives.at(cdy_rt.primitives.list_map(_cdy_t459, cdy_rt.primitives.list_filter((lambda op: (check__op_name(op) == _cdy_name_91)), ops)), 0), vars_)
    t_of = _cdy_t460
    _cdy_t461: object = d
    if isinstance(_cdy_t461, core__TDef):
        m = _cdy_t461.module
        name = _cdy_t461.name
        init = _cdy_t461.init
        pos = _cdy_t461.pos
        return core__TDef(m, name, init, t_of(name), pos)
    elif isinstance(_cdy_t461, core__TDefn):
        _cdy_m_101 = _cdy_t461.module
        _cdy_name_102 = _cdy_t461.name
        params = _cdy_t461.params
        body = _cdy_t461.body
        _cdy_pos_105 = _cdy_t461.pos
        return core__TDefn(_cdy_m_101, _cdy_name_102, params, body, t_of(_cdy_name_102), _cdy_pos_105)
    else:
        return d

def check__given_of(top: core__Top, ctx: check__Ctx) -> tuple[core__Pred, ...]:
    _cdy_t463: object = top
    if isinstance(_cdy_t463, core__TDef):
        m = _cdy_t463.module
        name = _cdy_t463.name
        _cdy_t462 = core__global_key(m, name)
    elif isinstance(_cdy_t463, core__TDefn):
        _cdy_m_110 = _cdy_t463.module
        _cdy_name_111 = _cdy_t463.name
        _cdy_t462 = core__global_key(_cdy_m_110, _cdy_name_111)
    else:
        _cdy_t462 = ''
    key = _cdy_t462
    if cdy_rt.kernel.table_has(ctx.wheres, key):
        return check__with_required(cdy_rt.kernel.table_at(ctx.wheres, key), ctx)
    else:
        return check__NO_PREDS

def check__with_required(preds: tuple[core__Pred, ...], ctx: check__Ctx) -> tuple[core__Pred, ...]:
    def _cdy_t464(p: core__Pred) -> tuple[core__Pred, ...]:
        if cdy_rt.kernel.table_has(ctx.ifaces, p.iface):
            i = cdy_rt.kernel.table_at(ctx.ifaces, p.iface)
            vars_ = cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, i.tvar, p.t)
            return ((p,) + check__with_required(cdy_rt.primitives.list_map((lambda r: core__Pred(r.iface, check__put_vars(r.t, vars_))), i.requires), ctx))
        else:
            return (p,)
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t464, preds))

def check__check_wanted(ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t466(st: check__St, w: check__Wanted) -> check__St:
        iface = w.pred.iface
        iname = check__key_name(iface)
        t = check__resolve_type(w.pred.t, st.subst)
        c = ctx._replace(here=w.here)
        what = w.what
        _cdy_t465: object = t
        if isinstance(_cdy_t465, core__TCon):
            m = _cdy_t465.module
            name = _cdy_t465.name
            if check__is_any(t):
                return check__report((what + ': needs an instance of ' + iname + ', but its type is Any'), c, st)
            elif cdy_rt.kernel.table_has(ctx.instances, check__instance_of(iface, t)):
                return st
            else:
                return check__report((what + ': no instance of ' + iname + ' for ' + check__show(t, st.subst)), c, st)
        elif isinstance(_cdy_t465, core__TVar):
            v = _cdy_t465.name
            if cdy_rt.kernel.table_has(st.subst, ('any' + v)):
                return check__report((what + ': needs an instance of ' + iname + ', but its type is Any'), c, st)
            elif check__is_flexible(v):
                return check__report((what + ': the type it is used at is never known, and needs an instance of ' + iname), c, st)
            elif cdy_rt.primitives.list_any((lambda p: ((p.iface == iface) and (p.t == t))), ctx.given):
                return st
            else:
                return check__report((what + ': needs ' + iname + ' of ' + v + ': add (where (' + iname + ' ' + v + ')) to the sig'), c, st)
        else:
            assert isinstance(_cdy_t465, core__TFn)
            return check__report((what + ': no instance of ' + iname + ' for a function'), c, st)
    return cdy_rt.primitives.list_fold(_cdy_t466, start, check__log_items(start.wanted))

def check__instantiate_wanted(t: core__CType, preds: tuple[core__Pred, ...], name: str, ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__instantiate(core__TFn(cdy_rt.primitives.list_map((lambda p: p.t), preds), t), st)
    _cdy_t467: object = r.t
    if isinstance(_cdy_t467, core__TFn):
        ps = _cdy_t467.params
        t1 = _cdy_t467.ret
        ws = cdy_rt.primitives.list_map((lambda i: check__Wanted(core__Pred(cdy_rt.primitives.at(preds, i).iface, cdy_rt.primitives.at(ps, i)), name, ctx.here)), cdy_rt.primitives.list_range(0, len(preds)))
        return check__Res(t1, r.st._replace(wanted=check__log_add(r.st.wanted, ws)))
    else:
        return r
check__NO_SEEN: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.TABLE_EMPTY
check__NO_ERRORS: tuple[str, ...] = ()

def check__instance_key(t: core__CType) -> str:
    _cdy_t468: object = t
    if isinstance(_cdy_t468, core__TCon):
        m = _cdy_t468.module
        name = _cdy_t468.name
        return core__global_key(m, name)
    else:
        return ''

def check__key_name(key: str) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    return cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))

def check__pos_text0(pos: form__Pos) -> str:
    t = form__pos_text(pos)
    if (len(t) < 2):
        return t
    else:
        return cdy_rt.primitives.substring(t, 0, cdy_rt.primitives.int_sub(len(t), 2))

def check__check_program(tops: tuple[core__Top, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[tuple[core__Top, ...], tuple[str, ...]]:
    ifaces = check__top_ifaces(tops)
    ctx = check__Ctx(check__op_types(tops, check__top_types(tops)), check__top_shapes(tops), check__top_sums(tops), builtins, form__NOWHERE, cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY, check__top_wheres(tops), ifaces, check__top_instances(tops), check__NO_PREDS)
    return check__check_tops(check__type_instances(tops, ifaces), ctx, check__St(cdy_rt.kernel.TABLE_EMPTY, 0, (), cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY))

def check__defn_label(name: str) -> str:
    if ((len(name) > 7) and (cdy_rt.primitives.substring(name, 0, 7) == 'macro__')):
        return ('defmacro ' + cdy_rt.primitives.substring(name, 7, len(name)))
    else:
        return ('defn ' + name)

def check__check_tops(tops: tuple[core__Top, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__Top, ...], tuple[str, ...]]:
    def _cdy_t469(s: check__St, top: core__Top) -> tuple[check__St, core__Top]:
        named = check__retype_top(top, (lambda t, k: core__TVar(('?e' + str(k)))))
        fresh_st = s._replace(subst=cdy_rt.kernel.TABLE_EMPTY, types=cdy_rt.kernel.TABLE_EMPTY, compared=cdy_rt.kernel.TABLE_EMPTY, wanted=cdy_rt.kernel.TABLE_EMPTY)
        c = ctx._replace(given=check__given_of(top, ctx))
        s1 = check__check_wanted(c, check__check_compared(c, check__solve_pending(c, check__check_top(named, c, fresh_st))))
        return (s1, check__retype_top(named, (lambda t, k: check__node_type(t, s1))))
    _cdy_t470 = cdy_rt.primitives.list_map_acc(_cdy_t469, st, tops)
    st1 = _cdy_t470[0]
    done = _cdy_t470[1]
    return (done, st1.errors)

def check__check_top(top: core__Top, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t471: object = top
    if isinstance(_cdy_t471, core__TDef):
        name = _cdy_t471.name
        init = _cdy_t471.init
        t = _cdy_t471.t
        pos = _cdy_t471.pos
        return check__check_expr(init, t, ('def ' + name), ctx._replace(here=pos), st)
    elif isinstance(_cdy_t471, core__TDefn):
        _cdy_name_177 = _cdy_t471.name
        params = _cdy_t471.params
        body = _cdy_t471.body
        _cdy_t_180 = _cdy_t471.t
        _cdy_pos_181 = _cdy_t471.pos
        c = ctx._replace(here=_cdy_pos_181)
        _cdy_t472: object = _cdy_t_180
        if isinstance(_cdy_t472, core__TFn):
            ptypes = _cdy_t472.params
            ret = _cdy_t472.ret
            inside = check__body_types(ptypes)
            return check__check_expr(body, ret, check__defn_label(_cdy_name_177), c._replace(env=check__bind_all(params, inside, c.env, 0)), check__typed_all(params, inside, st))
        else:
            return st
    elif isinstance(_cdy_t471, core__TExpr):
        e = _cdy_t471.expr
        return check__infer(e, ctx, st).st
    elif isinstance(_cdy_t471, core__TInstance):
        iface = _cdy_t471.iface
        _cdy_t_188 = _cdy_t471.t
        defs = _cdy_t471.defs
        _cdy_pos_190 = _cdy_t471.pos
        return cdy_rt.primitives.list_fold((lambda s, d: check__check_instance_def(d, iface, _cdy_t_188, ctx._replace(here=_cdy_pos_190), s)), st, defs)
    else:
        return st

def check__check_instance_def(d: core__Top, iface: str, t: core__CType, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t473: object = d
    if isinstance(_cdy_t473, core__TDefn):
        name = _cdy_t473.name
        params = _cdy_t473.params
        dt = _cdy_t473.t
        pos = _cdy_t473.pos
        if (core__fn_arity(dt) == len(params)):
            return check__check_top(d, ctx, st)
        else:
            return check__report(('instance ' + check__key_name(iface) + ' for ' + check__key_name(check__instance_key(t)) + ': ' + name + ' takes ' + str(core__fn_arity(dt)) + ' argument(s), as the interface says'), ctx._replace(here=pos), st)
    else:
        return check__check_top(d, ctx, st)

def check__body_types(ptypes: tuple[core__CType, ...]) -> tuple[core__CType, ...]:
    def _cdy_t474(p: core__CType) -> core__CType:
        if core__is_rest(p):
            return core__TCon(core__SYSTEM, 'List', core__rest_item(p))
        else:
            return p
    return cdy_rt.primitives.list_map(_cdy_t474, ptypes)

def check__bind_all(params: tuple[core__Expr, ...], types: tuple[core__CType, ...], env: cdy_rt.kernel.Table[str, core__CType], i: int) -> cdy_rt.kernel.Table[str, core__CType]:
    while True:
        if ((i == len(params)) or (i == len(types))):
            return env
        else:
            env, i = (cdy_rt.kernel.table_set(env, check__local_key(cdy_rt.primitives.at(params, i)), cdy_rt.primitives.at(types, i)), cdy_rt.primitives.int_add(i, 1))
            continue

def check__local_key(e: core__Expr) -> str:
    _cdy_t475: object = e
    if isinstance(_cdy_t475, core__Local):
        name = _cdy_t475.name
        id_ = _cdy_t475.id_
        return (name + '#' + str(id_))
    else:
        return ''

def check__top_types(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, core__CType]:
    def _cdy_t477(acc: cdy_rt.kernel.Table[str, core__CType], top: core__Top) -> cdy_rt.kernel.Table[str, core__CType]:
        _cdy_t476: object = top
        if isinstance(_cdy_t476, core__TDef):
            m = _cdy_t476.module
            name = _cdy_t476.name
            t = _cdy_t476.t
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), t)
        elif isinstance(_cdy_t476, core__TDefn):
            _cdy_m_217 = _cdy_t476.module
            _cdy_name_218 = _cdy_t476.name
            _cdy_t_219 = _cdy_t476.t
            return cdy_rt.kernel.table_set(acc, core__global_key(_cdy_m_217, _cdy_name_218), _cdy_t_219)
        elif isinstance(_cdy_t476, core__TDeft):
            _cdy_m_220 = _cdy_t476.module
            _cdy_name_221 = _cdy_t476.name
            tvars = _cdy_t476.tvars
            fields = _cdy_t476.fields
            return cdy_rt.kernel.table_set(acc, core__global_key(_cdy_m_220, _cdy_name_221), core__TFn(check__fields_types(fields), core__TCon(_cdy_m_220, _cdy_name_221, check__tvar_types(tvars))))
        elif isinstance(_cdy_t476, core__TDeftSum):
            _cdy_m_224 = _cdy_t476.module
            _cdy_name_225 = _cdy_t476.name
            _cdy_tvars_226 = _cdy_t476.tvars
            variants = _cdy_t476.variants
            return check__variant_types(variants, _cdy_m_224, core__TCon(_cdy_m_224, _cdy_name_225, check__tvar_types(_cdy_tvars_226)), acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t477, cdy_rt.kernel.TABLE_EMPTY, tops)

def check__variant_types(variants: tuple[core__Variant, ...], module: str, sum_: core__CType, start: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    return cdy_rt.primitives.list_fold((lambda acc, v: cdy_rt.kernel.table_set(acc, core__global_key(module, v.name), core__TFn(check__fields_types(v.fields), sum_))), start, variants)

def check__fields_types(fields: tuple[tuple[str, core__CType], ...]) -> tuple[core__CType, ...]:
    def _cdy_t479(f: tuple[str, core__CType]) -> core__CType:
        _cdy_t478 = f
        _name = _cdy_t478[0]
        t = _cdy_t478[1]
        return t
    return cdy_rt.primitives.list_map(_cdy_t479, fields)

def check__tvar_types(names: tuple[str, ...]) -> tuple[core__CType, ...]:
    return cdy_rt.primitives.list_map((lambda name: core__TVar(name)), names)

def check__top_shapes(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, check__Shape]:
    def _cdy_t481(acc: cdy_rt.kernel.Table[str, check__Shape], top: core__Top) -> cdy_rt.kernel.Table[str, check__Shape]:
        _cdy_t480: object = top
        if isinstance(_cdy_t480, core__TDeft):
            m = _cdy_t480.module
            name = _cdy_t480.name
            tvars = _cdy_t480.tvars
            fields = _cdy_t480.fields
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), check__Shape(tvars, fields, ''))
        elif isinstance(_cdy_t480, core__TDeftSum):
            _cdy_m_247 = _cdy_t480.module
            _cdy_name_248 = _cdy_t480.name
            _cdy_tvars_249 = _cdy_t480.tvars
            variants = _cdy_t480.variants
            return check__variant_shapes(variants, _cdy_tvars_249, _cdy_m_247, _cdy_name_248, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t481, cdy_rt.kernel.TABLE_EMPTY, tops)

def check__variant_shapes(variants: tuple[core__Variant, ...], tvars: tuple[str, ...], module: str, sum_: str, start: cdy_rt.kernel.Table[str, check__Shape]) -> cdy_rt.kernel.Table[str, check__Shape]:
    return cdy_rt.primitives.list_fold((lambda acc, v: cdy_rt.kernel.table_set(acc, core__global_key(module, v.name), check__Shape(tvars, v.fields, core__global_key(module, sum_)))), start, variants)

def check__top_sums(tops: tuple[core__Top, ...]) -> cdy_rt.kernel.Table[str, check__Shape]:
    def _cdy_t483(acc: cdy_rt.kernel.Table[str, check__Shape], top: core__Top) -> cdy_rt.kernel.Table[str, check__Shape]:
        _cdy_t482: object = top
        if isinstance(_cdy_t482, core__TDeftSum):
            m = _cdy_t482.module
            name = _cdy_t482.name
            tvars = _cdy_t482.tvars
            variants = _cdy_t482.variants
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), check__Shape(tvars, cdy_rt.primitives.list_map((lambda v: (core__global_key(m, v.name), core__ANY)), variants), ''))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t483, cdy_rt.kernel.TABLE_EMPTY, tops)

def check__check_expr(e: core__Expr, want: core__CType, what: str, outer: check__Ctx, st: check__St) -> check__St:
    while True:
        ctx = check__at_node(e, outer)
        _cdy_t484: object = e
        if isinstance(_cdy_t484, core__If):
            test = _cdy_t484.test
            then = _cdy_t484.then
            other = _cdy_t484.other
            if check__is_var(check__prune(want, st.subst)):
                return check__infer_expect(e, want, what, ctx, st)
            else:
                rt = check__infer(test, ctx, st)
                st1 = check__expect_is(check__tcon('Bool'), rt.t, 'if: the test', ctx, rt.st)
                return check__typed(e, want, check__check_expr(other, want, what, ctx, check__check_expr(then, want, what, ctx, st1)))
        elif isinstance(_cdy_t484, core__Do):
            body = _cdy_t484.body
            return check__typed(e, want, (check__expect(want, check__tcon('Unit'), what, ctx, st) if (len(body) == 0) else check__check_expr(cdy_rt.primitives.at(body, cdy_rt.primitives.int_sub(len(body), 1)), want, what, ctx, check__infer_do(cdy_rt.primitives.slice_(body, 0, cdy_rt.primitives.int_sub(len(body), 1)), ctx, check__Res(core__ANY, st)).st)))
        elif isinstance(_cdy_t484, core__Call):
            callee = _cdy_t484.callee
            args = _cdy_t484.args
            _cdy_t485: object = callee
            if isinstance(_cdy_t485, core__Lambda):
                params = _cdy_t485.params
                _cdy_body_281 = _cdy_t485.body
                if (len(params) == len(args)):
                    _cdy_t486 = check__infer_all(args, ctx, st)
                    ts = _cdy_t486[0]
                    st0 = _cdy_t486[1]
                    _cdy_st1_284 = check__typed_all(params, ts, check__typed(callee, core__TFn(ts, want), check__typed(e, want, st0)))
                    e, outer, st = (_cdy_body_281, ctx._replace(env=check__bind_all(params, ts, ctx.env, 0)), _cdy_st1_284)
                    continue
                else:
                    return check__infer_expect(e, want, what, ctx, st)
            else:
                return check__infer_expect(e, want, what, ctx, st)
        elif isinstance(_cdy_t484, core__Lambda):
            return check__check_lambda(e, want, what, ctx, st)
        elif isinstance(_cdy_t484, core__The):
            ty = _cdy_t484.type_
            x = _cdy_t484.expr
            return check__check_rest_value(e, check__infer_the(ty, x, ctx, st), want, what, ctx)
        elif isinstance(_cdy_t484, core__Global):
            return check__check_rest_value(e, check__name_type(e, ctx, st), want, what, ctx)
        elif isinstance(_cdy_t484, core__Prim):
            return check__check_rest_value(e, check__name_type(e, ctx, st), want, what, ctx)
        elif isinstance(_cdy_t484, core__MatchE):
            subject = _cdy_t484.subject
            clauses = _cdy_t484.clauses
            default = _cdy_t484.default
            if check__is_any(check__prune(want, st.subst)):
                return check__infer(e, ctx, st).st
            else:
                return check__infer_expect(e, want, what, ctx, st)
        else:
            return check__infer_expect(e, want, what, ctx, st)

def check__at_node(e: core__Expr, ctx: check__Ctx) -> check__Ctx:
    pos = check__node_pos(e)
    if (pos.line == 0):
        return ctx
    else:
        return ctx._replace(here=pos)

def check__node_pos(e: core__Expr) -> form__Pos:
    _cdy_t487: object = e
    if isinstance(_cdy_t487, core__Lit):
        form = _cdy_t487.form
        return form__form_pos(form)
    elif isinstance(_cdy_t487, core__Local):
        pos = _cdy_t487.pos
        return pos
    elif isinstance(_cdy_t487, core__Global):
        _cdy_pos_296 = _cdy_t487.pos
        return _cdy_pos_296
    elif isinstance(_cdy_t487, core__Prim):
        _cdy_pos_297 = _cdy_t487.pos
        return _cdy_pos_297
    elif isinstance(_cdy_t487, core__Do):
        _cdy_pos_298 = _cdy_t487.pos
        return _cdy_pos_298
    elif isinstance(_cdy_t487, core__Call):
        _cdy_pos_299 = _cdy_t487.pos
        return _cdy_pos_299
    elif isinstance(_cdy_t487, core__If):
        _cdy_pos_300 = _cdy_t487.pos
        return _cdy_pos_300
    elif isinstance(_cdy_t487, core__Lambda):
        _cdy_pos_301 = _cdy_t487.pos
        return _cdy_pos_301
    elif isinstance(_cdy_t487, core__Tuple):
        _cdy_pos_302 = _cdy_t487.pos
        return _cdy_pos_302
    elif isinstance(_cdy_t487, core__ListOf):
        _cdy_pos_303 = _cdy_t487.pos
        return _cdy_pos_303
    elif isinstance(_cdy_t487, core__Field):
        _cdy_pos_304 = _cdy_t487.pos
        return _cdy_pos_304
    elif isinstance(_cdy_t487, core__Assoc):
        _cdy_pos_305 = _cdy_t487.pos
        return _cdy_pos_305
    elif isinstance(_cdy_t487, core__MatchE):
        _cdy_pos_306 = _cdy_t487.pos
        return _cdy_pos_306
    elif isinstance(_cdy_t487, core__The):
        _cdy_pos_307 = _cdy_t487.pos
        return _cdy_pos_307
    else:
        return form__NOWHERE

def check__is_missing_else(e: core__Expr) -> bool:
    _cdy_t488: object = e
    if isinstance(_cdy_t488, core__Prim):
        name = _cdy_t488.name
        pos = _cdy_t488.pos
        return ((name == 'nil') and (pos == form__NOWHERE))
    else:
        return False

def check__infer_expect(e: core__Expr, want: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    r = check__infer(e, ctx, st)
    return check__expect(want, r.t, what, ctx, r.st)

def check__infer(e: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__infer_node(e, ctx, st)
    return check__Res(r.t, check__typed(e, r.t, r.st))

def check__infer_node(e: core__Expr, outer: check__Ctx, st: check__St) -> check__Res:
    ctx = check__at_node(e, outer)
    _cdy_t489: object = e
    if isinstance(_cdy_t489, core__Lit):
        form = _cdy_t489.form
        return check__Res(check__literal_type(form), st)
    elif isinstance(_cdy_t489, core__Local):
        name = _cdy_t489.name
        key = check__local_key(e)
        return check__Res((cdy_rt.kernel.table_at(ctx.env, key) if cdy_rt.kernel.table_has(ctx.env, key) else core__ANY), st)
    elif isinstance(_cdy_t489, core__Global):
        return check__as_value(check__name_type(e, ctx, st))
    elif isinstance(_cdy_t489, core__Prim):
        return check__as_value(check__name_type(e, ctx, st))
    elif isinstance(_cdy_t489, core__Call):
        callee = _cdy_t489.callee
        args = _cdy_t489.args
        return check__infer_call(callee, args, ctx, st)
    elif isinstance(_cdy_t489, core__If):
        test = _cdy_t489.test
        then = _cdy_t489.then
        other = _cdy_t489.other
        rt = check__infer(test, ctx, st)
        st1 = check__expect_is(check__tcon('Bool'), rt.t, 'if: the test', ctx, rt.st)
        ra = check__infer(then, ctx, st1)
        rb = check__infer(other, ctx, ra.st)
        if check__is_missing_else(other):
            return check__Res(check__tcon('Unit'), check__expect_is(check__tcon('Unit'), ra.t, 'if: with no else, the then', ctx, rb.st))
        else:
            return check__join_types(ra.t, rb.t, 'if: the branches', ctx, rb.st)
    elif isinstance(_cdy_t489, core__Do):
        body = _cdy_t489.body
        return check__infer_do(body, ctx, check__Res(check__tcon('Unit'), st))
    elif isinstance(_cdy_t489, core__Lambda):
        params = _cdy_t489.params
        _cdy_body_339 = _cdy_t489.body
        return check__infer_lambda(params, _cdy_body_339, ctx, st)
    elif isinstance(_cdy_t489, core__Tuple):
        items = _cdy_t489.items
        _cdy_t490 = check__infer_all(items, ctx, st)
        ts = _cdy_t490[0]
        _cdy_st1_342 = _cdy_t490[1]
        return check__Res(core__TCon(core__SYSTEM, 'Tup', ts), _cdy_st1_342)
    elif isinstance(_cdy_t489, core__ListOf):
        _cdy_items_343 = _cdy_t489.items
        return check__infer_list_of(_cdy_items_343, ctx, st)
    elif isinstance(_cdy_t489, core__Field):
        obj = _cdy_t489.obj
        field = _cdy_t489.field
        return check__infer_field(obj, field, ctx, st)
    elif isinstance(_cdy_t489, core__Assoc):
        _cdy_obj_346 = _cdy_t489.obj
        fields = _cdy_t489.fields
        return check__infer_assoc(_cdy_obj_346, fields, ctx, st)
    elif isinstance(_cdy_t489, core__MatchE):
        subject = _cdy_t489.subject
        clauses = _cdy_t489.clauses
        default = _cdy_t489.default
        return check__infer_match(subject, clauses, default, ctx, st)
    elif isinstance(_cdy_t489, core__The):
        ty = _cdy_t489.type_
        x = _cdy_t489.expr
        return check__as_value(check__infer_the(ty, x, ctx, st))
    else:
        return check__Res(core__ANY, st)

def check__infer_the(ty: core__CType, x: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    ri = check__instantiate(ty, st)
    return check__Res(ri.t, check__check_expr(x, ri.t, 'the: the expression', ctx, ri.st))

def check__literal_type(form: form__Form) -> core__CType:
    _cdy_t491: object = form
    if isinstance(_cdy_t491, form__Txt):
        return check__tcon('String')
    elif isinstance(_cdy_t491, form__IntLit):
        return check__tcon('Int')
    elif isinstance(_cdy_t491, form__LongLit):
        return check__tcon('Long')
    elif isinstance(_cdy_t491, form__ByteLit):
        return check__tcon('Byte')
    elif isinstance(_cdy_t491, form__FloatLit):
        return check__tcon('Float')
    elif isinstance(_cdy_t491, form__DoubleLit):
        return check__tcon('Double')
    elif isinstance(_cdy_t491, form__CharLit):
        return check__tcon('Char')
    elif isinstance(_cdy_t491, form__BoolLit):
        return check__tcon('Bool')
    else:
        return core__ANY

def check__name_type(e: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t492: object = e
    if isinstance(_cdy_t492, core__Global):
        m = _cdy_t492.module
        name = _cdy_t492.name
        key = core__global_key(m, name)
        if (not cdy_rt.kernel.table_has(ctx.globals_, key)):
            return check__Res(core__ANY, st)
        elif cdy_rt.kernel.table_has(ctx.wheres, key):
            return check__noted(name, check__instantiate_wanted(cdy_rt.kernel.table_at(ctx.globals_, key), cdy_rt.kernel.table_at(ctx.wheres, key), name, ctx, st), ctx)
        else:
            return check__noted(name, check__instantiate(cdy_rt.kernel.table_at(ctx.globals_, key), st), ctx)
    elif isinstance(_cdy_t492, core__Prim):
        _cdy_name_365 = _cdy_t492.name
        return check__noted(_cdy_name_365, check__prim_type(_cdy_name_365, ctx, st), ctx)
    else:
        return check__Res(core__ANY, st)

def check__noted(name: str, r: check__Res, ctx: check__Ctx) -> check__Res:
    vars_ = check__equatable_vars(r.t)
    if (len(vars_) == 0):
        return r
    else:
        return check__Res(r.t, r.st._replace(compared=check__log_add(r.st.compared, cdy_rt.primitives.list_map((lambda v: check__Compared(v, name, ctx.here)), vars_))))

def check__equatable_vars(t: core__CType) -> tuple[str, ...]:
    def _cdy_t493(acc: tuple[str, ...], v: str) -> tuple[str, ...]:
        if cdy_rt.primitives.list_contains(v, acc):
            return acc
        else:
            return (acc + (v,))
    return cdy_rt.primitives.list_fold(_cdy_t493, (), check__all_equatable(t))

def check__all_equatable(t: core__CType) -> tuple[str, ...]:
    _cdy_t494: object = t
    if isinstance(_cdy_t494, core__TVar):
        name = _cdy_t494.name
        if (check__is_flexible(name) and (core__constraint_of(name) == 'equatable')):
            return (name,)
        else:
            return ()
    elif isinstance(_cdy_t494, core__TCon):
        args = _cdy_t494.args
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(check__all_equatable, args))
    else:
        assert isinstance(_cdy_t494, core__TFn)
        params = _cdy_t494.params
        ret = _cdy_t494.ret
        return (cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(check__all_equatable, params)) + check__all_equatable(ret))

def check__check_rest_value(e: core__Expr, r: check__Res, want: core__CType, what: str, ctx: check__Ctx) -> check__St:
    full = r.t
    w = check__prune(want, r.st.subst)
    _cdy_t495: object = full
    if isinstance(_cdy_t495, core__TFn):
        params = _cdy_t495.params
        ret = _cdy_t495.ret
        if (not core__is_variadic(full)):
            return check__expect(want, full, what, ctx, check__typed(e, full, r.st))
        elif core__is_variadic(w):
            return check__expect(want, full, what, ctx, check__typed(e, check__as_value(r).t, r.st))
        else:
            _cdy_t496: object = w
            if isinstance(_cdy_t496, core__TFn):
                wparams = _cdy_t496.params
                if (len(wparams) >= cdy_rt.primitives.int_sub(len(params), 1)):
                    spread = core__TFn(check__spread_rest(params, len(wparams)), ret)
                    return check__expect(want, spread, what, ctx, check__typed(e, spread, r.st))
                else:
                    return check__expect(want, check__as_value(r).t, what, ctx, check__typed(e, check__as_value(r).t, r.st))
            else:
                return check__expect(want, check__as_value(r).t, what, ctx, check__typed(e, check__as_value(r).t, r.st))
    else:
        return check__expect(want, full, what, ctx, check__typed(e, full, r.st))

def check__as_value(r: check__Res) -> check__Res:
    _cdy_t497: object = r.t
    if isinstance(_cdy_t497, core__TFn):
        params = _cdy_t497.params
        ret = _cdy_t497.ret
        if core__is_variadic(r.t):
            return check__Res(core__TFn(cdy_rt.primitives.slice_(params, 0, cdy_rt.primitives.int_sub(len(params), 1)), ret), r.st)
        else:
            return r
    else:
        return r

def check__infer_callee(callee: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t498: object = callee
    if isinstance(_cdy_t498, core__Global):
        return check__callee_typed(callee, check__name_type(callee, ctx, st))
    elif isinstance(_cdy_t498, core__Prim):
        return check__callee_typed(callee, check__name_type(callee, ctx, st))
    elif isinstance(_cdy_t498, core__The):
        ty = _cdy_t498.type_
        x = _cdy_t498.expr
        return check__callee_typed(callee, check__infer_the(ty, x, ctx, st))
    else:
        return check__infer(callee, ctx, st)

def check__callee_typed(callee: core__Expr, r: check__Res) -> check__Res:
    return check__Res(r.t, check__typed(callee, check__as_value(r).t, r.st))

def check__prim_type(name: str, ctx: check__Ctx, st: check__St) -> check__Res:
    if cdy_rt.kernel.table_has(ctx.builtins, name):
        _cdy_t499: object = cdy_rt.kernel.table_at(ctx.builtins, name)
        if isinstance(_cdy_t499, core__Typed):
            type_ = _cdy_t499.type_
            return check__instantiate(type_, st)
        else:
            return check__Res(core__ANY, st)
    else:
        return check__Res(core__ANY, st)

def check__infer_all(es: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__CType, ...], check__St]:
    def _cdy_t500(s: check__St, e: core__Expr) -> tuple[check__St, core__CType]:
        r = check__infer(e, ctx, s)
        return (r.st, r.t)
    _cdy_t501 = cdy_rt.primitives.list_map_acc(_cdy_t500, st, es)
    st1 = _cdy_t501[0]
    ts = _cdy_t501[1]
    return (ts, st1)

def check__infer_list_of(items: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rv = check__fresh(st)
    st1 = cdy_rt.primitives.list_fold((lambda s, e: check__infer_expect(e, rv.t, 'List: an item', ctx, s)), rv.st, items)
    return check__Res(core__TCon(core__SYSTEM, 'List', (rv.t,)), st1)

def check__infer_do(body: tuple[core__Expr, ...], ctx: check__Ctx, start: check__Res) -> check__Res:
    return cdy_rt.primitives.list_fold((lambda last, e: check__infer(e, ctx, last.st)), start, body)

def check__infer_lambda(params: tuple[core__Expr, ...], body: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t502 = check__fresh_types(len(params), st, ())
    ptypes = _cdy_t502[0]
    st1 = _cdy_t502[1]
    inner = ctx._replace(env=check__bind_all(params, ptypes, ctx.env, 0))
    r = check__infer(body, inner, check__typed_all(params, ptypes, st1))
    return check__Res(core__TFn(ptypes, r.t), r.st)

def check__fresh_types(count: int, st: check__St, acc: tuple[core__CType, ...]) -> tuple[tuple[core__CType, ...], check__St]:
    while True:
        if (count == 0):
            return (acc, st)
        else:
            count, st, acc = (cdy_rt.primitives.int_sub(count, 1), st._replace(n=cdy_rt.primitives.int_add(st.n, 1)), (acc + (core__TVar(('?' + str(st.n))),)))
            continue

def check__fresh(st: check__St) -> check__Res:
    return check__Res(core__TVar(('?' + str(st.n))), st._replace(n=cdy_rt.primitives.int_add(st.n, 1)))

def check__infer_call(callee: core__Expr, args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t503: object = callee
    if isinstance(_cdy_t503, core__Lambda):
        params = _cdy_t503.params
        body = _cdy_t503.body
        if (len(params) == len(args)):
            return check__typed_callee(callee, args, check__infer_applied(params, body, args, ctx, st))
        else:
            return check__infer_called(callee, args, ctx, st)
    elif isinstance(_cdy_t503, core__Prim):
        name = _cdy_t503.name
        return check__infer_called(callee, args, ctx, st)
    else:
        return check__infer_called(callee, args, ctx, st)

def check__infer_applied(params: tuple[core__Expr, ...], body: core__Expr, args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t504 = check__infer_all(args, ctx, st)
    ts = _cdy_t504[0]
    st1 = _cdy_t504[1]
    inner = ctx._replace(env=check__bind_all(params, ts, ctx.env, 0))
    return check__infer(body, inner, check__typed_all(params, ts, st1))

def check__infer_called(callee: core__Expr, args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rc = check__infer_callee(callee, ctx, st)
    ct = check__prune(rc.t, rc.st.subst)
    name = check__callee_name(callee)
    _cdy_t505: object = ct
    if isinstance(_cdy_t505, core__TFn):
        params = _cdy_t505.params
        ret = _cdy_t505.ret
        if core__is_variadic(ct):
            if (len(args) < cdy_rt.primitives.int_sub(len(params), 1)):
                st1 = check__report(('(' + name + ' ...) takes at least ' + str(cdy_rt.primitives.int_sub(len(params), 1)) + ' argument(s), got ' + str(len(args))), ctx, rc.st)
                return check__Res(ret, check__args_st(args, ctx, st1))
            else:
                return check__Res(ret, check__check_args(args, check__spread_rest(params, len(args)), name, ctx, rc.st))
        elif (len(params) != len(args)):
            unit = ('field(s)' if cdy_rt.kernel.table_has(ctx.shapes, check__global_key_of(callee)) else 'argument(s)')
            _cdy_st1_462 = check__report(('(' + name + ' ...) takes ' + str(len(params)) + ' ' + unit + ', got ' + str(len(args))), ctx, rc.st)
            return check__Res(ret, check__args_st(args, ctx, _cdy_st1_462))
        else:
            return check__Res(ret, check__check_args(args, params, name, ctx, rc.st))
    elif isinstance(_cdy_t505, core__TVar):
        v = _cdy_t505.name
        if check__is_flexible(v):
            _cdy_t506 = check__infer_all(args, ctx, rc.st)
            ts = _cdy_t506[0]
            _cdy_st1_465 = _cdy_t506[1]
            rr = check__fresh(_cdy_st1_465)
            _cdy_t507 = check__unify(ct, core__TFn(ts, rr.t), rr.st.subst)
            _ok = _cdy_t507[0]
            s = _cdy_t507[1]
            return check__Res(rr.t, rr.st._replace(subst=s))
        else:
            return check__Res(core__ANY, check__report(('expected a function, got ' + check__show(ct, rc.st.subst)), ctx, rc.st))
    else:
        if check__is_any(ct):
            return check__Res(core__ANY, check__args_st(args, ctx, rc.st))
        else:
            return check__Res(core__ANY, check__report(('expected a function, got ' + check__show(ct, rc.st.subst)), ctx, rc.st))

def check__args_st(args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t508 = check__infer_all(args, ctx, st)
    _ts = _cdy_t508[0]
    st1 = _cdy_t508[1]
    return st1

def check__spread_rest(params: tuple[core__CType, ...], count: int) -> tuple[core__CType, ...]:
    fixed = cdy_rt.primitives.slice_(params, 0, cdy_rt.primitives.int_sub(len(params), 1))
    item = cdy_rt.primitives.at(core__rest_item(cdy_rt.primitives.at(params, cdy_rt.primitives.int_sub(len(params), 1))), 0)
    return (fixed + cdy_rt.primitives.list_map((lambda _: item), cdy_rt.primitives.list_range(0, cdy_rt.primitives.int_sub(count, len(fixed)))))

def check__check_args(args: tuple[core__Expr, ...], params: tuple[core__CType, ...], name: str, ctx: check__Ctx, st: check__St) -> check__St:
    return check__check_fn_args(args, params, name, ctx, check__check_plain_args(args, params, name, ctx, st, 0), 0)

def check__check_plain_args(args: tuple[core__Expr, ...], params: tuple[core__CType, ...], name: str, ctx: check__Ctx, st: check__St, i: int) -> check__St:
    while True:
        if (i == len(args)):
            return st
        elif check__is_lambda(cdy_rt.primitives.at(args, i)):
            i = cdy_rt.primitives.int_add(i, 1)
            continue
        else:
            st, i = (check__check_expr(cdy_rt.primitives.at(args, i), cdy_rt.primitives.at(params, i), check__arg_what(i, name), ctx, st), cdy_rt.primitives.int_add(i, 1))
            continue

def check__check_fn_args(args: tuple[core__Expr, ...], params: tuple[core__CType, ...], name: str, ctx: check__Ctx, st: check__St, i: int) -> check__St:
    while True:
        if (i == len(args)):
            return st
        elif check__is_lambda(cdy_rt.primitives.at(args, i)):
            st, i = (check__check_lambda(cdy_rt.primitives.at(args, i), cdy_rt.primitives.at(params, i), check__arg_what(i, name), ctx, st), cdy_rt.primitives.int_add(i, 1))
            continue
        else:
            i = cdy_rt.primitives.int_add(i, 1)
            continue

def check__arg_what(i: int, name: str) -> str:
    return ('argument ' + str(cdy_rt.primitives.int_add(i, 1)) + ' of ' + name)

def check__is_lambda(e: core__Expr) -> bool:
    _cdy_t509: object = e
    if isinstance(_cdy_t509, core__Lambda):
        return True
    else:
        return False

def check__check_lambda(lam: core__Expr, expected: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t510: object = lam
    if isinstance(_cdy_t510, core__Lambda):
        params = _cdy_t510.params
        body = _cdy_t510.body
        _cdy_t511: object = check__prune(expected, st.subst)
        if isinstance(_cdy_t511, core__TFn):
            ptypes = _cdy_t511.params
            ret = _cdy_t511.ret
            if (len(ptypes) == len(params)):
                inner = check__body_types(ptypes)
                return check__check_expr(body, ret, (what + "'s result"), ctx._replace(env=check__bind_all(params, inner, ctx.env, 0)), check__typed_all(params, inner, check__typed(lam, expected, st)))
            else:
                _cdy_r_509 = check__infer(lam, ctx, st)
                return check__expect(expected, _cdy_r_509.t, what, ctx, _cdy_r_509.st)
        else:
            r = check__infer(lam, ctx, st)
            return check__expect(expected, r.t, what, ctx, r.st)
    else:
        return st

def check__global_key_of(e: core__Expr) -> str:
    _cdy_t512: object = e
    if isinstance(_cdy_t512, core__Global):
        m = _cdy_t512.module
        name = _cdy_t512.name
        return core__global_key(m, name)
    else:
        return ''

def check__callee_name(e: core__Expr) -> str:
    _cdy_t513: object = e
    if isinstance(_cdy_t513, core__Global):
        name = _cdy_t513.name
        return name
    elif isinstance(_cdy_t513, core__Prim):
        _cdy_name_516 = _cdy_t513.name
        return _cdy_name_516
    elif isinstance(_cdy_t513, core__Local):
        _cdy_name_517 = _cdy_t513.name
        return _cdy_name_517
    else:
        return 'the function'

def check__tup_items(t: core__CType) -> tuple[core__CType, ...]:
    _cdy_t514: object = t
    if isinstance(_cdy_t514, core__TCon):
        args = _cdy_t514.args
        return args
    else:
        return ()

def check__check_compared(ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t515(st: check__St, c: check__Compared) -> check__St:
        t = check__resolve_type(core__TVar(c.var), st.subst)
        if check__has_host(t, st.subst, ctx):
            return check__report((c.what + ": a host's value can't be compared, got " + check__show(t, st.subst)), ctx._replace(here=c.here), st)
        elif check__has_fn(t, st.subst, ctx, ()):
            return check__report((c.what + ": a function can't be compared, got " + check__show(t, st.subst)), ctx._replace(here=c.here), st)
        else:
            return st
    return cdy_rt.primitives.list_fold(_cdy_t515, start, check__log_items(start.compared))

def check__has_host(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType], ctx: check__Ctx) -> bool:
    _cdy_t516: object = check__prune(t, subst)
    if isinstance(_cdy_t516, core__TCon):
        m = _cdy_t516.module
        n = _cdy_t516.name
        args = _cdy_t516.args
        return ((core__is_host_type(m, n, ctx.builtins) and (not core__is_equatable_host(m, n, ctx.builtins))) or cdy_rt.primitives.list_any((lambda a: check__has_host(a, subst, ctx)), args))
    else:
        return False

def check__has_fn(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType], ctx: check__Ctx, seen: tuple[str, ...]) -> bool:
    _cdy_t517: object = check__prune(t, subst)
    if isinstance(_cdy_t517, core__TFn):
        return True
    elif isinstance(_cdy_t517, core__TCon):
        m = _cdy_t517.module
        n = _cdy_t517.name
        args = _cdy_t517.args
        key = core__global_key(m, n)
        return (cdy_rt.primitives.list_any((lambda a: check__has_fn(a, subst, ctx, seen)), args) or ((not cdy_rt.primitives.list_contains(key, seen)) and check__fields_have_fn(key, subst, ctx, (seen + (key,)))))
    else:
        return False

def check__fields_have_fn(name: str, subst: cdy_rt.kernel.Table[str, core__CType], ctx: check__Ctx, seen: tuple[str, ...]) -> bool:
    if cdy_rt.kernel.table_has(ctx.shapes, name):
        def _cdy_t519(f: tuple[str, core__CType]) -> bool:
            _cdy_t518 = f
            _name = _cdy_t518[0]
            t = _cdy_t518[1]
            return check__has_fn(t, subst, ctx, seen)
        return cdy_rt.primitives.list_any(_cdy_t519, cdy_rt.kernel.table_at(ctx.shapes, name).fields)
    elif cdy_rt.kernel.table_has(ctx.sums, name):
        def _cdy_t521(v: tuple[str, core__CType]) -> bool:
            _cdy_t520 = v
            variant = _cdy_t520[0]
            _t = _cdy_t520[1]
            return check__has_fn(check__key_tcon(variant, ()), subst, ctx, seen)
        return cdy_rt.primitives.list_any(_cdy_t521, cdy_rt.kernel.table_at(ctx.sums, name).fields)
    else:
        return False

def check__join_all(types: tuple[core__CType, ...], what: str, ctx: check__Ctx, start: check__Res) -> check__Res:
    return cdy_rt.primitives.list_fold((lambda r, ty: check__join_types(r.t, ty, what, ctx, r.st)), start, prelude__rest(types))

def check__field_of(t: core__CType, field: str, ctx: check__Ctx) -> tuple[bool, core__CType]:
    _cdy_t522: object = t
    if isinstance(_cdy_t522, core__TCon):
        m = _cdy_t522.module
        n = _cdy_t522.name
        args = _cdy_t522.args
        name = core__global_key(m, n)
        if cdy_rt.kernel.table_has(ctx.shapes, name):
            s = cdy_rt.kernel.table_at(ctx.shapes, name)
            return check__find_field(s.fields, field, check__zip_map(s.tvars, args, cdy_rt.kernel.TABLE_EMPTY))
        elif cdy_rt.kernel.table_has(ctx.sums, name):
            return check__sum_field(cdy_rt.kernel.table_at(ctx.sums, name), args, field, ctx)
        else:
            return (False, core__ANY)
    else:
        return (False, core__ANY)

def check__sum_field(sum_: check__Shape, args: tuple[core__CType, ...], field: str, ctx: check__Ctx) -> tuple[bool, core__CType]:
    def _cdy_t524(v: tuple[str, core__CType]) -> tuple[bool, core__CType]:
        _cdy_t523 = v
        variant = _cdy_t523[0]
        _t = _cdy_t523[1]
        return check__field_of(check__key_tcon(variant, args), field, ctx)
    found = cdy_rt.primitives.list_map(_cdy_t524, sum_.fields)
    if (len(found) == 0):
        return (False, core__ANY)
    else:
        _cdy_t525 = cdy_rt.primitives.at(found, 0)
        _ok = _cdy_t525[0]
        first = _cdy_t525[1]
        def _cdy_t527(f: tuple[bool, core__CType]) -> bool:
            _cdy_t526 = f
            ok = _cdy_t526[0]
            t = _cdy_t526[1]
            return (ok and (t == first))
        if cdy_rt.primitives.list_all(_cdy_t527, found):
            return cdy_rt.primitives.at(found, 0)
        else:
            return (False, core__ANY)

def check__in_every_variant(name: str, field: str, ctx: check__Ctx) -> bool:
    _cdy_t531 = cdy_rt.kernel.table_has(ctx.sums, name)
    if _cdy_t531:
        def _cdy_t530(v: tuple[str, core__CType]) -> bool:
            _cdy_t528 = v
            variant = _cdy_t528[0]
            _t = _cdy_t528[1]
            _cdy_t529 = check__field_of(check__key_tcon(variant, ()), field, ctx)
            ok = _cdy_t529[0]
            _ft = _cdy_t529[1]
            return ok
        _cdy_t531 = cdy_rt.primitives.list_all(_cdy_t530, cdy_rt.kernel.table_at(ctx.sums, name).fields)
    return _cdy_t531

def check__find_field(fields: tuple[tuple[str, core__CType], ...], field: str, vars_: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, core__CType]:
    while True:
        if (len(fields) == 0):
            return (False, core__ANY)
        else:
            _cdy_t532 = cdy_rt.primitives.at(fields, 0)
            name = _cdy_t532[0]
            t = _cdy_t532[1]
            if (name == field):
                return (True, check__put_vars(t, vars_))
            else:
                fields = prelude__rest(fields)
                continue

def check__zip_map(names: tuple[str, ...], types: tuple[core__CType, ...], acc: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    while True:
        if ((len(names) == 0) or (len(types) == 0)):
            return acc
        else:
            names, types, acc = (prelude__rest(names), prelude__rest(types), cdy_rt.kernel.table_set(acc, cdy_rt.primitives.at(names, 0), cdy_rt.primitives.at(types, 0)))
            continue

def check__put_vars(t: core__CType, vars_: cdy_rt.kernel.Table[str, core__CType]) -> core__CType:
    _cdy_t533: object = t
    if isinstance(_cdy_t533, core__TVar):
        name = _cdy_t533.name
        if cdy_rt.kernel.table_has(vars_, name):
            return cdy_rt.kernel.table_at(vars_, name)
        else:
            return t
    elif isinstance(_cdy_t533, core__TCon):
        m = _cdy_t533.module
        _cdy_name_598 = _cdy_t533.name
        args = _cdy_t533.args
        return core__TCon(m, _cdy_name_598, cdy_rt.primitives.list_map((lambda a: check__put_vars(a, vars_)), args))
    else:
        assert isinstance(_cdy_t533, core__TFn)
        params = _cdy_t533.params
        ret = _cdy_t533.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__put_vars(p, vars_)), params), check__put_vars(ret, vars_))

def check__infer_field(obj: core__Expr, field: str, ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__infer(obj, ctx, st)
    ot = check__prune(r.t, r.st.subst)
    return check__field_type(ot, obj, field, 'get', ctx, r.st)

def check__field_type(ot0: core__CType, obj: core__Expr, field: str, what: str, ctx: check__Ctx, st: check__St) -> check__Res:
    ot = check__narrow(ot0, obj, ctx)
    _cdy_t534: object = ot
    if isinstance(_cdy_t534, core__TVar):
        v = _cdy_t534.name
        if check__is_flexible(v):
            r = check__fresh(st)
            p = check__Pending(obj, field, what, ot, r.t, ctx.here)
            return check__Res(r.t, r.st._replace(pending=check__log_add(r.st.pending, (p,))))
        else:
            return check__Res(core__ANY, check__report((what + ': ' + v + ' has no fields'), ctx, st))
    else:
        _cdy_t535 = check__field_of(ot, field, ctx)
        found = _cdy_t535[0]
        ft = _cdy_t535[1]
        if check__is_any(ot):
            return check__Res(core__ANY, st)
        elif found:
            return check__Res(ft, st)
        else:
            return check__Res(core__ANY, check__report(((what + ': field ' + field + ' of ' + check__show(ot, st.subst) + ' has different types in its variants') if check__in_every_variant(check__tcon_name(ot), field, ctx) else ((what + ': ' + check__show(ot, st.subst) + ' has no field ' + field) if (cdy_rt.kernel.table_has(ctx.shapes, check__tcon_name(ot)) or cdy_rt.kernel.table_has(ctx.sums, check__tcon_name(ot))) else (what + ': ' + check__show(ot, st.subst) + ' has no fields'))), ctx, st))

def check__narrow(ot: core__CType, obj: core__Expr, ctx: check__Ctx) -> core__CType:
    _cdy_t537: object = obj
    if isinstance(_cdy_t537, core__Local):
        _cdy_t536 = check__local_key(obj)
    else:
        _cdy_t536 = ''
    key = _cdy_t536
    if cdy_rt.kernel.table_has(ctx.narrowed, key):
        variant = cdy_rt.kernel.table_at(ctx.narrowed, key)
        _cdy_t538: object = ot
        if isinstance(_cdy_t538, core__TCon):
            m = _cdy_t538.module
            name = _cdy_t538.name
            args = _cdy_t538.args
            if (core__global_key(m, name) == cdy_rt.kernel.table_at(ctx.shapes, variant).sum_):
                return check__key_tcon(variant, args)
            else:
                return ot
        else:
            return ot
    else:
        return ot

def check__solve_pending(ctx: check__Ctx, st: check__St) -> check__St:
    while True:
        ps = check__log_items(st.pending)
        _cdy_t539 = check__solve_each(ps, ctx, st._replace(pending=cdy_rt.kernel.TABLE_EMPTY), ())
        st1 = _cdy_t539[0]
        left = _cdy_t539[1]
        if (len(left) == 0):
            return st1
        elif (len(left) < len(ps)):
            st = st1._replace(pending=check__log_add(st1.pending, left))
            continue
        else:
            return check__report_pending(left, ctx, st1)

def check__solve_each(ps: tuple[check__Pending, ...], ctx: check__Ctx, start: check__St, left: tuple[check__Pending, ...]) -> tuple[check__St, tuple[check__Pending, ...]]:
    def _cdy_t541(acc: tuple[check__St, tuple[check__Pending, ...]], p: check__Pending) -> tuple[check__St, tuple[check__Pending, ...]]:
        _cdy_t540 = acc
        st = _cdy_t540[0]
        _cdy_left_642 = _cdy_t540[1]
        on = check__prune(p.on, st.subst)
        if cdy_rt.kernel.table_has(st.subst, ('any' + check__tvar_name(on))):
            return (st._replace(subst=check__mark_any(p.t, st.subst)), _cdy_left_642)
        elif check__is_var(on):
            return (st, (_cdy_left_642 + (p,)))
        else:
            c = ctx._replace(here=p.here)
            r = check__field_type(on, p.obj, p.field, p.what, c, st)
            what = (p.what + ': field ' + p.field + ' of ' + check__show(on, r.st.subst))
            return (check__expect_is(p.t, r.t, what, c, r.st), _cdy_left_642)
    return cdy_rt.primitives.list_fold(_cdy_t541, (start, left), ps)

def check__report_pending(ps: tuple[check__Pending, ...], ctx: check__Ctx, start: check__St) -> check__St:
    return cdy_rt.primitives.list_fold((lambda st, p: check__report((p.what + ': the type of ' + check__callee_name(p.obj) + " isn't known here (" + p.field + ')'), ctx._replace(here=p.here), st)), start, ps)

def check__tcon_name(t: core__CType) -> str:
    _cdy_t542: object = t
    if isinstance(_cdy_t542, core__TCon):
        m = _cdy_t542.module
        name = _cdy_t542.name
        return core__global_key(m, name)
    else:
        return ''

def check__infer_assoc(obj: core__Expr, fields: tuple[tuple[str, core__Expr], ...], ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__infer(obj, ctx, st)
    ot = check__prune(r.t, r.st.subst)
    return check__Res(r.t, check__assoc_values(ot, obj, fields, ctx, r.st))

def check__assoc_values(ot: core__CType, obj: core__Expr, fields: tuple[tuple[str, core__Expr], ...], ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t544(st: check__St, f: tuple[str, core__Expr]) -> check__St:
        _cdy_t543 = f
        field = _cdy_t543[0]
        val = _cdy_t543[1]
        ft = check__field_type(ot, obj, field, 'assoc', ctx, st)
        return check__check_expr(val, ft.t, ('assoc: field ' + field + ' of ' + check__show(ot, st.subst)), ctx, ft.st)
    return cdy_rt.primitives.list_fold(_cdy_t544, start, fields)

def check__infer_match(subject: core__Expr, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rs = check__infer(subject, ctx, st)
    _cdy_t545 = check__infer_clauses(subject, rs.t, clauses, ctx, rs.st)
    ctypes = _cdy_t545[0]
    st1 = _cdy_t545[1]
    if (len(default) == 0):
        return check__join_all(ctypes, 'match: the clauses', ctx, check__Res(cdy_rt.primitives.at(ctypes, 0), st1))
    else:
        rd = check__infer(cdy_rt.primitives.at(default, 0), ctx, st1)
        return check__join_all((ctypes + (rd.t,)), 'match: the clauses', ctx, check__Res(cdy_rt.primitives.at(ctypes, 0), rd.st))

def check__infer_clauses(subject: core__Expr, want: core__CType, clauses: tuple[core__Clause, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__CType, ...], check__St]:
    def _cdy_t549(s: check__St, c: core__Clause) -> tuple[check__St, core__CType]:
        _cdy_t546 = check__infer_pat(c.pat, want, 'match: the subject', ctx, s)
        env = _cdy_t546[0]
        s1 = _cdy_t546[1]
        bound = ctx._replace(env=env)
        _cdy_t548: object = subject
        if isinstance(_cdy_t548, core__Local):
            _cdy_t547 = (bound if (core__clause_variant(c) == '') else bound._replace(narrowed=cdy_rt.kernel.table_set(ctx.narrowed, check__local_key(subject), check__clause_key(c))))
        else:
            _cdy_t547 = bound
        inner = _cdy_t547
        r = check__infer(c.body, inner, s1)
        return (r.st, r.t)
    _cdy_t550 = cdy_rt.primitives.list_map_acc(_cdy_t549, st, clauses)
    st1 = _cdy_t550[0]
    ts = _cdy_t550[1]
    return (ts, st1)

def check__infer_pat(p: core__Pat, want: core__CType, what: str, ctx: check__Ctx, st: check__St) -> tuple[cdy_rt.kernel.Table[str, core__CType], check__St]:
    _cdy_t551: object = p
    if isinstance(_cdy_t551, core__PBind):
        loc = _cdy_t551.local
        return (cdy_rt.kernel.table_set(ctx.env, check__local_key(loc), want), check__typed(loc, want, st))
    elif isinstance(_cdy_t551, core__PLit):
        lit = _cdy_t551.lit
        r = check__infer(lit, ctx, st)
        return (ctx.env, check__expect_is(want, r.t, 'match: a literal pattern', ctx, r.st))
    elif isinstance(_cdy_t551, core__PTup):
        items = _cdy_t551.items
        tt = check__prune(want, st.subst)
        is_tuple = (check__tcon_name(tt) == core__global_key(core__SYSTEM, 'Tup'))
        types = (check__tup_items(tt) if is_tuple else ())
        s1 = (st if (check__is_any(tt) or check__is_var(tt)) else (check__report(('a Tup pattern takes a tuple, not a ' + check__show(tt, st.subst)), ctx, st) if (not is_tuple) else (check__report(('a ' + check__show(tt, st.subst) + ' has ' + str(len(types)) + ' items, not ' + str(len(items))), ctx, st) if (len(items) != len(types)) else st)))
        def _cdy_t552(i: int) -> core__CType:
            if (i < len(types)):
                return cdy_rt.primitives.at(types, i)
            else:
                return core__ANY
        return check__infer_pats(items, cdy_rt.primitives.list_map(_cdy_t552, cdy_rt.primitives.list_range(0, len(items))), ctx, s1)
    elif isinstance(_cdy_t551, core__PCon):
        m = _cdy_t551.module
        v = _cdy_t551.name
        fields = _cdy_t551.fields
        args = _cdy_t551.args
        key = core__global_key(m, v)
        shape = (cdy_rt.kernel.table_at(ctx.shapes, key) if cdy_rt.kernel.table_has(ctx.shapes, key) else check__Shape((), (), ''))
        owner = (key if (shape.sum_ == '') else shape.sum_)
        tvars = (shape.tvars if (shape.sum_ == '') else (cdy_rt.kernel.table_at(ctx.sums, owner).tvars if cdy_rt.kernel.table_has(ctx.sums, owner) else ()))
        _cdy_t553 = check__fresh_types(len(tvars), st, ())
        ftypes = _cdy_t553[0]
        s0 = _cdy_t553[1]
        vars_ = check__zip_map(tvars, ftypes, cdy_rt.kernel.TABLE_EMPTY)
        _cdy_s1_719 = check__expect_is(check__key_tcon(owner, ftypes), want, what, ctx, s0)
        def _cdy_t555(f: str) -> core__CType:
            _cdy_t554 = check__find_field(shape.fields, f, vars_)
            found = _cdy_t554[0]
            ft = _cdy_t554[1]
            if found:
                return ft
            else:
                return core__ANY
        _cdy_types_723 = cdy_rt.primitives.list_map(_cdy_t555, fields)
        return check__infer_pats(args, _cdy_types_723, ctx, _cdy_s1_719)
    else:
        return (ctx.env, st)

def check__infer_pats(ps: tuple[core__Pat, ...], types: tuple[core__CType, ...], ctx: check__Ctx, st: check__St) -> tuple[cdy_rt.kernel.Table[str, core__CType], check__St]:
    def _cdy_t558(acc: tuple[cdy_rt.kernel.Table[str, core__CType], check__St], pt: tuple[core__Pat, core__CType]) -> tuple[cdy_rt.kernel.Table[str, core__CType], check__St]:
        _cdy_t556 = acc
        env = _cdy_t556[0]
        s = _cdy_t556[1]
        _cdy_t557 = pt
        p = _cdy_t557[0]
        ty = _cdy_t557[1]
        return check__infer_pat(p, ty, 'match: a field', ctx._replace(env=env), s)
    return cdy_rt.primitives.list_fold(_cdy_t558, (ctx.env, st), cdy_rt.primitives.list_zip(ps, types))

def check__clause_key(c: core__Clause) -> str:
    return core__global_key(core__clause_module(c), core__clause_variant(c))

def check__typed(e: core__Expr, t: core__CType, st: check__St) -> check__St:
    key = check__tvar_name(e.t)
    if cdy_rt.primitives.starts_with(key, '?e'):
        return st._replace(types=cdy_rt.kernel.table_set(st.types, key, t))
    else:
        return st

def check__typed_all(es: tuple[core__Expr, ...], ts: tuple[core__CType, ...], st: check__St) -> check__St:
    while True:
        if ((len(es) == 0) or (len(ts) == 0)):
            return st
        else:
            es, ts, st = (prelude__rest(es), prelude__rest(ts), check__typed(cdy_rt.primitives.at(es, 0), cdy_rt.primitives.at(ts, 0), st))
            continue

def check__typed_callee(callee: core__Expr, args: tuple[core__Expr, ...], r: check__Res) -> check__Res:
    return check__Res(r.t, check__typed(callee, core__TFn(cdy_rt.primitives.list_map((lambda a: check__recorded(a, r.st)), args), r.t), r.st))

def check__recorded(e: core__Expr, st: check__St) -> core__CType:
    key = check__tvar_name(e.t)
    if cdy_rt.kernel.table_has(st.types, key):
        return cdy_rt.kernel.table_at(st.types, key)
    else:
        return core__ANY

def check__node_type(t: core__CType, st: check__St) -> core__CType:
    key = check__tvar_name(t)
    if cdy_rt.kernel.table_has(st.types, key):
        return check__final_type(cdy_rt.kernel.table_at(st.types, key), st.subst)
    else:
        return t

def check__final_type(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> core__CType:
    _cdy_t559: object = check__prune(t, subst)
    if isinstance(_cdy_t559, core__TCon):
        m = _cdy_t559.module
        name = _cdy_t559.name
        args = _cdy_t559.args
        return core__TCon(m, name, cdy_rt.primitives.list_map((lambda a: check__final_type(a, subst)), args))
    elif isinstance(_cdy_t559, core__TFn):
        params = _cdy_t559.params
        ret = _cdy_t559.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__final_type(p, subst)), params), check__final_type(ret, subst))
    else:
        assert isinstance(_cdy_t559, core__TVar)
        _cdy_name_761 = _cdy_t559.name
        if cdy_rt.kernel.table_has(subst, ('any' + _cdy_name_761)):
            return core__ANY
        else:
            return core__TVar(_cdy_name_761)

def check__retype_top(top: core__Top, f: _cdy_Callable[[core__CType, int], core__CType]) -> core__Top:
    _cdy_t560: object = top
    if isinstance(_cdy_t560, core__TExpr):
        e = _cdy_t560.expr
        _cdy_t561 = check__retype(e, f, 0)
        e1 = _cdy_t561[0]
        _cdy__n_766 = _cdy_t561[1]
        return core__TExpr(e1)
    elif isinstance(_cdy_t560, core__TInstance):
        m = _cdy_t560.module
        iface = _cdy_t560.iface
        t = _cdy_t560.t
        defs = _cdy_t560.defs
        pos = _cdy_t560.pos
        def _cdy_t563(k: int, _cdy_d_773: core__Top) -> tuple[int, core__Top]:
            _cdy_t562 = check__retype_def(_cdy_d_773, f, k)
            d1 = _cdy_t562[0]
            k1 = _cdy_t562[1]
            return (k1, d1)
        _cdy_t564 = cdy_rt.primitives.list_map_acc(_cdy_t563, 0, defs)
        _cdy__n_776 = _cdy_t564[0]
        ds = _cdy_t564[1]
        return core__TInstance(m, iface, t, ds, pos)
    else:
        _cdy_t565 = check__retype_def(top, f, 0)
        d = _cdy_t565[0]
        _n = _cdy_t565[1]
        return d

def check__retype_def(top: core__Top, f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[core__Top, int]:
    _cdy_t566: object = top
    if isinstance(_cdy_t566, core__TDef):
        m = _cdy_t566.module
        name = _cdy_t566.name
        init = _cdy_t566.init
        t = _cdy_t566.t
        pos = _cdy_t566.pos
        _cdy_t567 = check__retype(init, f, n)
        e = _cdy_t567[0]
        n1 = _cdy_t567[1]
        return (core__TDef(m, name, e, t, pos), n1)
    elif isinstance(_cdy_t566, core__TDefn):
        _cdy_m_790 = _cdy_t566.module
        _cdy_name_791 = _cdy_t566.name
        params = _cdy_t566.params
        body = _cdy_t566.body
        _cdy_t_794 = _cdy_t566.t
        _cdy_pos_795 = _cdy_t566.pos
        _cdy_t568 = check__retype_all(params, f, n)
        ps = _cdy_t568[0]
        _cdy_n1_797 = _cdy_t568[1]
        _cdy_t569 = check__retype(body, f, _cdy_n1_797)
        b = _cdy_t569[0]
        n2 = _cdy_t569[1]
        return (core__TDefn(_cdy_m_790, _cdy_name_791, ps, b, _cdy_t_794, _cdy_pos_795), n2)
    else:
        return (top, n)

def check__retype(e: core__Expr, f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[core__Expr, int]:
    k = cdy_rt.primitives.int_add(n, 1)
    _cdy_t570: object = e
    if isinstance(_cdy_t570, core__Lit):
        form = _cdy_t570.form
        t = _cdy_t570.t
        return (core__Lit(form, f(t, n)), k)
    elif isinstance(_cdy_t570, core__Local):
        name = _cdy_t570.name
        id_ = _cdy_t570.id_
        pos = _cdy_t570.pos
        _cdy_t_809 = _cdy_t570.t
        return (core__Local(name, id_, pos, f(_cdy_t_809, n)), k)
    elif isinstance(_cdy_t570, core__Global):
        m = _cdy_t570.module
        _cdy_name_811 = _cdy_t570.name
        _cdy_pos_812 = _cdy_t570.pos
        _cdy_t_813 = _cdy_t570.t
        return (core__Global(m, _cdy_name_811, _cdy_pos_812, f(_cdy_t_813, n)), k)
    elif isinstance(_cdy_t570, core__Prim):
        _cdy_name_814 = _cdy_t570.name
        _cdy_pos_815 = _cdy_t570.pos
        _cdy_t_816 = _cdy_t570.t
        return (core__Prim(_cdy_name_814, _cdy_pos_815, f(_cdy_t_816, n)), k)
    elif isinstance(_cdy_t570, core__Temp):
        _cdy_id__817 = _cdy_t570.id_
        _cdy_t_818 = _cdy_t570.t
        return (core__Temp(_cdy_id__817, f(_cdy_t_818, n)), k)
    elif isinstance(_cdy_t570, core__Call):
        callee = _cdy_t570.callee
        args = _cdy_t570.args
        _cdy_pos_821 = _cdy_t570.pos
        _cdy_t_822 = _cdy_t570.t
        _cdy_t571 = check__retype(callee, f, k)
        c = _cdy_t571[0]
        n1 = _cdy_t571[1]
        _cdy_t572 = check__retype_all(args, f, n1)
        xs = _cdy_t572[0]
        n2 = _cdy_t572[1]
        return (core__Call(c, xs, _cdy_pos_821, f(_cdy_t_822, n)), n2)
    elif isinstance(_cdy_t570, core__If):
        test = _cdy_t570.test
        then = _cdy_t570.then
        other = _cdy_t570.other
        _cdy_pos_830 = _cdy_t570.pos
        _cdy_t_831 = _cdy_t570.t
        _cdy_t573 = check__retype(test, f, k)
        a = _cdy_t573[0]
        _cdy_n1_833 = _cdy_t573[1]
        _cdy_t574 = check__retype(then, f, _cdy_n1_833)
        b = _cdy_t574[0]
        _cdy_n2_835 = _cdy_t574[1]
        _cdy_t575 = check__retype(other, f, _cdy_n2_835)
        _cdy_c_836 = _cdy_t575[0]
        n3 = _cdy_t575[1]
        return (core__If(a, b, _cdy_c_836, _cdy_pos_830, f(_cdy_t_831, n)), n3)
    elif isinstance(_cdy_t570, core__Do):
        body = _cdy_t570.body
        _cdy_pos_839 = _cdy_t570.pos
        _cdy_t_840 = _cdy_t570.t
        _cdy_t576 = check__retype_all(body, f, k)
        _cdy_xs_841 = _cdy_t576[0]
        _cdy_n1_842 = _cdy_t576[1]
        return (core__Do(_cdy_xs_841, _cdy_pos_839, f(_cdy_t_840, n)), _cdy_n1_842)
    elif isinstance(_cdy_t570, core__Lambda):
        params = _cdy_t570.params
        _cdy_body_844 = _cdy_t570.body
        _cdy_pos_845 = _cdy_t570.pos
        _cdy_t_846 = _cdy_t570.t
        _cdy_t577 = check__retype_all(params, f, k)
        ps = _cdy_t577[0]
        _cdy_n1_848 = _cdy_t577[1]
        _cdy_t578 = check__retype(_cdy_body_844, f, _cdy_n1_848)
        _cdy_b_849 = _cdy_t578[0]
        _cdy_n2_850 = _cdy_t578[1]
        return (core__Lambda(ps, _cdy_b_849, _cdy_pos_845, f(_cdy_t_846, n)), _cdy_n2_850)
    elif isinstance(_cdy_t570, core__Tuple):
        items = _cdy_t570.items
        _cdy_pos_852 = _cdy_t570.pos
        _cdy_t_853 = _cdy_t570.t
        _cdy_t579 = check__retype_all(items, f, k)
        _cdy_xs_854 = _cdy_t579[0]
        _cdy_n1_855 = _cdy_t579[1]
        return (core__Tuple(_cdy_xs_854, _cdy_pos_852, f(_cdy_t_853, n)), _cdy_n1_855)
    elif isinstance(_cdy_t570, core__ListOf):
        _cdy_items_856 = _cdy_t570.items
        _cdy_pos_857 = _cdy_t570.pos
        _cdy_t_858 = _cdy_t570.t
        _cdy_t580 = check__retype_all(_cdy_items_856, f, k)
        _cdy_xs_859 = _cdy_t580[0]
        _cdy_n1_860 = _cdy_t580[1]
        return (core__ListOf(_cdy_xs_859, _cdy_pos_857, f(_cdy_t_858, n)), _cdy_n1_860)
    elif isinstance(_cdy_t570, core__Field):
        obj = _cdy_t570.obj
        field = _cdy_t570.field
        _cdy_pos_863 = _cdy_t570.pos
        _cdy_t_864 = _cdy_t570.t
        _cdy_t581 = check__retype(obj, f, k)
        o = _cdy_t581[0]
        _cdy_n1_866 = _cdy_t581[1]
        return (core__Field(o, field, _cdy_pos_863, f(_cdy_t_864, n)), _cdy_n1_866)
    elif isinstance(_cdy_t570, core__Assoc):
        _cdy_obj_867 = _cdy_t570.obj
        fields = _cdy_t570.fields
        _cdy_pos_869 = _cdy_t570.pos
        _cdy_t_870 = _cdy_t570.t
        _cdy_t582 = check__retype(_cdy_obj_867, f, k)
        _cdy_o_871 = _cdy_t582[0]
        _cdy_n1_872 = _cdy_t582[1]
        _cdy_t583 = check__retype_pairs(fields, f, _cdy_n1_872)
        fs = _cdy_t583[0]
        _cdy_n2_874 = _cdy_t583[1]
        return (core__Assoc(_cdy_o_871, fs, _cdy_pos_869, f(_cdy_t_870, n)), _cdy_n2_874)
    elif isinstance(_cdy_t570, core__MatchE):
        subject = _cdy_t570.subject
        clauses = _cdy_t570.clauses
        default = _cdy_t570.default
        _cdy_pos_878 = _cdy_t570.pos
        _cdy_t_879 = _cdy_t570.t
        _cdy_t584 = check__retype(subject, f, k)
        s = _cdy_t584[0]
        _cdy_n1_881 = _cdy_t584[1]
        _cdy_t585 = check__retype_clauses(clauses, f, _cdy_n1_881)
        cs = _cdy_t585[0]
        _cdy_n2_883 = _cdy_t585[1]
        _cdy_t586 = check__retype_all(default, f, _cdy_n2_883)
        d = _cdy_t586[0]
        _cdy_n3_885 = _cdy_t586[1]
        return (core__MatchE(s, cs, d, _cdy_pos_878, f(_cdy_t_879, n)), _cdy_n3_885)
    else:
        assert isinstance(_cdy_t570, core__The)
        ty = _cdy_t570.type_
        x = _cdy_t570.expr
        _cdy_pos_888 = _cdy_t570.pos
        _cdy_t_889 = _cdy_t570.t
        _cdy_t587 = check__retype(x, f, k)
        x1 = _cdy_t587[0]
        _cdy_n1_891 = _cdy_t587[1]
        return (core__The(ty, x1, _cdy_pos_888, f(_cdy_t_889, n)), _cdy_n1_891)

def check__retype_all(es: tuple[core__Expr, ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[core__Expr, ...], int]:
    def _cdy_t589(k: int, e: core__Expr) -> tuple[int, core__Expr]:
        _cdy_t588 = check__retype(e, f, k)
        e1 = _cdy_t588[0]
        k1 = _cdy_t588[1]
        return (k1, e1)
    _cdy_t590 = cdy_rt.primitives.list_map_acc(_cdy_t589, n, es)
    n1 = _cdy_t590[0]
    out = _cdy_t590[1]
    return (out, n1)

def check__retype_pairs(pairs: tuple[tuple[str, core__Expr], ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[tuple[str, core__Expr], ...], int]:
    def _cdy_t593(k: int, pair: tuple[str, core__Expr]) -> tuple[int, tuple[str, core__Expr]]:
        _cdy_t591 = pair
        name = _cdy_t591[0]
        e = _cdy_t591[1]
        _cdy_t592 = check__retype(e, f, k)
        e1 = _cdy_t592[0]
        k1 = _cdy_t592[1]
        return (k1, (name, e1))
    _cdy_t594 = cdy_rt.primitives.list_map_acc(_cdy_t593, n, pairs)
    n1 = _cdy_t594[0]
    out = _cdy_t594[1]
    return (out, n1)

def check__retype_clauses(clauses: tuple[core__Clause, ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[core__Clause, ...], int]:
    def _cdy_t597(k: int, c: core__Clause) -> tuple[int, core__Clause]:
        _cdy_t595 = check__retype_pat(c.pat, f, k)
        p = _cdy_t595[0]
        k1 = _cdy_t595[1]
        _cdy_t596 = check__retype(c.body, f, k1)
        b = _cdy_t596[0]
        k2 = _cdy_t596[1]
        return (k2, core__Clause(p, b))
    _cdy_t598 = cdy_rt.primitives.list_map_acc(_cdy_t597, n, clauses)
    n1 = _cdy_t598[0]
    out = _cdy_t598[1]
    return (out, n1)

def check__retype_pat(p: core__Pat, f: _cdy_Callable[[core__CType, int], core__CType], k: int) -> tuple[core__Pat, int]:
    _cdy_t599: object = p
    if isinstance(_cdy_t599, core__PBind):
        loc = _cdy_t599.local
        _cdy_t600 = check__retype(loc, f, k)
        l = _cdy_t600[0]
        k1 = _cdy_t600[1]
        return (core__PBind(l), k1)
    elif isinstance(_cdy_t599, core__PTup):
        items = _cdy_t599.items
        _cdy_t601 = check__retype_pats(items, f, k)
        xs = _cdy_t601[0]
        _cdy_k1_931 = _cdy_t601[1]
        return (core__PTup(xs), _cdy_k1_931)
    elif isinstance(_cdy_t599, core__PLit):
        lit = _cdy_t599.lit
        _cdy_t602 = check__retype(lit, f, k)
        _cdy_l_933 = _cdy_t602[0]
        _cdy_k1_934 = _cdy_t602[1]
        return (core__PLit(_cdy_l_933), _cdy_k1_934)
    elif isinstance(_cdy_t599, core__PCon):
        m = _cdy_t599.module
        v = _cdy_t599.name
        record = _cdy_t599.record
        fields = _cdy_t599.fields
        args = _cdy_t599.args
        _cdy_t603 = check__retype_pats(args, f, k)
        _cdy_xs_940 = _cdy_t603[0]
        _cdy_k1_941 = _cdy_t603[1]
        return (core__PCon(m, v, record, fields, _cdy_xs_940), _cdy_k1_941)
    else:
        return (p, k)

def check__retype_pats(ps: tuple[core__Pat, ...], f: _cdy_Callable[[core__CType, int], core__CType], k: int) -> tuple[tuple[core__Pat, ...], int]:
    def _cdy_t605(n: int, p: core__Pat) -> tuple[int, core__Pat]:
        _cdy_t604 = check__retype_pat(p, f, n)
        p1 = _cdy_t604[0]
        n1 = _cdy_t604[1]
        return (n1, p1)
    _cdy_t606 = cdy_rt.primitives.list_map_acc(_cdy_t605, k, ps)
    k1 = _cdy_t606[0]
    out = _cdy_t606[1]
    return (out, k1)

def check__is_flexible(name: str) -> bool:
    return cdy_rt.primitives.starts_with(name, '?')

def check__prune(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> core__CType:
    while True:
        _cdy_t607: object = t
        if isinstance(_cdy_t607, core__TVar):
            name = _cdy_t607.name
            if cdy_rt.kernel.table_has(subst, name):
                t = cdy_rt.kernel.table_at(subst, name)
                continue
            else:
                return t
        else:
            return t

def check__resolve_type(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> core__CType:
    _cdy_t608: object = check__prune(t, subst)
    if isinstance(_cdy_t608, core__TCon):
        m = _cdy_t608.module
        name = _cdy_t608.name
        args = _cdy_t608.args
        return core__TCon(m, name, cdy_rt.primitives.list_map((lambda a: check__resolve_type(a, subst)), args))
    elif isinstance(_cdy_t608, core__TFn):
        params = _cdy_t608.params
        ret = _cdy_t608.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__resolve_type(p, subst)), params), check__resolve_type(ret, subst))
    else:
        return check__prune(t, subst)

def check__occurs(v: str, t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> bool:
    _cdy_t609: object = check__prune(t, subst)
    if isinstance(_cdy_t609, core__TVar):
        name = _cdy_t609.name
        return (name == v)
    elif isinstance(_cdy_t609, core__TCon):
        args = _cdy_t609.args
        return cdy_rt.primitives.list_any((lambda a: check__occurs(v, a, subst)), args)
    else:
        assert isinstance(_cdy_t609, core__TFn)
        params = _cdy_t609.params
        ret = _cdy_t609.ret
        return (cdy_rt.primitives.list_any((lambda p: check__occurs(v, p, subst)), params) or check__occurs(v, ret, subst))

def check__unify(a: core__CType, b: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    while True:
        pa = check__prune(a, subst)
        pb = check__prune(b, subst)
        if check__is_any(pa):
            return (True, check__mark_any(pb, subst))
        elif check__is_any(pb):
            return (True, check__mark_any(pa, subst))
        elif check__is_var(pa):
            return check__bind_var(check__tvar_name(pa), pb, subst)
        elif check__is_var(pb):
            return check__bind_var(check__tvar_name(pb), pa, subst)
        else:
            _cdy_t610: object = pa
            if isinstance(_cdy_t610, core__TVar):
                name = _cdy_t610.name
                _cdy_t612: object = pb
                if isinstance(_cdy_t612, core__TVar):
                    other = _cdy_t612.name
                    _cdy_t611 = (name == other)
                else:
                    _cdy_t611 = False
                return (_cdy_t611, subst)
            elif isinstance(_cdy_t610, core__TCon):
                m = _cdy_t610.module
                _cdy_name_981 = _cdy_t610.name
                args = _cdy_t610.args
                _cdy_t613: object = pb
                if isinstance(_cdy_t613, core__TCon):
                    bm = _cdy_t613.module
                    _cdy_other_984 = _cdy_t613.name
                    bargs = _cdy_t613.args
                    if ((m == bm) and (_cdy_name_981 == _cdy_other_984) and (len(args) == len(bargs))):
                        return check__unify_all(args, bargs, subst)
                    else:
                        return (False, subst)
                else:
                    return (False, subst)
            else:
                assert isinstance(_cdy_t610, core__TFn)
                params = _cdy_t610.params
                ret = _cdy_t610.ret
                _cdy_t614: object = pb
                if isinstance(_cdy_t614, core__TFn):
                    bparams = _cdy_t614.params
                    bret = _cdy_t614.ret
                    if (len(params) == len(bparams)):
                        _cdy_t615 = check__unify_all(params, bparams, subst)
                        ok = _cdy_t615[0]
                        s = _cdy_t615[1]
                        if ok:
                            a, b, subst = (ret, bret, s)
                            continue
                        else:
                            return (False, s)
                    else:
                        return (False, subst)
                else:
                    return (False, subst)

def check__mark_any(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    _cdy_t616: object = check__prune(t, subst)
    if isinstance(_cdy_t616, core__TVar):
        name = _cdy_t616.name
        if check__is_flexible(name):
            return cdy_rt.kernel.table_set(subst, ('any' + name), core__ANY)
        else:
            return subst
    elif isinstance(_cdy_t616, core__TCon):
        args = _cdy_t616.args
        return cdy_rt.primitives.list_fold((lambda s, a: check__mark_any(a, s)), subst, args)
    else:
        assert isinstance(_cdy_t616, core__TFn)
        params = _cdy_t616.params
        ret = _cdy_t616.ret
        return check__mark_any(ret, cdy_rt.primitives.list_fold((lambda s, p: check__mark_any(p, s)), subst, params))

def check__unify_all(xs: tuple[core__CType, ...], ys: tuple[core__CType, ...], subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    while True:
        if (len(xs) == 0):
            return (True, subst)
        else:
            _cdy_t617 = check__unify(cdy_rt.primitives.at(xs, 0), cdy_rt.primitives.at(ys, 0), subst)
            ok = _cdy_t617[0]
            s = _cdy_t617[1]
            if ok:
                xs, ys, subst = (prelude__rest(xs), prelude__rest(ys), s)
                continue
            else:
                return (False, s)

def check__bind_var(v: str, t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    _cdy_t619: object = t
    if isinstance(_cdy_t619, core__TVar):
        other = _cdy_t619.name
        _cdy_t618 = (other == v)
    else:
        _cdy_t618 = False
    if _cdy_t618:
        return (True, subst)
    elif check__occurs(v, t, subst):
        return (False, subst)
    elif (core__constraint_of(v) == ''):
        return (True, cdy_rt.kernel.table_set(subst, v, t))
    else:
        return check__bind_constrained(v, core__constraint_of(v), t, subst)

def check__bind_constrained(v: str, c: str, t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    if (c == 'equatable'):
        return check__bind_equatable(v, t, subst)
    else:
        return check__bind_listed(v, c, t, subst)

def check__bind_listed(v: str, c: str, t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    takes = cdy_rt.kernel.table_at(core__CONSTRAINTS, c)
    _cdy_t620: object = t
    if isinstance(_cdy_t620, core__TCon):
        m = _cdy_t620.module
        name = _cdy_t620.name
        if ((m == core__SYSTEM) and cdy_rt.primitives.list_contains(name, takes)):
            return (True, cdy_rt.kernel.table_set(subst, v, t))
        else:
            return (False, subst)
    elif isinstance(_cdy_t620, core__TVar):
        other = _cdy_t620.name
        oc = core__constraint_of(other)
        if (not check__is_flexible(other)):
            if ((oc != '') and core__within(oc, c)):
                return (True, cdy_rt.kernel.table_set(subst, v, t))
            else:
                return (False, subst)
        elif (oc == ''):
            return (True, cdy_rt.kernel.table_set(subst, other, core__TVar(v)))
        elif (oc == 'equatable'):
            return (True, cdy_rt.kernel.table_set(subst, other, core__TVar(v)))
        elif core__within(c, oc):
            return (True, cdy_rt.kernel.table_set(subst, other, core__TVar(v)))
        elif core__within(oc, c):
            return (True, cdy_rt.kernel.table_set(subst, v, t))
        else:
            both = cdy_rt.primitives.list_filter((lambda x: cdy_rt.primitives.list_contains(x, cdy_rt.kernel.table_at(core__CONSTRAINTS, oc))), takes)
            if ((len(both) == 1) and (cdy_rt.primitives.at(both, 0) != 'List')):
                return (True, cdy_rt.kernel.table_set(cdy_rt.kernel.table_set(subst, v, check__tcon(cdy_rt.primitives.at(both, 0))), other, check__tcon(cdy_rt.primitives.at(both, 0))))
            else:
                return (False, subst)
    else:
        return (False, subst)

def check__bind_equatable(v: str, t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    _cdy_t621: object = t
    if isinstance(_cdy_t621, core__TVar):
        other = _cdy_t621.name
        oc = core__constraint_of(other)
        if (not check__is_flexible(other)):
            if ((oc != '') and core__within(oc, 'equatable')):
                return (True, cdy_rt.kernel.table_set(subst, v, t))
            else:
                return (False, subst)
        elif (oc == ''):
            return (True, cdy_rt.kernel.table_set(subst, other, core__TVar(v)))
        else:
            return (True, cdy_rt.kernel.table_set(subst, v, t))
    else:
        return (True, cdy_rt.kernel.table_set(subst, v, t))

def check__is_any(t: core__CType) -> bool:
    _cdy_t622: object = t
    if isinstance(_cdy_t622, core__TCon):
        m = _cdy_t622.module
        name = _cdy_t622.name
        return ((m == core__SYSTEM) and (name == 'Any'))
    else:
        return False

def check__is_var(t: core__CType) -> bool:
    _cdy_t623: object = t
    if isinstance(_cdy_t623, core__TVar):
        name = _cdy_t623.name
        return check__is_flexible(name)
    else:
        return False

def check__tvar_name(t: core__CType) -> str:
    _cdy_t624: object = t
    if isinstance(_cdy_t624, core__TVar):
        name = _cdy_t624.name
        return name
    else:
        return ''

def check__accepts(want: core__CType, actual: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> tuple[bool, cdy_rt.kernel.Table[str, core__CType]]:
    return check__unify(want, actual, subst)

def check__expect(want: core__CType, actual: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t625 = check__accepts(want, actual, st.subst)
    ok = _cdy_t625[0]
    s = _cdy_t625[1]
    if ok:
        return st._replace(subst=s)
    else:
        lead = ('' if (what == '') else (what + ': '))
        return check__given_up(want, actual, check__report((lead + 'expected ' + check__show(want, st.subst) + ', got ' + check__show(actual, st.subst)), ctx, st))

def check__expect_is(want: core__CType, actual: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t626 = check__accepts(want, actual, st.subst)
    ok = _cdy_t626[0]
    s = _cdy_t626[1]
    if ok:
        return st._replace(subst=s)
    else:
        return check__given_up(want, actual, check__report((what + ' is ' + check__show(actual, st.subst) + ', not ' + check__show(want, st.subst)), ctx, st))

def check__given_up(want: core__CType, actual: core__CType, st: check__St) -> check__St:
    return st._replace(subst=check__to_any(actual, check__to_any(want, st.subst)))

def check__to_any(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    _cdy_t627: object = check__prune(t, subst)
    if isinstance(_cdy_t627, core__TVar):
        name = _cdy_t627.name
        if check__is_flexible(name):
            return cdy_rt.kernel.table_set(subst, name, core__ANY)
        else:
            return subst
    elif isinstance(_cdy_t627, core__TCon):
        args = _cdy_t627.args
        return cdy_rt.primitives.list_fold((lambda s, a: check__to_any(a, s)), subst, args)
    else:
        assert isinstance(_cdy_t627, core__TFn)
        params = _cdy_t627.params
        ret = _cdy_t627.ret
        return check__to_any(ret, cdy_rt.primitives.list_fold((lambda s, p: check__to_any(p, s)), subst, params))

def check__join_types(a: core__CType, b: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__Res:
    pa = check__prune(a, st.subst)
    pb = check__prune(b, st.subst)
    _cdy_t628 = check__unify(pa, pb, st.subst)
    ok = _cdy_t628[0]
    s = _cdy_t628[1]
    if ok:
        return check__Res(pa, st._replace(subst=s))
    else:
        return check__Res(core__ANY, check__report(check__mismatch(what, check__show(pa, st.subst), check__show(pb, st.subst), ctx), ctx, st))

def check__mismatch(what: str, a: str, b: str, ctx: check__Ctx) -> str:
    return (what + ' are ' + a + ' and ' + b)

def check__instantiate(t: core__CType, st: check__St) -> check__Res:
    names = check__rigid_vars(t, ())
    if (len(names) == 0):
        return check__Res(t, st)
    else:
        _cdy_t629 = check__fresh_types(len(names), st, ())
        ftypes = _cdy_t629[0]
        st1 = _cdy_t629[1]
        vars_ = cdy_rt.primitives.list_map((lambda i: check__keep_constraint(cdy_rt.primitives.at(names, i), cdy_rt.primitives.at(ftypes, i))), cdy_rt.primitives.list_range(0, len(names)))
        return check__Res(check__put_vars(t, check__zip_map(names, vars_, cdy_rt.kernel.TABLE_EMPTY)), st1)

def check__keep_constraint(name: str, fresh_var: core__CType) -> core__CType:
    c = core__constraint_of(name)
    if (c == ''):
        return fresh_var
    else:
        return core__TVar((check__tvar_name(fresh_var) + ':' + c))

def check__rigid_vars(t: core__CType, acc: tuple[str, ...]) -> tuple[str, ...]:
    _cdy_t630: object = t
    if isinstance(_cdy_t630, core__TVar):
        name = _cdy_t630.name
        if (check__is_flexible(name) or cdy_rt.primitives.list_contains(name, acc)):
            return acc
        else:
            return (acc + (name,))
    elif isinstance(_cdy_t630, core__TCon):
        args = _cdy_t630.args
        return cdy_rt.primitives.list_fold((lambda a, x: check__rigid_vars(x, a)), acc, args)
    else:
        assert isinstance(_cdy_t630, core__TFn)
        params = _cdy_t630.params
        ret = _cdy_t630.ret
        return check__rigid_vars(ret, cdy_rt.primitives.list_fold((lambda a, x: check__rigid_vars(x, a)), acc, params))

class check__Order(_cdy_NamedTuple):
    kinds: cdy_rt.kernel.Table[str, str]
    bodies: cdy_rt.kernel.Table[str, core__Expr]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Order, 'Order', (), (('table.Table', 'String', 'String'), ('table.Table', 'String', 'core.Expr')))

def check__order_of(tops: tuple[core__Top, ...]) -> check__Order:
    def _cdy_t632(o: check__Order, top: core__Top) -> check__Order:
        _cdy_t631: object = top
        if isinstance(_cdy_t631, core__TDef):
            m = _cdy_t631.module
            name = _cdy_t631.name
            return o._replace(kinds=cdy_rt.kernel.table_set(o.kinds, core__global_key(m, name), 'def'))
        elif isinstance(_cdy_t631, core__TDefn):
            _cdy_m_1107 = _cdy_t631.module
            _cdy_name_1108 = _cdy_t631.name
            body = _cdy_t631.body
            key = core__global_key(_cdy_m_1107, _cdy_name_1108)
            return check__Order(cdy_rt.kernel.table_set(o.kinds, key, 'defn'), cdy_rt.kernel.table_set(o.bodies, key, body))
        else:
            return cdy_rt.primitives.list_fold((lambda o2, n: o2._replace(kinds=cdy_rt.kernel.table_set(o2.kinds, n, 'deft'))), o, check__defined_by(top))
    return cdy_rt.primitives.list_fold(_cdy_t632, check__Order(cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY), tops)

def check__defined_by(top: core__Top) -> tuple[str, ...]:
    _cdy_t633: object = top
    if isinstance(_cdy_t633, core__TDeft):
        m = _cdy_t633.module
        name = _cdy_t633.name
        return (core__global_key(m, name),)
    elif isinstance(_cdy_t633, core__TDeftSum):
        _cdy_m_1116 = _cdy_t633.module
        variants = _cdy_t633.variants
        return cdy_rt.primitives.list_map((lambda v: core__global_key(_cdy_m_1116, v.name)), variants)
    elif isinstance(_cdy_t633, core__TDef):
        _cdy_m_1119 = _cdy_t633.module
        _cdy_name_1120 = _cdy_t633.name
        return (core__global_key(_cdy_m_1119, _cdy_name_1120),)
    elif isinstance(_cdy_t633, core__TDefn):
        _cdy_m_1121 = _cdy_t633.module
        _cdy_name_1122 = _cdy_t633.name
        return (core__global_key(_cdy_m_1121, _cdy_name_1122),)
    elif isinstance(_cdy_t633, core__TInterface):
        _cdy_m_1123 = _cdy_t633.module
        ops = _cdy_t633.ops
        return cdy_rt.primitives.list_map((lambda op: core__global_key(_cdy_m_1123, check__op_name(op))), ops)
    else:
        return ()

def check__check_order(tops: tuple[core__Top, ...], order: check__Order, start: cdy_rt.kernel.Table[str, bool]) -> tuple[str, ...]:
    def _cdy_t637(defined: cdy_rt.kernel.Table[str, bool], top: core__Top) -> tuple[cdy_rt.kernel.Table[str, bool], tuple[str, ...]]:
        _cdy_t636 = cdy_rt.primitives.list_fold((lambda d, n: cdy_rt.kernel.table_set(d, n, True)), defined, check__defined_by(top))
        _cdy_t635: object = top
        if isinstance(_cdy_t635, core__TDef):
            init = _cdy_t635.init
            _cdy_t634 = check__order_errors(init, order, defined)
        elif isinstance(_cdy_t635, core__TExpr):
            e = _cdy_t635.expr
            _cdy_t634 = check__order_errors(e, order, defined)
        else:
            _cdy_t634 = ()
        return (_cdy_t636, _cdy_t634)
    _cdy_t638 = cdy_rt.primitives.list_map_acc(_cdy_t637, start, tops)
    _defined = _cdy_t638[0]
    errors = _cdy_t638[1]
    return cdy_rt.primitives.list_concat(errors)

def check__order_errors(e: core__Expr, order: check__Order, defined: cdy_rt.kernel.Table[str, bool]) -> tuple[str, ...]:
    def _cdy_t640(u: tuple[str, form__Pos]) -> tuple[str, ...]:
        _cdy_t639 = u
        name = _cdy_t639[0]
        pos = _cdy_t639[1]
        reached = check__reach((name,), order, cdy_rt.kernel.table_set(cdy_rt.kernel.TABLE_EMPTY, name, True))
        return cdy_rt.primitives.list_map((lambda n: (form__pos_text(pos) + check__used_early(n, name, order))), cdy_rt.primitives.list_filter((lambda n: (cdy_rt.kernel.table_has(order.kinds, n) and (not cdy_rt.kernel.table_has(defined, n)))), tuple(cdy_rt.kernel.table_keys(reached))))
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t640, check__uses(e, ())))

def check__used_early(n: str, name: str, order: check__Order) -> str:
    through = ('' if (n == name) else (', through ' + check__shown_name(name)))
    if check__is_instance_name(check__shown_key(n)):
        return (check__shown_name(n) + ' is used before the instance is written' + through)
    else:
        return (check__shown_name(n) + ' is used before its ' + cdy_rt.kernel.table_at(order.kinds, n) + through)

def check__reach(todo: tuple[str, ...], order: check__Order, seen: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    while True:
        if (len(todo) == 0):
            return seen
        else:
            found = check__reached_from(cdy_rt.primitives.at(todo, 0), order, seen)
            todo, seen = ((prelude__rest(todo) + found), check__mark_seen(seen, found))
            continue

def check__reached_from(name: str, order: check__Order, seen: cdy_rt.kernel.Table[str, bool]) -> tuple[str, ...]:
    if cdy_rt.kernel.table_has(order.bodies, name):
        _cdy_t643 = (lambda n: (not cdy_rt.kernel.table_has(seen, n)))
        def _cdy_t642(u: tuple[str, form__Pos]) -> str:
            _cdy_t641 = u
            n = _cdy_t641[0]
            _pos = _cdy_t641[1]
            return n
        return cdy_rt.primitives.list_filter(_cdy_t643, cdy_rt.primitives.list_map(_cdy_t642, check__uses(cdy_rt.kernel.table_at(order.bodies, name), ())))
    else:
        return ()

def check__mark_seen(seen: cdy_rt.kernel.Table[str, bool], found: tuple[str, ...]) -> cdy_rt.kernel.Table[str, bool]:
    return cdy_rt.primitives.list_fold((lambda m, n: cdy_rt.kernel.table_set(m, n, True)), seen, found)

def check__uses(e: core__Expr, acc: tuple[tuple[str, form__Pos], ...]) -> tuple[tuple[str, form__Pos], ...]:
    _cdy_t644: object = e
    if isinstance(_cdy_t644, core__Global):
        m = _cdy_t644.module
        name = _cdy_t644.name
        pos = _cdy_t644.pos
        return (acc + ((core__global_key(m, name), pos),))
    elif isinstance(_cdy_t644, core__Call):
        callee = _cdy_t644.callee
        args = _cdy_t644.args
        return check__uses_all(args, check__uses(callee, acc))
    elif isinstance(_cdy_t644, core__If):
        test = _cdy_t644.test
        then = _cdy_t644.then
        other = _cdy_t644.other
        return check__uses(other, check__uses(then, check__uses(test, acc)))
    elif isinstance(_cdy_t644, core__Do):
        body = _cdy_t644.body
        return check__uses_all(body, acc)
    elif isinstance(_cdy_t644, core__Lambda):
        _cdy_body_1176 = _cdy_t644.body
        return check__uses(_cdy_body_1176, acc)
    elif isinstance(_cdy_t644, core__Tuple):
        items = _cdy_t644.items
        return check__uses_all(items, acc)
    elif isinstance(_cdy_t644, core__ListOf):
        _cdy_items_1178 = _cdy_t644.items
        return check__uses_all(_cdy_items_1178, acc)
    elif isinstance(_cdy_t644, core__Field):
        obj = _cdy_t644.obj
        return check__uses(obj, acc)
    elif isinstance(_cdy_t644, core__Assoc):
        _cdy_obj_1180 = _cdy_t644.obj
        fields = _cdy_t644.fields
        def _cdy_t646(f: tuple[str, core__Expr]) -> core__Expr:
            _cdy_t645 = f
            _name = _cdy_t645[0]
            v = _cdy_t645[1]
            return v
        return check__uses_all(cdy_rt.primitives.list_map(_cdy_t646, fields), check__uses(_cdy_obj_1180, acc))
    elif isinstance(_cdy_t644, core__MatchE):
        subject = _cdy_t644.subject
        clauses = _cdy_t644.clauses
        default = _cdy_t644.default
        return check__uses_all(default, check__uses_all(cdy_rt.primitives.list_map((lambda c: c.body), clauses), check__uses(subject, acc)))
    elif isinstance(_cdy_t644, core__The):
        x = _cdy_t644.expr
        return check__uses(x, acc)
    else:
        return acc

def check__uses_all(es: tuple[core__Expr, ...], acc: tuple[tuple[str, form__Pos], ...]) -> tuple[tuple[str, form__Pos], ...]:
    return cdy_rt.primitives.list_fold((lambda a, x: check__uses(x, a)), acc, es)

def check__report(msg: str, ctx: check__Ctx, st: check__St) -> check__St:
    return st._replace(errors=(st.errors + ((form__pos_text(ctx.here) + msg),)))

def check__show(t: core__CType, subst: cdy_rt.kernel.Table[str, core__CType]) -> str:
    _cdy_t647: object = check__resolve_type(t, subst)
    if isinstance(_cdy_t647, core__TCon):
        name = _cdy_t647.name
        args = _cdy_t647.args
        if (len(args) == 0):
            return name
        else:
            return ('(' + name + ' ' + cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda a: check__show(a, subst)), args), ' ') + ')')
    elif isinstance(_cdy_t647, core__TFn):
        params = _cdy_t647.params
        ret = _cdy_t647.ret
        return ('(Fn (' + cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda p: check__show(p, subst)), params), ' ') + ') ' + check__show(ret, subst) + ')')
    else:
        assert isinstance(_cdy_t647, core__TVar)
        _cdy_name_1205 = _cdy_t647.name
        if (not check__is_flexible(_cdy_name_1205)):
            return core__tvar_base(_cdy_name_1205)
        elif (core__constraint_of(_cdy_name_1205) != ''):
            return core__constraint_of(_cdy_name_1205)
        else:
            return ('t' + cdy_rt.primitives.substring(_cdy_name_1205, 1, len(_cdy_name_1205)))

def check__shown_key(key: str) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    return cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))

def check__shown_name(key: str) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    name = cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))
    inst = (cdy_rt.primitives.split(name, '__') if check__is_instance_name(name) else check__NO_ERRORS)
    if (len(inst) == 3):
        return ('the instance ' + cdy_rt.primitives.at(inst, 1) + ' for ' + cdy_rt.primitives.at(inst, 2))
    elif (len(inst) == 4):
        return (cdy_rt.primitives.at(inst, 3) + ' of the instance ' + cdy_rt.primitives.at(inst, 1) + ' for ' + cdy_rt.primitives.at(inst, 2))
    else:
        return name

def check__is_instance_name(name: str) -> bool:
    return (cdy_rt.primitives.starts_with(name, 'inst__') and cdy_rt.primitives.list_contains(len(cdy_rt.primitives.split(name, '__')), (3, 4)))

class elaborate__Info(_cdy_NamedTuple):
    ifaces: cdy_rt.kernel.Table[str, check__Iface]
    modules: cdy_rt.kernel.Table[str, str]
    wheres: cdy_rt.kernel.Table[str, tuple[core__Pred, ...]]
    types: cdy_rt.kernel.Table[str, core__CType]
    ops: cdy_rt.kernel.Table[str, tuple[str, str]]
    instances: cdy_rt.kernel.Table[str, tuple[str, str]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(elaborate__Info, 'Info', (), (('table.Table', 'String', 'check.Iface'), ('table.Table', 'String', 'String'), ('table.Table', 'String', ('List', 'core.Pred')), ('table.Table', 'String', 'core.CType'), ('table.Table', 'String', ('Tup', 'String', 'String')), ('table.Table', 'String', ('Tup', 'String', 'String'))))

def elaborate__elaborate(tops: tuple[core__Top, ...]) -> tuple[core__Top, ...]:
    info = elaborate__info_of(tops)
    numbers = (elaborate__NUMBER_TOPS if cdy_rt.primitives.list_any(elaborate__has_numeric_vars, tops) else elaborate__NO_TOPS)
    records = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda top: elaborate__iface_record(top, info)), tops))
    done = cdy_rt.primitives.list_fold((lambda o, top: elaborate__place(top, info, o)), elaborate__Order(elaborate__NO_TOPS, elaborate__NO_TOPS, check__NO_FLAGS), tops)
    out = (numbers + records + done.out)
    errors = (check__check_order(out, check__order_of(out), check__NO_FLAGS) if cdy_rt.primitives.list_any(elaborate__is_iface_top, tops) else check__NO_ERRORS)
    if (len(errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.at(errors, 0))
    else:
        return out

class elaborate__Order(_cdy_NamedTuple):
    out: tuple[core__Top, ...]
    waiting: tuple[core__Top, ...]
    made: cdy_rt.kernel.Table[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(elaborate__Order, 'Order', (), (('List', 'core.Top'), ('List', 'core.Top'), ('table.Table', 'String', 'Bool')))
elaborate__NO_TOPS: tuple[core__Top, ...] = ()

def elaborate__place(top: core__Top, info: elaborate__Info, o: elaborate__Order) -> elaborate__Order:
    _cdy_t648: object = top
    if isinstance(_cdy_t648, core__TInstance):
        return elaborate__flush(o._replace(out=(o.out + elaborate__inst_methods(top, info)), waiting=(o.waiting + (top,))), info)
    elif isinstance(_cdy_t648, core__TInterface):
        return o
    elif isinstance(_cdy_t648, core__TWhere):
        return o
    else:
        return o._replace(out=(o.out + (elaborate__elab_top(top, info),)))

def elaborate__flush(o: elaborate__Order, info: elaborate__Info) -> elaborate__Order:
    ready = cdy_rt.primitives.list_filter((lambda _cdy_top_15: elaborate__can_make(_cdy_top_15, o.made, info)), o.waiting)
    if (len(ready) == 0):
        return o
    else:
        top = cdy_rt.primitives.at(ready, 0)
        return elaborate__flush(elaborate__Order((o.out + elaborate__inst_dict(top, info)), cdy_rt.primitives.list_filter((lambda w: (not (elaborate__inst_key_of(w) == elaborate__inst_key_of(top)))), o.waiting), cdy_rt.kernel.table_set(o.made, elaborate__inst_key_of(top), True)), info)

def elaborate__inst_key_of(top: core__Top) -> str:
    _cdy_t649: object = top
    if isinstance(_cdy_t649, core__TInstance):
        iface = _cdy_t649.iface
        t = _cdy_t649.t
        return check__instance_of(iface, t)
    else:
        return ''

def elaborate__can_make(top: core__Top, made: cdy_rt.kernel.Table[str, bool], info: elaborate__Info) -> bool:
    _cdy_t650: object = top
    if isinstance(_cdy_t650, core__TInstance):
        iface = _cdy_t650.iface
        t = _cdy_t650.t
        return cdy_rt.primitives.list_all((lambda r: cdy_rt.kernel.table_has(made, check__instance_of(r.iface, t))), cdy_rt.kernel.table_at(info.ifaces, iface).requires)
    else:
        return False

def elaborate__is_iface_top(top: core__Top) -> bool:
    _cdy_t651: object = top
    if isinstance(_cdy_t651, core__TInterface):
        return True
    elif isinstance(_cdy_t651, core__TInstance):
        return True
    elif isinstance(_cdy_t651, core__TWhere):
        return True
    else:
        return False

def elaborate__info_of(tops: tuple[core__Top, ...]) -> elaborate__Info:
    _cdy_t658 = check__top_ifaces(tops)
    def _cdy_t653(acc: cdy_rt.kernel.Table[str, str], top: core__Top) -> cdy_rt.kernel.Table[str, str]:
        _cdy_t652: object = top
        if isinstance(_cdy_t652, core__TInterface):
            m = _cdy_t652.module
            name = _cdy_t652.name
            return cdy_rt.kernel.table_set(acc, core__global_key(m, name), m)
        else:
            return acc
    _cdy_t659 = cdy_rt.primitives.list_fold(_cdy_t653, elaborate__NO_STRINGS, tops)
    _cdy_t660 = check__top_wheres(tops)
    _cdy_t661 = check__op_types(tops, check__top_types(tops))
    def _cdy_t655(acc: cdy_rt.kernel.Table[str, tuple[str, str]], top: core__Top) -> cdy_rt.kernel.Table[str, tuple[str, str]]:
        _cdy_t654: object = top
        if isinstance(_cdy_t654, core__TInterface):
            m = _cdy_t654.module
            name = _cdy_t654.name
            ops = _cdy_t654.ops
            return cdy_rt.primitives.list_fold((lambda a, op: cdy_rt.kernel.table_set(a, core__global_key(m, check__op_name(op)), (core__global_key(m, name), check__op_name(op)))), acc, ops)
        else:
            return acc
    _cdy_t662 = cdy_rt.primitives.list_fold(_cdy_t655, elaborate__NO_OPS, tops)
    def _cdy_t657(acc: cdy_rt.kernel.Table[str, tuple[str, str]], top: core__Top) -> cdy_rt.kernel.Table[str, tuple[str, str]]:
        _cdy_t656: object = top
        if isinstance(_cdy_t656, core__TInstance):
            m = _cdy_t656.module
            iface = _cdy_t656.iface
            t = _cdy_t656.t
            return cdy_rt.kernel.table_set(acc, check__instance_of(iface, t), (m, elaborate__inst_name(m, iface, t)))
        else:
            return acc
    return elaborate__Info(_cdy_t658, _cdy_t659, _cdy_t660, _cdy_t661, _cdy_t662, cdy_rt.primitives.list_fold(_cdy_t657, elaborate__NO_OPS, tops))
elaborate__NO_STRINGS: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.TABLE_EMPTY
elaborate__NO_OPS: cdy_rt.kernel.Table[str, tuple[str, str]] = cdy_rt.kernel.TABLE_EMPTY
elaborate__NO_DICTS: cdy_rt.kernel.Table[str, core__Expr] = cdy_rt.kernel.TABLE_EMPTY

def elaborate__inst_name(m: str, iface: str, t: core__CType) -> str:
    _cdy_t663: object = t
    if isinstance(_cdy_t663, core__TCon):
        tm = _cdy_t663.module
        tn = _cdy_t663.name
        if (tm == m):
            return ('inst__' + check__key_name(iface) + '__' + tn)
        else:
            return ('inst__' + check__key_name(iface) + '__' + tm + '_' + tn)
    else:
        return check__key_name(iface)

def elaborate__iface_record(top: core__Top, info: elaborate__Info) -> tuple[core__Top, ...]:
    _cdy_t664: object = top
    if isinstance(_cdy_t664, core__TInterface):
        m = _cdy_t664.module
        name = _cdy_t664.name
        tvar = _cdy_t664.tvar
        requires = _cdy_t664.requires
        ops = _cdy_t664.ops
        _cdy_t667 = (tvar,)
        def _cdy_t666(op: tuple[str, core__CType]) -> tuple[str, core__CType]:
            _cdy_t665 = op
            n = _cdy_t665[0]
            t = _cdy_t665[1]
            return (n, elaborate__other_vars_any(t, tvar))
        return (core__TDeft(m, name, _cdy_t667, (cdy_rt.primitives.list_map(_cdy_t666, ops) + cdy_rt.primitives.list_map((lambda r: (elaborate__requires_field(r.iface), elaborate__dict_type(r.iface, core__TVar(tvar), info))), requires))),)
    else:
        return ()

def elaborate__requires_field(iface: str) -> str:
    return ('requires-' + check__key_name(iface))

def elaborate__other_vars_any(t: core__CType, tvar: str) -> core__CType:
    def _cdy_t668(acc: cdy_rt.kernel.Table[str, core__CType], v: str) -> cdy_rt.kernel.Table[str, core__CType]:
        if (v == tvar):
            return acc
        else:
            return cdy_rt.kernel.table_set(acc, v, core__ANY)
    return check__put_vars(t, cdy_rt.primitives.list_fold(_cdy_t668, elaborate__NO_TYPES, core__type_var_names(t)))
elaborate__NO_TYPES: cdy_rt.kernel.Table[str, core__CType] = cdy_rt.kernel.TABLE_EMPTY

def elaborate__dict_type(iface: str, t: core__CType, info: elaborate__Info) -> core__CType:
    return core__TCon(cdy_rt.kernel.table_at(info.modules, iface), check__key_name(iface), (t,))

def elaborate__inst_methods(top: core__Top, info: elaborate__Info) -> tuple[core__Top, ...]:
    _cdy_t669: object = top
    if isinstance(_cdy_t669, core__TInstance):
        m = _cdy_t669.module
        iface = _cdy_t669.iface
        t = _cdy_t669.t
        defs = _cdy_t669.defs
        inst = elaborate__inst_name(m, iface, t)
        def _cdy_t671(d: core__Top) -> core__Top:
            _cdy_t670: object = d
            if isinstance(_cdy_t670, core__TDef):
                op = _cdy_t670.name
                init = _cdy_t670.init
                dt = _cdy_t670.t
                pos = _cdy_t670.pos
                return core__TDef(m, (inst + '__' + op), elaborate__elab(init, elaborate__NO_DICTS, info), dt, pos)
            elif isinstance(_cdy_t670, core__TDefn):
                _cdy_op_82 = _cdy_t670.name
                params = _cdy_t670.params
                body = _cdy_t670.body
                _cdy_dt_85 = _cdy_t670.t
                _cdy_pos_86 = _cdy_t670.pos
                return core__TDefn(m, (inst + '__' + _cdy_op_82), params, elaborate__elab(body, elaborate__NO_DICTS, info), _cdy_dt_85, _cdy_pos_86)
            else:
                return d
        return cdy_rt.primitives.list_map(_cdy_t671, defs)
    else:
        return ()

def elaborate__inst_dict(top: core__Top, info: elaborate__Info) -> tuple[core__Top, ...]:
    _cdy_t672: object = top
    if isinstance(_cdy_t672, core__TInstance):
        m = _cdy_t672.module
        iface = _cdy_t672.iface
        t = _cdy_t672.t
        pos = _cdy_t672.pos
        inst = elaborate__inst_name(m, iface, t)
        i = cdy_rt.kernel.table_at(info.ifaces, iface)
        vars_ = cdy_rt.kernel.table_set(elaborate__NO_TYPES, i.tvar, t)
        rec = elaborate__dict_type(iface, elaborate__all_any(t), info)
        def _cdy_t674(op: tuple[str, core__CType]) -> core__Expr:
            _cdy_t673 = op
            n = _cdy_t673[0]
            ot = _cdy_t673[1]
            return core__Global(m, (inst + '__' + n), pos, check__put_vars(ot, vars_))
        op_args = cdy_rt.primitives.list_map(_cdy_t674, i.ops)
        req_args = cdy_rt.primitives.list_map((lambda r: elaborate__dict_for(r.iface, t, elaborate__NO_DICTS, pos, info)), i.requires)
        args = (op_args + req_args)
        ctor = core__Global(cdy_rt.kernel.table_at(info.modules, iface), check__key_name(iface), pos, core__TFn(cdy_rt.primitives.list_map(elaborate__expr_type, args), rec))
        return (core__TDef(m, inst, core__Call(ctor, args, pos, rec), rec, pos),)
    else:
        return ()

def elaborate__all_any(t: core__CType) -> core__CType:
    return check__put_vars(t, cdy_rt.primitives.list_fold((lambda acc, v: cdy_rt.kernel.table_set(acc, v, core__ANY)), elaborate__NO_TYPES, core__type_var_names(t)))

def elaborate__expr_type(e: core__Expr) -> core__CType:
    _cdy_t675: object = e
    if isinstance(_cdy_t675, core__Lit):
        t = _cdy_t675.t
        return t
    elif isinstance(_cdy_t675, core__Local):
        _cdy_t_110 = _cdy_t675.t
        return _cdy_t_110
    elif isinstance(_cdy_t675, core__Global):
        _cdy_t_111 = _cdy_t675.t
        return _cdy_t_111
    elif isinstance(_cdy_t675, core__Prim):
        _cdy_t_112 = _cdy_t675.t
        return _cdy_t_112
    elif isinstance(_cdy_t675, core__Call):
        _cdy_t_113 = _cdy_t675.t
        return _cdy_t_113
    elif isinstance(_cdy_t675, core__If):
        _cdy_t_114 = _cdy_t675.t
        return _cdy_t_114
    elif isinstance(_cdy_t675, core__Do):
        _cdy_t_115 = _cdy_t675.t
        return _cdy_t_115
    elif isinstance(_cdy_t675, core__Lambda):
        _cdy_t_116 = _cdy_t675.t
        return _cdy_t_116
    elif isinstance(_cdy_t675, core__Tuple):
        _cdy_t_117 = _cdy_t675.t
        return _cdy_t_117
    elif isinstance(_cdy_t675, core__ListOf):
        _cdy_t_118 = _cdy_t675.t
        return _cdy_t_118
    elif isinstance(_cdy_t675, core__Field):
        _cdy_t_119 = _cdy_t675.t
        return _cdy_t_119
    elif isinstance(_cdy_t675, core__Assoc):
        _cdy_t_120 = _cdy_t675.t
        return _cdy_t_120
    elif isinstance(_cdy_t675, core__MatchE):
        _cdy_t_121 = _cdy_t675.t
        return _cdy_t_121
    elif isinstance(_cdy_t675, core__The):
        _cdy_t_122 = _cdy_t675.t
        return _cdy_t_122
    else:
        assert isinstance(_cdy_t675, core__Temp)
        _cdy_t_123 = _cdy_t675.t
        return _cdy_t_123

def elaborate__dict_for(iface: str, t: core__CType, dicts: cdy_rt.kernel.Table[str, core__Expr], pos: form__Pos, info: elaborate__Info) -> core__Expr:
    _cdy_t676: object = t
    if isinstance(_cdy_t676, core__TCon):
        key = check__instance_of(iface, t)
        if cdy_rt.kernel.table_has(info.instances, key):
            _cdy_t677 = cdy_rt.kernel.table_at(info.instances, key)
            m = _cdy_t677[0]
            name = _cdy_t677[1]
            return core__Global(m, name, pos, elaborate__dict_type(iface, elaborate__all_any(t), info))
        else:
            return cdy_rt.primitives.fail(('internal error: elaborate: no instance ' + key))
    elif isinstance(_cdy_t676, core__TVar):
        v = _cdy_t676.name
        _cdy_key_133 = (iface + ' ' + v)
        if cdy_rt.kernel.table_has(dicts, _cdy_key_133):
            return cdy_rt.kernel.table_at(dicts, _cdy_key_133)
        else:
            return cdy_rt.primitives.fail(('internal error: elaborate: no dictionary for ' + _cdy_key_133))
    else:
        return cdy_rt.primitives.fail(('internal error: elaborate: no dictionary of ' + iface + ' for a function'))
elaborate__DICT_IDS: int = 1000000000
elaborate__ARG_IDS: int = 1000001000

def elaborate__elab_top(top: core__Top, info: elaborate__Info) -> core__Top:
    _cdy_t678: object = top
    if isinstance(_cdy_t678, core__TDef):
        m = _cdy_t678.module
        name = _cdy_t678.name
        init = _cdy_t678.init
        t = _cdy_t678.t
        pos = _cdy_t678.pos
        if cdy_rt.kernel.table_has(info.wheres, core__global_key(m, name)):
            return cdy_rt.primitives.fail((form__pos_text(pos) + 'def ' + name + ": a value can't have a where; make it a defn"))
        elif elaborate__needs_elab(init, info):
            return core__TDef(m, name, elaborate__elab(init, elaborate__NO_DICTS, info), t, pos)
        else:
            return top
    elif isinstance(_cdy_t678, core__TDefn):
        _cdy_m_141 = _cdy_t678.module
        _cdy_name_142 = _cdy_t678.name
        params = _cdy_t678.params
        body = _cdy_t678.body
        _cdy_t_145 = _cdy_t678.t
        _cdy_pos_146 = _cdy_t678.pos
        key = core__global_key(_cdy_m_141, _cdy_name_142)
        if elaborate__is_constrained(key, info):
            preds = (cdy_rt.kernel.table_at(info.wheres, key) if cdy_rt.kernel.table_has(info.wheres, key) else check__NO_PREDS)
            def _cdy_t679(i: int) -> core__Expr:
                p = cdy_rt.primitives.at(preds, i)
                return core__Local(('dict-' + check__key_name(p.iface) + '-' + check__tvar_name(p.t)), cdy_rt.primitives.int_add(elaborate__DICT_IDS, i), _cdy_pos_146, elaborate__dict_type(p.iface, p.t, info))
            locals_ = cdy_rt.primitives.list_map(_cdy_t679, cdy_rt.primitives.list_range(0, len(preds)))
            nvars = elaborate__numeric_vars(_cdy_t_145)
            def _cdy_t680(i: int) -> core__Expr:
                v = cdy_rt.primitives.at(nvars, i)
                return core__Local(('dict-' + elaborate__number_iface(v) + '-' + core__tvar_base(v)), cdy_rt.primitives.int_add(elaborate__DICT_IDS, cdy_rt.primitives.int_add(100, i)), _cdy_pos_146, elaborate__number_dict_type(core__constraint_of(v), core__TVar(v)))
            nlocals = cdy_rt.primitives.list_map(_cdy_t680, cdy_rt.primitives.list_range(0, len(nvars)))
            given = cdy_rt.primitives.list_fold((lambda acc, i: elaborate__given_dicts(cdy_rt.primitives.at(preds, i), cdy_rt.primitives.at(locals_, i), acc, _cdy_pos_146, info)), elaborate__NO_DICTS, cdy_rt.primitives.list_range(0, len(preds)))
            dicts = cdy_rt.primitives.list_fold((lambda acc, i: cdy_rt.kernel.table_set(acc, ('num ' + cdy_rt.primitives.at(nvars, i)), cdy_rt.primitives.at(nlocals, i))), given, cdy_rt.primitives.list_range(0, len(nvars)))
            return core__TDefn(_cdy_m_141, _cdy_name_142, (locals_ + nlocals + params), elaborate__elab(body, dicts, info), elaborate__with_dicts(_cdy_t_145, cdy_rt.primitives.list_map(elaborate__expr_type, (locals_ + nlocals))), _cdy_pos_146)
        elif elaborate__needs_elab(body, info):
            return core__TDefn(_cdy_m_141, _cdy_name_142, params, elaborate__elab(body, elaborate__NO_DICTS, info), _cdy_t_145, _cdy_pos_146)
        else:
            return top
    elif isinstance(_cdy_t678, core__TExpr):
        e = _cdy_t678.expr
        if elaborate__needs_elab(e, info):
            return core__TExpr(elaborate__elab(e, elaborate__NO_DICTS, info))
        else:
            return top
    else:
        return top

def elaborate__needs_elab(e: core__Expr, info: elaborate__Info) -> bool:
    _cdy_t681: object = e
    if isinstance(_cdy_t681, core__Global):
        m = _cdy_t681.module
        name = _cdy_t681.name
        key = core__global_key(m, name)
        return (cdy_rt.kernel.table_has(info.ops, key) or elaborate__is_constrained(key, info))
    elif isinstance(_cdy_t681, core__Call):
        callee = _cdy_t681.callee
        args = _cdy_t681.args
        return (elaborate__needs_elab(callee, info) or cdy_rt.primitives.list_any((lambda _cdy_x_170: elaborate__needs_elab(_cdy_x_170, info)), args))
    elif isinstance(_cdy_t681, core__If):
        test = _cdy_t681.test
        then = _cdy_t681.then
        other = _cdy_t681.other
        return (elaborate__needs_elab(test, info) or elaborate__needs_elab(then, info) or elaborate__needs_elab(other, info))
    elif isinstance(_cdy_t681, core__Do):
        body = _cdy_t681.body
        return cdy_rt.primitives.list_any((lambda _cdy_x_175: elaborate__needs_elab(_cdy_x_175, info)), body)
    elif isinstance(_cdy_t681, core__Lambda):
        _cdy_body_176 = _cdy_t681.body
        return elaborate__needs_elab(_cdy_body_176, info)
    elif isinstance(_cdy_t681, core__Tuple):
        items = _cdy_t681.items
        return cdy_rt.primitives.list_any((lambda _cdy_x_178: elaborate__needs_elab(_cdy_x_178, info)), items)
    elif isinstance(_cdy_t681, core__ListOf):
        _cdy_items_179 = _cdy_t681.items
        return cdy_rt.primitives.list_any((lambda _cdy_x_180: elaborate__needs_elab(_cdy_x_180, info)), _cdy_items_179)
    elif isinstance(_cdy_t681, core__Field):
        obj = _cdy_t681.obj
        return elaborate__needs_elab(obj, info)
    elif isinstance(_cdy_t681, core__Assoc):
        _cdy_obj_182 = _cdy_t681.obj
        fields = _cdy_t681.fields
        _cdy_t684 = elaborate__needs_elab(_cdy_obj_182, info)
        if (not _cdy_t684):
            def _cdy_t683(f: tuple[str, core__Expr]) -> bool:
                _cdy_t682 = f
                _n = _cdy_t682[0]
                v = _cdy_t682[1]
                return elaborate__needs_elab(v, info)
            _cdy_t684 = cdy_rt.primitives.list_any(_cdy_t683, fields)
        return _cdy_t684
    elif isinstance(_cdy_t681, core__MatchE):
        subject = _cdy_t681.subject
        clauses = _cdy_t681.clauses
        default = _cdy_t681.default
        return (elaborate__needs_elab(subject, info) or cdy_rt.primitives.list_any((lambda c: elaborate__needs_elab(c.body, info)), clauses) or cdy_rt.primitives.list_any((lambda _cdy_x_191: elaborate__needs_elab(_cdy_x_191, info)), default))
    elif isinstance(_cdy_t681, core__The):
        x = _cdy_t681.expr
        return elaborate__needs_elab(x, info)
    elif isinstance(_cdy_t681, core__Prim):
        _cdy_name_193 = _cdy_t681.name
        return cdy_rt.primitives.list_contains(_cdy_name_193, ('zero', 'one'))
    else:
        return False

def elaborate__given_dicts(p: core__Pred, d: core__Expr, acc: cdy_rt.kernel.Table[str, core__Expr], pos: form__Pos, info: elaborate__Info) -> cdy_rt.kernel.Table[str, core__Expr]:
    key = (p.iface + ' ' + check__tvar_name(p.t))
    rs = cdy_rt.kernel.table_at(info.ifaces, p.iface).requires
    def _cdy_t685(a: cdy_rt.kernel.Table[str, core__Expr], r: core__Pred) -> cdy_rt.kernel.Table[str, core__Expr]:
        rp = core__Pred(r.iface, p.t)
        return elaborate__given_dicts(rp, core__Field(d, elaborate__requires_field(r.iface), pos, elaborate__dict_type(r.iface, p.t, info)), a, pos, info)
    return cdy_rt.primitives.list_fold(_cdy_t685, (acc if cdy_rt.kernel.table_has(acc, key) else cdy_rt.kernel.table_set(acc, key, d)), rs)

def elaborate__with_dicts(t: core__CType, dicts: tuple[core__CType, ...]) -> core__CType:
    _cdy_t686: object = t
    if isinstance(_cdy_t686, core__TFn):
        ps = _cdy_t686.params
        r = _cdy_t686.ret
        return core__TFn((dicts + ps), r)
    else:
        return t

def elaborate__elab(e: core__Expr, dicts: cdy_rt.kernel.Table[str, core__Expr], info: elaborate__Info) -> core__Expr:
    go: _cdy_Callable[[core__Expr], core__Expr] = (lambda _cdy_x_211: elaborate__elab(_cdy_x_211, dicts, info))
    _cdy_t687: object = e
    if isinstance(_cdy_t687, core__Global):
        m = _cdy_t687.module
        name = _cdy_t687.name
        pos = _cdy_t687.pos
        t = _cdy_t687.t
        key = core__global_key(m, name)
        if cdy_rt.kernel.table_has(info.ops, key):
            return elaborate__op_use(key, pos, t, dicts, info)
        elif elaborate__is_constrained(key, info):
            _cdy_t688: object = t
            if isinstance(_cdy_t688, core__TFn):
                ps = _cdy_t688.params
                r = _cdy_t688.ret
                params = cdy_rt.primitives.list_map((lambda i: core__Local(('arg' + str(i)), cdy_rt.primitives.int_add(elaborate__ARG_IDS, i), pos, cdy_rt.primitives.at(ps, i))), cdy_rt.primitives.list_range(0, len(ps)))
                return core__Lambda(params, elaborate__constrained_call(key, m, name, pos, t, params, dicts, info), pos, t)
            else:
                return e
        else:
            return e
    elif isinstance(_cdy_t687, core__Prim):
        _cdy_name_222 = _cdy_t687.name
        _cdy_pos_223 = _cdy_t687.pos
        _cdy_t_224 = _cdy_t687.t
        if cdy_rt.primitives.list_contains(_cdy_name_222, ('zero', 'one')):
            return elaborate__number_value(_cdy_name_222, _cdy_pos_223, _cdy_t_224, dicts)
        else:
            d = elaborate__generic_op_dict(_cdy_name_222, _cdy_t_224, dicts)
            _cdy_t689 = d
            if isinstance(_cdy_t689, prelude__Some):
                dict_: core__Expr = _cdy_t689.v
                return core__Field(dict_, cdy_rt.kernel.table_at(elaborate__NUMBER_OPS, _cdy_name_222), _cdy_pos_223, _cdy_t_224)
            elif isinstance(_cdy_t689, prelude__None):
                return e
    elif isinstance(_cdy_t687, core__Call):
        callee = _cdy_t687.callee
        args = _cdy_t687.args
        _cdy_pos_229 = _cdy_t687.pos
        _cdy_t_230 = _cdy_t687.t
        _cdy_t690: object = callee
        if isinstance(_cdy_t690, core__Global):
            _cdy_m_231 = _cdy_t690.module
            _cdy_name_232 = _cdy_t690.name
            cpos = _cdy_t690.pos
            ct = _cdy_t690.t
            if (elaborate__is_constrained(core__global_key(_cdy_m_231, _cdy_name_232), info) and (not cdy_rt.kernel.table_has(info.ops, core__global_key(_cdy_m_231, _cdy_name_232)))):
                return elaborate__constrained_call(core__global_key(_cdy_m_231, _cdy_name_232), _cdy_m_231, _cdy_name_232, cpos, ct, cdy_rt.primitives.list_map(go, args), dicts, info)
            else:
                return core__Call(go(callee), cdy_rt.primitives.list_map(go, args), _cdy_pos_229, _cdy_t_230)
        elif isinstance(_cdy_t690, core__Prim):
            _cdy_name_235 = _cdy_t690.name
            _cdy_cpos_236 = _cdy_t690.pos
            _cdy_ct_237 = _cdy_t690.t
            _cdy_t691 = elaborate__generic_op_dict(_cdy_name_235, _cdy_ct_237, dicts)
            if isinstance(_cdy_t691, prelude__Some):
                _cdy_dict__238: core__Expr = _cdy_t691.v
                f = core__Field(_cdy_dict__238, cdy_rt.kernel.table_at(elaborate__NUMBER_OPS, _cdy_name_235), _cdy_cpos_236, elaborate__binary_type(_cdy_ct_237))
                xs = cdy_rt.primitives.list_map(go, args)
                return cdy_rt.primitives.list_fold((lambda acc, _cdy_x_242: core__Call(f, (acc, _cdy_x_242), _cdy_pos_229, _cdy_t_230)), cdy_rt.primitives.at(xs, 0), prelude__rest(xs))
            elif isinstance(_cdy_t691, prelude__None):
                return core__Call(go(callee), cdy_rt.primitives.list_map(go, args), _cdy_pos_229, _cdy_t_230)
        else:
            return core__Call(go(callee), cdy_rt.primitives.list_map(go, args), _cdy_pos_229, _cdy_t_230)
    elif isinstance(_cdy_t687, core__If):
        test = _cdy_t687.test
        then = _cdy_t687.then
        other = _cdy_t687.other
        _cdy_pos_246 = _cdy_t687.pos
        _cdy_t_247 = _cdy_t687.t
        return core__If(go(test), go(then), go(other), _cdy_pos_246, _cdy_t_247)
    elif isinstance(_cdy_t687, core__Do):
        body = _cdy_t687.body
        _cdy_pos_249 = _cdy_t687.pos
        _cdy_t_250 = _cdy_t687.t
        return core__Do(cdy_rt.primitives.list_map(go, body), _cdy_pos_249, _cdy_t_250)
    elif isinstance(_cdy_t687, core__Lambda):
        _cdy_params_251 = _cdy_t687.params
        _cdy_body_252 = _cdy_t687.body
        _cdy_pos_253 = _cdy_t687.pos
        _cdy_t_254 = _cdy_t687.t
        return core__Lambda(_cdy_params_251, go(_cdy_body_252), _cdy_pos_253, _cdy_t_254)
    elif isinstance(_cdy_t687, core__Tuple):
        items = _cdy_t687.items
        _cdy_pos_256 = _cdy_t687.pos
        _cdy_t_257 = _cdy_t687.t
        return core__Tuple(cdy_rt.primitives.list_map(go, items), _cdy_pos_256, _cdy_t_257)
    elif isinstance(_cdy_t687, core__ListOf):
        _cdy_items_258 = _cdy_t687.items
        _cdy_pos_259 = _cdy_t687.pos
        _cdy_t_260 = _cdy_t687.t
        return core__ListOf(cdy_rt.primitives.list_map(go, _cdy_items_258), _cdy_pos_259, _cdy_t_260)
    elif isinstance(_cdy_t687, core__Field):
        obj = _cdy_t687.obj
        field = _cdy_t687.field
        _cdy_pos_263 = _cdy_t687.pos
        _cdy_t_264 = _cdy_t687.t
        return core__Field(go(obj), field, _cdy_pos_263, _cdy_t_264)
    elif isinstance(_cdy_t687, core__Assoc):
        _cdy_obj_265 = _cdy_t687.obj
        fields = _cdy_t687.fields
        _cdy_pos_267 = _cdy_t687.pos
        _cdy_t_268 = _cdy_t687.t
        _cdy_t694 = go(_cdy_obj_265)
        def _cdy_t693(_cdy_f_269: tuple[str, core__Expr]) -> tuple[str, core__Expr]:
            _cdy_t692 = _cdy_f_269
            n = _cdy_t692[0]
            v = _cdy_t692[1]
            return (n, go(v))
        return core__Assoc(_cdy_t694, cdy_rt.primitives.list_map(_cdy_t693, fields), _cdy_pos_267, _cdy_t_268)
    elif isinstance(_cdy_t687, core__MatchE):
        subject = _cdy_t687.subject
        clauses = _cdy_t687.clauses
        default = _cdy_t687.default
        _cdy_pos_275 = _cdy_t687.pos
        _cdy_t_276 = _cdy_t687.t
        return core__MatchE(go(subject), cdy_rt.primitives.list_map((lambda c: core__Clause(c.pat, go(c.body))), clauses), cdy_rt.primitives.list_map(go, default), _cdy_pos_275, _cdy_t_276)
    elif isinstance(_cdy_t687, core__The):
        ty = _cdy_t687.type_
        x = _cdy_t687.expr
        _cdy_pos_280 = _cdy_t687.pos
        _cdy_t_281 = _cdy_t687.t
        return core__The(ty, go(x), _cdy_pos_280, _cdy_t_281)
    else:
        return e

def elaborate__op_use(key: str, pos: form__Pos, t: core__CType, dicts: cdy_rt.kernel.Table[str, core__Expr], info: elaborate__Info) -> core__Expr:
    _cdy_t695 = cdy_rt.kernel.table_at(info.ops, key)
    iface = _cdy_t695[0]
    op = _cdy_t695[1]
    pred = cdy_rt.primitives.at(cdy_rt.kernel.table_at(info.wheres, key), 0)
    vars_ = elaborate__match_type(cdy_rt.kernel.table_at(info.types, key), t, elaborate__NO_TYPES)
    at_t = check__put_vars(pred.t, vars_)
    d = elaborate__dict_for(iface, at_t, dicts, pos, info)
    _cdy_t696: object = d
    if isinstance(_cdy_t696, core__Global):
        m = _cdy_t696.module
        name = _cdy_t696.name
        return core__Global(m, (name + '__' + op), pos, t)
    else:
        return core__Field(d, op, pos, t)

def elaborate__constrained_call(key: str, m: str, name: str, pos: form__Pos, t: core__CType, args: tuple[core__Expr, ...], dicts: cdy_rt.kernel.Table[str, core__Expr], info: elaborate__Info) -> core__Expr:
    scheme = cdy_rt.kernel.table_at(info.types, key)
    vars_ = elaborate__match_type(scheme, t, elaborate__NO_TYPES)
    users = (cdy_rt.primitives.list_map((lambda p: elaborate__dict_for(p.iface, check__put_vars(p.t, vars_), dicts, pos, info)), cdy_rt.kernel.table_at(info.wheres, key)) if cdy_rt.kernel.table_has(info.wheres, key) else elaborate__NO_EXPRS)
    numbers = cdy_rt.primitives.list_map((lambda v: elaborate__number_dict(core__constraint_of(v), check__put_vars(core__TVar(v), vars_), dicts, pos)), elaborate__numeric_vars(scheme))
    ds = (users + numbers)
    _cdy_t698: object = t
    if isinstance(_cdy_t698, core__TFn):
        r = _cdy_t698.ret
        _cdy_t697 = r
    else:
        _cdy_t697 = core__ANY
    ret = _cdy_t697
    return core__Call(core__Global(m, name, pos, elaborate__with_dicts(t, cdy_rt.primitives.list_map(elaborate__expr_type, ds))), (ds + args), pos, ret)
elaborate__NUMBER_IFACES: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.table_from(tuple((('number', 'Number'), ('integer', 'Integer'), ('float', 'Floating'))))
elaborate__NUMBER_OPS: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.table_from(tuple((('+', 'add'), ('-', 'sub'), ('*', 'mul'), ('quot', 'quot'), ('mod', 'mod'), ('/', 'div'))))
elaborate__NO_EXPRS: tuple[core__Expr, ...] = ()

def elaborate__number_ops(c: str) -> tuple[str, ...]:
    if (c == 'integer'):
        return ('+', '-', '*', 'quot', 'mod')
    elif (c == 'float'):
        return ('+', '-', '*', '/')
    else:
        return ('+', '-', '*')

def elaborate__number_types(c: str) -> tuple[str, ...]:
    if (c == 'integer'):
        return ('Int', 'Long', 'Byte')
    elif (c == 'float'):
        return ('Float', 'Double')
    else:
        return ('Int', 'Long', 'Byte', 'Float', 'Double')

def elaborate__number_iface(v: str) -> str:
    return cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, core__constraint_of(v))

def elaborate__number_dict_type(c: str, t: core__CType) -> core__CType:
    return core__TCon('', ('iface__' + cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c)), (t,))

def elaborate__numeric_vars(t: core__CType) -> tuple[str, ...]:
    return cdy_rt.primitives.list_filter((lambda v: cdy_rt.kernel.table_has(elaborate__NUMBER_IFACES, core__constraint_of(v))), core__type_var_names(t))

def elaborate__has_numeric_vars(top: core__Top) -> bool:
    _cdy_t699: object = top
    if isinstance(_cdy_t699, core__TDefn):
        t = _cdy_t699.t
        return (len(elaborate__numeric_vars(t)) > 0)
    else:
        return False

def elaborate__is_constrained(key: str, info: elaborate__Info) -> bool:
    return (cdy_rt.kernel.table_has(info.wheres, key) or (cdy_rt.kernel.table_has(info.types, key) and (len(elaborate__numeric_vars(cdy_rt.kernel.table_at(info.types, key))) > 0)))

def elaborate__number_record(c: str) -> core__Top:
    a = core__TVar('a')
    return core__TDeft('', ('iface__' + cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c)), ('a',), (cdy_rt.primitives.list_map((lambda op: (cdy_rt.kernel.table_at(elaborate__NUMBER_OPS, op), core__TFn((a, a), a))), elaborate__number_ops(c)) + (('zero', a), ('one', a))))

def elaborate__number_instance(c: str, t: core__CType, tname: str) -> core__Top:
    rec = elaborate__number_dict_type(c, t)
    args = (cdy_rt.primitives.list_map((lambda op: core__Prim(op, form__NOWHERE, core__TFn((t, t), t))), elaborate__number_ops(c)) + (core__Lit(elaborate__number_lit(tname, 0), t), core__Lit(elaborate__number_lit(tname, 1), t)))
    ctor = core__Global('', ('iface__' + cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c)), form__NOWHERE, core__TFn(cdy_rt.primitives.list_map(elaborate__expr_type, args), rec))
    return core__TDef('', ('inst__' + cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c) + '__' + tname), core__Call(ctor, args, form__NOWHERE, rec), rec, form__NOWHERE)

def elaborate__number_lit(tname: str, n: int) -> form__Form:
    if (tname == 'Long'):
        return form__LongLit(cdy_rt.primitives.num_to_long(n), form__NOWHERE)
    elif (tname == 'Byte'):
        return form__ByteLit(cdy_rt.primitives.num_to_byte(n), form__NOWHERE)
    elif (tname == 'Float'):
        return form__FloatLit(cdy_rt.primitives.num_to_float(n), form__NOWHERE)
    elif (tname == 'Double'):
        return form__DoubleLit(cdy_rt.primitives.num_to_double(n), form__NOWHERE)
    else:
        return form__IntLit(n, form__NOWHERE)

def elaborate__number_dict(c: str, t: core__CType, dicts: cdy_rt.kernel.Table[str, core__Expr], pos: form__Pos) -> core__Expr:
    iface = cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c)
    _cdy_t700: object = t
    if isinstance(_cdy_t700, core__TCon):
        m = _cdy_t700.module
        n = _cdy_t700.name
        if ((m == core__SYSTEM) and cdy_rt.primitives.list_contains(n, elaborate__number_types(c))):
            return core__Global('', ('inst__' + iface + '__' + n), pos, elaborate__number_dict_type(c, t))
        else:
            return core__Global('', ('inst__' + iface + '__Any'), pos, elaborate__number_dict_type(c, core__ANY))
    elif isinstance(_cdy_t700, core__TVar):
        v = _cdy_t700.name
        key = ('num ' + v)
        if cdy_rt.kernel.table_has(dicts, key):
            d = cdy_rt.kernel.table_at(dicts, key)
            own = core__constraint_of(v)
            if (own == c):
                return d
            else:
                return elaborate__number_view(c, own, d, t, pos)
        else:
            return core__Global('', ('inst__' + iface + '__Any'), pos, elaborate__number_dict_type(c, core__ANY))
    else:
        return core__Global('', ('inst__' + iface + '__Any'), pos, elaborate__number_dict_type(c, core__ANY))

def elaborate__number_view(c: str, own: str, d: core__Expr, t: core__CType, pos: form__Pos) -> core__Expr:
    rec = elaborate__number_dict_type(c, t)
    fields = (cdy_rt.primitives.list_map((lambda op: core__Field(d, cdy_rt.kernel.table_at(elaborate__NUMBER_OPS, op), pos, core__TFn((t, t), t))), elaborate__number_ops(c)) + (core__Field(d, 'zero', pos, t), core__Field(d, 'one', pos, t)))
    ctor = core__Global('', ('iface__' + cdy_rt.kernel.table_at(elaborate__NUMBER_IFACES, c)), pos, core__TFn(cdy_rt.primitives.list_map(elaborate__expr_type, fields), rec))
    return core__Call(ctor, fields, pos, rec)

def elaborate__generic_op_dict(name: str, t: core__CType, dicts: cdy_rt.kernel.Table[str, core__Expr]) -> prelude__Maybe[core__Expr]:
    if (not cdy_rt.kernel.table_has(elaborate__NUMBER_OPS, name)):
        return prelude__None()
    else:
        _cdy_t701: object = t
        if isinstance(_cdy_t701, core__TFn):
            ps = _cdy_t701.params
            _cdy_t702: object = (cdy_rt.primitives.at(ps, 0) if (len(ps) > 0) else core__ANY)
            if isinstance(_cdy_t702, core__TVar):
                v = _cdy_t702.name
                if cdy_rt.kernel.table_has(dicts, ('num ' + v)):
                    return prelude__Some(cdy_rt.kernel.table_at(dicts, ('num ' + v)))
                else:
                    return prelude__None()
            else:
                return prelude__None()
        else:
            return prelude__None()

def elaborate__number_value(name: str, pos: form__Pos, t: core__CType, dicts: cdy_rt.kernel.Table[str, core__Expr]) -> core__Expr:
    n = (0 if (name == 'zero') else 1)
    _cdy_t703: object = t
    if isinstance(_cdy_t703, core__TCon):
        tn = _cdy_t703.name
        return core__Lit(elaborate__number_lit(tn, n), t)
    elif isinstance(_cdy_t703, core__TVar):
        v = _cdy_t703.name
        if cdy_rt.kernel.table_has(dicts, ('num ' + v)):
            return core__Field(cdy_rt.kernel.table_at(dicts, ('num ' + v)), name, pos, t)
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + name + ': the number type it is used at is never known'))
    else:
        return core__Lit(elaborate__number_lit('Int', n), t)

def elaborate__binary_type(t: core__CType) -> core__CType:
    _cdy_t704: object = t
    if isinstance(_cdy_t704, core__TFn):
        ps = _cdy_t704.params
        r = _cdy_t704.ret
        return core__TFn((cdy_rt.primitives.at(ps, 0), cdy_rt.primitives.at(ps, 0)), r)
    else:
        return t

def elaborate__match_type(scheme: core__CType, t: core__CType, vars_: cdy_rt.kernel.Table[str, core__CType]) -> cdy_rt.kernel.Table[str, core__CType]:
    _cdy_t705: object = scheme
    if isinstance(_cdy_t705, core__TVar):
        v = _cdy_t705.name
        if cdy_rt.kernel.table_has(vars_, v):
            return vars_
        else:
            return cdy_rt.kernel.table_set(vars_, v, t)
    elif isinstance(_cdy_t705, core__TCon):
        args = _cdy_t705.args
        _cdy_t706: object = t
        if isinstance(_cdy_t706, core__TCon):
            targs = _cdy_t706.args
            if (len(args) == len(targs)):
                return cdy_rt.primitives.list_fold((lambda acc, i: elaborate__match_type(cdy_rt.primitives.at(args, i), cdy_rt.primitives.at(targs, i), acc)), vars_, cdy_rt.primitives.list_range(0, len(args)))
            else:
                return vars_
        else:
            return vars_
    else:
        assert isinstance(_cdy_t705, core__TFn)
        ps = _cdy_t705.params
        r = _cdy_t705.ret
        _cdy_t707: object = t
        if isinstance(_cdy_t707, core__TFn):
            tps = _cdy_t707.params
            tr = _cdy_t707.ret
            if (len(ps) == len(tps)):
                return elaborate__match_type(r, tr, cdy_rt.primitives.list_fold((lambda acc, i: elaborate__match_type(cdy_rt.primitives.at(ps, i), cdy_rt.primitives.at(tps, i), acc)), vars_, cdy_rt.primitives.list_range(0, len(ps))))
            else:
                return vars_
        else:
            return vars_
elaborate__NUMBER_TOPS: tuple[core__Top, ...] = (cdy_rt.primitives.list_map(elaborate__number_record, ('number', 'integer', 'float')) + cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda c: (cdy_rt.primitives.list_map((lambda n: elaborate__number_instance(c, core__TCon(core__SYSTEM, n, ()), n)), elaborate__number_types(c)) + (elaborate__number_instance(c, core__ANY, 'Any'),))), ('number', 'integer', 'float'))))

def math__abs[a: (int, float)](dict_Number_a: iface__Number[a], x: a) -> a:
    if (x == dict_Number_a.zero):
        return dict_Number_a.zero
    elif (x < dict_Number_a.zero):
        return dict_Number_a.sub(dict_Number_a.zero, x)
    else:
        return x

def math__min[a: (int, float, str)](a: a, b: a) -> a:
    if (b < a):
        return b
    else:
        return a

def math__max[a: (int, float, str)](a: a, b: a) -> a:
    if (b > a):
        return b
    else:
        return a

class interp__VInt(_cdy_NamedTuple):
    n: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VInt, 'VInt', (), ('Int',))

class interp__VLong(_cdy_NamedTuple):
    n: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VLong, 'VLong', (), ('Long',))

class interp__VByte(_cdy_NamedTuple):
    n: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VByte, 'VByte', (), ('Byte',))

class interp__VFloat(_cdy_NamedTuple):
    x: float
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VFloat, 'VFloat', (), ('Float',))

class interp__VDouble(_cdy_NamedTuple):
    x: float
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VDouble, 'VDouble', (), ('Double',))

class interp__VBool(_cdy_NamedTuple):
    b: bool
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VBool, 'VBool', (), ('Bool',))

class interp__VChar(_cdy_NamedTuple):
    c: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VChar, 'VChar', (), ('Char',))

class interp__VStr(_cdy_NamedTuple):
    s: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VStr, 'VStr', (), ('String',))

class interp__VUnit(_cdy_NamedTuple):
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VUnit, 'VUnit', (), ())

class interp__VList(_cdy_NamedTuple):
    items: tuple[interp__Value, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VList, 'VList', (), (('List', 'interp.Value'),))

class interp__VTup(_cdy_NamedTuple):
    items: tuple[interp__Value, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VTup, 'VTup', (), (('List', 'interp.Value'),))

class interp__VMap(_cdy_NamedTuple):
    m: _cdy_Mapping[interp__Value, interp__Value]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VMap, 'VMap', (), (('Map', 'interp.Value', 'interp.Value'),))

class interp__VRec(_cdy_NamedTuple):
    module: str
    name: str
    fields: tuple[tuple[str, interp__Value], ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VRec, 'VRec', (), ('String', 'String', ('List', ('Tup', 'String', 'interp.Value'))))

class interp__VFn(_cdy_NamedTuple):
    params: tuple[core__Expr, ...]
    body: core__Expr
    env: _cdy_Mapping[int, interp__Value]
    name: str
    rest: bool
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VFn, 'VFn', (), (('List', 'core.Expr'), 'core.Expr', ('Map', 'Int', 'interp.Value'), 'String', 'Bool'))

class interp__VCtor(_cdy_NamedTuple):
    module: str
    name: str
    fields: tuple[str, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VCtor, 'VCtor', (), ('String', 'String', ('List', 'String')))

class interp__VPrim(_cdy_NamedTuple):
    key: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__VPrim, 'VPrim', (), ('String',))
type interp__Value = interp__VInt | interp__VLong | interp__VByte | interp__VFloat | interp__VDouble | interp__VBool | interp__VChar | interp__VStr | interp__VUnit | interp__VList | interp__VTup | interp__VMap | interp__VRec | interp__VFn | interp__VCtor | interp__VPrim

class interp__Ctx(_cdy_NamedTuple):
    globals_: _cdy_Mapping[str, interp__Value]
    builtins: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__Ctx, 'Ctx', (), (('Map', 'String', 'interp.Value'), ('Map', 'String', 'Fn')))

def interp__interpret(tops: tuple[core__Top, ...], top: str, args: tuple[str, ...], builtins: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]]) -> int:
    cx = interp__load_tops(tops, builtins)
    if core__has_main(tops, top):
        _cdy_t708: object = interp__apply(cx, interp__global(cx, top, 'main'), (interp__VList(cdy_rt.primitives.list_map((lambda a: interp__VStr(a)), args)),))
        if isinstance(_cdy_t708, interp__VInt):
            n = _cdy_t708.n
            return n
        else:
            return cdy_rt.primitives.fail('internal error: interp: main gave no Int')
    else:
        return 0

def interp__load_tops(tops: tuple[core__Top, ...], builtins: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]]) -> interp__Ctx:
    return cdy_rt.primitives.list_fold(interp__run_top, interp__Ctx({}, builtins), tops)

def interp__call_global(cx: interp__Ctx, key: str, args: tuple[interp__Value, ...]) -> interp__Value:
    return interp__apply(cx, cdy_rt.primitives.map_get(cx.globals_, key, 'String'), args)

def interp__run_top(cx: interp__Ctx, t: core__Top) -> interp__Ctx:
    _cdy_t709: object = t
    if isinstance(_cdy_t709, core__TDeft):
        module = _cdy_t709.module
        name = _cdy_t709.name
        fields = _cdy_t709.fields
        return interp__define(cx, module, name, interp__constructor(module, name, fields))
    elif isinstance(_cdy_t709, core__TDeftSum):
        _cdy_module_17 = _cdy_t709.module
        variants = _cdy_t709.variants
        return cdy_rt.primitives.list_fold((lambda c, v: interp__define(c, _cdy_module_17, v.name, interp__constructor(_cdy_module_17, v.name, v.fields))), cx, variants)
    elif isinstance(_cdy_t709, core__TDef):
        _cdy_module_21 = _cdy_t709.module
        _cdy_name_22 = _cdy_t709.name
        init = _cdy_t709.init
        return interp__define(cx, _cdy_module_21, _cdy_name_22, interp__eval(cx, {}, init))
    elif isinstance(_cdy_t709, core__TDefn):
        _cdy_module_24 = _cdy_t709.module
        _cdy_name_25 = _cdy_t709.name
        params = _cdy_t709.params
        body = _cdy_t709.body
        ty = _cdy_t709.t
        return interp__define(cx, _cdy_module_24, _cdy_name_25, interp__VFn(params, body, {}, core__global_key(_cdy_module_24, _cdy_name_25), core__is_variadic(ty)))
    elif isinstance(_cdy_t709, core__TExpr):
        expr = _cdy_t709.expr
        interp__eval(cx, {}, expr)
        return cx
    else:
        return cx

def interp__define(cx: interp__Ctx, module: str, name: str, v: interp__Value) -> interp__Ctx:
    return cx._replace(globals_=cdy_rt.primitives.map_set(cx.globals_, core__global_key(module, name), v))

def interp__constructor(module: str, name: str, fields: tuple[tuple[str, core__CType], ...]) -> interp__Value:
    def _cdy_t711(f: tuple[str, core__CType]) -> str:
        _cdy_t710 = f
        field = _cdy_t710[0]
        _t = _cdy_t710[1]
        return field
    return interp__VCtor(module, name, cdy_rt.primitives.list_map(_cdy_t711, fields))

def interp__global(cx: interp__Ctx, module: str, name: str) -> interp__Value:
    key = core__global_key(module, name)
    if cdy_rt.primitives.map_has(cx.globals_, key):
        return cdy_rt.primitives.map_get(cx.globals_, key, 'String')
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + key + " isn't defined yet"))

def interp__eval(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], e: core__Expr) -> interp__Value:
    _cdy_t712: object = e
    if isinstance(_cdy_t712, core__Lit):
        form = _cdy_t712.form
        return interp__literal(form)
    elif isinstance(_cdy_t712, core__Local):
        id_ = _cdy_t712.id_
        return cdy_rt.primitives.map_get(env, id_, 'Int')
    elif isinstance(_cdy_t712, core__Global):
        module = _cdy_t712.module
        name = _cdy_t712.name
        return interp__global(cx, module, name)
    elif isinstance(_cdy_t712, core__Prim):
        _cdy_name_51 = _cdy_t712.name
        return interp__prim_value(_cdy_name_51)
    elif isinstance(_cdy_t712, core__Call):
        callee = _cdy_t712.callee
        args = _cdy_t712.args
        return interp__eval_call(cx, env, callee, args)
    elif isinstance(_cdy_t712, core__If):
        test = _cdy_t712.test
        then = _cdy_t712.then
        other = _cdy_t712.other
        if interp__truth(interp__eval(cx, env, test)):
            return interp__eval(cx, env, then)
        else:
            return interp__eval(cx, env, other)
    elif isinstance(_cdy_t712, core__Do):
        body = _cdy_t712.body
        vals = cdy_rt.primitives.list_map((lambda _cdy_x_58: interp__eval(cx, env, _cdy_x_58)), body)
        return cdy_rt.primitives.at(vals, cdy_rt.primitives.int_sub(len(vals), 1))
    elif isinstance(_cdy_t712, core__Lambda):
        params = _cdy_t712.params
        _cdy_body_61 = _cdy_t712.body
        t = _cdy_t712.t
        return interp__VFn(params, _cdy_body_61, env, '', core__is_variadic(t))
    elif isinstance(_cdy_t712, core__The):
        x = _cdy_t712.expr
        return interp__eval(cx, env, x)
    elif isinstance(_cdy_t712, core__Tuple):
        items = _cdy_t712.items
        return interp__VTup(cdy_rt.primitives.list_map((lambda _cdy_x_65: interp__eval(cx, env, _cdy_x_65)), items))
    elif isinstance(_cdy_t712, core__ListOf):
        _cdy_items_66 = _cdy_t712.items
        return interp__VList(cdy_rt.primitives.list_map((lambda _cdy_x_67: interp__eval(cx, env, _cdy_x_67)), _cdy_items_66))
    elif isinstance(_cdy_t712, core__Field):
        obj = _cdy_t712.obj
        field = _cdy_t712.field
        return interp__field_of(interp__eval(cx, env, obj), field)
    elif isinstance(_cdy_t712, core__Assoc):
        _cdy_obj_70 = _cdy_t712.obj
        fields = _cdy_t712.fields
        def _cdy_t714(v: interp__Value, f: tuple[str, core__Expr]) -> interp__Value:
            _cdy_t713 = f
            _cdy_name_74 = _cdy_t713[0]
            _cdy_x_75 = _cdy_t713[1]
            return interp__with_field(v, _cdy_name_74, interp__eval(cx, env, _cdy_x_75))
        return cdy_rt.primitives.list_fold(_cdy_t714, interp__eval(cx, env, _cdy_obj_70), fields)
    elif isinstance(_cdy_t712, core__MatchE):
        subject = _cdy_t712.subject
        clauses = _cdy_t712.clauses
        default = _cdy_t712.default
        return interp__eval_match(cx, env, interp__eval(cx, env, subject), clauses, default)
    else:
        assert isinstance(_cdy_t712, core__Temp)
        return cdy_rt.primitives.fail('internal error: interp: a Temp, which only lower makes')

def interp__eval_call(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], callee: core__Expr, args: tuple[core__Expr, ...]) -> interp__Value:
    if interp__is_prim(callee, 'and'):
        return interp__VBool(interp__all_true(cx, env, args, 0))
    elif interp__is_prim(callee, 'or'):
        return interp__VBool(interp__any_true(cx, env, args, 0))
    else:
        vals = cdy_rt.primitives.list_map((lambda a: interp__eval(cx, env, a)), args)
        _cdy_t715: object = callee
        if isinstance(_cdy_t715, core__Lambda):
            params = _cdy_t715.params
            body = _cdy_t715.body
            return interp__eval(cx, interp__bind_params(env, params, vals, False), body)
        else:
            return interp__apply(cx, interp__eval(cx, env, callee), vals)

def interp__is_prim(e: core__Expr, name: str) -> bool:
    _cdy_t716: object = e
    if isinstance(_cdy_t716, core__Prim):
        n = _cdy_t716.name
        return (n == name)
    else:
        return False

def interp__all_true(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], args: tuple[core__Expr, ...], i: int) -> bool:
    while True:
        if (i == len(args)):
            return True
        elif interp__truth(interp__eval(cx, env, cdy_rt.primitives.at(args, i))):
            i = cdy_rt.primitives.int_add(i, 1)
            continue
        else:
            return False

def interp__any_true(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], args: tuple[core__Expr, ...], i: int) -> bool:
    while True:
        if (i == len(args)):
            return False
        elif interp__truth(interp__eval(cx, env, cdy_rt.primitives.at(args, i))):
            return True
        else:
            i = cdy_rt.primitives.int_add(i, 1)
            continue

class interp__Done(_cdy_NamedTuple):
    v: interp__Value
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__Done, 'Done', (), ('interp.Value',))

class interp__Again(_cdy_NamedTuple):
    f: interp__Value
    args: tuple[interp__Value, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(interp__Again, 'Again', (), ('interp.Value', ('List', 'interp.Value')))
type interp__Tail = interp__Done | interp__Again

def interp__apply(cx: interp__Ctx, f: interp__Value, args: tuple[interp__Value, ...]) -> interp__Value:
    while True:
        _cdy_t717: object = f
        if isinstance(_cdy_t717, interp__VFn):
            params = _cdy_t717.params
            body = _cdy_t717.body
            env = _cdy_t717.env
            rest = _cdy_t717.rest
            _cdy_t718: object = interp__eval_tail(cx, interp__bind_params(env, params, args, rest), body)
            if isinstance(_cdy_t718, interp__Done):
                v = _cdy_t718.v
                return v
            else:
                assert isinstance(_cdy_t718, interp__Again)
                g = _cdy_t718.f
                more = _cdy_t718.args
                f, args = (g, more)
                continue
        elif isinstance(_cdy_t717, interp__VCtor):
            module = _cdy_t717.module
            name = _cdy_t717.name
            fields = _cdy_t717.fields
            return interp__VRec(module, name, cdy_rt.primitives.list_zip(fields, args))
        elif isinstance(_cdy_t717, interp__VPrim):
            key = _cdy_t717.key
            return interp__call_builtin(cx, key, args)
        else:
            return cdy_rt.primitives.fail("internal error: interp: a call of a value that isn't a function")

def interp__bind_params(env: _cdy_Mapping[int, interp__Value], params: tuple[core__Expr, ...], args: tuple[interp__Value, ...], rest: bool) -> _cdy_Mapping[int, interp__Value]:
    fixed = (cdy_rt.primitives.int_sub(len(params), 1) if rest else len(params))
    def _cdy_t720(m: _cdy_Mapping[int, interp__Value], pv: tuple[core__Expr, interp__Value]) -> _cdy_Mapping[int, interp__Value]:
        _cdy_t719 = pv
        p = _cdy_t719[0]
        v = _cdy_t719[1]
        return cdy_rt.primitives.map_set(m, interp__local_id(p), v)
    bound = cdy_rt.primitives.list_fold(_cdy_t720, env, cdy_rt.primitives.list_zip(cdy_rt.primitives.list_take(fixed, params), args))
    if rest:
        return cdy_rt.primitives.map_set(bound, interp__local_id(cdy_rt.primitives.at(params, fixed)), interp__VList(cdy_rt.primitives.list_drop(fixed, args)))
    else:
        return bound

def interp__local_id(e: core__Expr) -> int:
    _cdy_t721: object = e
    if isinstance(_cdy_t721, core__Local):
        id_ = _cdy_t721.id_
        return id_
    else:
        return cdy_rt.primitives.fail("internal error: interp: a parameter that isn't a Local")

def interp__uninterpreted(tops: tuple[core__Top, ...], table: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]]) -> tuple[str, ...]:
    def _cdy_t723(u: tuple[str, form__Pos]) -> str:
        _cdy_t722 = u
        key = _cdy_t722[0]
        pos = _cdy_t722[1]
        name = cdy_rt.primitives.substring(key, len('translator.'), len(key))
        return (form__pos_text(pos) + name + ": a translator built-in, which runs only on the translator's host, not on the interpreter")
    def _cdy_t725(u: tuple[str, form__Pos]) -> bool:
        _cdy_t724 = u
        key = _cdy_t724[0]
        _pos = _cdy_t724[1]
        return (cdy_rt.primitives.starts_with(key, 'translator.') and (not cdy_rt.primitives.map_has(table, key)))
    def _cdy_t727(top: core__Top) -> tuple[tuple[str, form__Pos], ...]:
        _cdy_t726: object = top
        if isinstance(_cdy_t726, core__TDef):
            m = _cdy_t726.module
            init = _cdy_t726.init
            if (m == 'translator'):
                return interp__NO_PRIM_USES
            else:
                return interp__prims_of(init, interp__NO_PRIM_USES)
        elif isinstance(_cdy_t726, core__TDefn):
            _cdy_m_136 = _cdy_t726.module
            body = _cdy_t726.body
            if (_cdy_m_136 == 'translator'):
                return interp__NO_PRIM_USES
            else:
                return interp__prims_of(body, interp__NO_PRIM_USES)
        elif isinstance(_cdy_t726, core__TExpr):
            x = _cdy_t726.expr
            return interp__prims_of(x, interp__NO_PRIM_USES)
        else:
            return interp__NO_PRIM_USES
    return cdy_rt.primitives.list_map(_cdy_t723, cdy_rt.primitives.list_filter(_cdy_t725, cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t727, tops))))
interp__NO_PRIM_USES: tuple[tuple[str, form__Pos], ...] = ()

def interp__prims_of(e: core__Expr, acc: tuple[tuple[str, form__Pos], ...]) -> tuple[tuple[str, form__Pos], ...]:
    all_: _cdy_Callable[[tuple[core__Expr, ...], tuple[tuple[str, form__Pos], ...]], tuple[tuple[str, form__Pos], ...]] = (lambda es, a: cdy_rt.primitives.list_fold((lambda a2, _cdy_x_144: interp__prims_of(_cdy_x_144, a2)), a, es))
    _cdy_t728: object = e
    if isinstance(_cdy_t728, core__Prim):
        name = _cdy_t728.name
        pos = _cdy_t728.pos
        return (acc + ((name, pos),))
    elif isinstance(_cdy_t728, core__Call):
        callee = _cdy_t728.callee
        args = _cdy_t728.args
        return all_(args, interp__prims_of(callee, acc))
    elif isinstance(_cdy_t728, core__If):
        test = _cdy_t728.test
        then = _cdy_t728.then
        other = _cdy_t728.other
        return interp__prims_of(other, interp__prims_of(then, interp__prims_of(test, acc)))
    elif isinstance(_cdy_t728, core__Do):
        body = _cdy_t728.body
        return all_(body, acc)
    elif isinstance(_cdy_t728, core__Lambda):
        _cdy_body_154 = _cdy_t728.body
        return interp__prims_of(_cdy_body_154, acc)
    elif isinstance(_cdy_t728, core__Tuple):
        items = _cdy_t728.items
        return all_(items, acc)
    elif isinstance(_cdy_t728, core__ListOf):
        _cdy_items_156 = _cdy_t728.items
        return all_(_cdy_items_156, acc)
    elif isinstance(_cdy_t728, core__Field):
        obj = _cdy_t728.obj
        return interp__prims_of(obj, acc)
    elif isinstance(_cdy_t728, core__Assoc):
        _cdy_obj_158 = _cdy_t728.obj
        fields = _cdy_t728.fields
        def _cdy_t730(f: tuple[str, core__Expr]) -> core__Expr:
            _cdy_t729 = f
            _name = _cdy_t729[0]
            v = _cdy_t729[1]
            return v
        return all_(cdy_rt.primitives.list_map(_cdy_t730, fields), interp__prims_of(_cdy_obj_158, acc))
    elif isinstance(_cdy_t728, core__MatchE):
        subject = _cdy_t728.subject
        clauses = _cdy_t728.clauses
        default = _cdy_t728.default
        return all_(default, all_(cdy_rt.primitives.list_map((lambda c: c.body), clauses), interp__prims_of(subject, acc)))
    elif isinstance(_cdy_t728, core__The):
        x = _cdy_t728.expr
        return interp__prims_of(x, acc)
    else:
        return acc

def interp__call_builtin(cx: interp__Ctx, key: str, args: tuple[interp__Value, ...]) -> interp__Value:
    if cdy_rt.primitives.map_has(cx.builtins, key):
        return cdy_rt.primitives.map_get(cx.builtins, key, 'String')((lambda f, xs: interp__apply(cx, f, xs)), args)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: no built-in ' + key))

def interp__prim_value(name: str) -> interp__Value:
    if (name == 'nil'):
        return interp__VUnit()
    elif (name == 'empty-list'):
        return interp__VList(())
    elif (name == 'map.empty'):
        return interp__VMap({})
    elif (name == 'math.PI'):
        return interp__VDouble(math.pi)
    elif (name == 'math.INF'):
        return interp__VDouble(math.inf)
    elif (name == 'math.NAN'):
        return interp__VDouble(math.nan)
    else:
        return interp__VPrim(name)

def interp__truth(v: interp__Value) -> bool:
    _cdy_t731: object = v
    if isinstance(_cdy_t731, interp__VBool):
        b = _cdy_t731.b
        return b
    else:
        return cdy_rt.primitives.fail("internal error: interp: a test that isn't a Bool")

def interp__literal(form: form__Form) -> interp__Value:
    _cdy_t732: object = form
    if isinstance(_cdy_t732, form__IntLit):
        n = _cdy_t732.val
        return interp__VInt(n)
    elif isinstance(_cdy_t732, form__LongLit):
        _cdy_n_178 = _cdy_t732.val
        return interp__VLong(_cdy_n_178)
    elif isinstance(_cdy_t732, form__ByteLit):
        _cdy_n_179 = _cdy_t732.val
        return interp__VByte(_cdy_n_179)
    elif isinstance(_cdy_t732, form__FloatLit):
        x = _cdy_t732.val
        return interp__VFloat(x)
    elif isinstance(_cdy_t732, form__DoubleLit):
        _cdy_x_181 = _cdy_t732.val
        return interp__VDouble(_cdy_x_181)
    elif isinstance(_cdy_t732, form__BoolLit):
        b = _cdy_t732.val
        return interp__VBool(b)
    elif isinstance(_cdy_t732, form__CharLit):
        c = _cdy_t732.val
        return interp__VChar(c)
    elif isinstance(_cdy_t732, form__Txt):
        s = _cdy_t732.val
        return interp__VStr(s)
    else:
        return cdy_rt.primitives.fail("internal error: interp: a literal that isn't one")

def interp__field_of(v: interp__Value, field: str) -> interp__Value:
    _cdy_t733: object = v
    if isinstance(_cdy_t733, interp__VRec):
        fields = _cdy_t733.fields
        def _cdy_t735(f: tuple[str, interp__Value]) -> bool:
            _cdy_t734 = f
            name = _cdy_t734[0]
            _v = _cdy_t734[1]
            return (name == field)
        i = cdy_rt.primitives.list_find_index(_cdy_t735, fields)
        if (i < 0):
            return cdy_rt.primitives.fail(('internal error: interp: no field ' + field))
        else:
            _cdy_t736 = cdy_rt.primitives.at(fields, i)
            _name = _cdy_t736[0]
            x = _cdy_t736[1]
            return x
    else:
        return cdy_rt.primitives.fail(('internal error: interp: a field ' + field + " of a value that isn't a record"))

def interp__with_field(v: interp__Value, field: str, x: interp__Value) -> interp__Value:
    _cdy_t737: object = v
    if isinstance(_cdy_t737, interp__VRec):
        module = _cdy_t737.module
        name = _cdy_t737.name
        fields = _cdy_t737.fields
        def _cdy_t739(f: tuple[str, interp__Value]) -> tuple[str, interp__Value]:
            _cdy_t738 = f
            n = _cdy_t738[0]
            _v = _cdy_t738[1]
            if (n == field):
                return (n, x)
            else:
                return f
        return interp__VRec(module, name, cdy_rt.primitives.list_map(_cdy_t739, fields))
    else:
        return cdy_rt.primitives.fail(('internal error: interp: assoc ' + field + " on a value that isn't a record"))

def interp__eval_match(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], v: interp__Value, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...]) -> interp__Value:
    _cdy_t740 = interp__choose_clause(env, v, clauses, default)
    inner = _cdy_t740[0]
    body = _cdy_t740[1]
    return interp__eval(cx, inner, body)

def interp__choose_clause(env: _cdy_Mapping[int, interp__Value], v: interp__Value, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...]) -> tuple[_cdy_Mapping[int, interp__Value], core__Expr]:
    i = cdy_rt.primitives.list_find_index((lambda _cdy_c_214: interp__pat_matches(_cdy_c_214.pat, v)), clauses)
    if (i >= 0):
        c = cdy_rt.primitives.at(clauses, i)
        return (interp__pat_bind(env, c.pat, v), c.body)
    elif (len(default) == 1):
        return (env, cdy_rt.primitives.at(default, 0))
    else:
        return cdy_rt.primitives.fail('internal error: interp: no clause matches')

def interp__pat_matches(p: core__Pat, v: interp__Value) -> bool:
    _cdy_t741: object = p
    if isinstance(_cdy_t741, core__PTup):
        items = _cdy_t741.items
        _cdy_t742: object = v
        if isinstance(_cdy_t742, interp__VTup):
            xs = _cdy_t742.items
            return interp__all_match(items, xs)
        else:
            return False
    elif isinstance(_cdy_t741, core__PLit):
        lit = _cdy_t741.lit
        _cdy_t743: object = lit
        if isinstance(_cdy_t743, core__Lit):
            form = _cdy_t743.form
            return interp__same_literal(interp__literal(form), v)
        else:
            return False
    elif isinstance(_cdy_t741, core__PCon):
        module = _cdy_t741.module
        name = _cdy_t741.name
        fields = _cdy_t741.fields
        args = _cdy_t741.args
        _cdy_t744: object = v
        if isinstance(_cdy_t744, interp__VRec):
            m = _cdy_t744.module
            n = _cdy_t744.name
            return ((m == module) and (n == name) and interp__all_match(args, cdy_rt.primitives.list_map((lambda f: interp__field_of(v, f)), fields)))
        else:
            return False
    else:
        return True

def interp__same_literal(lit: interp__Value, v: interp__Value) -> bool:
    _cdy_t745: object = lit
    if isinstance(_cdy_t745, interp__VInt):
        a = _cdy_t745.n
        _cdy_t746: object = v
        if isinstance(_cdy_t746, interp__VInt):
            b = _cdy_t746.n
            return (a == b)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VLong):
        _cdy_a_234 = _cdy_t745.n
        _cdy_t747: object = v
        if isinstance(_cdy_t747, interp__VLong):
            _cdy_b_235 = _cdy_t747.n
            return (_cdy_a_234 == _cdy_b_235)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VByte):
        _cdy_a_236 = _cdy_t745.n
        _cdy_t748: object = v
        if isinstance(_cdy_t748, interp__VByte):
            _cdy_b_237 = _cdy_t748.n
            return (_cdy_a_236 == _cdy_b_237)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VFloat):
        _cdy_a_238 = _cdy_t745.x
        _cdy_t749: object = v
        if isinstance(_cdy_t749, interp__VFloat):
            _cdy_b_239 = _cdy_t749.x
            return (_cdy_a_238 == _cdy_b_239)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VDouble):
        _cdy_a_240 = _cdy_t745.x
        _cdy_t750: object = v
        if isinstance(_cdy_t750, interp__VDouble):
            _cdy_b_241 = _cdy_t750.x
            return (_cdy_a_240 == _cdy_b_241)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VBool):
        _cdy_a_242 = _cdy_t745.b
        _cdy_t751: object = v
        if isinstance(_cdy_t751, interp__VBool):
            _cdy_b_243 = _cdy_t751.b
            return (_cdy_a_242 == _cdy_b_243)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VChar):
        _cdy_a_244 = _cdy_t745.c
        _cdy_t752: object = v
        if isinstance(_cdy_t752, interp__VChar):
            _cdy_b_245 = _cdy_t752.c
            return (_cdy_a_244 == _cdy_b_245)
        else:
            return False
    elif isinstance(_cdy_t745, interp__VStr):
        _cdy_a_246 = _cdy_t745.s
        _cdy_t753: object = v
        if isinstance(_cdy_t753, interp__VStr):
            _cdy_b_247 = _cdy_t753.s
            return (_cdy_a_246 == _cdy_b_247)
        else:
            return False
    else:
        return False

def interp__all_match(ps: tuple[core__Pat, ...], vs: tuple[interp__Value, ...]) -> bool:
    def _cdy_t755(pv: tuple[core__Pat, interp__Value]) -> bool:
        _cdy_t754 = pv
        p = _cdy_t754[0]
        v = _cdy_t754[1]
        return interp__pat_matches(p, v)
    return cdy_rt.primitives.list_all(_cdy_t755, cdy_rt.primitives.list_zip(ps, vs))

def interp__pat_bind(env: _cdy_Mapping[int, interp__Value], p: core__Pat, v: interp__Value) -> _cdy_Mapping[int, interp__Value]:
    _cdy_t756: object = p
    if isinstance(_cdy_t756, core__PBind):
        loc = _cdy_t756.local
        return cdy_rt.primitives.map_set(env, interp__local_id(loc), v)
    elif isinstance(_cdy_t756, core__PTup):
        items = _cdy_t756.items
        _cdy_t757: object = v
        if isinstance(_cdy_t757, interp__VTup):
            xs = _cdy_t757.items
            return interp__bind_all(env, items, xs)
        else:
            return env
    elif isinstance(_cdy_t756, core__PCon):
        fields = _cdy_t756.fields
        args = _cdy_t756.args
        return interp__bind_all(env, args, cdy_rt.primitives.list_map((lambda f: interp__field_of(v, f)), fields))
    else:
        return env

def interp__bind_all(env: _cdy_Mapping[int, interp__Value], ps: tuple[core__Pat, ...], vs: tuple[interp__Value, ...]) -> _cdy_Mapping[int, interp__Value]:
    def _cdy_t759(m: _cdy_Mapping[int, interp__Value], pv: tuple[core__Pat, interp__Value]) -> _cdy_Mapping[int, interp__Value]:
        _cdy_t758 = pv
        p = _cdy_t758[0]
        v = _cdy_t758[1]
        return interp__pat_bind(m, p, v)
    return cdy_rt.primitives.list_fold(_cdy_t759, env, cdy_rt.primitives.list_zip(ps, vs))

def interp__eval_tail(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], e: core__Expr) -> interp__Tail:
    _cdy_t760: object = e
    if isinstance(_cdy_t760, core__Call):
        callee = _cdy_t760.callee
        args = _cdy_t760.args
        if (interp__is_prim(callee, 'and') or interp__is_prim(callee, 'or')):
            return interp__Done(interp__eval(cx, env, e))
        else:
            vals = cdy_rt.primitives.list_map((lambda a: interp__eval(cx, env, a)), args)
            _cdy_t761: object = callee
            if isinstance(_cdy_t761, core__Lambda):
                params = _cdy_t761.params
                body = _cdy_t761.body
                return interp__eval_tail(cx, interp__bind_params(env, params, vals, False), body)
            else:
                return interp__Again(interp__eval(cx, env, callee), vals)
    elif isinstance(_cdy_t760, core__If):
        test = _cdy_t760.test
        then = _cdy_t760.then
        other = _cdy_t760.other
        if interp__truth(interp__eval(cx, env, test)):
            return interp__eval_tail(cx, env, then)
        else:
            return interp__eval_tail(cx, env, other)
    elif isinstance(_cdy_t760, core__Do):
        _cdy_body_281 = _cdy_t760.body
        last = cdy_rt.primitives.int_sub(len(_cdy_body_281), 1)
        cdy_rt.primitives.list_map((lambda x: interp__eval(cx, env, x)), cdy_rt.primitives.list_take(last, _cdy_body_281))
        return interp__eval_tail(cx, env, cdy_rt.primitives.at(_cdy_body_281, last))
    elif isinstance(_cdy_t760, core__MatchE):
        subject = _cdy_t760.subject
        clauses = _cdy_t760.clauses
        default = _cdy_t760.default
        _cdy_t762 = interp__choose_clause(env, interp__eval(cx, env, subject), clauses, default)
        inner = _cdy_t762[0]
        _cdy_body_288 = _cdy_t762[1]
        return interp__eval_tail(cx, inner, _cdy_body_288)
    else:
        return interp__Done(interp__eval(cx, env, e))

def interp__int_of(v: interp__Value) -> int:
    _cdy_t763: object = v
    if isinstance(_cdy_t763, interp__VInt):
        n = _cdy_t763.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected an Int')

def interp__long_of(v: interp__Value) -> int:
    _cdy_t764: object = v
    if isinstance(_cdy_t764, interp__VLong):
        n = _cdy_t764.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Long')

def interp__byte_of(v: interp__Value) -> int:
    _cdy_t765: object = v
    if isinstance(_cdy_t765, interp__VByte):
        n = _cdy_t765.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Byte')

def interp__float_of(v: interp__Value) -> float:
    _cdy_t766: object = v
    if isinstance(_cdy_t766, interp__VFloat):
        x = _cdy_t766.x
        return x
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Float')

def interp__double_of(v: interp__Value) -> float:
    _cdy_t767: object = v
    if isinstance(_cdy_t767, interp__VDouble):
        x = _cdy_t767.x
        return x
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Double')

def interp__str_of(v: interp__Value) -> str:
    _cdy_t768: object = v
    if isinstance(_cdy_t768, interp__VStr):
        s = _cdy_t768.s
        return s
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a String')

def interp__char_of(v: interp__Value) -> str:
    _cdy_t769: object = v
    if isinstance(_cdy_t769, interp__VChar):
        c = _cdy_t769.c
        return c
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Char')

def interp__items_of(v: interp__Value) -> tuple[interp__Value, ...]:
    _cdy_t770: object = v
    if isinstance(_cdy_t770, interp__VList):
        xs = _cdy_t770.items
        return xs
    elif isinstance(_cdy_t770, interp__VTup):
        _cdy_xs_305 = _cdy_t770.items
        return _cdy_xs_305
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a List or a Tup')

def interp__map_of(v: interp__Value) -> _cdy_Mapping[interp__Value, interp__Value]:
    _cdy_t771: object = v
    if isinstance(_cdy_t771, interp__VMap):
        m = _cdy_t771.m
        return m
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Map')

def interp__list_of(v: interp__Value) -> tuple[interp__Value, ...]:
    _cdy_t772: object = v
    if isinstance(_cdy_t772, interp__VList):
        xs = _cdy_t772.items
        return xs
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a List')

def interp_builtins__check_interp_builtins(builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> None:
    declared = cdy_rt.primitives.list_filter((lambda key: interp_builtins__is_interpreted(cdy_rt.kernel.table_at(builtins, key))), tuple(cdy_rt.kernel.table_keys(builtins)))
    missing = cdy_rt.primitives.list_filter((lambda key: (not cdy_rt.primitives.map_has(interp_builtins__BUILTINS, key))), declared)
    extra = cdy_rt.primitives.list_filter((lambda key: (not cdy_rt.primitives.list_contains(key, declared))), cdy_rt.primitives.map_keys(interp_builtins__BUILTINS))
    none = cdy_rt.primitives.join(missing, ', ')
    stray = cdy_rt.primitives.join(extra, ', ')
    if (len(missing) > 0):
        cdy_rt.primitives.fail(('internal error: interp: no built-in for ' + none))
    elif (len(extra) > 0):
        cdy_rt.primitives.fail(('internal error: interp: a built-in nothing declares: ' + stray))

def interp_builtins__is_interpreted(b: core__Builtin) -> bool:
    _cdy_t773: object = b
    if isinstance(_cdy_t773, core__Typed):
        t = _cdy_t773.type_
        m = _cdy_t773.module
        return ((not cdy_rt.primitives.list_contains(m, ('translator', 'seq', 'table'))) and interp_builtins__is_function(t))
    else:
        return False

def interp_builtins__is_function(t: core__CType) -> bool:
    _cdy_t774: object = t
    if isinstance(_cdy_t774, core__TFn):
        return True
    else:
        return False

def interp_builtins__fold_num(op: str, args: tuple[interp__Value, ...]) -> interp__Value:
    def _cdy_t776(a: interp__Value, b: interp__Value) -> interp__Value:
        _cdy_t775: object = a
        if isinstance(_cdy_t775, interp__VInt):
            x = _cdy_t775.n
            return interp__VInt(interp_builtins__int_op(op, x, interp__int_of(b)))
        elif isinstance(_cdy_t775, interp__VLong):
            _cdy_x_18 = _cdy_t775.n
            return interp__VLong(interp_builtins__long_op(op, _cdy_x_18, interp__long_of(b)))
        elif isinstance(_cdy_t775, interp__VByte):
            _cdy_x_19 = _cdy_t775.n
            return interp__VByte(interp_builtins__byte_op(op, _cdy_x_19, interp__byte_of(b)))
        elif isinstance(_cdy_t775, interp__VFloat):
            _cdy_x_20 = _cdy_t775.x
            return interp__VFloat(interp_builtins__float_op(op, _cdy_x_20, interp__float_of(b)))
        elif isinstance(_cdy_t775, interp__VDouble):
            _cdy_x_21 = _cdy_t775.x
            return interp__VDouble(interp_builtins__double_op(op, _cdy_x_21, interp__double_of(b)))
        else:
            return cdy_rt.primitives.fail("internal error: interp: arithmetic on a value that isn't a number")
    return cdy_rt.primitives.list_fold(_cdy_t776, cdy_rt.primitives.at(args, 0), cdy_rt.primitives.list_drop(1, args))

def interp_builtins__int_op(op: str, x: int, y: int) -> int:
    if (op == '+'):
        return cdy_rt.primitives.int_add(x, y)
    elif (op == '-'):
        return cdy_rt.primitives.int_sub(x, y)
    elif (op == '*'):
        return cdy_rt.primitives.int_mul(x, y)
    elif (op == 'quot'):
        return cdy_rt.primitives.int_quot(x, y)
    elif (op == 'mod'):
        return cdy_rt.primitives.mod(x, y)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + op + ' on integers'))

def interp_builtins__long_op(op: str, x: int, y: int) -> int:
    if (op == '+'):
        return cdy_rt.primitives.long_add(x, y)
    elif (op == '-'):
        return cdy_rt.primitives.long_sub(x, y)
    elif (op == '*'):
        return cdy_rt.primitives.long_mul(x, y)
    elif (op == 'quot'):
        return cdy_rt.primitives.long_quot(x, y)
    elif (op == 'mod'):
        return cdy_rt.primitives.mod(x, y)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + op + ' on integers'))

def interp_builtins__byte_op(op: str, x: int, y: int) -> int:
    if (op == '+'):
        return cdy_rt.primitives.byte_add(x, y)
    elif (op == '-'):
        return cdy_rt.primitives.byte_sub(x, y)
    elif (op == '*'):
        return cdy_rt.primitives.byte_mul(x, y)
    elif (op == 'quot'):
        return cdy_rt.primitives.quot(x, y)
    elif (op == 'mod'):
        return cdy_rt.primitives.mod(x, y)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + op + ' on integers'))

def interp_builtins__float_op(op: str, x: float, y: float) -> float:
    if (op == '+'):
        return cdy_rt.primitives.float_add(x, y)
    elif (op == '-'):
        return cdy_rt.primitives.float_sub(x, y)
    elif (op == '*'):
        return cdy_rt.primitives.float_mul(x, y)
    elif (op == '/'):
        return cdy_rt.primitives.float_div(x, y)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + op + ' on floats'))

def interp_builtins__double_op(op: str, x: float, y: float) -> float:
    if (op == '+'):
        return (x + y)
    elif (op == '-'):
        return (x - y)
    elif (op == '*'):
        return (x * y)
    elif (op == '/'):
        return cdy_rt.primitives.double_div(x, y)
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + op + ' on floats'))

def interp_builtins__convert(v: interp__Value, to_integer: _cdy_Callable[[int], interp__Value], to_float: _cdy_Callable[[float], interp__Value]) -> interp__Value:
    _cdy_t777: object = v
    if isinstance(_cdy_t777, interp__VInt):
        n = _cdy_t777.n
        return to_integer(cdy_rt.primitives.num_to_long(n))
    elif isinstance(_cdy_t777, interp__VLong):
        _cdy_n_41 = _cdy_t777.n
        return to_integer(_cdy_n_41)
    elif isinstance(_cdy_t777, interp__VByte):
        _cdy_n_42 = _cdy_t777.n
        return to_integer(cdy_rt.primitives.num_to_long(_cdy_n_42))
    elif isinstance(_cdy_t777, interp__VFloat):
        x = _cdy_t777.x
        return to_float(cdy_rt.primitives.num_to_double(x))
    elif isinstance(_cdy_t777, interp__VDouble):
        _cdy_x_44 = _cdy_t777.x
        return to_float(_cdy_x_44)
    else:
        return cdy_rt.primitives.fail("internal error: interp: a conversion of a value that isn't a number")

def interp_builtins__chain(ok: _cdy_Callable[[interp__Value, interp__Value], bool], args: tuple[interp__Value, ...]) -> bool:
    return cdy_rt.primitives.list_all((lambda i: ok(cdy_rt.primitives.at(args, i), cdy_rt.primitives.at(args, cdy_rt.primitives.int_add(i, 1)))), cdy_rt.primitives.list_range(0, cdy_rt.primitives.int_sub(len(args), 1)))

def interp_builtins__ordered(op: str, a: interp__Value, b: interp__Value) -> bool:
    _cdy_t778: object = a
    if isinstance(_cdy_t778, interp__VInt):
        x = _cdy_t778.n
        return interp_builtins__cmp(op, x, interp__int_of(b))
    elif isinstance(_cdy_t778, interp__VLong):
        _cdy_x_52 = _cdy_t778.n
        return interp_builtins__cmp(op, _cdy_x_52, interp__long_of(b))
    elif isinstance(_cdy_t778, interp__VByte):
        _cdy_x_53 = _cdy_t778.n
        return interp_builtins__cmp(op, _cdy_x_53, interp__byte_of(b))
    elif isinstance(_cdy_t778, interp__VFloat):
        _cdy_x_54 = _cdy_t778.x
        return interp_builtins__cmp(op, _cdy_x_54, interp__float_of(b))
    elif isinstance(_cdy_t778, interp__VDouble):
        _cdy_x_55 = _cdy_t778.x
        return interp_builtins__cmp(op, _cdy_x_55, interp__double_of(b))
    elif isinstance(_cdy_t778, interp__VStr):
        _cdy_x_56 = _cdy_t778.s
        return interp_builtins__cmp(op, _cdy_x_56, interp__str_of(b))
    elif isinstance(_cdy_t778, interp__VChar):
        _cdy_x_57 = _cdy_t778.c
        return interp_builtins__cmp(op, _cdy_x_57, interp__char_of(b))
    else:
        return cdy_rt.primitives.fail("internal error: interp: a comparison of values that aren't comparable")

def interp_builtins__cmp[a: (int, float, str)](op: str, x: a, y: a) -> bool:
    if (op == '<'):
        return (x < y)
    elif (op == '>'):
        return (x > y)
    elif (op == '<='):
        return (x <= y)
    else:
        return (x >= y)

def interp_builtins__map_at(m: _cdy_Mapping[interp__Value, interp__Value], key: interp__Value) -> interp__Value:
    if cdy_rt.primitives.map_has(m, key):
        return cdy_rt.primitives.map_get(m, key, 'interp.Value')
    else:
        return cdy_rt.primitives.fail(('map.at: no key ' + interp_builtins__show_value(key)))

def interp_builtins__equal(a: interp__Value, b: interp__Value) -> bool:
    _cdy_t779: object = a
    if isinstance(_cdy_t779, interp__VDouble):
        x = _cdy_t779.x
        _cdy_t780: object = b
        if isinstance(_cdy_t780, interp__VDouble):
            y = _cdy_t780.x
            return (x == y)
        else:
            return False
    elif isinstance(_cdy_t779, interp__VFloat):
        _cdy_x_67 = _cdy_t779.x
        _cdy_t781: object = b
        if isinstance(_cdy_t781, interp__VFloat):
            _cdy_y_68 = _cdy_t781.x
            return (_cdy_x_67 == _cdy_y_68)
        else:
            return False
    else:
        return (a == b)

def interp_builtins__append(a: interp__Value, b: interp__Value) -> interp__Value:
    _cdy_t782: object = a
    if isinstance(_cdy_t782, interp__VStr):
        x = _cdy_t782.s
        return interp__VStr((x + interp__str_of(b)))
    elif isinstance(_cdy_t782, interp__VList):
        _cdy_x_72 = _cdy_t782.items
        return interp__VList((_cdy_x_72 + interp__list_of(b)))
    else:
        return cdy_rt.primitives.fail("internal error: interp: ++ on a value that isn't a string or a list")

def interp_builtins__show_value(v: interp__Value) -> str:
    _cdy_t783: object = v
    if isinstance(_cdy_t783, interp__VInt):
        n = _cdy_t783.n
        return str(n)
    elif isinstance(_cdy_t783, interp__VLong):
        _cdy_n_75 = _cdy_t783.n
        return cdy_rt.primitives.show(_cdy_n_75, 'Long')
    elif isinstance(_cdy_t783, interp__VByte):
        _cdy_n_76 = _cdy_t783.n
        return cdy_rt.primitives.show(_cdy_n_76, 'Byte')
    elif isinstance(_cdy_t783, interp__VFloat):
        x = _cdy_t783.x
        return cdy_rt.primitives.show(x, 'Float')
    elif isinstance(_cdy_t783, interp__VDouble):
        _cdy_x_78 = _cdy_t783.x
        return cdy_rt.primitives.show(_cdy_x_78, 'Double')
    elif isinstance(_cdy_t783, interp__VBool):
        b = _cdy_t783.b
        if b:
            return 'true'
        else:
            return 'false'
    elif isinstance(_cdy_t783, interp__VChar):
        c = _cdy_t783.c
        return ('\\' + c)
    elif isinstance(_cdy_t783, interp__VStr):
        s = _cdy_t783.s
        return interp_builtins__show_string(s)
    elif isinstance(_cdy_t783, interp__VUnit):
        return 'nil'
    elif isinstance(_cdy_t783, interp__VList):
        xs = _cdy_t783.items
        return interp_builtins__show_items('List', cdy_rt.primitives.list_map(interp_builtins__show_value, xs))
    elif isinstance(_cdy_t783, interp__VTup):
        _cdy_xs_83 = _cdy_t783.items
        return interp_builtins__show_items('Tup', cdy_rt.primitives.list_map(interp_builtins__show_value, _cdy_xs_83))
    elif isinstance(_cdy_t783, interp__VMap):
        m = _cdy_t783.m
        return interp_builtins__show_items('Map', cdy_rt.primitives.list_map((lambda k: ('(Tup ' + interp_builtins__show_value(k) + ' ' + interp_builtins__show_value(cdy_rt.primitives.map_get(m, k, 'interp.Value')) + ')')), cdy_rt.primitives.map_keys(m)))
    elif isinstance(_cdy_t783, interp__VRec):
        name = _cdy_t783.name
        fields = _cdy_t783.fields
        if (len(fields) == 0):
            return name
        else:
            def _cdy_t785(f: tuple[str, interp__Value]) -> str:
                _cdy_t784 = f
                _n = _cdy_t784[0]
                _cdy_x_90 = _cdy_t784[1]
                return interp_builtins__show_value(_cdy_x_90)
            return interp_builtins__show_items(name, cdy_rt.primitives.list_map(_cdy_t785, fields))
    else:
        return cdy_rt.primitives.fail("show: a function can't be shown")

def interp_builtins__text_value(v: interp__Value) -> str:
    _cdy_t786: object = v
    if isinstance(_cdy_t786, interp__VStr):
        s = _cdy_t786.s
        return s
    elif isinstance(_cdy_t786, interp__VChar):
        c = _cdy_t786.c
        return c
    else:
        return interp_builtins__show_value(v)

def interp_builtins__show_items(head: str, items: tuple[str, ...]) -> str:
    return ('(' + cdy_rt.primitives.join(((head,) + items), ' ') + ')')

def interp_builtins__show_string(s: str) -> str:
    return ('"' + cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda i: interp_builtins__escape(cdy_rt.primitives.char_at(s, i))), cdy_rt.primitives.list_range(0, len(s))), '') + '"')

def interp_builtins__escape(c: str) -> str:
    n = cdy_rt.primitives.code(c)
    if (n == 34):
        return '\\"'
    elif (n == 92):
        return '\\\\'
    elif (n == 8):
        return '\\b'
    elif (n == 12):
        return '\\f'
    elif (n == 10):
        return '\\n'
    elif (n == 13):
        return '\\r'
    elif (n == 9):
        return '\\t'
    elif (n < 32):
        return ('\\u' + interp_builtins__hex4(n))
    else:
        return c

def interp_builtins__hex4(n: int) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda d: cdy_rt.primitives.substring('0123456789abcdef', d, cdy_rt.primitives.int_add(d, 1))), (cdy_rt.primitives.int_quot(n, 4096), cdy_rt.primitives.mod(cdy_rt.primitives.int_quot(n, 256), 16), cdy_rt.primitives.mod(cdy_rt.primitives.int_quot(n, 16), 16), cdy_rt.primitives.mod(n, 16))), '')

def interp_builtins__at_in(who: str, i: int, n: int) -> None:
    if ((i < 0) or (i >= n)):
        cdy_rt.primitives.fail((who + ': index out of range: ' + str(i) + ', for length ' + str(n)))

def interp_builtins__slice_in(who: str, i: int, j: int, n: int) -> None:
    if ((i < 0) or (i > j) or (j > n)):
        cdy_rt.primitives.fail((who + ': index out of range: ' + str(i) + ' to ' + str(j) + ', for length ' + str(n)))

def interp_builtins__list_at(l: interp__Value, iv: interp__Value) -> interp__Value:
    xs = interp__items_of(l)
    i = interp__int_of(iv)
    interp_builtins__at_in('at', i, len(xs))
    return cdy_rt.primitives.at(xs, i)

def interp_builtins__list_slice(l: interp__Value, iv: interp__Value, jv: interp__Value) -> interp__Value:
    xs = interp__list_of(l)
    i = interp__int_of(iv)
    j = interp__int_of(jv)
    interp_builtins__slice_in('slice', i, j, len(xs))
    return interp__VList(cdy_rt.primitives.slice_(xs, i, j))

def interp_builtins__string_at(sv: interp__Value, iv: interp__Value) -> interp__Value:
    s = interp__str_of(sv)
    i = interp__int_of(iv)
    interp_builtins__at_in('string.at', i, len(s))
    return interp__VChar(cdy_rt.primitives.char_at(s, i))

def interp_builtins__string_slice(sv: interp__Value, iv: interp__Value, jv: interp__Value) -> interp__Value:
    s = interp__str_of(sv)
    i = interp__int_of(iv)
    j = interp__int_of(jv)
    interp_builtins__slice_in('string.slice', i, j, len(s))
    return interp__VStr(cdy_rt.primitives.substring(s, i, j))

def interp_builtins__test(call: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], f: interp__Value, x: interp__Value) -> bool:
    return interp__truth(call(f, (x,)))

def interp_builtins__pair_of(v: interp__Value) -> tuple[interp__Value, interp__Value]:
    items = interp__items_of(v)
    if (len(items) == 2):
        return (cdy_rt.primitives.at(items, 0), cdy_rt.primitives.at(items, 1))
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a pair')

def interp_builtins__strs(xs: tuple[str, ...]) -> interp__Value:
    return interp__VList(cdy_rt.primitives.list_map((lambda s: interp__VStr(s)), xs))
_cdy_t796 = ('+', (lambda _c, a: interp_builtins__fold_num('+', a)))
_cdy_t797 = ('-', (lambda _c, a: interp_builtins__fold_num('-', a)))
_cdy_t798 = ('*', (lambda _c, a: interp_builtins__fold_num('*', a)))
_cdy_t799 = ('/', (lambda _c, a: interp_builtins__fold_num('/', a)))
_cdy_t800 = ('quot', (lambda _c, a: interp_builtins__fold_num('quot', a)))
_cdy_t801 = ('mod', (lambda _c, a: interp_builtins__fold_num('mod', a)))
_cdy_t802 = ('to-int', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VInt(cdy_rt.primitives.num_to_int(n))), (lambda x: interp__VInt(cdy_rt.primitives.num_to_int(x))))))
_cdy_t803 = ('to-long', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VLong(n)), (lambda x: interp__VLong(cdy_rt.primitives.num_to_long(x))))))
_cdy_t804 = ('to-byte', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VByte(cdy_rt.primitives.num_to_byte(n))), (lambda x: interp__VByte(cdy_rt.primitives.num_to_byte(x))))))
_cdy_t805 = ('to-float', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VFloat(cdy_rt.primitives.num_to_float(n))), (lambda x: interp__VFloat(cdy_rt.primitives.num_to_float(x))))))
_cdy_t806 = ('to-double', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VDouble(cdy_rt.primitives.num_to_double(n))), (lambda x: interp__VDouble(x)))))
_cdy_t807 = ('++', (lambda _c, a: cdy_rt.primitives.list_fold(interp_builtins__append, cdy_rt.primitives.at(a, 0), cdy_rt.primitives.list_drop(1, a))))
_cdy_t808 = ('=', (lambda _c, a: interp__VBool(interp_builtins__chain(interp_builtins__equal, a))))
_cdy_t809 = ('!=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: (not interp_builtins__equal(x, y))), a))))
_cdy_t810 = ('<', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('<', x, y)), a))))
_cdy_t811 = ('>', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('>', x, y)), a))))
_cdy_t812 = ('<=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('<=', x, y)), a))))
_cdy_t813 = ('>=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('>=', x, y)), a))))
_cdy_t814 = ('and', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_all(interp__truth, a))))
_cdy_t815 = ('or', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_any(interp__truth, a))))
_cdy_t816 = ('not', (lambda _c, a: interp__VBool((not interp__truth(cdy_rt.primitives.at(a, 0))))))
def _cdy_t787(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    print(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t817 = ('put-line', _cdy_t787)
def _cdy_t788(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.put_err(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t818 = ('put-err', _cdy_t788)
_cdy_t819 = ('text', (lambda _c, a: interp__VStr(interp_builtins__text_value(cdy_rt.primitives.at(a, 0)))))
_cdy_t820 = ('show', (lambda _c, a: interp__VStr(interp_builtins__show_value(cdy_rt.primitives.at(a, 0)))))
_cdy_t821 = ('slurp', (lambda _c, a: interp__VStr(cdy_rt.primitives.slurp(interp__str_of(cdy_rt.primitives.at(a, 0))))))
def _cdy_t789(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.spit(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))
    return interp__VUnit()
_cdy_t822 = ('spit', _cdy_t789)
_cdy_t823 = ('file-exists', (lambda _c, a: interp__VBool(cdy_rt.primitives.file_exists(interp__str_of(cdy_rt.primitives.at(a, 0))))))
def _cdy_t790(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.make_dirs(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t824 = ('make-dirs', _cdy_t790)
_cdy_t825 = ('path-stem', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_stem(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t826 = ('path-dir', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_dir(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t827 = ('path-join', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_join(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t828 = ('path-resolve', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_resolve(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t829 = ('len', (lambda _c, a: interp__VInt(len(interp__list_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t830 = ('at', (lambda _c, a: interp_builtins__list_at(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1))))
_cdy_t831 = ('slice', (lambda _c, a: interp_builtins__list_slice(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2))))
_cdy_t832 = ('map', (lambda c, a: interp__VList(cdy_rt.primitives.list_map((lambda x: c(cdy_rt.primitives.at(a, 0), (x,))), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t833 = ('filter', (lambda c, a: interp__VList(cdy_rt.primitives.list_filter((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t834 = ('fold', (lambda c, a: cdy_rt.primitives.list_fold((lambda acc, x: c(cdy_rt.primitives.at(a, 0), (acc, x))), cdy_rt.primitives.at(a, 1), interp__list_of(cdy_rt.primitives.at(a, 2)))))
def _cdy_t792(c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    _cdy_t791 = cdy_rt.primitives.list_map_acc((lambda _cdy_s_240, x: interp_builtins__pair_of(c(cdy_rt.primitives.at(a, 0), (_cdy_s_240, x)))), cdy_rt.primitives.at(a, 1), interp__list_of(cdy_rt.primitives.at(a, 2)))
    s = _cdy_t791[0]
    ys = _cdy_t791[1]
    return interp__VTup((s, interp__VList(ys)))
_cdy_t835 = ('map-acc', _cdy_t792)
_cdy_t836 = ('any', (lambda c, a: interp__VBool(cdy_rt.primitives.list_any((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t837 = ('all', (lambda c, a: interp__VBool(cdy_rt.primitives.list_all((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t838 = ('find-index', (lambda c, a: interp__VInt(cdy_rt.primitives.list_find_index((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t839 = ('reverse', (lambda _c, a: interp__VList(cdy_rt.primitives.list_reverse(interp__list_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t840 = ('range', (lambda _c, a: interp__VList(cdy_rt.primitives.list_map((lambda n: interp__VInt(n)), cdy_rt.primitives.list_range(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__int_of(cdy_rt.primitives.at(a, 1)))))))
_cdy_t841 = ('take', (lambda _c, a: interp__VList(cdy_rt.primitives.list_take(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t842 = ('drop', (lambda _c, a: interp__VList(cdy_rt.primitives.list_drop(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t843 = ('concat', (lambda _c, a: interp__VList(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(interp__list_of, interp__list_of(cdy_rt.primitives.at(a, 0)))))))
def _cdy_t795(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    def _cdy_t794(p: tuple[interp__Value, interp__Value]) -> interp__Value:
        _cdy_t793 = p
        x = _cdy_t793[0]
        y = _cdy_t793[1]
        return interp__VTup((x, y))
    return interp__VList(cdy_rt.primitives.list_map(_cdy_t794, cdy_rt.primitives.list_zip(interp__list_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1)))))
interp_builtins__BUILTINS: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]] = cdy_rt.primitives.map_from((_cdy_t796, _cdy_t797, _cdy_t798, _cdy_t799, _cdy_t800, _cdy_t801, _cdy_t802, _cdy_t803, _cdy_t804, _cdy_t805, _cdy_t806, _cdy_t807, _cdy_t808, _cdy_t809, _cdy_t810, _cdy_t811, _cdy_t812, _cdy_t813, _cdy_t814, _cdy_t815, _cdy_t816, _cdy_t817, _cdy_t818, _cdy_t819, _cdy_t820, _cdy_t821, _cdy_t822, _cdy_t823, _cdy_t824, _cdy_t825, _cdy_t826, _cdy_t827, _cdy_t828, _cdy_t829, _cdy_t830, _cdy_t831, _cdy_t832, _cdy_t833, _cdy_t834, _cdy_t835, _cdy_t836, _cdy_t837, _cdy_t838, _cdy_t839, _cdy_t840, _cdy_t841, _cdy_t842, _cdy_t843, ('zip', _cdy_t795), ('contains', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_any((lambda y: (cdy_rt.primitives.at(a, 0) == y)), interp__list_of(cdy_rt.primitives.at(a, 1)))))), ('fail', (lambda _c, a: cdy_rt.primitives.fail(interp__str_of(cdy_rt.primitives.at(a, 0))))), ('math.sin', (lambda _c, a: interp__VDouble(cdy_rt.primitives.sin(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('math.cos', (lambda _c, a: interp__VDouble(cdy_rt.primitives.cos(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('math.tan', (lambda _c, a: interp__VDouble(cdy_rt.primitives.tan(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('string.len', (lambda _c, a: interp__VInt(len(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.at', (lambda _c, a: interp_builtins__string_at(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1)))), ('string.slice', (lambda _c, a: interp_builtins__string_slice(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2)))), ('string.contains', (lambda _c, a: interp__VBool(cdy_rt.primitives.str_contains(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.starts-with', (lambda _c, a: interp__VBool(cdy_rt.primitives.starts_with(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.ends-with', (lambda _c, a: interp__VBool(cdy_rt.primitives.ends_with(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.split', (lambda _c, a: interp_builtins__strs(cdy_rt.primitives.split(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.join', (lambda _c, a: interp__VStr(cdy_rt.primitives.join(cdy_rt.primitives.list_map(interp__str_of, interp__list_of(cdy_rt.primitives.at(a, 0))), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.repeat', (lambda _c, a: interp__VStr(cdy_rt.primitives.repeat(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__int_of(cdy_rt.primitives.at(a, 1)))))), ('string.replace', (lambda _c, a: interp__VStr(cdy_rt.primitives.replace(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)), interp__str_of(cdy_rt.primitives.at(a, 2)))))), ('string.to-int', (lambda _c, a: interp__VInt(cdy_rt.primitives.to_int(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.to-long', (lambda _c, a: interp__VLong(cdy_rt.primitives.to_long(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.to-float', (lambda _c, a: interp__VDouble(cdy_rt.primitives.to_float(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.is-decimal', (lambda _c, a: interp__VBool(cdy_rt.primitives.is_decimal(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.code', (lambda _c, a: interp__VInt(cdy_rt.primitives.code(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.hex-char', (lambda _c, a: interp__VStr(cdy_rt.primitives.hex_char(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.is-space', (lambda _c, a: interp__VBool(cdy_rt.primitives.isspace(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('map.at', (lambda _c, a: interp_builtins__map_at(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1)))), ('map.has', (lambda _c, a: interp__VBool(cdy_rt.primitives.map_has(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1))))), ('map.set', (lambda _c, a: interp__VMap(cdy_rt.primitives.map_set(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2))))), ('map.keys', (lambda _c, a: interp__VList(cdy_rt.primitives.map_keys(interp__map_of(cdy_rt.primitives.at(a, 0)))))), ('map.from', (lambda _c, a: interp__VMap(cdy_rt.primitives.map_from(cdy_rt.primitives.list_map(interp_builtins__pair_of, interp__list_of(cdy_rt.primitives.at(a, 0))))))), ('map.size', (lambda _c, a: interp__VInt(len(interp__map_of(cdy_rt.primitives.at(a, 0))))))))
interp_builtins__MACRO_BUILTINS: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]] = cdy_rt.primitives.map_set(interp_builtins__BUILTINS, 'translator.fresh-name', (lambda _c, a: interp__VStr(cdy_rt.primitives.fresh_name(interp__str_of(cdy_rt.primitives.at(a, 0))))))

def interp_macros__macro_runner(tops: tuple[core__Top, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
    cx = interp__load_tops(tops, interp_builtins__MACRO_BUILTINS)
    return (lambda key: (lambda args: interp_macros__value_form(interp__call_global(cx, key, (interp__VList(cdy_rt.primitives.list_map((lambda a: interp_macros__form_value('form', a)), args)),)))))

def interp_macros__pos_value(module: str, p: form__Pos) -> interp__Value:
    return interp__VRec(module, 'Pos', (('file', interp__VStr(p.file)), ('line', interp__VInt(p.line)), ('col', interp__VInt(p.col))))

def interp_macros__form_value(module: str, f: form__Form) -> interp__Value:
    at_pos: _cdy_Callable[[str, str, interp__Value], interp__Value] = (lambda _cdy_name_9, field, v: interp__VRec(module, _cdy_name_9, ((field, v), ('pos', interp_macros__pos_value(module, form__form_pos(f))))))
    _cdy_t844: object = f
    if isinstance(_cdy_t844, form__Sym):
        name = _cdy_t844.name
        return at_pos('Sym', 'name', interp__VStr(name))
    elif isinstance(_cdy_t844, form__Lst):
        items = _cdy_t844.items
        return at_pos('Lst', 'items', interp__VList(cdy_rt.primitives.list_map((lambda i: interp_macros__form_value(module, i)), items)))
    elif isinstance(_cdy_t844, form__Txt):
        s = _cdy_t844.val
        return at_pos('Txt', 'val', interp__VStr(s))
    elif isinstance(_cdy_t844, form__IntLit):
        n = _cdy_t844.val
        return at_pos('IntLit', 'val', interp__VInt(n))
    elif isinstance(_cdy_t844, form__LongLit):
        _cdy_n_18 = _cdy_t844.val
        return at_pos('LongLit', 'val', interp__VLong(_cdy_n_18))
    elif isinstance(_cdy_t844, form__ByteLit):
        _cdy_n_19 = _cdy_t844.val
        return at_pos('ByteLit', 'val', interp__VByte(_cdy_n_19))
    elif isinstance(_cdy_t844, form__FloatLit):
        x = _cdy_t844.val
        return at_pos('FloatLit', 'val', interp__VFloat(x))
    elif isinstance(_cdy_t844, form__DoubleLit):
        _cdy_x_21 = _cdy_t844.val
        return at_pos('DoubleLit', 'val', interp__VDouble(_cdy_x_21))
    elif isinstance(_cdy_t844, form__CharLit):
        c = _cdy_t844.val
        return at_pos('CharLit', 'val', interp__VChar(c))
    else:
        assert isinstance(_cdy_t844, form__BoolLit)
        b = _cdy_t844.val
        return at_pos('BoolLit', 'val', interp__VBool(b))

def interp_macros__value_pos(v: interp__Value) -> form__Pos:
    return form__Pos(interp__str_of(interp__field_of(v, 'file')), interp__int_of(interp__field_of(v, 'line')), interp__int_of(interp__field_of(v, 'col')))

def interp_macros__value_form(v: interp__Value) -> form__Form:
    _cdy_t845: object = v
    if isinstance(_cdy_t845, interp__VRec):
        name = _cdy_t845.name
        pos = interp_macros__value_pos(interp__field_of(v, 'pos'))
        if (name == 'Sym'):
            return form__Sym(interp__str_of(interp__field_of(v, 'name')), pos)
        elif (name == 'Lst'):
            return form__Lst(cdy_rt.primitives.list_map(interp_macros__value_form, interp__list_of(interp__field_of(v, 'items'))), pos)
        elif (name == 'Txt'):
            return form__Txt(interp__str_of(interp__field_of(v, 'val')), pos)
        elif (name == 'IntLit'):
            return form__IntLit(interp__int_of(interp__field_of(v, 'val')), pos)
        elif (name == 'LongLit'):
            return form__LongLit(interp__long_of(interp__field_of(v, 'val')), pos)
        elif (name == 'ByteLit'):
            return form__ByteLit(interp__byte_of(interp__field_of(v, 'val')), pos)
        elif (name == 'FloatLit'):
            return form__FloatLit(interp__float_of(interp__field_of(v, 'val')), pos)
        elif (name == 'DoubleLit'):
            return form__DoubleLit(interp__double_of(interp__field_of(v, 'val')), pos)
        elif (name == 'CharLit'):
            return form__CharLit(interp__char_of(interp__field_of(v, 'val')), pos)
        elif (name == 'BoolLit'):
            return form__BoolLit(interp__truth(interp__field_of(v, 'val')), pos)
        else:
            return cdy_rt.primitives.fail(('internal error: interp: a macro gave a ' + name + ', not a Form'))
    else:
        return cdy_rt.primitives.fail("internal error: interp: a macro gave a value that isn't a Form")

class spec_runner__Block(_cdy_NamedTuple):
    info: str
    text: str
    line: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(spec_runner__Block, 'Block', (), ('String', 'String', 'Int'))

def spec_runner__blocks(text: str) -> tuple[spec_runner__Block, ...]:
    lines = string__lines(text)
    return spec_runner__blocks_from(lines, 0, ())

def spec_runner__blocks_from(lines: tuple[str, ...], i: int, acc: tuple[spec_runner__Block, ...]) -> tuple[spec_runner__Block, ...]:
    while True:
        if (i >= len(lines)):
            return acc
        else:
            line = cdy_rt.primitives.at(lines, i)
            indent = spec_runner__run_of(line, 0, ' ')
            ticks = spec_runner__run_of(line, indent, '`')
            if (ticks < 3):
                i = cdy_rt.primitives.int_add(i, 1)
                continue
            else:
                end = spec_runner__closing(lines, cdy_rt.primitives.int_add(i, 1), ticks)
                info = string__trim(cdy_rt.primitives.substring(line, cdy_rt.primitives.int_add(indent, ticks), len(line)))
                body = spec_runner__block_text(cdy_rt.primitives.slice_(lines, cdy_rt.primitives.int_add(i, 1), end), indent)
                i, acc = (cdy_rt.primitives.int_add(end, 1), (acc + (spec_runner__Block(info, body, cdy_rt.primitives.int_add(i, 1)),)))
                continue

def spec_runner__block_text(lines: tuple[str, ...], indent: int) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda l: (spec_runner__dedent(l, indent) + '\n')), lines), '')

def spec_runner__closing(lines: tuple[str, ...], i: int, ticks: int) -> int:
    while True:
        if (i >= len(lines)):
            return len(lines)
        elif spec_runner__closes(cdy_rt.primitives.at(lines, i), ticks):
            return i
        else:
            i = cdy_rt.primitives.int_add(i, 1)
            continue

def spec_runner__closes(line: str, ticks: int) -> bool:
    indent = spec_runner__run_of(line, 0, ' ')
    n = spec_runner__run_of(line, indent, '`')
    return ((n >= ticks) and (string__trim(cdy_rt.primitives.substring(line, cdy_rt.primitives.int_add(indent, n), len(line))) == ''))

def spec_runner__run_of(s: str, i: int, c: str) -> int:
    return spec_runner__run_from(s, i, c, 0)

def spec_runner__run_from(s: str, i: int, c: str, n: int) -> int:
    while True:
        if ((i < len(s)) and (cdy_rt.primitives.substring(s, i, cdy_rt.primitives.int_add(i, 1)) == c)):
            i, n = (cdy_rt.primitives.int_add(i, 1), cdy_rt.primitives.int_add(n, 1))
            continue
        else:
            return n

def spec_runner__dedent(line: str, indent: int) -> str:
    spaces = spec_runner__run_of(line, 0, ' ')
    return cdy_rt.primitives.substring(line, (spaces if (spaces < indent) else indent), len(line))
spec_runner__STATUSES: tuple[str, ...] = ('draft', 'stable', 'deprecated')

def spec_runner__status(text: str) -> str:
    return prelude__with_default('', prelude__find((lambda s: (s != '')), cdy_rt.primitives.list_map(spec_runner__status_of, string__lines(text))))

def spec_runner__status_of(line: str) -> str:
    if (not cdy_rt.primitives.starts_with(line, 'status: ')):
        return ''
    else:
        rest = cdy_rt.primitives.substring(line, 8, len(line))
        word = prelude__with_default('', prelude__find((lambda s: cdy_rt.primitives.starts_with(rest, s)), spec_runner__STATUSES))
        after = cdy_rt.primitives.substring(rest, len(word), len(rest))
        if ((word != '') and spec_runner__status_tail(after)):
            return word
        else:
            return ''

def spec_runner__status_tail(after: str) -> bool:
    since = ', since: '
    if (string__trim(after) == ''):
        return True
    elif (not cdy_rt.primitives.starts_with(after, since)):
        return False
    else:
        return spec_runner__is_word(cdy_rt.primitives.substring(after, len(since), len(after)))

def spec_runner__is_word(s: str) -> bool:
    word = string__trim(s)
    return ((word != '') and cdy_rt.primitives.starts_with(s, word) and (not cdy_rt.primitives.str_contains(' ', word)))

class spec_runner__Example(_cdy_NamedTuple):
    kind: str
    source: str
    expected: str
    line: int
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(spec_runner__Example, 'Example', (), ('String', 'String', 'String', 'Int'))
spec_runner__PAIRS: tuple[tuple[str, str], ...] = (('candy run', 'run'), ('candy error', 'error'), ('candy panic', 'panic'))

def spec_runner__pair_kind(info: str) -> str:
    _cdy_t848 = (lambda k: (k != ''))
    def _cdy_t847(p: tuple[str, str]) -> str:
        _cdy_t846 = p
        i = _cdy_t846[0]
        k = _cdy_t846[1]
        if (i == info):
            return k
        else:
            return ''
    return prelude__with_default('', prelude__find(_cdy_t848, cdy_rt.primitives.list_map(_cdy_t847, spec_runner__PAIRS)))

def spec_runner__examples(text: str, name: str) -> tuple[spec_runner__Example, ...]:
    all_ = spec_runner__blocks(text)
    _cdy_t849 = cdy_rt.primitives.list_fold((lambda acc, b: spec_runner__example_step(acc, b, name)), (spec_runner__NO_EXAMPLES, spec_runner__NO_BLOCK), all_)
    found = _cdy_t849[0]
    pending = _cdy_t849[1]
    _cdy_t850 = pending
    if isinstance(_cdy_t850, prelude__Some):
        p: spec_runner__Block = _cdy_t850.v
        return cdy_rt.primitives.fail((name + ':' + str(p.line) + ': ' + p.info + ' at the end, with no expect'))
    elif isinstance(_cdy_t850, prelude__None):
        return found
spec_runner__NO_EXAMPLES: tuple[spec_runner__Example, ...] = ()
spec_runner__NO_BLOCK: prelude__Maybe[spec_runner__Block] = prelude__None()

def spec_runner__example_step(acc: tuple[tuple[spec_runner__Example, ...], prelude__Maybe[spec_runner__Block]], b: spec_runner__Block, name: str) -> tuple[tuple[spec_runner__Example, ...], prelude__Maybe[spec_runner__Block]]:
    _cdy_t851 = acc
    found = _cdy_t851[0]
    pending = _cdy_t851[1]
    info = b.info
    _cdy_t852 = pending
    if isinstance(_cdy_t852, prelude__Some):
        p: spec_runner__Block = _cdy_t852.v
        kind = spec_runner__pair_kind(p.info)
        want = ('expect' if (kind == 'run') else ('expect-' + kind))
        if (info != want):
            return cdy_rt.primitives.fail((name + ':' + str(p.line) + ': ' + p.info + ' needs ' + want + ' after it'))
        else:
            expected = (b.text if (kind == 'run') else string__trim(b.text))
            return ((found + (spec_runner__Example(kind, p.text, expected, p.line),)), prelude__None())
    elif isinstance(_cdy_t852, prelude__None):
        if (spec_runner__pair_kind(info) != ''):
            return (found, prelude__Some(b))
        elif cdy_rt.primitives.list_contains(info, ('expect', 'expect-error', 'expect-panic')):
            return cdy_rt.primitives.fail((name + ':' + str(b.line) + ': ' + info + ' with no example before it'))
        elif (info == 'candy errors'):
            return ((found + spec_runner__error_table(b, name)), prelude__None())
        else:
            return (found, prelude__None())

def spec_runner__error_table(b: spec_runner__Block, name: str) -> tuple[spec_runner__Example, ...]:
    rows = string__lines(b.text)
    seps = cdy_rt.primitives.list_filter((lambda i: (string__trim(cdy_rt.primitives.at(rows, i)) == '---')), cdy_rt.primitives.list_range(0, len(rows)))
    line = b.line
    if (len(seps) > 1):
        return cdy_rt.primitives.fail((name + ':' + str(cdy_rt.primitives.int_add(cdy_rt.primitives.int_add(line, cdy_rt.primitives.at(seps, 1)), 1)) + ': a second --- (a table has one setup)'))
    else:
        first = (0 if (len(seps) == 0) else cdy_rt.primitives.int_add(cdy_rt.primitives.at(seps, 0), 1))
        setup = cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda r: (r + '\n')), cdy_rt.primitives.list_take(cdy_rt.primitives.int_sub(first, 1), rows)), '')
        head = (spec_runner__NO_EXAMPLES if (setup == '') else (spec_runner__Example('setup', setup, '', cdy_rt.primitives.int_add(line, 1)),))
        return (head + cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda offset: spec_runner__table_row(cdy_rt.primitives.at(rows, cdy_rt.primitives.int_sub(offset, 1)), setup, cdy_rt.primitives.int_add(line, offset), name)), cdy_rt.primitives.list_range(cdy_rt.primitives.int_add(first, 1), cdy_rt.primitives.int_add(len(rows), 1)))))

def spec_runner__table_row(row: str, setup: str, line: int, name: str) -> tuple[spec_runner__Example, ...]:
    if (string__trim(row) == ''):
        return spec_runner__NO_EXAMPLES
    elif (not cdy_rt.primitives.str_contains(' => ', row)):
        return cdy_rt.primitives.fail((name + ':' + str(line) + ': expected source => message'))
    else:
        parts = cdy_rt.primitives.split(row, ' => ')
        source = cdy_rt.primitives.at(parts, 0)
        message = cdy_rt.primitives.join(prelude__rest(parts), ' => ')
        return (spec_runner__Example('error', (setup + string__trim(source)), string__trim(message), line),)

class spec_runner__Runner(_cdy_NamedTuple):
    translate: _cdy_Callable[[str], str]
    interpret: _cdy_Callable[[str], int]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(spec_runner__Runner, 'Runner', (), ('Fn', 'Fn'))

def spec_runner__check_example(r: spec_runner__Runner, ex: spec_runner__Example) -> prelude__Maybe[str]:
    kind = ex.kind
    source = ex.source
    expected = ex.expected
    if (kind == 'run'):
        return spec_runner__check_run(spec_runner__run_on(r, source), expected)
    elif (kind == 'panic'):
        return spec_runner__check_panic(spec_runner__run_on(r, source), expected)
    elif (kind == 'error'):
        return spec_runner__check_error(translator__catch_panic((lambda _: r.translate(source))), expected)
    else:
        _cdy_t853 = translator__catch_panic((lambda _: r.translate(source)))
        if isinstance(_cdy_t853, prelude__Ok):
            return prelude__None()
        elif isinstance(_cdy_t853, prelude__Err):
            msg: str = _cdy_t853.err
            return prelude__Some(("the setup doesn't translate: " + msg))

def spec_runner__run_on(r: spec_runner__Runner, source: str) -> tuple[prelude__Result[int, str], str]:
    return cdy_rt.primitives.capture_output((lambda _: translator__catch_panic((lambda _cdy___94: r.interpret(source)))))

def spec_runner__check_run(done: tuple[prelude__Result[int, str], str], expected: str) -> prelude__Maybe[str]:
    _cdy_t854 = done
    result = _cdy_t854[0]
    out = _cdy_t854[1]
    _cdy_t855 = result
    if isinstance(_cdy_t855, prelude__Err):
        msg: str = _cdy_t855.err
        return prelude__Some(('it panicked: candy: ' + msg))
    elif isinstance(_cdy_t855, prelude__Ok):
        status: int = _cdy_t855.v
        if (status != 0):
            return prelude__Some(('its status was ' + str(status)))
        elif (out != expected):
            return prelude__Some(('its output was:\n' + out + 'expected:\n' + expected))
        else:
            return prelude__None()

def spec_runner__check_panic(done: tuple[prelude__Result[int, str], str], expected: str) -> prelude__Maybe[str]:
    _cdy_t856 = done
    result = _cdy_t856[0]
    _out = _cdy_t856[1]
    _cdy_t857 = result
    if isinstance(_cdy_t857, prelude__Ok):
        return prelude__Some(("it didn't panic; expected: " + expected))
    elif isinstance(_cdy_t857, prelude__Err):
        msg: str = _cdy_t857.err
        if cdy_rt.primitives.str_contains(expected, ('candy: ' + msg)):
            return prelude__None()
        else:
            return prelude__Some(('it panicked with: candy: ' + msg + '\nexpected: ' + expected))

def spec_runner__check_error(result: prelude__Result[str, str], expected: str) -> prelude__Maybe[str]:
    _cdy_t858 = result
    if isinstance(_cdy_t858, prelude__Ok):
        return prelude__Some(('it translated; expected: ' + expected))
    elif isinstance(_cdy_t858, prelude__Err):
        msg: str = _cdy_t858.err
        if cdy_rt.primitives.str_contains(expected, msg):
            return prelude__None()
        else:
            return prelude__Some(('its error was: ' + msg + '\nexpected: ' + expected))

def spec_runner__check_text(r: spec_runner__Runner, text: str, name: str) -> tuple[int, tuple[str, ...]]:
    _cdy_t859 = translator__catch_panic((lambda _: spec_runner__examples(text, name)))
    if isinstance(_cdy_t859, prelude__Err):
        msg: str = _cdy_t859.err
        return (0, (msg,))
    elif isinstance(_cdy_t859, prelude__Ok):
        exs: tuple[spec_runner__Example, ...] = _cdy_t859.v
        return (len(exs), cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda ex: spec_runner__failure_lines(name, ex, spec_runner__check_example(r, ex))), exs)))

def spec_runner__failure_lines(name: str, ex: spec_runner__Example, found: prelude__Maybe[str]) -> tuple[str, ...]:
    _cdy_t860 = found
    if isinstance(_cdy_t860, prelude__None):
        return ()
    elif isinstance(_cdy_t860, prelude__Some):
        what: str = _cdy_t860.v
        indented = cdy_rt.primitives.join(cdy_rt.primitives.split(what, '\n'), '\n    ')
        return ((name + ':' + str(ex.line) + ': ' + ex.kind + ': ' + indented),)

def spec_runner__check_file(r: spec_runner__Runner, _cdy_path_122: str) -> tuple[int, tuple[str, ...]]:
    return spec_runner__check_text(r, cdy_rt.primitives.slurp(_cdy_path_122), (cdy_rt.primitives.path_stem(_cdy_path_122) + '.md'))

def spec_runner__run_files(r: spec_runner__Runner, paths: tuple[str, ...]) -> int:
    checked = cdy_rt.primitives.list_map((lambda p: spec_runner__check_file(r, p)), paths)
    def _cdy_t862(n: int, c: tuple[int, tuple[str, ...]]) -> int:
        _cdy_t861 = c
        k = _cdy_t861[0]
        return cdy_rt.primitives.int_add(n, k)
    count = cdy_rt.primitives.list_fold(_cdy_t862, 0, checked)
    def _cdy_t864(c: tuple[int, tuple[str, ...]]) -> tuple[str, ...]:
        _cdy_t863 = c
        _k = _cdy_t863[0]
        fs = _cdy_t863[1]
        return fs
    failed = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t864, checked))
    if (len(failed) > 0):
        print(cdy_rt.primitives.join(failed, '\n'))
    print(('spec: ' + str(len(paths)) + ' files, ' + str(count) + ' examples, ' + str(len(failed)) + ' failed'))
    if (len(failed) == 0):
        return 0
    else:
        return 1

def translate_ready(ready: tuple[expand__Ready, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> str:
    return python_of(elaborate__elaborate(check__type_check(program_tops(ready, builtins), builtins)), top_stem(ready))

def top_stem(ready: tuple[expand__Ready, ...]) -> str:
    return cdy_rt.primitives.at(ready, cdy_rt.primitives.int_sub(len(ready), 1)).module.stem

def expander(builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> expand__Expander:
    cdy_rt.primitives.restart_fresh_names(None)
    base = macro_base(builtins)
    return expand__new_expander(builtins, load_macro_file(builtins, base), load_own_macros(builtins, base))

class MacroBase(_cdy_NamedTuple):
    imports: tuple[core__Import, ...]
    modules: tuple[expand__Loaded, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(MacroBase, 'MacroBase', (), (('List', 'core.Import'), ('List', 'expand.Loaded')))

def macro_base(builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> MacroBase:
    prelude_path = include__library_path('prelude.cdy')
    prelude_forms = expand__expand_all(read__read_nodes(prelude_path, cdy_rt.primitives.slurp(prelude_path)), cdy_rt.kernel.TABLE_EMPTY)
    prelude_exports = core__module_exports(prelude_forms, 'prelude')
    translator = declaration_exports('translator')
    form_path = include__library_path('form.cdy')
    form_forms = expand__expand_all(cdy_rt.primitives.list_filter((lambda f: (not include__is_import(f))), read__read_nodes(form_path, cdy_rt.primitives.slurp(form_path))), cdy_rt.kernel.TABLE_EMPTY)
    form_exports = core__module_exports(form_forms, 'form')
    return MacroBase(macro_imports(form_exports, translator), (expand__Loaded(cdy_rt.primitives.path_resolve(prelude_path), prelude_exports, core__analyse_module(prelude_forms, prelude_exports, (), cdy_rt.kernel.TABLE_EMPTY, builtins, cdy_rt.kernel.TABLE_EMPTY, False, '')), expand__Loaded(cdy_rt.primitives.path_resolve(form_path), form_exports, core__analyse_module(form_forms, form_exports, (core__Import(prelude_exports, form__NOWHERE, prelude__None()), core__Import(translator, form__NOWHERE, prelude__None())), cdy_rt.kernel.TABLE_EMPTY, builtins, cdy_rt.kernel.TABLE_EMPTY, False, ''))))

def declaration_exports(name: str) -> core__Exports:
    _cdy_path_15 = include__library_path((name + '.cdy'))
    return core__declared_exports(read__read_nodes(_cdy_path_15, cdy_rt.primitives.slurp(_cdy_path_15)), name)

def macro_imports(form: core__Exports, translator: core__Exports) -> tuple[core__Import, ...]:
    return (core__Import(form, form__NOWHERE, prelude__None()), core__Import(translator, form__NOWHERE, prelude__None()), core__Import(declaration_exports('string'), form__NOWHERE, prelude__Some(())))

def load_macro_file(builtins: cdy_rt.kernel.Table[str, core__Builtin], base: MacroBase) -> _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]]:
    def _cdy_t865(_cdy_path_20: str, ex: expand__Expander, loading: tuple[str, ...]) -> tuple[expand__MacroFile, expand__Expander]:
        key = cdy_rt.primitives.path_resolve(_cdy_path_20)
        base_seen = keys_seen(base.modules, cdy_rt.kernel.TABLE_EMPTY)
        p = expand__run_module(key, read__read_nodes(_cdy_path_20, cdy_rt.primitives.slurp(_cdy_path_20)), cdy_rt.primitives.path_dir(_cdy_path_20), (), True, loading, expand__Reading((), base_seen, ex))
        ready = p.r.done
        ex2 = p.r.ex
        builtins_checked = expand__unique_names(p.defs, builtins, cdy_rt.kernel.TABLE_EMPTY)
        forms = (p.kept + expand__macro_program(p.defs, builtins))
        files = p.imported.files
        deps = add_loaded(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.modules), files)), ())
        by_key = loaded_exports((base.modules + deps), exports_by_key(ready))
        stem = cdy_rt.primitives.path_stem(_cdy_path_20)
        exports = core__module_exports(forms, stem)
        macros = p.macros
        imports = p.imports
        own_imports = (imported(imports, by_key) + implicit_imports(base, imports, by_key) + file_imports(files))
        mine = (cdy_rt.primitives.list_map((lambda r: macro_module(r, base, by_key, builtins)), ready) + (expand__Loaded(key, exports, core__analyse_module(forms, exports, own_imports, cdy_rt.kernel.TABLE_EMPTY, builtins, macros, True, stem)),))
        all_ = add_loaded(mine, deps)
        run = load_macro_tops(builtins, (base.modules + all_), ())
        return (expand__MacroFile(key, expand__macro_list(p.defs, (lambda name: run(core__global_key(stem, name)))), all_, module_uses(ready)), ex2)
    return _cdy_t865

def module_uses(ready: tuple[expand__Ready, ...]) -> tuple[tuple[str, str], ...]:
    def _cdy_t866(r: expand__Ready) -> tuple[str, str]:
        m = r.module
        return (m.stem, m.path)
    return cdy_rt.primitives.list_map(_cdy_t866, ready)

def keys_seen(loaded: tuple[expand__Loaded, ...], start: cdy_rt.kernel.Table[str, bool]) -> cdy_rt.kernel.Table[str, bool]:
    return cdy_rt.primitives.list_fold((lambda m, l: cdy_rt.kernel.table_set(m, l.key, True)), start, loaded)

def macro_module(r: expand__Ready, base: MacroBase, by_key: cdy_rt.kernel.Table[str, core__Exports], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> expand__Loaded:
    m = r.module
    macros = r.macros
    return expand__Loaded(m.key, r.exports, core__analyse_module(r.forms, r.exports, (imported(m.imports, by_key) + implicit_imports(base, m.imports, by_key)), cdy_rt.kernel.TABLE_EMPTY, builtins, macros, True, ''))

def load_own_macros(builtins: cdy_rt.kernel.Table[str, core__Builtin], base: MacroBase) -> _cdy_Callable[[tuple[node__Node, ...], tuple[expand__MacroFile, ...], tuple[str, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]:
    def _cdy_t867(forms: tuple[node__Node, ...], files: tuple[expand__MacroFile, ...], run_time: tuple[str, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
        deps = add_loaded(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.modules), files)), ())
        prelude = cdy_rt.primitives.at(base.modules, 0).exports
        imports = ((core__Import(prelude, form__NOWHERE, prelude__None()),) + base.imports + file_imports(files))
        return load_macro_tops(builtins, (base.modules + deps), core__analyse_module(forms, core__module_exports(forms, ''), imports, run_time_elsewhere(run_time), builtins, cdy_rt.kernel.TABLE_EMPTY, True, ''))
    return _cdy_t867

def run_time_elsewhere(run_time: tuple[str, ...]) -> cdy_rt.kernel.Table[str, str]:
    return cdy_rt.primitives.list_fold((lambda m, n: cdy_rt.kernel.table_set(m, n, core__RUN_TIME)), NO_ELSEWHERE, run_time)
NO_ELSEWHERE: cdy_rt.kernel.Table[str, str] = cdy_rt.kernel.TABLE_EMPTY

def load_macro_tops(builtins: cdy_rt.kernel.Table[str, core__Builtin], loaded: tuple[expand__Loaded, ...], tops: tuple[core__Top, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
    return interp_macros__macro_runner(elaborate__elaborate(check__type_check((cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda l: l.tops), loaded)) + tops), builtins)))

def add_loaded(loaded: tuple[expand__Loaded, ...], start: tuple[expand__Loaded, ...]) -> tuple[expand__Loaded, ...]:
    def _cdy_t868(acc: tuple[expand__Loaded, ...], l: expand__Loaded) -> tuple[expand__Loaded, ...]:
        if cdy_rt.primitives.list_any((lambda m: (m.key == l.key)), acc):
            return acc
        else:
            return (acc + (l,))
    return cdy_rt.primitives.list_fold(_cdy_t868, start, loaded)

def loaded_exports(loaded: tuple[expand__Loaded, ...], start: cdy_rt.kernel.Table[str, core__Exports]) -> cdy_rt.kernel.Table[str, core__Exports]:
    return cdy_rt.primitives.list_fold((lambda m, l: cdy_rt.kernel.table_set(m, l.key, l.exports)), start, loaded)

def implicit_imports(base: MacroBase, imps: tuple[include__Imp, ...], by_key: cdy_rt.kernel.Table[str, core__Exports]) -> tuple[core__Import, ...]:
    stems = cdy_rt.primitives.list_map((lambda imp: cdy_rt.kernel.table_at(by_key, imp.key).stem), imps)
    return cdy_rt.primitives.list_filter((lambda i: (not cdy_rt.primitives.list_contains(i.exports.stem, stems))), base.imports)

def file_imports(files: tuple[expand__MacroFile, ...]) -> tuple[core__Import, ...]:
    def _cdy_t869(f: expand__MacroFile) -> core__Import:
        modules = f.modules
        return core__Import(cdy_rt.primitives.at(modules, cdy_rt.primitives.int_sub(len(modules), 1)).exports, form__NOWHERE, prelude__None())
    return cdy_rt.primitives.list_map(_cdy_t869, files)

def program_tops(ready: tuple[expand__Ready, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[core__Top, ...]:
    return analyse_modules(ready, exports_by_key(ready), core__elsewhere_names(exports_of(ready)), builtins)

def exports_by_key(ready: tuple[expand__Ready, ...]) -> cdy_rt.kernel.Table[str, core__Exports]:
    return cdy_rt.primitives.list_fold((lambda m, r: cdy_rt.kernel.table_set(m, r.module.key, r.exports)), cdy_rt.kernel.TABLE_EMPTY, ready)

def exports_of(ready: tuple[expand__Ready, ...]) -> tuple[core__Exports, ...]:
    return cdy_rt.primitives.list_map((lambda r: r.exports), ready)

def analyse_modules(ready: tuple[expand__Ready, ...], by_key: cdy_rt.kernel.Table[str, core__Exports], elsewhere: cdy_rt.kernel.Table[str, str], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[core__Top, ...]:
    def _cdy_t870(r: expand__Ready) -> tuple[core__Top, ...]:
        macros = r.macros
        return core__analyse_module(r.forms, r.exports, imported(r.module.imports, by_key), elsewhere, builtins, macros, False, '')
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t870, ready))

def imported(imps: tuple[include__Imp, ...], by_key: cdy_rt.kernel.Table[str, core__Exports]) -> tuple[core__Import, ...]:
    return cdy_rt.primitives.list_map((lambda imp: core__Import(cdy_rt.kernel.table_at(by_key, imp.key), imp.pos, imp.only)), imps)

def load_macro_code(_cdy_path_107: str) -> None:
    ex = expander(expand__library_builtins(None))
    _file = ex.load_file(_cdy_path_107, ex, ())

def python_of(tops: tuple[core__Top, ...], top: str) -> str:
    stmts = lower__lower_program(tops, 0)
    globals_ = py_emit__global_names(tops, py_emit__Env(cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY, cdy_rt.kernel.TABLE_EMPTY, py_emit__generic_variants(tops), cdy_rt.kernel.SPELLINGS, cdy_rt.kernel.TABLE_EMPTY, py_emit__deft_field_types(tops), top))
    env = py_emit__bind_locals(py_emit__bound_locals(stmts, ()), globals_)
    return (py_emit__HEADER + py_emit__emit_imports(py_emit__PY_IMPORTS) + '\ncdy_rt.primitives.stop_on_panic()\n' + py_emit__emit_stmts(stmts, 0, env) + (py_emit__emit_main(env) if core__has_main(tops, top) else ''))

def translate_text(text: str) -> str:
    def _cdy_t872(_: None) -> str:
        builtins = expand__library_builtins(None)
        _cdy_t871 = expand__read_text(text, expander(builtins))
        ready = _cdy_t871[0]
        _ex = _cdy_t871[1]
        return translate_ready(ready, builtins)
    return cdy_rt.primitives.deeply(_cdy_t872)

def translate_file(_cdy_path_120: str) -> str:
    def _cdy_t874(_: None) -> str:
        builtins = expand__library_builtins(None)
        _cdy_t873 = expand__read_program(_cdy_path_120, expander(builtins))
        ready = _cdy_t873[0]
        _ex = _cdy_t873[1]
        return translate_ready(ready, builtins)
    return cdy_rt.primitives.deeply(_cdy_t874)

def interpret_file(_cdy_path_125: str, args: tuple[str, ...]) -> int:
    def _cdy_t876(_: None) -> tuple[tuple[core__Top, ...], str]:
        builtins = expand__library_builtins(None)
        _cdy_t875 = expand__read_program(_cdy_path_125, expander(builtins))
        ready = _cdy_t875[0]
        _ex = _cdy_t875[1]
        return interpretable(ready, builtins)
    return run_ready(cdy_rt.primitives.deeply(_cdy_t876), args)

def interpret_text(text: str, args: tuple[str, ...]) -> int:
    def _cdy_t878(_: None) -> tuple[tuple[core__Top, ...], str]:
        builtins = expand__library_builtins(None)
        _cdy_t877 = expand__read_text(text, expander(builtins))
        ready = _cdy_t877[0]
        _ex = _cdy_t877[1]
        return interpretable(ready, builtins)
    return run_ready(cdy_rt.primitives.deeply(_cdy_t878), args)

def interpretable(ready: tuple[expand__Ready, ...], builtins: cdy_rt.kernel.Table[str, core__Builtin]) -> tuple[tuple[core__Top, ...], str]:
    interp_builtins__check_interp_builtins(builtins)
    tops = elaborate__elaborate(check__type_check(program_tops(ready, builtins), builtins))
    errors = interp__uninterpreted(tops, interp_builtins__MACRO_BUILTINS)
    if (len(errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.at(errors, 0))
    else:
        return (tops, top_stem(ready))

def run_ready(_arg141: tuple[tuple[core__Top, ...], str], args: tuple[str, ...]) -> int:
    _cdy_t879 = _arg141
    tops = _cdy_t879[0]
    stem = _cdy_t879[1]
    return interp__interpret(tops, stem, args, interp_builtins__MACRO_BUILTINS)
USAGE: str = 'usage: cdy_translator.py [--check] FILE.cdy [OUT.py] | --interpret FILE.cdy [ARG ...] | --spec FILE.md ...'

def check_outputs(paths: tuple[str, ...]) -> str:
    if (len(paths) == 0):
        return ''
    else:
        return cdy_rt.primitives.target_check(paths)

def translate_to(src: str, out: str, check: bool) -> int:
    python = translate_file(src)
    cdy_rt.primitives.make_dirs(cdy_rt.primitives.path_dir(out))
    cdy_rt.primitives.spit(out, python)
    cdy_rt.primitives.put_err(('candy: ' + src + ' -> ' + out))
    if check:
        report = check_outputs((out,))
        if (report == ''):
            return 0
        else:
            cdy_rt.primitives.put_err(report)
            cdy_rt.primitives.put_err(('candy: ' + out + " fails the target's check"))
            return 1
    else:
        return 0
SPEC_RUNNER: spec_runner__Runner = spec_runner__Runner(translate_text, (lambda text: interpret_text(text, ())))

def main(args: tuple[str, ...]) -> int:
    if ((len(args) > 0) and (cdy_rt.primitives.at(args, 0) == '--interpret')):
        if (len(args) < 2):
            cdy_rt.primitives.put_err(USAGE)
            return 2
        else:
            return interpret_file(cdy_rt.primitives.at(args, 1), cdy_rt.primitives.list_drop(2, args))
    elif ((len(args) > 0) and (cdy_rt.primitives.at(args, 0) == '--spec')):
        if (len(args) < 2):
            cdy_rt.primitives.put_err(USAGE)
            return 2
        else:
            return spec_runner__run_files(SPEC_RUNNER, cdy_rt.primitives.list_drop(1, args))
    else:
        check = ((len(args) > 0) and (cdy_rt.primitives.at(args, 0) == '--check'))
        files = (cdy_rt.primitives.list_drop(1, args) if check else args)
        if ((len(files) == 0) or (len(files) > 2) or cdy_rt.primitives.starts_with(cdy_rt.primitives.at(files, 0), '--')):
            cdy_rt.primitives.put_err(USAGE)
            return 2
        else:
            src = cdy_rt.primitives.at(files, 0)
            out = (cdy_rt.primitives.at(files, 1) if (len(files) == 2) else cdy_rt.primitives.path_join('output', (cdy_rt.primitives.path_stem(src) + '.py')))
            return translate_to(src, out, check)


if __name__ == "__main__":
    cdy_rt.primitives.run_main(main)
