# Research: sources/base-system/e2fsprogs/tests/f_ea_inode_dir_ref/image.gz

Source group: `group-001669-011c54c3165d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_ea_inode_dir_ref/expect.1`
- **Purpose**: Golden output for the first check pass where corruption is present: a directory entry (`xlink`) incorrectly references an EA inode.
- **Important symbols/config**:
  - `"Entry 'xlink' in / (2) references EA inode 13."`
  - `"Clear? yes"` indicates the test run is scripted to accept repair.
  - `"***** FILE SYSTEM WAS MODIFIED *****"` and `Exit status is 1` encode “errors found and fixed.”
  - Final counters: `13/128 files`, `63/1024 blocks`.
- **Dependencies**: Depends on stable `e2fsck` output format/messages and a harness that feeds interactive confirmation (`yes`).
- **Integration role**: Baseline expected transcript for the **repairing** phase of this test scenario.
- **Risks**:
  - Output-string brittleness across `e2fsck` message changes.
  - Locale/translation differences could break strict text matching.
- **Study notes**: Status `1` is intentional here; it means the checker modified the filesystem, not necessarily test failure.

### `sources/base-system/e2fsprogs/tests/f_ea_inode_dir_ref/expect.2`
- **Purpose**: Golden output for a follow-up clean run after prior repair.
- **Important symbols/config**:
  - No EA inode warning, no prompt, no “filesystem modified” banner.
  - `Exit status is 0` encodes clean consistency check.
  - Same resource summary (`13/128 files`, `63/1024 blocks`) confirms stable post-fix state.
- **Dependencies**: Same `e2fsck` output and pass-order expectations as `expect.1`.
- **Integration role**: Verifies idempotence: once fixed, re-running check should be clean.
- **Risks**:
  - Fragile against minor wording/order changes in checker output.
  - If repair behavior changes, this expected transcript may need coordinated update.
- **Study notes**: Paired with `expect.1` to validate both correction and steady-state correctness.

### `sources/base-system/e2fsprogs/tests/f_ea_inode_dir_ref/image.gz`
- **Purpose**: Compressed filesystem image fixture used to reproduce the EA-inode-directory-reference anomaly.
- **Important symbols/config**: Binary gzip payload; direct semantic inspection is unavailable from this text dump.
- **Dependencies**:
  - `gzip` decompression in test harness.
  - `e2fsck`/ext filesystem tooling consuming the resulting image.
- **Integration role**: Input artifact that drives deterministic checker behavior matched by `expect.1` then `expect.2`.
- **Risks**:
  - Opaque binary fixture is hard to audit/review.
  - Corruption or accidental regeneration can silently invalidate expected outputs.
- **Study notes**: Treat as canonical test vector; analyze via tooling (`file`, `gzip -t`, filesystem inspector) rather than text view.

### `sources/base-system/e2fsprogs/tests/f_ea_inode_dir_ref/name`
- **Purpose**: Human-readable test descriptor: `true ea inode referenced from a directory`.
- **Important symbols/config**: Encodes scenario intent in one line.
- **Dependencies**: Consumed by test listing/reporting infrastructure.
- **Integration role**: Labels this fixture/expectation pair in suite outputs.
- **Risks**: Minimal functional risk; naming drift can confuse maintainers if behavior changes.
- **Study notes**: Confirms this is a **true-positive** corruption test (real invalid reference, not false alarm).

