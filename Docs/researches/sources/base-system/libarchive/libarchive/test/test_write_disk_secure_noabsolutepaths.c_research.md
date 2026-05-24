# Research: sources/base-system/libarchive/libarchive/test/test_write_disk_secure_noabsolutepaths.c

Source group: `group-003673-26ceb0198e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_secure.c`
- **Purpose:** Regression-style coverage for `archive_write_disk` sandboxing: symlink traversal, absolute-path extraction, and interaction with unlink behavior.
- **Key symbols/config:** `ARCHIVE_EXTRACT_SECURE_SYMLINKS`, `ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS`, `ARCHIVE_EXTRACT_UNLINK`, `UMASK 022`; exercises `archive_write_header/finish_entry` and checks final filesystem state with `lstat`.
- **Dependencies/integration:** POSIX-heavy (`symlink`, `lstat`, `unlink`, optional `lchmod`), skipped on Windows; validates behavior expected by extractors that rely on write-disk hardening.
- **Risks/study notes:** Subtle mode expectations depend on umask and platform symlink mode semantics (`lchmod` availability). Good anchor test for path traversal threat model.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_secure744.c`
- **Purpose:** Reproduces GitHub issue #744: long path strings previously bypassed symlink security checks.
- **Key symbols/config:** `ARCHIVE_EXTRACT_SECURE_SYMLINKS`; iterative construction of very long path prefixes in `buff` and repeated extraction attempts expected to return `ARCHIVE_FAILED`.
- **Dependencies/integration:** Uses dynamic buffer growth pattern and `archive_entry_copy_symlink`; skipped on Windows.
- **Risks/study notes:** Boundary-sensitive test (`buff_size=8192`); useful for auditing path normalization/check loops for truncation or short-circuit bugs.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_secure745.c`
- **Purpose:** Reproduces GitHub issue #745: prevent chmod-like side effects on out-of-sandbox target via symlink alias.
- **Key symbols/config:** `ARCHIVE_EXTRACT_SECURE_SYMLINKS`; creates `sandbox/sym -> ../target`, then attempts directory extraction at `sym`.
- **Dependencies/integration:** Uses test harness helpers (`assertMakeDir`, `assertFileMode`, `assertChdir`); skipped on Windows.
- **Risks/study notes:** Expected `archive_write_header` return is `0` even while preventing permission mutation on target, so behavior check is state-based (`assertFileMode`) not only status-based.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_secure746.c`
- **Purpose:** Reproduces GitHub issue #746 for hardlink target validation (dotdot and symlink-mediated escapes).
- **Key symbols/config:** `test_write_disk_secure746a` uses `ARCHIVE_EXTRACT_SECURE_NODOTDOT`; `746b` uses `ARCHIVE_EXTRACT_SECURE_SYMLINKS`; both expect `archive_write_header` failure + `archive_write_data` fatal and unchanged target file.
- **Dependencies/integration:** Hardlink metadata via `archive_entry_copy_hardlink`; `746b` requires symlink support and is Windows-skipped.
- **Risks/study notes:** Confirms write pipeline enters fatal state after rejected hardlink target; important for caller error handling and cleanup paths.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_secure_noabsolutepaths.c`
- **Purpose:** Validates absolute-path rejection during extraction when `SECURE_NOABSOLUTEPATHS` is enabled.
- **Key symbols/config:** Builds in-memory ustar with absolute pathname under `testworkdir`; tests `archive_read_extract(..., ARCHIVE_EXTRACT_SECURE_NOABSOLUTEPATHS)` and `archive_read_extract2` with configured `archive_write_disk`.
- **Dependencies/integration:** Cross-platform unlink abstraction (`UNLINK`), path normalization (`'\\'` to `'/'`) for comparison.
- **Risks/study notes:** Uses same entry for allowed and denied extraction attempts; good to study extract idempotency and how absolute path policy is enforced in both high-level and explicit writer flows.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_sparse.c`
- **Purpose:** Ensures sparse-write option does not change API-visible behavior while preserving content/holes semantics.
- **Key symbols/config:** `ARCHIVE_EXTRACT_SPARSE`; two helpers test `archive_write_data` and `archive_write_data_block` with explicit offsets/gaps.
- **Dependencies/integration:** Verifies resulting on-disk bytes via `fread` and stat size, not internal sparse extent structures.
- **Risks/study notes:** Focuses on logical content correctness; does not assert physical block allocation, so performance/storage regressions need separate coverage.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_symlink.c`
- **Purpose:** Broad symlink creation/recreation behavior test, including ordering (target-before-link and link-before-target) and special link targets.
- **Key symbols/config:** `archive_entry_set_symlink_type` (`AE_SYMLINK_TYPE_DIRECTORY/FILE`), `archive_entry_unset_size`, mixed path forms (`.`, `..`, `/`, `d1/.` etc.).
- **Dependencies/integration:** Requires `canSymlink`; uses test helpers `assertIsSymlink`, `assertIsReg`, `assertIsDir`.
- **Risks/study notes:** Platform-specific symlink typing differences (notably Windows) are acknowledged; good map of expected normalization behaviors.

