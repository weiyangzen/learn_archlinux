# Research: sources/base-system/e2fsprogs/tests/f_desc_size_bad/expect.1

Source group: `group-001647-bb3daf3149cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_desc_size_bad/expect.1`

- **Purpose**: Golden output for the first `e2fsck` run against an image with an invalid superblock `s_desc_size` (set to `129`), validating error detection, fallback behavior, repair flow, and non-zero exit.
- **Important symbols/configuration**:
  - Error signatures: `Block group descriptor size incorrect`, `Group descriptors look bad... trying backup blocks...`
  - Full fsck pass sequence (Pass 1..5) must still occur.
  - Terminal state: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**:
  - Depends on exact/near-exact stderr+stdout wording from `e2fsck`.
  - Coupled to filesystem geometry created in test script (small 1K block fs, 2048 blocks, 32 inodes target, 64bit+extents).
- **Integration role**:
  - Acts as regression oracle for the “bad descriptor size” path in test harness (`run_e2fsck` stage 1).
  - Confirms that corruption is detected and corrected, and that first pass reports modification/failure status.
- **Risks**:
  - Fragile to message text changes in `e2fsck`.
  - Numeric summary fields (`11/32`, `805/2048`) may change if mkfs/fsck internals evolve.
- **Study notes**:
  - Distinguish semantic checks from string checks: this file is largely string-sensitive.
  - Exit `1` here likely means “errors corrected / filesystem modified,” not unrecoverable failure.

## `sources/base-system/e2fsprogs/tests/f_desc_size_bad/expect.2`

- **Purpose**: Golden output for a subsequent clean `e2fsck` run after repair, validating idempotence and clean exit.
- **Important symbols/configuration**:
  - Contains only normal pass lines + final usage summary.
  - `Exit status is 0` indicates clean filesystem.
  - No corruption warnings and no “FILE SYSTEM WAS MODIFIED”.
- **Dependencies**:
  - Assumes stage-1 run already repaired metadata.
  - Depends on same fs image and harness sequencing.
- **Integration role**:
  - Second oracle in two-phase test: first run repairs (`expect.1`), second run verifies stability (`expect.2`).
- **Risks**:
  - Same output fragility to `e2fsck` wording/format tweaks.
  - If repair behavior changes, this could fail even when correctness is acceptable.
- **Study notes**:
  - Together with `expect.1`, this encodes “detect+repair then clean recheck” contract.

## `sources/base-system/e2fsprogs/tests/f_desc_size_bad/script`

- **Purpose**: Constructs a targeted corruption scenario (`bad superblock s_desc_size`) and runs fsck test harness.
- **Important symbols/configuration**:
  - Guard: skips if `debugfs` executable missing (`$DEBUGFS_EXE`).
  - Test metadata: `DESCRIPTION="bad superblock s_desc_size"`, `SKIP_GUNZIP=true`.
  - Image creation:
    - `mke2fs` with `-O 64bit,extents`, `-b 1024`, `-g 512`, `-N 32`, `-E desc_size=128`, size `2048`.
  - Corruption injection:
    - `debugfs -R "ssv desc_size 129" -w $TMPFILE` (writes invalid descriptor size to superblock field).
  - Execution: sources `run_e2fsck` harness via `. $cmd_dir/run_e2fsck`.
  - Time override lines exist but are commented out.
- **Dependencies**:
  - External tools/env vars: `$MKE2FS`, `$DEBUGFS`, `$DEBUGFS_EXE`, `$TMPFILE`, `$cmd_dir`, `run_e2fsck`.
  - Shell test framework conventions (`$test_name`, `$test_description`, logging to `$test_name.log`).
- **Integration role**:
  - Scenario generator for this regression directory; feeds outputs compared against `expect.1`/`expect.2`.
  - Ensures deterministic corruption source rather than relying on prebuilt fixture.
- **Risks**:
  - Heavy dependence on tool option compatibility (`-E desc_size`, `ssv` command).
  - Potential non-determinism across tool versions affecting summary block counts or messages.
  - Skip logic can hide regressions where `debugfs` is absent in CI environment.
- **Study notes**:
  - `SKIP_GUNZIP=true` implies this case is synthesized at runtime, not unpacked from compressed fixture.
  - Key mechanism: create valid fs with `desc_size=128`, then mutate to invalid `129` to trigger descriptor-size validation path.

