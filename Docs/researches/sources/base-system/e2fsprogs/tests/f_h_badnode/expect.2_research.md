# Research: sources/base-system/e2fsprogs/tests/f_h_badnode/expect.2

Source group: `group-001706-b09497effe39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_h_badnode/expect.1`

- **Purpose**: Golden output for the **first `e2fsck` run** on a crafted filesystem containing corrupted HTREE directory index nodes.
- **Important symbols/configuration**:
  - Reports multiple HTREE structural/hash issues on inode `12929` (`/test2`): bad min/max hash, duplicate reference, invalid depth, unreferenced node.
  - Interactive repair path is captured: `Clear HTree index? yes`.
  - Ends with `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`, indicating fixes were applied and non-clean exit semantics for modified FS.
- **Dependencies**:
  - Depends on deterministic `e2fsck` message text/ordering and test image contents.
  - Coupled to HTREE support and inode/block layout in the fixture.
- **Integration role**:
  - Acts as expected transcript for pass/fail comparison in test harness; validates detection and repair behavior for bad HTREE nodes.
- **Risks**:
  - Fragile against wording/format changes in `e2fsck` output.
  - Block/inode-specific assertions may break if fixture regeneration changes physical layout.
- **Study notes**:
  - This file verifies both **diagnostics** and **repair decision path**, not just final status.
  - Exit code `1` here should be interpreted as “errors corrected,” not test failure.

### `sources/base-system/e2fsprogs/tests/f_h_badnode/expect.2`

- **Purpose**: Golden output for a **second `e2fsck` run** after repairs from `expect.1`.
- **Important symbols/configuration**:
  - No HTREE errors appear.
  - Standard pass sequence (1–5) completes with `Exit status is 0`.
- **Dependencies**:
  - Assumes prior run has already cleaned corruption.
  - Same dependency on stable `e2fsck` output formatting.
- **Integration role**:
  - Confirms post-repair filesystem consistency and idempotence of subsequent checks.
- **Risks**:
  - Output-text drift can cause false negatives.
- **Study notes**:
  - Pairing `expect.1` + `expect.2` encodes a two-phase test: **repair needed** then **clean verification**.

### `sources/base-system/e2fsprogs/tests/f_h_badnode/name`

- **Purpose**: Human-readable test descriptor: `hash directory with bad HTREE nodes`.
- **Important symbols/configuration**:
  - No executable logic; metadata only.
- **Dependencies**:
  - Consumed by surrounding test framework for reporting/listing.
- **Integration role**:
  - Provides concise intent labeling in test outputs.
- **Risks**:
  - Minimal; only clarity/maintainability impact if inaccurate.
- **Study notes**:
  - Confirms this fixture targets hashed-directory (HTREE) corruption specifically.

### `sources/base-system/e2fsprogs/tests/f_h_badnode/script`

- **Purpose**: Test entry script controlling conditional execution.
- **Important symbols/configuration**:
  - Gate: `if test "$HTREE"x = yx` (run only when HTREE feature is enabled).
  - Executes shared runner: `. $cmd_dir/run_e2fsck` (shell source).
  - Skip path prints: `"$test_name: $test_description: skipped"`.
- **Dependencies**:
  - Environment variable `HTREE`.
  - Harness variables/functions: `cmd_dir`, `test_name`, `test_description`, and script `run_e2fsck`.
- **Integration role**:
  - Connects this case into the generic e2fsck test harness with feature-flag awareness.
- **Risks**:
  - If `HTREE` is unset/incorrect in CI, test silently skips and coverage is lost.
  - Reliance on sourced script means shared-runner behavior changes can affect this case indirectly.
- **Study notes**:
  - Uses the classic `"$var"x = yx` shell idiom to avoid empty-string comparison pitfalls in older shells.

