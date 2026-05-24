# Research: sources/base-system/e2fsprogs/tests/f_lpffile/expect.2

Source group: `group-001746-aa02aa06edf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_lpffile/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` run on a deliberately broken image.
- **Important symbols/config**:
  - 5-pass fsck flow (`Pass 1`..`Pass 5`).
  - Corruption signature: `"/lost+found is not a directory (ino=11)"`.
  - Auto-repair decisions recorded as `yes` (`Unlink`, `Create`, `Connect`, `Fix`).
  - Inodes touched: `11`, `12`, `13`, `14`; refcount corrections on `12-14`.
  - Expected modified-state markers: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**: Depends on stable `e2fsck` message text after test filtering; assumes non-interactive “answer yes” behavior from harness defaults.
- **Integration role**: First-pass assertion file used by the shared e2fsprogs test harness to verify repair behavior, not just exit code.
- **Risks**: Text-level brittleness (message wording/order changes can fail test even if repair is correct); inode-number-specific expectations couple tightly to fixture layout.
- **Study notes**: This case specifically validates recovery when `/lost+found` inode exists but is not a directory, plus reconnection of unattached inodes.

### `sources/base-system/e2fsprogs/tests/f_lpffile/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` run after repairs.
- **Important symbols/config**:
  - Same 5-pass traversal, but no repair prompts/messages.
  - Final state: summary line only + `Exit status is 0`.
- **Dependencies**: Same harness/filter path as `expect.1`; relies on first run having fully repaired image.
- **Integration role**: Idempotence/cleanliness check: verifies filesystem is clean on recheck.
- **Risks**: Still sensitive to output-format drift; if first-pass repair semantics change, this file may no longer match.
- **Study notes**: Pairing `expect.1` + `expect.2` captures “repair then clean re-run” contract.

### `sources/base-system/e2fsprogs/tests/f_lpffile/image.gz`
- **Purpose**: Compressed fixture image that triggers the lost+found corruption scenario.
- **Important symbols/config**:
  - Gzip file, original name `image`, compressed `509` bytes, uncompressed `102400` bytes (100 KiB).
  - Decompresses to a small **ext2 rev0** filesystem (no feature flags), dirty state, `32` inodes, `100` blocks.
  - Historical metadata timestamps (1999-era) indicate legacy regression fixture provenance.
- **Dependencies**: Consumed by test harness via `gunzip` into temp image before running `e2fsck` twice.
- **Integration role**: Source of deterministic on-disk corruption pattern that produces `expect.1/expect.2`.
- **Risks**: Binary fixture is opaque in review; regenerating image can silently alter inode layout/output expectations.
- **Study notes**: Best inspected with `gunzip` + `file`/`dumpe2fs -h`; avoid editing in place unless intentionally refreshing goldens.

### `sources/base-system/e2fsprogs/tests/f_lpffile/name`
- **Purpose**: Human-readable test description string: `"lost+found is not a directory"`.
- **Important symbols/config**: Single-line label only; no executable logic.
- **Dependencies**: Used by test-suite reporting/selection conventions for per-test descriptions.
- **Integration role**: Documentation and result readability; ties fixture intent to output expectations.
- **Risks**: Low technical risk, but stale wording can mislead if fixture behavior changes.
- **Study notes**: Keep this synchronized with `expect.*` semantics when updating/regenerating the testcase.

