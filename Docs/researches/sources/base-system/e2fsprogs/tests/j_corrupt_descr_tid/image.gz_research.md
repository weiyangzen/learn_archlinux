# Research: sources/base-system/e2fsprogs/tests/j_corrupt_descr_tid/image.gz

Source group: `group-001833-2b8eaa23e7a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_corrupt_descr_tid/expect`
- **Purpose:** Golden output for this regression test: two `e2fsck` runs plus one `debugfs cat /a` read.
- **Important content:** First run shows `recovering journal`; second run does not, confirming replay/idempotence behavior. Both runs must exit `0`.
- **Behavioral assertion:** File `/a` must remain readable and contain a long contiguous `a...` payload after recovery.
- **Integration role:** Compared with generated log after filtering (`filter.sed` + temp-path replacement).
- **Risks:** Very output-fragile (exact wording, pass labels, block/file counts, prompt formatting). Changes in `e2fsck`/`debugfs` messaging can fail test without semantic regression.
- **Study notes:** The tail `...aaaaadebugfs:` suggests prompt adjacency/no trailing newline in file data is part of expected behavior.

### `sources/base-system/e2fsprogs/tests/j_corrupt_descr_tid/image.gz`
- **Purpose:** Compressed ext* filesystem fixture containing the corruption scenario under test.
- **Important characteristics (observable):** Gzip blob; expands to a 2,097,152-byte image (2 MiB class fixture).
- **Dependencies:** Decompressed by script into `$TMPFILE`, then consumed by `e2fsck` and `debugfs`.
- **Integration role:** Ground-truth repro artifact for “corrupt descriptor transaction id (csum v3)” journal recovery path.
- **Risks:** Binary fixture is opaque in text review; corruption/format intent is not self-describing. Any accidental regen/tool-version drift can silently change test semantics.
- **Study notes:** For deeper research, inspect superblock/journal metadata from the decompressed image, not this compressed payload text.

### `sources/base-system/e2fsprogs/tests/j_corrupt_descr_tid/name`
- **Purpose:** Human-readable test label: `corrupt descr tid (csum v3)`.
- **Integration role:** Used by harness/reporting to describe pass/fail output.
- **Risks:** Low; mostly metadata, but wording anchors test intent for triage/search.
- **Study notes:** Confirms this case targets checksum-v3 journal descriptor TID corruption.

### `sources/base-system/e2fsprogs/tests/j_corrupt_descr_tid/script`
- **Purpose:** Custom test driver that:
  1. Skips if `debugfs` is unavailable.
  2. Decompresses `image.gz`.
  3. Runs `e2fsck` twice with `-fy -N test_filesys`.
  4. Reads `/a` via `debugfs`.
  5. Normalizes output and diffs against expected text.
- **Important symbols/configuration:** `DEBUGFS_EXE`, `FSCK`, `test_name`, `test_description`, `test_dir`, `TMPFILE`, `cmd_dir/filter.sed`, `DIFF_OPTS`, `OUT`, `EXP`.
- **Dependencies:** External tools `gzip/gunzip`, `e2fsck` (`$FSCK`), `debugfs`, `sed`, `cmp`, `diff`; relies on harness-provided env vars and being sourced (uses `return 0`).
- **Integration role:** Specialized variant of generic `run_e2fsck` flow, extended with `debugfs` content validation.
- **Risks:**
  - `expect.gz` branch writes to `$EXP1` but compares `$EXP`; likely a latent bug/typo path if compressed expected output is used.
  - `FSCK_OPT` is set but not used (hardcoded `-fy` in commands), creating config drift risk.
  - `return 0` at top requires sourced execution; standalone execution would error.
- **Study notes:** Test intent is “first pass recovers journal, second pass stays clean, data remains readable,” which is a strong regression signal for journal replay correctness.

