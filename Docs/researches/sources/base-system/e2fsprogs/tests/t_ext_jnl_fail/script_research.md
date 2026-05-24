# Research: sources/base-system/e2fsprogs/tests/t_ext_jnl_fail/script

Source group: `group-001944-512a45e16455`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_ext_jnl_fail/expect`
- **Purpose**: Golden output for a negative test case where `tune2fs` is run on an external journal device and must refuse modification.
- **Important content**: Final expected error line is `Cannot modify a journal device.` after the marker `tune2fs external journal`.
- **Integration role**: Compared bytewise (after output filtering) against runtime log in the test script via `cmp -s`.
- **Dependencies**: Relies on stable/filtered tool output format from `mke2fs` + `tune2fs`; filtering is done by shared `filter.sed`.
- **Risks**: Output text drift across versions/locales can break the test even if behavior is correct.
- **Study notes**: This file encodes behavior assertion through CLI text, not exit code checks.

## FILE: `sources/base-system/e2fsprogs/tests/t_ext_jnl_fail/name`
- **Purpose**: Human-readable test description: `tune2fs fail external journal`.
- **Important symbols/configuration**: No logic; metadata only.
- **Integration role**: Used by the harness in status lines (`$test_description`) to label pass/fail output.
- **Dependencies**: Harness variables (`$test_name`, `$test_description`) loaded from test directory conventions.
- **Risks**: Minimal; only reporting clarity is affected if inconsistent.
- **Study notes**: Confirms test intent is specifically failure-path validation for external journals.

## FILE: `sources/base-system/e2fsprogs/tests/t_ext_jnl_fail/script`
- **Purpose**: End-to-end regression test ensuring `tune2fs -i 0` cannot modify a journal device created via `mke2fs` with `journal_dev`.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fy` (set but not directly used in shown commands; likely harness-level convention).
  - `OUT=$test_name.log`, expected file from `expect` or `expect.gz`.
  - `MKE2FS` invocation: `-b 1024 -O journal_dev,metadata_csum -T ext4 ... 4096`.
  - Marker line `tune2fs external journal` appended to log before `TUNE2FS` call.
  - Output normalization: `sed -f $cmd_dir/filter.sed`.
  - Verification: `cmp -s` then optional `diff` on failure.
- **Dependencies**:
  - Harness-provided vars/tools: `$MKE2FS`, `$TUNE2FS`, `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`.
  - System tools: `gunzip`, `sed`, `cmp`, `diff`, `mv`, `rm`, `touch`.
- **Integration role**: Standard e2fsprogs test pattern: generate artifact, run command under test, normalize output, compare to golden file, emit `.ok` or `.failed`.
- **Risks**:
  - `gunzip < $test_dir/expect.gz > $EXP1` appears suspicious because `EXP1` is not set in this snippet; likely a typo or external definition dependency.
  - Exact-text assertions are brittle when upstream messages change.
  - No explicit exit-code assertion for `tune2fs`; behavior inferred from output text.
- **Study notes**: Core semantic check is that external journal devices are immutable by `tune2fs` for interval settings; the test validates this through expected stderr/stdout content after filtering.

