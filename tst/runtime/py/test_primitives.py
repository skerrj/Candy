"""Tests for the primitives in ``cdy_rt.primitives``."""

import math
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import NamedTuple

import pytest

from cdy_rt import primitives
from cdy_rt.primitives import (
    CandyFail,
    at,
    call_macro,
    capture_output,
    fail,
    file_exists,
    fresh_name,
    hex_char,
    is_decimal,
    join,
    list_filter,
    list_fold,
    list_map,
    list_map_acc,
    make_dirs,
    map_get,
    map_has,
    map_keys,
    map_set,
    module_dir,
    panic_hook,
    path_dir,
    path_join,
    path_resolve,
    path_stem,
    put_err,
    register_type,
    replace,
    restart_fresh_names,
    run_caught,
    run_main,
    show,
    show_any,
    slice_,
    slurp,
    spit,
    stop_on_panic,
    str_contains,
    text_any,
    to_float,
)


def test_collections() -> None:
    nums: tuple[int, ...] = (1, 2, 3, 4)
    assert at(nums, 1) == 2
    assert slice_(nums, 1, 3) == (2, 3)
    assert len(slice_(nums, 4, 4)) == 0
    assert slice_("candy", 1, 3) == "an"
    assert join(("a", "b"), ", ") == "a, b"
    assert str_contains("b", "abc") and not str_contains("abd", "abc")


@pytest.mark.parametrize(
    ("index", "message"),
    [
        (lambda: at((1, 2), -1), "at: index out of range: -1, for length 2"),
        (lambda: at((1, 2), 2), "at: index out of range: 2, for length 2"),
        (lambda: slice_("abc", 2, 4), "slice: index out of range: 2 to 4, for length 3"),
        (lambda: slice_("abc", 2, 1), "slice: index out of range: 2 to 1, for length 3"),
        (lambda: slice_("abc", -1, 2), "slice: index out of range: -1 to 2, for length 3"),
    ],
    ids=["at-negative", "at-past-end", "slice-past-end", "slice-backwards", "slice-negative"],
)
def test_bounds(index: Callable[[], object], message: str) -> None:
    with pytest.raises(CandyFail, match=re.escape(message)):
        index()


def test_strings() -> None:
    assert replace("a-a", "a", "b") == "b-a"
    assert to_float("-1.5") == -1.5
    assert is_decimal("09") and not is_decimal("") and not is_decimal("\u00b2")
    assert hex_char("0041") == "A"


def test_files(tmp_path: Path) -> None:
    out = tmp_path / "o.txt"
    spit(str(out), "hi")
    assert out.read_text(encoding="utf-8") == "hi"
    assert slurp(str(out)) == "hi"
    with pytest.raises(CandyFail, match="slurp: can't read o.txt"):
        slurp("o.txt")  # the given path only, not searched for
    assert file_exists(str(out)) and not file_exists(str(tmp_path))
    assert path_dir(path_join(str(tmp_path), "o.txt")) == str(tmp_path)
    assert path_resolve(path_join(str(tmp_path / "x"), "../o.txt")) == str(out.resolve())
    make_dirs(str(tmp_path / "a" / "b"))
    make_dirs(str(tmp_path / "a" / "b"))  # already there
    assert (tmp_path / "a" / "b").is_dir()
    assert path_stem("src/x/prog.cdy") == "prog"


