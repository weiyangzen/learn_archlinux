# Research: sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed_mounted/expect

Source group: `group-001934-2356127d2353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed_mounted/expect`

- **Purpose:** Golden output for a regression test around `metadata_csum_seed` handling when filesystem UUID is changed and then `metadata_csum_seed` is later disabled (with mounted-like behavior).
- **Key observed expectations:**
  - Initial filesystem is created without `csum_seed`.
  - Enabling `metadata_csum_seed` introduces a specific checksum seed (`0x3ba62721`).
  - Changing UUID does **not** change the checksum seed value in this flow.
  - `fsck` exits `0` before and after attempting to disable `metadata_csum_seed`.
  - After `turn off csum_seed`, output still includes the same checksum seed line.
- **Integration role:** Acts as the strict comparator target for `cmp -s` in the paired test script; any behavioral drift in `mke2fs`/`tune2fs`/`fsck`/`dumpe2fs` output fails the test.
- **Risks:**
  - Highly brittle to output formatting/text changes (exact string compare).
  - Encodes a specific checksum seed and UUID sequence; if generation logic changes, expected file must be updated.
- **Study notes:** This file captures behavior, not rationale. To understand *why* disabling still leaves a seed line, inspect feature-flag semantics in `tune2fs`/ext4 metadata checksum code paths.

## FILE: `sources/base-system/e2fsprogs/tests/t_disable_changed_csum_seed_mounted/script`

- **Purpose:** End-to-end shell test validating metadata checksum seed behavior across feature toggling and UUID mutation on a test image.
- **Important symbols/configuration:**
  - `test_description="mounted tune2fs disable csum+uuid"`.
  - Uses harness-provided tool vars: `$MKE2FS`, `$TUNE2FS`, `$DUMPE2FS`, `$FSCK`, `$EGREP`, `$FSCK_OPT`, `$DIFF_OPTS`, `$TMPFILE`, `$test_name`, `$test_dir`.
  - Creates a 512 KiB zeroed image via `dd`.
  - `EXT2FS_PRETEND_RW_MOUNT=1` is set only for disabling `metadata_csum_seed`, simulating mounted RW constraints.
- **Execution flow:**
  - Create FS with `metadata_csum` enabled but `metadata_csum_seed` disabled, fixed UUID.
  - Enable `metadata_csum_seed`.
  - Change UUID to a second fixed UUID.
  - Run `fsck -fy`, capture exit status and metadata lines.
  - Attempt to disable `metadata_csum_seed` under pretend-mounted mode.
  - Run `fsck` again and compare full log with `expect`.
- **Dependencies:**
  - e2fsprogs binaries and test harness environment variables.
  - Standard shell tools: `dd`, `rm`, `cmp`, `diff`, redirection/pipelines.
- **Integration role:** Regression guard in e2fsprogs test suite; produces `.ok` on pass or `.failed` diff artifact on mismatch.
- **Risks:**
  - Exact-output matching is fragile to harmless text formatting changes.
  - Suppresses command stderr/stdout heavily (`> /dev/null 2>&1`), so failure diagnosis relies on final diff artifact.
  - Assumes deterministic metadata output for fixed UUID inputs.
- **Study notes:** The mounted-simulation env var is the central condition to examine when tracing intended behavior differences versus normal offline feature toggling.

