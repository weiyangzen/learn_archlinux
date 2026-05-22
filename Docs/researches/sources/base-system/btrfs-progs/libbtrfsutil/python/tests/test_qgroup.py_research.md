# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/tests/test_qgroup.py

## Purpose
Exercises qgroup inheritance support in subvolume creation/snapshot APIs and verifies basic `QgroupInherit` object behavior.

## Important symbols/config
- `TestQgroup.test_subvolume_inherit`: builds `QgroupInherit`, adds group `5`, passes to `create_subvolume`.
- `TestQgroup.test_snapshot_inherit`: validates inheritance argument on snapshot creation.
- Duplicate `test_snapshot_inherit` name exists: second definition (using `subvolume_create/subvolume_snapshot`) overrides the first at class creation time.
- `TestQgroupInherit`:
- `test_new`: initial groups list is empty.
- `test_add_group`: append order is preserved (`[1,2,3]`).

## Dependencies
- `btrfsutil` Python extension (`QgroupInherit`, subvolume/snapshot APIs).
- Base fixture `tests.BtrfsTestCase`.
- Python stdlib `os`, `unittest`.

## Integration role
Provides focused coverage of quota-group parameter plumbing in both legacy and newer API names, plus constructor semantics of the helper object passed to those APIs.

## Risks
- Accidental method redefinition drops one intended test path (legacy snapshot API variant is not executed).
- Limited assertions (no post-state verification of qgroup linkage) may miss deeper kernel/library regressions.

## Study notes
- File emphasizes argument acceptance over end-state introspection, so it is closer to smoke testing than exhaustive quota validation.
