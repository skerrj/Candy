"""The kernel's tree (``doc/hl_rqmt/kernel_tree.md``, the BYOT epic's first branch): the
kernel's sequence, ``seq``, and its nodes as the reader makes them, through T1."""

import re
import shutil
import subprocess
import sys
import tracemalloc
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from cdy_rt import kernel
from cdy_rt.primitives import CandyFail
from self_host import candy, copy_library, load, translate_with

ROOT = Path(__file__).resolve().parents[2]


def run(source: str, tmp_path: Path, name: str) -> subprocess.CompletedProcess[str]:
    """Write ``source`` to ``tmp_path/name.py`` and run it from the repository root."""
    path = tmp_path / f"{name}.py"
    path.write_text(source, encoding="utf-8")
    return subprocess.run(
        [sys.executable, str(path)], capture_output=True, text=True, check=False, cwd=ROOT
    )


SEQ_PROGRAM = """\
(import seq (Seq))
(sig xs (Seq Int))
(def xs (seq.from (List 3 1 4 1 5)))
(sig ys (seq.Seq String))
(def ys (seq.from (List "a" "b")))
(put (seq.len xs) (seq.at xs 2) (seq.len seq.empty))
(put (seq.to-list (seq.append xs (seq.from (List 9)))))
(put (seq.to-list (seq.slice xs 1 3)) (seq.to-list (seq.take 2 xs)) (seq.to-list (seq.drop 3 xs)))
(put (seq.to-list (seq.reverse xs)) (seq.to-list (seq.zip xs ys)))
(put (seq.to-list (seq.map (fn (x) (* x 2)) xs)) (seq.to-list (seq.filter (fn (x) (> x 2)) xs)))
(put (seq.fold + 0 xs)
  (let (((Tup s zs) (seq.map-acc (fn (s x) (Tup (+ s x) (* s x))) 0 (seq.from (List 1 2 3)))))
    (Tup s (seq.to-list zs))))
(put (seq.any (fn (x) (= x 4)) xs) (seq.all (fn (x) (> x 0)) xs) (seq.find-index (fn (x) (= x 1)) xs))
"""

SEQ_OUTPUT = """\
5 4 0
(List 3 1 4 1 5 9)
(List 1 4) (List 3 1) (List 1 5)
(List 5 1 4 1 3) (List (Tup 3 "a") (Tup 1 "b"))
(List 6 2 8 2 10) (List 3 4 5)
14 (Tup 6 (List 0 2 9))
true true 1
"""


def test_seq(t1: ModuleType, tmp_path: Path) -> None:
    """``seq``, the kernel's sequence (kernel_tree.md, step 1): each operation, its type
    written qualified and, imported by name, unqualified (a generic declared type)."""
    done = run(translate_with(t1, SEQ_PROGRAM), tmp_path, "seq")
    assert (done.returncode, done.stdout) == (0, SEQ_OUTPUT), done.stderr


NOTED = """\
;; the file's first form
(f ;; before x
   x
   ;;; before the close
   )
; between
42 ; after 42, before y
y
; the file's last comment
"""


def test_read_nodes_notes(t1: ModuleType) -> None:
    """The reader keeps the comments just before a node, and before a group's ``)``; those
    after the file's last node are dropped (kernel_tree.md, step 2; B300)."""
    nodes = candy(t1, "read.read-nodes")("", NOTED)
    notes, items, name = (candy(t1, f"node.{n}") for n in ("notes", "items", "name"))
    group, forty_two, y = nodes
    assert [notes(n) for n in nodes] == [
        ("the file's first form",),
        ("between",),
        ("after 42, before y",),
    ]
    assert [name(n) for n in items(group)] == ["f", "x"]
    assert [notes(n) for n in items(group)] == [(), ("before x",)]
    assert group.end_notes == ("before the close",)
    assert forty_two.val == 42 and name(y) == "y"


FRONT_END = ("read", "syntax", "include", "expand", "core", "cdyc")


def code_lines(path: Path) -> list[tuple[int, str]]:
    """``path``'s lines that aren't comments, their strings blanked."""
    return [
        (n, re.sub(r'"(?:[^"\\]|\\.)*"', '""', line))
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if not line.lstrip().startswith(";")
    ]


def test_front_end_reads_nodes() -> None:
    """The front end reads ``Node``s (kernel_tree.md, step 3): no ``Form`` in its code but
    macro code's, at the bridge (a macro's function) and in Core's ``Lit``, both written
    ``form.Form``; no ``List`` of nodes."""
    found = [
        f"{name}.cdy:{n}: {line.strip()}"
        for name in FRONT_END
        for n, line in code_lines(ROOT / "src" / "cdy" / f"{name}.cdy")
        if re.search(r"(?<![\w.])Form\b|\(List Node\)", line)
    ]
    assert found == []
    bridge = [
        name
        for name in FRONT_END
        for _, line in code_lines(ROOT / "src" / "cdy" / f"{name}.cdy")
        if "form.Form" in line
    ]
    assert sorted(set(bridge)) == ["cdyc", "core", "expand"]


