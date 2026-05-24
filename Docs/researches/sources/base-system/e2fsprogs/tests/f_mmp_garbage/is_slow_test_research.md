# Research: sources/base-system/e2fsprogs/tests/f_mmp_garbage/is_slow_test

Source group: `group-001755-526d3f05846e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_mmp_garbage/expect.1`
- **Purpose**: Golden output for the first `e2fsck` run when MMP metadata is corrupted.
- **Key behavior captured**:
  - Prompts: `Superblock has invalid MMP magic.  Fix? yes`
  - Full fsck pass sequence (Pass 1–5)
  - Clean completion with `Exit status is 0`
- **Integration role**: Validates that interactive repair (`-y`) fixes invalid MMP magic and still yields a successful check.
- **Risk signal**: Output-string coupling is brittle; wording changes in `e2fsck` could break test expectations without functional regressions.
- **Study note**: This file implies MMP corruption is surfaced as a superblock/MMP magic error and auto-repairable.

## `sources/base-system/e2fsprogs/tests/f_mmp_garbage/expect.2`
- **Purpose**: Golden output for a subsequent `e2fsck` run after repair.
- **Key behavior captured**:
  - No MMP magic error prompt appears.
  - Normal Pass 1–5 flow and `Exit status is 0`.
- **Integration role**: Confirms repair persistence/idempotence: second check should be clean.
- **Risk signal**: Same output-fragility risk as `expect.1`; also depends on stable test image file/block counts.
- **Study note**: Pairing `expect.1` + `expect.2` encodes “first run repairs, second run verifies clean state.”

## `sources/base-system/e2fsprogs/tests/f_mmp_garbage/is_slow_test`
- **Purpose**: Marker file usually used by this test framework to flag slow tests.
- **Content**: Empty.
- **Integration role**: Presence may be the signal, not content.
- **Risk signal**: Semantics are framework-defined; without harness code, cannot confirm whether empty means slow or neutral.
- **Study note**: Verify in top-level test runner how `is_slow_test` existence is interpreted.

## `sources/base-system/e2fsprogs/tests/f_mmp_garbage/name`
- **Purpose**: Human-readable test description.
- **Content**: `repair MMP when it is corrupted`
- **Integration role**: Used in reporting/logging (`$test_description` style output in harness).
- **Risk signal**: Minimal; mostly metadata.
- **Study note**: Confirms intended scenario precisely: corrupted MMP repair path.

## `sources/base-system/e2fsprogs/tests/f_mmp_garbage/script`
- **Purpose**: Test driver that creates an ext filesystem with MMP, corrupts MMP magic, then runs shared `e2fsck` harness.
- **Important symbols/config**:
  - `FSCK_OPT=-yf`: auto-answer yes, force checks.
  - `$MKE2FS ... -O mmp -E mmp_update_interval=1 ... 100`: enables MMP on a small test image.
  - `$DEBUGFS -w -R "set_mmp_value magic 0x12345678"`: intentional corruption.
  - `SKIP_GUNZIP=true`: hints harness should skip decompression step.
  - `. $cmd_dir/run_e2fsck`: shared execution/expectation orchestration.
- **Dependencies**:
  - Tools: `mke2fs`, `debugfs`, `e2fsck` (via runner).
  - Harness vars/files: `$TMPFILE`, `$test_name`, `$test_description`, `$cmd_dir/run_e2fsck`.
- **Integration role**: Scenario setup + delegation to common checker; this test focuses only on MMP corruption mutation.
- **Risk signal**:
  - Hardcoded corruption value assumes `debugfs set_mmp_value` interface stability.
  - Strong dependence on harness environment variables and shared runner behavior.
- **Study note**: Core flow is deterministic: create -> corrupt -> fsck repair -> verify clean rerun (as reflected by `expect.1/2`).

