# Research: sources/base-system/e2fsprogs/tests/f_dup2/expect.1

Source group: `group-001655-53fa2add992a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dup2/expect.1`
- **Purpose:** Golden output for the first `e2fsck` run against a corrupted filesystem image where data blocks are multiply claimed by three files.
- **Important symbols/configuration:**
  - Pass sequence includes special duplicate-block phases: `Pass 1B`, `1C`, `1D`.
  - Conflicts called out explicitly:
    - inode `12` (`/termcap`) uses blocks `25--26`
    - inode `13` (`/motd`) uses `25--26` and `57--58`
    - inode `14` (`/pass1.c`) uses `57--58`
  - Interactive repair decisions are fixed as `yes` for cloning and metadata fixes (free block counts, bitmap padding).
  - Terminal assertions: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies:** Depends on deterministic `e2fsck` textual output format (pass names, prompt wording, inode/file reporting).
- **Integration role:** Acts as baseline for verifying that the test harness detects and repairs triple duplicate-claim corruption and expects a “modified” first pass.
- **Risks:**
  - Fragile against wording/format changes across `e2fsprogs` versions.
  - Embedded timestamps and path printouts can make tests brittle if upstream output logic changes.
  - Locale/output environment must stay stable.
- **Study notes:** This file documents the exact repair workflow expected for multiply claimed blocks before a clean second check.

### `sources/base-system/e2fsprogs/tests/f_dup2/expect.2`
- **Purpose:** Golden output for the follow-up `e2fsck` run after repairs from `expect.1`.
- **Important symbols/configuration:**
  - Only normal passes `1` through `5`; no duplicate-block reconciliation stages.
  - No fixes/prompts; ends with `Exit status is 0`.
  - Filesystem summary line remains, showing post-repair state.
- **Dependencies:** Same `e2fsck` output contract as `expect.1`.
- **Integration role:** Confirms idempotence/cleanliness after first repair run; validates that no further corruption handling is required.
- **Risks:** Version-dependent formatting changes can break matching even if behavior is correct.
- **Study notes:** Together with `expect.1`, this encodes a two-phase invariant: first run modifies, second run is clean.

### `sources/base-system/e2fsprogs/tests/f_dup2/image.gz`
- **Purpose:** Compressed test fixture image that triggers the duplicate-block scenario exercised by `expect.1`/`expect.2`.
- **Important symbols/configuration:** Binary gzip payload; not human-readable in this view. Inferred to contain an ext* filesystem with crafted inode/block collisions.
- **Dependencies:** Requires gzip decompression and whatever test tooling mounts/feeds the image to `e2fsck`.
- **Integration role:** Primary input artifact for the `f_dup2` regression; expected outputs are derived from running checker/repair logic on this image.
- **Risks:**
  - Binary fixture corruption or regeneration with different tooling can invalidate expected outputs.
  - Hard to review in diffs without decompression/inspection workflow.
- **Study notes:** For deeper analysis, decompress and inspect inode/block maps (`debugfs`/`dumpe2fs`) to correlate exact corruption layout with the expected transcript.

### `sources/base-system/e2fsprogs/tests/f_dup2/name`
- **Purpose:** Short human label for the test case.
- **Important symbols/configuration:** Text: `blocks claimed by three different files`.
- **Dependencies:** Consumed by test metadata/reporting harness (naming/description).
- **Integration role:** Documents scenario intent in one line and helps identify this case in test listings.
- **Risks:** Minimal; only risk is drift if label no longer matches fixture behavior.
- **Study notes:** Matches the inode/block conflict pattern shown in `expect.1`, so this is the semantic anchor for the test.

