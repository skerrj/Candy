# B267: A macro in an `unq` isn't expanded

kind: defect
state: done
priority: normal
found: patterns, 2026-11-30
fixed: patterns, 2026-11-30
where: `src/cdy/expand.cdy` (`expand-unqs`)
refs: [[macros.quoting]], [[B16]]

The expander took a `quasi`'s template as data, `unq`s and all, so a macro called in an
`unq`'s expression reached the analyser unexpanded: `(defmacro m (x) (quasi (put (unq
(cond ((= 1 1) x) (else x))))))` failed with `unknown name cond`. A `format` there worked
only because the analyser read `format`, which since `patterns` step 7 the expander does.
Fixed: an `unq`'s and `unq-sp`'s expression is expanded as code (`expand-unqs`).

## Notes

- 2026-11-30, Claude: found and fixed in `patterns` step 7 (B264), which needed it for
  `format` in an `unq`; [[macros.quoting]] has the example.
- 2026-11-30, the owner: ticked in review.
