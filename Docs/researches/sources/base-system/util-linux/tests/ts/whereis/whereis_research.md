# Research: sources/base-system/util-linux/tests/ts/whereis/whereis

Source group: `group-009509-e682f6fbdf03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/whereis/whereis`

### Purpose
Regression-style shell test for `whereis` in util-linux test suite. It validates that `whereis` can correctly find both binaries and manpages for command names with suffix variants (e.g., `fsck.ext4`, `python3.8`).

### Important Symbols / Configuration
- `TS_TOPDIR`, `TS_DESC`: test metadata and framework path setup.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init "$*"` / `ts_finalize`: standard test lifecycle hooks.
- `ts_check_test_command "$TS_CMD_WHEREIS"`: ensures tested command exists.
- `BIN_DIR`, `MAN_DIR`: temporary fake binary/man trees under `TS_OUTDIR`.
- `whereis` invocation:
  - `-B $BIN_DIR`: binary search path override.
  - `-M $MAN_DIR`: manpage search path override.
  - `-f $COMMAND`: terminate path lists and start command arguments.
- Success criterion: `wc -w == 3` for output tokens (`name: bin man`).

### Dependencies
- Runtime tools: `bash`, `mktemp`, `touch`, `wc`, `rm`.
- util-linux test harness environment (`functions.sh`, `TS_*` variables).
- Compression suffix handling is simulated via filenames (`.gz`, `.zst`) without real compressed content.

### Integration Role
- Lives in util-linux TS framework as a focused behavioral check for `whereis`.
- Uses isolated temp dirs, so it does not depend on host `/bin` or `/usr/share/man`.
- Emits per-command pass/fail lines to `TS_OUTPUT`, allowing harness-level aggregation.

### Risks / Fragility
- Uses unquoted variable expansions in command args (`$BIN_DIR`, `$MAN_DIR`, `$COMMAND`), generally safe here but stylistically fragile.
- `wc -w == 3` assumes stable output tokenization/format; small format changes in `whereis` could break test despite functional correctness.
- Test checks count only, not exact returned paths, so it may miss wrong-path false positives.
- Cleanup is manual (`rm -rf`); if script exits early before that line, temp dirs may remain unless harness traps cleanup.

### Study Notes
- Good example of black-box CLI testing via synthetic filesystem fixtures.
- Demonstrates how `whereis` treats dotted command names and corresponding manpage naming patterns.
- If extending, consider asserting exact output paths (not just word count) for stronger correctness guarantees.