def test_put_err_and_run_main(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    put_err("oops")
    assert capsys.readouterr().err == "oops\n"
    monkeypatch.setattr("sys.argv", ["prog", "a", "b"])
    with pytest.raises(SystemExit) as done:
        run_main(len)
    assert done.value.code == 2

    def failing(_: tuple[str, ...]) -> int:
        fail("no good")

    with pytest.raises(SystemExit) as done:
        run_main(failing)
    assert done.value.code == 1
    assert capsys.readouterr().err == "candy: no good\n"


def test_maps() -> None:
    m = map_set({"a": 1}, "b", 2)
    assert m == {"a": 1, "b": 2}
    assert map_get(m, "b") == 2
    assert map_has(m, "a") and not map_has(m, "c")
    assert map_keys(map_set(m, "a", 3)) == ("a", "b")


def test_fail() -> None:
    with pytest.raises(CandyFail, match="boom"):
        fail("boom")


def test_panic_hook(capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.excepthook", None)
    stop_on_panic()
    assert sys.excepthook is panic_hook
    panic_hook(CandyFail, CandyFail("boom"), None)
    panic_hook(RecursionError, RecursionError("maximum recursion depth exceeded"), None)
    assert capsys.readouterr().err == "candy: boom\ncandy: stack overflow\n"
    panic_hook(IndexError, IndexError("tuple index out of range"), None)  # a bug: Python's
    assert capsys.readouterr().err == "IndexError: tuple index out of range\n"
    monkeypatch.setenv("CANDY_TRACEBACK", "1")  # a panic's traceback kept, for debugging
    panic_hook(CandyFail, CandyFail("boom"), None)
    assert capsys.readouterr().err == "cdy_rt.primitives.CandyFail: boom\n"


def home() -> None:
    """Stands in for a translator function, for module_dir."""


def test_fresh_name() -> None:
    restart_fresh_names(None)
    assert (fresh_name("x"), fresh_name("tmp")) == ("x__1", "tmp__2")
    restart_fresh_names(None)
    assert fresh_name("x") == "x__1"


def test_run_caught() -> None:
    assert run_caught(lambda _: 5) == ((5,), "")

    def failing(_: None) -> int:
        fail("boom")

    assert run_caught(failing) == ((), "boom")

    def deep(n: int) -> int:
        return 0 if n == 0 else 1 + deep(n - 1)

    assert run_caught(lambda _: deep(10**6)) == ((), "stack overflow")
    items = (1,)
    with pytest.raises(IndexError):  # a bug, not a panic: not caught
        run_caught(lambda _: items[len(items) + 2])


def test_capture_output(capsys: pytest.CaptureFixture[str]) -> None:
    def writes(_: None) -> int:
        print("one")
        print("two")
        return 7

    assert capture_output(writes) == (7, "one\ntwo\n")
    assert capsys.readouterr().out == ""


def test_call_macro() -> None:
    assert call_macro(len, ("a", "b"), "here: ") == 2

    def failing(_: object) -> None:
        fail("no")

    with pytest.raises(CandyFail, match="^here: no$"):
        call_macro(failing, (), "here: ")
    with pytest.raises(CandyFail, match="^here: IndexError: "):
        call_macro(lambda args: args[3], (), "here: ")


def test_module_dir() -> None:
    assert module_dir(home) == str(Path(__file__).parent)


def test_list_functions() -> None:
    assert list_map(lambda n: n * 2, (1, 2, 3)) == (2, 4, 6)
    assert list_filter(lambda n: n % 2 == 1, (1, 2, 3)) == (1, 3)
    assert list_fold(lambda acc, s: acc + s, "", ("a", "b")) == "ab"
    assert list_map_acc(lambda n, s: (n + 1, f"{n}{s}"), 0, ("a", "b")) == (2, ("0a", "1b"))
    assert list_map_acc(lambda n, s: (n + 1, s), 5, ()) == (5, ())
    assert not list_map(str, ())


@pytest.mark.parametrize(
    ("value", "ty", "shown"),
    [
        (3, "Int", "3"),
        (3, "Long", "3l"),
        (3, "Byte", "3b"),
        (2.5, "Float", "2.5f"),
        (10.0, "Double", "10.0"),
        (False, "Bool", "false"),
        (None, "Unit", "nil"),
        ("a", "Char", "\\a"),
        ('say "hi"\\\n\x01', "String", '"say \\"hi\\"\\\\\\n\\u0001"'),
        ((1, 2), ("List", "Int"), "(List 1 2)"),
        ((), ("List", "Int"), "(List)"),
        ((1, "a"), ("Tup", "Int", "String"), '(Tup 1 "a")'),
        ({"k": 1}, ("Map", "String", "Int"), '(Map (Tup "k" 1))'),
    ],
)
def test_show(value: object, ty: str | tuple[str, ...], shown: str) -> None:
    assert show(value, ty) == shown


class Box(NamedTuple):
    """A record as a translated program writes one: ``(deft (Box a) ((item a)))``."""

    item: object


class Empty(NamedTuple):
    """A variant with no fields."""


def test_show_records() -> None:
    register_type(Box, "Box", ("a",), ("'a",))
    register_type(Empty, "Empty", (), ())
    assert show(Box(3), ("Box", "Long")) == "(Box 3l)"
    assert show(Box(Box(Empty())), ("Box", ("Box", "Empty"))) == "(Box (Box Empty))"
    assert show_any(Box("x")) == '(Box "x")'  # its type variable unknown: Any


def test_show_any() -> None:
    assert show_any((1, "a", True, None, 2.0, {"k": (3,)})) == (
        '(List 1 "a" true nil 2.0 (Map (Tup "k" (List 3))))'
    )
    assert text_any("text") == "text"
    assert text_any(("text",)) == '(List "text")'
    with pytest.raises(CandyFail, match="show: a function can't be shown"):
        show(len, "Fn")


def test_trigonometry_of_infinity() -> None:
    for f in (primitives.sin, primitives.cos, primitives.tan):
        assert math.isnan(f(math.inf)) and math.isnan(f(-math.inf)) and math.isnan(f(math.nan))
    assert primitives.sin(0.0) == 0.0 and primitives.cos(0.0) == 1.0
