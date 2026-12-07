# B294: A translator's rule extensions read as data at start-up

kind: idea
state: open
priority: low
found: master, 2026-12-06
fixed:
where: the BYOT epic (`doc/hl_rqmt/byot.md`), the kernel's extension loading
refs: [[B269]], [[B217]]

The BYOT epic's Question 2 (`doc/hl_rqmt/byot.md`) was answered 2b, *for now*: every
extension, a rule as much as an escape, compiled into the translator, so changing one
means rebuilding it. The option kept for later (the owner, 2026-12-06), 2c: the kernel
matches a rule itself, a rule being data (a shape, patterns and a template) that needs
no evaluator, so a translator's rule set can be read at start-up, as its library is read
from beside it today, and a rule changed or added without a rebuild or a bootstrap step;
escapes stay compiled in. What it would take: a rule matcher in the kernel (the
`match` patterns' and quasi-templates' machinery, over the kernel's tree), and a
translator's definition saying where its rules are read from.

## Notes

- 2026-12-06, the owner: "I'm leaning 2b for now... But want keep 2c as possible
  addition/option at some point".