### `sources/base-system/libarchive/libarchive/test/test_write_disk_times.c`
- **Purpose:** Confirms `ARCHIVE_EXTRACT_TIME` restores timestamps correctly when atime/mtime are set, partially set, or omitted.
- **Key symbols/config:** `archive_entry_set_atime/mtime/birthtime`; FreeBSD-only high-resolution and birthtime branches.
- **Dependencies/integration:** Uses harness checks `assertFileAtime/MtimeRecent/Birthtime`; cross-platform behavior explicitly split.
- **Risks/study notes:** Time precision and birthtime semantics are OS-dependent; non-FreeBSD path skips deeper assertions.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_b64encode.c`
- **Purpose:** Round-trip test for b64encode write filter (historically mapped to `ARCHIVE_FILTER_UU` code path).
- **Key symbols/config:** `archive_write_add_filter_b64encode`, filter options (`name`, `mode`) and invalid-option rejection.
- **Dependencies/integration:** Memory-only write/read cycle over ustar payload; checks filter code/name and repeated close/free scenarios.
- **Risks/study notes:** File loop uses `i < 99` despite comment “100 files”; useful to verify expected count assumptions in nearby tests.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_bzip2.c`
- **Purpose:** Coverage for bzip2 filter with library vs external program fallback, options validation, and robustness on premature shutdown/fatal write.
- **Key symbols/config:** `archive_write_add_filter_bzip2`, `compression-level` option parsing, `canBzip2()` fallback path.
- **Dependencies/integration:** Round-trip via `archive_read_support_filter_all`; compression-size comparisons partly commented due non-determinism.
- **Risks/study notes:** Behavior diverges when external program is used (`ARCHIVE_WARN`); this file is a key reference for fallback contract expectations.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_compress.c`
- **Purpose:** Basic write/read verification for classic `compress` filter.
- **Key symbols/config:** `archive_write_add_filter_compress` with ustar entries.
- **Dependencies/integration:** Minimal happy-path coverage only; relies on `archive_read_support_filter_all` for decode.
- **Risks/study notes:** No option/error-path assertions; complements richer compressor tests but may miss edge regressions.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_gzip.c`
- **Purpose:** Comprehensive gzip filter test: round-trip integrity, option parsing, header bytes, external fallback, and cleanup paths.
- **Key symbols/config:** `compression-level`, `original-filename`, `archive_filter_code/name`, gzip header checks (`rbuff[0..3]`, `rbuff[8]`).
- **Dependencies/integration:** Uses `canGzip()` fallback to external program (`ARCHIVE_WARN`), and conditional read verification if gzip reader support is limited.
- **Risks/study notes:** Some compression-ratio assertions are intentionally disabled due data-dependent outcomes; header checks are strong regression signals.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_gzip_timestamp.c`
- **Purpose:** Verifies `gzip:timestamp` and `gzip:!timestamp` option effects on MTIME field in gzip header.
- **Key symbols/config:** Option toggles via `archive_write_set_options`; checks `buff+4` timestamp bytes.
- **Dependencies/integration:** Supports external gzip fallback; timestamp-positive assertion skipped for external program path.
- **Risks/study notes:** Tight byte-level assertions depend on producer behavior; external tool compatibility can reduce determinism.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_lrzip.c`
- **Purpose:** Validates lrzip filter via external program path and round-trip read support.
- **Key symbols/config:** `archive_write_add_filter_lrzip`/`archive_read_support_filter_lrzip` expected as `ARCHIVE_WARN`.
- **Dependencies/integration:** Hard dependency on `canLrzip()` command availability.
- **Risks/study notes:** Primarily integration coverage for program-based filter plumbing, not deep compression tuning.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_lz4.c`
- **Purpose:** Tests lz4 filter across library/external modes, option parsing, compression-level impact, and additional option-specific test cases.
- **Key symbols/config:** `archive_liblz4_version()`, `compression-level`, and helper `test_options()` with `stream-checksum`, `block-checksum`, `block-size`, `block-dependence`.
- **Dependencies/integration:** Round-trip with conditional skip if reader unsupported; multiple `DEFINE_TEST` wrappers reuse helper.
- **Risks/study notes:** Behavior varies by backend and lz4 version; one advanced option case is intentionally disabled in comments.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_lzip.c`
- **Purpose:** Round-trip and option-validation coverage for lzip filter.
- **Key symbols/config:** `archive_write_add_filter_lzip`, `compression-level` range checks (`abc`, `99`, valid `9`, low `0`).
- **Dependencies/integration:** Skips when writer or reader support missing; uses in-memory ustar payload loops.
- **Risks/study notes:** Size-comparison expectation only asserted for level 0 > default; cross-version compression variance is a recurring concern.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_lzma.c`
- **Purpose:** Equivalent coverage pattern for lzma filter: write/read, option validation, low/high levels, shutdown safety.
- **Key symbols/config:** `archive_write_add_filter_lzma`, `compression-level` handling.
- **Dependencies/integration:** Writer/reader capability checks (`ARCHIVE_FATAL`/`ARCHIVE_WARN`) gate assertions.
- **Risks/study notes:** Compression-size ordering assertions are disabled due liblzma version variability; integrity checks remain primary signal.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_lzop.c`
- **Purpose:** Lzop filter coverage with external fallback support and option parsing.
- **Key symbols/config:** `archive_write_add_filter_lzop`, options via both `archive_write_set_options` and `archive_write_set_filter_option`.
- **Dependencies/integration:** Uses `canLzop()`; read support may be partial and conditionally skipped.
- **Risks/study notes:** Compression-ratio expectation (`level 9 < default`) is asserted, but low-level comparison is disabled, reflecting backend variability.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_program.c`
- **Purpose:** Verifies generic external filter pipeline (`archive_write_add_filter_program`) using `gzip -6`.
- **Key symbols/config:** Dynamic block-size adjustment (`1024` vs `1`) based on gzip reader support quirks; checks data/metadata round-trip.
- **Dependencies/integration:** Depends on `canGzip()` and external process execution; validates interoperability with builtin gzip read support/fallback.
- **Risks/study notes:** Block padding and external tool exit-code quirks are explicitly documented; good reference for program-filter caveats.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_uuencode.c`
- **Purpose:** Basic uuencode filter round-trip plus option validation and shutdown robustness.
- **Key symbols/config:** `archive_write_add_filter_uuencode`, options `name` and `mode`, invalid-option failures.
- **Dependencies/integration:** In-memory ustar read/write cycles; checks filter code `ARCHIVE_FILTER_UU`.
- **Risks/study notes:** Mirrors b64encode structure; useful for comparing alias-like filter behaviors.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_xz.c`
- **Purpose:** XZ filter write/read coverage with option validation and varied compression levels.
- **Key symbols/config:** `archive_write_add_filter_xz`, `compression-level` value checks and repeat cycles.
- **Dependencies/integration:** Conditional skip on missing write/read support; uses generic read support paths.
- **Risks/study notes:** Multiple size-comparison assertions are commented due liblzma variability; integrity assertions are stable core.

### `sources/base-system/libarchive/libarchive/test/test_write_filter_zstd.c`
- **Purpose:** Broad zstd filter test: round-trip, option validator matrix, multi-level size ordering, and cleanup scenarios.
- **Key symbols/config:** `compression-level`, `threads`, `frame-per-file`, `min/max-frame-in/out`, optional `long` mode (`ZSTD_VERSION_NUMBER` gated), plus `HAVE_ZSTD_*` compile guards.
- **Dependencies/integration:** Requires zstd writer support; reader support may be partial and skipped.
- **Risks/study notes:** One of the richest option-API contract tests; version-dependent guards are critical when interpreting failures.

### `sources/base-system/libarchive/libarchive/test/test_write_format_7zip.c`
- **Purpose:** Core 7zip writer regression suite with helper flows (`test_basic`, `test_basic2`) and compression-mode variants.
- **Key symbols/config:** `archive_write_set_format_7zip`, format option `"compression"` (`copy`, `deflate`, `lzma1/2`, `ppmd`, `bzip2`, `zstd`), header magic check `37 7A BC AF 27 1C 00 03`.
- **Dependencies/integration:** Uses seekable memory-reader helper `read_open_memory_seek`; validates ordering, timestamps, dirs, symlink, and empty-file behavior.
- **Risks/study notes:** Entry ordering in readback is not simple insertion order for all types; test clarifies actual emitted ordering semantics.

### `sources/base-system/libarchive/libarchive/test/test_write_format_7zip_empty.c`
- **Purpose:** Verifies exact encoding for empty 7zip archives and archives containing only empty files.
- **Key symbols/config:** Hardcoded expected byte sequences/sizes (e.g., 32-byte empty archive); checks timestamp precision truncation on readback.
- **Dependencies/integration:** Uses seekable memory read path and strict binary comparisons.
- **Risks/study notes:** Byte-exact checks are high-sensitivity regressions; can fail with intentional format metadata changes.

### `sources/base-system/libarchive/libarchive/test/test_write_format_7zip_large.c`
- **Purpose:** Large payload (1 MiB) 7zip write/read integrity for multiple compression modes.
- **Key symbols/config:** `LARGE_SIZE`, helper `test_large(compression_type)`, `fill_with_pseudorandom_data`, PPMd special-case deterministic filler.
- **Dependencies/integration:** Same 7zip format-option path as basic test; validates full data equality after decompression.
- **Risks/study notes:** Buffer sizing is tight (`LARGE_SIZE + 256 KiB`), so compression-expansion edge cases are implicitly constrained by chosen data.

### `sources/base-system/libarchive/libarchive/test/test_write_format_ar.c`
- **Purpose:** Tests AR writer in SVR4/GNU and BSD variants, including long-name table handling and entry validation failures.
- **Key symbols/config:** `archive_write_set_format_ar_svr4`, `archive_write_set_format_ar_bsd`, special `//` filename table, rejection of trailing `/` and non-regular file entries.
- **Dependencies/integration:** Round-trip read verifies normalized pathnames and payloads.
- **Risks/study notes:** Includes checks on filter byte accounting (`archive_filter_bytes`), useful for downstream tooling expecting exact archive lengths.

