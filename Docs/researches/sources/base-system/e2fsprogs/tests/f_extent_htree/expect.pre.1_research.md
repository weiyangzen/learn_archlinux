# Research: sources/base-system/e2fsprogs/tests/f_extent_htree/expect.pre.1

Source group: `group-001688-795212f4d7c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/expect.1`
- **Purpose:** Golden verbose `e2fsck` output after the mutation phase, confirming filesystem repair/optimization occurred.
- **Important signals:** Includes `Pass 3A: Optimizing directories`, `FILE SYSTEM WAS MODIFIED`, inode/block stats (`352/1192`, `778/1190`), extent histogram `342/1`, and `Exit status is 0`.
- **Dependencies:** Exact `e2fsck` message format and numeric results for this test image.
- **Integration role:** Used by test harness as expected output for first post-change fsck run (`-v` path).
- **Risks:** Fragile against `e2fsck` wording/stat formatting changes, locale differences, or altered file creation/deletion counts.
- **Study notes:** This snapshot proves directory optimization and metadata rewrite happened, not just clean-check success.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/expect.2`
- **Purpose:** Golden concise second `e2fsck` output showing clean follow-up run after prior modifications.
- **Important signals:** No `Pass 3A`; compact summary line `352/1192 files ... 778/1190 blocks`; `Exit status is 0`.
- **Dependencies:** Stable short-form `e2fsck` output on second run.
- **Integration role:** Verifies idempotence/clean state after initial optimization pass.
- **Risks:** Same output-format brittleness; any behavioral drift in fsck cleanliness checks breaks match.
- **Study notes:** Pairing with `expect.1` encodes “first run modifies, second run clean” invariant.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/expect.pre.1`
- **Purpose:** Golden verbose `e2fsck` output for setup stage (before targeted deletions).
- **Important signals:** Modified filesystem, higher usage (`522/1192` inodes, `1007/1190` blocks), extent histogram `512/1`, `Pass 3A` present.
- **Dependencies:** Deterministic pre-delete image population and `e2fsck` report format.
- **Integration role:** Validates that initial image creation + first optimization completed correctly before main test action.
- **Risks:** Sensitive to file-count math in script, `mke2fs` population behavior, and fsck text changes.
- **Study notes:** Baseline is intentionally “denser” than final state; later deletion/compression should reduce counts.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/expect.pre.2`
- **Purpose:** Golden concise second setup-stage fsck output proving pre-delete filesystem is clean after first setup repair.
- **Important signals:** `522/1192 files`, `1007/1190 blocks`, `Exit status is 0`.
- **Dependencies:** Same pre-stage image determinism and short output stability.
- **Integration role:** Confirms setup stage is stable before debugfs deletions begin.
- **Risks:** Formatting/version drift in `e2fsck` compact summary.
- **Study notes:** Mirrors the two-pass pattern used again in the main phase.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/name`
- **Purpose:** Human-readable test label: `htree extent compression`.
- **Important symbols/configuration:** Consumed as `DESCRIPTION` text in script (`setup` suffix for pre-phase).
- **Dependencies:** Harness conventions for reading `name`.
- **Integration role:** Improves test logs/report readability; no behavioral effect.
- **Risks:** Minimal; only reporting/diagnostic clarity impact.
- **Study notes:** Useful anchor when correlating logs from multi-test runs.

### FILE: `sources/base-system/e2fsprogs/tests/f_extent_htree/script`
- **Purpose:** End-to-end test generator for stressing ext4 dir-index (`htree`) + extent behavior, then forcing deletions to exercise extent/directory compression paths.
- **Important symbols/configuration:**
  - `FSCK_OPT="-fyvD"`: force check, auto-fix, verbose, optimize dirs.
  - `SKIP_GUNZIP="true"`: indicates no compressed fixture unpack step.
  - `NAMELEN=250`, `BSIZE=1024`: crafted to influence dirent density and extent tree depth.
  - `NUM=$(((BSIZE / (NAMELEN + 8)) * (BSIZE / 12) * 2))`: estimates file count to exceed in-inode extent index and spill into index blocks.
  - `mke2fs -O dir_index,extent -E no_copy_xattrs -d$SRC -N$NUM $TMPFILE $NUM`: builds populated image with required features.
  - Two-phase fsck via `. $cmd_dir/run_e2fsck` using `expect.pre.*` then final `expect.*`.
  - Debugfs flow: `htree subdir` parse leaf blocks, generate `rm subdir/<file>` commands, delete one file per leaf block.
- **Dependencies:** External tools/env (`MKE2FS`, `DEBUGFS`, `e2fsck`, `grep`, `awk`, `dd`, `seq`), harness vars (`test_name`, `test_dir`, `cmd_dir`), writable temp paths.
- **Integration role:** Core reproducible workload for `f_extent_htree` test; produces image, mutates it, and validates fsck behavior against golden outputs.
- **Risks:**
  - Parsing `debugfs htree` text is brittle (`grep -A2`, `awk '/yyyyy/'`, field positions).
  - Hardcoded block/name assumptions may fail if tool output/format changes.
  - Temp-file naming with `$$` can still collide under unusual parallel execution.
  - Locale or version differences can desync expected logs.
- **Study notes:**
  - The long `y...` filenames are deliberate to reduce entries per directory block and grow tree depth.
  - Test structure encodes a lifecycle: create dense indexed dir -> fsck optimize -> targeted leaf deletions -> fsck verify compression/consistency.


