# Research: sources/base-system/e2fsprogs/tests/f_uninit_restart_fsck/expect.1

Source group: `group-001805-b824e37ea8e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_uninit_restart_fsck/expect.1`

- **Purpose**
  - Golden output for the **first `e2fsck` run** on this crafted filesystem image.
  - Verifies that fsck detects directory entries pointing into **unused inode areas** of uninitialized groups, applies fixes, then **restarts once** and continues cleanup.

- **Important symbols / data points**
  - Pass sequence: `Pass 1` → `Pass 2` → restart → `Pass 1` → `Pass 5`.
  - Key messages:
    - `references inode ... found in group's unused inodes area`
    - `Restarting e2fsck from the beginning...`
    - post-restart: `has deleted/unused inode ... Clear? yes`
  - Specific inode/group samples in fixture:
    - `foo2` in `/d1 (1881)` -> inode `500`, group `0`
    - `bar2` in `/d2 (3761)` -> inode `2100`, group `1`
  - Exit contract: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.

- **Dependencies**
  - Depends on exact fsck prompt/output wording and pass ordering.
  - Consumed by test harness diff logic (string-level comparison).

- **Integration role**
  - Acts as phase-1 oracle for behavior: detect invalid refs in uninit space, fix, restart, then clear now-deleted entries and unattached inodes.

- **Risks**
  - Highly brittle to wording/format churn in `e2fsck` output.
  - Locale or formatting differences can fail test even if behavior is correct.
  - If fsck restart semantics change (more/fewer restarts), this file must track that precisely.

- **Study notes**
  - This fixture encodes a regression boundary: “restart happens, but not infinite looping,” plus expected cleanup cascade after restart.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_uninit_restart_fsck/expect.2`

- **Purpose**
  - Golden output for the **second fsck run** on the already-repaired image.
  - Verifies idempotent clean-state behavior after first repair.

- **Important symbols / data points**
  - Straight `Pass 1` through `Pass 5` with no corrective prompts.
  - Final summary unchanged (`21/7520 files`, `2352/30000 blocks`).
  - Exit contract: `Exit status is 0`.

- **Dependencies**
  - Depends on first run having fully normalized filesystem state.

- **Integration role**
  - Confirms the test’s two-stage invariant:
    - run #1 modifies (`status 1`)
    - run #2 clean (`status 0`)

- **Risks**
  - Same output-string brittleness as `expect.1`.
  - Any change in summary formatting/counters can cause false failures.

- **Study notes**
  - Paired with `expect.1`, this is the “no further work needed” assertion.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_uninit_restart_fsck/image.gz`

- **Purpose**
  - Compressed filesystem fixture that triggers uninitialized-inode-space directory-entry corruption scenario.

- **Important symbols / configuration**
  - Gzip member name: `"image"`.
  - Compressed size: `91,233` bytes.
  - Uncompressed size: `81,920,000` bytes (~80 MiB), indicating sparse/highly compressible test image.
  - Gzip metadata mtime indicates historical fixture origin (2008 timestamp embedded in gzip header).

- **Dependencies**
  - Requires harness support to decompress and feed image to fsck test flow.
  - Behavior depends on exact binary layout of this filesystem image.

- **Integration role**
  - Primary binary input that induces the restart path validated by `expect.1`/`expect.2`.

- **Risks**
  - Opaque binary fixture: hard to review and maintain manually.
  - Regeneration is non-trivial; accidental mutation breaks expected logs.
  - Portability risk if tooling assumptions about sparse images/decompression differ.

- **Study notes**
  - Treat as canonical reproducible corpus; modify only with deliberate fixture-rebuild workflow.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_uninit_restart_fsck/name`

- **Purpose**
  - Human-readable test description used by harness/reporting.

- **Important symbols / text**
  - `re-start e2fsck only once for inodes in uninit space`

- **Dependencies**
  - Referenced by generic test harness variables (`test_description` pattern used across suite).

- **Integration role**
  - Defines concise intent of this testcase in logs and pass/fail output.

- **Risks**
  - Low technical risk; wording drift can reduce clarity of failure reports.

- **Study notes**
  - This text is the clearest statement of expected behavior boundary: **single restart** for this condition.

