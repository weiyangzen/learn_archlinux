# Research: sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-dir-without-write-perm.sh.stderr.exact

Source group: `group-009620-193e572f5f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-dir-without-write-perm.sh`
- **Purpose:** Reproduces permission-edge behavior (issue `#3523`) when compressing to `out/file.zst` inside a non-writable directory.
- **Important symbols/configuration:** `chmod 000 out`, `zstd file -q --trace-file-stat -o out/file.zst`, then `zstd -tq out/file.zst`; cleanup via `chmod 777 out`.
- **Dependencies:** `datagen`, `zstd` CLI, POSIX `chmod/mkdir`.
- **Integration role:** Driver script for file-stat trace/error expectations under denied-write conditions.
- **Risks:** If cleanup fails, directory may remain inaccessible and poison later tests.
- **Study notes:** Validates both write failure and follow-up test behavior on missing/blocked output.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-dir-without-write-perm.sh.stderr.exact`
- **Purpose:** Golden stderr for the above permission-denied case.
- **Important symbols/configuration:** Exact trace order; ends with `Permission denied` plus `can't stat ... -- ignored`.
- **Dependencies:** Internal `UTIL_*` file-stat tracepoints (`UTIL_stat`, `UTIL_isSameFile`, `UTIL_isRegularFile`, etc.).
- **Integration role:** Locks regression behavior for syscall/decision sequence before failure reporting.
- **Risks:** Exact matching is brittle across platform/error-text differences.
- **Study notes:** Confirms zstd attempts path checks before failing open/stat on target.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-file.sh`
- **Purpose:** Baseline compression from regular file to regular output file.
- **Important symbols/configuration:** `set -e`, source mode `642`, `--trace-file-stat`, output `-o file.zst`, verify with `zstd -tq`.
- **Dependencies:** `datagen`, `zstd`.
- **Integration role:** Canonical success-path counterpart to edge/error scenarios.
- **Risks:** Permission propagation expectations depend on platform chmod semantics.
- **Study notes:** Establishes “normal” trace + metadata-copy behavior.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-file.sh.stderr.glob`
- **Purpose:** Pattern-based expected trace for baseline file→file compression.
- **Important symbols/configuration:** Uses wildcard slots (`*`) for fd/path variability; includes `UTIL_setFileStat`, `UTIL_chmod`, `UTIL_utime`.
- **Dependencies:** File-stat internals and glob-matching test harness.
- **Integration role:** Asserts metadata handling occurs on successful file output.
- **Risks:** Trace return-value conventions (`< 0`, `< 1`) are non-obvious and easy to misread.
- **Study notes:** Observed size `65537` implies `datagen` deterministic payload for this suite.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-stdout.sh`
- **Purpose:** Compression from file input to stdout output path.
- **Important symbols/configuration:** `zstd file -cq --trace-file-stat > file.zst`.
- **Dependencies:** Shell redirection + `zstd`.
- **Integration role:** Exercises stdout-specific file-stat branch for compression.
- **Risks:** Environmental stdout handling differences can affect trace naming.
- **Study notes:** Keeps content validation separate via `zstd -tq file.zst`.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-file-to-stdout.sh.stderr.exact`
- **Purpose:** Exact trace for file-input/stdout-output compression.
- **Important symbols/configuration:** Includes `UTIL_isConsole(1)` and `UTIL_isRegularFile(/*stdout*\)` probes; no file-metadata set on output path.
- **Dependencies:** `UTIL_isConsole`, `UTIL_stat`, `UTIL_getFileSize`.
- **Integration role:** Confirms stdout path bypasses regular output-file stat/mode propagation flow.
- **Risks:** Exact stderr sensitive to trace formatting changes.
- **Study notes:** Demonstrates input size probing still occurs even with stdout output.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-stdin-to-file.sh`
- **Purpose:** Compression from stdin stream to regular file output.
- **Important symbols/configuration:** `zstd < file -q --trace-file-stat -o file.zst`.
- **Dependencies:** Shell stdin redirection, `zstd`.
- **Integration role:** Validates non-seekable/logical-stdin handling during compression.
- **Risks:** stdin source statability varies; test expects unknown-size path handling.
- **Study notes:** Complementary to file-input cases to cover all input-origin branches.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-stdin-to-file.sh.stderr.glob`
- **Purpose:** Globbed trace for stdin→file compression.
- **Important symbols/configuration:** `UTIL_getFileSize(/*stdin*\)` returns `-1`; still proceeds through output regular-file checks.
- **Dependencies:** Trace hooks + glob matcher.
- **Integration role:** Verifies graceful operation when input file size cannot be stat’d.
- **Risks:** Placeholder stdin naming (`/*stdin*\)`) may vary by environment.
- **Study notes:** Important invariant: unknown input size does not block successful output creation.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-stdin-to-stdout.sh`
- **Purpose:** Compression from stdin to stdout (fully streamed).
- **Important symbols/configuration:** `zstd < file -cq --trace-file-stat > file.zst`.
- **Dependencies:** Shell I/O redirection, `zstd`.
- **Integration role:** Pure streaming branch (no named input or output file path ownership).
- **Risks:** Stream pipeline behavior may differ under TTY/CI wrappers.
- **Study notes:** Useful for isolating console/file-descriptor detection logic.

### `sources/base-system/zstd/tests/cli-tests/file-stat/compress-stdin-to-stdout.sh.stderr.exact`
- **Purpose:** Exact trace for stdin→stdout compression.
- **Important symbols/configuration:** Checks consoles `0/1/2`, stdin size lookup fails (`-1`), stdout regular-file probe fails as expected for abstract stdout token.
- **Dependencies:** `UTIL_isConsole`, `UTIL_getFileSize`, `UTIL_isRegularFile`.
- **Integration role:** Ensures no unexpected metadata/file-stat actions are taken for pure stream endpoints.
- **Risks:** Exact matching fragile to trace text or fd-detection changes.
- **Study notes:** Good reference for minimal expected file-stat footprint.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-file-to-file.sh`
- **Purpose:** Baseline decompression from `.zst` file to output file.
- **Important symbols/configuration:** Builds `file.zst`, sets mode `642`, runs `zstd -dq --trace-file-stat file.zst` (implicit output `file`).
- **Dependencies:** `datagen`, `zstd`, shell pipeline.
- **Integration role:** Canonical decompression metadata-preservation success path.
- **Risks:** Assumes default output naming from input filename stripping.
- **Study notes:** Mirrors compress baseline to validate symmetric stat behavior.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-file-to-file.sh.stderr.glob`
- **Purpose:** Globbed expected trace for file→file decompression.
- **Important symbols/configuration:** Includes `UTIL_isDirectory(file.zst)`, same-file checks, output creation checks, `UTIL_setFileStat/UTIL_chmod/UTIL_utime`.
- **Dependencies:** Decompression path internals in file-stat layer.
- **Integration role:** Confirms metadata application to decompressed output and non-directory input guard.
- **Risks:** Return-code trace semantics may be misinterpreted during debugging.
- **Study notes:** Highlights decompression-specific prechecks (`UTIL_isDirectory`) absent in some compression traces.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-file-to-stdout.sh`
- **Purpose:** Decompress file input to stdout output.
- **Important symbols/configuration:** `zstd -dcq --trace-file-stat file.zst > file`.
- **Dependencies:** `zstd`, shell redirection.
- **Integration role:** Covers decompression branch where decoded bytes are streamed, not direct file-opened by zstd output path logic.
- **Risks:** Redirection target (`> file`) is shell-managed, so zstd’s own output-file metadata logic is bypassed.
- **Study notes:** Useful for separating zstd file-stat behavior from shell-created output files.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-file-to-stdout.sh.stderr.exact`
- **Purpose:** Exact trace for file-input/stdout-output decompression.
- **Important symbols/configuration:** Input link/console/directory checks then `UTIL_isRegularFile(/*stdout*\)` probe; no output `setFileStat`.
- **Dependencies:** `UTIL_isLink`, `UTIL_isDirectory`, `UTIL_isRegularFile`.
- **Integration role:** Guards against accidental metadata-copy attempts on stdout path.
- **Risks:** Exact golden can break on harmless trace instrumentation reorder.
- **Study notes:** Minimal decompression trace once output is treated as stdout stream.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-stdin-to-file.sh`
- **Purpose:** Decompress stdin stream to explicit file output.
- **Important symbols/configuration:** `zstd -dcq --trace-file-stat < file.zst -o file`.
- **Dependencies:** Shell stdin redirection, `zstd`.
- **Integration role:** Exercises decompression with non-stat-able input endpoint plus regular output file target.
- **Risks:** If stdin token representation changes, expected trace patterns may need updates.
- **Study notes:** Ensures same-file and output-regular-file guards still run with streamed input.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-stdin-to-file.sh.stderr.glob`
- **Purpose:** Globbed trace for stdin→file decompression.
- **Important symbols/configuration:** `UTIL_isDirectory(/*stdin*\)` and `UTIL_isSameFile(/*stdin*\, file)` both short-circuit on non-stat-able stdin; output checks proceed.
- **Dependencies:** file-stat routines + glob harness.
- **Integration role:** Verifies decompressor handles stdin source safely while still validating output destination.
- **Risks:** Glob patterns can over-match and hide subtle behavior regressions.
- **Study notes:** No metadata-copy calls shown here; focus is path-safety checks for this mode.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-stdin-to-stdout.sh`
- **Purpose:** Fully streamed decompression from stdin to stdout.
- **Important symbols/configuration:** `zstd -dcq --trace-file-stat < file.zst > file`.
- **Dependencies:** `zstd`, shell redirection.
- **Integration role:** Pure stream decompression branch counterpart to compression stream test.
- **Risks:** Runtime behavior sensitive to whether fds are TTY/pipes/files in harness.
- **Study notes:** Validates minimal checks without named input/output file metadata operations.

### `sources/base-system/zstd/tests/cli-tests/file-stat/decompress-stdin-to-stdout.sh.stderr.exact`
- **Purpose:** Exact trace for stdin→stdout decompression.
- **Important symbols/configuration:** Console checks for fds `0/1/2`; stdin directory probe fails benignly; stdout regular-file probe fails benignly.
- **Dependencies:** `UTIL_isConsole`, `UTIL_isDirectory`, `UTIL_isRegularFile`.
- **Integration role:** Regression lock for no-crash/no-metadata behavior in fully streamed mode.
- **Risks:** Exact message text/escaping (`/*stdin*\`) is formatting-fragile.
- **Study notes:** Good “lowest-assumption” trace fixture for stream-only code paths.