### `sources/base-system/libarchive/libarchive/test/test_write_format_cpio.c`
- **Purpose:** High-level cpio writer behavior across ODC/NEWC plus big-entry limits for legacy variants.
- **Key symbols/config:** `test_format` + `test_big_entries`; validates mandatory metadata combinations, directory/device entry handling, and format-specific max size thresholds.
- **Dependencies/integration:** Includes deliberate archive damage to test reader recovery (`ARCHIVE_WARN` then continue).
- **Risks/study notes:** Mixes writer and reader-recovery concerns; useful but slightly overloaded test scope.

### `sources/base-system/libarchive/libarchive/test/test_write_format_cpio_empty.c`
- **Purpose:** Ensures empty ODC cpio output is exactly correct and minimal.
- **Key symbols/config:** Fixed reference string for full `TRAILER!!!` archive, 1-byte block configuration to eliminate padding ambiguity.
- **Dependencies/integration:** Pure write-side binary comparison.
- **Risks/study notes:** Very strict golden-data test; ideal canary for accidental format drift.

### `sources/base-system/libarchive/libarchive/test/test_write_format_cpio_newc.c`
- **Purpose:** Detailed structural validation of NEWC headers and alignment/padding rules.
- **Key symbols/config:** `is_hex` validator, explicit field-by-field checks (magic/mode/uid/gid/dev/ino/namesize/filesize/CRC), and trailer validation.
- **Dependencies/integration:** Direct byte parsing from generated in-memory archive.
- **Risks/study notes:** Encodes many implicit format invariants; strong reference when modifying NEWC serializer.

### `sources/base-system/libarchive/libarchive/test/test_write_format_cpio_odc.c`
- **Purpose:** Detailed ODC cpio format validation including hardlink and symlink encoding semantics.
- **Key symbols/config:** `is_octal` validator, inode relationship checks (same inode for hardlink, different for non-linked entries), symlink target-in-body behavior.
- **Dependencies/integration:** Byte-level parsing plus semantic constraints on inode remapping behavior.
- **Risks/study notes:** Comments clarify that written inode values may be synthetic; test enforces relational correctness rather than literal pass-through.

### `sources/base-system/libarchive/libarchive/test/test_write_format_gnutar.c`
- **Purpose:** GNU tar writer coverage for long path/link names, large UID/GID encoding, symlink/hardlink handling, and metadata readback.
- **Key symbols/config:** `archive_write_set_format_gnutar`, long-name constants (~1026 chars), checks GNU magic `"ustar  \0"` and binary UID/GID overflow handling.
- **Dependencies/integration:** Round-trip via generic reader; verifies that atime/ctime/birthtime are not persisted in this format while mtime is.
- **Risks/study notes:** Good canonical test for GNU extensions and metadata loss characteristics compared to richer formats (e.g., pax).

