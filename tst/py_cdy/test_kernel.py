"""The kernel's tree (``doc/hl_rqmt/kernel_tree.md``, the BYOT epic's first branch): the
kernel's sequence, ``seq``, and its nodes as the reader makes them, through T1."""

import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType

from self_host import candy, translate_with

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
