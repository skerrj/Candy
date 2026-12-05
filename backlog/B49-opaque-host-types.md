# B49: Host objects have no Candy type

kind: leak
state: done
priority: normal
found: system-prelude, 2026-10-19
fixed: interfaces, 2026-12-03
where: `src/cdy/translator.cdy`
refs: [[library.builtins]], [[checking.any]]

`translator.cdy`'s `module-dir` takes a host function, the one whose module's directory it
gives, so it is typed `(Fn (Any) String)`. Fix: opaque types. From
`doc/archive/leaks_system_prelude.md` ("Built-ins typed `Any`").

## Notes

- 2026-11-16, Claude: narrowed to the macros (library-layers step 4, [[B202]]): the
  regular expressions were dropped ([[B32]]). `where`, `refs` and the text were:

  ```text
  where: `src/cdy/system.cdy`
  refs: [[library.builtins]], [[library.strings]]

  The regular expressions return Python's match and pattern objects, and macros are Python
  functions, so their built-ins are typed `Any`. Fix: opaque types. From
  `doc/archive/leaks_system_prelude.md` ("Built-ins typed `Any`").
  ```
- 2026-11-24, Claude: narrowed to `module-dir` (`host-macros`): a macro is a Candy
  function, `(Fn ((List Form)) Form)`, `call-macro` is generic (step 1), and
  `load-macros` is gone (step 6b). The text was:
  ```text
  Macros are Python functions, so the built-ins that take or give one (`translator.cdy`'s
  `load-macros`, `call-macro` and `module-dir`) are typed `Any`. Fix: opaque types. From
  `doc/archive/leaks_system_prelude.md` ("Built-ins typed `Any`").
  ```
- 2026-11-25, the owner: to be fixed before the epic ends (its exit test), in `interfaces`
  (`python_complete.md`, "The branches").
- 2026-12-01, Claude: planned in `interfaces` step 5 (`doc/hl_rqmt/interfaces.md`,
  accepted): a bodiless `deft` in a declaration module, an opaque type.
- 2026-12-03, Claude: fixed by `interfaces` step 5 ([[types.host]]): `translator.cdy`
  declares a host type, `(deft HostFn)`, and `host-fn`, a function as one; `module-dir`
  is `(Fn (HostFn) String)`, `include.cdy` passing `(host-fn sym-name)`. No built-in is
  typed `Any` now.
- 2026-12-04, the owner: ticked in review.
