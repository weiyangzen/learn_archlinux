# Research: sources/base-system/util-linux/tests/ts/swaplabel/swaplabel

Source group: `group-009499-bcdf4b472bbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/swaplabel/swaplabel`

**Purpose**
- Bash test script in util-linux test suite validating `mkswap` + `swaplabel` behavior around minimum swap size/page-size boundaries and stable output normalization.
- Ensures metadata (`--label`, `--uuid`) is written and that `swaplabel` can read/report it from the generated swapfile.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC`, `ts_init`, `ts_finalize`: standard util-linux test harness wiring via `functions.sh`.
- Required commands checked up front:
  - `TS_CMD_MKSWAP`
  - `TS_CMD_SWAPLABEL`
  - `TS_HELPER_SYSINFO`
  - `TS_CMD_FALLOCATE`
- Runtime-calculated limits:
  - `PAGE_SIZE` from `sysinfo pagesize`
  - `MIN_SWAP_SIZE = 10 * PAGE_SIZE`
- Test artifact:
  - `IMAGE=${TS_OUTDIR}/${TS_TESTNAME}.file`
- Fixed metadata under test:
  - label `1234567890abcdef`
  - UUID `12345678-abcd-abcd-abcd-1234567890ab`

**What the script does**
- Case 1: Creates file of `MIN_SWAP_SIZE - 1`, runs `mkswap`, then normalizes output text (`sed`) to abstract machine-specific size/path/permission details.
- Case 2: Creates file of exactly `MIN_SWAP_SIZE`, runs `mkswap`, normalizes expected “9 pages”/byte wording similarly.
- Runs `swaplabel $IMAGE` and appends stdout/stderr into harness logs (`TS_OUTPUT`, `TS_ERRLOG`).

**Dependencies**
- util-linux test harness (`functions.sh`) and its environment variables.
- External tools: `fallocate`, `mkswap`, `swaplabel`, helper `sysinfo`.
- GNU `sed -i` behavior is assumed for in-place log rewriting.

**Integration role**
- Acts as a regression/compatibility test for swap header sizing and label/UUID handling.
- Output normalization makes expected results robust across page sizes, file paths, and permission umask differences in CI.

**Risks / fragility**
- Assumes page size divisible by 1024 (`PAGE_SIZE_KB` integer math).
- `sed` patterns are string-fragile: upstream message wording changes can break golden output matching.
- Uses unquoted `$IMAGE` in some commands (`rm -f $IMAGE`, command args), safe in harness paths but stylistically brittle.
- Final cleanup is commented out (`#rm -f $IMAGE`), potentially leaving artifacts depending on harness cleanup policy.

**Study notes**
- Key behavior under test is `mkswap` effective usable size near minimum boundary (10 pages vs 9 pages usable/reporting).
- Normalization lines reveal which output fields are intentionally non-deterministic in this suite (`<swapfile>`, `<perm>`, page-based substitutions).