TABLE_PROGRAM = """\
(import table (Table))
(import seq ())
(sig t (Table String Int))
(def t (table.from (seq.from (List (Tup "b" 2) (Tup "a" 1) (Tup "b" 3)))))
(sig u (table.Table String Int))
(def u (table.set (table.set t "c" 4) "b" 5))
(put (table.size t) (table.at t "b") (table.has t "a") (table.has t "z"))
(put (seq.to-list (table.keys u)) (seq.to-list (table.values u)) (table.at t "b"))
(put (table.at (table.update u "a" (fn (x) (* x 10))) "a") (table.size table.empty))
"""

TABLE_OUTPUT = """\
2 3 true false
(List "b" "a" "c") (List 5 1 4) 3
10 0
"""


def test_table(t1: ModuleType, tmp_path: Path) -> None:
    """``table``, the kernel's map (kernel_structures.md, step 1): each operation, the
    keys in the order first set, an old table unchanged by a set."""
    done = run(translate_with(t1, TABLE_PROGRAM), tmp_path, "table")
    assert (done.returncode, done.stdout) == (0, TABLE_OUTPUT), done.stderr


class Clash:
    """A key whose hash is every other's: the trie's collisions."""

    def __init__(self, name: str) -> None:
        self.name = name

    def __hash__(self) -> int:
        return 7

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Clash) and other.name == self.name


def test_table_keeps_every_version() -> None:
    """A thousand sets, each table kept: each still has what it had."""
    versions = [kernel.TABLE_EMPTY]
    for i in range(1000):
        versions.append(kernel.table_set(versions[-1], f"k{i}", i))
    for n, t in enumerate(versions):
        assert kernel.table_size(t) == n
        assert kernel.table_keys(t) == tuple(f"k{i}" for i in range(n))
        assert all(kernel.table_at(t, f"k{i}") == i for i in range(0, n, 37))
        assert not kernel.table_has(t, f"k{n}")
    replaced = kernel.table_set(versions[-1], "k5", -5)
    assert kernel.table_at(replaced, "k5") == -5 and kernel.table_at(versions[-1], "k5") == 5
    assert kernel.table_keys(replaced) == kernel.table_keys(versions[-1])


def test_table_collisions() -> None:
    t: kernel.Table[Clash, int] = kernel.table_from(
        [(Clash("a"), 1), (Clash("b"), 2), (Clash("c"), 3)]
    )
    t2 = kernel.table_set(t, Clash("b"), 20)
    assert [k.name for k in kernel.table_keys(t2)] == ["a", "b", "c"]
    assert kernel.table_values(t2) == (1, 20, 3) and kernel.table_values(t) == (1, 2, 3)
    assert kernel.table_has(t, Clash("c")) and not kernel.table_has(t, Clash("d"))


def test_table_at_missing() -> None:
    with pytest.raises(CandyFail, match='^table.at: no key "x"$'):
        kernel.table_at(kernel.TABLE_EMPTY, "x")


def cond_program(clauses: int) -> str:
    """A function of one ``cond`` of ``clauses`` clauses: each an ``if`` in the one before's
    ``else``, as deep as it is long."""
    tests = " ".join(f"((= x {i}) {i})" for i in range(clauses))
    return f"(sig f (Fn (Int) Int))\n(defn f (x) (cond {tests} (else -1)))\n(put (f 7))"


def peak_memory(t1: ModuleType, source: str) -> int:
    """The most memory translating ``source`` held at once, in bytes, the translation's own
    allocations (every thread's)."""
    tracemalloc.start()
    try:
        translate_with(t1, source)
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def test_memory_is_linear(t1: ModuleType) -> None:
    """A program four times as long takes about four times the memory to translate, not
    sixteen: the checker's tables are the kernel's, a set sharing all but a path with the
    table before (kernel_structures.md, step 2; B69). The epic's exit test's third
    condition, its memory half."""
    # Measured: 1.8 MB and 5.8 MB; with the checker's tables dicts, copied at each set,
    # 4.9 MB and 59 MB. (Small sizes: tracemalloc makes a deep translation slow.)
    small, large = peak_memory(t1, cond_program(150)), peak_memory(t1, cond_program(600))
    assert large < 6 * small, (small, large)


SEQ_MAKING = """\
(import seq ())
(sig xs (seq.Seq Int))
(def xs (seq.of 3 4 5))
(sig none (seq.Seq Int))
(def none (seq.of))
(put (seq.to-list xs) (seq.len none) (seq.to-list (seq.range 2 5)))
(put (seq.contains 4 xs) (seq.contains 9 xs) (seq.contains 1 none))
"""


