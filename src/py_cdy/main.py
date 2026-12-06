"""Command-line entry point: ``python src/py_cdy/main.py FILE.cdy [--run | --interpret]
[--check] [--translator T]``.

Modelled on schmuz's ``src/py_smz/main.py``: like its ``run_2_out``, it translates a Candy
file to ``output/<name>.py``; with ``--run`` it then runs that file, like ``run_as_main``.
The checked-in translator ``bin/py/cdy_translator.py`` does the translating; with
``--translator t1``, the Candy translator freshly built by it does (``self_host.py``).
Either includes the file's imports. (The Python translator, frozen at tag ``self-host-py``,
is no longer here: ``doc/hl_rqmt/bootstrap.md``.) With ``--interpret``, the translator's
interpreter runs the file instead (``interp.cdy``; ``doc/hl_rqmt/interpreter.md``). With
``--check``, the target's checker checks what was written first (the driver's ``--check``:
``mypy --strict``), and a failure stops it.
"""

import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import cast

from cdy_rt.primitives import CandyFail
from self_host import BIN_PATH, build_t1, check_outputs, load, translate_bin, translate_t1

OUTPUT_DIR = Path("output")
USAGE = "usage: main.py FILE.cdy [--run | --interpret] [--check] [--translator bin|t1]"

TRANSLATORS = {"bin": translate_bin, "t1": translate_t1}
MODULES = {"bin": lambda: load(BIN_PATH), "t1": lambda: load(build_t1())}


def out_path(name: str) -> Path:
    """Where the translated Python for ``name`` goes: ``output/<stem>.py``."""
    return OUTPUT_DIR / f"{Path(name).stem}.py"


def translate_file(name: str, translator: str = "bin") -> Path:
    """Translate the Candy file ``name`` and write the Python; returns where it went."""
    out = out_path(name)
    source = TRANSLATORS[translator](Path(name))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(source, encoding="utf-8")
    return out


def interpret_file(name: str, translator: str = "bin") -> int:
    """Run the Candy file ``name`` on the translator's interpreter; its exit status."""
    module: ModuleType = MODULES[translator]()
    return cast(int, module.interpret_file(name, ()))


def passes_check(out: Path, translator: str) -> bool:
    """Whether ``out`` passes the target's check (the driver's ``--check``), its report
    written to stderr if not."""
    report = check_outputs(MODULES[translator](), [out])
    if report:
        print(f"{report}\ncandy: {out} fails the target's check", file=sys.stderr)
    return not report


def main(args: list[str]) -> int:
    """Translate the file named in ``args`` and, with ``--run``, run the result."""
    rest = list(args)
    translator = "bin"
    if "--translator" in rest:
        at = rest.index("--translator")
        translator = rest[at + 1] if at + 1 < len(rest) else ""
        del rest[at : at + 2]
    check = "--check" in rest
    if check:
        rest.remove("--check")
    files = [a for a in rest if a not in ("--run", "--interpret")]
    bad = check and "--interpret" in rest
    if bad or len(files) != 1 or len(rest) - len(files) > 1 or translator not in TRANSLATORS:
        print(USAGE, file=sys.stderr)
        return 2
    if "--interpret" in rest:
        try:
            return interpret_file(files[0], translator)
        except (OSError, CandyFail) as err:
            print(f"candy: {err}", file=sys.stderr)
            return 1
    try:
        out = translate_file(files[0], translator)
    except (FileNotFoundError, CandyFail) as err:
        print(f"candy: {err}", file=sys.stderr)
        return 1
    print(f"candy: {files[0]} -> {out}", file=sys.stderr)
    status = 1 if check and not passes_check(out, translator) else 0
    if status or "--run" not in rest:
        return status
    return subprocess.run([sys.executable, str(out)], check=False).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
