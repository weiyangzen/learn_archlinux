# Research: sources/base-system/e2fsprogs/tests/f_extent_int_bad_csum/expect.2

Source group: `group-001689-52c6c787f350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_csum/expect.1`
- **Purpose**: Golden output for the first `e2fsck` pass on a crafted filesystem image with a bad checksum in an internal extent node.
- **Important symbols/configuration**:
  - Error signature: `Inode 12 extent block passes checks, but checksum does not match extent`.
  - Extent coordinates captured in output: logical `698`, physical `1788`, length `1`.
  - Interactive repair branch is exercised via `Fix? yes`.
  - `Exit status is 0` indicates successful check+repair flow.
- **Dependencies**: Depends on stable `e2fsck` message text and test harness comparison logic; implicitly depends on metadata checksum support.
- **Integration role**: Verifies detection + repair behavior on first run for `f_extent_int_bad_csum`.
- **Risks**: Output-text coupling is brittle (wording/format/localization/version drift can fail test without semantic regression).
- **Study notes**: This file is the “dirty image, repair applied” baseline.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_csum/expect.2`
- **Purpose**: Golden output for a follow-up `e2fsck` run after repair, expecting no extent-checksum warning.
- **Important symbols/configuration**:
  - No `Fix?` prompt and no extent checksum complaint.
  - Same final filesystem summary and `Exit status is 0`.
- **Dependencies**: Same harness/output matching dependency as `expect.1`.
- **Integration role**: Confirms repair persistence/idempotence (second run is clean).
- **Risks**: Also brittle to non-functional output changes.
- **Study notes**: Together with `expect.1`, forms a two-phase regression: detect+fix, then clean recheck.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_csum/image.gz`
- **Purpose**: Compressed filesystem fixture containing the intentionally corrupted internal extent checksum condition.
- **Important symbols/configuration**:
  - Binary gzip payload; not human-readable in this view.
  - Serves as deterministic test input for the two expected outputs.
- **Dependencies**: Requires decompression support in test setup and compatibility with the test toolchain’s expected filesystem format/features.
- **Integration role**: Primary artifact that triggers the checksum mismatch path validated by `expect.1`/`expect.2`.
- **Risks**: Opaque binary fixture is hard to review; corruption/regen provenance can be unclear without companion generation script or metadata.
- **Study notes**: If deeper analysis is needed, inspect after decompression and map inode/extent structure to the reported inode/block tuple.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_csum/name`
- **Purpose**: Human-readable test descriptor.
- **Important symbols/configuration**:
  - Text: `bad csum in internal extent (metadata_csum)`.
  - Explicitly ties scenario to the `metadata_csum` feature area.
- **Dependencies**: Consumed by test listing/reporting infrastructure.
- **Integration role**: Labels the case in suite outputs, helping triage failures quickly.
- **Risks**: Minimal; mainly naming drift if scenario changes but label does not.
- **Study notes**: Confirms intended fault model is checksum-specific, not generic extent-structure corruption.

