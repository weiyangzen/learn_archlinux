# Research: sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/image.gz

Source group: `group-001670-8ac67d24dbce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/expect.1`
- **Purpose:** Golden output for the **first** `e2fsck` pass on a deliberately damaged filesystem image.
- **Important symbols/config:**  
  - `Regular filesystem inode 13 has EA_INODE flag set. Clear? yes`  
  - `Unattached inode 13` → `Connect to /lost+found? yes`  
  - `Inode 13 ref count is 2, should be 1. Fix? yes`  
  - `Inode bitmap differences: -12` and free-inode count repairs (`group #0` and global).  
  - Final marker: `***** FILE SYSTEM WAS MODIFIED *****`, `Exit status is 1`.
- **Dependencies:** `e2fsck` interactive repair flow (or scripted auto-yes behavior) and stable fsck messaging format.
- **Integration role:** Confirms the test image triggers expected repair actions for a disconnected EA inode scenario and that first run exits as “modified” (status 1).
- **Risks:** Output-coupled test is brittle across `e2fsck` message wording/order changes, localization, or behavior changes in EA inode handling.
- **Study notes:** This file documents the exact corruption/remediation narrative the test is asserting, including inode-level accounting side effects.

## `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/expect.2`
- **Purpose:** Golden output for the **second** `e2fsck` pass after repairs from `expect.1`.
- **Important symbols/config:** Clean 5-pass check, no repair prompts, no “modified” banner, `Exit status is 0`.
- **Dependencies:** Same checker/toolchain as first run; assumes repaired filesystem state from prior step.
- **Integration role:** Verifies idempotence: after fixes, rerun is clean and returns success.
- **Risks:** Same brittleness to message formatting/version drift; also sensitive to any change that introduces additional warnings in clean state.
- **Study notes:** Together with `expect.1`, this encodes a two-phase regression contract: “repair then clean.”

## `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/image.gz`
- **Purpose:** Compressed seed filesystem image used to reproduce the EA-inode-disconnected corruption case.
- **Important symbols/config:** Gzip payload; observed compressed size ~1779 bytes, uncompressed size `1,048,576` bytes (1 MiB).
- **Dependencies:** Test harness must decompress and run `e2fsck` against the resulting filesystem image.
- **Integration role:** Provides deterministic binary fixture that drives the exact inode numbers/repair transcript seen in `expect.*`.
- **Risks:** Opaque binary artifact (hard to review/diff), potential silent corruption, and fixture/tool-version coupling.
- **Study notes:** Very high compression ratio suggests mostly empty/sparse test FS with targeted metadata corruption.

## `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/name`
- **Purpose:** Human-readable test descriptor: “ea inode that is not connected anywhere”.
- **Important symbols/config:** Encodes scenario identity in plain text.
- **Dependencies:** Test listing/reporting infrastructure that displays/uses `name`.
- **Integration role:** Improves discoverability and intent clarity for this regression case in suite output.
- **Risks:** Minimal technical risk; only naming drift/ambiguity.
- **Study notes:** Confirms the test’s central invariant without needing to inspect binary fixture internals.

