# Research: sources/base-system/util-linux/tests/ts/fincore/cachestat

Source group: `group-009422-3aa0b3f9c77f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/fincore/cachestat`

- **Purpose:** Validates `fincore --cachestat` JSON output for total file size and dirty cached bytes, with kernel/feature gating for the `cachestat` syscall.
- **Important symbols/configuration:**
  - `TS_TOPDIR`, `TS_DESC`, `ts_init`, `ts_finalize`: standard util-linux ts harness setup/teardown.
  - Preconditions: `ts_check_test_command` for `TS_CMD_FINCORE` and `TS_HELPER_SYSINFO`; `ts_check_prog` for `jq`/`sed`.
  - Kernel gate: `ts_kernel_ver_lt 6 5` skips test if Linux < 6.5.
  - `PAGESIZE` from `TS_HELPER_SYSINFO pagesize`; `BLKSIZE` from `stat --file-system --format=%s`.
  - Test file content: 3 full filesystem blocks plus 20-byte append intended to dirty cache.
- **Dependencies:** bash, util-linux test harness (`functions.sh`), `fincore`, `sysinfo` helper, kernel `cachestat` support, `jq`, `sed`, `stat`, `sync`.
- **Integration role:** Acts as a targeted regression test for the new cachestat path in `fincore`, checking JSON fields (`size`, `dirty`) after controlled writes.
- **Risks/fragility:**
  - Assumes dirty append maps to exactly one page (`dirty_size == PAGESIZE`), which may be sensitive to kernel/writeback timing.
  - Uses in-place `sed` substitution on output instead of strict structured assertion; formatting changes could break validation.
  - Relies on FS block size behavior and `sync` semantics being stable in CI environments.
- **Study notes:**
  - Good example of combining deterministic file construction with post-processing normalization.
  - Confirms byte-oriented output (`--bytes`) and JSON extraction flow (`jq '.fincore[] | { total_size: .size, dirty_size: .dirty }'`).

## FILE: `sources/base-system/util-linux/tests/ts/fincore/count`

- **Purpose:** Broad functional test matrix for `fincore` counting behavior across file sizes, direct I/O vs buffered writes, sparse layouts, totals, and optional recursive scanning.
- **Important symbols/configuration:**
  - Early environment gates:
    - Skip on `tmpfs`, `overlay`, or unknown FS (`findmnt -o FSTYPE`).
    - Skip if `TS_HELPER_SYSINFO fts` is not `FTS` (known `fts_open` reliability issue).
  - Helper funcs:
    - `_dd`: wraps `dd`, captures errors.
    - `check_dd_fs_feat`: validates `dd oflag=direct,append` support.
    - `run_dd_test` / `run_dd_dd_test`: generate files and invoke `fincore` with selected columns.
    - `make_input_name`: sanitizes scenario labels into filenames.
  - Dynamic expectations:
    - Chooses expected baseline by `PAGE_SIZE` (`$TS_EXPECTED.$PAGE_SIZE` vs `.nosize`).
    - Probes whether `--recursive` is supported and appends matching expected blocks.
  - Test parameters:
    - `PAGE_SIZE`, `WINDOW_SIZE=32*1024*PAGE_SIZE`.
    - Multiple `OUT_COLUMNS` modes (`PAGES,SIZE,FILE`; `SIZE,FILE`; `PAGES,FILE`) and `--total`.
- **Dependencies:** util-linux test harness, `fincore`, `findmnt`, `sysinfo` helper, `dd`, `grep`, `sort`, shell utilities.
- **Integration role:** Serves as a comprehensive regression harness for `fincore` output semantics and exit codes under diverse I/O patterns and output modes.
- **Risks/fragility:**
  - Heavily environment-dependent (filesystem capabilities, direct I/O behavior, sparse handling, recursive feature availability).
  - Uses runtime feature probing and expected-file composition; mismatches can be subtle when platform behavior shifts.
  - Cleanup uses unquoted `$INPUT` in several places; filename sanitization reduces but does not eliminate shell-word-splitting risk if assumptions change.
- **Study notes:**
  - Demonstrates pragmatic portability strategy: skip unsupported environments rather than forcing strict universal behavior.
  - The “window size” sparse scenarios are key for understanding how `fincore` reports residency across holes and mixed write paths.


