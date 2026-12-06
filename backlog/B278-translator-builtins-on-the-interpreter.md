# B278: A translator built-in on the interpreter is an internal error

kind: defect
state: done
priority: low
found: interfaces, 2026-12-04
fixed: porting-surface, 2026-12-04
where: `src/cdy/interp_builtins.cdy` (`is-interpreted`), `src/cdy/interp.cdy`, `src/cdy/cdyc.cdy`
refs: [[library.builtins]], [[types.host]], [[B217]]

A program may import `translator` ([[programs.import]]), and on Python its built-ins run.
The interpreter leaves them out on purpose (`is-interpreted`: only the translator needs
them), but a program that calls one reaches an internal error, which no program should
(`internal error` is for the translator's own bugs):

```text
$ cat t.cdy
(import translator)
(put (fresh-name "x"))
$ python bin/py/cdy_translator.py --interpret t.cdy
candy: internal error: interp: no built-in translator.fresh-name
```

The same for `host-fn`, `module-dir` and the rest. Found while tracing `HostFn` (the
owner's question, 2026-12-03); older than `interfaces`: `boot/123`'s translator does it too.
The fix: an error at the front end, with a position, when a program run on the interpreter
uses one (`fresh-name: translator's built-ins don't run on the interpreter`), or the ones a
tool needs (`run-caught`, `capture-output`) given to it. Not a `candy run` repro: one runs
on both implementations with one mark, and Python passes it.

## Notes

- 2026-12-04, Claude: filed (the owner, 2026-12-04).
- 2026-12-04, Claude: planned in `porting-surface` step 1 (`doc/hl_rqmt/porting_surface.md`,
  accepted).
- 2026-12-04, Claude: fixed by `porting-surface` step 1: `interpret-ready` reports a
  program's use of a `translator` built-in the interpreter hasn't got (`uninterpreted`,
  `interp.cdy`), at the use, before it runs: `module-dir: a translator built-in, which
  runs only on the translator's host, not on the interpreter`. A program runs with macro
  code's table, so `fresh-name` (`gensym`'s, which `form.cdy` uses) runs on it. Test:
  `test_translator_builtin_not_interpreted`.
- 2026-12-05, the owner: ticked in review.
