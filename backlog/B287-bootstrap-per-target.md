# B287: The bootstrap chain is one target's

kind: idea
state: open
priority: low
found: porting-surface, 2026-12-05
fixed:
where: `script/bootstrap.py`, `tst/py_cdy/test_bootstrap.py`
refs: [[B284]], [[B269]]

`script/bootstrap.py` checks one chain, from the Python translator at `self-host-py` to
`bin/py/cdy_translator.py`, each step a `boot/NN` tag; it names `bin/py` and the Python
runtime's paths. A second target with its own checked-in translator (`bin/rs/`) would
need its chain checked too. Idea: a chain per `bin/<target>/`, with its own tags
(`boot/rs/NN`) and staging, the script told its target. Not needed until a second
target ships a translator of its own: one that is only written by the Python one has no
chain.

## Notes

- 2026-12-05, the owner: filed while sorting the scripts for the porting document
  (`porting-surface` step 6, [[B284]]).
