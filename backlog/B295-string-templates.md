# B295: String templates: in the reader, in the library, or an extension

kind: idea
state: open
priority: low
found: master, 2026-12-06
fixed:
where: `src/cdy/expand.cdy` (`format-form`), `src/cdy/special.cdy`, `src/cdy/read.cdy`, `spec/60-library.md`
refs: [[B268]], [[B269]], [[B131]], [[library.format]]

`format` (`(format "x: {x}")`, [[library.format]]) is a special form only in name: the
expander rewrites it into `(system.++ "x: " (system.text x))`, reading each hole as a
form at its place in the string ([[B268]]). The translator uses it 319 times, nearly all
in its error messages; the tests and the spec 45. Kept as it is, frozen, through the
BYOT epic (`doc/hl_rqmt/byot.md`), which first planned it as its escape extension: what
kind of string template Candy wants is a question of its own (the owner, 2026-12-06,
"thinking about string template libraries in general").

The options:

- **Interpolation in the reader:** a string literal of its own (`s"x: {x}"`, Scala's;
  Python's f-strings), its holes read as forms where they are, so positions and quotes in
  a hole are a string's no longer ([[B131]]: a hole's column can be off; a `"` in a hole
  written `\"`). Syntax, the reader's layer, which BYOT left out.
- **A library template:** a function at run time, `(string.format "x: {} y: {}" (List
  (text x) (text y)))`; no syntax and no translation-time work, but nothing inline, the
  values in order apart from the text.
- **An extension:** BYOT's escape, scanning the string while translating, as `format`
  does now from the translator.
- **No `format`:** `++` and `text` written out, the 364 uses rewritten.

## Notes

- 2026-12-06, the owner, reading the BYOT epic: "Should we get rid of it for now...
  Thinking about string template libraries in general"; Claude: keep it frozen, out of
  the epic (319 uses in the translator), and decide string templates here. The owner
  agreed.
