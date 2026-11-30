from __future__ import annotations

from collections.abc import Callable as _cdy_Callable, Mapping as _cdy_Mapping
from typing import Any as _cdy_Any, NamedTuple as _cdy_NamedTuple, cast as _cdy_cast
import math
import cdy_rt.spelling
import cdy_rt.primitives

cdy_rt.primitives.stop_on_panic()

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

def prelude__index_of[equatable](x: equatable, xs: tuple[equatable, ...]) -> prelude__Maybe[int]:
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

def read__read_forms(text: str) -> tuple[form__Form, ...]:
    return read__read_all(read__Source('', (), form__NOWHERE), text, read__skip(text, 0), ())

def read__read_source(file: str, text: str) -> tuple[form__Form, ...]:
    return read__read_all(read__Source(file, read__line_starts(text, 0, (0,)), form__Pos(file, 1, 1)), text, read__skip(text, 0), ())

def read__read_hole(text: str, where: form__Pos) -> tuple[form__Form, ...]:
    if (where.line == 0):
        return read__read_forms(text)
    else:
        return read__read_all(read__Source(where.file, read__line_starts(text, 0, (0,)), where), text, read__skip(text, 0), ())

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

def read__read_all(src: read__Source, text: str, pos: int, acc: tuple[form__Form, ...]) -> tuple[form__Form, ...]:
    while True:
        if (pos >= len(text)):
            return acc
        else:
            _cdy_t5 = read__read_form(src, text, pos)
            form = _cdy_t5[0]
            next_ = _cdy_t5[1]
            pos, acc = (read__skip(text, next_), (acc + (form,)))
            continue

def read__skip(text: str, pos: int) -> int:
    while True:
        if (pos >= len(text)):
            return pos
        elif cdy_rt.primitives.isspace(read__char_text(text, pos)):
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue
        elif (cdy_rt.primitives.char_at(text, pos) == ';'):
            pos = read__line_end(text, pos)
            continue
        else:
            return pos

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

def read__read_form(src: read__Source, text: str, pos: int) -> tuple[form__Form, int]:
    ch = cdy_rt.primitives.char_at(text, pos)
    if (ch == '('):
        return read__read_list(src, text, read__skip(text, cdy_rt.primitives.int_add(pos, 1)), (), pos)
    elif (ch == ')'):
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, 'unexpected )'))
    elif (ch == '"'):
        return read__read_str(src, text, cdy_rt.primitives.int_add(pos, 1), '', pos)
    elif (ch == '\\'):
        return read__read_char(src, text, pos)
    else:
        return read__read_atom(src, text, pos, read__word_end(text, pos))

def read__read_list(src: read__Source, text: str, pos: int, acc: tuple[form__Form, ...], start: int) -> tuple[form__Form, int]:
    while True:
        if (pos >= len(text)):
            return cdy_rt.primitives.fail(read__parse_error(src, text, start, '( is never closed'))
        elif (cdy_rt.primitives.char_at(text, pos) == ')'):
            return (form__Lst(acc, read__pos_at(src, start)), cdy_rt.primitives.int_add(pos, 1))
        else:
            _cdy_t6 = read__read_form(src, text, pos)
            form = _cdy_t6[0]
            next_ = _cdy_t6[1]
            pos, acc = (read__skip(text, next_), (acc + (form,)))
            continue

def read__read_char(src: read__Source, text: str, pos: int) -> tuple[form__Form, int]:
    if ((cdy_rt.primitives.int_add(pos, 1) < len(text)) and (not cdy_rt.primitives.isspace(read__char_text(text, cdy_rt.primitives.int_add(pos, 1)))) and read__ends_at(text, cdy_rt.primitives.int_add(pos, 2))):
        return (form__CharLit(cdy_rt.primitives.char_at(text, cdy_rt.primitives.int_add(pos, 1)), read__pos_at(src, pos)), cdy_rt.primitives.int_add(pos, 2))
    else:
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, 'a char is \\ and one character, then a delimiter'))

def read__read_atom(src: read__Source, text: str, pos: int, end: int) -> tuple[form__Form, int]:
    word = cdy_rt.primitives.substring(text, pos, end)
    kind = read__number_kind(word)
    if (kind != ''):
        return (read__number_form(src, text, pos, word, kind), end)
    elif (word == 'true'):
        return (form__BoolLit(True, read__pos_at(src, pos)), end)
    elif (word == 'false'):
        return (form__BoolLit(False, read__pos_at(src, pos)), end)
    elif read__symbol_start(read__char_text(text, pos)):
        stop = read__symbol_end(text, cdy_rt.primitives.int_add(pos, 1))
        name = cdy_rt.primitives.substring(text, pos, stop)
        if cdy_rt.primitives.str_contains('__', name):
            return cdy_rt.primitives.fail(read__parse_error(src, text, pos, "a name can't contain __ (only gensym makes such names)"))
        else:
            return (form__Sym(name, read__pos_at(src, pos)), stop)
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

def read__number_form(src: read__Source, text: str, pos: int, word: str, kind: str) -> form__Form:
    body = (word if ((kind == 'int') or (kind == 'double')) else cdy_rt.primitives.substring(word, 0, cdy_rt.primitives.int_sub(len(word), 1)))
    where = read__pos_at(src, pos)
    range_ = read__number_range(kind, body)
    if (range_ != ''):
        return cdy_rt.primitives.fail(read__parse_error(src, text, pos, (word + ' is out of range: ' + range_)))
    elif (kind == 'int'):
        return form__IntLit(cdy_rt.primitives.to_int(body), where)
    elif (kind == 'long'):
        return form__LongLit(cdy_rt.primitives.to_long(body), where)
    elif (kind == 'byte'):
        return form__ByteLit(cdy_rt.primitives.num_to_byte(cdy_rt.primitives.to_int(body)), where)
    elif (kind == 'double'):
        return form__DoubleLit(cdy_rt.primitives.to_float(body), where)
    else:
        return form__FloatLit(cdy_rt.primitives.num_to_float(cdy_rt.primitives.to_float(body)), where)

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

def read__read_str(src: read__Source, text: str, pos: int, acc: str, start: int) -> tuple[form__Form, int]:
    while True:
        if (pos >= len(text)):
            return cdy_rt.primitives.fail(read__parse_error(src, text, start, 'string is never closed'))
        elif (cdy_rt.primitives.char_at(text, pos) == '"'):
            return (form__Txt(acc, read__pos_at(src, start)), cdy_rt.primitives.int_add(pos, 1))
        elif (cdy_rt.primitives.char_at(text, pos) == '\\'):
            _cdy_t7 = read__escape(src, text, pos)
            ch = _cdy_t7[0]
            next_ = _cdy_t7[1]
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
    _cdy_t8 = read__row_col(text, 0, pos, 1, 1)
    row = _cdy_t8[0]
    col = _cdy_t8[1]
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

def syntax__read_shape(form: form__Form, where: str) -> tuple[syntax__Syntax, ...]:
    _cdy_t9: object = form
    if isinstance(_cdy_t9, form__Lst):
        items = _cdy_t9.items
        shape = cdy_rt.primitives.list_map((lambda item: syntax__read_syntax(item, where)), items)
        last = cdy_rt.primitives.int_sub(len(shape), 1)
        if cdy_rt.primitives.list_any((lambda i: (syntax__is_opt(cdy_rt.primitives.at(shape, i)) and (i < last))), cdy_rt.primitives.list_range(0, len(shape))):
            return cdy_rt.primitives.fail((where + 'special.cdy: (Opt c) and (Rest c) may only be last'))
        else:
            return shape
    else:
        return cdy_rt.primitives.fail((where + 'special.cdy: a shape is a list of syntax categories, (ModName (Opt (List Name)))'))

def syntax__is_opt(c: syntax__Syntax) -> bool:
    _cdy_t10: object = c
    if isinstance(_cdy_t10, syntax__SynOpt):
        return True
    elif isinstance(_cdy_t10, syntax__SynRest):
        return True
    else:
        return False

def syntax__read_syntax(form: form__Form, where: str) -> syntax__Syntax:
    items = form__list_items(form)
    head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    if (form__sym_name(form) == 'Name'):
        return syntax__SynName()
    elif (form__sym_name(form) == 'ModName'):
        return syntax__SynModName()
    elif (form__sym_name(form) == 'Type'):
        return syntax__SynType()
    elif (form__sym_name(form) == 'Pattern'):
        return syntax__SynPattern()
    elif (form__sym_name(form) == 'Expr'):
        return syntax__SynExpr()
    elif (form__sym_name(form) == 'Form'):
        return syntax__SynForm()
    elif ((head == 'List') and (len(items) == 2)):
        return syntax__SynList(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    elif ((head == 'Tup') and (len(items) > 1)):
        return syntax__SynTup(cdy_rt.primitives.list_map((lambda i: syntax__read_syntax(i, where)), prelude__rest(items)))
    elif ((head == 'Opt') and (len(items) == 2)):
        return syntax__SynOpt(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    elif ((head == 'Rest') and (len(items) == 2)):
        return syntax__SynRest(syntax__read_syntax(cdy_rt.primitives.at(items, 1), where))
    else:
        return cdy_rt.primitives.fail((where + 'special.cdy: a syntax category is Name, ModName, Type, Pattern, Expr, Form, (List c), (Tup c ...), (Opt c) or (Rest c)'))

def syntax__fits_shape(shape: tuple[syntax__Syntax, ...], args: tuple[form__Form, ...]) -> bool:
    if (len(shape) == 0):
        return (len(args) == 0)
    else:
        _cdy_t11: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t11, syntax__SynOpt):
            item = _cdy_t11.item
            return ((len(args) == 0) or syntax__fits_shape(((item,) + prelude__rest(shape)), args))
        elif isinstance(_cdy_t11, syntax__SynRest):
            _cdy_item_16 = _cdy_t11.item
            return cdy_rt.primitives.list_all((lambda f: syntax__fits_syntax(_cdy_item_16, f)), args)
        else:
            return ((len(args) > 0) and syntax__fits_syntax(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0)) and syntax__fits_shape(prelude__rest(shape), prelude__rest(args)))

def syntax__fits_syntax(c: syntax__Syntax, form: form__Form) -> bool:
    _cdy_t12: object = c
    if isinstance(_cdy_t12, syntax__SynName):
        return (form__sym_name(form) != '')
    elif isinstance(_cdy_t12, syntax__SynModName):
        return (form__sym_name(form) != '')
    elif isinstance(_cdy_t12, syntax__SynList):
        item = _cdy_t12.item
        _cdy_t13: object = form
        if isinstance(_cdy_t13, form__Lst):
            items = _cdy_t13.items
            return cdy_rt.primitives.list_all((lambda f: syntax__fits_syntax(item, f)), items)
        else:
            return False
    elif isinstance(_cdy_t12, syntax__SynTup):
        _cdy_items_23 = _cdy_t12.items
        _cdy_t14: object = form
        if isinstance(_cdy_t14, form__Lst):
            parts = _cdy_t14.items
            return syntax__fits_shape(_cdy_items_23, parts)
        else:
            return False
    elif isinstance(_cdy_t12, syntax__SynOpt):
        _cdy_item_25 = _cdy_t12.item
        return syntax__fits_syntax(_cdy_item_25, form)
    elif isinstance(_cdy_t12, syntax__SynRest):
        _cdy_item_26 = _cdy_t12.item
        return syntax__fits_syntax(_cdy_item_26, form)
    else:
        return True

def syntax__shape_text(name: str, shape: tuple[syntax__Syntax, ...]) -> str:
    return ('(' + cdy_rt.primitives.join(((name,) + cdy_rt.primitives.list_map(syntax__syntax_text, shape)), ' ') + ')')

def syntax__syntax_text(c: syntax__Syntax) -> str:
    _cdy_t15: object = c
    if isinstance(_cdy_t15, syntax__SynName):
        return 'Name'
    elif isinstance(_cdy_t15, syntax__SynModName):
        return 'ModName'
    elif isinstance(_cdy_t15, syntax__SynType):
        return 'Type'
    elif isinstance(_cdy_t15, syntax__SynPattern):
        return 'Pattern'
    elif isinstance(_cdy_t15, syntax__SynExpr):
        return 'Expr'
    elif isinstance(_cdy_t15, syntax__SynForm):
        return 'Form'
    elif isinstance(_cdy_t15, syntax__SynList):
        item = _cdy_t15.item
        return ('(' + syntax__syntax_text(item) + '*)')
    elif isinstance(_cdy_t15, syntax__SynTup):
        items = _cdy_t15.items
        return ('(' + cdy_rt.primitives.join(cdy_rt.primitives.list_map(syntax__syntax_text, items), ' ') + ')')
    elif isinstance(_cdy_t15, syntax__SynOpt):
        _cdy_item_32 = _cdy_t15.item
        return ('[' + syntax__syntax_text(_cdy_item_32) + ']')
    else:
        assert isinstance(_cdy_t15, syntax__SynRest)
        _cdy_item_33 = _cdy_t15.item
        return (syntax__syntax_text(_cdy_item_33) + '*')

def syntax__declared_shapes(decls: tuple[form__Form, ...]) -> _cdy_Mapping[str, tuple[syntax__Syntax, ...]]:
    def _cdy_t16(acc: _cdy_Mapping[str, tuple[syntax__Syntax, ...]], form: form__Form) -> _cdy_Mapping[str, tuple[syntax__Syntax, ...]]:
        items = form__list_items(form)
        if ((len(items) == 3) and (form__sym_name(cdy_rt.primitives.at(items, 0)) == 'special')):
            return cdy_rt.primitives.map_set(acc, form__sym_name(cdy_rt.primitives.at(items, 1)), syntax__read_shape(cdy_rt.primitives.at(items, 2), form__pos_text(form__form_pos(form))))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t16, {}, decls)

class include__Module(_cdy_NamedTuple):
    path: str
    key: str
    stem: str
    forms: tuple[form__Form, ...]
    imports: tuple[include__Imp, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(include__Module, 'Module', (), ('String', 'String', 'String', ('List', 'form.Form'), ('List', 'include.Imp')))

class include__Imp(_cdy_NamedTuple):
    key: str
    pos: form__Pos
    only: prelude__Maybe[tuple[form__Form, ...]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(include__Imp, 'Imp', (), ('String', 'form.Pos', ('prelude.Maybe', ('List', 'form.Form'))))

def include__prelude_module(key: str) -> tuple[tuple[str, include__Imp], ...]:
    _cdy_path_1 = include__library_path('prelude.cdy')
    prelude = cdy_rt.primitives.path_resolve(_cdy_path_1)
    if ((prelude == key) or include__is_declaration(key)):
        return ()
    else:
        return ((_cdy_path_1, include__Imp(prelude, form__NOWHERE, prelude__None())),)

def include__library_dir(_: None) -> str:
    return cdy_rt.primitives.module_dir(form__sym_name)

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

def include__unique_stems(modules: tuple[include__Module, ...], start: _cdy_Mapping[str, str]) -> bool:
    def _cdy_t17(seen: _cdy_Mapping[str, str], m: include__Module) -> _cdy_Mapping[str, str]:
        stem = m.stem
        if cdy_rt.primitives.map_has(seen, stem):
            return cdy_rt.primitives.fail(('import: two modules are named ' + stem + ': ' + cdy_rt.primitives.map_get(seen, stem, 'String') + ' and ' + m.path))
        else:
            return cdy_rt.primitives.map_set(seen, stem, m.path)
    _seen = cdy_rt.primitives.list_fold(_cdy_t17, start, modules)
    return True

def include__macro_import(form: form__Form, dir_: str) -> form__Form:
    items = form__list_items(form)
    pos = form__form_pos(form)
    if ((len(items) == 0) or (form__sym_name(cdy_rt.primitives.at(items, 0)) != 'import-macros')):
        return form
    elif ((len(items) == 2) and (form__sym_name(cdy_rt.primitives.at(items, 1)) != '')):
        return form__Lst((cdy_rt.primitives.at(items, 0), form__Txt(include__import_path('import-macros', dir_, form__sym_name(cdy_rt.primitives.at(items, 1)), pos), pos)), pos)
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + 'import-macros: expected (import-macros name)'))

def include__is_import(form: form__Form) -> bool:
    items = form__list_items(form)
    return ((len(items) > 0) and (form__sym_name(cdy_rt.primitives.at(items, 0)) == 'import'))
path = include__library_path('special.cdy')
include__SHAPES: _cdy_Mapping[str, tuple[syntax__Syntax, ...]] = syntax__declared_shapes(read__read_source(path, cdy_rt.primitives.slurp(path)))

def include__import_shape(_: None) -> tuple[syntax__Syntax, ...]:
    return cdy_rt.primitives.map_get(include__SHAPES, 'import', 'String')

def include__import_parts(shape: tuple[syntax__Syntax, ...], form: form__Form) -> tuple[str, prelude__Maybe[tuple[form__Form, ...]]]:
    args = prelude__rest(form__list_items(form))
    if (not syntax__fits_shape(shape, args)):
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'import: expected ' + syntax__shape_text('import', shape)))
    elif (len(args) == 1):
        return (form__sym_name(cdy_rt.primitives.at(args, 0)), prelude__None())
    else:
        return (form__sym_name(cdy_rt.primitives.at(args, 0)), prelude__Some(form__list_items(cdy_rt.primitives.at(args, 1))))

def include__declaration_modules(_: None) -> tuple[str, ...]:
    def _cdy_t18(acc: tuple[str, ...], key: str) -> tuple[str, ...]:
        parts = cdy_rt.primitives.split(key, '.')
        if ((len(parts) != 2) or (cdy_rt.primitives.at(parts, 0) == '') or cdy_rt.primitives.list_contains(cdy_rt.primitives.at(parts, 0), acc)):
            return acc
        else:
            return (acc + (cdy_rt.primitives.at(parts, 0),))
    return cdy_rt.primitives.list_fold(_cdy_t18, (), cdy_rt.primitives.map_keys(cdy_rt.spelling.SPELLINGS))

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

class core__Fmt(_cdy_NamedTuple):
    parts: tuple[core__FPart, ...]
    pos: form__Pos
    t: core__CType
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Fmt, 'Fmt', (), (('List', 'core.FPart'), 'form.Pos', 'core.CType'))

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
type core__Expr = core__Lit | core__Local | core__Global | core__Prim | core__Call | core__If | core__Do | core__Lambda | core__Tuple | core__ListOf | core__Fmt | core__Field | core__Assoc | core__MatchE | core__Temp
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
    _cdy_t19: object = c.pat
    if isinstance(_cdy_t19, core__PCon):
        m = _cdy_t19.module
        return m
    else:
        return ''

def core__clause_variant(c: core__Clause) -> str:
    _cdy_t20: object = c.pat
    if isinstance(_cdy_t20, core__PCon):
        v = _cdy_t20.name
        return v
    else:
        return ''

def core__clause_binds(c: core__Clause) -> tuple[tuple[str, core__Expr], ...]:
    _cdy_t21: object = c.pat
    if isinstance(_cdy_t21, core__PCon):
        fields = _cdy_t21.fields
        args = _cdy_t21.args
        def _cdy_t24(fa: tuple[str, core__Pat]) -> tuple[tuple[str, core__Expr], ...]:
            _cdy_t22 = fa
            f = _cdy_t22[0]
            a = _cdy_t22[1]
            _cdy_t23: object = a
            if isinstance(_cdy_t23, core__PBind):
                loc = _cdy_t23.local
                return ((f, loc),)
            else:
                return ()
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t24, cdy_rt.primitives.list_zip(fields, args)))
    else:
        return ()

def core__pat_locals(p: core__Pat) -> tuple[core__Expr, ...]:
    _cdy_t25: object = p
    if isinstance(_cdy_t25, core__PBind):
        loc = _cdy_t25.local
        return (loc,)
    elif isinstance(_cdy_t25, core__PTup):
        items = _cdy_t25.items
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__pat_locals, items))
    elif isinstance(_cdy_t25, core__PCon):
        args = _cdy_t25.args
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(core__pat_locals, args))
    else:
        return ()

class core__FText(_cdy_NamedTuple):
    text: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__FText, 'FText', (), ('String',))

class core__FHole(_cdy_NamedTuple):
    expr: core__Expr
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__FHole, 'FHole', (), ('core.Expr',))
type core__FPart = core__FText | core__FHole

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
type core__Top = core__TDeft | core__TDeftSum | core__TDef | core__TDefn | core__TExpr
core__NIL: core__Expr = core__Prim('nil', form__NOWHERE, core__ANY)

class core__Scope(_cdy_NamedTuple):
    env: _cdy_Mapping[str, core__Expr]
    parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]]
    here: form__Pos
    macros: _cdy_Mapping[str, form__Macro]
    quoting: bool
    names: _cdy_Mapping[str, core__Entry]
    qualifiers: _cdy_Mapping[str, bool]
    builtins: _cdy_Mapping[str, core__Builtin]
    marks: _cdy_Mapping[str, bool]
    helpers: str
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Scope, 'Scope', (), (('Map', 'String', 'core.Expr'), 'Fn', 'form.Pos', ('Map', 'String', 'form.Macro'), 'Bool', ('Map', 'String', 'core.Entry'), ('Map', 'String', 'Bool'), ('Map', 'String', 'core.Builtin'), ('Map', 'String', 'Bool'), 'String'))

def core__at_pos(scope: core__Scope, pos: form__Pos) -> core__Scope:
    if (pos.line == 0):
        return scope
    else:
        return scope._replace(here=pos)

def core__located(scope: core__Scope, msg: str) -> str:
    return (form__pos_text(scope.here) + msg)

def core__bind_local(scope: core__Scope, name: str, loc: core__Expr) -> core__Scope:
    if cdy_rt.primitives.map_has(scope.macros, name):
        return cdy_rt.primitives.fail(core__located(scope, (name + " is a macro, so it can't be bound")))
    elif (core__name_error(name) != ''):
        return cdy_rt.primitives.fail(core__located(scope, core__name_error(name)))
    else:
        return scope._replace(env=cdy_rt.primitives.map_set(scope.env, name, loc))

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
    elif (not cdy_rt.primitives.map_has(scope.qualifiers, cdy_rt.primitives.at(parts, 0))):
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
    if (cdy_rt.primitives.map_has(scope.names, name) and (not core__gives_way(name, scope))):
        _cdy_t26: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t26, core__Clash):
            modules = _cdy_t26.modules
            qualified = cdy_rt.primitives.list_map((lambda _cdy_m_35: (_cdy_m_35 + ('.' + name))), modules)
            return (name + ' is defined by ' + cdy_rt.primitives.join(modules, ' and ') + ': write ' + cdy_rt.primitives.join(qualified, ' or '))
        elif isinstance(_cdy_t26, core__Unlisted):
            m = _cdy_t26.module
            return (name + ': the import of ' + m + " doesn't list it: write " + m + '.' + name)
        elif isinstance(_cdy_t26, core__Private):
            _cdy_m_38 = _cdy_t26.module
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
    _cdy_t29 = (core__is_everyones(name, builtins) or core__is_builtin_type(name, builtins))
    if _cdy_t29:
        _cdy_t28: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t28, core__Unlisted):
            _cdy_t27 = True
        elif isinstance(_cdy_t28, core__Private):
            _cdy_t27 = True
        else:
            _cdy_t27 = False
        _cdy_t29 = _cdy_t27
    return _cdy_t29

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
type core__Entry = core__Value | core__Declared | core__Record | core__Sum | core__VariantOf | core__Elsewhere | core__Unlisted | core__Private | core__Clash

def core__entry_name(e: core__Entry) -> str:
    _cdy_t30: object = e
    if isinstance(_cdy_t30, core__Value):
        g = _cdy_t30.name
        return g
    elif isinstance(_cdy_t30, core__Declared):
        _cdy_g_44 = _cdy_t30.name
        return _cdy_g_44
    elif isinstance(_cdy_t30, core__Record):
        _cdy_g_45 = _cdy_t30.name
        return _cdy_g_45
    elif isinstance(_cdy_t30, core__Sum):
        _cdy_g_46 = _cdy_t30.name
        return _cdy_g_46
    elif isinstance(_cdy_t30, core__VariantOf):
        _cdy_g_47 = _cdy_t30.name
        return _cdy_g_47
    else:
        return ''

def core__entry_module(e: core__Entry) -> str:
    _cdy_t31: object = e
    if isinstance(_cdy_t31, core__Value):
        m = _cdy_t31.module
        return m
    elif isinstance(_cdy_t31, core__Declared):
        _cdy_m_50 = _cdy_t31.module
        return _cdy_m_50
    elif isinstance(_cdy_t31, core__Record):
        _cdy_m_51 = _cdy_t31.module
        return _cdy_m_51
    elif isinstance(_cdy_t31, core__Sum):
        _cdy_m_52 = _cdy_t31.module
        return _cdy_m_52
    elif isinstance(_cdy_t31, core__VariantOf):
        _cdy_m_53 = _cdy_t31.module
        return _cdy_m_53
    elif isinstance(_cdy_t31, core__Elsewhere):
        _cdy_m_54 = _cdy_t31.module
        return _cdy_m_54
    elif isinstance(_cdy_t31, core__Unlisted):
        _cdy_m_55 = _cdy_t31.module
        return _cdy_m_55
    elif isinstance(_cdy_t31, core__Private):
        _cdy_m_56 = _cdy_t31.module
        return _cdy_m_56
    else:
        assert isinstance(_cdy_t31, core__Clash)
        return ''

def core__is_top_value(name: str, scope: core__Scope) -> bool:
    _cdy_t34 = cdy_rt.primitives.map_has(scope.names, name)
    if _cdy_t34:
        _cdy_t33: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t33, core__Value):
            _cdy_t32 = True
        elif isinstance(_cdy_t33, core__Record):
            _cdy_t32 = True
        elif isinstance(_cdy_t33, core__VariantOf):
            _cdy_t32 = True
        else:
            _cdy_t32 = False
        _cdy_t34 = _cdy_t32
    return _cdy_t34

def core__is_sum(name: str, scope: core__Scope) -> bool:
    _cdy_t37 = cdy_rt.primitives.map_has(scope.names, name)
    if _cdy_t37:
        _cdy_t36: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t36, core__Sum):
            _cdy_t35 = True
        else:
            _cdy_t35 = False
        _cdy_t37 = _cdy_t35
    return _cdy_t37

def core__type_arity(name: str, scope: core__Scope) -> int:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t38: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t38, core__Record):
            arity = _cdy_t38.arity
            return arity
        elif isinstance(_cdy_t38, core__Sum):
            _cdy_arity_64 = _cdy_t38.arity
            return _cdy_arity_64
        else:
            return -1
    else:
        return -1

def core__declared_name(name: str, scope: core__Scope) -> str:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t39: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t39, core__Declared):
            m = _cdy_t39.module
            g = _cdy_t39.name
            return core__builtin_key(m, g)
        else:
            return ''
    else:
        return ''

def core__elsewhere_module(name: str, scope: core__Scope) -> str:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t40: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t40, core__Elsewhere):
            stem = _cdy_t40.module
            return stem
        else:
            return ''
    else:
        return ''

def core__is_variant(name: str, scope: core__Scope) -> bool:
    _cdy_t43 = cdy_rt.primitives.map_has(scope.names, name)
    if _cdy_t43:
        _cdy_t43 = (not cdy_rt.primitives.map_has(scope.env, name))
        if _cdy_t43:
            _cdy_t42: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
            if isinstance(_cdy_t42, core__VariantOf):
                _cdy_t41 = True
            else:
                _cdy_t41 = False
            _cdy_t43 = _cdy_t41
    return _cdy_t43

def core__variant_fields(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t44: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t44, core__VariantOf):
            fields = _cdy_t44.fields
            return fields
        else:
            return ()
    else:
        return ()

def core__variant_sum(name: str, scope: core__Scope) -> str:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t45: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t45, core__VariantOf):
            sum_ = _cdy_t45.sum_
            return sum_
        else:
            return ''
    else:
        return ''

def core__sibling_variants(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t46: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
        if isinstance(_cdy_t46, core__VariantOf):
            all_ = _cdy_t46.all_
            return all_
        else:
            return ()
    else:
        return ()

def core__analyse_expr(form: form__Form, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t47: object = form
    if isinstance(_cdy_t47, form__Sym):
        name = _cdy_t47.name
        pos = _cdy_t47.pos
        return (core__resolve(name, core__at_pos(scope, pos)), n)
    elif isinstance(_cdy_t47, form__Lst):
        items = _cdy_t47.items
        _cdy_pos_89 = _cdy_t47.pos
        return core__analyse_list(items, core__at_pos(scope, _cdy_pos_89), n)
    else:
        return (core__Lit(form, core__ANY), n)

def core__analyse_all(forms: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[tuple[core__Expr, ...], int]:
    def _cdy_t49(k: int, form: form__Form) -> tuple[int, core__Expr]:
        _cdy_t48 = core__analyse_expr(form, scope, k)
        e = _cdy_t48[0]
        k1 = _cdy_t48[1]
        return (k1, e)
    _cdy_t50 = cdy_rt.primitives.list_map_acc(_cdy_t49, n, forms)
    n1 = _cdy_t50[0]
    es = _cdy_t50[1]
    return (es, n1)

def core__resolve(name: str, scope: core__Scope) -> core__Expr:
    if cdy_rt.primitives.map_has(scope.env, name):
        return core__at_use(cdy_rt.primitives.map_get(scope.env, name, 'String'), scope.here)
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
    elif (core__elsewhere_module(name, scope) != ''):
        stem = core__elsewhere_module(name, scope)
        return cdy_rt.primitives.fail(core__located(scope, (name + ' is not defined here; ' + stem + " defines it, but this file doesn't import " + stem)))
    elif core__has_dot(name):
        return cdy_rt.primitives.fail(core__located(scope, core__qualified_error(name, scope)))
    else:
        return cdy_rt.primitives.fail(core__located(scope, ('unknown name ' + name)))

def core__at_use(e: core__Expr, pos: form__Pos) -> core__Expr:
    _cdy_t51: object = e
    if isinstance(_cdy_t51, core__Local):
        name = _cdy_t51.name
        id_ = _cdy_t51.id_
        return core__Local(name, id_, pos, core__ANY)
    else:
        return e

def core__global_of(name: str, scope: core__Scope) -> core__Expr:
    _cdy_t52 = core__global_ref(name, scope.names)
    module = _cdy_t52[0]
    own = _cdy_t52[1]
    return core__Global(module, own, scope.here, core__ANY)

def core__global_ref(name: str, names: _cdy_Mapping[str, core__Entry]) -> tuple[str, str]:
    e = (cdy_rt.primitives.map_get(names, name, 'String') if cdy_rt.primitives.map_has(names, name) else core__Clash(()))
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
    return ((not cdy_rt.primitives.map_has(scope.env, name)) and (core__is_special(name, scope.builtins) or cdy_rt.primitives.list_contains(name, core__BUILTIN_CONSTRUCTORS)))
core__BUILTIN_CONSTRUCTORS: tuple[str, ...] = ('List', 'Tup')

def core__analyse_list(items: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(items) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'empty form (): use empty-list for an empty list'))
    else:
        head = form__sym_name(cdy_rt.primitives.at(items, 0))
        if core__is_special_head(head, scope):
            return core__analyse_special(head, prelude__rest(items), scope, n)
        else:
            checked = core__check_variant_call(head, cdy_rt.primitives.int_sub(len(items), 1), scope)
            _cdy_t53 = core__analyse_expr(cdy_rt.primitives.at(items, 0), scope, n)
            callee = _cdy_t53[0]
            n1 = _cdy_t53[1]
            _cdy_t54 = core__analyse_all(prelude__rest(items), scope, n1)
            args = _cdy_t54[0]
            n2 = _cdy_t54[1]
            arity_ok = core__check_call(callee, len(args), scope)
            return (core__Call(callee, args, scope.here, core__ANY), n2)

def core__check_call(callee: core__Expr, count: int, scope: core__Scope) -> bool:
    _cdy_t55: object = callee
    if isinstance(_cdy_t55, core__Prim):
        name = _cdy_t55.name
        builtin = cdy_rt.primitives.map_get(scope.builtins, name, 'String')
        _cdy_t57: object = builtin
        if isinstance(_cdy_t57, core__Typed):
            type_ = _cdy_t57.type_
            _cdy_t56 = core__is_variadic(type_)
        else:
            _cdy_t56 = False
        rest_of_type = _cdy_t56
        _cdy_t59: object = builtin
        if isinstance(_cdy_t59, core__Typed):
            _cdy_type__137 = _cdy_t59.type_
            _cdy_t58 = core__fn_arity(_cdy_type__137)
        else:
            _cdy_t58 = -1
        arity = _cdy_t58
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

def core__analyse_special(head: str, args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (head == 'if'):
        return core__an_if(args, scope, n)
    elif (head == 'do'):
        return core__an_do(args, scope, n)
    elif (head == 'let'):
        return core__an_let(args, scope, n)
    elif (head == 'fn'):
        return core__an_fn(args, scope, n)
    elif (head == 'Tup'):
        return core__an_tup(args, scope, n)
    elif (head == 'List'):
        return core__an_list(args, scope, n)
    elif (head == 'format'):
        return core__an_format(args, scope, n)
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
    elif cdy_rt.primitives.list_contains(head, ('def', 'defn', 'deft', 'sig', 'private', 'import', 'import-macros', 'defmacro')):
        return cdy_rt.primitives.fail(core__located(scope, (head + ' is only allowed at top level')))
    else:
        return cdy_rt.primitives.fail(core__located(scope, (head + ' is not supported by the Candy translator yet')))

def core__an_if(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t60 = core__analyse_all(args, scope, n)
    parts = _cdy_t60[0]
    n1 = _cdy_t60[1]
    if (len(parts) == 2):
        return (core__If(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), core__NIL, scope.here, core__ANY), n1)
    elif (len(parts) == 3):
        return (core__If(cdy_rt.primitives.at(parts, 0), cdy_rt.primitives.at(parts, 1), cdy_rt.primitives.at(parts, 2), scope.here, core__ANY), n1)
    else:
        return cdy_rt.primitives.fail(core__located(scope, 'if: expected (if test then else?)'))

def core__is_else(form: form__Form) -> bool:
    return (form__sym_name(form) == 'else')

def core__an_do(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t61 = core__analyse_all(args, scope, n)
    body = _cdy_t61[0]
    n1 = _cdy_t61[1]
    if (len(body) == 0):
        return (core__NIL, n1)
    elif (len(body) == 1):
        return (cdy_rt.primitives.at(body, 0), n1)
    else:
        return (core__Do(body, scope.here, core__ANY), n1)

def core__an_let(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if ((len(args) != 2) or (not core__is_list_form(cdy_rt.primitives.at(args, 0)))):
        return cdy_rt.primitives.fail(core__located(scope, 'let: expected (let ((name init)*) body)'))
    else:
        return core__let_nest(form__list_items(cdy_rt.primitives.at(args, 0)), cdy_rt.primitives.at(args, 1), scope, n)

def core__is_list_form(form: form__Form) -> bool:
    _cdy_t62: object = form
    if isinstance(_cdy_t62, form__Lst):
        return True
    else:
        return False

def core__let_nest(bindings: tuple[form__Form, ...], body: form__Form, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(bindings) == 0):
        return core__analyse_expr(body, scope, n)
    else:
        items = form__list_items(cdy_rt.primitives.at(bindings, 0))
        pos = scope.here
        if (len(items) != 2):
            return cdy_rt.primitives.fail(core__located(scope, 'let: binding must be (name init)'))
        else:
            _cdy_t63 = core__analyse_expr(cdy_rt.primitives.at(items, 1), scope, n)
            init = _cdy_t63[0]
            n1 = _cdy_t63[1]
            target = cdy_rt.primitives.at(items, 0)
            _cdy_t64: object = target
            if isinstance(_cdy_t64, form__Lst):
                names = _cdy_t64.items
                if core__is_pattern_head((form__sym_name(cdy_rt.primitives.at(names, 0)) if (len(names) > 0) else ''), scope):
                    _cdy_t65 = core__analyse_pattern(target, scope, n1, 'let', core__NO_NAMES)
                    pat = _cdy_t65[0]
                    inner = _cdy_t65[1]
                    _cdy_n2_173 = _cdy_t65[2]
                    _seen = _cdy_t65[3]
                    checked = core__must_match_all(pat, 'let: the pattern', target)
                    _cdy_t66 = core__let_nest(prelude__rest(bindings), body, inner, _cdy_n2_173)
                    _cdy_more_176 = _cdy_t66[0]
                    n3 = _cdy_t66[1]
                    return (core__MatchE(init, (core__Clause(pat, _cdy_more_176),), (), pos, core__ANY), n3)
                else:
                    _cdy_t67 = core__tup_pats(names, scope, n1, 'let')
                    pats = _cdy_t67[0]
                    _cdy_inner_179 = _cdy_t67[1]
                    _cdy_n2_180 = _cdy_t67[2]
                    _cdy_t68 = core__let_nest(prelude__rest(bindings), body, _cdy_inner_179, _cdy_n2_180)
                    _cdy_more_181 = _cdy_t68[0]
                    _cdy_n3_182 = _cdy_t68[1]
                    return (core__MatchE(init, (core__Clause(core__PTup(pats), _cdy_more_181),), (), pos, core__ANY), _cdy_n3_182)
            else:
                name = form__sym_name(target)
                loc = core__Local(name, n1, form__form_pos(target), core__ANY)
                if ((name == '') or core__is_special(name, scope.builtins)):
                    return cdy_rt.primitives.fail(core__located(scope, 'let name must be a name, not a special form'))
                else:
                    _cdy_t69 = core__let_nest(prelude__rest(bindings), body, core__bind_local(scope, name, loc), cdy_rt.primitives.int_add(n1, 1))
                    more = _cdy_t69[0]
                    n2 = _cdy_t69[1]
                    return (core__Call(core__Lambda((loc,), more, pos, core__ANY), (init,), pos, core__ANY), n2)
core__NO_NAMES: tuple[str, ...] = ()

def core__is_pattern_head(head: str, scope: core__Scope) -> bool:
    return ((head == 'Tup') or core__is_variant(head, scope) or core__is_record(head, scope))

def core__must_match_all(pat: core__Pat, what: str, form: form__Form) -> bool:
    return (core__irrefutable(pat) or cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + what + " doesn't match every value: take it apart with match")))

def core__tup_pats(forms: tuple[form__Form, ...], scope: core__Scope, n: int, what: str) -> tuple[tuple[core__Pat, ...], core__Scope, int]:
    def _cdy_t71(state: tuple[core__Scope, int, tuple[str, ...]], form: form__Form) -> tuple[tuple[core__Scope, int, tuple[str, ...]], core__Pat]:
        _cdy_t70 = state
        _cdy_sc_198 = _cdy_t70[0]
        _cdy_k_199 = _cdy_t70[1]
        seen = _cdy_t70[2]
        name = form__sym_name(form)
        if (name == ''):
            return cdy_rt.primitives.fail(core__located(_cdy_sc_198, (what + ' name must be a name')))
        elif (name == '_'):
            return (state, core__PWild())
        elif cdy_rt.primitives.list_contains(name, seen):
            return cdy_rt.primitives.fail(core__located(_cdy_sc_198, (what + ': names in a pattern must be different')))
        else:
            loc = core__Local(name, _cdy_k_199, form__form_pos(form), core__ANY)
            return ((core__bind_local(_cdy_sc_198, name, loc), cdy_rt.primitives.int_add(_cdy_k_199, 1), (seen + (name,))), core__PBind(loc))
    _cdy_t72 = cdy_rt.primitives.list_map_acc(_cdy_t71, (scope, n, core__NO_NAMES), forms)
    last = _cdy_t72[0]
    pats = _cdy_t72[1]
    _cdy_t73 = last
    sc = _cdy_t73[0]
    k = _cdy_t73[1]
    _seen = _cdy_t73[2]
    return (pats, sc, k)

def core__an_fn(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) != 2):
        return cdy_rt.primitives.fail(core__located(scope, 'fn: expected (fn (args+) body), with exactly one body form'))
    else:
        _cdy_t74 = core__bind_params(form__list_items(cdy_rt.primitives.at(args, 0)), scope, n)
        params = _cdy_t74[0]
        inner = _cdy_t74[1]
        n1 = _cdy_t74[2]
        wraps = _cdy_t74[3]
        _cdy_t75 = core__analyse_expr(cdy_rt.primitives.at(args, 1), inner, n1)
        body = _cdy_t75[0]
        n2 = _cdy_t75[1]
        if (len(params) == 0):
            return cdy_rt.primitives.fail(core__located(scope, 'fn arguments: at least one is needed'))
        else:
            return (core__Lambda(params, core__with_param_pats(wraps, body, scope.here), scope.here, core__ANY), n2)

def core__an_tup(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'Tup: needs at least one item'))
    else:
        _cdy_t76 = core__analyse_all(args, scope, n)
        items = _cdy_t76[0]
        n1 = _cdy_t76[1]
        return (core__Tuple(items, scope.here, core__ANY), n1)

def core__an_list(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t77 = core__analyse_all(args, scope, n)
    items = _cdy_t77[0]
    n1 = _cdy_t77[1]
    return (core__ListOf(items, scope.here, core__ANY), n1)

def core__an_get(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if ((len(args) != 2) or (form__sym_name(cdy_rt.primitives.at(args, 1)) == '')):
        return cdy_rt.primitives.fail(core__located(scope, 'get: expected (get obj field)'))
    else:
        _cdy_t78 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        obj = _cdy_t78[0]
        n1 = _cdy_t78[1]
        return (core__Field(obj, form__sym_name(cdy_rt.primitives.at(args, 1)), scope.here, core__ANY), n1)

def core__an_assoc(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) < 3):
        return cdy_rt.primitives.fail(core__located(scope, 'assoc: expected (assoc obj field value ...)'))
    else:
        _cdy_t79 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        obj = _cdy_t79[0]
        n1 = _cdy_t79[1]
        _cdy_t80 = core__assoc_fields(prelude__rest(args), scope, n1, ())
        fields = _cdy_t80[0]
        n2 = _cdy_t80[1]
        return (core__Assoc(obj, fields, scope.here, core__ANY), n2)

def core__assoc_fields(forms: tuple[form__Form, ...], scope: core__Scope, n: int, acc: tuple[tuple[str, core__Expr], ...]) -> tuple[tuple[tuple[str, core__Expr], ...], int]:
    while True:
        if (len(forms) == 0):
            return (acc, n)
        elif (len(forms) == 1):
            return cdy_rt.primitives.fail(core__located(scope, 'assoc: expected (assoc obj field value ...)'))
        else:
            field = form__sym_name(cdy_rt.primitives.at(forms, 0))
            _cdy_t81 = core__analyse_expr(cdy_rt.primitives.at(forms, 1), scope, n)
            val = _cdy_t81[0]
            n1 = _cdy_t81[1]
            if (field == ''):
                return cdy_rt.primitives.fail(core__located(scope, 'assoc field must be a name'))
            else:
                forms, n, acc = (cdy_rt.primitives.list_drop(2, forms), n1, (acc + ((field, val),)))
                continue

def core__an_format(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) != 1):
        return cdy_rt.primitives.fail(core__located(scope, 'format: expected one string literal'))
    else:
        _cdy_t82: object = cdy_rt.primitives.at(args, 0)
        if isinstance(_cdy_t82, form__Txt):
            text = _cdy_t82.val
            where = _cdy_t82.pos
            _cdy_t83 = core__format_parts(text, where, 0, '', scope, n, ())
            parts = _cdy_t83[0]
            n1 = _cdy_t83[1]
            return (core__Fmt(parts, scope.here, core__ANY), n1)
        else:
            return cdy_rt.primitives.fail(core__located(scope, 'format: expected one string literal'))

def core__format_parts(text: str, where: form__Pos, pos: int, acc: str, scope: core__Scope, n: int, parts: tuple[core__FPart, ...]) -> tuple[tuple[core__FPart, ...], int]:
    while True:
        c = (cdy_rt.primitives.substring(text, pos, cdy_rt.primitives.int_add(pos, 1)) if (pos < len(text)) else '')
        next_ = (cdy_rt.primitives.substring(text, cdy_rt.primitives.int_add(pos, 1), cdy_rt.primitives.int_add(pos, 2)) if (cdy_rt.primitives.int_add(pos, 1) < len(text)) else '')
        if (c == ''):
            return (core__add_text(parts, acc), n)
        elif ((c == '{') and (next_ == '{')):
            pos, acc = (cdy_rt.primitives.int_add(pos, 2), (acc + '{'))
            continue
        elif ((c == '}') and (next_ == '}')):
            pos, acc = (cdy_rt.primitives.int_add(pos, 2), (acc + '}'))
            continue
        elif (c == '}'):
            return cdy_rt.primitives.fail(core__located(scope, 'format: unmatched } (write }} for a brace)'))
        elif (c == '{'):
            end = core__hole_end(text, cdy_rt.primitives.int_add(pos, 1), scope)
            forms = scope.parse(cdy_rt.primitives.substring(text, cdy_rt.primitives.int_add(pos, 1), end), core__text_pos(text, cdy_rt.primitives.int_add(pos, 1), where))
            if (len(forms) != 1):
                return cdy_rt.primitives.fail(core__located(scope, 'format: a {hole} must hold exactly one form'))
            else:
                _cdy_t84 = core__analyse_expr(cdy_rt.primitives.at(forms, 0), scope, n)
                e = _cdy_t84[0]
                n1 = _cdy_t84[1]
                pos, acc, n, parts = (cdy_rt.primitives.int_add(end, 1), '', n1, (core__add_text(parts, acc) + (core__FHole(e),)))
                continue
        else:
            pos, acc = (cdy_rt.primitives.int_add(pos, 1), (acc + c))
            continue

def core__text_pos(text: str, pos: int, where: form__Pos) -> form__Pos:
    if (where.line == 0):
        return where
    else:
        before = cdy_rt.primitives.substring(text, 0, pos)
        lines = cdy_rt.primitives.split(before, '\n')
        last = cdy_rt.primitives.at(lines, cdy_rt.primitives.int_sub(len(lines), 1))
        if (len(lines) == 1):
            return form__Pos(where.file, where.line, cdy_rt.primitives.int_add(cdy_rt.primitives.int_add(where.col, 1), pos))
        else:
            return form__Pos(where.file, cdy_rt.primitives.int_add(where.line, cdy_rt.primitives.int_sub(len(lines), 1)), cdy_rt.primitives.int_add(len(last), 1))

def core__hole_end(text: str, pos: int, scope: core__Scope) -> int:
    while True:
        if (pos >= len(text)):
            return cdy_rt.primitives.fail(core__located(scope, 'format: unmatched { (write {{ for a brace)'))
        elif (cdy_rt.primitives.substring(text, pos, cdy_rt.primitives.int_add(pos, 1)) == '}'):
            return pos
        elif (cdy_rt.primitives.substring(text, pos, cdy_rt.primitives.int_add(pos, 1)) == '{'):
            return cdy_rt.primitives.fail(core__located(scope, "format: a {hole} can't hold a brace"))
        else:
            pos = cdy_rt.primitives.int_add(pos, 1)
            continue

def core__add_text(parts: tuple[core__FPart, ...], text: str) -> tuple[core__FPart, ...]:
    if (text == ''):
        return parts
    else:
        return (parts + (core__FText(text),))

def core__an_match(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    if (len(args) < 2):
        return cdy_rt.primitives.fail(core__located(scope, 'match: expected (match subject (pattern expr)+ (else expr)?)'))
    else:
        _cdy_t85 = core__analyse_expr(cdy_rt.primitives.at(args, 0), scope, n)
        subject = _cdy_t85[0]
        n1 = _cdy_t85[1]
        _cdy_t86 = core__match_clauses(prelude__rest(args), scope, n1, core__MatchE(subject, (), (), scope.here, core__ANY), '')
        m = _cdy_t86[0]
        n2 = _cdy_t86[1]
        checked = core__check_coverage(prelude__rest(args), m, scope)
        return (m, n2)
core__PATTERN_HELP: str = 'a pattern is a name, _, a literal, (Tup p ...) or (Variant p ...)'

def core__analyse_pattern(form: form__Form, scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[core__Pat, core__Scope, int, tuple[str, ...]]:
    _cdy_t87: object = form
    if isinstance(_cdy_t87, form__Sym):
        name = _cdy_t87.name
        pos = _cdy_t87.pos
        if (name == '_'):
            return (core__PWild(), scope, n, seen)
        elif (core__use_error(name, scope) != ''):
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
    elif isinstance(_cdy_t87, form__Lst):
        items = _cdy_t87.items
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        if (head == 'Tup'):
            if (len(items) == 1):
                return cdy_rt.primitives.fail(core__located(scope, (what + ': a (Tup p+) pattern needs at least one item')))
            else:
                _cdy_t88 = core__analyse_patterns(prelude__rest(items), scope, n, what, seen)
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
            return core__con_pattern(head, prelude__rest(items), scope, n, what, seen)
        else:
            return cdy_rt.primitives.fail(core__located(scope, (what + ': ' + head + ' is not a variant of a sum type')))
    else:
        return (core__PLit(core__Lit(form, core__ANY)), scope, n, seen)

def core__analyse_patterns(forms: tuple[form__Form, ...], scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[tuple[core__Pat, ...], core__Scope, int, tuple[str, ...]]:
    def _cdy_t91(state: tuple[core__Scope, int, tuple[str, ...]], f: form__Form) -> tuple[tuple[core__Scope, int, tuple[str, ...]], core__Pat]:
        _cdy_t89 = state
        _cdy_sc_306 = _cdy_t89[0]
        _cdy_k_307 = _cdy_t89[1]
        _cdy_sn_308 = _cdy_t89[2]
        _cdy_t90 = core__analyse_pattern(f, _cdy_sc_306, _cdy_k_307, what, _cdy_sn_308)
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
    return (pats, sc, k, sn)

def core__con_pattern(name: str, args: tuple[form__Form, ...], scope: core__Scope, n: int, what: str, seen: tuple[str, ...]) -> tuple[core__Pat, core__Scope, int, tuple[str, ...]]:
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
    _cdy_t98 = cdy_rt.primitives.map_has(scope.names, name)
    if _cdy_t98:
        _cdy_t98 = (not cdy_rt.primitives.map_has(scope.env, name))
        if _cdy_t98:
            _cdy_t97: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
            if isinstance(_cdy_t97, core__Record):
                _cdy_t96 = True
            else:
                _cdy_t96 = False
            _cdy_t98 = _cdy_t96
    return _cdy_t98

def core__record_fields(name: str, scope: core__Scope) -> tuple[str, ...]:
    if cdy_rt.primitives.map_has(scope.names, name):
        _cdy_t99: object = cdy_rt.primitives.map_get(scope.names, name, 'String')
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

def core__pattern_variant(form: form__Form, scope: core__Scope) -> str:
    _cdy_t102: object = form
    if isinstance(_cdy_t102, form__Lst):
        items = _cdy_t102.items
        _cdy_t101 = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    else:
        _cdy_t101 = form__sym_name(form)
    head = _cdy_t101
    if core__is_variant(head, scope):
        return head
    else:
        return ''

def core__check_coverage(forms: tuple[form__Form, ...], m: core__Expr, scope: core__Scope) -> bool:
    _cdy_t103: object = m
    if isinstance(_cdy_t103, core__MatchE):
        clauses = _cdy_t103.clauses
        default = _cdy_t103.default
        pairs = cdy_rt.primitives.list_zip(cdy_rt.primitives.list_take(len(clauses), forms), clauses)
        def _cdy_t106(state: tuple[bool, tuple[str, ...]], fc: tuple[form__Form, core__Clause]) -> tuple[bool, tuple[str, ...]]:
            _cdy_t104 = state
            all_done = _cdy_t104[0]
            cov = _cdy_t104[1]
            _cdy_t105 = fc
            f = _cdy_t105[0]
            c = _cdy_t105[1]
            p = c.pat
            v = core__pattern_variant(core__first_item(f), scope)
            if (all_done or ((v != '') and cdy_rt.primitives.list_contains(core__bare_name(v), cov))):
                return cdy_rt.primitives.fail((form__pos_text(form__form_pos(f)) + 'match: this clause is never reached: a clause above it matches all it does'))
            elif core__irrefutable(p):
                return (True, cov)
            elif ((v != '') and cdy_rt.primitives.list_all(core__irrefutable, core__con_args(p))):
                return (False, (cov + (core__bare_name(v),)))
            else:
                return state
        _cdy_t107 = cdy_rt.primitives.list_fold(_cdy_t106, (False, core__NO_NAMES), pairs)
        done = _cdy_t107[0]
        covered = _cdy_t107[1]
        def _cdy_t108(acc: str, f: form__Form) -> str:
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

def core__match_clauses(forms: tuple[form__Form, ...], scope: core__Scope, n: int, m: core__Expr, sum_: str) -> tuple[core__Expr, int]:
    while True:
        if (len(forms) == 0):
            return (m, n)
        else:
            items = form__list_items(cdy_rt.primitives.at(forms, 0))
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
                _cdy_n1_382 = _cdy_t111[2]
                _seen = _cdy_t111[3]
                _cdy_t112 = core__analyse_expr(cdy_rt.primitives.at(items, 1), inner, _cdy_n1_382)
                body = _cdy_t112[0]
                n2 = _cdy_t112[1]
                forms, n, m, sum_ = (prelude__rest(forms), n2, core__add_clause(m, core__Clause(pat, body)), (sum_ if (vsum == '') else vsum))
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

def core__an_quo(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    checked = core__needs_form('quo', scope)
    if (len(args) != 1):
        return cdy_rt.primitives.fail(core__located(scope, 'quo: expected (quo form)'))
    else:
        return (core__quoted(cdy_rt.primitives.at(args, 0)), n)

def core__an_quasi(args: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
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

def core__quoted(form: form__Form) -> core__Expr:
    _cdy_t116: object = form
    if isinstance(_cdy_t116, form__Sym):
        name = _cdy_t116.name
        return core__Call(core__Global(core__FORM, 'Sym', form__NOWHERE, core__ANY), (core__Lit(form__Txt(name, form__NOWHERE), core__ANY), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)
    elif isinstance(_cdy_t116, form__Lst):
        items = _cdy_t116.items
        return core__Call(core__Global(core__FORM, 'Lst', form__NOWHERE, core__ANY), (core__form_list(cdy_rt.primitives.list_map(core__quoted, items)), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)
    else:
        return core__Call(core__Global(core__FORM, core__literal_variant(form), form__NOWHERE, core__ANY), (core__Lit(form, core__ANY), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), form__NOWHERE, core__ANY)

def core__form_list(items: tuple[core__Expr, ...]) -> core__Expr:
    if (len(items) == 0):
        return core__Prim('empty-list', form__NOWHERE, core__ANY)
    else:
        return core__ListOf(items, form__NOWHERE, core__ANY)

def core__literal_variant(form: form__Form) -> str:
    _cdy_t117: object = form
    if isinstance(_cdy_t117, form__Txt):
        return 'Txt'
    elif isinstance(_cdy_t117, form__IntLit):
        return 'IntLit'
    elif isinstance(_cdy_t117, form__LongLit):
        return 'LongLit'
    elif isinstance(_cdy_t117, form__ByteLit):
        return 'ByteLit'
    elif isinstance(_cdy_t117, form__FloatLit):
        return 'FloatLit'
    elif isinstance(_cdy_t117, form__DoubleLit):
        return 'DoubleLit'
    elif isinstance(_cdy_t117, form__CharLit):
        return 'CharLit'
    elif isinstance(_cdy_t117, form__BoolLit):
        return 'BoolLit'
    else:
        return cdy_rt.primitives.fail('quo: not a literal')

def core__head_name(form: form__Form) -> str:
    return form__sym_name(core__first_item(form))

def core__quasi_form(form: form__Form, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    head = core__head_name(form)
    here = core__at_pos(scope, form__form_pos(form))
    if (head == 'unq'):
        return core__unq_arg(form, here, n)
    elif (head == 'unq-sp'):
        return cdy_rt.primitives.fail(core__located(here, 'unq-sp: only inside a list in quasi'))
    elif (head == 'quasi'):
        return cdy_rt.primitives.fail(core__located(here, "quasi: a quasi inside a quasi isn't supported yet"))
    elif core__is_list_form(form):
        return core__quasi_list(form__list_items(form), here, n)
    else:
        return (core__quoted(core__hygienic(form, scope)), n)

def core__hygienic(form: form__Form, scope: core__Scope) -> form__Form:
    _cdy_t118: object = form
    if isinstance(_cdy_t118, form__Sym):
        name = _cdy_t118.name
        pos = _cdy_t118.pos
        names = scope.names
        if core__names_own(name, names):
            return core__module_name(form, cdy_rt.primitives.map_get(names, name, 'String'), scope)
        elif (core__is_everyones(name, scope.builtins) and (not cdy_rt.primitives.map_has(scope.macros, name))):
            return form__Sym(('system.' + name), pos)
        else:
            return form
    else:
        return form

def core__names_own(name: str, names: _cdy_Mapping[str, core__Entry]) -> bool:
    _cdy_t121 = cdy_rt.primitives.map_has(names, name)
    if _cdy_t121:
        _cdy_t120: object = cdy_rt.primitives.map_get(names, name, 'String')
        if isinstance(_cdy_t120, core__Unlisted):
            _cdy_t119 = False
        elif isinstance(_cdy_t120, core__Elsewhere):
            _cdy_t119 = False
        else:
            _cdy_t119 = True
        _cdy_t121 = _cdy_t119
    return _cdy_t121

def core__module_name(form: form__Form, e: core__Entry, scope: core__Scope) -> form__Form:
    m = core__entry_module(e)
    name = form__sym_name(form)
    pos = form__form_pos(form)
    if core__is_prelude_value(e):
        return form__Sym(('prelude.' + name), pos)
    elif ((scope.helpers != '') and (m == scope.helpers)):
        return cdy_rt.primitives.fail((form__pos_text(pos) + name + ': a helper of ' + m + ", which runs only while translating, can't be in a template; unquote its result"))
    elif cdy_rt.primitives.map_has(scope.marks, m):
        return form__Sym(('__' + (m + ('.' + core__entry_name(e)))), pos)
    else:
        return form

def core__is_prelude_value(e: core__Entry) -> bool:
    _cdy_t122: object = e
    if isinstance(_cdy_t122, core__Value):
        m = _cdy_t122.module
        return (m == core__PRELUDE)
    else:
        return False
core__PRELUDE: str = 'prelude'

def core__unq_arg(form: form__Form, scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    items = form__list_items(form)
    if (len(items) != 2):
        return cdy_rt.primitives.fail(core__located(scope, (core__head_name(form) + ': expected (' + core__head_name(form) + ' expr)')))
    else:
        return core__analyse_expr(cdy_rt.primitives.at(items, 1), scope, n)

def core__quasi_list(items: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[core__Expr, int]:
    _cdy_t123 = core__quasi_parts(items, scope, n, (), ())
    parts = _cdy_t123[0]
    n1 = _cdy_t123[1]
    here = scope.here
    return (core__Call(core__Global(core__FORM, 'Lst', form__NOWHERE, core__ANY), (core__join_parts(parts, here), core__Global(core__FORM, 'NOWHERE', form__NOWHERE, core__ANY)), here, core__ANY), n1)

def core__quasi_parts(items: tuple[form__Form, ...], scope: core__Scope, n: int, run: tuple[core__Expr, ...], parts: tuple[core__Expr, ...]) -> tuple[tuple[core__Expr, ...], int]:
    while True:
        if (len(items) == 0):
            return (core__close_run(run, parts, scope.here), n)
        else:
            item = cdy_rt.primitives.at(items, 0)
            if (core__head_name(item) == 'unq-sp'):
                _cdy_t124 = core__unq_arg(item, core__at_pos(scope, form__form_pos(item)), n)
                e = _cdy_t124[0]
                n1 = _cdy_t124[1]
                items, n, run, parts = (prelude__rest(items), n1, (), (core__close_run(run, parts, scope.here) + (e,)))
                continue
            else:
                _cdy_t125 = core__quasi_form(item, scope, n)
                _cdy_e_453 = _cdy_t125[0]
                _cdy_n1_454 = _cdy_t125[1]
                items, n, run = (prelude__rest(items), _cdy_n1_454, (run + (_cdy_e_453,)))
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

def core__analyse_type(form: form__Form) -> core__CType:
    _cdy_t126: object = form
    if isinstance(_cdy_t126, form__Sym):
        name = _cdy_t126.name
        if (core__is_lower(name) and (not core__has_dot(name))):
            return core__TVar(name)
        else:
            return core__TCon(core__SYSTEM, name, ())
    elif isinstance(_cdy_t126, form__Lst):
        items = _cdy_t126.items
        if (len(items) == 0):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'bad type ()'))
        elif (form__sym_name(cdy_rt.primitives.at(items, 0)) == 'Fn'):
            if (len(items) == 3):
                return core__TFn(cdy_rt.primitives.list_map(core__analyse_type, form__list_items(cdy_rt.primitives.at(items, 1))), core__analyse_type(cdy_rt.primitives.at(items, 2)))
            else:
                return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'bad function type: expected (Fn (Arg+) Ret)'))
        elif (form__sym_name(cdy_rt.primitives.at(items, 0)) == 'Rest'):
            if (len(items) == 2):
                return core__TCon(core__SYSTEM, 'Rest', (core__analyse_type(cdy_rt.primitives.at(items, 1)),))
            else:
                return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'bad rest type: expected (Rest Type)'))
        else:
            return core__TCon(core__SYSTEM, form__sym_name(cdy_rt.primitives.at(items, 0)), cdy_rt.primitives.list_map(core__analyse_type, prelude__rest(items)))
    else:
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'bad type'))
core__CONSTRAINTS: _cdy_Mapping[str, tuple[str, ...]] = cdy_rt.primitives.map_from((('number', ('Int', 'Long', 'Byte', 'Float', 'Double')), ('integer', ('Int', 'Long', 'Byte')), ('float', ('Float', 'Double')), ('comparable', ('Int', 'Long', 'Byte', 'Float', 'Double', 'String', 'Char')), ('appendable', ('String', 'List')), ('equatable', ())))

def core__constraint_of(name: str) -> str:
    parts = cdy_rt.primitives.split(name, ':')
    base = (cdy_rt.primitives.at(parts, 1) if (len(parts) == 2) else core__trim_digits(name))
    if cdy_rt.primitives.map_has(core__CONSTRAINTS, base):
        return base
    else:
        return ''

def core__trim_digits(s: str) -> str:
    while True:
        if ((len(s) > 0) and cdy_rt.primitives.list_contains(cdy_rt.primitives.substring(s, cdy_rt.primitives.int_sub(len(s), 1), len(s)), ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9'))):
            s = cdy_rt.primitives.substring(s, 0, cdy_rt.primitives.int_sub(len(s), 1))
            continue
        else:
            return s

class core__Prog(_cdy_NamedTuple):
    out: tuple[core__Top, ...]
    sigs: _cdy_Mapping[str, core__CType]
    n: int
    defs: _cdy_Mapping[str, bool]
    defined: _cdy_Mapping[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Prog, 'Prog', (), (('List', 'core.Top'), ('Map', 'String', 'core.CType'), 'Int', ('Map', 'String', 'Bool'), ('Map', 'String', 'Bool')))

def core__top_names(forms: tuple[form__Form, ...]) -> _cdy_Mapping[str, bool]:
    def _cdy_t127(acc: _cdy_Mapping[str, bool], form: form__Form) -> _cdy_Mapping[str, bool]:
        items = form__list_items(form)
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            return core__add_name(form__sym_name(cdy_rt.primitives.at(items, 1)), form__form_pos(cdy_rt.primitives.at(items, 1)), acc)
        elif ((head == 'deft') and core__is_sum_body(cdy_rt.primitives.list_drop(2, items))):
            return core__add_names(core__variant_names(cdy_rt.primitives.list_drop(2, items)), form__form_pos(cdy_rt.primitives.at(items, 1)), cdy_rt.primitives.map_set(core__add_name(core__deft_name(cdy_rt.primitives.at(items, 1)), form__form_pos(cdy_rt.primitives.at(items, 1)), acc), core__deft_name(cdy_rt.primitives.at(items, 1)), False))
        elif (head == 'deft'):
            return core__add_name(core__deft_name(cdy_rt.primitives.at(items, 1)), form__form_pos(cdy_rt.primitives.at(items, 1)), acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t127, {}, forms)

def core__add_name(name: str, pos: form__Pos, acc: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    if cdy_rt.primitives.map_has(acc, name):
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('defined more than once: ' + name)))
    else:
        return cdy_rt.primitives.map_set(acc, name, True)

def core__add_names(names: tuple[str, ...], pos: form__Pos, start: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, name: core__add_name(name, pos, acc)), start, names)

def core__is_sum_body(body: tuple[form__Form, ...]) -> bool:
    return ((len(body) > 0) and core__all_variant_forms(body))

def core__all_variant_forms(body: tuple[form__Form, ...]) -> bool:
    while True:
        if (len(body) == 0):
            return True
        elif (form__sym_name(core__first_item(cdy_rt.primitives.at(body, 0))) == ''):
            return False
        else:
            body = prelude__rest(body)
            continue

def core__first_item(form: form__Form) -> form__Form:
    items = form__list_items(form)
    if (len(items) == 0):
        return form__Lst((), form__NOWHERE)
    else:
        return cdy_rt.primitives.at(items, 0)

def core__variant_names(body: tuple[form__Form, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda v: form__sym_name(core__first_item(v))), body)

def core__field_names(fields: tuple[form__Form, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda field: form__sym_name(core__first_item(field))), fields)

def core__deft_name(form: form__Form) -> str:
    _cdy_t128: object = form
    if isinstance(_cdy_t128, form__Lst):
        items = _cdy_t128.items
        if (len(items) == 0):
            return ''
        else:
            return form__sym_name(cdy_rt.primitives.at(items, 0))
    else:
        return form__sym_name(form)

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
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__BType, 'BType', (), ('Int',))
type core__Builtin = core__Special | core__Typed | core__BType

def core__is_everyones(name: str, builtins: _cdy_Mapping[str, core__Builtin]) -> bool:
    _cdy_t131 = cdy_rt.primitives.map_has(builtins, name)
    if _cdy_t131:
        _cdy_t130: object = cdy_rt.primitives.map_get(builtins, name, 'String')
        if isinstance(_cdy_t130, core__Typed):
            m = _cdy_t130.module
            _cdy_t129 = (m == 'system')
        else:
            _cdy_t129 = False
        _cdy_t131 = _cdy_t129
    return _cdy_t131

def core__declaring_module(name: str, builtins: _cdy_Mapping[str, core__Builtin]) -> str:
    def _cdy_t133(_cdy_key_496: str) -> str:
        _cdy_t132: object = cdy_rt.primitives.map_get(builtins, _cdy_key_496, 'String')
        if isinstance(_cdy_t132, core__Typed):
            m = _cdy_t132.module
            return m
        else:
            return core__SYSTEM
    owner = _cdy_t133
    found = prelude__find((lambda _cdy_key_499: ((owner(_cdy_key_499) != core__SYSTEM) and (_cdy_key_499 == core__global_key(owner(_cdy_key_499), name)))), cdy_rt.primitives.map_keys(builtins))
    _cdy_t134 = found
    if isinstance(_cdy_t134, prelude__Some):
        key: str = _cdy_t134.v
        return owner(key)
    elif isinstance(_cdy_t134, prelude__None):
        return ''

def core__is_builtin_type(name: str, builtins: _cdy_Mapping[str, core__Builtin]) -> bool:
    _cdy_t137 = cdy_rt.primitives.map_has(builtins, name)
    if _cdy_t137:
        _cdy_t136: object = cdy_rt.primitives.map_get(builtins, name, 'String')
        if isinstance(_cdy_t136, core__BType):
            _cdy_t135 = True
        else:
            _cdy_t135 = False
        _cdy_t137 = _cdy_t135
    return _cdy_t137

def core__is_special(name: str, builtins: _cdy_Mapping[str, core__Builtin]) -> bool:
    _cdy_t140 = cdy_rt.primitives.map_has(builtins, name)
    if _cdy_t140:
        _cdy_t139: object = cdy_rt.primitives.map_get(builtins, name, 'String')
        if isinstance(_cdy_t139, core__Special):
            _cdy_t138 = True
        else:
            _cdy_t138 = False
        _cdy_t140 = _cdy_t138
    return _cdy_t140

def core__read_builtins(decls: tuple[form__Form, ...], files: tuple[tuple[str, tuple[form__Form, ...]], ...], spellings: _cdy_Mapping[str, tuple[str, str, str]]) -> _cdy_Mapping[str, core__Builtin]:
    def _cdy_t142(acc: _cdy_Mapping[str, core__Builtin], file: tuple[str, tuple[form__Form, ...]]) -> _cdy_Mapping[str, core__Builtin]:
        _cdy_t141 = file
        name = _cdy_t141[0]
        forms = _cdy_t141[1]
        return core__read_sigs(name, forms, spellings, acc)
    builtins = cdy_rt.primitives.list_fold(_cdy_t142, core__read_decls(decls, spellings), files)
    _cdy_t145 = cdy_rt.primitives.map_keys(spellings)
    def _cdy_t144(f: tuple[str, tuple[form__Form, ...]]) -> str:
        _cdy_t143 = f
        name = _cdy_t143[0]
        return name
    checked = core__all_declared(_cdy_t145, builtins, cdy_rt.primitives.list_map(_cdy_t144, files))
    return builtins

def core__spelling_py(spellings: _cdy_Mapping[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.primitives.map_has(spellings, name):
        _cdy_t146 = cdy_rt.primitives.map_get(spellings, name, 'String')
        py = _cdy_t146[0]
        _kind = _cdy_t146[1]
        _value = _cdy_t146[2]
        return py
    else:
        return ''

def core__spelling_kind(spellings: _cdy_Mapping[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.primitives.map_has(spellings, name):
        _cdy_t147 = cdy_rt.primitives.map_get(spellings, name, 'String')
        _py = _cdy_t147[0]
        kind = _cdy_t147[1]
        _value = _cdy_t147[2]
        return kind
    else:
        return ''

def core__spelling_value(spellings: _cdy_Mapping[str, tuple[str, str, str]], name: str) -> str:
    if cdy_rt.primitives.map_has(spellings, name):
        _cdy_t148 = cdy_rt.primitives.map_get(spellings, name, 'String')
        _py = _cdy_t148[0]
        _kind = _cdy_t148[1]
        value = _cdy_t148[2]
        return value
    else:
        return ''
core__SPECIAL_KINDS: tuple[str, ...] = ('',)
core__TYPED_KINDS: tuple[str, ...] = ('call', 'value', 'index')
core__OPERATOR_KINDS: tuple[str, ...] = ('binop', 'compare', 'boolop', 'unary')
core__TYPE_KINDS: tuple[str, ...] = ('type',)

def core__read_decls(forms: tuple[form__Form, ...], spellings: _cdy_Mapping[str, tuple[str, str, str]]) -> _cdy_Mapping[str, core__Builtin]:
    def _cdy_t150(acc: _cdy_Mapping[str, core__Builtin], form: form__Form) -> _cdy_Mapping[str, core__Builtin]:
        items = form__list_items(form)
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        name = (form__sym_name(cdy_rt.primitives.at(items, 1)) if (len(items) > 1) else '')
        where = form__pos_text(form__form_pos(form))
        decl = (('', core__Special()) if (name == '') else (('special', core__Special()) if ((head == 'special') and (len(items) == 2)) else (('special', core__Special()) if ((head == 'special') and (len(items) == 3) and core__shape_read(cdy_rt.primitives.at(items, 2), where)) else ('', core__Special()))))
        _cdy_t149 = decl
        class_ = _cdy_t149[0]
        kind = _cdy_t149[1]
        if (class_ == ''):
            return cdy_rt.primitives.fail((where + 'special.cdy: expected (special name) or (special name shape)'))
        elif cdy_rt.primitives.map_has(acc, name):
            return cdy_rt.primitives.fail((where + 'special.cdy: ' + name + ' is declared more than once'))
        elif (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, name), core__kinds_of(class_))):
            return cdy_rt.primitives.fail(((where + 'special.cdy: ' + name + " is a special form, so spelling.py can't spell it") if (class_ == 'special') else (where + 'special.cdy: ' + name + ' has no ' + class_ + ' entry in spelling.py')))
        else:
            return cdy_rt.primitives.map_set(acc, name, kind)
    return cdy_rt.primitives.list_fold(_cdy_t150, {}, forms)

def core__shape_read(form: form__Form, where: str) -> bool:
    return (len(syntax__read_shape(form, where)) >= 0)

def core__kinds_of(class_: str) -> tuple[str, ...]:
    if (class_ == 'special'):
        return core__SPECIAL_KINDS
    else:
        return core__TYPED_KINDS

def core__read_sigs(file: str, all_: tuple[form__Form, ...], spellings: _cdy_Mapping[str, tuple[str, str, str]], start: _cdy_Mapping[str, core__Builtin]) -> _cdy_Mapping[str, core__Builtin]:
    def _cdy_t151(acc: _cdy_Mapping[str, core__Builtin], form: form__Form) -> _cdy_Mapping[str, core__Builtin]:
        items = form__list_items(form)
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
        name = (form__sym_name(cdy_rt.primitives.at(items, 1)) if ((len(items) == 3) and (head == 'sig')) else '')
        key = core__builtin_key(cdy_rt.primitives.path_stem(file), name)
        where = (form__pos_text(form__form_pos(form)) + file)
        if ((head == 'deft') and (file == 'system.cdy')):
            return core__read_type(form, items, where, spellings, acc)
        elif (head == 'deft'):
            return cdy_rt.primitives.fail((where + ': only system.cdy declares types'))
        elif ((name == '') and (file == 'system.cdy')):
            return cdy_rt.primitives.fail((where + ': expected (sig name Type) or (deft Name)'))
        elif (name == ''):
            return cdy_rt.primitives.fail((where + ': expected (sig name Type)'))
        elif cdy_rt.primitives.map_has(acc, key):
            return cdy_rt.primitives.fail((where + ': ' + name + ' is already declared'))
        elif (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, key), (core__TYPED_KINDS + core__OPERATOR_KINDS))):
            return cdy_rt.primitives.fail((where + ': ' + key + ' has no Python mapping in spelling.py'))
        else:
            return cdy_rt.primitives.map_set(acc, key, core__Typed(core__analyse_type(cdy_rt.primitives.at(items, 2)), cdy_rt.primitives.path_stem(file)))
    return cdy_rt.primitives.list_fold(_cdy_t151, start, (all_ if (file == 'system.cdy') else core__declarations(all_)))

def core__declarations(forms: tuple[form__Form, ...]) -> tuple[form__Form, ...]:
    defined = core__def_names(forms)
    return cdy_rt.primitives.list_filter((lambda form: core__is_declaration_form(form, defined)), forms)

def core__definitions(forms: tuple[form__Form, ...]) -> tuple[form__Form, ...]:
    defined = core__def_names(forms)
    return cdy_rt.primitives.list_filter((lambda form: (not core__is_declaration_form(form, defined))), forms)

def core__is_declaration_form(form: form__Form, defined: _cdy_Mapping[str, bool]) -> bool:
    items = form__list_items(form)
    head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    if (head == 'sig'):
        return (not ((len(items) == 3) and cdy_rt.primitives.map_has(defined, form__sym_name(cdy_rt.primitives.at(items, 1)))))
    elif (head == 'deft'):
        return (len(items) == 2)
    else:
        return False

def core__read_type(form: form__Form, items: tuple[form__Form, ...], where: str, spellings: _cdy_Mapping[str, tuple[str, str, str]], acc: _cdy_Mapping[str, core__Builtin]) -> _cdy_Mapping[str, core__Builtin]:
    header = (cdy_rt.primitives.at(items, 1) if (len(items) == 2) else form)
    _cdy_t153: object = header
    if isinstance(_cdy_t153, form__Lst):
        xs = _cdy_t153.items
        _cdy_t152 = xs
    elif isinstance(_cdy_t153, form__Sym):
        _cdy_t152 = (header,)
    else:
        _cdy_t152 = ()
    parts = _cdy_t152
    name = (form__sym_name(cdy_rt.primitives.at(parts, 0)) if (len(parts) > 0) else '')
    tvars = (prelude__rest(parts) if (len(parts) > 0) else ())
    if ((name == '') or core__is_lower(name) or (not core__all_lower(tvars))):
        return cdy_rt.primitives.fail((where + ': expected (deft Name) or (deft (Name a ...))'))
    elif cdy_rt.primitives.map_has(acc, name):
        return cdy_rt.primitives.fail((where + ': ' + name + ' is already declared'))
    elif (not cdy_rt.primitives.list_contains(core__spelling_kind(spellings, name), core__TYPE_KINDS)):
        return cdy_rt.primitives.fail((where + ': ' + name + ' has no Python type in spelling.py'))
    else:
        return cdy_rt.primitives.map_set(acc, name, core__BType(len(tvars)))

def core__all_lower(forms: tuple[form__Form, ...]) -> bool:
    while True:
        if (len(forms) == 0):
            return True
        elif (not core__is_lower(form__sym_name(cdy_rt.primitives.at(forms, 0)))):
            return False
        else:
            forms = prelude__rest(forms)
            continue

def core__all_declared(names: tuple[str, ...], builtins: _cdy_Mapping[str, core__Builtin], files: tuple[str, ...]) -> bool:
    while True:
        if (len(names) == 0):
            return True
        elif (not cdy_rt.primitives.map_has(builtins, cdy_rt.primitives.at(names, 0))):
            return cdy_rt.primitives.fail(('spelling.py: ' + cdy_rt.primitives.at(names, 0) + ' is declared in none of special.cdy, ' + cdy_rt.primitives.join(files, ', ')))
        else:
            names = prelude__rest(names)
            continue

class core__Exports(_cdy_NamedTuple):
    stem: str
    names: _cdy_Mapping[str, core__Entry]
    privates: _cdy_Mapping[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Exports, 'Exports', (), ('String', ('Map', 'String', 'core.Entry'), ('Map', 'String', 'Bool')))

def core__module_exports(forms: tuple[form__Form, ...], stem: str) -> core__Exports:
    names = core__module_names(forms, stem)
    return core__Exports(stem, names, core__private_names(forms, names, {}))

def core__declared_exports(forms: tuple[form__Form, ...], stem: str) -> core__Exports:
    return core__Exports(stem, core__declared_names(core__declarations(forms), stem, {}), {})

def core__with_declared(own: core__Exports, forms: tuple[form__Form, ...], stem: str) -> core__Exports:
    return own._replace(names=core__declared_names(core__declarations(forms), stem, own.names))

def core__declared_names(forms: tuple[form__Form, ...], stem: str, start: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    def _cdy_t154(acc: _cdy_Mapping[str, core__Entry], form: form__Form) -> _cdy_Mapping[str, core__Entry]:
        name = form__sym_name(cdy_rt.primitives.at(form__list_items(form), 1))
        return cdy_rt.primitives.map_set(acc, name, core__Declared(stem, name))
    return cdy_rt.primitives.list_fold(_cdy_t154, start, forms)

def core__private_names(forms: tuple[form__Form, ...], names: _cdy_Mapping[str, core__Entry], start: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    def _cdy_t155(acc: _cdy_Mapping[str, bool], form: form__Form) -> _cdy_Mapping[str, bool]:
        items = form__list_items(form)
        if ((len(items) > 0) and (form__sym_name(cdy_rt.primitives.at(items, 0)) == 'private')):
            return cdy_rt.primitives.list_fold((lambda acc1, item: core__add_private(item, names, acc1)), acc, prelude__rest(items))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t155, start, forms)

def core__add_private(item: form__Form, names: _cdy_Mapping[str, core__Entry], acc: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    name = form__sym_name(item)
    where = form__pos_text(form__form_pos(item))
    if (name == ''):
        return cdy_rt.primitives.fail((where + 'private: expected (private name ...)'))
    elif (not cdy_rt.primitives.map_has(names, name)):
        return cdy_rt.primitives.fail((where + 'private: ' + name + " isn't defined in this file"))
    elif cdy_rt.primitives.map_has(acc, name):
        return cdy_rt.primitives.fail((where + 'private: ' + name + ' is listed twice'))
    else:
        _cdy_t156: object = cdy_rt.primitives.map_get(names, name, 'String')
        if isinstance(_cdy_t156, core__VariantOf):
            sum_ = _cdy_t156.sum_
            return cdy_rt.primitives.fail((where + 'private: ' + name + ' is a variant, private only with its type: (private ' + sum_ + ')'))
        elif isinstance(_cdy_t156, core__Sum):
            variants = _cdy_t156.variants
            return cdy_rt.primitives.list_fold((lambda a, v: cdy_rt.primitives.map_set(a, v, True)), cdy_rt.primitives.map_set(acc, name, True), variants)
        else:
            return cdy_rt.primitives.map_set(acc, name, True)

def core__module_names(forms: tuple[form__Form, ...], stem: str) -> _cdy_Mapping[str, core__Entry]:
    def _cdy_t157(acc: _cdy_Mapping[str, core__Entry], form: form__Form) -> _cdy_Mapping[str, core__Entry]:
        items = form__list_items(form)
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            name = form__sym_name(cdy_rt.primitives.at(items, 1))
            return core__add_entry(name, form__form_pos(cdy_rt.primitives.at(items, 1)), core__Value(stem, name), acc)
        elif (head == 'deft'):
            return core__add_deft(items, stem, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t157, {}, forms)

def core__add_deft(items: tuple[form__Form, ...], stem: str, acc: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    name = core__deft_name(cdy_rt.primitives.at(items, 1))
    pos = form__form_pos(cdy_rt.primitives.at(items, 1))
    _cdy_t159: object = cdy_rt.primitives.at(items, 1)
    if isinstance(_cdy_t159, form__Lst):
        xs = _cdy_t159.items
        _cdy_t158 = cdy_rt.primitives.int_sub(len(xs), 1)
    else:
        _cdy_t158 = 0
    arity = _cdy_t158
    body = cdy_rt.primitives.list_drop(2, items)
    if core__is_sum_body(body):
        def _cdy_t160(acc1: _cdy_Mapping[str, core__Entry], v: form__Form) -> _cdy_Mapping[str, core__Entry]:
            v_items = form__list_items(v)
            vname = form__sym_name(cdy_rt.primitives.at(v_items, 0))
            fields = (core__field_names(form__list_items(cdy_rt.primitives.at(v_items, 1))) if (len(v_items) == 2) else ())
            return core__add_entry(vname, pos, core__VariantOf(stem, vname, name, fields, core__variant_names(body)), acc1)
        return cdy_rt.primitives.list_fold(_cdy_t160, core__add_entry(name, pos, core__Sum(stem, name, arity, core__variant_names(body)), acc), body)
    else:
        return core__add_entry(name, pos, core__Record(stem, name, arity, core__record_field_names(body)), acc)

def core__record_field_names(body: tuple[form__Form, ...]) -> tuple[str, ...]:
    if (len(body) == 1):
        return core__field_names(form__list_items(cdy_rt.primitives.at(body, 0)))
    else:
        return ()

def core__add_entry(name: str, pos: form__Pos, e: core__Entry, acc: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    if (core__name_error(name) != ''):
        return cdy_rt.primitives.fail((form__pos_text(pos) + core__name_error(name)))
    elif cdy_rt.primitives.map_has(acc, name):
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('defined more than once: ' + name)))
    else:
        return cdy_rt.primitives.map_set(acc, name, e)

def core__analyse_program(forms: tuple[form__Form, ...], imports: tuple[core__Import, ...], builtins: _cdy_Mapping[str, core__Builtin], parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]], macros: _cdy_Mapping[str, form__Macro], quoting: bool) -> tuple[core__Top, ...]:
    return core__analyse_module(forms, core__module_exports(forms, ''), imports, {}, builtins, parse, macros, quoting, '')

class core__Import(_cdy_NamedTuple):
    exports: core__Exports
    pos: form__Pos
    only: prelude__Maybe[tuple[form__Form, ...]]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(core__Import, 'Import', (), ('core.Exports', 'form.Pos', ('prelude.Maybe', ('List', 'form.Form'))))

def core__analyse_module(forms: tuple[form__Form, ...], own: core__Exports, imports: tuple[core__Import, ...], elsewhere: _cdy_Mapping[str, str], builtins: _cdy_Mapping[str, core__Builtin], parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]], macros: _cdy_Mapping[str, form__Macro], quoting: bool, helpers: str) -> tuple[core__Top, ...]:
    names = core__with_own(core__with_imports(imports, core__with_system(builtins, core__elsewhere_entries(elsewhere))), own)
    qualifiers = core__qualifiers_of(imports, cdy_rt.primitives.map_set({}, core__SYSTEM, True))
    scope = core__Scope({}, parse, form__NOWHERE, macros, quoting, names, qualifiers, builtins, core__marks_of(quoting, own, imports, helpers), helpers)
    prog = core__analyse_tops(forms, scope, core__Prog((), {}, 0, core__def_names(forms), {}))
    return core__rename_tops(prog.out, names)

def core__marks_of(quoting: bool, own: core__Exports, imports: tuple[core__Import, ...], helpers: str) -> _cdy_Mapping[str, bool]:
    if quoting:
        stem = own.stem
        written = cdy_rt.primitives.list_filter((lambda imp: (imp.pos.line != 0)), imports)
        start = (cdy_rt.primitives.map_set({}, stem, True) if ((helpers == '') and (stem != '')) else {})
        return core__qualifiers_of(written, start)
    else:
        return {}

def core__qualifiers_of(imports: tuple[core__Import, ...], start: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, imp: cdy_rt.primitives.map_set(acc, imp.exports.stem, True)), start, imports)

def core__with_system(builtins: _cdy_Mapping[str, core__Builtin], names: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    def _cdy_t161(acc: _cdy_Mapping[str, core__Entry], name: str) -> _cdy_Mapping[str, core__Entry]:
        if (core__is_everyones(name, builtins) or core__is_builtin_type(name, builtins)):
            return cdy_rt.primitives.map_set(acc, (core__SYSTEM + ('.' + name)), core__Declared(core__SYSTEM, name))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t161, names, cdy_rt.primitives.map_keys(builtins))

def core__elsewhere_entries(elsewhere: _cdy_Mapping[str, str]) -> _cdy_Mapping[str, core__Entry]:
    return cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.primitives.map_set(acc, name, core__Elsewhere(cdy_rt.primitives.map_get(elsewhere, name, 'String')))), {}, cdy_rt.primitives.map_keys(elsewhere))

def core__with_imports(imports: tuple[core__Import, ...], names: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    return cdy_rt.primitives.list_fold((lambda acc, imp: core__import_names(imp, acc)), names, imports)

def core__import_names(imp: core__Import, start: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    ex = imp.exports
    stem = ex.stem
    listed = core__listed_names(imp)
    qualified = cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.primitives.map_set(acc, (stem + ('.' + name)), (core__Private(stem) if cdy_rt.primitives.map_has(ex.privates, name) else cdy_rt.primitives.map_get(ex.names, name, 'String')))), start, cdy_rt.primitives.map_keys(ex.names))
    def _cdy_t162(acc: _cdy_Mapping[str, core__Entry], name: str) -> _cdy_Mapping[str, core__Entry]:
        if cdy_rt.primitives.map_has(ex.privates, name):
            return core__hidden_entry(name, core__Private(stem), acc)
        elif cdy_rt.primitives.list_contains(name, listed):
            return core__import_entry(name, cdy_rt.primitives.map_get(ex.names, name, 'String'), stem, acc)
        else:
            return core__hidden_entry(name, core__Unlisted(stem), acc)
    return cdy_rt.primitives.list_fold(_cdy_t162, qualified, cdy_rt.primitives.map_keys(ex.names))

def core__listed_names(imp: core__Import) -> tuple[str, ...]:
    ex = imp.exports
    _cdy_t163 = imp.only
    if isinstance(_cdy_t163, prelude__Some):
        forms: tuple[form__Form, ...] = _cdy_t163.v
        def _cdy_t164(acc: tuple[str, ...], form: form__Form) -> tuple[str, ...]:
            name = form__sym_name(form)
            where = form__pos_text(form__form_pos(form))
            if (not cdy_rt.primitives.map_has(ex.names, name)):
                return cdy_rt.primitives.fail((where + 'import: ' + ex.stem + " doesn't define " + name))
            elif cdy_rt.primitives.map_has(ex.privates, name):
                return cdy_rt.primitives.fail((where + 'import: ' + name + ' is private to ' + ex.stem))
            elif cdy_rt.primitives.list_contains(name, acc):
                return cdy_rt.primitives.fail((where + 'import: ' + name + ' is listed twice'))
            else:
                return (acc + (name,))
        return cdy_rt.primitives.list_fold(_cdy_t164, (), forms)
    elif isinstance(_cdy_t163, prelude__None):
        return cdy_rt.primitives.list_filter((lambda name: (not cdy_rt.primitives.map_has(ex.privates, name))), cdy_rt.primitives.map_keys(ex.names))

def core__hidden_entry(name: str, e: core__Entry, acc: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    if cdy_rt.primitives.map_has(acc, name):
        _cdy_t165: object = cdy_rt.primitives.map_get(acc, name, 'String')
        if isinstance(_cdy_t165, core__Elsewhere):
            return cdy_rt.primitives.map_set(acc, name, e)
        else:
            return acc
    else:
        return cdy_rt.primitives.map_set(acc, name, e)

def core__import_entry(name: str, e: core__Entry, stem: str, acc: _cdy_Mapping[str, core__Entry]) -> _cdy_Mapping[str, core__Entry]:
    if cdy_rt.primitives.map_has(acc, name):
        old = cdy_rt.primitives.map_get(acc, name, 'String')
        _cdy_t166: object = old
        if isinstance(_cdy_t166, core__Elsewhere):
            return cdy_rt.primitives.map_set(acc, name, e)
        elif isinstance(_cdy_t166, core__Unlisted):
            return cdy_rt.primitives.map_set(acc, name, e)
        elif isinstance(_cdy_t166, core__Private):
            return cdy_rt.primitives.map_set(acc, name, e)
        elif isinstance(_cdy_t166, core__Clash):
            modules = _cdy_t166.modules
            return cdy_rt.primitives.map_set(acc, name, (old if cdy_rt.primitives.list_contains(stem, modules) else core__Clash((modules + (stem,)))))
        else:
            return cdy_rt.primitives.map_set(acc, name, (e if (core__entry_module(old) == stem) else core__Clash((core__entry_module(old), stem))))
    else:
        return cdy_rt.primitives.map_set(acc, name, e)

def core__with_own(names: _cdy_Mapping[str, core__Entry], own: core__Exports) -> _cdy_Mapping[str, core__Entry]:
    return core__put_all(own.names, cdy_rt.primitives.map_keys(own.names), names)

def core__put_all[a](m: _cdy_Mapping[str, a], keys: tuple[str, ...], start: _cdy_Mapping[str, a]) -> _cdy_Mapping[str, a]:
    return cdy_rt.primitives.list_fold((lambda acc, key: cdy_rt.primitives.map_set(acc, key, cdy_rt.primitives.map_get(m, key, 'String'))), start, keys)

def core__elsewhere_names(exports: tuple[core__Exports, ...]) -> _cdy_Mapping[str, str]:
    def _cdy_t167(acc: _cdy_Mapping[str, str], ex: core__Exports) -> _cdy_Mapping[str, str]:
        public = cdy_rt.primitives.list_filter((lambda name: (not cdy_rt.primitives.map_has(ex.privates, name))), cdy_rt.primitives.map_keys(ex.names))
        return core__put_all(core__stems_for(public, ex.stem), public, acc)
    return cdy_rt.primitives.list_fold(_cdy_t167, {}, exports)

def core__stems_for(names: tuple[str, ...], stem: str) -> _cdy_Mapping[str, str]:
    return cdy_rt.primitives.list_fold((lambda acc, name: cdy_rt.primitives.map_set(acc, name, stem)), {}, names)

def core__rename_tops(tops: tuple[core__Top, ...], names: _cdy_Mapping[str, core__Entry]) -> tuple[core__Top, ...]:
    return cdy_rt.primitives.list_map((lambda top: core__rename_top(top, names)), tops)

def core__rename_top(top: core__Top, names: _cdy_Mapping[str, core__Entry]) -> core__Top:
    _cdy_t168: object = top
    if isinstance(_cdy_t168, core__TDeft):
        name = _cdy_t168.name
        tvars = _cdy_t168.tvars
        fields = _cdy_t168.fields
        return core__TDeft(core__top_module(name, names), name, tvars, core__rename_fields(fields, names))
    elif isinstance(_cdy_t168, core__TDeftSum):
        _cdy_name_730 = _cdy_t168.name
        _cdy_tvars_731 = _cdy_t168.tvars
        variants = _cdy_t168.variants
        return core__TDeftSum(core__top_module(_cdy_name_730, names), _cdy_name_730, _cdy_tvars_731, core__rename_variants(variants, names))
    elif isinstance(_cdy_t168, core__TDef):
        _cdy_name_733 = _cdy_t168.name
        init = _cdy_t168.init
        t = _cdy_t168.t
        pos = _cdy_t168.pos
        return core__TDef(core__top_module(_cdy_name_733, names), _cdy_name_733, init, core__rename_type(t, names), pos)
    elif isinstance(_cdy_t168, core__TDefn):
        _cdy_name_737 = _cdy_t168.name
        params = _cdy_t168.params
        body = _cdy_t168.body
        _cdy_t_740 = _cdy_t168.t
        _cdy_pos_741 = _cdy_t168.pos
        return core__TDefn(core__top_module(_cdy_name_737, names), _cdy_name_737, params, body, core__rename_type(_cdy_t_740, names), _cdy_pos_741)
    else:
        assert isinstance(_cdy_t168, core__TExpr)
        return top

def core__rename_variants(variants: tuple[core__Variant, ...], names: _cdy_Mapping[str, core__Entry]) -> tuple[core__Variant, ...]:
    return cdy_rt.primitives.list_map((lambda v: core__Variant(v.name, core__rename_fields(v.fields, names))), variants)

def core__top_module(name: str, names: _cdy_Mapping[str, core__Entry]) -> str:
    _cdy_t169 = core__global_ref(name, names)
    module = _cdy_t169[0]
    _own = _cdy_t169[1]
    return module

def core__rename_fields(fields: tuple[tuple[str, core__CType], ...], names: _cdy_Mapping[str, core__Entry]) -> tuple[tuple[str, core__CType], ...]:
    def _cdy_t171(field: tuple[str, core__CType]) -> tuple[str, core__CType]:
        _cdy_t170 = field
        name = _cdy_t170[0]
        t = _cdy_t170[1]
        return (name, core__rename_type(t, names))
    return cdy_rt.primitives.list_map(_cdy_t171, fields)

def core__rename_type(t: core__CType, names: _cdy_Mapping[str, core__Entry]) -> core__CType:
    _cdy_t172: object = t
    if isinstance(_cdy_t172, core__TCon):
        name = _cdy_t172.name
        args = _cdy_t172.args
        _cdy_t173 = core__global_ref(name, names)
        module = _cdy_t173[0]
        own = _cdy_t173[1]
        return core__TCon(module, own, core__rename_types(args, names))
    elif isinstance(_cdy_t172, core__TVar):
        return t
    else:
        assert isinstance(_cdy_t172, core__TFn)
        params = _cdy_t172.params
        ret = _cdy_t172.ret
        return core__TFn(core__rename_types(params, names), core__rename_type(ret, names))

def core__rename_types(types: tuple[core__CType, ...], names: _cdy_Mapping[str, core__Entry]) -> tuple[core__CType, ...]:
    return cdy_rt.primitives.list_map((lambda t: core__rename_type(t, names)), types)

def core__def_names(forms: tuple[form__Form, ...]) -> _cdy_Mapping[str, bool]:
    def _cdy_t174(acc: _cdy_Mapping[str, bool], form: form__Form) -> _cdy_Mapping[str, bool]:
        items = form__list_items(form)
        head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 1) else '')
        if ((head == 'def') or (head == 'defn')):
            return cdy_rt.primitives.map_set(acc, form__sym_name(cdy_rt.primitives.at(items, 1)), True)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t174, {}, forms)

def core__analyse_tops(forms: tuple[form__Form, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    while True:
        if (len(forms) == 0):
            return prog
        else:
            forms, prog = (prelude__rest(forms), core__analyse_top(cdy_rt.primitives.at(forms, 0), scope, prog))
            continue

def core__add_top(prog: core__Prog, top: core__Top, n: int) -> core__Prog:
    return prog._replace(out=(prog.out + (top,)), n=n)

def core__mark_defined(prog: core__Prog, name: str) -> core__Prog:
    return prog._replace(defined=cdy_rt.primitives.map_set(prog.defined, name, True))

def core__analyse_top(form: form__Form, scope: core__Scope, prog: core__Prog) -> core__Prog:
    items = form__list_items(form)
    head = (form__sym_name(cdy_rt.primitives.at(items, 0)) if (len(items) > 0) else '')
    here = core__at_pos(scope, form__form_pos(form))
    if (cdy_rt.primitives.list_contains(head, ('def', 'defn')) and (len(items) > 1) and cdy_rt.primitives.map_has(scope.macros, form__sym_name(cdy_rt.primitives.at(items, 1)))):
        return cdy_rt.primitives.fail(core__located(here, (form__sym_name(cdy_rt.primitives.at(items, 1)) + " is a macro, so it can't be defined")))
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
    elif (head == 'private'):
        return prog
    else:
        _cdy_t175 = core__analyse_expr(form, here, prog.n)
        e = _cdy_t175[0]
        n = _cdy_t175[1]
        return core__add_top(prog, core__TExpr(e), n)

def core__deft_names(items: tuple[form__Form, ...]) -> tuple[str, ...]:
    body = cdy_rt.primitives.list_drop(2, items)
    return ((core__deft_name(cdy_rt.primitives.at(items, 1)),) + (core__variant_names(body) if core__is_sum_body(body) else ()))

def core__macro_named(names: tuple[str, ...], scope: core__Scope) -> str:
    found = cdy_rt.primitives.list_filter((lambda name: cdy_rt.primitives.map_has(scope.macros, name)), names)
    if (len(found) == 0):
        return ''
    else:
        return cdy_rt.primitives.at(found, 0)

def core__top_sig(items: tuple[form__Form, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    name = (form__sym_name(cdy_rt.primitives.at(items, 1)) if (len(items) == 3) else '')
    if (name == ''):
        return cdy_rt.primitives.fail(core__located(scope, 'sig: expected (sig name Type)'))
    elif (not cdy_rt.primitives.map_has(prog.defs, name)):
        return cdy_rt.primitives.fail(core__located(scope, ('sig for ' + name + ', but no def or defn of ' + name + ' in this file')))
    elif cdy_rt.primitives.map_has(prog.defined, name):
        return cdy_rt.primitives.fail(core__located(scope, ('sig for ' + name + ' comes after its definition')))
    elif cdy_rt.primitives.map_has(prog.sigs, name):
        return cdy_rt.primitives.fail(core__located(scope, ('more than one sig for ' + name)))
    else:
        t = core__analyse_type(cdy_rt.primitives.at(items, 2))
        checked = core__check_sig_type(t, scope)
        return prog._replace(sigs=cdy_rt.primitives.map_set(prog.sigs, name, t))

def core__check_sig_type(t: core__CType, scope: core__Scope) -> bool:
    if core__is_variadic(t):
        _cdy_t176: object = t
        if isinstance(_cdy_t176, core__TFn):
            params = _cdy_t176.params
            ret = _cdy_t176.ret
            last = cdy_rt.primitives.at(params, cdy_rt.primitives.int_sub(len(params), 1))
            return (core__check_types(cdy_rt.primitives.slice_(params, 0, cdy_rt.primitives.int_sub(len(params), 1)), scope) and core__check_types(core__rest_item(last), scope) and core__check_type(ret, scope))
        else:
            return core__check_type(t, scope)
    else:
        return core__check_type(t, scope)

def core__check_type(t: core__CType, scope: core__Scope) -> bool:
    _cdy_t177: object = t
    if isinstance(_cdy_t177, core__TVar):
        return True
    elif isinstance(_cdy_t177, core__TFn):
        params = _cdy_t177.params
        ret = _cdy_t177.ret
        return (core__check_types(params, scope) and core__check_type(ret, scope))
    else:
        assert isinstance(_cdy_t177, core__TCon)
        name = _cdy_t177.name
        args = _cdy_t177.args
        builtins = scope.builtins
        if (name == 'Tup'):
            _cdy_t182 = len(args)
        elif (core__use_error(name, scope) != ''):
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, core__use_error(name, scope)))
        elif (name == 'Rest'):
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, "(Rest t) is only for the last argument of a sig's function type"))
        elif (core__type_arity(name, scope) >= 0):
            _cdy_t182 = core__type_arity(name, scope)
        elif core__is_builtin_type(core__declared_name(name, scope), builtins):
            _cdy_t179: object = cdy_rt.primitives.map_get(builtins, core__declared_name(name, scope), 'String')
            if isinstance(_cdy_t179, core__BType):
                n = _cdy_t179.arity
                _cdy_t178 = n
            else:
                _cdy_t178 = 0
            _cdy_t182 = _cdy_t178
        elif (core__declared_name(name, scope) != ''):
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a value, not a type')))
        elif core__is_builtin_type(name, builtins):
            _cdy_t181: object = cdy_rt.primitives.map_get(builtins, name, 'String')
            if isinstance(_cdy_t181, core__BType):
                _cdy_n_811 = _cdy_t181.arity
                _cdy_t180 = _cdy_n_811
            else:
                _cdy_t180 = 0
            _cdy_t182 = _cdy_t180
        elif (core__variant_sum(name, scope) != ''):
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a variant of ' + core__variant_sum(name, scope) + ', not a type')))
        elif core__is_top_value(name, scope):
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, (name + ' is a value, not a type')))
        elif (core__elsewhere_module(name, scope) != ''):
            stem = core__elsewhere_module(name, scope)
            _cdy_t182 = cdy_rt.primitives.fail(core__located(scope, (name + ' is not defined here; ' + stem + " defines it, but this file doesn't import " + stem)))
        else:
            _cdy_t182 = (cdy_rt.primitives.fail(core__located(scope, core__qualified_error(name, scope))) if core__has_dot(name) else cdy_rt.primitives.fail(core__located(scope, ('unknown type ' + name))))
        arity = _cdy_t182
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

def core__top_deft(items: tuple[form__Form, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    name = (core__deft_name(cdy_rt.primitives.at(items, 1)) if (len(items) > 1) else '')
    tvar_forms = (prelude__rest(form__list_items(cdy_rt.primitives.at(items, 1))) if (len(items) > 1) else ())
    tvars = cdy_rt.primitives.list_map(form__sym_name, tvar_forms)
    dup = core__repeated(tvar_forms, (), 0)
    constrained = cdy_rt.primitives.list_find_index((lambda v: (core__constraint_of(v) != '')), tvars)
    body = cdy_rt.primitives.list_drop(2, items)
    field_forms = (form__list_items(cdy_rt.primitives.at(items, 2)) if (len(items) == 3) else ())
    if (name == ''):
        return cdy_rt.primitives.fail(core__located(scope, 'deft: expected (deft Name ((field Type)+)) or (deft Name variant+)'))
    elif (not core__is_upper(name)):
        return cdy_rt.primitives.fail(core__located(scope, ('deft: type names are Capitalised, not ' + name)))
    elif (dup >= 0):
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(cdy_rt.primitives.at(tvar_forms, dup))) + ('deft ' + name + ': type variables must be different (' + cdy_rt.primitives.at(tvars, dup) + ')')))
    elif (constrained >= 0):
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(cdy_rt.primitives.at(tvar_forms, constrained))) + ('deft ' + name + ": a type variable can't be a constraint (" + cdy_rt.primitives.at(tvars, constrained) + ')')))
    elif core__is_sum_body(body):
        variants = core__deft_variants(name, body)
        checked = core__check_variants(variants, scope)
        return core__add_top(prog, core__TDeftSum('', name, tvars, variants), prog.n)
    elif (len(field_forms) == 0):
        return cdy_rt.primitives.fail(core__located(scope, 'deft: expected (deft Name ((field Type)+))'))
    else:
        fields = core__deft_fields(('deft ' + name), field_forms)
        _cdy_checked_830 = core__check_fields(fields, scope)
        return core__add_top(prog, core__TDeft('', name, tvars, fields), prog.n)

def core__check_fields(fields: tuple[tuple[str, core__CType], ...], scope: core__Scope) -> bool:
    if (len(fields) == 0):
        return True
    else:
        _cdy_t183 = cdy_rt.primitives.at(fields, 0)
        _name = _cdy_t183[0]
        t = _cdy_t183[1]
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

def core__deft_variants(sum_: str, body: tuple[form__Form, ...]) -> tuple[core__Variant, ...]:
    def _cdy_t184(form: form__Form) -> core__Variant:
        v_items = form__list_items(form)
        name = form__sym_name(cdy_rt.primitives.at(v_items, 0))
        if (not core__is_upper(name)):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + ('deft: variant names are Capitalised, not ' + name)))
        elif (len(v_items) == 1):
            return core__Variant(name, ())
        elif ((len(v_items) == 2) and (len(form__list_items(cdy_rt.primitives.at(v_items, 1))) > 0)):
            return core__Variant(name, core__deft_fields(('deft ' + sum_ + ', variant ' + name), form__list_items(cdy_rt.primitives.at(v_items, 1))))
        else:
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'deft: variant must be (Name) or (Name ((field Type)+))'))
    return cdy_rt.primitives.list_map(_cdy_t184, body)

def core__is_upper(name: str) -> bool:
    return ((len(name) > 0) and (cdy_rt.primitives.substring(name, 0, 1) >= 'A') and (cdy_rt.primitives.substring(name, 0, 1) <= 'Z'))

def core__deft_fields(owner: str, forms: tuple[form__Form, ...]) -> tuple[tuple[str, core__CType], ...]:
    def _cdy_t185(acc: tuple[tuple[str, core__CType], ...], form: form__Form) -> tuple[tuple[str, core__CType], ...]:
        items = form__list_items(form)
        if ((len(items) != 2) or (form__sym_name(cdy_rt.primitives.at(items, 0)) == '')):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'deft: field must be (name Type)'))
        elif (core__name_error(form__sym_name(cdy_rt.primitives.at(items, 0))) != ''):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + (owner + ': ' + core__name_error(form__sym_name(cdy_rt.primitives.at(items, 0))))))
        elif core__has_field(form__sym_name(cdy_rt.primitives.at(items, 0)), acc):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + (owner + ': field names must be different (' + form__sym_name(cdy_rt.primitives.at(items, 0)) + ')')))
        else:
            return (acc + ((form__sym_name(cdy_rt.primitives.at(items, 0)), core__analyse_type(cdy_rt.primitives.at(items, 1))),))
    return cdy_rt.primitives.list_fold(_cdy_t185, (), forms)

def core__has_field(name: str, fields: tuple[tuple[str, core__CType], ...]) -> bool:
    def _cdy_t187(f: tuple[str, core__CType]) -> bool:
        _cdy_t186 = f
        field = _cdy_t186[0]
        _t = _cdy_t186[1]
        return (field == name)
    return cdy_rt.primitives.list_any(_cdy_t187, fields)

def core__repeated(forms: tuple[form__Form, ...], seen: tuple[str, ...], i: int) -> int:
    while True:
        if (i == len(forms)):
            return -1
        elif cdy_rt.primitives.list_contains(form__sym_name(cdy_rt.primitives.at(forms, i)), seen):
            return i
        else:
            seen, i = ((seen + (form__sym_name(cdy_rt.primitives.at(forms, i)),)), cdy_rt.primitives.int_add(i, 1))
            continue

def core__needs_sig(name: str, prog: core__Prog, scope: core__Scope) -> core__CType:
    if cdy_rt.primitives.map_has(prog.sigs, name):
        return cdy_rt.primitives.map_get(prog.sigs, name, 'String')
    else:
        return cdy_rt.primitives.fail(core__located(scope, (name + ' needs a (sig ' + name + ' Type) before its definition')))

def core__top_def(items: tuple[form__Form, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    if (len(items) != 3):
        return cdy_rt.primitives.fail(core__located(scope, 'def: expected (def name init); the initial value is required'))
    else:
        name = form__sym_name(cdy_rt.primitives.at(items, 1))
        t = core__needs_sig(name, prog, scope)
        _cdy_t188 = core__analyse_expr(cdy_rt.primitives.at(items, 2), scope, prog.n)
        init = _cdy_t188[0]
        n = _cdy_t188[1]
        if core__is_variadic(t):
            return cdy_rt.primitives.fail(core__located(scope, ('def ' + name + ': only a defn can take a rest parameter, (Rest t)')))
        else:
            return core__mark_defined(core__add_top(prog, core__TDef('', name, init, t, scope.here), n), name)

def core__top_defn(items: tuple[form__Form, ...], scope: core__Scope, prog: core__Prog) -> core__Prog:
    if (len(items) != 4):
        return cdy_rt.primitives.fail(core__located(scope, 'defn: expected (defn name (args+) body), with exactly one body form'))
    else:
        name = form__sym_name(cdy_rt.primitives.at(items, 1))
        t = core__needs_sig(name, prog, scope)
        arg_forms = form__list_items(cdy_rt.primitives.at(items, 2))
        _cdy_t189 = core__bind_params(arg_forms, scope, prog.n)
        params = _cdy_t189[0]
        inner = _cdy_t189[1]
        n1 = _cdy_t189[2]
        wraps = _cdy_t189[3]
        _cdy_t190 = core__analyse_expr(cdy_rt.primitives.at(items, 3), inner, n1)
        body0 = _cdy_t190[0]
        n2 = _cdy_t190[1]
        body = core__with_param_pats(wraps, body0, scope.here)
        if (len(params) == 0):
            return cdy_rt.primitives.fail(core__located(scope, ('defn ' + name + ': at least one argument is needed')))
        elif (len(params) != core__fn_arity(t)):
            return cdy_rt.primitives.fail(core__located(scope, ('defn ' + name + ': its sig must be a function type with one type per argument')))
        else:
            return core__mark_defined(core__add_top(prog, core__TDefn('', name, params, body, t, scope.here), n2), name)

def core__fn_arity(t: core__CType) -> int:
    _cdy_t191: object = t
    if isinstance(_cdy_t191, core__TFn):
        params = _cdy_t191.params
        return len(params)
    else:
        return -1

def core__is_variadic(t: core__CType) -> bool:
    _cdy_t192: object = t
    if isinstance(_cdy_t192, core__TFn):
        params = _cdy_t192.params
        return ((len(params) > 0) and core__is_rest(cdy_rt.primitives.at(params, cdy_rt.primitives.int_sub(len(params), 1))))
    else:
        return False

def core__is_rest(t: core__CType) -> bool:
    _cdy_t193: object = t
    if isinstance(_cdy_t193, core__TCon):
        module = _cdy_t193.module
        name = _cdy_t193.name
        return ((module == core__SYSTEM) and (name == 'Rest'))
    else:
        return False

def core__rest_item(t: core__CType) -> tuple[core__CType, ...]:
    _cdy_t194: object = t
    if isinstance(_cdy_t194, core__TCon):
        module = _cdy_t194.module
        name = _cdy_t194.name
        args = _cdy_t194.args
        if ((module == core__SYSTEM) and (name == 'Rest')):
            return args
        else:
            return ()
    else:
        return ()

def core__bind_params(forms: tuple[form__Form, ...], scope: core__Scope, n: int) -> tuple[tuple[core__Expr, ...], core__Scope, int, tuple[tuple[core__Expr, core__Pat], ...]]:
    def _cdy_t198(s: tuple[core__Scope, int, tuple[str, ...]], form: form__Form) -> tuple[tuple[core__Scope, int, tuple[str, ...]], tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]]:
        _cdy_t195 = s
        _cdy_sc_895 = _cdy_t195[0]
        _cdy_k_896 = _cdy_t195[1]
        seen = _cdy_t195[2]
        _cdy_t196: object = form
        if isinstance(_cdy_t196, form__Lst):
            _cdy_loc_898 = core__Local(('_arg' + str(_cdy_k_896)), _cdy_k_896, form__form_pos(form), core__ANY)
            _cdy_t197 = core__analyse_pattern(form, _cdy_sc_895, cdy_rt.primitives.int_add(_cdy_k_896, 1), 'a parameter', seen)
            p = _cdy_t197[0]
            sc1 = _cdy_t197[1]
            k1 = _cdy_t197[2]
            seen1 = _cdy_t197[3]
            checked = core__must_match_all(p, "a parameter's pattern", form)
            return ((sc1, k1, seen1), (_cdy_loc_898, ((_cdy_loc_898, p),)))
        else:
            name = form__sym_name(form)
            loc = core__Local(name, _cdy_k_896, form__form_pos(form), core__ANY)
            if (name == ''):
                return cdy_rt.primitives.fail(core__located(_cdy_sc_895, 'a parameter must be a name or a pattern'))
            elif ((name != '_') and cdy_rt.primitives.list_contains(name, seen)):
                return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + ('names in a pattern must be different: ' + name + ' is a parameter twice')))
            else:
                return ((core__bind_local(_cdy_sc_895, name, loc), cdy_rt.primitives.int_add(_cdy_k_896, 1), (seen if (name == '_') else (seen + (name,)))), (loc, core__NO_PARAM_PATS))
    _cdy_t199 = cdy_rt.primitives.list_map_acc(_cdy_t198, (scope, n, core__NO_NAMES), forms)
    last = _cdy_t199[0]
    out = _cdy_t199[1]
    _cdy_t200 = last
    sc = _cdy_t200[0]
    k = _cdy_t200[1]
    _seen = _cdy_t200[2]
    def _cdy_t202(o: tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]) -> core__Expr:
        _cdy_t201 = o
        l = _cdy_t201[0]
        _ps = _cdy_t201[1]
        return l
    _cdy_t205 = cdy_rt.primitives.list_map(_cdy_t202, out)
    def _cdy_t204(o: tuple[core__Expr, tuple[tuple[core__Expr, core__Pat], ...]]) -> tuple[tuple[core__Expr, core__Pat], ...]:
        _cdy_t203 = o
        _l = _cdy_t203[0]
        ps = _cdy_t203[1]
        return ps
    return (_cdy_t205, sc, k, cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t204, out)))
core__NO_PARAM_PATS: tuple[tuple[core__Expr, core__Pat], ...] = ()

def core__with_param_pats(wraps: tuple[tuple[core__Expr, core__Pat], ...], body: core__Expr, pos: form__Pos) -> core__Expr:
    def _cdy_t207(acc: core__Expr, lp: tuple[core__Expr, core__Pat]) -> core__Expr:
        _cdy_t206 = lp
        loc = _cdy_t206[0]
        p = _cdy_t206[1]
        return core__MatchE(loc, (core__Clause(p, acc),), (), pos, core__ANY)
    return cdy_rt.primitives.list_fold(_cdy_t207, body, cdy_rt.primitives.list_reverse(wraps))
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
    _cdy_t208: object = t0
    if isinstance(_cdy_t208, core__TDefn):
        module = _cdy_t208.module
        name = _cdy_t208.name
        t = _cdy_t208.t
        pos = _cdy_t208.pos
        if ((module != top) or (name != 'main')):
            return False
        elif (t == core__MAIN_TYPE):
            return True
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + 'main must be typed (Fn ((List String)) Int)'))
    elif isinstance(_cdy_t208, core__TDef):
        _cdy_module_932 = _cdy_t208.module
        _cdy_name_933 = _cdy_t208.name
        _cdy_pos_934 = _cdy_t208.pos
        if ((_cdy_module_932 == top) and (_cdy_name_933 == 'main')):
            return cdy_rt.primitives.fail((form__pos_text(_cdy_pos_934) + 'main must be a defn'))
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
    _cdy_t209: object = e
    if isinstance(_cdy_t209, core__Lit):
        return True
    elif isinstance(_cdy_t209, core__Local):
        return True
    elif isinstance(_cdy_t209, core__Global):
        return True
    elif isinstance(_cdy_t209, core__Prim):
        return True
    elif isinstance(_cdy_t209, core__Temp):
        return True
    else:
        return False

def lower__is_applied(e: core__Expr) -> bool:
    _cdy_t210: object = e
    if isinstance(_cdy_t210, core__Call):
        callee = _cdy_t210.callee
        args = _cdy_t210.args
        _cdy_t211: object = callee
        if isinstance(_cdy_t211, core__Lambda):
            params = _cdy_t211.params
            return (len(params) == len(args))
        else:
            return False
    else:
        return False

def lower__bind_applied(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], core__Expr, int]:
    _cdy_t212: object = e
    if isinstance(_cdy_t212, core__Call):
        callee = _cdy_t212.callee
        args = _cdy_t212.args
        _cdy_t213: object = callee
        if isinstance(_cdy_t213, core__Lambda):
            params = _cdy_t213.params
            body = _cdy_t213.body
            _cdy_t214 = lower__value_seq(args, n)
            stmts = _cdy_t214[0]
            vals = _cdy_t214[1]
            n1 = _cdy_t214[2]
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
    if lower__is_applied(e):
        _cdy_t215 = lower__bind_applied(e, n)
        stmts = _cdy_t215[0]
        body = _cdy_t215[1]
        n1 = _cdy_t215[2]
        low = lower__value(body, n1)
        return lower__Low((stmts + low.stmts), low.expr, low.n)
    else:
        _cdy_t216: object = e
        if isinstance(_cdy_t216, core__Call):
            callee = _cdy_t216.callee
            args = _cdy_t216.args
            pos = _cdy_t216.pos
            ty = _cdy_t216.t
            return lower__value_call(callee, args, pos, ty, n)
        elif isinstance(_cdy_t216, core__If):
            test = _cdy_t216.test
            then = _cdy_t216.then
            other = _cdy_t216.other
            _cdy_pos_30 = _cdy_t216.pos
            _cdy_ty_31 = _cdy_t216.t
            return lower__value_if(test, then, other, _cdy_pos_30, _cdy_ty_31, n)
        elif isinstance(_cdy_t216, core__Do):
            _cdy_body_32 = _cdy_t216.body
            return lower__value_do(_cdy_body_32, n)
        elif isinstance(_cdy_t216, core__Lambda):
            params = _cdy_t216.params
            _cdy_body_34 = _cdy_t216.body
            _cdy_pos_35 = _cdy_t216.pos
            _cdy_ty_36 = _cdy_t216.t
            return lower__value_fn(params, _cdy_body_34, _cdy_pos_35, _cdy_ty_36, n)
        elif isinstance(_cdy_t216, core__Tuple):
            items = _cdy_t216.items
            _cdy_pos_38 = _cdy_t216.pos
            _cdy_ty_39 = _cdy_t216.t
            _cdy_t217 = lower__value_seq(items, n)
            _cdy_stmts_40 = _cdy_t217[0]
            vals = _cdy_t217[1]
            _cdy_n1_42 = _cdy_t217[2]
            return lower__Low(_cdy_stmts_40, core__Tuple(vals, _cdy_pos_38, _cdy_ty_39), _cdy_n1_42)
        elif isinstance(_cdy_t216, core__ListOf):
            _cdy_items_43 = _cdy_t216.items
            _cdy_pos_44 = _cdy_t216.pos
            _cdy_ty_45 = _cdy_t216.t
            _cdy_t218 = lower__value_seq(_cdy_items_43, n)
            _cdy_stmts_46 = _cdy_t218[0]
            _cdy_vals_47 = _cdy_t218[1]
            _cdy_n1_48 = _cdy_t218[2]
            return lower__Low(_cdy_stmts_46, core__Tuple(_cdy_vals_47, _cdy_pos_44, _cdy_ty_45), _cdy_n1_48)
        elif isinstance(_cdy_t216, core__Fmt):
            parts = _cdy_t216.parts
            _cdy_pos_50 = _cdy_t216.pos
            _cdy_ty_51 = _cdy_t216.t
            _cdy_t219 = lower__value_seq(lower__holes(parts), n)
            _cdy_stmts_52 = _cdy_t219[0]
            _cdy_vals_53 = _cdy_t219[1]
            _cdy_n1_54 = _cdy_t219[2]
            return lower__Low(_cdy_stmts_52, core__Fmt(lower__fill_holes(parts, _cdy_vals_53, ()), _cdy_pos_50, _cdy_ty_51), _cdy_n1_54)
        elif isinstance(_cdy_t216, core__Field):
            obj = _cdy_t216.obj
            field = _cdy_t216.field
            _cdy_pos_57 = _cdy_t216.pos
            _cdy_ty_58 = _cdy_t216.t
            _cdy_low_59 = lower__value(obj, n)
            return lower__Low(_cdy_low_59.stmts, core__Field(_cdy_low_59.expr, field, _cdy_pos_57, _cdy_ty_58), _cdy_low_59.n)
        elif isinstance(_cdy_t216, core__Assoc):
            _cdy_obj_60 = _cdy_t216.obj
            fields = _cdy_t216.fields
            _cdy_pos_62 = _cdy_t216.pos
            _cdy_ty_63 = _cdy_t216.t
            _cdy_t220 = lower__value_seq(((_cdy_obj_60,) + lower__field_vals(fields)), n)
            _cdy_stmts_64 = _cdy_t220[0]
            _cdy_vals_65 = _cdy_t220[1]
            _cdy_n1_66 = _cdy_t220[2]
            return lower__Low(_cdy_stmts_64, core__Assoc(cdy_rt.primitives.at(_cdy_vals_65, 0), lower__refill(fields, prelude__rest(_cdy_vals_65), ()), _cdy_pos_62, _cdy_ty_63), _cdy_n1_66)
        elif isinstance(_cdy_t216, core__MatchE):
            _cdy_ty_67 = _cdy_t216.t
            tmp = core__Temp(n, _cdy_ty_67)
            _cdy_t221 = lower__lower_match(e, 'value', tmp, cdy_rt.primitives.int_add(n, 1))
            _cdy_stmts_69 = _cdy_t221[0]
            _cdy_n1_70 = _cdy_t221[1]
            return lower__Low(_cdy_stmts_69, tmp, _cdy_n1_70)
        else:
            return lower__Low((), e, n)

def lower__lower_match(e: core__Expr, mode: str, tmp: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t222: object = e
    if isinstance(_cdy_t222, core__MatchE):
        subject = _cdy_t222.subject
        clauses = _cdy_t222.clauses
        default = _cdy_t222.default
        low = lower__value(subject, n)
        temp = core__Temp(low.n, core__ANY)
        _cdy_t223 = lower__lower_cases(clauses, mode, tmp, cdy_rt.primitives.int_add(low.n, 1))
        cases = _cdy_t223[0]
        n2 = _cdy_t223[1]
        _cdy_t224 = lower__lower_default(default, mode, tmp, n2)
        default_stmts = _cdy_t224[0]
        n3 = _cdy_t224[1]
        return ((low.stmts + (lower__SMatch(temp, low.expr, cases, default_stmts),)), n3)
    else:
        return cdy_rt.primitives.fail('internal error: lower: not a match')

def lower__lower_default(default: tuple[core__Expr, ...], mode: str, tmp: core__Expr, n: int) -> tuple[tuple[tuple[lower__Stmt, ...], ...], int]:
    if (len(default) == 0):
        return ((), n)
    else:
        _cdy_t225 = lower__lower_body(cdy_rt.primitives.at(default, 0), mode, tmp, n)
        stmts = _cdy_t225[0]
        n1 = _cdy_t225[1]
        return ((stmts,), n1)

def lower__lower_cases(clauses: tuple[core__Clause, ...], mode: str, tmp: core__Expr, n: int) -> tuple[tuple[lower__Case, ...], int]:
    def _cdy_t227(k: int, clause: core__Clause) -> tuple[int, lower__Case]:
        _cdy_t226 = lower__lower_body(clause.body, mode, tmp, k)
        body = _cdy_t226[0]
        k1 = _cdy_t226[1]
        return (k1, lower__Case(clause.pat, body))
    _cdy_t228 = cdy_rt.primitives.list_map_acc(_cdy_t227, n, clauses)
    n1 = _cdy_t228[0]
    cases = _cdy_t228[1]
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
    _cdy_t229 = lower__tail(body, n)
    stmts = _cdy_t229[0]
    n1 = _cdy_t229[1]
    _cdy_t230: object = (cdy_rt.primitives.at(stmts, 0) if (len(stmts) == 1) else lower__SExpr(core__NIL))
    if isinstance(_cdy_t230, lower__SReturn):
        result = _cdy_t230.val
        return lower__Low((), core__Lambda(params, result, pos, ty), n1)
    else:
        return lower__Low((lower__SLocalFunc(core__Temp(n1, ty), params, stmts, ty),), core__Temp(n1, ty), cdy_rt.primitives.int_add(n1, 1))

def lower__holes(parts: tuple[core__FPart, ...]) -> tuple[core__Expr, ...]:
    def _cdy_t232(acc: tuple[core__Expr, ...], part: core__FPart) -> tuple[core__Expr, ...]:
        _cdy_t231: object = part
        if isinstance(_cdy_t231, core__FHole):
            e = _cdy_t231.expr
            return (acc + (e,))
        else:
            assert isinstance(_cdy_t231, core__FText)
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t232, (), parts)

def lower__fill_holes(parts: tuple[core__FPart, ...], vals: tuple[core__Expr, ...], acc: tuple[core__FPart, ...]) -> tuple[core__FPart, ...]:
    while True:
        if (len(parts) == 0):
            return acc
        else:
            _cdy_t233: object = cdy_rt.primitives.at(parts, 0)
            if isinstance(_cdy_t233, core__FHole):
                parts, vals, acc = (prelude__rest(parts), prelude__rest(vals), (acc + (core__FHole(cdy_rt.primitives.at(vals, 0)),)))
                continue
            else:
                assert isinstance(_cdy_t233, core__FText)
                text = _cdy_t233.text
                parts, acc = (prelude__rest(parts), (acc + (core__FText(text),)))
                continue

def lower__field_vals(fields: tuple[tuple[str, core__Expr], ...]) -> tuple[core__Expr, ...]:
    def _cdy_t235(field: tuple[str, core__Expr]) -> core__Expr:
        _cdy_t234 = field
        v = _cdy_t234[1]
        return v
    return cdy_rt.primitives.list_map(_cdy_t235, fields)

def lower__refill(fields: tuple[tuple[str, core__Expr], ...], vals: tuple[core__Expr, ...], acc: tuple[tuple[str, core__Expr], ...]) -> tuple[tuple[str, core__Expr], ...]:
    while True:
        if (len(fields) == 0):
            return acc
        else:
            _cdy_t236 = cdy_rt.primitives.at(fields, 0)
            f = _cdy_t236[0]
            fields, vals, acc = (prelude__rest(fields), prelude__rest(vals), (acc + ((f, cdy_rt.primitives.at(vals, 0)),)))
            continue

def lower__value_call(callee: core__Expr, args: tuple[core__Expr, ...], pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    if cdy_rt.primitives.list_contains(lower__prim_name(callee), ('and', 'or')):
        return lower__value_boolop(callee, args, pos, ty, n)
    else:
        _cdy_t237 = lower__value_seq(((callee,) + args), n)
        stmts = _cdy_t237[0]
        items = _cdy_t237[1]
        n1 = _cdy_t237[2]
        return lower__Low(stmts, core__Call(cdy_rt.primitives.at(items, 0), prelude__rest(items), pos, ty), n1)

def lower__prim_name(e: core__Expr) -> str:
    _cdy_t238: object = e
    if isinstance(_cdy_t238, core__Prim):
        name = _cdy_t238.name
        return name
    else:
        return ''

def lower__value_boolop(op: core__Expr, args: tuple[core__Expr, ...], pos: form__Pos, ty: core__CType, n: int) -> lower__Low:
    _cdy_t239 = lower__low_all(args, n)
    lows = _cdy_t239[0]
    n1 = _cdy_t239[1]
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
    _cdy_t240 = lower__low_all(exprs, n)
    lows = _cdy_t240[0]
    n1 = _cdy_t240[1]
    return lower__seq_build(lows, n1, (), ())

def lower__low_all(exprs: tuple[core__Expr, ...], n: int) -> tuple[tuple[lower__Low, ...], int]:
    def _cdy_t241(k: int, e: core__Expr) -> tuple[int, lower__Low]:
        low = lower__value(e, k)
        return (low.n, low)
    _cdy_t242 = cdy_rt.primitives.list_map_acc(_cdy_t241, n, exprs)
    n1 = _cdy_t242[0]
    lows = _cdy_t242[1]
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
        _cdy_tmp_186 = core__Temp(b.n, ty)
        return lower__Low((t.stmts + (lower__SIf(t.expr, (a.stmts + (lower__SAssign(_cdy_tmp_186, a.expr),)), (b.stmts + (lower__SAssign(_cdy_tmp_186, b.expr),))),)), _cdy_tmp_186, cdy_rt.primitives.int_add(b.n, 1))

def lower__is_if_into(stmts: tuple[lower__Stmt, ...], e: core__Expr) -> bool:
    _cdy_t247 = (len(stmts) == 1)
    if _cdy_t247:
        _cdy_t244: object = cdy_rt.primitives.at(stmts, 0)
        if isinstance(_cdy_t244, lower__SIf):
            _cdy_t243 = True
        else:
            _cdy_t243 = False
        _cdy_t247 = _cdy_t243
        if _cdy_t247:
            _cdy_t246: object = e
            if isinstance(_cdy_t246, core__Temp):
                _cdy_t245 = True
            else:
                _cdy_t245 = False
            _cdy_t247 = _cdy_t245
    return _cdy_t247

def lower__all_but_last(exprs: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.slice_(exprs, 0, cdy_rt.primitives.int_sub(len(exprs), 1))

def lower__last_of(exprs: tuple[core__Expr, ...]) -> core__Expr:
    return cdy_rt.primitives.at(exprs, cdy_rt.primitives.int_sub(len(exprs), 1))

def lower__value_do(body: tuple[core__Expr, ...], n: int) -> lower__Low:
    _cdy_t248 = lower__effect_all(lower__all_but_last(body), n)
    stmts = _cdy_t248[0]
    n1 = _cdy_t248[1]
    low = lower__value(lower__last_of(body), n1)
    return lower__Low((stmts + low.stmts), low.expr, low.n)

def lower__tail(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    if lower__is_applied(e):
        _cdy_t249 = lower__bind_applied(e, n)
        stmts = _cdy_t249[0]
        body = _cdy_t249[1]
        n1 = _cdy_t249[2]
        _cdy_t250 = lower__tail(body, n1)
        more = _cdy_t250[0]
        n2 = _cdy_t250[1]
        return ((stmts + more), n2)
    else:
        return lower__tail_plain(e, n)

def lower__tail_plain(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t251: object = e
    if isinstance(_cdy_t251, core__If):
        test = _cdy_t251.test
        then = _cdy_t251.then
        other = _cdy_t251.other
        t = lower__value(test, n)
        _cdy_t252 = lower__tail(then, t.n)
        a = _cdy_t252[0]
        n1 = _cdy_t252[1]
        _cdy_t253 = lower__tail(other, n1)
        b = _cdy_t253[0]
        n2 = _cdy_t253[1]
        return ((t.stmts + (lower__SIf(t.expr, a, b),)), n2)
    elif isinstance(_cdy_t251, core__Do):
        body = _cdy_t251.body
        _cdy_t254 = lower__effect_all(lower__all_but_last(body), n)
        stmts = _cdy_t254[0]
        _cdy_n1_215 = _cdy_t254[1]
        _cdy_t255 = lower__tail(lower__last_of(body), _cdy_n1_215)
        last = _cdy_t255[0]
        _cdy_n2_217 = _cdy_t255[1]
        return ((stmts + last), _cdy_n2_217)
    elif isinstance(_cdy_t251, core__MatchE):
        return lower__lower_match(e, 'tail', core__NIL, n)
    else:
        low = lower__value(e, n)
        return ((low.stmts + (lower__SReturn(low.expr),)), low.n)

def lower__effect(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    if lower__is_applied(e):
        _cdy_t256 = lower__bind_applied(e, n)
        stmts = _cdy_t256[0]
        body = _cdy_t256[1]
        n1 = _cdy_t256[2]
        _cdy_t257 = lower__effect(body, n1)
        more = _cdy_t257[0]
        n2 = _cdy_t257[1]
        return ((stmts + more), n2)
    else:
        return lower__effect_plain(e, n)

def lower__effect_plain(e: core__Expr, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t258: object = e
    if isinstance(_cdy_t258, core__If):
        test = _cdy_t258.test
        then = _cdy_t258.then
        other = _cdy_t258.other
        t = lower__value(test, n)
        _cdy_t259 = lower__effect(then, t.n)
        a = _cdy_t259[0]
        n1 = _cdy_t259[1]
        _cdy_t260 = lower__effect(other, n1)
        b = _cdy_t260[0]
        n2 = _cdy_t260[1]
        return ((t.stmts + (lower__SIf(t.expr, a, b),)), n2)
    elif isinstance(_cdy_t258, core__Do):
        body = _cdy_t258.body
        return lower__effect_all(body, n)
    elif isinstance(_cdy_t258, core__MatchE):
        return lower__lower_match(e, 'effect', core__NIL, n)
    else:
        if lower__is_simple(e):
            return ((), n)
        else:
            low = lower__value(e, n)
            return ((low.stmts + (lower__SExpr(low.expr),)), low.n)

def lower__effect_all(exprs: tuple[core__Expr, ...], n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    def _cdy_t262(k: int, e: core__Expr) -> tuple[int, tuple[lower__Stmt, ...]]:
        _cdy_t261 = lower__effect(e, k)
        stmts = _cdy_t261[0]
        k1 = _cdy_t261[1]
        return (k1, stmts)
    _cdy_t263 = cdy_rt.primitives.list_map_acc(_cdy_t262, n, exprs)
    n1 = _cdy_t263[0]
    parts = _cdy_t263[1]
    return (cdy_rt.primitives.list_concat(parts), n1)

def lower__returns_unit(t: core__CType) -> bool:
    _cdy_t264: object = t
    if isinstance(_cdy_t264, core__TFn):
        ret = _cdy_t264.ret
        _cdy_t265: object = ret
        if isinstance(_cdy_t265, core__TCon):
            m = _cdy_t265.module
            name = _cdy_t265.name
            return ((m == core__SYSTEM) and (name == 'Unit'))
        else:
            return False
    else:
        return False

def lower__lower_top(top: core__Top, n: int) -> tuple[tuple[lower__Stmt, ...], int]:
    _cdy_t266: object = top
    if isinstance(_cdy_t266, core__TDeft):
        m = _cdy_t266.module
        name = _cdy_t266.name
        tvars = _cdy_t266.tvars
        fields = _cdy_t266.fields
        return ((lower__SRecord(m, name, tvars, fields),), n)
    elif isinstance(_cdy_t266, core__TDeftSum):
        _cdy_m_256 = _cdy_t266.module
        _cdy_name_257 = _cdy_t266.name
        _cdy_tvars_258 = _cdy_t266.tvars
        variants = _cdy_t266.variants
        return ((lower__SSum(_cdy_m_256, _cdy_name_257, _cdy_tvars_258, variants),), n)
    elif isinstance(_cdy_t266, core__TDef):
        _cdy_m_260 = _cdy_t266.module
        _cdy_name_261 = _cdy_t266.name
        init = _cdy_t266.init
        t = _cdy_t266.t
        low = lower__value(init, n)
        return ((low.stmts + (lower__SDefAssign(_cdy_m_260, _cdy_name_261, low.expr, t),)), low.n)
    elif isinstance(_cdy_t266, core__TDefn):
        _cdy_m_265 = _cdy_t266.module
        _cdy_name_266 = _cdy_t266.name
        params = _cdy_t266.params
        body = _cdy_t266.body
        _cdy_t_269 = _cdy_t266.t
        _cdy_t267 = (lower__effect(body, n) if lower__returns_unit(_cdy_t_269) else lower__tail(body, n))
        stmts = _cdy_t267[0]
        n1 = _cdy_t267[1]
        return ((lower__SFunc(_cdy_m_265, _cdy_name_266, params, (stmts if core__is_variadic(_cdy_t_269) else lower__loop_tail_calls(core__global_key(_cdy_m_265, _cdy_name_266), params, stmts, lower__returns_unit(_cdy_t_269))), _cdy_t_269),), n1)
    else:
        assert isinstance(_cdy_t266, core__TExpr)
        e = _cdy_t266.expr
        return lower__effect(e, n)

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
    _cdy_t268: object = s
    if isinstance(_cdy_t268, lower__SReturn):
        val = _cdy_t268.val
        if lower__is_self_call(val, name, params):
            return lower__jump(params, lower__call_args(val))
        else:
            return (s,)
    elif isinstance(_cdy_t268, lower__SExpr):
        e = _cdy_t268.expr
        if lower__is_self_call(e, name, params):
            return lower__jump(params, lower__call_args(e))
        else:
            return (s,)
    elif isinstance(_cdy_t268, lower__SIf):
        test = _cdy_t268.test
        then = _cdy_t268.then
        other = _cdy_t268.other
        return (lower__SIf(test, lower__retail_all(then, name, params), lower__retail_all(other, name, params)),)
    elif isinstance(_cdy_t268, lower__SMatch):
        temp = _cdy_t268.temp
        subject = _cdy_t268.subject
        cases = _cdy_t268.cases
        default = _cdy_t268.default
        return (lower__SMatch(temp, subject, lower__retail_cases(cases, name, params), lower__retail_lists(default, name, params)),)
    else:
        return (s,)

def lower__retail_cases(cases: tuple[lower__Case, ...], name: str, params: tuple[core__Expr, ...]) -> tuple[lower__Case, ...]:
    return cdy_rt.primitives.list_map((lambda c: c._replace(body=lower__retail_all(c.body, name, params))), cases)

def lower__retail_lists(lists: tuple[tuple[lower__Stmt, ...], ...], name: str, params: tuple[core__Expr, ...]) -> tuple[tuple[lower__Stmt, ...], ...]:
    return cdy_rt.primitives.list_map((lambda stmts: lower__retail_all(stmts, name, params)), lists)

def lower__is_self_call(e: core__Expr, name: str, params: tuple[core__Expr, ...]) -> bool:
    _cdy_t269: object = e
    if isinstance(_cdy_t269, core__Call):
        callee = _cdy_t269.callee
        args = _cdy_t269.args
        _cdy_t270: object = callee
        if isinstance(_cdy_t270, core__Global):
            m = _cdy_t270.module
            g = _cdy_t270.name
            return ((core__global_key(m, g) == name) and (len(args) == len(params)))
        else:
            return False
    else:
        return False

def lower__call_args(e: core__Expr) -> tuple[core__Expr, ...]:
    _cdy_t271: object = e
    if isinstance(_cdy_t271, core__Call):
        args = _cdy_t271.args
        return args
    else:
        return ()

def lower__jump(params: tuple[core__Expr, ...], args: tuple[core__Expr, ...]) -> tuple[lower__Stmt, ...]:
    _cdy_t272 = lower__changed(params, args, (), ())
    targets = _cdy_t272[0]
    vals = _cdy_t272[1]
    if (len(targets) == 0):
        return (lower__SContinue(),)
    else:
        return ((lower__SRebind(targets, vals),) + (lower__SContinue(),))

def lower__same_local(param: core__Expr, e: core__Expr) -> bool:
    _cdy_t273: object = param
    if isinstance(_cdy_t273, core__Local):
        name = _cdy_t273.name
        id_ = _cdy_t273.id_
        _cdy_t274: object = e
        if isinstance(_cdy_t274, core__Local):
            other = _cdy_t274.name
            oid = _cdy_t274.id_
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
    _cdy_t275: object = s
    if isinstance(_cdy_t275, lower__SLocalFunc):
        return True
    elif isinstance(_cdy_t275, lower__SAssign):
        target = _cdy_t275.target
        val = _cdy_t275.val
        return (lower__has_lambda(target) or lower__has_lambda(val))
    elif isinstance(_cdy_t275, lower__SDefAssign):
        _cdy_val_328 = _cdy_t275.val
        return lower__has_lambda(_cdy_val_328)
    elif isinstance(_cdy_t275, lower__SExpr):
        e = _cdy_t275.expr
        return lower__has_lambda(e)
    elif isinstance(_cdy_t275, lower__SReturn):
        _cdy_val_330 = _cdy_t275.val
        return lower__has_lambda(_cdy_val_330)
    elif isinstance(_cdy_t275, lower__SIf):
        test = _cdy_t275.test
        then = _cdy_t275.then
        other = _cdy_t275.other
        return (lower__has_lambda(test) or lower__stmts_have_closure(then) or lower__stmts_have_closure(other))
    elif isinstance(_cdy_t275, lower__SMatch):
        subject = _cdy_t275.subject
        cases = _cdy_t275.cases
        default = _cdy_t275.default
        return (lower__has_lambda(subject) or lower__cases_have_closure(cases) or lower__lists_have_closure(default))
    elif isinstance(_cdy_t275, lower__SLoop):
        body = _cdy_t275.body
        return lower__stmts_have_closure(body)
    elif isinstance(_cdy_t275, lower__SRebind):
        vals = _cdy_t275.vals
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
        _cdy_t276: object = e
        if isinstance(_cdy_t276, core__Lambda):
            return True
        elif isinstance(_cdy_t276, core__Call):
            callee = _cdy_t276.callee
            args = _cdy_t276.args
            return (lower__has_lambda(callee) or lower__any_lambda(args))
        elif isinstance(_cdy_t276, core__If):
            test = _cdy_t276.test
            then = _cdy_t276.then
            other = _cdy_t276.other
            return (lower__has_lambda(test) or lower__has_lambda(then) or lower__has_lambda(other))
        elif isinstance(_cdy_t276, core__Do):
            body = _cdy_t276.body
            return lower__any_lambda(body)
        elif isinstance(_cdy_t276, core__Tuple):
            items = _cdy_t276.items
            return lower__any_lambda(items)
        elif isinstance(_cdy_t276, core__ListOf):
            _cdy_items_350 = _cdy_t276.items
            return lower__any_lambda(_cdy_items_350)
        elif isinstance(_cdy_t276, core__Fmt):
            parts = _cdy_t276.parts
            return lower__any_lambda(lower__holes(parts))
        elif isinstance(_cdy_t276, core__Field):
            obj = _cdy_t276.obj
            e = obj
            continue
        elif isinstance(_cdy_t276, core__Assoc):
            _cdy_obj_353 = _cdy_t276.obj
            fields = _cdy_t276.fields
            return (lower__has_lambda(_cdy_obj_353) or lower__any_lambda(lower__field_vals(fields)))
        elif isinstance(_cdy_t276, core__MatchE):
            subject = _cdy_t276.subject
            e = subject
            continue
        else:
            return False

def lower__lower_program(tops: tuple[core__Top, ...], n: int) -> tuple[lower__Stmt, ...]:
    def _cdy_t278(k: int, top: core__Top) -> tuple[int, tuple[lower__Stmt, ...]]:
        _cdy_t277 = lower__lower_top(top, k)
        stmts = _cdy_t277[0]
        k1 = _cdy_t277[1]
        return (k1, stmts)
    _cdy_t279 = cdy_rt.primitives.list_map_acc(_cdy_t278, n, tops)
    last = _cdy_t279[0]
    parts = _cdy_t279[1]
    return cdy_rt.primitives.list_concat(parts)

class emit__Env(_cdy_NamedTuple):
    globals_: _cdy_Mapping[str, str]
    locals_: _cdy_Mapping[int, str]
    taken: _cdy_Mapping[str, bool]
    generic: _cdy_Mapping[str, tuple[str, ...]]
    spellings: _cdy_Mapping[str, tuple[str, str, str]]
    narrowed: _cdy_Mapping[int, tuple[str, tuple[str, ...]]]
    fields: _cdy_Mapping[str, tuple[core__CType, ...]]
    top: str
    numeric: _cdy_Mapping[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(emit__Env, 'Env', (), (('Map', 'String', 'String'), ('Map', 'Int', 'String'), ('Map', 'String', 'Bool'), ('Map', 'String', ('List', 'String')), ('Map', 'String', ('Tup', 'String', 'String', 'String')), ('Map', 'Int', ('Tup', 'String', ('List', 'String'))), ('Map', 'String', ('List', 'core.CType')), 'String', ('Map', 'String', 'Bool')))
emit__HEADER: str = 'from __future__ import annotations\n\nfrom collections.abc import Callable as _cdy_Callable, Mapping as _cdy_Mapping\nfrom typing import Any as _cdy_Any, NamedTuple as _cdy_NamedTuple, cast as _cdy_cast\n'

def emit__comma_join(strs: tuple[str, ...]) -> str:
    return cdy_rt.primitives.join(strs, ', ')

def emit__line(level: int, text: str) -> str:
    return (emit__indent(level) + text + '\n')
emit__INDENT_STEP: str = '    '

def emit__indent(level: int) -> str:
    if (level <= 0):
        return ''
    else:
        return (emit__INDENT_STEP + emit__indent(cdy_rt.primitives.int_sub(level, 1)))
emit__PY_IMPORTS: tuple[str, ...] = ('math', 'cdy_rt.spelling', 'cdy_rt.primitives')

def emit__name_set(names: tuple[str, ...]) -> _cdy_Mapping[str, bool]:
    return cdy_rt.primitives.list_fold((lambda acc, n: cdy_rt.primitives.map_set(acc, n, True)), {}, names)
emit__PY_RESERVED: _cdy_Mapping[str, bool] = emit__name_set((('ArithmeticError', 'AssertionError', 'AttributeError', 'BaseException', 'BaseExceptionGroup', 'BlockingIOError', 'BrokenPipeError', 'BufferError', 'BytesWarning', 'ChildProcessError', 'ConnectionAbortedError', 'ConnectionError', 'ConnectionRefusedError', 'ConnectionResetError', 'DeprecationWarning', 'EOFError', 'Ellipsis', 'EncodingWarning', 'EnvironmentError', 'Exception', 'ExceptionGroup', 'False', 'FileExistsError', 'FileNotFoundError', 'FloatingPointError', 'FutureWarning', 'GeneratorExit', 'IOError', 'ImportError', 'ImportWarning', 'IndentationError', 'IndexError', 'InterruptedError', 'IsADirectoryError', 'KeyError', 'KeyboardInterrupt', 'LookupError', 'MemoryError', 'ModuleNotFoundError', 'NameError', 'None', 'NotADirectoryError', 'NotImplemented', 'NotImplementedError', 'OSError', 'OverflowError', 'PendingDeprecationWarning', 'PermissionError', 'ProcessLookupError', 'PythonFinalizationError', 'RecursionError', 'ReferenceError', 'ResourceWarning', 'RuntimeError', 'RuntimeWarning', 'StopAsyncIteration', 'StopIteration', 'SyntaxError', 'SyntaxWarning', 'SystemError', 'SystemExit', 'TabError', 'TimeoutError', 'True', 'TypeError', 'UnboundLocalError', 'UnicodeDecodeError', 'UnicodeEncodeError', 'UnicodeError', 'UnicodeTranslateError', 'UnicodeWarning', 'UserWarning', 'ValueError', 'Warning', 'ZeroDivisionError', '_IncompleteInputError', '__build_class__', '__debug__', '__doc__', '__import__', '__loader__', '__name__', '__package__', '__spec__', 'abs', 'aiter', 'all', 'and', 'anext', 'any', 'as', 'ascii', 'assert', 'async', 'await', 'bin', 'bool', 'break', 'breakpoint', 'bytearray', 'bytes', 'callable', 'chr', 'class', 'classmethod', 'compile', 'complex', 'continue', 'copyright', 'credits', 'def', 'del', 'delattr', 'dict', 'dir', 'divmod', 'elif', 'else', 'enumerate', 'eval', 'except', 'exec', 'exit', 'filter', 'finally', 'float', 'for', 'format', 'from', 'frozenset', 'getattr', 'global', 'globals', 'hasattr', 'hash', 'help', 'hex', 'id', 'if', 'import', 'in', 'input', 'int', 'is', 'isinstance', 'issubclass', 'iter', 'lambda', 'len', 'license', 'list', 'locals', 'map', 'max', 'memoryview', 'min', 'next', 'nonlocal', 'not', 'object', 'oct', 'open', 'or', 'ord', 'pass', 'pow', 'print', 'property', 'quit', 'raise', 'range', 'repr', 'return', 'reversed', 'round', 'set', 'setattr', 'slice', 'sorted', 'staticmethod', 'str', 'sum', 'super', 'try', 'tuple', 'type', 'vars', 'while', 'with', 'yield', 'zip') + ('math', 'cdy_rt')))
emit__MANGLED: _cdy_Mapping[str, str] = cdy_rt.primitives.map_set(cdy_rt.primitives.map_set(cdy_rt.primitives.map_set({}, '-', '_'), '?', '_p'), '!', '_x')

def emit__py_mangle(name: str) -> str:
    out = emit__mangle_chars(name, 0, '')
    if (cdy_rt.primitives.map_has(emit__PY_RESERVED, out) or cdy_rt.primitives.starts_with(out, '_cdy_')):
        return (out + '_')
    else:
        return out

def emit__mangle_chars(name: str, i: int, acc: str) -> str:
    while True:
        if (i == len(name)):
            return acc
        else:
            i, acc = (cdy_rt.primitives.int_add(i, 1), (acc + emit__mangle_char(cdy_rt.primitives.substring(name, i, cdy_rt.primitives.int_add(i, 1)))))
            continue

def emit__mangle_char(ch: str) -> str:
    if (('a' <= ch <= 'z') or ('A' <= ch <= 'Z') or ('0' <= ch <= '9') or (ch == '_')):
        return ch
    elif cdy_rt.primitives.map_has(emit__MANGLED, ch):
        return cdy_rt.primitives.map_get(emit__MANGLED, ch, 'String')
    else:
        return ('_u' + emit__hex(cdy_rt.primitives.code(ch), 4))
emit__HEX_DIGITS: str = '0123456789abcdef'

def emit__hex(n: int, width: int) -> str:
    digit = cdy_rt.primitives.substring(emit__HEX_DIGITS, cdy_rt.primitives.int_sub(n, cdy_rt.primitives.int_mul(16, cdy_rt.primitives.int_quot(n, 16))), cdy_rt.primitives.int_add(cdy_rt.primitives.int_sub(n, cdy_rt.primitives.int_mul(16, cdy_rt.primitives.int_quot(n, 16))), 1))
    if ((n < 16) and (width <= 1)):
        return digit
    else:
        return (emit__hex(cdy_rt.primitives.int_quot(n, 16), cdy_rt.primitives.int_sub(width, 1)) + digit)

def emit__py_str(s: str) -> str:
    q = ('"' if (cdy_rt.primitives.str_contains("'", s) and (not cdy_rt.primitives.str_contains('"', s))) else "'")
    return (q + emit__escape_chars(s, q, 0, '') + q)

def emit__escape_chars(s: str, q: str, i: int, acc: str) -> str:
    while True:
        if (i == len(s)):
            return acc
        else:
            i, acc = (cdy_rt.primitives.int_add(i, 1), (acc + emit__escape_char(cdy_rt.primitives.substring(s, i, cdy_rt.primitives.int_add(i, 1)), q)))
            continue

def emit__escape_char(ch: str, q: str) -> str:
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
        return ('\\x' + emit__hex(code, 2))
    else:
        return ch

def emit__spelled_in(module: str, name: str, top: str) -> str:
    if ((module == '') or (module == top)):
        return name
    else:
        return (module + '__' + name)

def emit__spelled(module: str, name: str, env: emit__Env) -> str:
    return emit__spelled_in(module, name, env.top)

def emit__py_global_name(module: str, name: str, top: str) -> str:
    return emit__py_mangle(emit__spelled_in(module, name, top))

def emit__global_py(module: str, name: str, env: emit__Env) -> str:
    return cdy_rt.primitives.map_get(env.globals_, core__global_key(module, name), 'String')

def emit__global_names(tops: tuple[core__Top, ...], start: emit__Env) -> emit__Env:
    return cdy_rt.primitives.list_fold((lambda env, top: emit__add_globals(emit__top_module_of(top), emit__top_names_of(top), env)), start, tops)

def emit__add_globals(module: str, names: tuple[str, ...], start: emit__Env) -> emit__Env:
    def _cdy_t280(env: emit__Env, name: str) -> emit__Env:
        key = core__global_key(module, name)
        py = emit__py_global_name(module, name, env.top)
        if (cdy_rt.primitives.map_has(env.taken, py) and (not cdy_rt.primitives.map_has(env.globals_, key))):
            return cdy_rt.primitives.fail((emit__candy_name(emit__holder(py, cdy_rt.primitives.map_keys(env.globals_), env.globals_), env) + ' and ' + emit__candy_name(key, env) + ' are one name in Python (' + py + ')'))
        else:
            return env._replace(globals_=cdy_rt.primitives.map_set(env.globals_, key, py), taken=cdy_rt.primitives.map_set(env.taken, py, True))
    return cdy_rt.primitives.list_fold(_cdy_t280, start, names)

def emit__holder(py: str, names: tuple[str, ...], globals_: _cdy_Mapping[str, str]) -> str:
    return prelude__with_default(py, prelude__find((lambda n: (cdy_rt.primitives.map_get(globals_, n, 'String') == py)), names))

def emit__candy_name(key: str, env: emit__Env) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    name = cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))
    if ((len(parts) == 1) or (cdy_rt.primitives.at(parts, 0) == env.top)):
        return name
    else:
        return (name + ' (from module ' + cdy_rt.primitives.at(parts, 0) + ')')

def emit__top_names_of(top: core__Top) -> tuple[str, ...]:
    _cdy_t281: object = top
    if isinstance(_cdy_t281, core__TDeftSum):
        name = _cdy_t281.name
        variants = _cdy_t281.variants
        return ((name,) + emit__variant_list_names(variants))
    else:
        if (emit__top_name(top) == ''):
            return ()
        else:
            return (emit__top_name(top),)

def emit__variant_list_names(variants: tuple[core__Variant, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda v: v.name), variants)

def emit__top_name(top: core__Top) -> str:
    _cdy_t282: object = top
    if isinstance(_cdy_t282, core__TDeft):
        name = _cdy_t282.name
        return name
    elif isinstance(_cdy_t282, core__TDef):
        _cdy_name_63 = _cdy_t282.name
        return _cdy_name_63
    elif isinstance(_cdy_t282, core__TDefn):
        _cdy_name_64 = _cdy_t282.name
        return _cdy_name_64
    else:
        return ''

def emit__top_module_of(top: core__Top) -> str:
    _cdy_t283: object = top
    if isinstance(_cdy_t283, core__TDeft):
        m = _cdy_t283.module
        return m
    elif isinstance(_cdy_t283, core__TDeftSum):
        _cdy_m_67 = _cdy_t283.module
        return _cdy_m_67
    elif isinstance(_cdy_t283, core__TDef):
        _cdy_m_68 = _cdy_t283.module
        return _cdy_m_68
    elif isinstance(_cdy_t283, core__TDefn):
        _cdy_m_69 = _cdy_t283.module
        return _cdy_m_69
    else:
        return ''

def emit__generic_variants(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, tuple[str, ...]]:
    return cdy_rt.primitives.list_fold((lambda m, top: emit__generic_sum(top, m)), {}, tops)

def emit__generic_sum(top: core__Top, acc: _cdy_Mapping[str, tuple[str, ...]]) -> _cdy_Mapping[str, tuple[str, ...]]:
    _cdy_t284: object = top
    if isinstance(_cdy_t284, core__TDeftSum):
        module = _cdy_t284.module
        tvars = _cdy_t284.tvars
        variants = _cdy_t284.variants
        if (len(tvars) == 0):
            return acc
        else:
            return cdy_rt.primitives.list_fold((lambda m, v: cdy_rt.primitives.map_set(m, core__global_key(module, v.name), emit__generic_fields(v.fields))), acc, variants)
    else:
        return acc

def emit__deft_field_types(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, tuple[core__CType, ...]]:
    return cdy_rt.primitives.list_fold((lambda m, top: emit__top_field_types(top, m)), {}, tops)

def emit__top_field_types(top: core__Top, acc: _cdy_Mapping[str, tuple[core__CType, ...]]) -> _cdy_Mapping[str, tuple[core__CType, ...]]:
    _cdy_t285: object = top
    if isinstance(_cdy_t285, core__TDeft):
        module = _cdy_t285.module
        name = _cdy_t285.name
        fields = _cdy_t285.fields
        return cdy_rt.primitives.map_set(acc, core__global_key(module, name), emit__field_types(fields))
    elif isinstance(_cdy_t285, core__TDeftSum):
        _cdy_module_88 = _cdy_t285.module
        _cdy_name_89 = _cdy_t285.name
        variants = _cdy_t285.variants
        return cdy_rt.primitives.list_fold((lambda m, v: cdy_rt.primitives.map_set(m, core__global_key(_cdy_module_88, v.name), emit__field_types(v.fields))), cdy_rt.primitives.map_set(acc, core__global_key(_cdy_module_88, _cdy_name_89), cdy_rt.primitives.list_map((lambda v: core__TCon(_cdy_module_88, v.name, ())), variants)), variants)
    else:
        return acc

def emit__generic_fields(fields: tuple[tuple[str, core__CType], ...]) -> tuple[str, ...]:
    def _cdy_t287(f: tuple[str, core__CType]) -> str:
        _cdy_t286 = f
        name = _cdy_t286[0]
        _t = _cdy_t286[1]
        return name
    def _cdy_t289(f: tuple[str, core__CType]) -> bool:
        _cdy_t288 = f
        _name = _cdy_t288[0]
        t = _cdy_t288[1]
        return (len(emit__type_vars((t,), ())) > 0)
    return cdy_rt.primitives.list_map(_cdy_t287, cdy_rt.primitives.list_filter(_cdy_t289, fields))

def emit__local_py(name: str, id_: int, env: emit__Env) -> str:
    if cdy_rt.primitives.map_has(env.locals_, id_):
        return cdy_rt.primitives.map_get(env.locals_, id_, 'Int')
    else:
        return cdy_rt.primitives.fail(('internal error: emit: local ' + name + ' has no Python name'))

def emit__bind_locals(locs: tuple[core__Expr, ...], start: emit__Env) -> emit__Env:
    def _cdy_t291(env: emit__Env, loc: core__Expr) -> emit__Env:
        _cdy_t290: object = loc
        if isinstance(_cdy_t290, core__Local):
            name = _cdy_t290.name
            id_ = _cdy_t290.id_
            if cdy_rt.primitives.map_has(env.locals_, id_):
                return env
            else:
                base = emit__py_mangle(name)
                py = (('_cdy_' + base + '_' + str(id_)) if cdy_rt.primitives.map_has(env.taken, base) else base)
                return env._replace(locals_=cdy_rt.primitives.map_set(env.locals_, id_, py), taken=cdy_rt.primitives.map_set(env.taken, py, True))
        else:
            return env
    return cdy_rt.primitives.list_fold(_cdy_t291, start, locs)

def emit__bound_locals(stmts: tuple[lower__Stmt, ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    def _cdy_t294(acc: tuple[core__Expr, ...], stmt: lower__Stmt) -> tuple[core__Expr, ...]:
        _cdy_t292: object = stmt
        if isinstance(_cdy_t292, lower__SAssign):
            target = _cdy_t292.target
            _cdy_t293: object = target
            if isinstance(_cdy_t293, core__Local):
                return (acc + (target,))
            else:
                return acc
        elif isinstance(_cdy_t292, lower__SIf):
            then = _cdy_t292.then
            other = _cdy_t292.other
            return emit__bound_locals(other, emit__bound_locals(then, acc))
        elif isinstance(_cdy_t292, lower__SMatch):
            cases = _cdy_t292.cases
            default = _cdy_t292.default
            return emit__bound_in_cases(cases, emit__bound_in_lists(default, acc))
        elif isinstance(_cdy_t292, lower__SLoop):
            body = _cdy_t292.body
            return emit__bound_locals(body, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t294, start, stmts)

def emit__bound_in_cases(cases: tuple[lower__Case, ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.list_fold((lambda acc, c: emit__bound_locals(c.body, (acc + core__pat_locals(c.pat)))), start, cases)

def emit__bound_in_lists(lists: tuple[tuple[lower__Stmt, ...], ...], start: tuple[core__Expr, ...]) -> tuple[core__Expr, ...]:
    return cdy_rt.primitives.list_fold((lambda acc, stmts: emit__bound_locals(stmts, acc)), start, lists)

def emit__emit_expr(e: core__Expr, env: emit__Env) -> str:
    while True:
        _cdy_t295: object = e
        if isinstance(_cdy_t295, core__Lit):
            form = _cdy_t295.form
            return emit__emit_lit(form)
        elif isinstance(_cdy_t295, core__Local):
            name = _cdy_t295.name
            id_ = _cdy_t295.id_
            return emit__local_py(name, id_, env)
        elif isinstance(_cdy_t295, core__Global):
            module = _cdy_t295.module
            _cdy_name_136 = _cdy_t295.name
            return emit__global_py(module, _cdy_name_136, env)
        elif isinstance(_cdy_t295, core__Prim):
            _cdy_name_137 = _cdy_t295.name
            pos = _cdy_t295.pos
            t = _cdy_t295.t
            return emit__emit_prim(_cdy_name_137, pos, t, env)
        elif isinstance(_cdy_t295, core__Call):
            callee = _cdy_t295.callee
            args = _cdy_t295.args
            _cdy_t_142 = _cdy_t295.t
            return emit__checked_result(callee, _cdy_t_142, emit__emit_call(callee, args, env), env)
        elif isinstance(_cdy_t295, core__If):
            test = _cdy_t295.test
            then = _cdy_t295.then
            other = _cdy_t295.other
            return ('(' + emit__emit_expr(then, env) + ' if ' + emit__emit_expr(test, env) + ' else ' + emit__emit_expr(other, env) + ')')
        elif isinstance(_cdy_t295, core__Do):
            return cdy_rt.primitives.fail('internal error: emit: a do inside an expression (lower should have removed it)')
        elif isinstance(_cdy_t295, core__MatchE):
            return cdy_rt.primitives.fail('internal error: emit: a match inside an expression (lower should have removed it)')
        elif isinstance(_cdy_t295, core__Lambda):
            params = _cdy_t295.params
            body = _cdy_t295.body
            inner = emit__bind_locals(params, env)
            return ('(lambda ' + emit__comma_join(emit__emit_exprs(params, inner)) + ': ' + emit__emit_expr(body, inner) + ')')
        elif isinstance(_cdy_t295, core__Tuple):
            items = _cdy_t295.items
            strs = emit__emit_exprs(items, env)
            if (len(strs) == 1):
                return ('(' + cdy_rt.primitives.at(strs, 0) + ',)')
            else:
                return ('(' + emit__comma_join(strs) + ')')
        elif isinstance(_cdy_t295, core__ListOf):
            _cdy_items_151 = _cdy_t295.items
            _cdy_pos_152 = _cdy_t295.pos
            _cdy_t_153 = _cdy_t295.t
            e = core__Tuple(_cdy_items_151, _cdy_pos_152, _cdy_t_153)
            continue
        elif isinstance(_cdy_t295, core__Fmt):
            parts = _cdy_t295.parts
            _cdy_pos_155 = _cdy_t295.pos
            return emit__emit_format(parts, _cdy_pos_155, env)
        elif isinstance(_cdy_t295, core__Field):
            obj = _cdy_t295.obj
            field = _cdy_t295.field
            _cdy_t_158 = _cdy_t295.t
            return emit__emit_get(obj, field, _cdy_t_158, env)
        elif isinstance(_cdy_t295, core__Assoc):
            _cdy_obj_159 = _cdy_t295.obj
            fields = _cdy_t295.fields
            return (emit__emit_obj(_cdy_obj_159, env) + '._replace(' + emit__comma_join(emit__emit_fields(fields, env)) + ')')
        else:
            assert isinstance(_cdy_t295, core__Temp)
            _cdy_id__161 = _cdy_t295.id_
            return ('_cdy_t' + str(_cdy_id__161))

def emit__emit_obj(obj: core__Expr, env: emit__Env) -> str:
    _cdy_t296: object = obj
    if isinstance(_cdy_t296, core__Local):
        id_ = _cdy_t296.id_
        if cdy_rt.primitives.map_has(env.narrowed, id_):
            _cdy_t297 = cdy_rt.primitives.map_get(env.narrowed, id_, 'Int')
            tmp = _cdy_t297[0]
            _fields = _cdy_t297[1]
            return tmp
        else:
            return emit__emit_expr(obj, env)
    else:
        return emit__emit_expr(obj, env)

def emit__emit_get(obj: core__Expr, field: str, t: core__CType, env: emit__Env) -> str:
    text = (emit__emit_obj(obj, env) + '.' + emit__py_mangle(field))
    _cdy_t298: object = obj
    if isinstance(_cdy_t298, core__Local):
        id_ = _cdy_t298.id_
        _cdy_t301 = cdy_rt.primitives.map_has(env.narrowed, id_)
        if _cdy_t301:
            _cdy_t300 = cdy_rt.primitives.map_get(env.narrowed, id_, 'Int')
            _tmp = _cdy_t300[0]
            fields = _cdy_t300[1]
            _cdy_t299 = cdy_rt.primitives.list_contains(field, fields)
            _cdy_t301 = _cdy_t299
        if _cdy_t301:
            return ("_cdy_cast('" + emit__emit_type(t, env) + "', " + text + ')')
        else:
            return text
    else:
        return text

def emit__emit_format(parts: tuple[core__FPart, ...], pos: form__Pos, env: emit__Env) -> str:
    if (len(parts) == 0):
        return "''"
    else:
        return ('(' + cdy_rt.primitives.join(emit__emit_parts(parts, pos, env), ' + ') + ')')

def emit__emit_parts(parts: tuple[core__FPart, ...], pos: form__Pos, env: emit__Env) -> tuple[str, ...]:
    def _cdy_t303(p: core__FPart) -> str:
        _cdy_t302: object = p
        if isinstance(_cdy_t302, core__FText):
            text = _cdy_t302.text
            return emit__py_str(text)
        else:
            assert isinstance(_cdy_t302, core__FHole)
            e = _cdy_t302.expr
            return emit__emit_text(e, pos, env)
    return cdy_rt.primitives.list_map(_cdy_t303, parts)

def emit__emit_text(e: core__Expr, pos: form__Pos, env: emit__Env) -> str:
    return emit__text_of(emit__emit_expr(e, env), e.t, pos, env)

def emit__text_of(x: str, t: core__CType, pos: form__Pos, env: emit__Env) -> str:
    _cdy_t305: object = t
    if isinstance(_cdy_t305, core__TCon):
        m = _cdy_t305.module
        name = _cdy_t305.name
        _cdy_t304 = (name if (m == core__SYSTEM) else '')
    else:
        _cdy_t304 = ''
    _cdy_name_193 = _cdy_t304
    if cdy_rt.primitives.list_contains(_cdy_name_193, ('String', 'Char')):
        return x
    elif (_cdy_name_193 == 'Int'):
        return ('str(' + x + ')')
    elif (_cdy_name_193 == 'Any'):
        return ('cdy_rt.primitives.text_any(' + x + ')')
    else:
        return emit__show_call(x, t, pos, env)

def emit__show_call(x: str, t: core__CType, pos: form__Pos, env: emit__Env) -> str:
    return ('cdy_rt.primitives.show(' + x + ', ' + emit__show_type(t, pos, env) + ')')

def emit__show_type(t: core__CType, pos: form__Pos, env: emit__Env) -> str:
    _cdy_t306: object = t
    if isinstance(_cdy_t306, core__TCon):
        m = _cdy_t306.module
        name = _cdy_t306.name
        args = _cdy_t306.args
        key = core__global_key(m, name)
        shown = emit__py_str(emit__show_name(m, name))
        if emit__holds_fn(key, env, (key,)):
            return cdy_rt.primitives.fail((form__pos_text(pos) + ("show: a function can't be shown, and " + name + ' holds one')))
        elif (len(args) == 0):
            return shown
        else:
            return ('(' + emit__comma_join(((shown,) + cdy_rt.primitives.list_map((lambda a: emit__show_type(a, pos, env)), args))) + ')')
    elif isinstance(_cdy_t306, core__TFn):
        return cdy_rt.primitives.fail((form__pos_text(pos) + "show: a function can't be shown"))
    else:
        assert isinstance(_cdy_t306, core__TVar)
        _cdy_name_207 = _cdy_t306.name
        _cdy_shown_208 = (('t' + cdy_rt.primitives.substring(_cdy_name_207, 1, len(_cdy_name_207))) if cdy_rt.primitives.starts_with(_cdy_name_207, '?') else _cdy_name_207)
        return cdy_rt.primitives.fail((form__pos_text(pos) + ("show: can't show a value of type " + _cdy_shown_208 + ', a type variable')))

def emit__show_name(m: str, name: str) -> str:
    if (m == core__SYSTEM):
        return name
    else:
        return (m + ('.' + name))

def emit__holds_fn(name: str, env: emit__Env, seen: tuple[str, ...]) -> bool:
    return (cdy_rt.primitives.map_has(env.fields, name) and cdy_rt.primitives.list_any((lambda t: emit__field_holds_fn(t, env, seen)), cdy_rt.primitives.map_get(env.fields, name, 'String')))

def emit__field_holds_fn(t: core__CType, env: emit__Env, seen: tuple[str, ...]) -> bool:
    _cdy_t307: object = t
    if isinstance(_cdy_t307, core__TFn):
        return True
    elif isinstance(_cdy_t307, core__TCon):
        m = _cdy_t307.module
        n = _cdy_t307.name
        args = _cdy_t307.args
        key = core__global_key(m, n)
        return (cdy_rt.primitives.list_any((lambda a: emit__field_holds_fn(a, env, seen)), args) or ((not cdy_rt.primitives.list_contains(key, seen)) and emit__holds_fn(key, env, (seen + (key,)))))
    else:
        return False

def emit__field_show_type(t: core__CType, env: emit__Env) -> str:
    _cdy_t308: object = t
    if isinstance(_cdy_t308, core__TCon):
        m = _cdy_t308.module
        name = _cdy_t308.name
        args = _cdy_t308.args
        shown = emit__py_str(emit__show_name(m, name))
        if (len(args) == 0):
            return shown
        else:
            return ('(' + emit__comma_join(((shown,) + cdy_rt.primitives.list_map((lambda a: emit__field_show_type(a, env)), args))) + ')')
    elif isinstance(_cdy_t308, core__TFn):
        return emit__py_str('Fn')
    else:
        assert isinstance(_cdy_t308, core__TVar)
        _cdy_name_230 = _cdy_t308.name
        return emit__py_str(("'" + _cdy_name_230))

def emit__register_line(module: str, name: str, tvars: tuple[str, ...], fields: tuple[tuple[str, core__CType], ...], level: int, env: emit__Env) -> str:
    _cdy_t311 = emit__global_py(module, name, env)
    _cdy_t312 = emit__py_str(name)
    _cdy_t313 = emit__py_tuple(cdy_rt.primitives.list_map(emit__py_str, tvars))
    def _cdy_t310(f: tuple[str, core__CType]) -> str:
        _cdy_t309 = f
        _name = _cdy_t309[0]
        t = _cdy_t309[1]
        return emit__field_show_type(t, env)
    return emit__line(level, ('cdy_rt.primitives.register_type(' + _cdy_t311 + ', ' + _cdy_t312 + ', ' + _cdy_t313 + ', ' + emit__py_tuple(cdy_rt.primitives.list_map(_cdy_t310, fields)) + ')'))

def emit__py_tuple(items: tuple[str, ...]) -> str:
    if (len(items) == 1):
        return ('(' + cdy_rt.primitives.at(items, 0) + ',)')
    else:
        return ('(' + emit__comma_join(items) + ')')

def emit__emit_fields(fields: tuple[tuple[str, core__Expr], ...], env: emit__Env) -> tuple[str, ...]:
    def _cdy_t315(fv: tuple[str, core__Expr]) -> str:
        _cdy_t314 = fv
        f = _cdy_t314[0]
        v = _cdy_t314[1]
        return (emit__py_mangle(f) + '=' + emit__emit_expr(v, env))
    return cdy_rt.primitives.list_map(_cdy_t315, fields)

def emit__emit_exprs(exprs: tuple[core__Expr, ...], env: emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda e: emit__emit_expr(e, env)), exprs)

def emit__no_suffix(s: str) -> str:
    return cdy_rt.primitives.substring(s, 0, cdy_rt.primitives.int_sub(len(s), 1))

def emit__emit_lit(form: form__Form) -> str:
    _cdy_t316: object = form
    if isinstance(_cdy_t316, form__Txt):
        v = _cdy_t316.val
        return emit__py_str(v)
    elif isinstance(_cdy_t316, form__CharLit):
        _cdy_v_252 = _cdy_t316.val
        return emit__py_str((_cdy_v_252))
    elif isinstance(_cdy_t316, form__IntLit):
        _cdy_v_253 = _cdy_t316.val
        return str(_cdy_v_253)
    elif isinstance(_cdy_t316, form__LongLit):
        _cdy_v_254 = _cdy_t316.val
        return emit__no_suffix(cdy_rt.primitives.show(_cdy_v_254, 'Long'))
    elif isinstance(_cdy_t316, form__ByteLit):
        _cdy_v_255 = _cdy_t316.val
        return emit__no_suffix(cdy_rt.primitives.show(_cdy_v_255, 'Byte'))
    elif isinstance(_cdy_t316, form__FloatLit):
        _cdy_v_256 = _cdy_t316.val
        return cdy_rt.primitives.show(cdy_rt.primitives.num_to_double(_cdy_v_256), 'Double')
    elif isinstance(_cdy_t316, form__DoubleLit):
        _cdy_v_257 = _cdy_t316.val
        return cdy_rt.primitives.show(_cdy_v_257, 'Double')
    elif isinstance(_cdy_t316, form__BoolLit):
        _cdy_v_258 = _cdy_t316.val
        if _cdy_v_258:
            return 'True'
        else:
            return 'False'
    else:
        return cdy_rt.primitives.fail('internal error: emit: not a literal')

def emit__emit_prim(name: str, pos: form__Pos, t: core__CType, env: emit__Env) -> str:
    if (name == 'show'):
        _cdy_t317: object = t
        if isinstance(_cdy_t317, core__TFn):
            params = _cdy_t317.params
            return ('(lambda _cdy_x: ' + emit__show_call('_cdy_x', cdy_rt.primitives.at(params, 0), pos, env) + ')')
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + "show: its type isn't known here"))
    elif (name == 'text'):
        _cdy_t318: object = t
        if isinstance(_cdy_t318, core__TFn):
            _cdy_params_264 = _cdy_t318.params
            return ('(lambda _cdy_x: ' + emit__text_of('_cdy_x', cdy_rt.primitives.at(_cdy_params_264, 0), pos, env) + ')')
        else:
            return cdy_rt.primitives.fail((form__pos_text(pos) + "text: its type isn't known here"))
    elif cdy_rt.primitives.list_contains(core__spelling_kind(env.spellings, name), core__TYPED_KINDS):
        return core__spelling_py(env.spellings, name)
    elif (emit__checked_op(name, emit__value_size(t)) != ''):
        return emit__checked_op(name, emit__value_size(t))
    elif (core__spelling_value(env.spellings, name) != ''):
        return core__spelling_value(env.spellings, name)
    else:
        return cdy_rt.primitives.fail((form__pos_text(pos) + ('the operator ' + name + " can't be used as a value, for now; wrap it in a fn")))

def emit__int_size(t: core__CType) -> str:
    _cdy_t319: object = t
    if isinstance(_cdy_t319, core__TCon):
        m = _cdy_t319.module
        name = _cdy_t319.name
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

def emit__checked_op(name: str, size: str) -> str:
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

def emit__numeric_functions(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, bool]:
    def _cdy_t321(m: _cdy_Mapping[str, bool], top: core__Top) -> _cdy_Mapping[str, bool]:
        _cdy_t320: object = top
        if isinstance(_cdy_t320, core__TDefn):
            module = _cdy_t320.module
            name = _cdy_t320.name
            t = _cdy_t320.t
            if emit__numeric_result(t):
                return cdy_rt.primitives.map_set(m, core__global_key(module, name), True)
            else:
                return m
        else:
            return m
    return cdy_rt.primitives.list_fold(_cdy_t321, {}, tops)

def emit__numeric_result(t: core__CType) -> bool:
    _cdy_t322: object = t
    if isinstance(_cdy_t322, core__TFn):
        ret = _cdy_t322.ret
        _cdy_t323: object = ret
        if isinstance(_cdy_t323, core__TVar):
            v = _cdy_t323.name
            return cdy_rt.primitives.list_contains(core__constraint_of(v), ('number', 'integer', 'float'))
        else:
            return False
    else:
        return False

def emit__checked_result(callee: core__Expr, t: core__CType, py: str, env: emit__Env) -> str:
    _cdy_t324: object = callee
    if isinstance(_cdy_t324, core__Global):
        module = _cdy_t324.module
        name = _cdy_t324.name
        size = emit__int_size(t)
        key = core__global_key(module, name)
        ty = emit__py_str(emit__type_name(size))
        where = emit__py_str(key)
        if ((size != '') and (size != 'double') and cdy_rt.primitives.map_has(env.numeric, key)):
            if (size == 'float'):
                return ('cdy_rt.primitives.to_f32(' + py + ')')
            else:
                return ('cdy_rt.primitives.in_range(' + py + ', ' + ty + ', ' + where + ')')
        else:
            return py
    else:
        return py

def emit__type_name(size: str) -> str:
    if (size == 'int'):
        return 'Int'
    elif (size == 'long'):
        return 'Long'
    else:
        return 'Byte'

def emit__value_size(t: core__CType) -> str:
    _cdy_t325: object = t
    if isinstance(_cdy_t325, core__TFn):
        params = _cdy_t325.params
        if (len(params) > 0):
            return emit__int_size(cdy_rt.primitives.at(params, 0))
        else:
            return ''
    else:
        return ''

def emit__emit_call(callee: core__Expr, args: tuple[core__Expr, ...], env: emit__Env) -> str:
    strs = emit__emit_exprs(args, env)
    _cdy_t326: object = callee
    if isinstance(_cdy_t326, core__Prim):
        name = _cdy_t326.name
        pos = _cdy_t326.pos
        if (name == 'text'):
            return emit__emit_text(cdy_rt.primitives.at(args, 0), pos, env)
        elif (name == 'show'):
            return emit__show_call(cdy_rt.primitives.at(strs, 0), cdy_rt.primitives.at(args, 0).t, pos, env)
        else:
            return emit__emit_prim_call(name, args, strs, env)
    else:
        return (emit__emit_expr(callee, env) + '(' + emit__comma_join(strs) + ')')

def emit__is_tup(t: core__CType) -> bool:
    _cdy_t327: object = t
    if isinstance(_cdy_t327, core__TCon):
        m = _cdy_t327.module
        name = _cdy_t327.name
        return ((m == 'system') and (name == 'Tup'))
    else:
        return False

def emit__key_type(t: core__CType, env: emit__Env) -> str:
    if emit__showable(t, env):
        return (', ' + emit__show_type(t, form__NOWHERE, env))
    else:
        return ''

def emit__showable(t: core__CType, env: emit__Env) -> bool:
    _cdy_t328: object = t
    if isinstance(_cdy_t328, core__TCon):
        m = _cdy_t328.module
        name = _cdy_t328.name
        args = _cdy_t328.args
        return ((not emit__holds_fn(core__global_key(m, name), env, (core__global_key(m, name),))) and cdy_rt.primitives.list_all((lambda a: emit__showable(a, env)), args))
    else:
        return False

def emit__emit_prim_call(name: str, args: tuple[core__Expr, ...], strs: tuple[str, ...], env: emit__Env) -> str:
    kind = core__spelling_kind(env.spellings, name)
    py = core__spelling_py(env.spellings, name)
    op = (' ' + py + ' ')
    if (emit__checked_op(name, emit__int_size(cdy_rt.primitives.at(args, 0).t)) != ''):
        f = emit__checked_op(name, emit__int_size(cdy_rt.primitives.at(args, 0).t))
        return cdy_rt.primitives.list_fold((lambda acc, s: (f + '(' + acc + ', ' + s + ')')), cdy_rt.primitives.at(strs, 0), cdy_rt.primitives.list_drop(1, strs))
    elif cdy_rt.primitives.list_contains(kind, ('binop', 'compare', 'boolop')):
        return ('(' + cdy_rt.primitives.join(strs, op) + ')')
    elif (kind == 'unary'):
        return ('(' + py + ' ' + cdy_rt.primitives.at(strs, 0) + ')')
    elif (name == 'map.at'):
        return (py + '(' + emit__comma_join(strs) + emit__key_type(cdy_rt.primitives.at(args, 1).t, env) + ')')
    elif ((kind == 'index') and emit__is_tup(cdy_rt.primitives.at(args, 0).t)):
        return (cdy_rt.primitives.at(strs, 0) + '[' + cdy_rt.primitives.at(strs, 1) + ']')
    else:
        return (py + '(' + emit__comma_join(strs) + ')')

def emit__emit_type(t: core__CType, env: emit__Env) -> str:
    _cdy_t329: object = t
    if isinstance(_cdy_t329, core__TVar):
        name = _cdy_t329.name
        if cdy_rt.primitives.starts_with(name, '?'):
            return '_cdy_Any'
        elif (core__constraint_of(name) == 'integer'):
            return 'int'
        elif (core__constraint_of(name) == 'float'):
            return 'float'
        else:
            return emit__py_mangle(name)
    elif isinstance(_cdy_t329, core__TFn):
        params = _cdy_t329.params
        ret = _cdy_t329.ret
        return ('_cdy_Callable[[' + emit__comma_join(emit__emit_types(params, env)) + '], ' + emit__emit_type(ret, env) + ']')
    else:
        assert isinstance(_cdy_t329, core__TCon)
        m = _cdy_t329.module
        _cdy_name_326 = _cdy_t329.name
        args = _cdy_t329.args
        if (m == core__SYSTEM):
            return emit__emit_tcon(_cdy_name_326, emit__emit_types(args, env), env.spellings)
        else:
            return emit__emit_tcon(emit__spelled(m, _cdy_name_326, env), emit__emit_types(args, env), {})

def emit__emit_types(types: tuple[core__CType, ...], env: emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda t: emit__emit_type(t, env)), types)

def emit__emit_tcon(name: str, args: tuple[str, ...], spellings: _cdy_Mapping[str, tuple[str, str, str]]) -> str:
    if (core__spelling_kind(spellings, name) == 'type'):
        return cdy_rt.primitives.replace(core__spelling_py(spellings, name), '{}', emit__comma_join(args))
    elif (name == 'Tup'):
        return ('tuple[' + emit__comma_join(args) + ']')
    elif (len(args) == 0):
        return emit__py_mangle(name)
    else:
        return (emit__py_mangle(name) + '[' + emit__comma_join(args) + ']')

def emit__type_vars(types: tuple[core__CType, ...], start: tuple[str, ...]) -> tuple[str, ...]:
    def _cdy_t331(acc: tuple[str, ...], t: core__CType) -> tuple[str, ...]:
        _cdy_t330: object = t
        if isinstance(_cdy_t330, core__TVar):
            name = _cdy_t330.name
            if cdy_rt.primitives.list_contains(name, acc):
                return acc
            else:
                return (acc + (name,))
        elif isinstance(_cdy_t330, core__TCon):
            args = _cdy_t330.args
            return emit__type_vars(args, acc)
        else:
            assert isinstance(_cdy_t330, core__TFn)
            params = _cdy_t330.params
            ret = _cdy_t330.ret
            return emit__type_vars((params + (ret,)), acc)
    return cdy_rt.primitives.list_fold(_cdy_t331, start, types)

def emit__emit_stmt(s: lower__Stmt, level: int, env: emit__Env) -> str:
    _cdy_t332: object = s
    if isinstance(_cdy_t332, lower__SRecord):
        m = _cdy_t332.module
        name = _cdy_t332.name
        tvars = _cdy_t332.tvars
        fields = _cdy_t332.fields
        checked = emit__check_py_fields(('deft ' + emit__candy_name(core__global_key(m, name), env)), fields, {})
        return ('\n' + emit__line(level, ('class ' + emit__global_py(m, name, env) + emit__type_params(tvars) + '(_cdy_NamedTuple):')) + emit__emit_record_fields(fields, cdy_rt.primitives.int_add(level, 1), env) + emit__eq_methods(cdy_rt.primitives.int_add(level, 1)) + emit__register_line(m, name, tvars, fields, level, env))
    elif isinstance(_cdy_t332, lower__SSum):
        _cdy_m_350 = _cdy_t332.module
        _cdy_name_351 = _cdy_t332.name
        _cdy_tvars_352 = _cdy_t332.tvars
        variants = _cdy_t332.variants
        return (emit__emit_variants(_cdy_m_350, _cdy_name_351, variants, _cdy_tvars_352, level, env) + emit__line(level, ('type ' + emit__global_py(_cdy_m_350, _cdy_name_351, env) + emit__type_params(_cdy_tvars_352) + ' = ' + cdy_rt.primitives.join(emit__variant_refs(_cdy_m_350, variants, _cdy_tvars_352, env), ' | '))))
    elif isinstance(_cdy_t332, lower__SMatch):
        temp = _cdy_t332.temp
        subject = _cdy_t332.subject
        cases = _cdy_t332.cases
        default = _cdy_t332.default
        t = emit__emit_expr(temp, env)
        val = emit__emit_expr(subject, env)
        generic = cdy_rt.primitives.map_has(env.generic, emit__case_key(cdy_rt.primitives.at(cases, 0)))
        typed = (generic or cdy_rt.primitives.list_any((lambda c: (emit__case_key(c) == '')), cases))
        return (emit__line(level, ((t + ' = ' + val) if typed else (t + ': object = ' + val))) + emit__emit_match(t, cases, default, ((not typed) and (len(default) == 0)), 'if', level, env, subject, 0))
    elif isinstance(_cdy_t332, lower__SLoop):
        body = _cdy_t332.body
        return (emit__line(level, 'while True:') + emit__emit_block(body, cdy_rt.primitives.int_add(level, 1), env))
    elif isinstance(_cdy_t332, lower__SRebind):
        targets = _cdy_t332.targets
        vals = _cdy_t332.vals
        return emit__line(level, ((emit__emit_expr(cdy_rt.primitives.at(targets, 0), env) + ' = ' + emit__emit_expr(cdy_rt.primitives.at(vals, 0), env)) if (len(targets) == 1) else (emit__comma_join(emit__emit_exprs(targets, env)) + ' = (' + emit__comma_join(emit__emit_exprs(vals, env)) + ')')))
    elif isinstance(_cdy_t332, lower__SContinue):
        return emit__line(level, 'continue')
    elif isinstance(_cdy_t332, lower__SAssign):
        target = _cdy_t332.target
        _cdy_val_367 = _cdy_t332.val
        return emit__line(level, (emit__emit_expr(target, env) + emit__lambda_annotation(target, _cdy_val_367, env) + ' = ' + emit__emit_expr(_cdy_val_367, env)))
    elif isinstance(_cdy_t332, lower__SDefAssign):
        _cdy_m_368 = _cdy_t332.module
        _cdy_name_369 = _cdy_t332.name
        _cdy_val_370 = _cdy_t332.val
        _cdy_t_371 = _cdy_t332.t
        return emit__line(level, (emit__global_py(_cdy_m_368, _cdy_name_369, env) + ': ' + emit__emit_type(_cdy_t_371, env) + ' = ' + emit__emit_expr(_cdy_val_370, env)))
    elif isinstance(_cdy_t332, lower__SExpr):
        e = _cdy_t332.expr
        return emit__line(level, emit__emit_expr(e, env))
    elif isinstance(_cdy_t332, lower__SReturn):
        _cdy_e_373 = _cdy_t332.val
        return emit__line(level, ('return ' + emit__emit_expr(_cdy_e_373, env)))
    elif isinstance(_cdy_t332, lower__SIf):
        test = _cdy_t332.test
        then = _cdy_t332.then
        other = _cdy_t332.other
        return emit__emit_if('if', test, then, other, level, env)
    elif isinstance(_cdy_t332, lower__SFunc):
        _cdy_m_377 = _cdy_t332.module
        _cdy_name_378 = _cdy_t332.name
        params = _cdy_t332.params
        _cdy_body_380 = _cdy_t332.body
        _cdy_t_381 = _cdy_t332.t
        return emit__emit_func(_cdy_m_377, _cdy_name_378, params, _cdy_body_380, _cdy_t_381, level, env)
    else:
        assert isinstance(_cdy_t332, lower__SLocalFunc)
        _cdy_target_382 = _cdy_t332.target
        _cdy_params_383 = _cdy_t332.params
        _cdy_body_384 = _cdy_t332.body
        _cdy_t_385 = _cdy_t332.t
        inner = emit__bind_locals((_cdy_params_383 + emit__bound_locals(_cdy_body_384, ())), env)
        _cdy_t333: object = _cdy_t_385
        if isinstance(_cdy_t333, core__TFn):
            types = _cdy_t333.params
            ret = _cdy_t333.ret
            return (emit__line(level, ('def ' + emit__emit_expr(_cdy_target_382, env) + '(' + emit__comma_join(emit__emit_params(_cdy_params_383, types, inner, ())) + ') -> ' + emit__emit_type(ret, env) + ':')) + emit__emit_block(_cdy_body_384, cdy_rt.primitives.int_add(level, 1), inner))
        else:
            return (emit__line(level, ('def ' + emit__emit_expr(_cdy_target_382, env) + '(' + emit__comma_join(emit__emit_any_params(_cdy_params_383, inner)) + ') -> _cdy_Any:')) + emit__emit_block(_cdy_body_384, cdy_rt.primitives.int_add(level, 1), inner))

def emit__lambda_annotation(target: core__Expr, val: core__Expr, env: emit__Env) -> str:
    _cdy_t334: object = target
    if isinstance(_cdy_t334, core__Local):
        _cdy_t335: object = val
        if isinstance(_cdy_t335, core__Lambda):
            t = _cdy_t335.t
            _cdy_t336: object = t
            if isinstance(_cdy_t336, core__TFn):
                return (': ' + emit__emit_type(t, env))
            else:
                return ''
        else:
            return ''
    else:
        return ''

def emit__emit_if(keyword: str, test: core__Expr, then: tuple[lower__Stmt, ...], other: tuple[lower__Stmt, ...], level: int, env: emit__Env) -> str:
    _cdy_t340 = emit__line(level, (keyword + ' ' + emit__emit_expr(test, env) + ':'))
    _cdy_t341 = emit__emit_block(then, cdy_rt.primitives.int_add(level, 1), env)
    if (len(other) == 0):
        _cdy_t339 = ''
    elif (len(other) == 1):
        _cdy_t338: object = cdy_rt.primitives.at(other, 0)
        if isinstance(_cdy_t338, lower__SIf):
            test2 = _cdy_t338.test
            then2 = _cdy_t338.then
            other2 = _cdy_t338.other
            _cdy_t337 = emit__emit_if('elif', test2, then2, other2, level, env)
        else:
            _cdy_t337 = (emit__line(level, 'else:') + emit__emit_block(other, cdy_rt.primitives.int_add(level, 1), env))
        _cdy_t339 = _cdy_t337
    else:
        _cdy_t339 = (emit__line(level, 'else:') + emit__emit_block(other, cdy_rt.primitives.int_add(level, 1), env))
    return (_cdy_t340 + _cdy_t341 + _cdy_t339)

def emit__emit_any_params(params: tuple[core__Expr, ...], env: emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda p: (emit__emit_expr(p, env) + ': _cdy_Any')), params)

def emit__type_params(tvars: tuple[str, ...]) -> str:
    params = cdy_rt.primitives.list_filter((lambda v: (not cdy_rt.primitives.list_contains(core__constraint_of(v), ('integer', 'float')))), tvars)
    if (len(params) == 0):
        return ''
    else:
        return ('[' + emit__comma_join(cdy_rt.primitives.list_map(emit__type_param, params)) + ']')

def emit__type_param(v: str) -> str:
    c = core__constraint_of(v)
    takes = ('(int, float)' if (c == 'number') else ('(int, float, str)' if (c == 'comparable') else ('(str, tuple[_cdy_Any, ...])' if (c == 'appendable') else '')))
    if (takes == ''):
        return emit__py_mangle(v)
    else:
        return (emit__py_mangle(v) + ': ' + takes)

def emit__eq_methods(level: int) -> str:
    return (emit__line(level, 'def __eq__(self, other: object) -> bool:') + emit__line(cdy_rt.primitives.int_add(level, 1), 'return type(self) is type(other) and tuple.__eq__(self, other)') + emit__line(level, 'def __ne__(self, other: object) -> bool:') + emit__line(cdy_rt.primitives.int_add(level, 1), 'return not self == other') + emit__line(level, 'def __hash__(self) -> int:') + emit__line(cdy_rt.primitives.int_add(level, 1), 'return hash((type(self), tuple(self)))'))

def emit__emit_record_fields(fields: tuple[tuple[str, core__CType], ...], level: int, env: emit__Env) -> str:
    def _cdy_t343(ft: tuple[str, core__CType]) -> str:
        _cdy_t342 = ft
        f = _cdy_t342[0]
        t = _cdy_t342[1]
        return emit__line(level, (emit__py_mangle(f) + ': ' + emit__emit_type(t, env)))
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map(_cdy_t343, fields), '')

def emit__check_py_fields(owner: str, fields: tuple[tuple[str, core__CType], ...], start: _cdy_Mapping[str, str]) -> bool:
    def _cdy_t345(seen: _cdy_Mapping[str, str], ft: tuple[str, core__CType]) -> _cdy_Mapping[str, str]:
        _cdy_t344 = ft
        f = _cdy_t344[0]
        _t = _cdy_t344[1]
        py = emit__py_mangle(f)
        if cdy_rt.primitives.map_has(seen, py):
            return cdy_rt.primitives.fail((owner + ': fields ' + cdy_rt.primitives.map_get(seen, py, 'String') + ' and ' + f + ' are one name in Python (' + py + ')'))
        elif (cdy_rt.primitives.substring(py, 0, 1) == '_'):
            return cdy_rt.primitives.fail((owner + ': field ' + f + " can't start with _ in Python (" + py + ')'))
        else:
            return cdy_rt.primitives.map_set(seen, py, f)
    _seen = cdy_rt.primitives.list_fold(_cdy_t345, start, fields)
    return True

def emit__used_tvars(tvars: tuple[str, ...], used: tuple[str, ...]) -> tuple[str, ...]:
    return cdy_rt.primitives.list_filter((lambda v: cdy_rt.primitives.list_contains(v, used)), tvars)

def emit__field_types(fields: tuple[tuple[str, core__CType], ...]) -> tuple[core__CType, ...]:
    def _cdy_t347(f: tuple[str, core__CType]) -> core__CType:
        _cdy_t346 = f
        t = _cdy_t346[1]
        return t
    return cdy_rt.primitives.list_map(_cdy_t347, fields)

def emit__variant_tvars(v: core__Variant, tvars: tuple[str, ...]) -> tuple[str, ...]:
    return emit__used_tvars(tvars, emit__type_vars(emit__field_types(v.fields), ()))

def emit__emit_variants(module: str, sum_: str, variants: tuple[core__Variant, ...], tvars: tuple[str, ...], level: int, env: emit__Env) -> str:
    def _cdy_t348(v: core__Variant) -> str:
        checked = emit__check_py_fields(('deft ' + emit__candy_name(core__global_key(module, sum_), env) + ', variant ' + v.name), v.fields, {})
        head = ('class ' + emit__global_py(module, v.name, env) + emit__type_params(emit__variant_tvars(v, tvars)) + '(_cdy_NamedTuple):')
        body = (emit__emit_record_fields(v.fields, cdy_rt.primitives.int_add(level, 1), env) + emit__eq_methods(cdy_rt.primitives.int_add(level, 1)))
        register = emit__register_line(module, v.name, tvars, v.fields, level, env)
        return ('\n' + emit__line(level, head) + body + register)
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map(_cdy_t348, variants), '')

def emit__variant_refs(module: str, variants: tuple[core__Variant, ...], tvars: tuple[str, ...], env: emit__Env) -> tuple[str, ...]:
    return cdy_rt.primitives.list_map((lambda v: (emit__global_py(module, v.name, env) + emit__type_params(emit__variant_tvars(v, tvars)))), variants)

def emit__case_key(c: lower__Case) -> str:
    _cdy_t349: object = c.pat
    if isinstance(_cdy_t349, core__PCon):
        m = _cdy_t349.module
        v = _cdy_t349.name
        record = _cdy_t349.record
        if record:
            return ''
        else:
            return core__global_key(m, v)
    else:
        return ''

def emit__emit_match(subj: str, cases: tuple[lower__Case, ...], default: tuple[tuple[lower__Stmt, ...], ...], assert_last: bool, keyword: str, level: int, env: emit__Env, subject: core__Expr, k: int) -> str:
    if (len(cases) == 0):
        if (len(default) == 0):
            return ''
        else:
            return (emit__line(level, 'else:') + emit__emit_block(cdy_rt.primitives.at(default, 0), cdy_rt.primitives.int_add(level, 1), env))
    else:
        c = cdy_rt.primitives.at(cases, 0)
        _cdy_t350 = emit__emit_pat(c.pat, subj, True, subj, False, k, env)
        tests = _cdy_t350[0]
        binds = _cdy_t350[1]
        k1 = _cdy_t350[2]
        cenv = emit__case_env(subject, subj, emit__case_key(c), env)
        conj = cdy_rt.primitives.join(tests, ' and ')
        if (len(tests) == 0):
            if (keyword == 'if'):
                return emit__emit_case(binds, c.body, level, cenv)
            else:
                return (emit__line(level, 'else:') + emit__emit_case(binds, c.body, cdy_rt.primitives.int_add(level, 1), cenv))
        elif (assert_last and (len(cases) == 1)):
            inner = (level if (keyword == 'if') else cdy_rt.primitives.int_add(level, 1))
            return (('' if (keyword == 'if') else emit__line(level, 'else:')) + emit__line(inner, ('assert ' + conj)) + emit__emit_case(binds, c.body, inner, cenv))
        else:
            return (emit__line(level, (keyword + ' ' + conj + ':')) + emit__emit_case(binds, c.body, cdy_rt.primitives.int_add(level, 1), cenv) + emit__emit_match(subj, prelude__rest(cases), default, assert_last, 'elif', level, env, subject, k1))

def emit__emit_case(binds: tuple[str, ...], body: tuple[lower__Stmt, ...], level: int, env: emit__Env) -> str:
    text = (cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda b: emit__line(level, b)), binds), '') + emit__emit_stmts(body, level, env))
    if (text == ''):
        return emit__line(level, 'pass')
    else:
        return text

def emit__emit_pat(p: core__Pat, at: str, simple: bool, temp: str, ann: bool, k: int, env: emit__Env) -> tuple[tuple[str, ...], tuple[str, ...], int]:
    _cdy_t351: object = p
    if isinstance(_cdy_t351, core__PBind):
        loc = _cdy_t351.local
        note = ((': ' + emit__emit_type(loc.t, env)) if ann else '')
        return ((), ((emit__emit_expr(loc, env) + note + ' = ' + at),), k)
    elif isinstance(_cdy_t351, core__PLit):
        lit = _cdy_t351.lit
        return (((at + ' == ' + emit__emit_expr(lit, env)),), (), k)
    elif isinstance(_cdy_t351, core__PTup):
        items = _cdy_t351.items
        return emit__emit_sub_pats(items, cdy_rt.primitives.list_map((lambda i: (at + '[' + str(i) + ']')), cdy_rt.primitives.list_range(0, len(items))), temp, False, k, env)
    elif isinstance(_cdy_t351, core__PCon):
        m = _cdy_t351.module
        v = _cdy_t351.name
        record = _cdy_t351.record
        fields = _cdy_t351.fields
        args = _cdy_t351.args
        cls = emit__global_py(m, v, env)
        named = (simple or record)
        w = (at if named else (temp + '_' + str(k)))
        k1 = (k if named else cdy_rt.primitives.int_add(k, 1))
        test = (() if record else ((('isinstance(' + at + ', ' + cls + ')'),) if simple else (('isinstance((' + w + ' := ' + at + '), ' + cls + ')'),)))
        _cdy_t352 = emit__emit_sub_pats(args, cdy_rt.primitives.list_map((lambda f: (w + '.' + emit__py_mangle(f))), fields), temp, cdy_rt.primitives.map_has(env.generic, core__global_key(m, v)), k1, env)
        ts = _cdy_t352[0]
        bs = _cdy_t352[1]
        k2 = _cdy_t352[2]
        return ((test + ts), bs, k2)
    else:
        return ((), (), k)

def emit__emit_sub_pats(ps: tuple[core__Pat, ...], ats: tuple[str, ...], temp: str, ann: bool, k: int, env: emit__Env) -> tuple[tuple[str, ...], tuple[str, ...], int]:
    def _cdy_t356(acc: tuple[tuple[str, ...], tuple[str, ...], int], pa: tuple[core__Pat, str]) -> tuple[tuple[str, ...], tuple[str, ...], int]:
        _cdy_t353 = acc
        ts = _cdy_t353[0]
        bs = _cdy_t353[1]
        n = _cdy_t353[2]
        _cdy_t354 = pa
        p = _cdy_t354[0]
        at = _cdy_t354[1]
        _cdy_t355 = emit__emit_pat(p, at, False, temp, ann, n, env)
        ts1 = _cdy_t355[0]
        bs1 = _cdy_t355[1]
        n1 = _cdy_t355[2]
        return ((ts + ts1), (bs + bs1), n1)
    return cdy_rt.primitives.list_fold(_cdy_t356, (emit__NO_TEXT, emit__NO_TEXT, k), cdy_rt.primitives.list_zip(ps, ats))
emit__NO_TEXT: tuple[str, ...] = ()

def emit__case_env(subject: core__Expr, subj: str, variant: str, env: emit__Env) -> emit__Env:
    _cdy_t357: object = subject
    if isinstance(_cdy_t357, core__Local):
        id_ = _cdy_t357.id_
        if (variant == ''):
            return env
        else:
            fields = (cdy_rt.primitives.map_get(env.generic, variant, 'String') if cdy_rt.primitives.map_has(env.generic, variant) else ())
            return env._replace(narrowed=cdy_rt.primitives.map_set(env.narrowed, id_, (subj, fields)))
    else:
        return env

def emit__emit_stmts(stmts: tuple[lower__Stmt, ...], level: int, env: emit__Env) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda st: emit__emit_stmt(st, level, env)), stmts), '')

def emit__emit_block(stmts: tuple[lower__Stmt, ...], level: int, env: emit__Env) -> str:
    if (len(stmts) == 0):
        return emit__line(level, 'pass')
    else:
        return emit__emit_stmts(stmts, level, env)

def emit__emit_params(params: tuple[core__Expr, ...], types: tuple[core__CType, ...], env: emit__Env, acc: tuple[str, ...]) -> tuple[str, ...]:
    while True:
        if (len(params) == 0):
            return acc
        else:
            params, types, acc = (prelude__rest(params), prelude__rest(types), (acc + (emit__emit_param(cdy_rt.primitives.at(params, 0), cdy_rt.primitives.at(types, 0), env),)))
            continue

def emit__emit_param(param: core__Expr, t: core__CType, env: emit__Env) -> str:
    if core__is_rest(t):
        return ('*' + emit__emit_expr(param, env) + ': ' + emit__emit_type(cdy_rt.primitives.at(core__rest_item(t), 0), env))
    else:
        return (emit__emit_expr(param, env) + ': ' + emit__emit_type(t, env))

def emit__emit_func(module: str, name: str, params: tuple[core__Expr, ...], body: tuple[lower__Stmt, ...], t: core__CType, level: int, env: emit__Env) -> str:
    _cdy_t358: object = t
    if isinstance(_cdy_t358, core__TFn):
        types = _cdy_t358.params
        ret = _cdy_t358.ret
        inner = emit__bind_locals((params + emit__bound_locals(body, ())), env._replace(locals_={}))
        tvars = emit__type_vars((types + (ret,)), ())
        tparams = emit__type_params(tvars)
        args = emit__comma_join(emit__emit_params(params, types, inner, ()))
        return ('\n' + emit__line(level, ('def ' + emit__global_py(module, name, env) + tparams + '(' + args + ') -> ' + emit__emit_type(ret, env) + ':')) + emit__emit_block(body, cdy_rt.primitives.int_add(level, 1), inner))
    else:
        return cdy_rt.primitives.fail(('defn ' + name + ': its sig must be a function type'))

def emit__emit_imports(modules: tuple[str, ...]) -> str:
    return cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda m: ('import ' + m + '\n')), modules), '')

def emit__emit_main(env: emit__Env) -> str:
    name = emit__global_py(env.top, 'main', env)
    return ('\n\nif __name__ == "__main__":\n' + emit__indent(1) + 'cdy_rt.primitives.run_main(' + name + ')\n')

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
    seen: _cdy_Mapping[str, bool]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Imports, 'Imports', (), (('List', 'form.Macro'), ('List', 'expand.MacroFile'), ('Map', 'String', 'Bool')))

class expand__Ready(_cdy_NamedTuple):
    module: include__Module
    forms: tuple[form__Form, ...]
    macros: _cdy_Mapping[str, form__Macro]
    exports: core__Exports
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Ready, 'Ready', (), ('include.Module', ('List', 'form.Form'), ('Map', 'String', 'form.Macro'), 'core.Exports'))

class expand__Reading(_cdy_NamedTuple):
    done: tuple[expand__Ready, ...]
    seen: _cdy_Mapping[str, bool]
    ex: expand__Expander
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Reading, 'Reading', (), (('List', 'expand.Ready'), ('Map', 'String', 'Bool'), 'expand.Expander'))

class expand__Pass(_cdy_NamedTuple):
    queue: tuple[form__Form, ...]
    kept: tuple[form__Form, ...]
    imports: tuple[include__Imp, ...]
    imported: expand__Imports
    own: tuple[form__Macro, ...]
    macros: _cdy_Mapping[str, form__Macro]
    defs: tuple[form__Form, ...]
    fresh: bool
    r: expand__Reading
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Pass, 'Pass', (), (('List', 'form.Form'), ('List', 'form.Form'), ('List', 'include.Imp'), 'expand.Imports', ('List', 'form.Macro'), ('Map', 'String', 'form.Macro'), ('List', 'form.Form'), 'Bool', 'expand.Reading'))

class expand__Expander(_cdy_NamedTuple):
    builtins: _cdy_Mapping[str, core__Builtin]
    load_file: _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]]
    load_own: _cdy_Callable[[tuple[form__Form, ...], tuple[expand__MacroFile, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]
    prelude: expand__Imports
    loaded: _cdy_Mapping[str, expand__MacroFile]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(expand__Expander, 'Expander', (), (('Map', 'String', 'core.Builtin'), 'Fn', 'Fn', 'expand.Imports', ('Map', 'String', 'expand.MacroFile')))

def expand__new_expander(builtins: _cdy_Mapping[str, core__Builtin], load_file: _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]], load_own: _cdy_Callable[[tuple[form__Form, ...], tuple[expand__MacroFile, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]) -> expand__Expander:
    bare = expand__Expander(builtins, load_file, load_own, expand__Imports((), (), {}), {})
    _cdy_path_4 = include__library_path('prelude_macros.cdy')
    form = form__Lst((form__Sym('import-macros', form__NOWHERE), form__Txt(_cdy_path_4, form__NOWHERE)), form__NOWHERE)
    _cdy_t359 = expand__import_file(form, bare, (), bare.prelude)
    imports = _cdy_t359[0]
    ex = _cdy_t359[1]
    return ex._replace(prelude=imports)

def expand__read_program(_cdy_path_8: str, ex: expand__Expander) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    return expand__finished(expand__expand_module(_cdy_path_8, cdy_rt.primitives.path_resolve(_cdy_path_8), read__read_source(_cdy_path_8, cdy_rt.primitives.slurp(_cdy_path_8)), cdy_rt.primitives.path_dir(_cdy_path_8), (), expand__Reading((), {}, ex)))

def expand__read_text(text: str, ex: expand__Expander) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    return expand__finished(expand__expand_module('', '', read__read_source('', text), '.', (), expand__Reading((), {}, ex)))

def expand__finished(r: expand__Reading) -> tuple[tuple[expand__Ready, ...], expand__Expander]:
    done = r.done
    checked = include__unique_stems(cdy_rt.primitives.list_map((lambda d: d.module), cdy_rt.primitives.list_take(cdy_rt.primitives.int_sub(len(done), 1), done)), {})
    return (done, r.ex)

def expand__expand_module(_cdy_path_16: str, key: str, forms: tuple[form__Form, ...], dir_: str, stack: tuple[str, ...], r: expand__Reading) -> expand__Reading:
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

def expand__run_module(key: str, forms: tuple[form__Form, ...], dir_: str, stack: tuple[str, ...], macro_file: bool, loading: tuple[str, ...], r: expand__Reading) -> expand__Pass:
    ex = r.ex
    prelude = ex.prelude
    start = expand__Pass(forms, (), (), prelude, (), expand__macro_map(prelude.macros, {}), (), False, r._replace(seen=cdy_rt.primitives.map_set(r.seen, key, True)))
    inside = (stack + (key,))
    def _cdy_t361(acc: expand__Pass, i: tuple[str, include__Imp]) -> expand__Pass:
        _cdy_t360 = i
        _cdy_path_45 = _cdy_t360[0]
        imp = _cdy_t360[1]
        return expand__with_import(acc, _cdy_path_45, imp, inside)
    p = cdy_rt.primitives.list_fold(_cdy_t361, start, include__prelude_module(key))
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
    p0 = p._replace(queue=prelude__rest(p.queue))
    if (expand__head_of(form) == 'defmacro'):
        return expand__add_def(p0, form)
    else:
        p1 = (p0 if macro_file else expand__load_own(p0))
        return expand__top_form(p1, expand__expand_top(form, p1.macros), dir_, inside, loading)

def expand__top_form(p: expand__Pass, form: form__Form, dir_: str, inside: tuple[str, ...], loading: tuple[str, ...]) -> expand__Pass:
    head = expand__head_of(form)
    if (head == 'defmacro'):
        return expand__add_def(p, form)
    elif (head == 'do'):
        return p._replace(queue=(prelude__rest(form__list_items(form)) + p.queue))
    elif (head == 'import'):
        return expand__add_import(p, form, dir_, inside)
    elif (head == 'import-macros'):
        return expand__add_macro_file(p, include__macro_import(form, dir_), loading)
    else:
        return expand__kept_form(p, expand__expand_form(form, p.macros), inside)

def expand__kept_form(p: expand__Pass, form: form__Form, inside: tuple[str, ...]) -> expand__Pass:
    stems = expand__marked_stems(form)
    p1 = cdy_rt.primitives.list_fold((lambda acc, stem: expand__with_use(acc, stem, inside)), p, stems)
    return p1._replace(kept=(p1.kept + ((form if (len(stems) == 0) else expand__unmarked(form)),)))

def expand__marked_stems(form: form__Form) -> tuple[str, ...]:
    _cdy_t362: object = form
    if isinstance(_cdy_t362, form__Sym):
        name = _cdy_t362.name
        if expand__is_marked(name):
            return (cdy_rt.primitives.at(cdy_rt.primitives.split(cdy_rt.primitives.substring(name, 2, len(name)), '.'), 0),)
        else:
            return ()
    elif isinstance(_cdy_t362, form__Lst):
        items = _cdy_t362.items
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(expand__marked_stems, items))
    else:
        return ()

def expand__unmarked(form: form__Form) -> form__Form:
    _cdy_t363: object = form
    if isinstance(_cdy_t363, form__Sym):
        name = _cdy_t363.name
        pos = _cdy_t363.pos
        if expand__is_marked(name):
            return form__Sym(cdy_rt.primitives.substring(name, 2, len(name)), pos)
        else:
            return form
    elif isinstance(_cdy_t363, form__Lst):
        items = _cdy_t363.items
        _cdy_pos_81 = _cdy_t363.pos
        return form__Lst(cdy_rt.primitives.list_map(expand__unmarked, items), _cdy_pos_81)
    else:
        return form

def expand__is_marked(name: str) -> bool:
    return (cdy_rt.primitives.starts_with(name, '__') and cdy_rt.primitives.str_contains('.', name))

def expand__with_use(p: expand__Pass, stem: str, inside: tuple[str, ...]) -> expand__Pass:
    uses = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.uses), p.imported.files))
    def _cdy_t365(u: tuple[str, str]) -> bool:
        _cdy_t364 = u
        s = _cdy_t364[0]
        _path = _cdy_t364[1]
        return (s == stem)
    found = cdy_rt.primitives.list_filter(_cdy_t365, uses)
    if (len(found) == 0):
        return cdy_rt.primitives.fail(('internal error: expand: no module ' + stem + " for a template's name"))
    else:
        _cdy_t366 = cdy_rt.primitives.at(found, 0)
        _s = _cdy_t366[0]
        _cdy_path_93 = _cdy_t366[1]
        key = cdy_rt.primitives.path_resolve(_cdy_path_93)
        if cdy_rt.primitives.list_any((lambda imp: (imp.key == key)), p.imports):
            return p
        else:
            return expand__with_import(p, _cdy_path_93, include__Imp(key, form__NOWHERE, prelude__Some(())), inside)

def expand__head_of(form: form__Form) -> str:
    items = form__list_items(form)
    if (len(items) == 0):
        return ''
    else:
        return form__sym_name(cdy_rt.primitives.at(items, 0))

def expand__expand_top(form: form__Form, macros: _cdy_Mapping[str, form__Macro]) -> form__Form:
    while True:
        head = expand__head_of(form)
        if cdy_rt.primitives.map_has(macros, head):
            form = expand__expand_call(cdy_rt.primitives.map_get(macros, head, 'String'), prelude__rest(form__list_items(form)), form__form_pos(form))
            continue
        else:
            return form

def expand__add_def(p: expand__Pass, form: form__Form) -> expand__Pass:
    d = expand__expand_form(form, expand__macro_map(p.imported.macros, {}))
    return p._replace(defs=(p.defs + (d,)))._replace(fresh=True)

def expand__load_own(p: expand__Pass) -> expand__Pass:
    if p.fresh:
        own = expand__load_own_defs(p.defs, p.imported.files, p.r.ex)
        return p._replace(own=own)._replace(fresh=False)._replace(macros=expand__macro_map(own, expand__macro_map(p.imported.macros, {})))
    else:
        return p

def expand__add_import(p: expand__Pass, form: form__Form, dir_: str, inside: tuple[str, ...]) -> expand__Pass:
    _cdy_t367 = include__import_parts(include__import_shape(None), form)
    name = _cdy_t367[0]
    only = _cdy_t367[1]
    pos = form__form_pos(form)
    _cdy_path_113 = include__import_path('import', dir_, name, pos)
    return expand__with_import(p, _cdy_path_113, include__Imp(cdy_rt.primitives.path_resolve(_cdy_path_113), pos, only), inside)

def expand__with_import(p: expand__Pass, _cdy_path_115: str, imp: include__Imp, inside: tuple[str, ...]) -> expand__Pass:
    key = imp.key
    r = p.r
    r1 = (cdy_rt.primitives.fail((form__pos_text(imp.pos) + 'import: cycle ' + include__cycle_text(inside, key))) if cdy_rt.primitives.list_contains(key, inside) else (r if cdy_rt.primitives.map_has(r.seen, key) else expand__expand_module(_cdy_path_115, key, read__read_source(_cdy_path_115, cdy_rt.primitives.slurp(_cdy_path_115)), cdy_rt.primitives.path_dir(_cdy_path_115), inside, r)))
    return p._replace(imports=(p.imports + (imp,)))._replace(r=r1)

def expand__add_macro_file(p: expand__Pass, form: form__Form, loading: tuple[str, ...]) -> expand__Pass:
    r = p.r
    _cdy_t368 = expand__import_file(form, r.ex, loading, p.imported)
    _cdy_imported_125 = _cdy_t368[0]
    ex1 = _cdy_t368[1]
    return p._replace(imported=_cdy_imported_125)._replace(r=r._replace(ex=ex1))._replace(macros=expand__macro_map(p.own, expand__macro_map(_cdy_imported_125.macros, {})))

def expand__no_stray_calls(forms: tuple[form__Form, ...], macros: _cdy_Mapping[str, form__Macro]) -> bool:
    stray = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_calls(f, macros)), forms))
    if (len(stray) == 0):
        return True
    else:
        call = cdy_rt.primitives.at(stray, 0)
        name = expand__head_of(call)
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(call)) + name + ': a macro is used only below the defmacro or import-macros that makes it one'))

def expand__stray_calls(form: form__Form, macros: _cdy_Mapping[str, form__Macro]) -> tuple[form__Form, ...]:
    _cdy_t369: object = form
    if isinstance(_cdy_t369, form__Lst):
        items = _cdy_t369.items
        head = expand__head_of(form)
        if cdy_rt.primitives.map_has(macros, head):
            return (form,)
        elif cdy_rt.primitives.map_has(include__SHAPES, head):
            return expand__stray_by(cdy_rt.primitives.map_get(include__SHAPES, head, 'String'), prelude__rest(items), macros)
        else:
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_calls(f, macros)), items))
    else:
        return ()

def expand__stray_by(shape: tuple[syntax__Syntax, ...], args: tuple[form__Form, ...], macros: _cdy_Mapping[str, form__Macro]) -> tuple[form__Form, ...]:
    if (len(args) == 0):
        return ()
    elif (len(shape) == 0):
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda a: expand__stray_calls(a, macros)), args))
    else:
        _cdy_t370: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t370, syntax__SynOpt):
            item = _cdy_t370.item
            return expand__stray_by(((item,) + prelude__rest(shape)), args, macros)
        elif isinstance(_cdy_t370, syntax__SynRest):
            _cdy_item_143 = _cdy_t370.item
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda a: expand__stray_as(_cdy_item_143, a, macros)), args))
        else:
            return (expand__stray_as(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0), macros) + expand__stray_by(prelude__rest(shape), prelude__rest(args), macros))

def expand__stray_as(c: syntax__Syntax, form: form__Form, macros: _cdy_Mapping[str, form__Macro]) -> tuple[form__Form, ...]:
    _cdy_t371: object = c
    if isinstance(_cdy_t371, syntax__SynExpr):
        return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t371, syntax__SynList):
        item = _cdy_t371.item
        _cdy_t372: object = form
        if isinstance(_cdy_t372, form__Lst):
            items = _cdy_t372.items
            return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: expand__stray_as(item, f, macros)), items))
        else:
            return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t371, syntax__SynTup):
        cats = _cdy_t371.items
        _cdy_t373: object = form
        if isinstance(_cdy_t373, form__Lst):
            _cdy_items_152 = _cdy_t373.items
            return expand__stray_by(cats, _cdy_items_152, macros)
        else:
            return expand__stray_calls(form, macros)
    elif isinstance(_cdy_t371, syntax__SynOpt):
        _cdy_item_153 = _cdy_t371.item
        return expand__stray_as(_cdy_item_153, form, macros)
    elif isinstance(_cdy_t371, syntax__SynRest):
        _cdy_item_154 = _cdy_t371.item
        return expand__stray_as(_cdy_item_154, form, macros)
    else:
        return ()

def expand__macro_map(macros: tuple[form__Macro, ...], start: _cdy_Mapping[str, form__Macro]) -> _cdy_Mapping[str, form__Macro]:
    def _cdy_t374(acc: _cdy_Mapping[str, form__Macro], macro: form__Macro) -> _cdy_Mapping[str, form__Macro]:
        name = macro.name
        if cdy_rt.primitives.map_has(acc, name):
            return cdy_rt.primitives.fail((form__pos_text(macro.pos) + 'defmacro: ' + name + ' is already a macro'))
        else:
            return cdy_rt.primitives.map_set(acc, name, macro)
    return cdy_rt.primitives.list_fold(_cdy_t374, start, macros)

def expand__import_file(form: form__Form, ex: expand__Expander, loading: tuple[str, ...], acc: expand__Imports) -> tuple[expand__Imports, expand__Expander]:
    _cdy_path_164 = expand__macro_path(form)
    key = cdy_rt.primitives.path_resolve(_cdy_path_164)
    if cdy_rt.primitives.map_has(acc.seen, key):
        return (acc, ex)
    elif cdy_rt.primitives.list_contains(key, loading):
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'import-macros: ' + _cdy_path_164 + ' imports itself'))
    else:
        _cdy_t375 = ((cdy_rt.primitives.map_get(ex.loaded, key, 'String'), ex) if cdy_rt.primitives.map_has(ex.loaded, key) else expand__load_new(_cdy_path_164, key, ex, loading))
        file = _cdy_t375[0]
        ex1 = _cdy_t375[1]
        return (expand__Imports((acc.macros + file.macros), expand__add_files((file,), acc.files), cdy_rt.primitives.map_set(acc.seen, key, True)), ex1)

def expand__load_new(_cdy_path_168: str, key: str, ex: expand__Expander, loading: tuple[str, ...]) -> tuple[expand__MacroFile, expand__Expander]:
    _cdy_t376 = ex.load_file(_cdy_path_168, ex, (loading + (key,)))
    file = _cdy_t376[0]
    ex1 = _cdy_t376[1]
    return (file, ex1._replace(loaded=cdy_rt.primitives.map_set(ex1.loaded, key, file)))

def expand__macro_path(form: form__Form) -> str:
    _cdy_t377: object = cdy_rt.primitives.at(form__list_items(form), 1)
    if isinstance(_cdy_t377, form__Txt):
        _cdy_path_175 = _cdy_t377.val
        return _cdy_path_175
    else:
        return cdy_rt.primitives.fail((form__pos_text(form__form_pos(form)) + 'import-macros: expected (import-macros name)'))

def expand__add_files(files: tuple[expand__MacroFile, ...], start: tuple[expand__MacroFile, ...]) -> tuple[expand__MacroFile, ...]:
    def _cdy_t378(acc: tuple[expand__MacroFile, ...], f: expand__MacroFile) -> tuple[expand__MacroFile, ...]:
        if cdy_rt.primitives.list_any((lambda g: (g.key == f.key)), acc):
            return acc
        else:
            return (acc + (f,))
    return cdy_rt.primitives.list_fold(_cdy_t378, start, files)

def expand__load_own_defs(defs: tuple[form__Form, ...], files: tuple[expand__MacroFile, ...], ex: expand__Expander) -> tuple[form__Macro, ...]:
    builtins = ex.builtins
    checked = expand__unique_names(defs, builtins, {})
    run = ex.load_own(expand__macro_program(defs, builtins), files)
    return expand__macro_list(defs, run)

def expand__library_builtins(_: None) -> _cdy_Mapping[str, core__Builtin]:
    decls = include__library_path('special.cdy')
    _cdy_t380 = read__read_source(decls, cdy_rt.primitives.slurp(decls))
    def _cdy_t379(file: str) -> tuple[str, tuple[form__Form, ...]]:
        _cdy_path_190 = include__library_path(file)
        return (file, read__read_source(_cdy_path_190, cdy_rt.primitives.slurp(_cdy_path_190)))
    return core__read_builtins(_cdy_t380, cdy_rt.primitives.list_map(_cdy_t379, (('system.cdy',) + cdy_rt.primitives.list_map((lambda name: (name + '.cdy')), include__declaration_modules(None)))), cdy_rt.spelling.SPELLINGS)

def expand__macro_program(defs: tuple[form__Form, ...], builtins: _cdy_Mapping[str, core__Builtin]) -> tuple[form__Form, ...]:
    def _cdy_t381(d: form__Form) -> tuple[form__Form, ...]:
        items = expand__defmacro_items(d, builtins)
        pos = form__form_pos(d)
        fname = form__Sym(expand__macro_fn(form__sym_name(cdy_rt.primitives.at(items, 1))), pos)
        args = form__Sym('args__', pos)
        type_ = form__Lst((form__Sym('Fn', pos), form__Lst((form__Lst((form__Sym('List', pos), form__Sym('Form', pos)), pos),), pos), form__Sym('Form', pos)), pos)
        body = form__Lst((form__Sym('let', pos), form__Lst(expand__param_binds(cdy_rt.primitives.at(items, 2), args, pos), pos), cdy_rt.primitives.at(items, 3)), pos)
        return (form__Lst((form__Sym('sig', pos), fname, type_), pos), form__Lst((form__Sym('defn', pos), fname, form__Lst((args,), pos), body), pos))
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t381, defs))

def expand__defmacro_items(form: form__Form, builtins: _cdy_Mapping[str, core__Builtin]) -> tuple[form__Form, ...]:
    items = form__list_items(form)
    where = form__pos_text(form__form_pos(form))
    if ((len(items) != 4) or (form__sym_name(cdy_rt.primitives.at(items, 1)) == '')):
        return cdy_rt.primitives.fail((where + 'defmacro: expected (defmacro name (params) body) or (defmacro name args body)'))
    elif core__is_special(form__sym_name(cdy_rt.primitives.at(items, 1)), builtins):
        return cdy_rt.primitives.fail((where + 'defmacro: ' + form__sym_name(cdy_rt.primitives.at(items, 1)) + ' is a special form'))
    elif (not expand__params_ok(cdy_rt.primitives.at(items, 2))):
        return cdy_rt.primitives.fail((where + 'defmacro: a parameter must be a name'))
    else:
        return items

def expand__params_ok(params: form__Form) -> bool:
    _cdy_t382: object = params
    if isinstance(_cdy_t382, form__Sym):
        return True
    elif isinstance(_cdy_t382, form__Lst):
        items = _cdy_t382.items
        return expand__all_names(items)
    else:
        return False

def expand__all_names(forms: tuple[form__Form, ...]) -> bool:
    return cdy_rt.primitives.list_all((lambda f: (form__sym_name(f) != '')), forms)

def expand__param_binds(params: form__Form, args: form__Form, pos: form__Pos) -> tuple[form__Form, ...]:
    if (form__sym_name(params) == ''):
        return expand__arg_binds(form__list_items(params), args, pos)
    else:
        return (form__Lst((params, args), pos),)

def expand__arg_binds(params: tuple[form__Form, ...], args: form__Form, pos: form__Pos) -> tuple[form__Form, ...]:
    def _cdy_t384(ip: tuple[int, form__Form]) -> form__Form:
        _cdy_t383 = ip
        i = _cdy_t383[0]
        p = _cdy_t383[1]
        return form__Lst((p, form__Lst((form__Sym('at', pos), args, form__IntLit(i, pos)), pos)), pos)
    return cdy_rt.primitives.list_map(_cdy_t384, cdy_rt.primitives.list_zip(cdy_rt.primitives.list_range(0, len(params)), params))

def expand__macro_fn(name: str) -> str:
    return ('macro__' + name)

def expand__unique_names(defs: tuple[form__Form, ...], builtins: _cdy_Mapping[str, core__Builtin], start: _cdy_Mapping[str, bool]) -> bool:
    def _cdy_t385(seen: _cdy_Mapping[str, bool], d: form__Form) -> _cdy_Mapping[str, bool]:
        name = form__sym_name(cdy_rt.primitives.at(expand__defmacro_items(d, builtins), 1))
        if cdy_rt.primitives.map_has(seen, name):
            return cdy_rt.primitives.fail((form__pos_text(form__form_pos(d)) + 'defmacro: ' + name + ' is defined twice'))
        else:
            return cdy_rt.primitives.map_set(seen, name, True)
    _seen = cdy_rt.primitives.list_fold(_cdy_t385, start, defs)
    return True

def expand__macro_list(defs: tuple[form__Form, ...], run_of: _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]) -> tuple[form__Macro, ...]:
    def _cdy_t386(d: form__Form) -> form__Macro:
        items = form__list_items(d)
        name = form__sym_name(cdy_rt.primitives.at(items, 1))
        params = cdy_rt.primitives.at(items, 2)
        arity = (len(form__list_items(params)) if (form__sym_name(params) == '') else -1)
        run = run_of(expand__macro_fn(name))
        return form__Macro(name, arity, run, form__form_pos(d))
    return cdy_rt.primitives.list_map(_cdy_t386, defs)

def expand__expand_all(forms: tuple[form__Form, ...], macros: _cdy_Mapping[str, form__Macro]) -> tuple[form__Form, ...]:
    return cdy_rt.primitives.list_map((lambda f: expand__expand_form(f, macros)), forms)

def expand__expand_form(form: form__Form, macros: _cdy_Mapping[str, form__Macro]) -> form__Form:
    while True:
        _cdy_t387: object = form
        if isinstance(_cdy_t387, form__Lst):
            items = _cdy_t387.items
            pos = _cdy_t387.pos
            head = ('' if (len(items) == 0) else form__sym_name(cdy_rt.primitives.at(items, 0)))
            if cdy_rt.primitives.map_has(macros, head):
                form = expand__expand_call(cdy_rt.primitives.map_get(macros, head, 'String'), prelude__rest(items), pos)
                continue
            elif cdy_rt.primitives.map_has(include__SHAPES, head):
                shape = cdy_rt.primitives.map_get(include__SHAPES, head, 'String')
                if syntax__fits_shape(shape, prelude__rest(items)):
                    return form__Lst((cdy_rt.primitives.list_take(1, items) + expand__expand_by(shape, prelude__rest(items), macros)), pos)
                else:
                    return cdy_rt.primitives.fail((form__pos_text(pos) + head + ': expected ' + syntax__shape_text(head, shape)))
            else:
                return form__Lst(expand__expand_all(items, macros), pos)
        else:
            return form

def expand__expand_by(shape: tuple[syntax__Syntax, ...], args: tuple[form__Form, ...], macros: _cdy_Mapping[str, form__Macro]) -> tuple[form__Form, ...]:
    if (len(args) == 0):
        return args
    elif (len(shape) == 0):
        return expand__expand_all(args, macros)
    else:
        _cdy_t388: object = cdy_rt.primitives.at(shape, 0)
        if isinstance(_cdy_t388, syntax__SynOpt):
            item = _cdy_t388.item
            return expand__expand_by(((item,) + prelude__rest(shape)), args, macros)
        elif isinstance(_cdy_t388, syntax__SynRest):
            _cdy_item_247 = _cdy_t388.item
            return cdy_rt.primitives.list_map((lambda a: expand__expand_as(_cdy_item_247, a, macros)), args)
        else:
            return ((expand__expand_as(cdy_rt.primitives.at(shape, 0), cdy_rt.primitives.at(args, 0), macros),) + expand__expand_by(prelude__rest(shape), prelude__rest(args), macros))

def expand__expand_as(c: syntax__Syntax, form: form__Form, macros: _cdy_Mapping[str, form__Macro]) -> form__Form:
    _cdy_t389: object = c
    if isinstance(_cdy_t389, syntax__SynExpr):
        return expand__expand_form(form, macros)
    elif isinstance(_cdy_t389, syntax__SynList):
        item = _cdy_t389.item
        _cdy_t390: object = form
        if isinstance(_cdy_t390, form__Lst):
            items = _cdy_t390.items
            p = _cdy_t390.pos
            return form__Lst(cdy_rt.primitives.list_map((lambda f: expand__expand_as(item, f, macros)), items), p)
        else:
            return expand__expand_form(form, macros)
    elif isinstance(_cdy_t389, syntax__SynTup):
        cats = _cdy_t389.items
        _cdy_t391: object = form
        if isinstance(_cdy_t391, form__Lst):
            _cdy_items_257 = _cdy_t391.items
            _cdy_p_258 = _cdy_t391.pos
            return form__Lst(expand__expand_by(cats, _cdy_items_257, macros), _cdy_p_258)
        else:
            return expand__expand_form(form, macros)
    elif isinstance(_cdy_t389, syntax__SynOpt):
        _cdy_item_259 = _cdy_t389.item
        return expand__expand_as(_cdy_item_259, form, macros)
    elif isinstance(_cdy_t389, syntax__SynRest):
        _cdy_item_260 = _cdy_t389.item
        return expand__expand_as(_cdy_item_260, form, macros)
    else:
        return form

def expand__expand_call(macro: form__Macro, args: tuple[form__Form, ...], pos: form__Pos) -> form__Form:
    arity = macro.arity
    where = (form__pos_text(pos) + macro.name + ': ')
    if ((arity >= 0) and (arity != len(args))):
        return cdy_rt.primitives.fail((where + 'expected ' + str(arity) + ' argument(s), got ' + str(len(args))))
    else:
        return expand__stamp(cdy_rt.primitives.call_macro(macro.run, args, where), pos)

def expand__stamp(form: form__Form, pos: form__Pos) -> form__Form:
    _cdy_t392: object = form
    if isinstance(_cdy_t392, form__Lst):
        items = _cdy_t392.items
        p = _cdy_t392.pos
        return form__Lst(expand__stamp_all(items, pos), (pos if (p.line == 0) else p))
    else:
        if (form__form_pos(form).line == 0):
            return expand__form_at(form, pos)
        else:
            return form

def expand__form_at(form: form__Form, pos: form__Pos) -> form__Form:
    _cdy_t393: object = form
    if isinstance(_cdy_t393, form__Sym):
        v = _cdy_t393.name
        return form__Sym(v, pos)
    elif isinstance(_cdy_t393, form__Txt):
        _cdy_v_273 = _cdy_t393.val
        return form__Txt(_cdy_v_273, pos)
    elif isinstance(_cdy_t393, form__IntLit):
        _cdy_v_274 = _cdy_t393.val
        return form__IntLit(_cdy_v_274, pos)
    elif isinstance(_cdy_t393, form__LongLit):
        _cdy_v_275 = _cdy_t393.val
        return form__LongLit(_cdy_v_275, pos)
    elif isinstance(_cdy_t393, form__ByteLit):
        _cdy_v_276 = _cdy_t393.val
        return form__ByteLit(_cdy_v_276, pos)
    elif isinstance(_cdy_t393, form__FloatLit):
        _cdy_v_277 = _cdy_t393.val
        return form__FloatLit(_cdy_v_277, pos)
    elif isinstance(_cdy_t393, form__DoubleLit):
        _cdy_v_278 = _cdy_t393.val
        return form__DoubleLit(_cdy_v_278, pos)
    elif isinstance(_cdy_t393, form__CharLit):
        _cdy_v_279 = _cdy_t393.val
        return form__CharLit(_cdy_v_279, pos)
    elif isinstance(_cdy_t393, form__BoolLit):
        _cdy_v_280 = _cdy_t393.val
        return form__BoolLit(_cdy_v_280, pos)
    else:
        return form

def expand__stamp_all(forms: tuple[form__Form, ...], pos: form__Pos) -> tuple[form__Form, ...]:
    return cdy_rt.primitives.list_map((lambda f: expand__stamp(f, pos)), forms)

class check__Ctx(_cdy_NamedTuple):
    globals_: _cdy_Mapping[str, core__CType]
    shapes: _cdy_Mapping[str, check__Shape]
    sums: _cdy_Mapping[str, check__Shape]
    builtins: _cdy_Mapping[str, core__Builtin]
    here: form__Pos
    env: _cdy_Mapping[str, core__CType]
    narrowed: _cdy_Mapping[str, str]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Ctx, 'Ctx', (), (('Map', 'String', 'core.CType'), ('Map', 'String', 'check.Shape'), ('Map', 'String', 'check.Shape'), ('Map', 'String', 'core.Builtin'), 'form.Pos', ('Map', 'String', 'core.CType'), ('Map', 'String', 'String')))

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
    subst: _cdy_Mapping[str, core__CType]
    n: int
    errors: tuple[str, ...]
    types: _cdy_Mapping[str, core__CType]
    pending: tuple[check__Pending, ...]
    compared: tuple[check__Compared, ...]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__St, 'St', (), (('Map', 'String', 'core.CType'), 'Int', ('List', 'String'), ('Map', 'String', 'core.CType'), ('List', 'check.Pending'), ('List', 'check.Compared')))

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

def check__type_check(tops: tuple[core__Top, ...], builtins: _cdy_Mapping[str, core__Builtin]) -> tuple[core__Top, ...]:
    _cdy_t394 = check__check_program(tops, builtins)
    typed_tops = _cdy_t394[0]
    errors = _cdy_t394[1]
    order_errors = (check__check_order(tops, check__order_of(tops), {}) if (len(errors) == 0) else ())
    if (len(errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.at(errors, 0))
    elif (len(order_errors) > 0):
        return cdy_rt.primitives.fail(cdy_rt.primitives.at(order_errors, 0))
    else:
        return typed_tops

def check__check_program(tops: tuple[core__Top, ...], builtins: _cdy_Mapping[str, core__Builtin]) -> tuple[tuple[core__Top, ...], tuple[str, ...]]:
    ctx = check__Ctx(check__top_types(tops), check__top_shapes(tops), check__top_sums(tops), builtins, form__NOWHERE, {}, {})
    return check__check_tops(tops, ctx, check__St({}, 0, (), {}, (), ()))

def check__defn_label(name: str) -> str:
    if ((len(name) > 7) and (cdy_rt.primitives.substring(name, 0, 7) == 'macro__')):
        return ('defmacro ' + cdy_rt.primitives.substring(name, 7, len(name)))
    else:
        return ('defn ' + name)

def check__check_tops(tops: tuple[core__Top, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__Top, ...], tuple[str, ...]]:
    def _cdy_t395(s: check__St, top: core__Top) -> tuple[check__St, core__Top]:
        named = check__retype_top(top, (lambda t, k: core__TVar(('?e' + str(k)))))
        fresh_st = s._replace(subst={}, types={}, compared=())
        s1 = check__check_compared(ctx, check__solve_pending(ctx, check__check_top(named, ctx, fresh_st)))
        return (s1, check__retype_top(named, (lambda t, k: check__node_type(t, s1))))
    _cdy_t396 = cdy_rt.primitives.list_map_acc(_cdy_t395, st, tops)
    st1 = _cdy_t396[0]
    done = _cdy_t396[1]
    return (done, st1.errors)

def check__check_top(top: core__Top, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t397: object = top
    if isinstance(_cdy_t397, core__TDef):
        name = _cdy_t397.name
        init = _cdy_t397.init
        t = _cdy_t397.t
        pos = _cdy_t397.pos
        return check__check_expr(init, t, ('def ' + name), ctx._replace(here=pos), st)
    elif isinstance(_cdy_t397, core__TDefn):
        _cdy_name_34 = _cdy_t397.name
        params = _cdy_t397.params
        body = _cdy_t397.body
        _cdy_t_37 = _cdy_t397.t
        _cdy_pos_38 = _cdy_t397.pos
        c = ctx._replace(here=_cdy_pos_38)
        _cdy_t398: object = _cdy_t_37
        if isinstance(_cdy_t398, core__TFn):
            ptypes = _cdy_t398.params
            ret = _cdy_t398.ret
            inside = check__body_types(ptypes)
            return check__check_expr(body, ret, check__defn_label(_cdy_name_34), c._replace(env=check__bind_all(params, inside, c.env, 0)), check__typed_all(params, inside, st))
        else:
            return st
    elif isinstance(_cdy_t397, core__TExpr):
        e = _cdy_t397.expr
        return check__infer(e, ctx, st).st
    else:
        return st

def check__body_types(ptypes: tuple[core__CType, ...]) -> tuple[core__CType, ...]:
    def _cdy_t399(p: core__CType) -> core__CType:
        if core__is_rest(p):
            return core__TCon(core__SYSTEM, 'List', core__rest_item(p))
        else:
            return p
    return cdy_rt.primitives.list_map(_cdy_t399, ptypes)

def check__bind_all(params: tuple[core__Expr, ...], types: tuple[core__CType, ...], env: _cdy_Mapping[str, core__CType], i: int) -> _cdy_Mapping[str, core__CType]:
    while True:
        if ((i == len(params)) or (i == len(types))):
            return env
        else:
            env, i = (cdy_rt.primitives.map_set(env, check__local_key(cdy_rt.primitives.at(params, i)), cdy_rt.primitives.at(types, i)), cdy_rt.primitives.int_add(i, 1))
            continue

def check__local_key(e: core__Expr) -> str:
    _cdy_t400: object = e
    if isinstance(_cdy_t400, core__Local):
        name = _cdy_t400.name
        id_ = _cdy_t400.id_
        return (name + '#' + str(id_))
    else:
        return ''

def check__top_types(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, core__CType]:
    def _cdy_t402(acc: _cdy_Mapping[str, core__CType], top: core__Top) -> _cdy_Mapping[str, core__CType]:
        _cdy_t401: object = top
        if isinstance(_cdy_t401, core__TDef):
            m = _cdy_t401.module
            name = _cdy_t401.name
            t = _cdy_t401.t
            return cdy_rt.primitives.map_set(acc, core__global_key(m, name), t)
        elif isinstance(_cdy_t401, core__TDefn):
            _cdy_m_59 = _cdy_t401.module
            _cdy_name_60 = _cdy_t401.name
            _cdy_t_61 = _cdy_t401.t
            return cdy_rt.primitives.map_set(acc, core__global_key(_cdy_m_59, _cdy_name_60), _cdy_t_61)
        elif isinstance(_cdy_t401, core__TDeft):
            _cdy_m_62 = _cdy_t401.module
            _cdy_name_63 = _cdy_t401.name
            tvars = _cdy_t401.tvars
            fields = _cdy_t401.fields
            return cdy_rt.primitives.map_set(acc, core__global_key(_cdy_m_62, _cdy_name_63), core__TFn(check__fields_types(fields), core__TCon(_cdy_m_62, _cdy_name_63, check__tvar_types(tvars))))
        elif isinstance(_cdy_t401, core__TDeftSum):
            _cdy_m_66 = _cdy_t401.module
            _cdy_name_67 = _cdy_t401.name
            _cdy_tvars_68 = _cdy_t401.tvars
            variants = _cdy_t401.variants
            return check__variant_types(variants, _cdy_m_66, core__TCon(_cdy_m_66, _cdy_name_67, check__tvar_types(_cdy_tvars_68)), acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t402, {}, tops)

def check__variant_types(variants: tuple[core__Variant, ...], module: str, sum_: core__CType, start: _cdy_Mapping[str, core__CType]) -> _cdy_Mapping[str, core__CType]:
    return cdy_rt.primitives.list_fold((lambda acc, v: cdy_rt.primitives.map_set(acc, core__global_key(module, v.name), core__TFn(check__fields_types(v.fields), sum_))), start, variants)

def check__fields_types(fields: tuple[tuple[str, core__CType], ...]) -> tuple[core__CType, ...]:
    def _cdy_t404(f: tuple[str, core__CType]) -> core__CType:
        _cdy_t403 = f
        _name = _cdy_t403[0]
        t = _cdy_t403[1]
        return t
    return cdy_rt.primitives.list_map(_cdy_t404, fields)

def check__tvar_types(names: tuple[str, ...]) -> tuple[core__CType, ...]:
    return cdy_rt.primitives.list_map((lambda name: core__TVar(name)), names)

def check__top_shapes(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, check__Shape]:
    def _cdy_t406(acc: _cdy_Mapping[str, check__Shape], top: core__Top) -> _cdy_Mapping[str, check__Shape]:
        _cdy_t405: object = top
        if isinstance(_cdy_t405, core__TDeft):
            m = _cdy_t405.module
            name = _cdy_t405.name
            tvars = _cdy_t405.tvars
            fields = _cdy_t405.fields
            return cdy_rt.primitives.map_set(acc, core__global_key(m, name), check__Shape(tvars, fields, ''))
        elif isinstance(_cdy_t405, core__TDeftSum):
            _cdy_m_89 = _cdy_t405.module
            _cdy_name_90 = _cdy_t405.name
            _cdy_tvars_91 = _cdy_t405.tvars
            variants = _cdy_t405.variants
            return check__variant_shapes(variants, _cdy_tvars_91, _cdy_m_89, _cdy_name_90, acc)
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t406, {}, tops)

def check__variant_shapes(variants: tuple[core__Variant, ...], tvars: tuple[str, ...], module: str, sum_: str, start: _cdy_Mapping[str, check__Shape]) -> _cdy_Mapping[str, check__Shape]:
    return cdy_rt.primitives.list_fold((lambda acc, v: cdy_rt.primitives.map_set(acc, core__global_key(module, v.name), check__Shape(tvars, v.fields, core__global_key(module, sum_)))), start, variants)

def check__top_sums(tops: tuple[core__Top, ...]) -> _cdy_Mapping[str, check__Shape]:
    def _cdy_t408(acc: _cdy_Mapping[str, check__Shape], top: core__Top) -> _cdy_Mapping[str, check__Shape]:
        _cdy_t407: object = top
        if isinstance(_cdy_t407, core__TDeftSum):
            m = _cdy_t407.module
            name = _cdy_t407.name
            tvars = _cdy_t407.tvars
            variants = _cdy_t407.variants
            return cdy_rt.primitives.map_set(acc, core__global_key(m, name), check__Shape(tvars, cdy_rt.primitives.list_map((lambda v: (core__global_key(m, v.name), core__ANY)), variants), ''))
        else:
            return acc
    return cdy_rt.primitives.list_fold(_cdy_t408, {}, tops)

def check__check_expr(e: core__Expr, want: core__CType, what: str, outer: check__Ctx, st: check__St) -> check__St:
    while True:
        ctx = check__at_node(e, outer)
        _cdy_t409: object = e
        if isinstance(_cdy_t409, core__If):
            test = _cdy_t409.test
            then = _cdy_t409.then
            other = _cdy_t409.other
            if check__is_var(check__prune(want, st.subst)):
                return check__infer_expect(e, want, what, ctx, st)
            else:
                rt = check__infer(test, ctx, st)
                st1 = check__expect_is(check__tcon('Bool'), rt.t, 'if: the test', ctx, rt.st)
                return check__typed(e, want, check__check_expr(other, want, what, ctx, check__check_expr(then, want, what, ctx, st1)))
        elif isinstance(_cdy_t409, core__Do):
            body = _cdy_t409.body
            return check__typed(e, want, (check__expect(want, check__tcon('Unit'), what, ctx, st) if (len(body) == 0) else check__check_expr(cdy_rt.primitives.at(body, cdy_rt.primitives.int_sub(len(body), 1)), want, what, ctx, check__infer_do(cdy_rt.primitives.slice_(body, 0, cdy_rt.primitives.int_sub(len(body), 1)), ctx, check__Res(core__ANY, st)).st)))
        elif isinstance(_cdy_t409, core__Call):
            callee = _cdy_t409.callee
            args = _cdy_t409.args
            _cdy_t410: object = callee
            if isinstance(_cdy_t410, core__Lambda):
                params = _cdy_t410.params
                _cdy_body_123 = _cdy_t410.body
                if (len(params) == len(args)):
                    _cdy_t411 = check__infer_all(args, ctx, st)
                    ts = _cdy_t411[0]
                    st0 = _cdy_t411[1]
                    _cdy_st1_126 = check__typed_all(params, ts, check__typed(callee, core__TFn(ts, want), check__typed(e, want, st0)))
                    e, outer, st = (_cdy_body_123, ctx._replace(env=check__bind_all(params, ts, ctx.env, 0)), _cdy_st1_126)
                    continue
                else:
                    return check__infer_expect(e, want, what, ctx, st)
            else:
                return check__infer_expect(e, want, what, ctx, st)
        elif isinstance(_cdy_t409, core__Lambda):
            return check__check_lambda(e, want, what, ctx, st)
        elif isinstance(_cdy_t409, core__MatchE):
            subject = _cdy_t409.subject
            clauses = _cdy_t409.clauses
            default = _cdy_t409.default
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
    _cdy_t412: object = e
    if isinstance(_cdy_t412, core__Lit):
        form = _cdy_t412.form
        return form__form_pos(form)
    elif isinstance(_cdy_t412, core__Local):
        pos = _cdy_t412.pos
        return pos
    elif isinstance(_cdy_t412, core__Global):
        _cdy_pos_136 = _cdy_t412.pos
        return _cdy_pos_136
    elif isinstance(_cdy_t412, core__Prim):
        _cdy_pos_137 = _cdy_t412.pos
        return _cdy_pos_137
    elif isinstance(_cdy_t412, core__Do):
        _cdy_pos_138 = _cdy_t412.pos
        return _cdy_pos_138
    elif isinstance(_cdy_t412, core__Call):
        _cdy_pos_139 = _cdy_t412.pos
        return _cdy_pos_139
    elif isinstance(_cdy_t412, core__If):
        _cdy_pos_140 = _cdy_t412.pos
        return _cdy_pos_140
    elif isinstance(_cdy_t412, core__Lambda):
        _cdy_pos_141 = _cdy_t412.pos
        return _cdy_pos_141
    elif isinstance(_cdy_t412, core__Tuple):
        _cdy_pos_142 = _cdy_t412.pos
        return _cdy_pos_142
    elif isinstance(_cdy_t412, core__ListOf):
        _cdy_pos_143 = _cdy_t412.pos
        return _cdy_pos_143
    elif isinstance(_cdy_t412, core__Fmt):
        _cdy_pos_144 = _cdy_t412.pos
        return _cdy_pos_144
    elif isinstance(_cdy_t412, core__Field):
        _cdy_pos_145 = _cdy_t412.pos
        return _cdy_pos_145
    elif isinstance(_cdy_t412, core__Assoc):
        _cdy_pos_146 = _cdy_t412.pos
        return _cdy_pos_146
    elif isinstance(_cdy_t412, core__MatchE):
        _cdy_pos_147 = _cdy_t412.pos
        return _cdy_pos_147
    else:
        return form__NOWHERE

def check__is_missing_else(e: core__Expr) -> bool:
    _cdy_t413: object = e
    if isinstance(_cdy_t413, core__Prim):
        name = _cdy_t413.name
        pos = _cdy_t413.pos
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
    _cdy_t414: object = e
    if isinstance(_cdy_t414, core__Lit):
        form = _cdy_t414.form
        return check__Res(check__literal_type(form), st)
    elif isinstance(_cdy_t414, core__Local):
        name = _cdy_t414.name
        key = check__local_key(e)
        return check__Res((cdy_rt.primitives.map_get(ctx.env, key, 'String') if cdy_rt.primitives.map_has(ctx.env, key) else core__ANY), st)
    elif isinstance(_cdy_t414, core__Global):
        return check__as_value(check__name_type(e, ctx, st))
    elif isinstance(_cdy_t414, core__Prim):
        return check__as_value(check__name_type(e, ctx, st))
    elif isinstance(_cdy_t414, core__Call):
        callee = _cdy_t414.callee
        args = _cdy_t414.args
        return check__infer_call(callee, args, ctx, st)
    elif isinstance(_cdy_t414, core__If):
        test = _cdy_t414.test
        then = _cdy_t414.then
        other = _cdy_t414.other
        rt = check__infer(test, ctx, st)
        st1 = check__expect_is(check__tcon('Bool'), rt.t, 'if: the test', ctx, rt.st)
        ra = check__infer(then, ctx, st1)
        rb = check__infer(other, ctx, ra.st)
        if check__is_missing_else(other):
            return check__Res(check__tcon('Unit'), check__expect_is(check__tcon('Unit'), ra.t, 'if: with no else, the then', ctx, rb.st))
        else:
            return check__join_types(ra.t, rb.t, 'if: the branches', ctx, rb.st)
    elif isinstance(_cdy_t414, core__Do):
        body = _cdy_t414.body
        return check__infer_do(body, ctx, check__Res(check__tcon('Unit'), st))
    elif isinstance(_cdy_t414, core__Lambda):
        params = _cdy_t414.params
        _cdy_body_179 = _cdy_t414.body
        return check__infer_lambda(params, _cdy_body_179, ctx, st)
    elif isinstance(_cdy_t414, core__Tuple):
        items = _cdy_t414.items
        _cdy_t415 = check__infer_all(items, ctx, st)
        ts = _cdy_t415[0]
        _cdy_st1_182 = _cdy_t415[1]
        return check__Res(core__TCon(core__SYSTEM, 'Tup', ts), _cdy_st1_182)
    elif isinstance(_cdy_t414, core__ListOf):
        _cdy_items_183 = _cdy_t414.items
        return check__infer_list_of(_cdy_items_183, ctx, st)
    elif isinstance(_cdy_t414, core__Fmt):
        parts = _cdy_t414.parts
        return check__Res(check__tcon('String'), check__infer_holes(parts, ctx, st))
    elif isinstance(_cdy_t414, core__Field):
        obj = _cdy_t414.obj
        field = _cdy_t414.field
        return check__infer_field(obj, field, ctx, st)
    elif isinstance(_cdy_t414, core__Assoc):
        _cdy_obj_187 = _cdy_t414.obj
        fields = _cdy_t414.fields
        return check__infer_assoc(_cdy_obj_187, fields, ctx, st)
    elif isinstance(_cdy_t414, core__MatchE):
        subject = _cdy_t414.subject
        clauses = _cdy_t414.clauses
        default = _cdy_t414.default
        return check__infer_match(subject, clauses, default, ctx, st)
    else:
        return check__Res(core__ANY, st)

def check__literal_type(form: form__Form) -> core__CType:
    _cdy_t416: object = form
    if isinstance(_cdy_t416, form__Txt):
        return check__tcon('String')
    elif isinstance(_cdy_t416, form__IntLit):
        return check__tcon('Int')
    elif isinstance(_cdy_t416, form__LongLit):
        return check__tcon('Long')
    elif isinstance(_cdy_t416, form__ByteLit):
        return check__tcon('Byte')
    elif isinstance(_cdy_t416, form__FloatLit):
        return check__tcon('Float')
    elif isinstance(_cdy_t416, form__DoubleLit):
        return check__tcon('Double')
    elif isinstance(_cdy_t416, form__CharLit):
        return check__tcon('Char')
    elif isinstance(_cdy_t416, form__BoolLit):
        return check__tcon('Bool')
    else:
        return core__ANY

def check__name_type(e: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t417: object = e
    if isinstance(_cdy_t417, core__Global):
        m = _cdy_t417.module
        name = _cdy_t417.name
        key = core__global_key(m, name)
        if cdy_rt.primitives.map_has(ctx.globals_, key):
            return check__noted(name, check__instantiate(cdy_rt.primitives.map_get(ctx.globals_, key, 'String'), st), ctx)
        else:
            return check__Res(core__ANY, st)
    elif isinstance(_cdy_t417, core__Prim):
        _cdy_name_199 = _cdy_t417.name
        return check__noted(_cdy_name_199, check__prim_type(_cdy_name_199, ctx, st), ctx)
    else:
        return check__Res(core__ANY, st)

def check__noted(name: str, r: check__Res, ctx: check__Ctx) -> check__Res:
    vars_ = check__equatable_vars(r.t)
    if (len(vars_) == 0):
        return r
    else:
        return check__Res(r.t, r.st._replace(compared=(r.st.compared + cdy_rt.primitives.list_map((lambda v: check__Compared(v, name, ctx.here)), vars_))))

def check__equatable_vars(t: core__CType) -> tuple[str, ...]:
    def _cdy_t418(acc: tuple[str, ...], v: str) -> tuple[str, ...]:
        if cdy_rt.primitives.list_contains(v, acc):
            return acc
        else:
            return (acc + (v,))
    return cdy_rt.primitives.list_fold(_cdy_t418, (), check__all_equatable(t))

def check__all_equatable(t: core__CType) -> tuple[str, ...]:
    _cdy_t419: object = t
    if isinstance(_cdy_t419, core__TVar):
        name = _cdy_t419.name
        if (check__is_flexible(name) and (core__constraint_of(name) == 'equatable')):
            return (name,)
        else:
            return ()
    elif isinstance(_cdy_t419, core__TCon):
        args = _cdy_t419.args
        return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(check__all_equatable, args))
    else:
        assert isinstance(_cdy_t419, core__TFn)
        params = _cdy_t419.params
        ret = _cdy_t419.ret
        return (cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(check__all_equatable, params)) + check__all_equatable(ret))

def check__as_value(r: check__Res) -> check__Res:
    _cdy_t420: object = r.t
    if isinstance(_cdy_t420, core__TFn):
        params = _cdy_t420.params
        ret = _cdy_t420.ret
        if core__is_variadic(r.t):
            return check__Res(core__TFn(cdy_rt.primitives.slice_(params, 0, cdy_rt.primitives.int_sub(len(params), 1)), ret), r.st)
        else:
            return r
    else:
        return r

def check__infer_callee(callee: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t421: object = callee
    if isinstance(_cdy_t421, core__Global):
        return check__callee_typed(callee, check__name_type(callee, ctx, st))
    elif isinstance(_cdy_t421, core__Prim):
        return check__callee_typed(callee, check__name_type(callee, ctx, st))
    else:
        return check__infer(callee, ctx, st)

def check__callee_typed(callee: core__Expr, r: check__Res) -> check__Res:
    return check__Res(r.t, check__typed(callee, check__as_value(r).t, r.st))

def check__prim_type(name: str, ctx: check__Ctx, st: check__St) -> check__Res:
    if cdy_rt.primitives.map_has(ctx.builtins, name):
        _cdy_t422: object = cdy_rt.primitives.map_get(ctx.builtins, name, 'String')
        if isinstance(_cdy_t422, core__Typed):
            type_ = _cdy_t422.type_
            return check__instantiate(type_, st)
        else:
            return check__Res(core__ANY, st)
    else:
        return check__Res(core__ANY, st)

def check__infer_all(es: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__CType, ...], check__St]:
    def _cdy_t423(s: check__St, e: core__Expr) -> tuple[check__St, core__CType]:
        r = check__infer(e, ctx, s)
        return (r.st, r.t)
    _cdy_t424 = cdy_rt.primitives.list_map_acc(_cdy_t423, st, es)
    st1 = _cdy_t424[0]
    ts = _cdy_t424[1]
    return (ts, st1)

def check__infer_list_of(items: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rv = check__fresh(st)
    st1 = cdy_rt.primitives.list_fold((lambda s, e: check__infer_expect(e, rv.t, 'List: an item', ctx, s)), rv.st, items)
    return check__Res(core__TCon(core__SYSTEM, 'List', (rv.t,)), st1)

def check__infer_do(body: tuple[core__Expr, ...], ctx: check__Ctx, start: check__Res) -> check__Res:
    return cdy_rt.primitives.list_fold((lambda last, e: check__infer(e, ctx, last.st)), start, body)

def check__infer_holes(parts: tuple[core__FPart, ...], ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t426(st: check__St, p: core__FPart) -> check__St:
        _cdy_t425: object = p
        if isinstance(_cdy_t425, core__FHole):
            e = _cdy_t425.expr
            return check__infer(e, ctx, st).st
        else:
            return st
    return cdy_rt.primitives.list_fold(_cdy_t426, start, parts)

def check__infer_lambda(params: tuple[core__Expr, ...], body: core__Expr, ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t427 = check__fresh_types(len(params), st, ())
    ptypes = _cdy_t427[0]
    st1 = _cdy_t427[1]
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
    _cdy_t428: object = callee
    if isinstance(_cdy_t428, core__Lambda):
        params = _cdy_t428.params
        body = _cdy_t428.body
        if (len(params) == len(args)):
            return check__typed_callee(callee, args, check__infer_applied(params, body, args, ctx, st))
        else:
            return check__infer_called(callee, args, ctx, st)
    elif isinstance(_cdy_t428, core__Prim):
        name = _cdy_t428.name
        return check__infer_called(callee, args, ctx, st)
    else:
        return check__infer_called(callee, args, ctx, st)

def check__infer_applied(params: tuple[core__Expr, ...], body: core__Expr, args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    _cdy_t429 = check__infer_all(args, ctx, st)
    ts = _cdy_t429[0]
    st1 = _cdy_t429[1]
    inner = ctx._replace(env=check__bind_all(params, ts, ctx.env, 0))
    return check__infer(body, inner, check__typed_all(params, ts, st1))

def check__infer_called(callee: core__Expr, args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rc = check__infer_callee(callee, ctx, st)
    ct = check__prune(rc.t, rc.st.subst)
    name = check__callee_name(callee)
    _cdy_t430: object = ct
    if isinstance(_cdy_t430, core__TFn):
        params = _cdy_t430.params
        ret = _cdy_t430.ret
        if core__is_variadic(ct):
            if (len(args) < cdy_rt.primitives.int_sub(len(params), 1)):
                st1 = check__report(('(' + name + ' ...) takes at least ' + str(cdy_rt.primitives.int_sub(len(params), 1)) + ' argument(s), got ' + str(len(args))), ctx, rc.st)
                return check__Res(ret, check__args_st(args, ctx, st1))
            else:
                return check__Res(ret, check__check_args(args, check__spread_rest(params, len(args)), name, ctx, rc.st))
        elif (len(params) != len(args)):
            unit = ('field(s)' if cdy_rt.primitives.map_has(ctx.shapes, check__global_key_of(callee)) else 'argument(s)')
            _cdy_st1_289 = check__report(('(' + name + ' ...) takes ' + str(len(params)) + ' ' + unit + ', got ' + str(len(args))), ctx, rc.st)
            return check__Res(ret, check__args_st(args, ctx, _cdy_st1_289))
        else:
            return check__Res(ret, check__check_args(args, params, name, ctx, rc.st))
    elif isinstance(_cdy_t430, core__TVar):
        v = _cdy_t430.name
        if check__is_flexible(v):
            _cdy_t431 = check__infer_all(args, ctx, rc.st)
            ts = _cdy_t431[0]
            _cdy_st1_292 = _cdy_t431[1]
            rr = check__fresh(_cdy_st1_292)
            _cdy_t432 = check__unify(ct, core__TFn(ts, rr.t), rr.st.subst)
            _ok = _cdy_t432[0]
            s = _cdy_t432[1]
            return check__Res(rr.t, rr.st._replace(subst=s))
        else:
            return check__Res(core__ANY, check__report(('expected a function, got ' + check__show(ct, rc.st.subst)), ctx, rc.st))
    else:
        if check__is_any(ct):
            return check__Res(core__ANY, check__args_st(args, ctx, rc.st))
        else:
            return check__Res(core__ANY, check__report(('expected a function, got ' + check__show(ct, rc.st.subst)), ctx, rc.st))

def check__args_st(args: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t433 = check__infer_all(args, ctx, st)
    _ts = _cdy_t433[0]
    st1 = _cdy_t433[1]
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
    _cdy_t434: object = e
    if isinstance(_cdy_t434, core__Lambda):
        return True
    else:
        return False

def check__check_lambda(lam: core__Expr, expected: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t435: object = lam
    if isinstance(_cdy_t435, core__Lambda):
        params = _cdy_t435.params
        body = _cdy_t435.body
        _cdy_t436: object = check__prune(expected, st.subst)
        if isinstance(_cdy_t436, core__TFn):
            ptypes = _cdy_t436.params
            ret = _cdy_t436.ret
            if (len(ptypes) == len(params)):
                return check__check_expr(body, ret, (what + "'s result"), ctx._replace(env=check__bind_all(params, ptypes, ctx.env, 0)), check__typed_all(params, ptypes, check__typed(lam, expected, st)))
            else:
                _cdy_r_335 = check__infer(lam, ctx, st)
                return check__expect(expected, _cdy_r_335.t, what, ctx, _cdy_r_335.st)
        else:
            r = check__infer(lam, ctx, st)
            return check__expect(expected, r.t, what, ctx, r.st)
    else:
        return st

def check__global_key_of(e: core__Expr) -> str:
    _cdy_t437: object = e
    if isinstance(_cdy_t437, core__Global):
        m = _cdy_t437.module
        name = _cdy_t437.name
        return core__global_key(m, name)
    else:
        return ''

def check__callee_name(e: core__Expr) -> str:
    _cdy_t438: object = e
    if isinstance(_cdy_t438, core__Global):
        name = _cdy_t438.name
        return name
    elif isinstance(_cdy_t438, core__Prim):
        _cdy_name_342 = _cdy_t438.name
        return _cdy_name_342
    elif isinstance(_cdy_t438, core__Local):
        _cdy_name_343 = _cdy_t438.name
        return _cdy_name_343
    else:
        return 'the function'

def check__tup_items(t: core__CType) -> tuple[core__CType, ...]:
    _cdy_t439: object = t
    if isinstance(_cdy_t439, core__TCon):
        args = _cdy_t439.args
        return args
    else:
        return ()

def check__check_compared(ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t440(st: check__St, c: check__Compared) -> check__St:
        t = check__resolve_type(core__TVar(c.var), st.subst)
        if check__has_fn(t, st.subst, ctx, ()):
            return check__report((c.what + ": a function can't be compared, got " + check__show(t, st.subst)), ctx._replace(here=c.here), st)
        else:
            return st
    return cdy_rt.primitives.list_fold(_cdy_t440, start, start.compared)

def check__has_fn(t: core__CType, subst: _cdy_Mapping[str, core__CType], ctx: check__Ctx, seen: tuple[str, ...]) -> bool:
    _cdy_t441: object = check__prune(t, subst)
    if isinstance(_cdy_t441, core__TFn):
        return True
    elif isinstance(_cdy_t441, core__TCon):
        m = _cdy_t441.module
        n = _cdy_t441.name
        args = _cdy_t441.args
        key = core__global_key(m, n)
        return (cdy_rt.primitives.list_any((lambda a: check__has_fn(a, subst, ctx, seen)), args) or ((not cdy_rt.primitives.list_contains(key, seen)) and check__fields_have_fn(key, subst, ctx, (seen + (key,)))))
    else:
        return False

def check__fields_have_fn(name: str, subst: _cdy_Mapping[str, core__CType], ctx: check__Ctx, seen: tuple[str, ...]) -> bool:
    if cdy_rt.primitives.map_has(ctx.shapes, name):
        def _cdy_t443(f: tuple[str, core__CType]) -> bool:
            _cdy_t442 = f
            _name = _cdy_t442[0]
            t = _cdy_t442[1]
            return check__has_fn(t, subst, ctx, seen)
        return cdy_rt.primitives.list_any(_cdy_t443, cdy_rt.primitives.map_get(ctx.shapes, name, 'String').fields)
    elif cdy_rt.primitives.map_has(ctx.sums, name):
        def _cdy_t445(v: tuple[str, core__CType]) -> bool:
            _cdy_t444 = v
            variant = _cdy_t444[0]
            _t = _cdy_t444[1]
            return check__has_fn(check__key_tcon(variant, ()), subst, ctx, seen)
        return cdy_rt.primitives.list_any(_cdy_t445, cdy_rt.primitives.map_get(ctx.sums, name, 'String').fields)
    else:
        return False

def check__join_all(types: tuple[core__CType, ...], what: str, ctx: check__Ctx, start: check__Res) -> check__Res:
    return cdy_rt.primitives.list_fold((lambda r, ty: check__join_types(r.t, ty, what, ctx, r.st)), start, prelude__rest(types))

def check__field_of(t: core__CType, field: str, ctx: check__Ctx) -> tuple[bool, core__CType]:
    _cdy_t446: object = t
    if isinstance(_cdy_t446, core__TCon):
        m = _cdy_t446.module
        n = _cdy_t446.name
        args = _cdy_t446.args
        name = core__global_key(m, n)
        if cdy_rt.primitives.map_has(ctx.shapes, name):
            s = cdy_rt.primitives.map_get(ctx.shapes, name, 'String')
            return check__find_field(s.fields, field, check__zip_map(s.tvars, args, {}))
        elif cdy_rt.primitives.map_has(ctx.sums, name):
            return check__sum_field(cdy_rt.primitives.map_get(ctx.sums, name, 'String'), args, field, ctx)
        else:
            return (False, core__ANY)
    else:
        return (False, core__ANY)

def check__sum_field(sum_: check__Shape, args: tuple[core__CType, ...], field: str, ctx: check__Ctx) -> tuple[bool, core__CType]:
    def _cdy_t448(v: tuple[str, core__CType]) -> tuple[bool, core__CType]:
        _cdy_t447 = v
        variant = _cdy_t447[0]
        _t = _cdy_t447[1]
        return check__field_of(check__key_tcon(variant, args), field, ctx)
    found = cdy_rt.primitives.list_map(_cdy_t448, sum_.fields)
    if (len(found) == 0):
        return (False, core__ANY)
    else:
        _cdy_t449 = cdy_rt.primitives.at(found, 0)
        _ok = _cdy_t449[0]
        first = _cdy_t449[1]
        def _cdy_t451(f: tuple[bool, core__CType]) -> bool:
            _cdy_t450 = f
            ok = _cdy_t450[0]
            t = _cdy_t450[1]
            return (ok and (t == first))
        if cdy_rt.primitives.list_all(_cdy_t451, found):
            return cdy_rt.primitives.at(found, 0)
        else:
            return (False, core__ANY)

def check__in_every_variant(name: str, field: str, ctx: check__Ctx) -> bool:
    _cdy_t455 = cdy_rt.primitives.map_has(ctx.sums, name)
    if _cdy_t455:
        def _cdy_t454(v: tuple[str, core__CType]) -> bool:
            _cdy_t452 = v
            variant = _cdy_t452[0]
            _t = _cdy_t452[1]
            _cdy_t453 = check__field_of(check__key_tcon(variant, ()), field, ctx)
            ok = _cdy_t453[0]
            _ft = _cdy_t453[1]
            return ok
        _cdy_t455 = cdy_rt.primitives.list_all(_cdy_t454, cdy_rt.primitives.map_get(ctx.sums, name, 'String').fields)
    return _cdy_t455

def check__find_field(fields: tuple[tuple[str, core__CType], ...], field: str, vars_: _cdy_Mapping[str, core__CType]) -> tuple[bool, core__CType]:
    while True:
        if (len(fields) == 0):
            return (False, core__ANY)
        else:
            _cdy_t456 = cdy_rt.primitives.at(fields, 0)
            name = _cdy_t456[0]
            t = _cdy_t456[1]
            if (name == field):
                return (True, check__put_vars(t, vars_))
            else:
                fields = prelude__rest(fields)
                continue

def check__zip_map(names: tuple[str, ...], types: tuple[core__CType, ...], acc: _cdy_Mapping[str, core__CType]) -> _cdy_Mapping[str, core__CType]:
    while True:
        if ((len(names) == 0) or (len(types) == 0)):
            return acc
        else:
            names, types, acc = (prelude__rest(names), prelude__rest(types), cdy_rt.primitives.map_set(acc, cdy_rt.primitives.at(names, 0), cdy_rt.primitives.at(types, 0)))
            continue

def check__put_vars(t: core__CType, vars_: _cdy_Mapping[str, core__CType]) -> core__CType:
    _cdy_t457: object = t
    if isinstance(_cdy_t457, core__TVar):
        name = _cdy_t457.name
        if cdy_rt.primitives.map_has(vars_, name):
            return cdy_rt.primitives.map_get(vars_, name, 'String')
        else:
            return t
    elif isinstance(_cdy_t457, core__TCon):
        m = _cdy_t457.module
        _cdy_name_417 = _cdy_t457.name
        args = _cdy_t457.args
        return core__TCon(m, _cdy_name_417, cdy_rt.primitives.list_map((lambda a: check__put_vars(a, vars_)), args))
    else:
        assert isinstance(_cdy_t457, core__TFn)
        params = _cdy_t457.params
        ret = _cdy_t457.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__put_vars(p, vars_)), params), check__put_vars(ret, vars_))

def check__infer_field(obj: core__Expr, field: str, ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__infer(obj, ctx, st)
    ot = check__prune(r.t, r.st.subst)
    return check__field_type(ot, obj, field, 'get', ctx, r.st)

def check__field_type(ot0: core__CType, obj: core__Expr, field: str, what: str, ctx: check__Ctx, st: check__St) -> check__Res:
    ot = check__narrow(ot0, obj, ctx)
    _cdy_t458: object = ot
    if isinstance(_cdy_t458, core__TVar):
        v = _cdy_t458.name
        if check__is_flexible(v):
            r = check__fresh(st)
            p = check__Pending(obj, field, what, ot, r.t, ctx.here)
            return check__Res(r.t, r.st._replace(pending=(r.st.pending + (p,))))
        else:
            return check__Res(core__ANY, check__report((what + ': ' + v + ' has no fields'), ctx, st))
    else:
        _cdy_t459 = check__field_of(ot, field, ctx)
        found = _cdy_t459[0]
        ft = _cdy_t459[1]
        if check__is_any(ot):
            return check__Res(core__ANY, st)
        elif found:
            return check__Res(ft, st)
        else:
            return check__Res(core__ANY, check__report(((what + ': field ' + field + ' of ' + check__show(ot, st.subst) + ' has different types in its variants') if check__in_every_variant(check__tcon_name(ot), field, ctx) else ((what + ': ' + check__show(ot, st.subst) + ' has no field ' + field) if (cdy_rt.primitives.map_has(ctx.shapes, check__tcon_name(ot)) or cdy_rt.primitives.map_has(ctx.sums, check__tcon_name(ot))) else (what + ': ' + check__show(ot, st.subst) + ' has no fields'))), ctx, st))

def check__narrow(ot: core__CType, obj: core__Expr, ctx: check__Ctx) -> core__CType:
    _cdy_t461: object = obj
    if isinstance(_cdy_t461, core__Local):
        _cdy_t460 = check__local_key(obj)
    else:
        _cdy_t460 = ''
    key = _cdy_t460
    if cdy_rt.primitives.map_has(ctx.narrowed, key):
        variant = cdy_rt.primitives.map_get(ctx.narrowed, key, 'String')
        _cdy_t462: object = ot
        if isinstance(_cdy_t462, core__TCon):
            m = _cdy_t462.module
            name = _cdy_t462.name
            args = _cdy_t462.args
            if (core__global_key(m, name) == cdy_rt.primitives.map_get(ctx.shapes, variant, 'String').sum_):
                return check__key_tcon(variant, args)
            else:
                return ot
        else:
            return ot
    else:
        return ot

def check__solve_pending(ctx: check__Ctx, st: check__St) -> check__St:
    while True:
        ps = st.pending
        _cdy_t463 = check__solve_each(ps, ctx, st._replace(pending=()), ())
        st1 = _cdy_t463[0]
        left = _cdy_t463[1]
        if (len(left) == 0):
            return st1
        elif (len(left) < len(ps)):
            st = st1._replace(pending=(st1.pending + left))
            continue
        else:
            return check__report_pending(left, ctx, st1)

def check__solve_each(ps: tuple[check__Pending, ...], ctx: check__Ctx, start: check__St, left: tuple[check__Pending, ...]) -> tuple[check__St, tuple[check__Pending, ...]]:
    def _cdy_t465(acc: tuple[check__St, tuple[check__Pending, ...]], p: check__Pending) -> tuple[check__St, tuple[check__Pending, ...]]:
        _cdy_t464 = acc
        st = _cdy_t464[0]
        _cdy_left_461 = _cdy_t464[1]
        on = check__prune(p.on, st.subst)
        if cdy_rt.primitives.map_has(st.subst, ('any' + check__tvar_name(on))):
            return (st._replace(subst=check__mark_any(p.t, st.subst)), _cdy_left_461)
        elif check__is_var(on):
            return (st, (_cdy_left_461 + (p,)))
        else:
            c = ctx._replace(here=p.here)
            r = check__field_type(on, p.obj, p.field, p.what, c, st)
            what = (p.what + ': field ' + p.field + ' of ' + check__show(on, r.st.subst))
            return (check__expect_is(p.t, r.t, what, c, r.st), _cdy_left_461)
    return cdy_rt.primitives.list_fold(_cdy_t465, (start, left), ps)

def check__report_pending(ps: tuple[check__Pending, ...], ctx: check__Ctx, start: check__St) -> check__St:
    return cdy_rt.primitives.list_fold((lambda st, p: check__report((p.what + ': the type of ' + check__callee_name(p.obj) + " isn't known here (" + p.field + ')'), ctx._replace(here=p.here), st)), start, ps)

def check__tcon_name(t: core__CType) -> str:
    _cdy_t466: object = t
    if isinstance(_cdy_t466, core__TCon):
        m = _cdy_t466.module
        name = _cdy_t466.name
        return core__global_key(m, name)
    else:
        return ''

def check__infer_assoc(obj: core__Expr, fields: tuple[tuple[str, core__Expr], ...], ctx: check__Ctx, st: check__St) -> check__Res:
    r = check__infer(obj, ctx, st)
    ot = check__prune(r.t, r.st.subst)
    return check__Res(r.t, check__assoc_values(ot, obj, fields, ctx, r.st))

def check__assoc_values(ot: core__CType, obj: core__Expr, fields: tuple[tuple[str, core__Expr], ...], ctx: check__Ctx, start: check__St) -> check__St:
    def _cdy_t468(st: check__St, f: tuple[str, core__Expr]) -> check__St:
        _cdy_t467 = f
        field = _cdy_t467[0]
        val = _cdy_t467[1]
        ft = check__field_type(ot, obj, field, 'assoc', ctx, st)
        return check__check_expr(val, ft.t, ('assoc: field ' + field + ' of ' + check__show(ot, st.subst)), ctx, ft.st)
    return cdy_rt.primitives.list_fold(_cdy_t468, start, fields)

def check__infer_match(subject: core__Expr, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...], ctx: check__Ctx, st: check__St) -> check__Res:
    rs = check__infer(subject, ctx, st)
    _cdy_t469 = check__infer_clauses(subject, rs.t, clauses, ctx, rs.st)
    ctypes = _cdy_t469[0]
    st1 = _cdy_t469[1]
    if (len(default) == 0):
        return check__join_all(ctypes, 'match: the clauses', ctx, check__Res(cdy_rt.primitives.at(ctypes, 0), st1))
    else:
        rd = check__infer(cdy_rt.primitives.at(default, 0), ctx, st1)
        return check__join_all((ctypes + (rd.t,)), 'match: the clauses', ctx, check__Res(cdy_rt.primitives.at(ctypes, 0), rd.st))

def check__infer_clauses(subject: core__Expr, want: core__CType, clauses: tuple[core__Clause, ...], ctx: check__Ctx, st: check__St) -> tuple[tuple[core__CType, ...], check__St]:
    def _cdy_t473(s: check__St, c: core__Clause) -> tuple[check__St, core__CType]:
        _cdy_t470 = check__infer_pat(c.pat, want, 'match: the subject', ctx, s)
        env = _cdy_t470[0]
        s1 = _cdy_t470[1]
        bound = ctx._replace(env=env)
        _cdy_t472: object = subject
        if isinstance(_cdy_t472, core__Local):
            _cdy_t471 = (bound if (core__clause_variant(c) == '') else bound._replace(narrowed=cdy_rt.primitives.map_set(ctx.narrowed, check__local_key(subject), check__clause_key(c))))
        else:
            _cdy_t471 = bound
        inner = _cdy_t471
        r = check__infer(c.body, inner, s1)
        return (r.st, r.t)
    _cdy_t474 = cdy_rt.primitives.list_map_acc(_cdy_t473, st, clauses)
    st1 = _cdy_t474[0]
    ts = _cdy_t474[1]
    return (ts, st1)

def check__infer_pat(p: core__Pat, want: core__CType, what: str, ctx: check__Ctx, st: check__St) -> tuple[_cdy_Mapping[str, core__CType], check__St]:
    _cdy_t475: object = p
    if isinstance(_cdy_t475, core__PBind):
        loc = _cdy_t475.local
        return (cdy_rt.primitives.map_set(ctx.env, check__local_key(loc), want), check__typed(loc, want, st))
    elif isinstance(_cdy_t475, core__PLit):
        lit = _cdy_t475.lit
        r = check__infer(lit, ctx, st)
        return (ctx.env, check__expect_is(want, r.t, 'match: a literal pattern', ctx, r.st))
    elif isinstance(_cdy_t475, core__PTup):
        items = _cdy_t475.items
        tt = check__prune(want, st.subst)
        is_tuple = (check__tcon_name(tt) == core__global_key(core__SYSTEM, 'Tup'))
        types = (check__tup_items(tt) if is_tuple else ())
        s1 = (st if (check__is_any(tt) or check__is_var(tt)) else (check__report(('a Tup pattern takes a tuple, not a ' + check__show(tt, st.subst)), ctx, st) if (not is_tuple) else (check__report(('a ' + check__show(tt, st.subst) + ' has ' + str(len(types)) + ' items, not ' + str(len(items))), ctx, st) if (len(items) != len(types)) else st)))
        def _cdy_t476(i: int) -> core__CType:
            if (i < len(types)):
                return cdy_rt.primitives.at(types, i)
            else:
                return core__ANY
        return check__infer_pats(items, cdy_rt.primitives.list_map(_cdy_t476, cdy_rt.primitives.list_range(0, len(items))), ctx, s1)
    elif isinstance(_cdy_t475, core__PCon):
        m = _cdy_t475.module
        v = _cdy_t475.name
        fields = _cdy_t475.fields
        args = _cdy_t475.args
        key = core__global_key(m, v)
        shape = (cdy_rt.primitives.map_get(ctx.shapes, key, 'String') if cdy_rt.primitives.map_has(ctx.shapes, key) else check__Shape((), (), ''))
        owner = (key if (shape.sum_ == '') else shape.sum_)
        tvars = (shape.tvars if (shape.sum_ == '') else (cdy_rt.primitives.map_get(ctx.sums, owner, 'String').tvars if cdy_rt.primitives.map_has(ctx.sums, owner) else ()))
        _cdy_t477 = check__fresh_types(len(tvars), st, ())
        ftypes = _cdy_t477[0]
        s0 = _cdy_t477[1]
        vars_ = check__zip_map(tvars, ftypes, {})
        _cdy_s1_538 = check__expect_is(check__key_tcon(owner, ftypes), want, what, ctx, s0)
        def _cdy_t479(f: str) -> core__CType:
            _cdy_t478 = check__find_field(shape.fields, f, vars_)
            found = _cdy_t478[0]
            ft = _cdy_t478[1]
            if found:
                return ft
            else:
                return core__ANY
        _cdy_types_542 = cdy_rt.primitives.list_map(_cdy_t479, fields)
        return check__infer_pats(args, _cdy_types_542, ctx, _cdy_s1_538)
    else:
        return (ctx.env, st)

def check__infer_pats(ps: tuple[core__Pat, ...], types: tuple[core__CType, ...], ctx: check__Ctx, st: check__St) -> tuple[_cdy_Mapping[str, core__CType], check__St]:
    def _cdy_t482(acc: tuple[_cdy_Mapping[str, core__CType], check__St], pt: tuple[core__Pat, core__CType]) -> tuple[_cdy_Mapping[str, core__CType], check__St]:
        _cdy_t480 = acc
        env = _cdy_t480[0]
        s = _cdy_t480[1]
        _cdy_t481 = pt
        p = _cdy_t481[0]
        ty = _cdy_t481[1]
        return check__infer_pat(p, ty, 'match: a field', ctx._replace(env=env), s)
    return cdy_rt.primitives.list_fold(_cdy_t482, (ctx.env, st), cdy_rt.primitives.list_zip(ps, types))

def check__clause_key(c: core__Clause) -> str:
    return core__global_key(core__clause_module(c), core__clause_variant(c))

def check__typed(e: core__Expr, t: core__CType, st: check__St) -> check__St:
    key = check__tvar_name(e.t)
    if cdy_rt.primitives.starts_with(key, '?e'):
        return st._replace(types=cdy_rt.primitives.map_set(st.types, key, t))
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
    if cdy_rt.primitives.map_has(st.types, key):
        return cdy_rt.primitives.map_get(st.types, key, 'String')
    else:
        return core__ANY

def check__node_type(t: core__CType, st: check__St) -> core__CType:
    key = check__tvar_name(t)
    if cdy_rt.primitives.map_has(st.types, key):
        return check__final_type(cdy_rt.primitives.map_get(st.types, key, 'String'), st.subst)
    else:
        return t

def check__final_type(t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> core__CType:
    _cdy_t483: object = check__prune(t, subst)
    if isinstance(_cdy_t483, core__TCon):
        m = _cdy_t483.module
        name = _cdy_t483.name
        args = _cdy_t483.args
        return core__TCon(m, name, cdy_rt.primitives.list_map((lambda a: check__final_type(a, subst)), args))
    elif isinstance(_cdy_t483, core__TFn):
        params = _cdy_t483.params
        ret = _cdy_t483.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__final_type(p, subst)), params), check__final_type(ret, subst))
    else:
        assert isinstance(_cdy_t483, core__TVar)
        _cdy_name_580 = _cdy_t483.name
        if cdy_rt.primitives.map_has(subst, ('any' + _cdy_name_580)):
            return core__ANY
        else:
            return core__TVar(_cdy_name_580)

def check__retype_top(top: core__Top, f: _cdy_Callable[[core__CType, int], core__CType]) -> core__Top:
    _cdy_t484: object = top
    if isinstance(_cdy_t484, core__TDef):
        m = _cdy_t484.module
        name = _cdy_t484.name
        init = _cdy_t484.init
        t = _cdy_t484.t
        pos = _cdy_t484.pos
        _cdy_t485 = check__retype(init, f, 0)
        e = _cdy_t485[0]
        _n = _cdy_t485[1]
        return core__TDef(m, name, e, t, pos)
    elif isinstance(_cdy_t484, core__TDefn):
        _cdy_m_590 = _cdy_t484.module
        _cdy_name_591 = _cdy_t484.name
        params = _cdy_t484.params
        body = _cdy_t484.body
        _cdy_t_594 = _cdy_t484.t
        _cdy_pos_595 = _cdy_t484.pos
        _cdy_t486 = check__retype_all(params, f, 0)
        ps = _cdy_t486[0]
        n1 = _cdy_t486[1]
        _cdy_t487 = check__retype(body, f, n1)
        b = _cdy_t487[0]
        return core__TDefn(_cdy_m_590, _cdy_name_591, ps, b, _cdy_t_594, _cdy_pos_595)
    elif isinstance(_cdy_t484, core__TExpr):
        _cdy_e_599 = _cdy_t484.expr
        _cdy_t488 = check__retype(_cdy_e_599, f, 0)
        e1 = _cdy_t488[0]
        _cdy__n_601 = _cdy_t488[1]
        return core__TExpr(e1)
    else:
        return top

def check__retype(e: core__Expr, f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[core__Expr, int]:
    k = cdy_rt.primitives.int_add(n, 1)
    _cdy_t489: object = e
    if isinstance(_cdy_t489, core__Lit):
        form = _cdy_t489.form
        t = _cdy_t489.t
        return (core__Lit(form, f(t, n)), k)
    elif isinstance(_cdy_t489, core__Local):
        name = _cdy_t489.name
        id_ = _cdy_t489.id_
        pos = _cdy_t489.pos
        _cdy_t_611 = _cdy_t489.t
        return (core__Local(name, id_, pos, f(_cdy_t_611, n)), k)
    elif isinstance(_cdy_t489, core__Global):
        m = _cdy_t489.module
        _cdy_name_613 = _cdy_t489.name
        _cdy_pos_614 = _cdy_t489.pos
        _cdy_t_615 = _cdy_t489.t
        return (core__Global(m, _cdy_name_613, _cdy_pos_614, f(_cdy_t_615, n)), k)
    elif isinstance(_cdy_t489, core__Prim):
        _cdy_name_616 = _cdy_t489.name
        _cdy_pos_617 = _cdy_t489.pos
        _cdy_t_618 = _cdy_t489.t
        return (core__Prim(_cdy_name_616, _cdy_pos_617, f(_cdy_t_618, n)), k)
    elif isinstance(_cdy_t489, core__Temp):
        _cdy_id__619 = _cdy_t489.id_
        _cdy_t_620 = _cdy_t489.t
        return (core__Temp(_cdy_id__619, f(_cdy_t_620, n)), k)
    elif isinstance(_cdy_t489, core__Call):
        callee = _cdy_t489.callee
        args = _cdy_t489.args
        _cdy_pos_623 = _cdy_t489.pos
        _cdy_t_624 = _cdy_t489.t
        _cdy_t490 = check__retype(callee, f, k)
        c = _cdy_t490[0]
        n1 = _cdy_t490[1]
        _cdy_t491 = check__retype_all(args, f, n1)
        xs = _cdy_t491[0]
        n2 = _cdy_t491[1]
        return (core__Call(c, xs, _cdy_pos_623, f(_cdy_t_624, n)), n2)
    elif isinstance(_cdy_t489, core__If):
        test = _cdy_t489.test
        then = _cdy_t489.then
        other = _cdy_t489.other
        _cdy_pos_632 = _cdy_t489.pos
        _cdy_t_633 = _cdy_t489.t
        _cdy_t492 = check__retype(test, f, k)
        a = _cdy_t492[0]
        _cdy_n1_635 = _cdy_t492[1]
        _cdy_t493 = check__retype(then, f, _cdy_n1_635)
        b = _cdy_t493[0]
        _cdy_n2_637 = _cdy_t493[1]
        _cdy_t494 = check__retype(other, f, _cdy_n2_637)
        _cdy_c_638 = _cdy_t494[0]
        n3 = _cdy_t494[1]
        return (core__If(a, b, _cdy_c_638, _cdy_pos_632, f(_cdy_t_633, n)), n3)
    elif isinstance(_cdy_t489, core__Do):
        body = _cdy_t489.body
        _cdy_pos_641 = _cdy_t489.pos
        _cdy_t_642 = _cdy_t489.t
        _cdy_t495 = check__retype_all(body, f, k)
        _cdy_xs_643 = _cdy_t495[0]
        _cdy_n1_644 = _cdy_t495[1]
        return (core__Do(_cdy_xs_643, _cdy_pos_641, f(_cdy_t_642, n)), _cdy_n1_644)
    elif isinstance(_cdy_t489, core__Lambda):
        params = _cdy_t489.params
        _cdy_body_646 = _cdy_t489.body
        _cdy_pos_647 = _cdy_t489.pos
        _cdy_t_648 = _cdy_t489.t
        _cdy_t496 = check__retype_all(params, f, k)
        ps = _cdy_t496[0]
        _cdy_n1_650 = _cdy_t496[1]
        _cdy_t497 = check__retype(_cdy_body_646, f, _cdy_n1_650)
        _cdy_b_651 = _cdy_t497[0]
        _cdy_n2_652 = _cdy_t497[1]
        return (core__Lambda(ps, _cdy_b_651, _cdy_pos_647, f(_cdy_t_648, n)), _cdy_n2_652)
    elif isinstance(_cdy_t489, core__Tuple):
        items = _cdy_t489.items
        _cdy_pos_654 = _cdy_t489.pos
        _cdy_t_655 = _cdy_t489.t
        _cdy_t498 = check__retype_all(items, f, k)
        _cdy_xs_656 = _cdy_t498[0]
        _cdy_n1_657 = _cdy_t498[1]
        return (core__Tuple(_cdy_xs_656, _cdy_pos_654, f(_cdy_t_655, n)), _cdy_n1_657)
    elif isinstance(_cdy_t489, core__ListOf):
        _cdy_items_658 = _cdy_t489.items
        _cdy_pos_659 = _cdy_t489.pos
        _cdy_t_660 = _cdy_t489.t
        _cdy_t499 = check__retype_all(_cdy_items_658, f, k)
        _cdy_xs_661 = _cdy_t499[0]
        _cdy_n1_662 = _cdy_t499[1]
        return (core__ListOf(_cdy_xs_661, _cdy_pos_659, f(_cdy_t_660, n)), _cdy_n1_662)
    elif isinstance(_cdy_t489, core__Fmt):
        parts = _cdy_t489.parts
        _cdy_pos_664 = _cdy_t489.pos
        _cdy_t_665 = _cdy_t489.t
        _cdy_t500 = check__retype_parts(parts, f, k)
        _cdy_ps_666 = _cdy_t500[0]
        _cdy_n1_667 = _cdy_t500[1]
        return (core__Fmt(_cdy_ps_666, _cdy_pos_664, f(_cdy_t_665, n)), _cdy_n1_667)
    elif isinstance(_cdy_t489, core__Field):
        obj = _cdy_t489.obj
        field = _cdy_t489.field
        _cdy_pos_670 = _cdy_t489.pos
        _cdy_t_671 = _cdy_t489.t
        _cdy_t501 = check__retype(obj, f, k)
        o = _cdy_t501[0]
        _cdy_n1_673 = _cdy_t501[1]
        return (core__Field(o, field, _cdy_pos_670, f(_cdy_t_671, n)), _cdy_n1_673)
    elif isinstance(_cdy_t489, core__Assoc):
        _cdy_obj_674 = _cdy_t489.obj
        fields = _cdy_t489.fields
        _cdy_pos_676 = _cdy_t489.pos
        _cdy_t_677 = _cdy_t489.t
        _cdy_t502 = check__retype(_cdy_obj_674, f, k)
        _cdy_o_678 = _cdy_t502[0]
        _cdy_n1_679 = _cdy_t502[1]
        _cdy_t503 = check__retype_pairs(fields, f, _cdy_n1_679)
        fs = _cdy_t503[0]
        _cdy_n2_681 = _cdy_t503[1]
        return (core__Assoc(_cdy_o_678, fs, _cdy_pos_676, f(_cdy_t_677, n)), _cdy_n2_681)
    else:
        assert isinstance(_cdy_t489, core__MatchE)
        subject = _cdy_t489.subject
        clauses = _cdy_t489.clauses
        default = _cdy_t489.default
        _cdy_pos_685 = _cdy_t489.pos
        _cdy_t_686 = _cdy_t489.t
        _cdy_t504 = check__retype(subject, f, k)
        s = _cdy_t504[0]
        _cdy_n1_688 = _cdy_t504[1]
        _cdy_t505 = check__retype_clauses(clauses, f, _cdy_n1_688)
        cs = _cdy_t505[0]
        _cdy_n2_690 = _cdy_t505[1]
        _cdy_t506 = check__retype_all(default, f, _cdy_n2_690)
        d = _cdy_t506[0]
        _cdy_n3_692 = _cdy_t506[1]
        return (core__MatchE(s, cs, d, _cdy_pos_685, f(_cdy_t_686, n)), _cdy_n3_692)

def check__retype_all(es: tuple[core__Expr, ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[core__Expr, ...], int]:
    def _cdy_t508(k: int, e: core__Expr) -> tuple[int, core__Expr]:
        _cdy_t507 = check__retype(e, f, k)
        e1 = _cdy_t507[0]
        k1 = _cdy_t507[1]
        return (k1, e1)
    _cdy_t509 = cdy_rt.primitives.list_map_acc(_cdy_t508, n, es)
    n1 = _cdy_t509[0]
    out = _cdy_t509[1]
    return (out, n1)

def check__retype_pairs(pairs: tuple[tuple[str, core__Expr], ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[tuple[str, core__Expr], ...], int]:
    def _cdy_t512(k: int, pair: tuple[str, core__Expr]) -> tuple[int, tuple[str, core__Expr]]:
        _cdy_t510 = pair
        name = _cdy_t510[0]
        e = _cdy_t510[1]
        _cdy_t511 = check__retype(e, f, k)
        e1 = _cdy_t511[0]
        k1 = _cdy_t511[1]
        return (k1, (name, e1))
    _cdy_t513 = cdy_rt.primitives.list_map_acc(_cdy_t512, n, pairs)
    n1 = _cdy_t513[0]
    out = _cdy_t513[1]
    return (out, n1)

def check__retype_parts(parts: tuple[core__FPart, ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[core__FPart, ...], int]:
    def _cdy_t516(k: int, part: core__FPart) -> tuple[int, core__FPart]:
        _cdy_t514: object = part
        if isinstance(_cdy_t514, core__FHole):
            e = _cdy_t514.expr
            _cdy_t515 = check__retype(e, f, k)
            e1 = _cdy_t515[0]
            k1 = _cdy_t515[1]
            return (k1, core__FHole(e1))
        else:
            return (k, part)
    _cdy_t517 = cdy_rt.primitives.list_map_acc(_cdy_t516, n, parts)
    n1 = _cdy_t517[0]
    out = _cdy_t517[1]
    return (out, n1)

def check__retype_clauses(clauses: tuple[core__Clause, ...], f: _cdy_Callable[[core__CType, int], core__CType], n: int) -> tuple[tuple[core__Clause, ...], int]:
    def _cdy_t520(k: int, c: core__Clause) -> tuple[int, core__Clause]:
        _cdy_t518 = check__retype_pat(c.pat, f, k)
        p = _cdy_t518[0]
        k1 = _cdy_t518[1]
        _cdy_t519 = check__retype(c.body, f, k1)
        b = _cdy_t519[0]
        k2 = _cdy_t519[1]
        return (k2, core__Clause(p, b))
    _cdy_t521 = cdy_rt.primitives.list_map_acc(_cdy_t520, n, clauses)
    n1 = _cdy_t521[0]
    out = _cdy_t521[1]
    return (out, n1)

def check__retype_pat(p: core__Pat, f: _cdy_Callable[[core__CType, int], core__CType], k: int) -> tuple[core__Pat, int]:
    _cdy_t522: object = p
    if isinstance(_cdy_t522, core__PBind):
        loc = _cdy_t522.local
        _cdy_t523 = check__retype(loc, f, k)
        l = _cdy_t523[0]
        k1 = _cdy_t523[1]
        return (core__PBind(l), k1)
    elif isinstance(_cdy_t522, core__PTup):
        items = _cdy_t522.items
        _cdy_t524 = check__retype_pats(items, f, k)
        xs = _cdy_t524[0]
        _cdy_k1_742 = _cdy_t524[1]
        return (core__PTup(xs), _cdy_k1_742)
    elif isinstance(_cdy_t522, core__PLit):
        lit = _cdy_t522.lit
        _cdy_t525 = check__retype(lit, f, k)
        _cdy_l_744 = _cdy_t525[0]
        _cdy_k1_745 = _cdy_t525[1]
        return (core__PLit(_cdy_l_744), _cdy_k1_745)
    elif isinstance(_cdy_t522, core__PCon):
        m = _cdy_t522.module
        v = _cdy_t522.name
        record = _cdy_t522.record
        fields = _cdy_t522.fields
        args = _cdy_t522.args
        _cdy_t526 = check__retype_pats(args, f, k)
        _cdy_xs_751 = _cdy_t526[0]
        _cdy_k1_752 = _cdy_t526[1]
        return (core__PCon(m, v, record, fields, _cdy_xs_751), _cdy_k1_752)
    else:
        return (p, k)

def check__retype_pats(ps: tuple[core__Pat, ...], f: _cdy_Callable[[core__CType, int], core__CType], k: int) -> tuple[tuple[core__Pat, ...], int]:
    def _cdy_t528(n: int, p: core__Pat) -> tuple[int, core__Pat]:
        _cdy_t527 = check__retype_pat(p, f, n)
        p1 = _cdy_t527[0]
        n1 = _cdy_t527[1]
        return (n1, p1)
    _cdy_t529 = cdy_rt.primitives.list_map_acc(_cdy_t528, k, ps)
    k1 = _cdy_t529[0]
    out = _cdy_t529[1]
    return (out, k1)

def check__is_flexible(name: str) -> bool:
    return cdy_rt.primitives.starts_with(name, '?')

def check__prune(t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> core__CType:
    while True:
        _cdy_t530: object = t
        if isinstance(_cdy_t530, core__TVar):
            name = _cdy_t530.name
            if cdy_rt.primitives.map_has(subst, name):
                t = cdy_rt.primitives.map_get(subst, name, 'String')
                continue
            else:
                return t
        else:
            return t

def check__resolve_type(t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> core__CType:
    _cdy_t531: object = check__prune(t, subst)
    if isinstance(_cdy_t531, core__TCon):
        m = _cdy_t531.module
        name = _cdy_t531.name
        args = _cdy_t531.args
        return core__TCon(m, name, cdy_rt.primitives.list_map((lambda a: check__resolve_type(a, subst)), args))
    elif isinstance(_cdy_t531, core__TFn):
        params = _cdy_t531.params
        ret = _cdy_t531.ret
        return core__TFn(cdy_rt.primitives.list_map((lambda p: check__resolve_type(p, subst)), params), check__resolve_type(ret, subst))
    else:
        return check__prune(t, subst)

def check__occurs(v: str, t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> bool:
    _cdy_t532: object = check__prune(t, subst)
    if isinstance(_cdy_t532, core__TVar):
        name = _cdy_t532.name
        return (name == v)
    elif isinstance(_cdy_t532, core__TCon):
        args = _cdy_t532.args
        return cdy_rt.primitives.list_any((lambda a: check__occurs(v, a, subst)), args)
    else:
        assert isinstance(_cdy_t532, core__TFn)
        params = _cdy_t532.params
        ret = _cdy_t532.ret
        return (cdy_rt.primitives.list_any((lambda p: check__occurs(v, p, subst)), params) or check__occurs(v, ret, subst))

def check__unify(a: core__CType, b: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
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
            _cdy_t533: object = pa
            if isinstance(_cdy_t533, core__TVar):
                name = _cdy_t533.name
                _cdy_t535: object = pb
                if isinstance(_cdy_t535, core__TVar):
                    other = _cdy_t535.name
                    _cdy_t534 = (name == other)
                else:
                    _cdy_t534 = False
                return (_cdy_t534, subst)
            elif isinstance(_cdy_t533, core__TCon):
                m = _cdy_t533.module
                _cdy_name_792 = _cdy_t533.name
                args = _cdy_t533.args
                _cdy_t536: object = pb
                if isinstance(_cdy_t536, core__TCon):
                    bm = _cdy_t536.module
                    _cdy_other_795 = _cdy_t536.name
                    bargs = _cdy_t536.args
                    if ((m == bm) and (_cdy_name_792 == _cdy_other_795) and (len(args) == len(bargs))):
                        return check__unify_all(args, bargs, subst)
                    else:
                        return (False, subst)
                else:
                    return (False, subst)
            else:
                assert isinstance(_cdy_t533, core__TFn)
                params = _cdy_t533.params
                ret = _cdy_t533.ret
                _cdy_t537: object = pb
                if isinstance(_cdy_t537, core__TFn):
                    bparams = _cdy_t537.params
                    bret = _cdy_t537.ret
                    if (len(params) == len(bparams)):
                        _cdy_t538 = check__unify_all(params, bparams, subst)
                        ok = _cdy_t538[0]
                        s = _cdy_t538[1]
                        if ok:
                            a, b, subst = (ret, bret, s)
                            continue
                        else:
                            return (False, s)
                    else:
                        return (False, subst)
                else:
                    return (False, subst)

def check__mark_any(t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> _cdy_Mapping[str, core__CType]:
    _cdy_t539: object = check__prune(t, subst)
    if isinstance(_cdy_t539, core__TVar):
        name = _cdy_t539.name
        if check__is_flexible(name):
            return cdy_rt.primitives.map_set(subst, ('any' + name), core__ANY)
        else:
            return subst
    elif isinstance(_cdy_t539, core__TCon):
        args = _cdy_t539.args
        return cdy_rt.primitives.list_fold((lambda s, a: check__mark_any(a, s)), subst, args)
    else:
        assert isinstance(_cdy_t539, core__TFn)
        params = _cdy_t539.params
        ret = _cdy_t539.ret
        return check__mark_any(ret, cdy_rt.primitives.list_fold((lambda s, p: check__mark_any(p, s)), subst, params))

def check__unify_all(xs: tuple[core__CType, ...], ys: tuple[core__CType, ...], subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    while True:
        if (len(xs) == 0):
            return (True, subst)
        else:
            _cdy_t540 = check__unify(cdy_rt.primitives.at(xs, 0), cdy_rt.primitives.at(ys, 0), subst)
            ok = _cdy_t540[0]
            s = _cdy_t540[1]
            if ok:
                xs, ys, subst = (prelude__rest(xs), prelude__rest(ys), s)
                continue
            else:
                return (False, s)

def check__bind_var(v: str, t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    _cdy_t542: object = t
    if isinstance(_cdy_t542, core__TVar):
        other = _cdy_t542.name
        _cdy_t541 = (other == v)
    else:
        _cdy_t541 = False
    if _cdy_t541:
        return (True, subst)
    elif check__occurs(v, t, subst):
        return (False, subst)
    elif (core__constraint_of(v) == ''):
        return (True, cdy_rt.primitives.map_set(subst, v, t))
    else:
        return check__bind_constrained(v, core__constraint_of(v), t, subst)

def check__bind_constrained(v: str, c: str, t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    if (c == 'equatable'):
        return check__bind_equatable(v, t, subst)
    else:
        return check__bind_listed(v, c, t, subst)

def check__bind_listed(v: str, c: str, t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    takes = cdy_rt.primitives.map_get(core__CONSTRAINTS, c, 'String')
    _cdy_t543: object = t
    if isinstance(_cdy_t543, core__TCon):
        m = _cdy_t543.module
        name = _cdy_t543.name
        if ((m == core__SYSTEM) and cdy_rt.primitives.list_contains(name, takes)):
            return (True, cdy_rt.primitives.map_set(subst, v, t))
        else:
            return (False, subst)
    elif isinstance(_cdy_t543, core__TVar):
        other = _cdy_t543.name
        oc = core__constraint_of(other)
        if (not check__is_flexible(other)):
            if ((oc != '') and check__within(oc, c)):
                return (True, cdy_rt.primitives.map_set(subst, v, t))
            else:
                return (False, subst)
        elif (oc == ''):
            return (True, cdy_rt.primitives.map_set(subst, other, core__TVar(v)))
        elif (oc == 'equatable'):
            return (True, cdy_rt.primitives.map_set(subst, other, core__TVar(v)))
        elif check__within(c, oc):
            return (True, cdy_rt.primitives.map_set(subst, other, core__TVar(v)))
        elif check__within(oc, c):
            return (True, cdy_rt.primitives.map_set(subst, v, t))
        else:
            both = cdy_rt.primitives.list_filter((lambda x: cdy_rt.primitives.list_contains(x, cdy_rt.primitives.map_get(core__CONSTRAINTS, oc, 'String'))), takes)
            if ((len(both) == 1) and (cdy_rt.primitives.at(both, 0) != 'List')):
                return (True, cdy_rt.primitives.map_set(cdy_rt.primitives.map_set(subst, v, check__tcon(cdy_rt.primitives.at(both, 0))), other, check__tcon(cdy_rt.primitives.at(both, 0))))
            else:
                return (False, subst)
    else:
        return (False, subst)

def check__bind_equatable(v: str, t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    _cdy_t544: object = t
    if isinstance(_cdy_t544, core__TVar):
        other = _cdy_t544.name
        oc = core__constraint_of(other)
        if (not check__is_flexible(other)):
            if ((oc != '') and check__within(oc, 'equatable')):
                return (True, cdy_rt.primitives.map_set(subst, v, t))
            else:
                return (False, subst)
        elif (oc == ''):
            return (True, cdy_rt.primitives.map_set(subst, other, core__TVar(v)))
        else:
            return (True, cdy_rt.primitives.map_set(subst, v, t))
    else:
        return (True, cdy_rt.primitives.map_set(subst, v, t))

def check__within(a: str, b: str) -> bool:
    if (b == 'equatable'):
        return (a != 'appendable')
    elif (a == 'equatable'):
        return False
    else:
        return cdy_rt.primitives.list_all((lambda x: cdy_rt.primitives.list_contains(x, cdy_rt.primitives.map_get(core__CONSTRAINTS, b, 'String'))), cdy_rt.primitives.map_get(core__CONSTRAINTS, a, 'String'))

def check__is_any(t: core__CType) -> bool:
    _cdy_t545: object = t
    if isinstance(_cdy_t545, core__TCon):
        m = _cdy_t545.module
        name = _cdy_t545.name
        return ((m == core__SYSTEM) and (name == 'Any'))
    else:
        return False

def check__is_var(t: core__CType) -> bool:
    _cdy_t546: object = t
    if isinstance(_cdy_t546, core__TVar):
        name = _cdy_t546.name
        return check__is_flexible(name)
    else:
        return False

def check__tvar_name(t: core__CType) -> str:
    _cdy_t547: object = t
    if isinstance(_cdy_t547, core__TVar):
        name = _cdy_t547.name
        return name
    else:
        return ''

def check__accepts(want: core__CType, actual: core__CType, subst: _cdy_Mapping[str, core__CType]) -> tuple[bool, _cdy_Mapping[str, core__CType]]:
    return check__unify(want, actual, subst)

def check__expect(want: core__CType, actual: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t548 = check__accepts(want, actual, st.subst)
    ok = _cdy_t548[0]
    s = _cdy_t548[1]
    if ok:
        return st._replace(subst=s)
    else:
        lead = ('' if (what == '') else (what + ': '))
        return check__report((lead + 'expected ' + check__show(want, st.subst) + ', got ' + check__show(actual, st.subst)), ctx, st)

def check__expect_is(want: core__CType, actual: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__St:
    _cdy_t549 = check__accepts(want, actual, st.subst)
    ok = _cdy_t549[0]
    s = _cdy_t549[1]
    if ok:
        return st._replace(subst=s)
    else:
        return check__report((what + ' is ' + check__show(actual, st.subst) + ', not ' + check__show(want, st.subst)), ctx, st)

def check__join_types(a: core__CType, b: core__CType, what: str, ctx: check__Ctx, st: check__St) -> check__Res:
    pa = check__prune(a, st.subst)
    pb = check__prune(b, st.subst)
    _cdy_t550 = check__unify(pa, pb, st.subst)
    ok = _cdy_t550[0]
    s = _cdy_t550[1]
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
        _cdy_t551 = check__fresh_types(len(names), st, ())
        ftypes = _cdy_t551[0]
        st1 = _cdy_t551[1]
        vars_ = cdy_rt.primitives.list_map((lambda i: check__keep_constraint(cdy_rt.primitives.at(names, i), cdy_rt.primitives.at(ftypes, i))), cdy_rt.primitives.list_range(0, len(names)))
        return check__Res(check__put_vars(t, check__zip_map(names, vars_, {})), st1)

def check__keep_constraint(name: str, fresh_var: core__CType) -> core__CType:
    c = core__constraint_of(name)
    if (c == ''):
        return fresh_var
    else:
        return core__TVar((check__tvar_name(fresh_var) + ':' + c))

def check__rigid_vars(t: core__CType, acc: tuple[str, ...]) -> tuple[str, ...]:
    _cdy_t552: object = t
    if isinstance(_cdy_t552, core__TVar):
        name = _cdy_t552.name
        if (check__is_flexible(name) or cdy_rt.primitives.list_contains(name, acc)):
            return acc
        else:
            return (acc + (name,))
    elif isinstance(_cdy_t552, core__TCon):
        args = _cdy_t552.args
        return cdy_rt.primitives.list_fold((lambda a, x: check__rigid_vars(x, a)), acc, args)
    else:
        assert isinstance(_cdy_t552, core__TFn)
        params = _cdy_t552.params
        ret = _cdy_t552.ret
        return check__rigid_vars(ret, cdy_rt.primitives.list_fold((lambda a, x: check__rigid_vars(x, a)), acc, params))

class check__Order(_cdy_NamedTuple):
    kinds: _cdy_Mapping[str, str]
    bodies: _cdy_Mapping[str, core__Expr]
    def __eq__(self, other: object) -> bool:
        return type(self) is type(other) and tuple.__eq__(self, other)
    def __ne__(self, other: object) -> bool:
        return not self == other
    def __hash__(self) -> int:
        return hash((type(self), tuple(self)))
cdy_rt.primitives.register_type(check__Order, 'Order', (), (('Map', 'String', 'String'), ('Map', 'String', 'core.Expr')))

def check__order_of(tops: tuple[core__Top, ...]) -> check__Order:
    def _cdy_t554(o: check__Order, top: core__Top) -> check__Order:
        _cdy_t553: object = top
        if isinstance(_cdy_t553, core__TDef):
            m = _cdy_t553.module
            name = _cdy_t553.name
            return o._replace(kinds=cdy_rt.primitives.map_set(o.kinds, core__global_key(m, name), 'def'))
        elif isinstance(_cdy_t553, core__TDefn):
            _cdy_m_908 = _cdy_t553.module
            _cdy_name_909 = _cdy_t553.name
            body = _cdy_t553.body
            key = core__global_key(_cdy_m_908, _cdy_name_909)
            return check__Order(cdy_rt.primitives.map_set(o.kinds, key, 'defn'), cdy_rt.primitives.map_set(o.bodies, key, body))
        else:
            return cdy_rt.primitives.list_fold((lambda o2, n: o2._replace(kinds=cdy_rt.primitives.map_set(o2.kinds, n, 'deft'))), o, check__defined_by(top))
    return cdy_rt.primitives.list_fold(_cdy_t554, check__Order({}, {}), tops)

def check__defined_by(top: core__Top) -> tuple[str, ...]:
    _cdy_t555: object = top
    if isinstance(_cdy_t555, core__TDeft):
        m = _cdy_t555.module
        name = _cdy_t555.name
        return (core__global_key(m, name),)
    elif isinstance(_cdy_t555, core__TDeftSum):
        _cdy_m_917 = _cdy_t555.module
        variants = _cdy_t555.variants
        return cdy_rt.primitives.list_map((lambda v: core__global_key(_cdy_m_917, v.name)), variants)
    elif isinstance(_cdy_t555, core__TDef):
        _cdy_m_920 = _cdy_t555.module
        _cdy_name_921 = _cdy_t555.name
        return (core__global_key(_cdy_m_920, _cdy_name_921),)
    elif isinstance(_cdy_t555, core__TDefn):
        _cdy_m_922 = _cdy_t555.module
        _cdy_name_923 = _cdy_t555.name
        return (core__global_key(_cdy_m_922, _cdy_name_923),)
    else:
        assert isinstance(_cdy_t555, core__TExpr)
        return ()

def check__check_order(tops: tuple[core__Top, ...], order: check__Order, start: _cdy_Mapping[str, bool]) -> tuple[str, ...]:
    def _cdy_t559(defined: _cdy_Mapping[str, bool], top: core__Top) -> tuple[_cdy_Mapping[str, bool], tuple[str, ...]]:
        _cdy_t558 = cdy_rt.primitives.list_fold((lambda d, n: cdy_rt.primitives.map_set(d, n, True)), defined, check__defined_by(top))
        _cdy_t557: object = top
        if isinstance(_cdy_t557, core__TDef):
            init = _cdy_t557.init
            _cdy_t556 = check__order_errors(init, order, defined)
        elif isinstance(_cdy_t557, core__TExpr):
            e = _cdy_t557.expr
            _cdy_t556 = check__order_errors(e, order, defined)
        else:
            _cdy_t556 = ()
        return (_cdy_t558, _cdy_t556)
    _cdy_t560 = cdy_rt.primitives.list_map_acc(_cdy_t559, start, tops)
    _defined = _cdy_t560[0]
    errors = _cdy_t560[1]
    return cdy_rt.primitives.list_concat(errors)

def check__order_errors(e: core__Expr, order: check__Order, defined: _cdy_Mapping[str, bool]) -> tuple[str, ...]:
    def _cdy_t562(u: tuple[str, form__Pos]) -> tuple[str, ...]:
        _cdy_t561 = u
        name = _cdy_t561[0]
        pos = _cdy_t561[1]
        reached = check__reach((name,), order, cdy_rt.primitives.map_from(((name, True),)))
        return cdy_rt.primitives.list_map((lambda n: (form__pos_text(pos) + check__used_early(n, name, order))), cdy_rt.primitives.list_filter((lambda n: (cdy_rt.primitives.map_has(order.kinds, n) and (not cdy_rt.primitives.map_has(defined, n)))), cdy_rt.primitives.map_keys(reached)))
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t562, check__uses(e, ())))

def check__used_early(n: str, name: str, order: check__Order) -> str:
    through = ('' if (n == name) else (', through ' + check__shown_name(name)))
    return (check__shown_name(n) + ' is used before its ' + cdy_rt.primitives.map_get(order.kinds, n, 'String') + through)

def check__reach(todo: tuple[str, ...], order: check__Order, seen: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    while True:
        if (len(todo) == 0):
            return seen
        else:
            found = check__reached_from(cdy_rt.primitives.at(todo, 0), order, seen)
            todo, seen = ((prelude__rest(todo) + found), check__mark_seen(seen, found))
            continue

def check__reached_from(name: str, order: check__Order, seen: _cdy_Mapping[str, bool]) -> tuple[str, ...]:
    if cdy_rt.primitives.map_has(order.bodies, name):
        _cdy_t565 = (lambda n: (not cdy_rt.primitives.map_has(seen, n)))
        def _cdy_t564(u: tuple[str, form__Pos]) -> str:
            _cdy_t563 = u
            n = _cdy_t563[0]
            _pos = _cdy_t563[1]
            return n
        return cdy_rt.primitives.list_filter(_cdy_t565, cdy_rt.primitives.list_map(_cdy_t564, check__uses(cdy_rt.primitives.map_get(order.bodies, name, 'String'), ())))
    else:
        return ()

def check__mark_seen(seen: _cdy_Mapping[str, bool], found: tuple[str, ...]) -> _cdy_Mapping[str, bool]:
    return cdy_rt.primitives.list_fold((lambda m, n: cdy_rt.primitives.map_set(m, n, True)), seen, found)

def check__uses(e: core__Expr, acc: tuple[tuple[str, form__Pos], ...]) -> tuple[tuple[str, form__Pos], ...]:
    _cdy_t566: object = e
    if isinstance(_cdy_t566, core__Global):
        m = _cdy_t566.module
        name = _cdy_t566.name
        pos = _cdy_t566.pos
        return (acc + ((core__global_key(m, name), pos),))
    elif isinstance(_cdy_t566, core__Call):
        callee = _cdy_t566.callee
        args = _cdy_t566.args
        return check__uses_all(args, check__uses(callee, acc))
    elif isinstance(_cdy_t566, core__If):
        test = _cdy_t566.test
        then = _cdy_t566.then
        other = _cdy_t566.other
        return check__uses(other, check__uses(then, check__uses(test, acc)))
    elif isinstance(_cdy_t566, core__Do):
        body = _cdy_t566.body
        return check__uses_all(body, acc)
    elif isinstance(_cdy_t566, core__Lambda):
        _cdy_body_974 = _cdy_t566.body
        return check__uses(_cdy_body_974, acc)
    elif isinstance(_cdy_t566, core__Tuple):
        items = _cdy_t566.items
        return check__uses_all(items, acc)
    elif isinstance(_cdy_t566, core__ListOf):
        _cdy_items_976 = _cdy_t566.items
        return check__uses_all(_cdy_items_976, acc)
    elif isinstance(_cdy_t566, core__Fmt):
        parts = _cdy_t566.parts
        def _cdy_t568(a: tuple[tuple[str, form__Pos], ...], p: core__FPart) -> tuple[tuple[str, form__Pos], ...]:
            _cdy_t567: object = p
            if isinstance(_cdy_t567, core__FHole):
                x = _cdy_t567.expr
                return check__uses(x, a)
            else:
                return a
        return cdy_rt.primitives.list_fold(_cdy_t568, acc, parts)
    elif isinstance(_cdy_t566, core__Field):
        obj = _cdy_t566.obj
        return check__uses(obj, acc)
    elif isinstance(_cdy_t566, core__Assoc):
        _cdy_obj_982 = _cdy_t566.obj
        fields = _cdy_t566.fields
        def _cdy_t570(f: tuple[str, core__Expr]) -> core__Expr:
            _cdy_t569 = f
            _name = _cdy_t569[0]
            v = _cdy_t569[1]
            return v
        return check__uses_all(cdy_rt.primitives.list_map(_cdy_t570, fields), check__uses(_cdy_obj_982, acc))
    elif isinstance(_cdy_t566, core__MatchE):
        subject = _cdy_t566.subject
        clauses = _cdy_t566.clauses
        default = _cdy_t566.default
        return check__uses_all(default, check__uses_all(cdy_rt.primitives.list_map((lambda c: c.body), clauses), check__uses(subject, acc)))
    else:
        return acc

def check__uses_all(es: tuple[core__Expr, ...], acc: tuple[tuple[str, form__Pos], ...]) -> tuple[tuple[str, form__Pos], ...]:
    return cdy_rt.primitives.list_fold((lambda a, x: check__uses(x, a)), acc, es)

def check__report(msg: str, ctx: check__Ctx, st: check__St) -> check__St:
    return st._replace(errors=(st.errors + ((form__pos_text(ctx.here) + msg),)))

def check__show(t: core__CType, subst: _cdy_Mapping[str, core__CType]) -> str:
    _cdy_t571: object = check__resolve_type(t, subst)
    if isinstance(_cdy_t571, core__TCon):
        name = _cdy_t571.name
        args = _cdy_t571.args
        if (len(args) == 0):
            return name
        else:
            return ('(' + name + ' ' + cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda a: check__show(a, subst)), args), ' ') + ')')
    elif isinstance(_cdy_t571, core__TFn):
        params = _cdy_t571.params
        ret = _cdy_t571.ret
        return ('(Fn (' + cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda p: check__show(p, subst)), params), ' ') + ') ' + check__show(ret, subst) + ')')
    else:
        assert isinstance(_cdy_t571, core__TVar)
        _cdy_name_1006 = _cdy_t571.name
        if (not check__is_flexible(_cdy_name_1006)):
            return _cdy_name_1006
        elif (core__constraint_of(_cdy_name_1006) != ''):
            return core__constraint_of(_cdy_name_1006)
        else:
            return ('t' + cdy_rt.primitives.substring(_cdy_name_1006, 1, len(_cdy_name_1006)))

def check__shown_name(key: str) -> str:
    parts = cdy_rt.primitives.split(key, '.')
    return cdy_rt.primitives.at(parts, cdy_rt.primitives.int_sub(len(parts), 1))

def math__abs[number: (int, float)](x: number) -> number:
    zero = (x - x)
    if (x == zero):
        return zero
    elif (not (cdy_rt.primitives.num_to_double(x) < 0.0)):
        return x
    elif (zero == zero):
        return (zero - x)
    else:
        return (x * x)

def math__min[comparable: (int, float, str)](a: comparable, b: comparable) -> comparable:
    if (b < a):
        return b
    else:
        return a

def math__max[comparable: (int, float, str)](a: comparable, b: comparable) -> comparable:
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
        _cdy_t572: object = interp__apply(cx, interp__global(cx, top, 'main'), (interp__VList(cdy_rt.primitives.list_map((lambda a: interp__VStr(a)), args)),))
        if isinstance(_cdy_t572, interp__VInt):
            n = _cdy_t572.n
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
    _cdy_t573: object = t
    if isinstance(_cdy_t573, core__TDeft):
        module = _cdy_t573.module
        name = _cdy_t573.name
        fields = _cdy_t573.fields
        return interp__define(cx, module, name, interp__constructor(module, name, fields))
    elif isinstance(_cdy_t573, core__TDeftSum):
        _cdy_module_17 = _cdy_t573.module
        variants = _cdy_t573.variants
        return cdy_rt.primitives.list_fold((lambda c, v: interp__define(c, _cdy_module_17, v.name, interp__constructor(_cdy_module_17, v.name, v.fields))), cx, variants)
    elif isinstance(_cdy_t573, core__TDef):
        _cdy_module_21 = _cdy_t573.module
        _cdy_name_22 = _cdy_t573.name
        init = _cdy_t573.init
        return interp__define(cx, _cdy_module_21, _cdy_name_22, interp__eval(cx, {}, init))
    elif isinstance(_cdy_t573, core__TDefn):
        _cdy_module_24 = _cdy_t573.module
        _cdy_name_25 = _cdy_t573.name
        params = _cdy_t573.params
        body = _cdy_t573.body
        ty = _cdy_t573.t
        return interp__define(cx, _cdy_module_24, _cdy_name_25, interp__VFn(params, body, {}, core__global_key(_cdy_module_24, _cdy_name_25), core__is_variadic(ty)))
    else:
        assert isinstance(_cdy_t573, core__TExpr)
        expr = _cdy_t573.expr
        interp__eval(cx, {}, expr)
        return cx

def interp__define(cx: interp__Ctx, module: str, name: str, v: interp__Value) -> interp__Ctx:
    return cx._replace(globals_=cdy_rt.primitives.map_set(cx.globals_, core__global_key(module, name), v))

def interp__constructor(module: str, name: str, fields: tuple[tuple[str, core__CType], ...]) -> interp__Value:
    def _cdy_t575(f: tuple[str, core__CType]) -> str:
        _cdy_t574 = f
        field = _cdy_t574[0]
        _t = _cdy_t574[1]
        return field
    return interp__VCtor(module, name, cdy_rt.primitives.list_map(_cdy_t575, fields))

def interp__global(cx: interp__Ctx, module: str, name: str) -> interp__Value:
    key = core__global_key(module, name)
    if cdy_rt.primitives.map_has(cx.globals_, key):
        return cdy_rt.primitives.map_get(cx.globals_, key, 'String')
    else:
        return cdy_rt.primitives.fail(('internal error: interp: ' + key + " isn't defined yet"))

def interp__eval(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], e: core__Expr) -> interp__Value:
    _cdy_t576: object = e
    if isinstance(_cdy_t576, core__Lit):
        form = _cdy_t576.form
        return interp__literal(form)
    elif isinstance(_cdy_t576, core__Local):
        id_ = _cdy_t576.id_
        return cdy_rt.primitives.map_get(env, id_, 'Int')
    elif isinstance(_cdy_t576, core__Global):
        module = _cdy_t576.module
        name = _cdy_t576.name
        return interp__global(cx, module, name)
    elif isinstance(_cdy_t576, core__Prim):
        _cdy_name_51 = _cdy_t576.name
        return interp__prim_value(_cdy_name_51)
    elif isinstance(_cdy_t576, core__Call):
        callee = _cdy_t576.callee
        args = _cdy_t576.args
        return interp__eval_call(cx, env, callee, args)
    elif isinstance(_cdy_t576, core__If):
        test = _cdy_t576.test
        then = _cdy_t576.then
        other = _cdy_t576.other
        if interp__truth(interp__eval(cx, env, test)):
            return interp__eval(cx, env, then)
        else:
            return interp__eval(cx, env, other)
    elif isinstance(_cdy_t576, core__Do):
        body = _cdy_t576.body
        vals = cdy_rt.primitives.list_map((lambda x: interp__eval(cx, env, x)), body)
        return cdy_rt.primitives.at(vals, cdy_rt.primitives.int_sub(len(vals), 1))
    elif isinstance(_cdy_t576, core__Lambda):
        params = _cdy_t576.params
        _cdy_body_61 = _cdy_t576.body
        return interp__VFn(params, _cdy_body_61, env, '', False)
    elif isinstance(_cdy_t576, core__Tuple):
        items = _cdy_t576.items
        return interp__VTup(cdy_rt.primitives.list_map((lambda x: interp__eval(cx, env, x)), items))
    elif isinstance(_cdy_t576, core__ListOf):
        _cdy_items_64 = _cdy_t576.items
        return interp__VList(cdy_rt.primitives.list_map((lambda x: interp__eval(cx, env, x)), _cdy_items_64))
    elif isinstance(_cdy_t576, core__Fmt):
        parts = _cdy_t576.parts
        return interp__VStr(cdy_rt.primitives.join(cdy_rt.primitives.list_map((lambda p: interp__part_text(cx, env, p)), parts), ''))
    elif isinstance(_cdy_t576, core__Field):
        obj = _cdy_t576.obj
        field = _cdy_t576.field
        return interp__field_of(interp__eval(cx, env, obj), field)
    elif isinstance(_cdy_t576, core__Assoc):
        _cdy_obj_70 = _cdy_t576.obj
        fields = _cdy_t576.fields
        def _cdy_t578(v: interp__Value, f: tuple[str, core__Expr]) -> interp__Value:
            _cdy_t577 = f
            _cdy_name_74 = _cdy_t577[0]
            x = _cdy_t577[1]
            return interp__with_field(v, _cdy_name_74, interp__eval(cx, env, x))
        return cdy_rt.primitives.list_fold(_cdy_t578, interp__eval(cx, env, _cdy_obj_70), fields)
    elif isinstance(_cdy_t576, core__MatchE):
        subject = _cdy_t576.subject
        clauses = _cdy_t576.clauses
        default = _cdy_t576.default
        return interp__eval_match(cx, env, interp__eval(cx, env, subject), clauses, default)
    else:
        assert isinstance(_cdy_t576, core__Temp)
        return cdy_rt.primitives.fail('internal error: interp: a Temp, which only lower makes')

def interp__eval_call(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], callee: core__Expr, args: tuple[core__Expr, ...]) -> interp__Value:
    if interp__is_prim(callee, 'and'):
        return interp__VBool(interp__all_true(cx, env, args, 0))
    elif interp__is_prim(callee, 'or'):
        return interp__VBool(interp__any_true(cx, env, args, 0))
    else:
        vals = cdy_rt.primitives.list_map((lambda a: interp__eval(cx, env, a)), args)
        _cdy_t579: object = callee
        if isinstance(_cdy_t579, core__Lambda):
            params = _cdy_t579.params
            body = _cdy_t579.body
            return interp__eval(cx, interp__bind_params(env, params, vals, False), body)
        else:
            return interp__apply(cx, interp__eval(cx, env, callee), vals)

def interp__is_prim(e: core__Expr, name: str) -> bool:
    _cdy_t580: object = e
    if isinstance(_cdy_t580, core__Prim):
        n = _cdy_t580.name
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
        _cdy_t581: object = f
        if isinstance(_cdy_t581, interp__VFn):
            params = _cdy_t581.params
            body = _cdy_t581.body
            env = _cdy_t581.env
            rest = _cdy_t581.rest
            _cdy_t582: object = interp__eval_tail(cx, interp__bind_params(env, params, args, rest), body)
            if isinstance(_cdy_t582, interp__Done):
                v = _cdy_t582.v
                return v
            else:
                assert isinstance(_cdy_t582, interp__Again)
                g = _cdy_t582.f
                more = _cdy_t582.args
                f, args = (g, more)
                continue
        elif isinstance(_cdy_t581, interp__VCtor):
            module = _cdy_t581.module
            name = _cdy_t581.name
            fields = _cdy_t581.fields
            return interp__VRec(module, name, cdy_rt.primitives.list_zip(fields, args))
        elif isinstance(_cdy_t581, interp__VPrim):
            key = _cdy_t581.key
            return interp__call_builtin(cx, key, args)
        else:
            return cdy_rt.primitives.fail("internal error: interp: a call of a value that isn't a function")

def interp__bind_params(env: _cdy_Mapping[int, interp__Value], params: tuple[core__Expr, ...], args: tuple[interp__Value, ...], rest: bool) -> _cdy_Mapping[int, interp__Value]:
    fixed = (cdy_rt.primitives.int_sub(len(params), 1) if rest else len(params))
    def _cdy_t584(m: _cdy_Mapping[int, interp__Value], pv: tuple[core__Expr, interp__Value]) -> _cdy_Mapping[int, interp__Value]:
        _cdy_t583 = pv
        p = _cdy_t583[0]
        v = _cdy_t583[1]
        return cdy_rt.primitives.map_set(m, interp__local_id(p), v)
    bound = cdy_rt.primitives.list_fold(_cdy_t584, env, cdy_rt.primitives.list_zip(cdy_rt.primitives.list_take(fixed, params), args))
    if rest:
        return cdy_rt.primitives.map_set(bound, interp__local_id(cdy_rt.primitives.at(params, fixed)), interp__VList(cdy_rt.primitives.list_drop(fixed, args)))
    else:
        return bound

def interp__local_id(e: core__Expr) -> int:
    _cdy_t585: object = e
    if isinstance(_cdy_t585, core__Local):
        id_ = _cdy_t585.id_
        return id_
    else:
        return cdy_rt.primitives.fail("internal error: interp: a parameter that isn't a Local")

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
    _cdy_t586: object = v
    if isinstance(_cdy_t586, interp__VBool):
        b = _cdy_t586.b
        return b
    else:
        return cdy_rt.primitives.fail("internal error: interp: a test that isn't a Bool")

def interp__literal(form: form__Form) -> interp__Value:
    _cdy_t587: object = form
    if isinstance(_cdy_t587, form__IntLit):
        n = _cdy_t587.val
        return interp__VInt(n)
    elif isinstance(_cdy_t587, form__LongLit):
        _cdy_n_134 = _cdy_t587.val
        return interp__VLong(_cdy_n_134)
    elif isinstance(_cdy_t587, form__ByteLit):
        _cdy_n_135 = _cdy_t587.val
        return interp__VByte(_cdy_n_135)
    elif isinstance(_cdy_t587, form__FloatLit):
        x = _cdy_t587.val
        return interp__VFloat(x)
    elif isinstance(_cdy_t587, form__DoubleLit):
        _cdy_x_137 = _cdy_t587.val
        return interp__VDouble(_cdy_x_137)
    elif isinstance(_cdy_t587, form__BoolLit):
        b = _cdy_t587.val
        return interp__VBool(b)
    elif isinstance(_cdy_t587, form__CharLit):
        c = _cdy_t587.val
        return interp__VChar(c)
    elif isinstance(_cdy_t587, form__Txt):
        s = _cdy_t587.val
        return interp__VStr(s)
    else:
        return cdy_rt.primitives.fail("internal error: interp: a literal that isn't one")

def interp__part_text(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], p: core__FPart) -> str:
    _cdy_t588: object = p
    if isinstance(_cdy_t588, core__FText):
        s = _cdy_t588.text
        return s
    else:
        assert isinstance(_cdy_t588, core__FHole)
        x = _cdy_t588.expr
        return interp__str_of(interp__call_builtin(cx, 'text', (interp__eval(cx, env, x),)))

def interp__field_of(v: interp__Value, field: str) -> interp__Value:
    _cdy_t589: object = v
    if isinstance(_cdy_t589, interp__VRec):
        fields = _cdy_t589.fields
        def _cdy_t591(f: tuple[str, interp__Value]) -> bool:
            _cdy_t590 = f
            name = _cdy_t590[0]
            _v = _cdy_t590[1]
            return (name == field)
        i = cdy_rt.primitives.list_find_index(_cdy_t591, fields)
        if (i < 0):
            return cdy_rt.primitives.fail(('internal error: interp: no field ' + field))
        else:
            _cdy_t592 = cdy_rt.primitives.at(fields, i)
            _name = _cdy_t592[0]
            x = _cdy_t592[1]
            return x
    else:
        return cdy_rt.primitives.fail(('internal error: interp: a field ' + field + " of a value that isn't a record"))

def interp__with_field(v: interp__Value, field: str, x: interp__Value) -> interp__Value:
    _cdy_t593: object = v
    if isinstance(_cdy_t593, interp__VRec):
        module = _cdy_t593.module
        name = _cdy_t593.name
        fields = _cdy_t593.fields
        def _cdy_t595(f: tuple[str, interp__Value]) -> tuple[str, interp__Value]:
            _cdy_t594 = f
            n = _cdy_t594[0]
            _v = _cdy_t594[1]
            if (n == field):
                return (n, x)
            else:
                return f
        return interp__VRec(module, name, cdy_rt.primitives.list_map(_cdy_t595, fields))
    else:
        return cdy_rt.primitives.fail(('internal error: interp: assoc ' + field + " on a value that isn't a record"))

def interp__eval_match(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], v: interp__Value, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...]) -> interp__Value:
    _cdy_t596 = interp__choose_clause(env, v, clauses, default)
    inner = _cdy_t596[0]
    body = _cdy_t596[1]
    return interp__eval(cx, inner, body)

def interp__choose_clause(env: _cdy_Mapping[int, interp__Value], v: interp__Value, clauses: tuple[core__Clause, ...], default: tuple[core__Expr, ...]) -> tuple[_cdy_Mapping[int, interp__Value], core__Expr]:
    i = cdy_rt.primitives.list_find_index((lambda _cdy_c_175: interp__pat_matches(_cdy_c_175.pat, v)), clauses)
    if (i >= 0):
        c = cdy_rt.primitives.at(clauses, i)
        return (interp__pat_bind(env, c.pat, v), c.body)
    elif (len(default) == 1):
        return (env, cdy_rt.primitives.at(default, 0))
    else:
        return cdy_rt.primitives.fail('internal error: interp: no clause matches')

def interp__pat_matches(p: core__Pat, v: interp__Value) -> bool:
    _cdy_t597: object = p
    if isinstance(_cdy_t597, core__PTup):
        items = _cdy_t597.items
        _cdy_t598: object = v
        if isinstance(_cdy_t598, interp__VTup):
            xs = _cdy_t598.items
            return interp__all_match(items, xs)
        else:
            return False
    elif isinstance(_cdy_t597, core__PLit):
        lit = _cdy_t597.lit
        _cdy_t599: object = lit
        if isinstance(_cdy_t599, core__Lit):
            form = _cdy_t599.form
            return interp__same_literal(interp__literal(form), v)
        else:
            return False
    elif isinstance(_cdy_t597, core__PCon):
        module = _cdy_t597.module
        name = _cdy_t597.name
        fields = _cdy_t597.fields
        args = _cdy_t597.args
        _cdy_t600: object = v
        if isinstance(_cdy_t600, interp__VRec):
            m = _cdy_t600.module
            n = _cdy_t600.name
            return ((m == module) and (n == name) and interp__all_match(args, cdy_rt.primitives.list_map((lambda f: interp__field_of(v, f)), fields)))
        else:
            return False
    else:
        return True

def interp__same_literal(lit: interp__Value, v: interp__Value) -> bool:
    _cdy_t601: object = lit
    if isinstance(_cdy_t601, interp__VInt):
        a = _cdy_t601.n
        _cdy_t602: object = v
        if isinstance(_cdy_t602, interp__VInt):
            b = _cdy_t602.n
            return (a == b)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VLong):
        _cdy_a_195 = _cdy_t601.n
        _cdy_t603: object = v
        if isinstance(_cdy_t603, interp__VLong):
            _cdy_b_196 = _cdy_t603.n
            return (_cdy_a_195 == _cdy_b_196)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VByte):
        _cdy_a_197 = _cdy_t601.n
        _cdy_t604: object = v
        if isinstance(_cdy_t604, interp__VByte):
            _cdy_b_198 = _cdy_t604.n
            return (_cdy_a_197 == _cdy_b_198)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VFloat):
        _cdy_a_199 = _cdy_t601.x
        _cdy_t605: object = v
        if isinstance(_cdy_t605, interp__VFloat):
            _cdy_b_200 = _cdy_t605.x
            return (_cdy_a_199 == _cdy_b_200)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VDouble):
        _cdy_a_201 = _cdy_t601.x
        _cdy_t606: object = v
        if isinstance(_cdy_t606, interp__VDouble):
            _cdy_b_202 = _cdy_t606.x
            return (_cdy_a_201 == _cdy_b_202)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VBool):
        _cdy_a_203 = _cdy_t601.b
        _cdy_t607: object = v
        if isinstance(_cdy_t607, interp__VBool):
            _cdy_b_204 = _cdy_t607.b
            return (_cdy_a_203 == _cdy_b_204)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VChar):
        _cdy_a_205 = _cdy_t601.c
        _cdy_t608: object = v
        if isinstance(_cdy_t608, interp__VChar):
            _cdy_b_206 = _cdy_t608.c
            return (_cdy_a_205 == _cdy_b_206)
        else:
            return False
    elif isinstance(_cdy_t601, interp__VStr):
        _cdy_a_207 = _cdy_t601.s
        _cdy_t609: object = v
        if isinstance(_cdy_t609, interp__VStr):
            _cdy_b_208 = _cdy_t609.s
            return (_cdy_a_207 == _cdy_b_208)
        else:
            return False
    else:
        return False

def interp__all_match(ps: tuple[core__Pat, ...], vs: tuple[interp__Value, ...]) -> bool:
    def _cdy_t611(pv: tuple[core__Pat, interp__Value]) -> bool:
        _cdy_t610 = pv
        p = _cdy_t610[0]
        v = _cdy_t610[1]
        return interp__pat_matches(p, v)
    return cdy_rt.primitives.list_all(_cdy_t611, cdy_rt.primitives.list_zip(ps, vs))

def interp__pat_bind(env: _cdy_Mapping[int, interp__Value], p: core__Pat, v: interp__Value) -> _cdy_Mapping[int, interp__Value]:
    _cdy_t612: object = p
    if isinstance(_cdy_t612, core__PBind):
        loc = _cdy_t612.local
        return cdy_rt.primitives.map_set(env, interp__local_id(loc), v)
    elif isinstance(_cdy_t612, core__PTup):
        items = _cdy_t612.items
        _cdy_t613: object = v
        if isinstance(_cdy_t613, interp__VTup):
            xs = _cdy_t613.items
            return interp__bind_all(env, items, xs)
        else:
            return env
    elif isinstance(_cdy_t612, core__PCon):
        fields = _cdy_t612.fields
        args = _cdy_t612.args
        return interp__bind_all(env, args, cdy_rt.primitives.list_map((lambda f: interp__field_of(v, f)), fields))
    else:
        return env

def interp__bind_all(env: _cdy_Mapping[int, interp__Value], ps: tuple[core__Pat, ...], vs: tuple[interp__Value, ...]) -> _cdy_Mapping[int, interp__Value]:
    def _cdy_t615(m: _cdy_Mapping[int, interp__Value], pv: tuple[core__Pat, interp__Value]) -> _cdy_Mapping[int, interp__Value]:
        _cdy_t614 = pv
        p = _cdy_t614[0]
        v = _cdy_t614[1]
        return interp__pat_bind(m, p, v)
    return cdy_rt.primitives.list_fold(_cdy_t615, env, cdy_rt.primitives.list_zip(ps, vs))

def interp__eval_tail(cx: interp__Ctx, env: _cdy_Mapping[int, interp__Value], e: core__Expr) -> interp__Tail:
    _cdy_t616: object = e
    if isinstance(_cdy_t616, core__Call):
        callee = _cdy_t616.callee
        args = _cdy_t616.args
        if (interp__is_prim(callee, 'and') or interp__is_prim(callee, 'or')):
            return interp__Done(interp__eval(cx, env, e))
        else:
            vals = cdy_rt.primitives.list_map((lambda a: interp__eval(cx, env, a)), args)
            _cdy_t617: object = callee
            if isinstance(_cdy_t617, core__Lambda):
                params = _cdy_t617.params
                body = _cdy_t617.body
                return interp__eval_tail(cx, interp__bind_params(env, params, vals, False), body)
            else:
                return interp__Again(interp__eval(cx, env, callee), vals)
    elif isinstance(_cdy_t616, core__If):
        test = _cdy_t616.test
        then = _cdy_t616.then
        other = _cdy_t616.other
        if interp__truth(interp__eval(cx, env, test)):
            return interp__eval_tail(cx, env, then)
        else:
            return interp__eval_tail(cx, env, other)
    elif isinstance(_cdy_t616, core__Do):
        _cdy_body_242 = _cdy_t616.body
        last = cdy_rt.primitives.int_sub(len(_cdy_body_242), 1)
        cdy_rt.primitives.list_map((lambda x: interp__eval(cx, env, x)), cdy_rt.primitives.list_take(last, _cdy_body_242))
        return interp__eval_tail(cx, env, cdy_rt.primitives.at(_cdy_body_242, last))
    elif isinstance(_cdy_t616, core__MatchE):
        subject = _cdy_t616.subject
        clauses = _cdy_t616.clauses
        default = _cdy_t616.default
        _cdy_t618 = interp__choose_clause(env, interp__eval(cx, env, subject), clauses, default)
        inner = _cdy_t618[0]
        _cdy_body_249 = _cdy_t618[1]
        return interp__eval_tail(cx, inner, _cdy_body_249)
    else:
        return interp__Done(interp__eval(cx, env, e))

def interp__int_of(v: interp__Value) -> int:
    _cdy_t619: object = v
    if isinstance(_cdy_t619, interp__VInt):
        n = _cdy_t619.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected an Int')

def interp__long_of(v: interp__Value) -> int:
    _cdy_t620: object = v
    if isinstance(_cdy_t620, interp__VLong):
        n = _cdy_t620.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Long')

def interp__byte_of(v: interp__Value) -> int:
    _cdy_t621: object = v
    if isinstance(_cdy_t621, interp__VByte):
        n = _cdy_t621.n
        return n
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Byte')

def interp__float_of(v: interp__Value) -> float:
    _cdy_t622: object = v
    if isinstance(_cdy_t622, interp__VFloat):
        x = _cdy_t622.x
        return x
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Float')

def interp__double_of(v: interp__Value) -> float:
    _cdy_t623: object = v
    if isinstance(_cdy_t623, interp__VDouble):
        x = _cdy_t623.x
        return x
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Double')

def interp__str_of(v: interp__Value) -> str:
    _cdy_t624: object = v
    if isinstance(_cdy_t624, interp__VStr):
        s = _cdy_t624.s
        return s
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a String')

def interp__char_of(v: interp__Value) -> str:
    _cdy_t625: object = v
    if isinstance(_cdy_t625, interp__VChar):
        c = _cdy_t625.c
        return c
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Char')

def interp__items_of(v: interp__Value) -> tuple[interp__Value, ...]:
    _cdy_t626: object = v
    if isinstance(_cdy_t626, interp__VList):
        xs = _cdy_t626.items
        return xs
    elif isinstance(_cdy_t626, interp__VTup):
        _cdy_xs_266 = _cdy_t626.items
        return _cdy_xs_266
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a List or a Tup')

def interp__map_of(v: interp__Value) -> _cdy_Mapping[interp__Value, interp__Value]:
    _cdy_t627: object = v
    if isinstance(_cdy_t627, interp__VMap):
        m = _cdy_t627.m
        return m
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a Map')

def interp__list_of(v: interp__Value) -> tuple[interp__Value, ...]:
    _cdy_t628: object = v
    if isinstance(_cdy_t628, interp__VList):
        xs = _cdy_t628.items
        return xs
    else:
        return cdy_rt.primitives.fail('internal error: interp: expected a List')

def interp_builtins__check_interp_builtins(builtins: _cdy_Mapping[str, core__Builtin]) -> None:
    declared = cdy_rt.primitives.list_filter((lambda key: interp_builtins__is_interpreted(cdy_rt.primitives.map_get(builtins, key, 'String'))), cdy_rt.primitives.map_keys(builtins))
    missing = cdy_rt.primitives.list_filter((lambda key: (not cdy_rt.primitives.map_has(interp_builtins__BUILTINS, key))), declared)
    extra = cdy_rt.primitives.list_filter((lambda key: (not cdy_rt.primitives.list_contains(key, declared))), cdy_rt.primitives.map_keys(interp_builtins__BUILTINS))
    none = cdy_rt.primitives.join(missing, ', ')
    stray = cdy_rt.primitives.join(extra, ', ')
    if (len(missing) > 0):
        cdy_rt.primitives.fail(('internal error: interp: no built-in for ' + none))
    elif (len(extra) > 0):
        cdy_rt.primitives.fail(('internal error: interp: a built-in nothing declares: ' + stray))

def interp_builtins__is_interpreted(b: core__Builtin) -> bool:
    _cdy_t629: object = b
    if isinstance(_cdy_t629, core__Typed):
        t = _cdy_t629.type_
        m = _cdy_t629.module
        return ((m != 'translator') and interp_builtins__is_function(t))
    else:
        return False

def interp_builtins__is_function(t: core__CType) -> bool:
    _cdy_t630: object = t
    if isinstance(_cdy_t630, core__TFn):
        return True
    else:
        return False

def interp_builtins__fold_num(op: str, args: tuple[interp__Value, ...]) -> interp__Value:
    def _cdy_t632(a: interp__Value, b: interp__Value) -> interp__Value:
        _cdy_t631: object = a
        if isinstance(_cdy_t631, interp__VInt):
            x = _cdy_t631.n
            return interp__VInt(interp_builtins__int_op(op, x, interp__int_of(b)))
        elif isinstance(_cdy_t631, interp__VLong):
            _cdy_x_18 = _cdy_t631.n
            return interp__VLong(interp_builtins__long_op(op, _cdy_x_18, interp__long_of(b)))
        elif isinstance(_cdy_t631, interp__VByte):
            _cdy_x_19 = _cdy_t631.n
            return interp__VByte(interp_builtins__byte_op(op, _cdy_x_19, interp__byte_of(b)))
        elif isinstance(_cdy_t631, interp__VFloat):
            _cdy_x_20 = _cdy_t631.x
            return interp__VFloat(interp_builtins__float_op(op, _cdy_x_20, interp__float_of(b)))
        elif isinstance(_cdy_t631, interp__VDouble):
            _cdy_x_21 = _cdy_t631.x
            return interp__VDouble(interp_builtins__double_op(op, _cdy_x_21, interp__double_of(b)))
        else:
            return cdy_rt.primitives.fail("internal error: interp: arithmetic on a value that isn't a number")
    return cdy_rt.primitives.list_fold(_cdy_t632, cdy_rt.primitives.at(args, 0), cdy_rt.primitives.list_drop(1, args))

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
    _cdy_t633: object = v
    if isinstance(_cdy_t633, interp__VInt):
        n = _cdy_t633.n
        return to_integer(cdy_rt.primitives.num_to_long(n))
    elif isinstance(_cdy_t633, interp__VLong):
        _cdy_n_41 = _cdy_t633.n
        return to_integer(_cdy_n_41)
    elif isinstance(_cdy_t633, interp__VByte):
        _cdy_n_42 = _cdy_t633.n
        return to_integer(cdy_rt.primitives.num_to_long(_cdy_n_42))
    elif isinstance(_cdy_t633, interp__VFloat):
        x = _cdy_t633.x
        return to_float(cdy_rt.primitives.num_to_double(x))
    elif isinstance(_cdy_t633, interp__VDouble):
        _cdy_x_44 = _cdy_t633.x
        return to_float(_cdy_x_44)
    else:
        return cdy_rt.primitives.fail("internal error: interp: a conversion of a value that isn't a number")

def interp_builtins__chain(ok: _cdy_Callable[[interp__Value, interp__Value], bool], args: tuple[interp__Value, ...]) -> bool:
    return cdy_rt.primitives.list_all((lambda i: ok(cdy_rt.primitives.at(args, i), cdy_rt.primitives.at(args, cdy_rt.primitives.int_add(i, 1)))), cdy_rt.primitives.list_range(0, cdy_rt.primitives.int_sub(len(args), 1)))

def interp_builtins__ordered(op: str, a: interp__Value, b: interp__Value) -> bool:
    _cdy_t634: object = a
    if isinstance(_cdy_t634, interp__VInt):
        x = _cdy_t634.n
        return interp_builtins__cmp(op, x, interp__int_of(b))
    elif isinstance(_cdy_t634, interp__VLong):
        _cdy_x_52 = _cdy_t634.n
        return interp_builtins__cmp(op, _cdy_x_52, interp__long_of(b))
    elif isinstance(_cdy_t634, interp__VByte):
        _cdy_x_53 = _cdy_t634.n
        return interp_builtins__cmp(op, _cdy_x_53, interp__byte_of(b))
    elif isinstance(_cdy_t634, interp__VFloat):
        _cdy_x_54 = _cdy_t634.x
        return interp_builtins__cmp(op, _cdy_x_54, interp__float_of(b))
    elif isinstance(_cdy_t634, interp__VDouble):
        _cdy_x_55 = _cdy_t634.x
        return interp_builtins__cmp(op, _cdy_x_55, interp__double_of(b))
    elif isinstance(_cdy_t634, interp__VStr):
        _cdy_x_56 = _cdy_t634.s
        return interp_builtins__cmp(op, _cdy_x_56, interp__str_of(b))
    elif isinstance(_cdy_t634, interp__VChar):
        _cdy_x_57 = _cdy_t634.c
        return interp_builtins__cmp(op, _cdy_x_57, interp__char_of(b))
    else:
        return cdy_rt.primitives.fail("internal error: interp: a comparison of values that aren't comparable")

def interp_builtins__cmp[comparable: (int, float, str)](op: str, x: comparable, y: comparable) -> bool:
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
    _cdy_t635: object = a
    if isinstance(_cdy_t635, interp__VDouble):
        x = _cdy_t635.x
        _cdy_t636: object = b
        if isinstance(_cdy_t636, interp__VDouble):
            y = _cdy_t636.x
            return (x == y)
        else:
            return False
    elif isinstance(_cdy_t635, interp__VFloat):
        _cdy_x_67 = _cdy_t635.x
        _cdy_t637: object = b
        if isinstance(_cdy_t637, interp__VFloat):
            _cdy_y_68 = _cdy_t637.x
            return (_cdy_x_67 == _cdy_y_68)
        else:
            return False
    else:
        return (a == b)

def interp_builtins__append(a: interp__Value, b: interp__Value) -> interp__Value:
    _cdy_t638: object = a
    if isinstance(_cdy_t638, interp__VStr):
        x = _cdy_t638.s
        return interp__VStr((x + interp__str_of(b)))
    elif isinstance(_cdy_t638, interp__VList):
        _cdy_x_72 = _cdy_t638.items
        return interp__VList((_cdy_x_72 + interp__list_of(b)))
    else:
        return cdy_rt.primitives.fail("internal error: interp: ++ on a value that isn't a string or a list")

def interp_builtins__show_value(v: interp__Value) -> str:
    _cdy_t639: object = v
    if isinstance(_cdy_t639, interp__VInt):
        n = _cdy_t639.n
        return str(n)
    elif isinstance(_cdy_t639, interp__VLong):
        _cdy_n_75 = _cdy_t639.n
        return cdy_rt.primitives.show(_cdy_n_75, 'Long')
    elif isinstance(_cdy_t639, interp__VByte):
        _cdy_n_76 = _cdy_t639.n
        return cdy_rt.primitives.show(_cdy_n_76, 'Byte')
    elif isinstance(_cdy_t639, interp__VFloat):
        x = _cdy_t639.x
        return cdy_rt.primitives.show(x, 'Float')
    elif isinstance(_cdy_t639, interp__VDouble):
        _cdy_x_78 = _cdy_t639.x
        return cdy_rt.primitives.show(_cdy_x_78, 'Double')
    elif isinstance(_cdy_t639, interp__VBool):
        b = _cdy_t639.b
        if b:
            return 'true'
        else:
            return 'false'
    elif isinstance(_cdy_t639, interp__VChar):
        c = _cdy_t639.c
        return ('\\' + c)
    elif isinstance(_cdy_t639, interp__VStr):
        s = _cdy_t639.s
        return interp_builtins__show_string(s)
    elif isinstance(_cdy_t639, interp__VUnit):
        return 'nil'
    elif isinstance(_cdy_t639, interp__VList):
        xs = _cdy_t639.items
        return interp_builtins__show_items('List', cdy_rt.primitives.list_map(interp_builtins__show_value, xs))
    elif isinstance(_cdy_t639, interp__VTup):
        _cdy_xs_83 = _cdy_t639.items
        return interp_builtins__show_items('Tup', cdy_rt.primitives.list_map(interp_builtins__show_value, _cdy_xs_83))
    elif isinstance(_cdy_t639, interp__VMap):
        m = _cdy_t639.m
        return interp_builtins__show_items('Map', cdy_rt.primitives.list_map((lambda k: ('(Tup ' + interp_builtins__show_value(k) + ' ' + interp_builtins__show_value(cdy_rt.primitives.map_get(m, k, 'interp.Value')) + ')')), cdy_rt.primitives.map_keys(m)))
    elif isinstance(_cdy_t639, interp__VRec):
        name = _cdy_t639.name
        fields = _cdy_t639.fields
        if (len(fields) == 0):
            return name
        else:
            def _cdy_t641(f: tuple[str, interp__Value]) -> str:
                _cdy_t640 = f
                _n = _cdy_t640[0]
                _cdy_x_90 = _cdy_t640[1]
                return interp_builtins__show_value(_cdy_x_90)
            return interp_builtins__show_items(name, cdy_rt.primitives.list_map(_cdy_t641, fields))
    else:
        return cdy_rt.primitives.fail("show: a function can't be shown")

def interp_builtins__text_value(v: interp__Value) -> str:
    _cdy_t642: object = v
    if isinstance(_cdy_t642, interp__VStr):
        s = _cdy_t642.s
        return s
    elif isinstance(_cdy_t642, interp__VChar):
        c = _cdy_t642.c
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
_cdy_t652 = ('+', (lambda _c, a: interp_builtins__fold_num('+', a)))
_cdy_t653 = ('-', (lambda _c, a: interp_builtins__fold_num('-', a)))
_cdy_t654 = ('*', (lambda _c, a: interp_builtins__fold_num('*', a)))
_cdy_t655 = ('/', (lambda _c, a: interp_builtins__fold_num('/', a)))
_cdy_t656 = ('quot', (lambda _c, a: interp_builtins__fold_num('quot', a)))
_cdy_t657 = ('mod', (lambda _c, a: interp_builtins__fold_num('mod', a)))
_cdy_t658 = ('to-int', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VInt(cdy_rt.primitives.num_to_int(n))), (lambda x: interp__VInt(cdy_rt.primitives.num_to_int(x))))))
_cdy_t659 = ('to-long', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VLong(n)), (lambda x: interp__VLong(cdy_rt.primitives.num_to_long(x))))))
_cdy_t660 = ('to-byte', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VByte(cdy_rt.primitives.num_to_byte(n))), (lambda x: interp__VByte(cdy_rt.primitives.num_to_byte(x))))))
_cdy_t661 = ('to-float', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VFloat(cdy_rt.primitives.num_to_float(n))), (lambda x: interp__VFloat(cdy_rt.primitives.num_to_float(x))))))
_cdy_t662 = ('to-double', (lambda _c, a: interp_builtins__convert(cdy_rt.primitives.at(a, 0), (lambda n: interp__VDouble(cdy_rt.primitives.num_to_double(n))), (lambda x: interp__VDouble(x)))))
_cdy_t663 = ('++', (lambda _c, a: cdy_rt.primitives.list_fold(interp_builtins__append, cdy_rt.primitives.at(a, 0), cdy_rt.primitives.list_drop(1, a))))
_cdy_t664 = ('=', (lambda _c, a: interp__VBool(interp_builtins__chain(interp_builtins__equal, a))))
_cdy_t665 = ('!=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: (not interp_builtins__equal(x, y))), a))))
_cdy_t666 = ('<', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('<', x, y)), a))))
_cdy_t667 = ('>', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('>', x, y)), a))))
_cdy_t668 = ('<=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('<=', x, y)), a))))
_cdy_t669 = ('>=', (lambda _c, a: interp__VBool(interp_builtins__chain((lambda x, y: interp_builtins__ordered('>=', x, y)), a))))
_cdy_t670 = ('and', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_all(interp__truth, a))))
_cdy_t671 = ('or', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_any(interp__truth, a))))
_cdy_t672 = ('not', (lambda _c, a: interp__VBool((not interp__truth(cdy_rt.primitives.at(a, 0))))))
def _cdy_t643(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    print(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t673 = ('put-line', _cdy_t643)
def _cdy_t644(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.put_err(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t674 = ('put-err', _cdy_t644)
_cdy_t675 = ('text', (lambda _c, a: interp__VStr(interp_builtins__text_value(cdy_rt.primitives.at(a, 0)))))
_cdy_t676 = ('show', (lambda _c, a: interp__VStr(interp_builtins__show_value(cdy_rt.primitives.at(a, 0)))))
_cdy_t677 = ('slurp', (lambda _c, a: interp__VStr(cdy_rt.primitives.slurp(interp__str_of(cdy_rt.primitives.at(a, 0))))))
def _cdy_t645(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.spit(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))
    return interp__VUnit()
_cdy_t678 = ('spit', _cdy_t645)
_cdy_t679 = ('file-exists', (lambda _c, a: interp__VBool(cdy_rt.primitives.file_exists(interp__str_of(cdy_rt.primitives.at(a, 0))))))
def _cdy_t646(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    cdy_rt.primitives.make_dirs(interp__str_of(cdy_rt.primitives.at(a, 0)))
    return interp__VUnit()
_cdy_t680 = ('make-dirs', _cdy_t646)
_cdy_t681 = ('path-stem', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_stem(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t682 = ('path-dir', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_dir(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t683 = ('path-join', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_join(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t684 = ('path-resolve', (lambda _c, a: interp__VStr(cdy_rt.primitives.path_resolve(interp__str_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t685 = ('len', (lambda _c, a: interp__VInt(len(interp__list_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t686 = ('at', (lambda _c, a: interp_builtins__list_at(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1))))
_cdy_t687 = ('slice', (lambda _c, a: interp_builtins__list_slice(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2))))
_cdy_t688 = ('map', (lambda c, a: interp__VList(cdy_rt.primitives.list_map((lambda x: c(cdy_rt.primitives.at(a, 0), (x,))), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t689 = ('filter', (lambda c, a: interp__VList(cdy_rt.primitives.list_filter((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t690 = ('fold', (lambda c, a: cdy_rt.primitives.list_fold((lambda acc, x: c(cdy_rt.primitives.at(a, 0), (acc, x))), cdy_rt.primitives.at(a, 1), interp__list_of(cdy_rt.primitives.at(a, 2)))))
def _cdy_t648(c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    _cdy_t647 = cdy_rt.primitives.list_map_acc((lambda _cdy_s_240, x: interp_builtins__pair_of(c(cdy_rt.primitives.at(a, 0), (_cdy_s_240, x)))), cdy_rt.primitives.at(a, 1), interp__list_of(cdy_rt.primitives.at(a, 2)))
    s = _cdy_t647[0]
    ys = _cdy_t647[1]
    return interp__VTup((s, interp__VList(ys)))
_cdy_t691 = ('map-acc', _cdy_t648)
_cdy_t692 = ('any', (lambda c, a: interp__VBool(cdy_rt.primitives.list_any((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t693 = ('all', (lambda c, a: interp__VBool(cdy_rt.primitives.list_all((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t694 = ('find-index', (lambda c, a: interp__VInt(cdy_rt.primitives.list_find_index((lambda x: interp_builtins__test(c, cdy_rt.primitives.at(a, 0), x)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t695 = ('reverse', (lambda _c, a: interp__VList(cdy_rt.primitives.list_reverse(interp__list_of(cdy_rt.primitives.at(a, 0))))))
_cdy_t696 = ('range', (lambda _c, a: interp__VList(cdy_rt.primitives.list_map((lambda n: interp__VInt(n)), cdy_rt.primitives.list_range(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__int_of(cdy_rt.primitives.at(a, 1)))))))
_cdy_t697 = ('take', (lambda _c, a: interp__VList(cdy_rt.primitives.list_take(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t698 = ('drop', (lambda _c, a: interp__VList(cdy_rt.primitives.list_drop(interp__int_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1))))))
_cdy_t699 = ('concat', (lambda _c, a: interp__VList(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(interp__list_of, interp__list_of(cdy_rt.primitives.at(a, 0)))))))
def _cdy_t651(_c: _cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], a: tuple[interp__Value, ...]) -> interp__Value:
    def _cdy_t650(p: tuple[interp__Value, interp__Value]) -> interp__Value:
        _cdy_t649 = p
        x = _cdy_t649[0]
        y = _cdy_t649[1]
        return interp__VTup((x, y))
    return interp__VList(cdy_rt.primitives.list_map(_cdy_t650, cdy_rt.primitives.list_zip(interp__list_of(cdy_rt.primitives.at(a, 0)), interp__list_of(cdy_rt.primitives.at(a, 1)))))
interp_builtins__BUILTINS: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]] = cdy_rt.primitives.map_from((_cdy_t652, _cdy_t653, _cdy_t654, _cdy_t655, _cdy_t656, _cdy_t657, _cdy_t658, _cdy_t659, _cdy_t660, _cdy_t661, _cdy_t662, _cdy_t663, _cdy_t664, _cdy_t665, _cdy_t666, _cdy_t667, _cdy_t668, _cdy_t669, _cdy_t670, _cdy_t671, _cdy_t672, _cdy_t673, _cdy_t674, _cdy_t675, _cdy_t676, _cdy_t677, _cdy_t678, _cdy_t679, _cdy_t680, _cdy_t681, _cdy_t682, _cdy_t683, _cdy_t684, _cdy_t685, _cdy_t686, _cdy_t687, _cdy_t688, _cdy_t689, _cdy_t690, _cdy_t691, _cdy_t692, _cdy_t693, _cdy_t694, _cdy_t695, _cdy_t696, _cdy_t697, _cdy_t698, _cdy_t699, ('zip', _cdy_t651), ('contains', (lambda _c, a: interp__VBool(cdy_rt.primitives.list_any((lambda y: (cdy_rt.primitives.at(a, 0) == y)), interp__list_of(cdy_rt.primitives.at(a, 1)))))), ('fail', (lambda _c, a: cdy_rt.primitives.fail(interp__str_of(cdy_rt.primitives.at(a, 0))))), ('math.sin', (lambda _c, a: interp__VDouble(math.sin(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('math.cos', (lambda _c, a: interp__VDouble(math.cos(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('math.tan', (lambda _c, a: interp__VDouble(math.tan(interp__double_of(cdy_rt.primitives.at(a, 0)))))), ('string.len', (lambda _c, a: interp__VInt(len(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.at', (lambda _c, a: interp_builtins__string_at(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1)))), ('string.slice', (lambda _c, a: interp_builtins__string_slice(cdy_rt.primitives.at(a, 0), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2)))), ('string.contains', (lambda _c, a: interp__VBool(cdy_rt.primitives.str_contains(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.starts-with', (lambda _c, a: interp__VBool(cdy_rt.primitives.starts_with(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.ends-with', (lambda _c, a: interp__VBool(cdy_rt.primitives.ends_with(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.split', (lambda _c, a: interp_builtins__strs(cdy_rt.primitives.split(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.join', (lambda _c, a: interp__VStr(cdy_rt.primitives.join(cdy_rt.primitives.list_map(interp__str_of, interp__list_of(cdy_rt.primitives.at(a, 0))), interp__str_of(cdy_rt.primitives.at(a, 1)))))), ('string.repeat', (lambda _c, a: interp__VStr(cdy_rt.primitives.repeat(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__int_of(cdy_rt.primitives.at(a, 1)))))), ('string.replace', (lambda _c, a: interp__VStr(cdy_rt.primitives.replace(interp__str_of(cdy_rt.primitives.at(a, 0)), interp__str_of(cdy_rt.primitives.at(a, 1)), interp__str_of(cdy_rt.primitives.at(a, 2)))))), ('string.to-int', (lambda _c, a: interp__VInt(cdy_rt.primitives.to_int(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.to-long', (lambda _c, a: interp__VLong(cdy_rt.primitives.to_long(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.to-float', (lambda _c, a: interp__VDouble(cdy_rt.primitives.to_float(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.is-decimal', (lambda _c, a: interp__VBool(cdy_rt.primitives.is_decimal(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.code', (lambda _c, a: interp__VInt(cdy_rt.primitives.code(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.hex-char', (lambda _c, a: interp__VStr(cdy_rt.primitives.hex_char(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('string.is-space', (lambda _c, a: interp__VBool(cdy_rt.primitives.isspace(interp__str_of(cdy_rt.primitives.at(a, 0)))))), ('map.at', (lambda _c, a: interp_builtins__map_at(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1)))), ('map.has', (lambda _c, a: interp__VBool(cdy_rt.primitives.map_has(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1))))), ('map.set', (lambda _c, a: interp__VMap(cdy_rt.primitives.map_set(interp__map_of(cdy_rt.primitives.at(a, 0)), cdy_rt.primitives.at(a, 1), cdy_rt.primitives.at(a, 2))))), ('map.keys', (lambda _c, a: interp__VList(cdy_rt.primitives.map_keys(interp__map_of(cdy_rt.primitives.at(a, 0)))))), ('map.from', (lambda _c, a: interp__VMap(cdy_rt.primitives.map_from(cdy_rt.primitives.list_map(interp_builtins__pair_of, interp__list_of(cdy_rt.primitives.at(a, 0))))))), ('map.size', (lambda _c, a: interp__VInt(len(interp__map_of(cdy_rt.primitives.at(a, 0))))))))
interp_builtins__MACRO_BUILTINS: _cdy_Mapping[str, _cdy_Callable[[_cdy_Callable[[interp__Value, tuple[interp__Value, ...]], interp__Value], tuple[interp__Value, ...]], interp__Value]] = cdy_rt.primitives.map_set(interp_builtins__BUILTINS, 'translator.fresh-name', (lambda _c, a: interp__VStr(cdy_rt.primitives.fresh_name(interp__str_of(cdy_rt.primitives.at(a, 0))))))

def interp_macros__macro_runner(tops: tuple[core__Top, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
    cx = interp__load_tops(tops, interp_builtins__MACRO_BUILTINS)
    return (lambda key: (lambda args: interp_macros__value_form(interp__call_global(cx, key, (interp__VList(cdy_rt.primitives.list_map((lambda a: interp_macros__form_value('form', a)), args)),)))))

def interp_macros__pos_value(module: str, p: form__Pos) -> interp__Value:
    return interp__VRec(module, 'Pos', (('file', interp__VStr(p.file)), ('line', interp__VInt(p.line)), ('col', interp__VInt(p.col))))

def interp_macros__form_value(module: str, f: form__Form) -> interp__Value:
    at_pos: _cdy_Callable[[str, str, interp__Value], interp__Value] = (lambda _cdy_name_9, field, v: interp__VRec(module, _cdy_name_9, ((field, v), ('pos', interp_macros__pos_value(module, form__form_pos(f))))))
    _cdy_t700: object = f
    if isinstance(_cdy_t700, form__Sym):
        name = _cdy_t700.name
        return at_pos('Sym', 'name', interp__VStr(name))
    elif isinstance(_cdy_t700, form__Lst):
        items = _cdy_t700.items
        return at_pos('Lst', 'items', interp__VList(cdy_rt.primitives.list_map((lambda i: interp_macros__form_value(module, i)), items)))
    elif isinstance(_cdy_t700, form__Txt):
        s = _cdy_t700.val
        return at_pos('Txt', 'val', interp__VStr(s))
    elif isinstance(_cdy_t700, form__IntLit):
        n = _cdy_t700.val
        return at_pos('IntLit', 'val', interp__VInt(n))
    elif isinstance(_cdy_t700, form__LongLit):
        _cdy_n_18 = _cdy_t700.val
        return at_pos('LongLit', 'val', interp__VLong(_cdy_n_18))
    elif isinstance(_cdy_t700, form__ByteLit):
        _cdy_n_19 = _cdy_t700.val
        return at_pos('ByteLit', 'val', interp__VByte(_cdy_n_19))
    elif isinstance(_cdy_t700, form__FloatLit):
        x = _cdy_t700.val
        return at_pos('FloatLit', 'val', interp__VFloat(x))
    elif isinstance(_cdy_t700, form__DoubleLit):
        _cdy_x_21 = _cdy_t700.val
        return at_pos('DoubleLit', 'val', interp__VDouble(_cdy_x_21))
    elif isinstance(_cdy_t700, form__CharLit):
        c = _cdy_t700.val
        return at_pos('CharLit', 'val', interp__VChar(c))
    else:
        assert isinstance(_cdy_t700, form__BoolLit)
        b = _cdy_t700.val
        return at_pos('BoolLit', 'val', interp__VBool(b))

def interp_macros__value_pos(v: interp__Value) -> form__Pos:
    return form__Pos(interp__str_of(interp__field_of(v, 'file')), interp__int_of(interp__field_of(v, 'line')), interp__int_of(interp__field_of(v, 'col')))

def interp_macros__value_form(v: interp__Value) -> form__Form:
    _cdy_t701: object = v
    if isinstance(_cdy_t701, interp__VRec):
        name = _cdy_t701.name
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
    _cdy_t704 = (lambda k: (k != ''))
    def _cdy_t703(p: tuple[str, str]) -> str:
        _cdy_t702 = p
        i = _cdy_t702[0]
        k = _cdy_t702[1]
        if (i == info):
            return k
        else:
            return ''
    return prelude__with_default('', prelude__find(_cdy_t704, cdy_rt.primitives.list_map(_cdy_t703, spec_runner__PAIRS)))

def spec_runner__examples(text: str, name: str) -> tuple[spec_runner__Example, ...]:
    all_ = spec_runner__blocks(text)
    _cdy_t705 = cdy_rt.primitives.list_fold((lambda acc, b: spec_runner__example_step(acc, b, name)), (spec_runner__NO_EXAMPLES, spec_runner__NO_BLOCK), all_)
    found = _cdy_t705[0]
    pending = _cdy_t705[1]
    _cdy_t706 = pending
    if isinstance(_cdy_t706, prelude__Some):
        p: spec_runner__Block = _cdy_t706.v
        return cdy_rt.primitives.fail((name + ':' + str(p.line) + ': ' + p.info + ' at the end, with no expect'))
    elif isinstance(_cdy_t706, prelude__None):
        return found
spec_runner__NO_EXAMPLES: tuple[spec_runner__Example, ...] = ()
spec_runner__NO_BLOCK: prelude__Maybe[spec_runner__Block] = prelude__None()

def spec_runner__example_step(acc: tuple[tuple[spec_runner__Example, ...], prelude__Maybe[spec_runner__Block]], b: spec_runner__Block, name: str) -> tuple[tuple[spec_runner__Example, ...], prelude__Maybe[spec_runner__Block]]:
    _cdy_t707 = acc
    found = _cdy_t707[0]
    pending = _cdy_t707[1]
    info = b.info
    _cdy_t708 = pending
    if isinstance(_cdy_t708, prelude__Some):
        p: spec_runner__Block = _cdy_t708.v
        kind = spec_runner__pair_kind(p.info)
        want = ('expect' if (kind == 'run') else ('expect-' + kind))
        if (info != want):
            return cdy_rt.primitives.fail((name + ':' + str(p.line) + ': ' + p.info + ' needs ' + want + ' after it'))
        else:
            expected = (b.text if (kind == 'run') else string__trim(b.text))
            return ((found + (spec_runner__Example(kind, p.text, expected, p.line),)), prelude__None())
    elif isinstance(_cdy_t708, prelude__None):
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
        _cdy_t709 = translator__catch_panic((lambda _: r.translate(source)))
        if isinstance(_cdy_t709, prelude__Ok):
            return prelude__None()
        elif isinstance(_cdy_t709, prelude__Err):
            msg: str = _cdy_t709.err
            return prelude__Some(("the setup doesn't translate: " + msg))

def spec_runner__run_on(r: spec_runner__Runner, source: str) -> tuple[prelude__Result[int, str], str]:
    return cdy_rt.primitives.capture_output((lambda _: translator__catch_panic((lambda _cdy___94: r.interpret(source)))))

def spec_runner__check_run(done: tuple[prelude__Result[int, str], str], expected: str) -> prelude__Maybe[str]:
    _cdy_t710 = done
    result = _cdy_t710[0]
    out = _cdy_t710[1]
    _cdy_t711 = result
    if isinstance(_cdy_t711, prelude__Err):
        msg: str = _cdy_t711.err
        return prelude__Some(('it panicked: candy: ' + msg))
    elif isinstance(_cdy_t711, prelude__Ok):
        status: int = _cdy_t711.v
        if (status != 0):
            return prelude__Some(('its status was ' + str(status)))
        elif (out != expected):
            return prelude__Some(('its output was:\n' + out + 'expected:\n' + expected))
        else:
            return prelude__None()

def spec_runner__check_panic(done: tuple[prelude__Result[int, str], str], expected: str) -> prelude__Maybe[str]:
    _cdy_t712 = done
    result = _cdy_t712[0]
    _out = _cdy_t712[1]
    _cdy_t713 = result
    if isinstance(_cdy_t713, prelude__Ok):
        return prelude__Some(("it didn't panic; expected: " + expected))
    elif isinstance(_cdy_t713, prelude__Err):
        msg: str = _cdy_t713.err
        if cdy_rt.primitives.str_contains(expected, ('candy: ' + msg)):
            return prelude__None()
        else:
            return prelude__Some(('it panicked with: candy: ' + msg + '\nexpected: ' + expected))

def spec_runner__check_error(result: prelude__Result[str, str], expected: str) -> prelude__Maybe[str]:
    _cdy_t714 = result
    if isinstance(_cdy_t714, prelude__Ok):
        return prelude__Some(('it translated; expected: ' + expected))
    elif isinstance(_cdy_t714, prelude__Err):
        msg: str = _cdy_t714.err
        if cdy_rt.primitives.str_contains(expected, msg):
            return prelude__None()
        else:
            return prelude__Some(('its error was: ' + msg + '\nexpected: ' + expected))

def spec_runner__check_text(r: spec_runner__Runner, text: str, name: str) -> tuple[int, tuple[str, ...]]:
    _cdy_t715 = translator__catch_panic((lambda _: spec_runner__examples(text, name)))
    if isinstance(_cdy_t715, prelude__Err):
        msg: str = _cdy_t715.err
        return (0, (msg,))
    elif isinstance(_cdy_t715, prelude__Ok):
        exs: tuple[spec_runner__Example, ...] = _cdy_t715.v
        return (len(exs), cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda ex: spec_runner__failure_lines(name, ex, spec_runner__check_example(r, ex))), exs)))

def spec_runner__failure_lines(name: str, ex: spec_runner__Example, found: prelude__Maybe[str]) -> tuple[str, ...]:
    _cdy_t716 = found
    if isinstance(_cdy_t716, prelude__None):
        return ()
    elif isinstance(_cdy_t716, prelude__Some):
        what: str = _cdy_t716.v
        indented = cdy_rt.primitives.join(cdy_rt.primitives.split(what, '\n'), '\n    ')
        return ((name + ':' + str(ex.line) + ': ' + ex.kind + ': ' + indented),)

def spec_runner__check_file(r: spec_runner__Runner, _cdy_path_122: str) -> tuple[int, tuple[str, ...]]:
    return spec_runner__check_text(r, cdy_rt.primitives.slurp(_cdy_path_122), (cdy_rt.primitives.path_stem(_cdy_path_122) + '.md'))

def spec_runner__run_files(r: spec_runner__Runner, paths: tuple[str, ...]) -> int:
    checked = cdy_rt.primitives.list_map((lambda p: spec_runner__check_file(r, p)), paths)
    def _cdy_t718(n: int, c: tuple[int, tuple[str, ...]]) -> int:
        _cdy_t717 = c
        k = _cdy_t717[0]
        return cdy_rt.primitives.int_add(n, k)
    count = cdy_rt.primitives.list_fold(_cdy_t718, 0, checked)
    def _cdy_t720(c: tuple[int, tuple[str, ...]]) -> tuple[str, ...]:
        _cdy_t719 = c
        _k = _cdy_t719[0]
        fs = _cdy_t719[1]
        return fs
    failed = cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t720, checked))
    if (len(failed) > 0):
        print(cdy_rt.primitives.join(failed, '\n'))
    print(('spec: ' + str(len(paths)) + ' files, ' + str(count) + ' examples, ' + str(len(failed)) + ' failed'))
    if (len(failed) == 0):
        return 0
    else:
        return 1

def translate_ready(ready: tuple[expand__Ready, ...], parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]], builtins: _cdy_Mapping[str, core__Builtin]) -> str:
    return python_of(check__type_check(program_tops(ready, parse, builtins), builtins), top_stem(ready))

def top_stem(ready: tuple[expand__Ready, ...]) -> str:
    return cdy_rt.primitives.at(ready, cdy_rt.primitives.int_sub(len(ready), 1)).module.stem

def expander(builtins: _cdy_Mapping[str, core__Builtin]) -> expand__Expander:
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

def macro_base(builtins: _cdy_Mapping[str, core__Builtin]) -> MacroBase:
    prelude_path = include__library_path('prelude.cdy')
    prelude_forms = read__read_source(prelude_path, cdy_rt.primitives.slurp(prelude_path))
    prelude_exports = core__module_exports(prelude_forms, 'prelude')
    translator = declaration_exports('translator')
    form_path = include__library_path('form.cdy')
    form_forms = cdy_rt.primitives.list_filter((lambda f: (not include__is_import(f))), read__read_source(form_path, cdy_rt.primitives.slurp(form_path)))
    form_exports = core__module_exports(form_forms, 'form')
    return MacroBase(macro_imports(form_exports, translator), (expand__Loaded(cdy_rt.primitives.path_resolve(prelude_path), prelude_exports, core__analyse_module(prelude_forms, prelude_exports, (), {}, builtins, read__read_hole, {}, False, '')), expand__Loaded(cdy_rt.primitives.path_resolve(form_path), form_exports, core__analyse_module(form_forms, form_exports, (core__Import(prelude_exports, form__NOWHERE, prelude__None()), core__Import(translator, form__NOWHERE, prelude__None())), {}, builtins, read__read_hole, {}, False, ''))))

def declaration_exports(name: str) -> core__Exports:
    _cdy_path_16 = include__library_path((name + '.cdy'))
    return core__declared_exports(read__read_source(_cdy_path_16, cdy_rt.primitives.slurp(_cdy_path_16)), name)

def macro_imports(form: core__Exports, translator: core__Exports) -> tuple[core__Import, ...]:
    return (core__Import(form, form__NOWHERE, prelude__None()), core__Import(translator, form__NOWHERE, prelude__None()), core__Import(declaration_exports('string'), form__NOWHERE, prelude__Some(())))

def load_macro_file(builtins: _cdy_Mapping[str, core__Builtin], base: MacroBase) -> _cdy_Callable[[str, expand__Expander, tuple[str, ...]], tuple[expand__MacroFile, expand__Expander]]:
    def _cdy_t721(_cdy_path_21: str, ex: expand__Expander, loading: tuple[str, ...]) -> tuple[expand__MacroFile, expand__Expander]:
        key = cdy_rt.primitives.path_resolve(_cdy_path_21)
        base_seen = keys_seen(base.modules, {})
        p = expand__run_module(key, read__read_source(_cdy_path_21, cdy_rt.primitives.slurp(_cdy_path_21)), cdy_rt.primitives.path_dir(_cdy_path_21), (), True, loading, expand__Reading((), base_seen, ex))
        ready = p.r.done
        ex2 = p.r.ex
        builtins_checked = expand__unique_names(p.defs, builtins, {})
        forms = (p.kept + expand__macro_program(p.defs, builtins))
        files = p.imported.files
        deps = add_loaded(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.modules), files)), ())
        by_key = loaded_exports((base.modules + deps), exports_by_key(ready))
        stem = cdy_rt.primitives.path_stem(_cdy_path_21)
        exports = core__module_exports(forms, stem)
        macros = p.macros
        imports = p.imports
        own_imports = (imported(imports, by_key) + implicit_imports(base, imports, by_key) + file_imports(files))
        mine = (cdy_rt.primitives.list_map((lambda r: macro_module(r, base, by_key, builtins)), ready) + (expand__Loaded(key, exports, core__analyse_module(forms, exports, own_imports, {}, builtins, (lambda text, where: expand__expand_all(read__read_hole(text, where), macros)), macros, True, stem)),))
        all_ = add_loaded(mine, deps)
        run = load_macro_tops(builtins, (base.modules + all_), ())
        return (expand__MacroFile(key, expand__macro_list(p.defs, (lambda name: run(core__global_key(stem, name)))), all_, module_uses(ready)), ex2)
    return _cdy_t721

def module_uses(ready: tuple[expand__Ready, ...]) -> tuple[tuple[str, str], ...]:
    def _cdy_t722(r: expand__Ready) -> tuple[str, str]:
        m = r.module
        return (m.stem, m.path)
    return cdy_rt.primitives.list_map(_cdy_t722, ready)

def keys_seen(loaded: tuple[expand__Loaded, ...], start: _cdy_Mapping[str, bool]) -> _cdy_Mapping[str, bool]:
    return cdy_rt.primitives.list_fold((lambda m, l: cdy_rt.primitives.map_set(m, l.key, True)), start, loaded)

def macro_module(r: expand__Ready, base: MacroBase, by_key: _cdy_Mapping[str, core__Exports], builtins: _cdy_Mapping[str, core__Builtin]) -> expand__Loaded:
    m = r.module
    macros = r.macros
    return expand__Loaded(m.key, r.exports, core__analyse_module(r.forms, r.exports, (imported(m.imports, by_key) + implicit_imports(base, m.imports, by_key)), {}, builtins, (lambda text, where: expand__expand_all(read__read_hole(text, where), macros)), macros, True, ''))

def load_own_macros(builtins: _cdy_Mapping[str, core__Builtin], base: MacroBase) -> _cdy_Callable[[tuple[form__Form, ...], tuple[expand__MacroFile, ...]], _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]]:
    def _cdy_t723(forms: tuple[form__Form, ...], files: tuple[expand__MacroFile, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
        deps = add_loaded(cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda f: f.modules), files)), ())
        prelude = cdy_rt.primitives.at(base.modules, 0).exports
        imports = ((core__Import(prelude, form__NOWHERE, prelude__None()),) + base.imports + file_imports(files))
        return load_macro_tops(builtins, (base.modules + deps), core__analyse_module(forms, core__module_exports(forms, ''), imports, {}, builtins, read__read_hole, {}, True, ''))
    return _cdy_t723

def load_macro_tops(builtins: _cdy_Mapping[str, core__Builtin], loaded: tuple[expand__Loaded, ...], tops: tuple[core__Top, ...]) -> _cdy_Callable[[str], _cdy_Callable[[tuple[form__Form, ...]], form__Form]]:
    return interp_macros__macro_runner(check__type_check((cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map((lambda l: l.tops), loaded)) + tops), builtins))

def add_loaded(loaded: tuple[expand__Loaded, ...], start: tuple[expand__Loaded, ...]) -> tuple[expand__Loaded, ...]:
    def _cdy_t724(acc: tuple[expand__Loaded, ...], l: expand__Loaded) -> tuple[expand__Loaded, ...]:
        if cdy_rt.primitives.list_any((lambda m: (m.key == l.key)), acc):
            return acc
        else:
            return (acc + (l,))
    return cdy_rt.primitives.list_fold(_cdy_t724, start, loaded)

def loaded_exports(loaded: tuple[expand__Loaded, ...], start: _cdy_Mapping[str, core__Exports]) -> _cdy_Mapping[str, core__Exports]:
    return cdy_rt.primitives.list_fold((lambda m, l: cdy_rt.primitives.map_set(m, l.key, l.exports)), start, loaded)

def implicit_imports(base: MacroBase, imps: tuple[include__Imp, ...], by_key: _cdy_Mapping[str, core__Exports]) -> tuple[core__Import, ...]:
    stems = cdy_rt.primitives.list_map((lambda imp: cdy_rt.primitives.map_get(by_key, imp.key, 'String').stem), imps)
    return cdy_rt.primitives.list_filter((lambda i: (not cdy_rt.primitives.list_contains(i.exports.stem, stems))), base.imports)

def file_imports(files: tuple[expand__MacroFile, ...]) -> tuple[core__Import, ...]:
    def _cdy_t725(f: expand__MacroFile) -> core__Import:
        modules = f.modules
        return core__Import(cdy_rt.primitives.at(modules, cdy_rt.primitives.int_sub(len(modules), 1)).exports, form__NOWHERE, prelude__None())
    return cdy_rt.primitives.list_map(_cdy_t725, files)

def program_tops(ready: tuple[expand__Ready, ...], parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]], builtins: _cdy_Mapping[str, core__Builtin]) -> tuple[core__Top, ...]:
    return analyse_modules(ready, exports_by_key(ready), core__elsewhere_names(exports_of(ready)), builtins, parse)

def exports_by_key(ready: tuple[expand__Ready, ...]) -> _cdy_Mapping[str, core__Exports]:
    return cdy_rt.primitives.list_fold((lambda m, r: cdy_rt.primitives.map_set(m, r.module.key, r.exports)), {}, ready)

def exports_of(ready: tuple[expand__Ready, ...]) -> tuple[core__Exports, ...]:
    return cdy_rt.primitives.list_map((lambda r: r.exports), ready)

def analyse_modules(ready: tuple[expand__Ready, ...], by_key: _cdy_Mapping[str, core__Exports], elsewhere: _cdy_Mapping[str, str], builtins: _cdy_Mapping[str, core__Builtin], parse: _cdy_Callable[[str, form__Pos], tuple[form__Form, ...]]) -> tuple[core__Top, ...]:
    def _cdy_t726(r: expand__Ready) -> tuple[core__Top, ...]:
        macros = r.macros
        return core__analyse_module(r.forms, r.exports, imported(r.module.imports, by_key), elsewhere, builtins, (lambda text, where: expand__expand_all(parse(text, where), macros)), macros, False, '')
    return cdy_rt.primitives.list_concat(cdy_rt.primitives.list_map(_cdy_t726, ready))

def imported(imps: tuple[include__Imp, ...], by_key: _cdy_Mapping[str, core__Exports]) -> tuple[core__Import, ...]:
    return cdy_rt.primitives.list_map((lambda imp: core__Import(cdy_rt.primitives.map_get(by_key, imp.key, 'String'), imp.pos, imp.only)), imps)

def load_macro_code(_cdy_path_112: str) -> None:
    ex = expander(expand__library_builtins(None))
    _file = ex.load_file(_cdy_path_112, ex, ())

def python_of(tops: tuple[core__Top, ...], top: str) -> str:
    stmts = lower__lower_program(tops, 0)
    globals_ = emit__global_names(tops, emit__Env({}, {}, {}, emit__generic_variants(tops), cdy_rt.spelling.SPELLINGS, {}, emit__deft_field_types(tops), top, emit__numeric_functions(tops)))
    env = emit__bind_locals(emit__bound_locals(stmts, ()), globals_)
    return (emit__HEADER + emit__emit_imports(emit__PY_IMPORTS) + '\ncdy_rt.primitives.stop_on_panic()\n' + emit__emit_stmts(stmts, 0, env) + (emit__emit_main(env) if core__has_main(tops, top) else ''))

def translate_text(text: str) -> str:
    builtins = expand__library_builtins(None)
    _cdy_t727 = expand__read_text(text, expander(builtins))
    ready = _cdy_t727[0]
    _ex = _cdy_t727[1]
    return translate_ready(ready, read__read_hole, builtins)

def translate_file(_cdy_path_124: str) -> str:
    builtins = expand__library_builtins(None)
    _cdy_t728 = expand__read_program(_cdy_path_124, expander(builtins))
    ready = _cdy_t728[0]
    _ex = _cdy_t728[1]
    return translate_ready(ready, read__read_hole, builtins)

def interpret_file(_cdy_path_128: str, args: tuple[str, ...]) -> int:
    builtins = expand__library_builtins(None)
    _cdy_t729 = expand__read_program(_cdy_path_128, expander(builtins))
    ready = _cdy_t729[0]
    _ex = _cdy_t729[1]
    return interpret_ready(ready, args, builtins)

def interpret_text(text: str, args: tuple[str, ...]) -> int:
    builtins = expand__library_builtins(None)
    _cdy_t730 = expand__read_text(text, expander(builtins))
    ready = _cdy_t730[0]
    _ex = _cdy_t730[1]
    return interpret_ready(ready, args, builtins)

def interpret_ready(ready: tuple[expand__Ready, ...], args: tuple[str, ...], builtins: _cdy_Mapping[str, core__Builtin]) -> int:
    interp_builtins__check_interp_builtins(builtins)
    return interp__interpret(check__type_check(program_tops(ready, read__read_hole, builtins), builtins), top_stem(ready), args, interp_builtins__BUILTINS)
USAGE: str = 'usage: cdy_translator.py FILE.cdy [OUT.py] | --interpret FILE.cdy [ARG ...] | --spec FILE.md ...'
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
    elif ((len(args) == 0) or (len(args) > 2)):
        cdy_rt.primitives.put_err(USAGE)
        return 2
    else:
        src = cdy_rt.primitives.at(args, 0)
        out = (cdy_rt.primitives.at(args, 1) if (len(args) == 2) else cdy_rt.primitives.path_join('output', (cdy_rt.primitives.path_stem(src) + '.py')))
        python = translate_file(src)
        cdy_rt.primitives.make_dirs(cdy_rt.primitives.path_dir(out))
        cdy_rt.primitives.spit(out, python)
        cdy_rt.primitives.put_err(('candy: ' + src + ' -> ' + out))
        return 0


if __name__ == "__main__":
    cdy_rt.primitives.run_main(main)
