# B300: A file's last comments are dropped

kind: tech-debt
state: open
priority: low
found: kernel-tree, 2026-12-07
fixed:
where: `src/cdy/read.cdy`, `src/cdy/node.cdy`
refs: [[B269]]

From `kernel-tree` (`doc/hl_rqmt/kernel_tree.md`, Question 3): the reader keeps the `;`
lines just before a node, on it, and those before a `)`, on its group; the `;` lines
after a file's last form belong to no node, and are dropped, *for now*. A formatter
("After the epic", `doc/hl_rqmt/byot.md`) would lose them: keep them on the file (its
module), or on its last form as trailing ones.

## Notes

- 2026-12-07, Claude: filed on the HLD's acceptance (the owner).
