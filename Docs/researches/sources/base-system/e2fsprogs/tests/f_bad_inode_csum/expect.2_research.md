# Research: sources/base-system/e2fsprogs/tests/f_bad_inode_csum/expect.2

Source group: `group-001607-01830dd5a09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bad_inode_csum/expect.1`
- **Purpose:** Golden output for the *first* `e2fsck` run on a deliberately corrupted filesystem image; verifies detection and repair prompts/actions.
- **Important symbols/configuration:**
  - Pass flow: `Pass 1`..`Pass 5`.
  - Corruption cases:
    - Invalid inode extra size: inode `33` (`65535`).
    - Inode checksum mismatches: inodes `49`, `65`, `81`.
    - Garbage inodes cleared: `97`..`112`.
    - Invalid EA block on inode `49`: value `4294967295`.
    - Root dir entries pointing to deleted/unused inodes: entries `86`..`117` (inodes `97`..`128`).
    - Bitmap/count repair: `-(97--128)`, free inode count corrected to `32`.
  - Expected end state: filesystem modified; `Exit status is 1`.
- **Dependencies:** `e2fsck` message text/prompt behavior, test harness expecting exact stdout/stderr, corrupted fixture from `image.gz`.
- **Integration role:** Primary regression oracle for “bad inode checksum + related inode-table fallout” repair path.
- **Risks:** Highly text-fragile (wording, prompt format, inode-report ordering, locale); changes in `e2fsck` diagnostics can break test without semantic regression.
- **Study notes:** This file encodes both anomaly detection and specific fix decisions (`Fix? yes` / `Clear? yes`) for interactive repair simulation.

### `sources/base-system/e2fsprogs/tests/f_bad_inode_csum/expect.2`
- **Purpose:** Golden output for the *second* `e2fsck` run after repairs; validates clean filesystem consistency.
- **Important symbols/configuration:**
  - All five passes complete with no errors/fixes.
  - Final stats: `96/128 files`, `18/512 blocks`.
  - `Exit status is 0`.
- **Dependencies:** Same checker version/output conventions as `expect.1`; assumes repaired image state from prior run.
- **Integration role:** Confirms idempotence and successful cleanup after first-pass fixes.
- **Risks:** Same output brittleness; even harmless formatting/stat changes can fail test.
- **Study notes:** Pairing `expect.1` + `expect.2` validates both remediation and stable post-fix state.

### `sources/base-system/e2fsprogs/tests/f_bad_inode_csum/image.gz`
- **Purpose:** Compressed filesystem fixture containing crafted inode-table/checksum corruption.
- **Important symbols/configuration:** Binary gzip payload (not human-readable in current view); corruption profile inferred from expected outputs (bad inode csum, garbage inodes, invalid EA block references, bitmap/count inconsistencies).
- **Dependencies:** Test harness decompression/mountless fsck workflow; `e2fsck` ext metadata checksum support.
- **Integration role:** Input artifact that drives deterministic failure-and-repair behavior captured in `expect.1`/`expect.2`.
- **Risks:** Opaque binary makes review difficult; accidental regeneration with different tool/version may silently alter expected inode layout and break golden files.
- **Study notes:** Treat as canonical fixture; inspect via fs tools (not raw text) when debugging test drift.

### `sources/base-system/e2fsprogs/tests/f_bad_inode_csum/name`
- **Purpose:** Human-readable test label: `inode table corruption (metadata_csum)`.
- **Important symbols/configuration:** Declares scenario focus on inode-table corruption under `metadata_csum` context.
- **Dependencies:** Consumed by test listing/reporting infrastructure.
- **Integration role:** Metadata for discoverability and intent communication in test suites.
- **Risks:** Minimal functional risk; stale/misleading naming can confuse triage.
- **Study notes:** Name aligns with observed `e2fsck` behavior in `expect.*` and should be kept synchronized if scenario scope changes.

