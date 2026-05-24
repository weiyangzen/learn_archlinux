# Research: sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_extent/expect.2

Source group: `group-001694-1e6ac67d66d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_extent/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run against a deliberately corrupted extents test image.
- **Important symbols/configuration**:
  - Detects `Inode 12 has an invalid extent`.
  - Corruption detail: `logical block 2`, `invalid physical block 4294967295`, `len 1`.
  - Repairs expected: clear bad extent, fix `i_blocks` (`18 -> 16`), fix bitmap delta `-1096`, fix group/global free block counts (`949` vs `950`).
  - Confirms mutation: `***** FILE SYSTEM WAS MODIFIED *****`.
  - Expected status: `Exit status is 1`.
- **Dependencies**: Depends on deterministic `e2fsck` messaging and interactive-answer scripting (`yes` responses implied by expected transcript).
- **Integration role**: Verifies that corruption is detected and repaired on first pass, and that repair causes non-zero exit (modified fs).
- **Risks**:
  - Text-match brittleness across `e2fsprogs` versions/locales.
  - Exit-code semantics changes could break test despite valid behavior.
- **Study notes**: This file encodes both diagnostics and repair side effects; it is the key “repair happened” oracle.

### `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_extent/expect.2`
- **Purpose**: Golden output for the second `e2fsck` run after repairs.
- **Important symbols/configuration**:
  - No error lines in passes 1–5.
  - Same final fs usage summary (`12/128 files`, `1098/2048 blocks`).
  - Expected status: `Exit status is 0`.
- **Dependencies**: Requires prior run to have applied repairs (stateful two-phase test flow).
- **Integration role**: Confirms idempotence and post-repair cleanliness: rerun should be clean and return success.
- **Risks**:
  - If first-phase repair behavior changes slightly, second-phase baseline may drift.
- **Study notes**: Paired with `expect.1`, this validates both “can fix” and “stays fixed”.

### `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_extent/image.gz`
- **Purpose**: Compressed filesystem fixture containing the crafted corruption scenario (bad leaf extent with metadata checksum context per test name).
- **Important symbols/configuration**:
  - Binary `.gz` artifact; not human-readable source.
  - Serves as canonical input state for `e2fsck` regression behavior.
- **Dependencies**:
  - Gzip decompression in test setup.
  - `e2fsck`/ext filesystem feature support compatible with this image format/features.
- **Integration role**: Core test vector that triggers the exact corruption/repair path validated by `expect.1` and `expect.2`.
- **Risks**:
  - Opaque binary fixture is hard to review/maintain.
  - Potential incompatibility if future tooling changes feature defaults or checksum handling.
- **Study notes**: To inspect deeply, recreate/decompress and run `dumpe2fs`/`debugfs`/`e2fsck -fn` in a controlled environment.

### `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_extent/name`
- **Purpose**: Human-readable test label.
- **Important symbols/configuration**:
  - Value: `bad extent in leaf extent (metadata_csum)`.
  - Encodes scenario focus: leaf extent corruption under metadata checksum feature context.
- **Dependencies**: Consumed by test harness/reporting for case naming.
- **Integration role**: Improves test discoverability and intent in suite output.
- **Risks**:
  - Low technical risk; wording drift can mislead if fixture semantics evolve.
- **Study notes**: Useful anchor for mapping this test to extents + `metadata_csum` regression history.

