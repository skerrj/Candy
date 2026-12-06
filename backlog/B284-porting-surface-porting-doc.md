# B284: porting-surface step 6: the porting document

kind: task
state: done
priority: normal
found: porting-surface, 2026-12-04
fixed: porting-surface, 2026-12-05
where: `doc/porting.md`, `tst/py_cdy/test_doc_links.py`
refs: 

Step 6 of `doc/hl_rqmt/porting_surface.md`. `doc/porting.md`: what a target and a host
supply, part by part, with each part's rule or file; its counts checked by
`test_doc_links.py`; and a section on the tools, the six Python files run directly,
each the host's driver, the Python target's, or the repository's own.

## Notes

- 2026-12-04, Claude: filed on the HLD's acceptance (the owner, 2026-12-04).
- 2026-12-05, the owner: the tools' section added (the six scripts: which are the
  host's, the target's, the repository's).
- 2026-12-05, Claude: done: `doc/porting.md`, its counts checked by
  `test_porting_counts`.
- 2026-12-05, the owner: ticked in review.
