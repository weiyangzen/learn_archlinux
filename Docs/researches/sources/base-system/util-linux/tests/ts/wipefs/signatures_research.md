# Research: sources/base-system/util-linux/tests/ts/wipefs/signatures

Source group: `group-009510-3b3c232c8fb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/wipefs/signatures`

### Purpose
Data-driven test wrapper that validates `wipefs` signature detection behavior against a set of compressed fixture images, without modifying them (`--no-act`).

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC="signatures"`: test-suite metadata and root discovery.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness API.
- `ts_init`, `ts_finalize`: suite lifecycle.
- `ts_check_test_command "$TS_CMD_WIPEFS"`: requires configured `wipefs` test command.
- `ts_check_prog "xz"`: requires decompressor.
- `TS_SELF/images/*.img.xz`: fixture source location.
- `TS_OUTDIR/images/*.img`: decompressed runtime copies.
- Per-subtest flow:
  - `ts_init_subtest "$name"`
  - `"$TS_CMD_WIPEFS" --parsable --no-act "$outimg"` with stderr/stdout captured to `TS_ERRLOG` / `TS_OUTPUT`
  - `ts_finalize_subtest`

### Dependencies
- Bash, `xz`, `ls`, `sort`, `basename`.
- util-linux test harness (`functions.sh`) and harness vars (`TS_*`).
- Prebuilt compressed image fixtures under `images/`.

### Integration role
Acts as a fixture matrix test in `wipefs` test suite: each image becomes an isolated subtest, enabling broad signature-coverage checks with standardized harness logging/reporting.

### Risks / caveats
- Uses `for img in $(ls ...)`: word-splitting risk if paths contain spaces/newlines.
- Assumes matching fixtures exist; shell glob / `ls` failure behavior can vary.
- No explicit assertion on output content here; relies on harness subtest pass/fail semantics and command exit behavior.
- Decompressed images are written to output dir; storage usage may grow with fixture set size.

### Study notes
- Good example of util-linux TS harness subtest pattern.
- `--parsable --no-act` indicates focus on detection/report format, not destructive behavior.
- Useful to cross-read with expected-output checks elsewhere to see how signature correctness is asserted.

---

## FILE: `sources/base-system/util-linux/tests/ts/wipefs/wipefs`

### Purpose
Behavioral test for `wipefs --all --backup`: verifies a wiped signature byte sequence can be restored from backup at the recorded offset and then detected again by `wipefs`.

### Important symbols / configuration
- `TS_DESC="wipefs"`, harness init/finalize via `functions.sh`.
- Required commands:
  - `TS_CMD_WIPEFS`
  - `TS_CMD_MKMINIX`
- `img="$(ts_image_init 50)"`: creates test image (size from harness helper).
- `backups="$TS_OUTDIR/backups"`: backup destination.
- `"$TS_CMD_MKMINIX" "$img"`: writes a recognizable filesystem signature.
- `wipefs --all --backup="$backups" "$img"`: removes signatures + emits `.bak`.
- Backup discovery/parsing:
  - `find "$backups/" -iname "wipefs-$(basename "${img}")-*.bak"`
  - `sed 's/^.*-\(.*\).bak$/\1/'` extracts offset.
- `dd ... seek=$((OFFT)) conv=notrunc`: restores backed-up bytes at original offset.
- Final check: `wipefs -a "$img" > $TS_OUTDIR/out`; non-empty output means signature detected; writes `"OK"` to `TS_OUTPUT`.

### Dependencies
- Bash, `rm`, `mkdir`, `find`, `sed`, `dd`.
- util-linux tools under test (`wipefs`, `mkfs.minix` via `TS_CMD_MKMINIX`).
- util-linux test harness helpers and output paths.

### Integration role
Covers backup/restore workflow around destructive signature wiping, complementing detection-only tests by validating recoverability metadata (backup filename offset) and practical restoration.

### Risks / caveats
- Assumes exactly one backup file is produced; `find` result handling is not robust for multiple matches.
- Unquoted variable expansions (`${img}`, `$TS_OUTDIR/out`) could be fragile with unusual paths.
- Uses non-empty output as success criterion rather than strict expected content; may miss subtle regressions.
- `sed` offset parsing is filename-format-coupled.

### Study notes
- Demonstrates intended backup filename contract: `wipefs-<basename>-<offset>.bak`.
- Core invariant under test: bytes removed by wipe can be restored accurately enough for subsequent signature detection.
- Useful entry point for understanding `wipefs` backup semantics in util-linux tests.