def test_seq_making(t1: ModuleType, tmp_path: Path) -> None:
    """``seq.of``, ``seq.range`` and ``seq.contains`` (kernel_structures.md, step 4): what
    the kernel's code writes for a list's ``(List a b)``, ``range`` and ``contains``;
    ``(seq.of)`` with no arguments too."""
    done = run(translate_with(t1, SEQ_MAKING), tmp_path, "seq_making")
    expected = "(List 3 4 5) 0 (List 2 3 4)\ntrue false false\n"
    assert (done.returncode, done.stdout) == (0, expected), done.stderr


COMPARES_HANDLES = """\
(import translator (HostFn host-fn))
(sig same (Fn (HostFn HostFn) Bool))
(defn same (a b) (= a b))
(put 1)
"""


def test_a_host_type_given_equality(t1_path: Path, tmp_path: Path) -> None:
    """A declaration module gives its host type ``=`` with a bodiless ``(instance
    (Equatable T))`` (types.host), as ``seq.cdy`` will its ``Seq``. Tried on a copy of the
    library whose ``translator.cdy`` says so of ``HostFn``; without it, comparing one is an
    error; and only a type the module declares above can be given it."""
    translator = tmp_path / t1_path.name
    shutil.copyfile(t1_path, translator)
    copy_library(tmp_path)
    with pytest.raises(CandyFail, match="a host's value can't be compared"):
        translate_with(load(translator), COMPARES_HANDLES)
    declared = tmp_path / "translator.cdy"
    text = declared.read_text(encoding="utf-8")
    given = text.replace("(deft HostFn)", "(deft HostFn)\n(instance (Equatable HostFn))")
    declared.write_text(given, encoding="utf-8")
    assert "def same(" in translate_with(load(translator), COMPARES_HANDLES)
    declared.write_text(text + "\n(instance (Equatable Nope))\n", encoding="utf-8")
    with pytest.raises(CandyFail, match="Nope isn't a host type this module declares above"):
        translate_with(load(translator), "(put 1)")


# The kernel's modules (kernel_structures.md, Question 4): the passes from reading to
# output; cdyc's own is "" (the top module), its translation path and its tools together.
KERNEL_MODULES = {"read", "node", "syntax", "include", "expand", "core", "check"}
KERNEL_MODULES |= {"elaborate", "lower", "py_emit", ""}
# The library's list operations, every file's (system.cdy), and the prelude's.
LIST_BUILTINS = {"len", "at", "slice", "map", "filter", "fold", "map-acc", "any", "all"}
LIST_BUILTINS |= {"find-index", "take", "drop", "zip", "concat", "contains", "range"}
LIST_BUILTINS |= {"reverse", "empty-list", "List"}
PRELUDE_LISTS = {"rest", "find", "index-of"}


def nodes_in(value: object, found: list[Any]) -> list[Any]:
    """Every record or variant value in ``value``, a Core definition, depth first."""
    if isinstance(value, tuple):
        if hasattr(value, "_fields"):
            found.append(value)
        for item in value:
            nodes_in(item, found)
    return found


def library_uses(t1: ModuleType, node: Any) -> str:
    """What library ``List`` or ``Map`` operation ``node`` is, or ""."""
    name = getattr(node, "name", "")
    if isinstance(node, candy(t1, "core.Prim")) and (
        name in LIST_BUILTINS or name.startswith("map.")
    ):
        return name
    if isinstance(node, candy(t1, "core.Global")) and (
        (node.module == "prelude" and name in PRELUDE_LISTS) or node.module in {"list", "map"}
    ):
        return f"{node.module}.{name}"
    if isinstance(node, candy(t1, "core.ListOf")):
        return "(List ...)"
    return ""


def test_kernel_uses_no_library(t1: ModuleType) -> None:
    """The kernel's code uses no library ``List`` or ``Map`` operation: its tables are
    ``table``'s, its lists ``seq``'s (kernel_structures.md, steps 3 and 4; the BYOT epic's
    exit test, its second condition). A library list is only met at a boundary, made a
    ``Seq`` (``seq.from``) or made from one (``seq.to-list``): the ``string`` module's
    (``string.split``, ``string.join``), the macro bridge's ``Form``s, ``main``'s
    arguments, and the interpreter's."""
    library = candy(t1, "expand.library-builtins")(None)
    ready = candy(t1, "expand.read-program")("src/cdy/cdyc.cdy", candy(t1, "expander")(library))[0]
    tops = candy(t1, "check.type-check")(candy(t1, "program-tops")(ready, library), library)
    kernel_tops = [top for top in tops if getattr(top, "module", None) in KERNEL_MODULES]
    assert len(kernel_tops) > 700
    uses = {
        f"{top.module or 'cdyc'}.{top.name}: {use}"
        for top in kernel_tops
        for node in nodes_in(top, [])
        if (use := library_uses(t1, node))
    }
    assert sorted(uses) == []
