# Research: sources/base-system/libarchive/libarchive/test/test_archive_write_set_format_filter_by_ext.c

Source group: `group-003644-ea0600bce058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_archive_string_conversion.txt.Z.uu`
- **Purpose:** Uuencoded binary fixture (`begin 644 ... end`) for archive string-conversion tests.
- **Important symbols/config:** File mode `644`, payload name `test_archive_string_conversion.txt.Z`; content is encoded/compressed test data, not source logic.
- **Dependencies:** Consumed by test harness utilities that decode/extract reference files.
- **Integration role:** Supplies deterministic external input for conversion-path regression tests.
- **Risks / study notes:** Opaque fixture; hard to review semantically without decoding. Fixture drift or corruption is hard to detect by inspection alone.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_add_filter.c`
- **Purpose:** Verifies `archive_write_add_filter(a, filter_code)` across many filter IDs by writing/reading a tiny in-memory tar.
- **Important symbols/config:** `test_add_filter_by_code()`, `canAlways()`, `DEFINE_TEST(...)` per filter; special LRZIP option `lrzip:compression=none`; `buffsize=128KiB`; format forced to `ustar`.
- **Dependencies:** `test.h` helpers, libarchive read/write APIs, `canXxx()` platform probes.
- **Integration role:** Core writer-filter API coverage for numeric filter selection and round-trip correctness.
- **Risks / study notes:** Uses exact error-string matching for lzma/xz unsupported paths (brittle); platform-dependent skip behavior; notable local copyright modification (`2026 i1011`) vs upstream style.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_add_filter_by_name.c`
- **Purpose:** Same round-trip validation as above, but via `archive_write_add_filter_by_name`.
- **Important symbols/config:** `test_filter_by_name(filter_name, filter_code, can_filter_prog)`; aliases include `"b64encode"` and `"uuencode"` both expecting `ARCHIVE_FILTER_UU`.
- **Dependencies:** Same as code-based variant.
- **Integration role:** Confirms name-based filter dispatch maps to correct internal filter code and works end-to-end.
- **Risks / study notes:** Same brittle lzma/xz string checks and platform skip sensitivity; duplicated logic suggests maintenance coupling with code-based test.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_filter_option.c`
- **Purpose:** Validates return codes for `archive_write_set_filter_option`.
- **Important symbols/config:** Macro `should(...)`; `test(pristine)` runs with/without preloaded gzip filter.
- **Dependencies:** `archive_write_new`, optional `archive_write_add_filter_gzip`.
- **Integration role:** API contract test for option parsing/dispatch on filter layer.
- **Risks / study notes:** Only checks return codes (no error-string assertions); shallow semantic coverage.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_format_by_name.c`
- **Purpose:** Verifies format selection by string name, optional format-level compression options, and round-trip readback.
- **Important symbols/config:** `test_format_by_name(...)`; `dot_stored` bitmask controls expected `.` and `./file` behavior; compares magic bytes for some formats (e.g., 7zip, shar); `buffsize=1MiB`.
- **Dependencies:** write/read memory APIs, `read_open_memory_seek`, format/filter support registration.
- **Integration role:** Broad compatibility matrix for many format aliases (`ar*`, `tar*`, `iso*`, `mtree*`, `zip`, `xar`, etc.).
- **Risks / study notes:** High branching/skip complexity; some tests validate exact prefix bytes only; name-to-format mappings are easy to regress.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_format_filter_by_ext.c`
- **Purpose:** Tests extension-driven automatic format/filter selection (`..._by_ext` and `..._by_ext_def`).
- **Important symbols/config:** `test_format_filter_by_ext(output_file, format_id, filter_id, dot_stored, def_ext)`; validates resulting read filter/format IDs.
- **Dependencies:** extension parser APIs, read-back with `read_open_memory_seek`.
- **Integration role:** Exercises UX-facing “infer format/filter from filename” path.
- **Risks / study notes:** More brittle unsupported checks via exact error strings; extension heuristics are locale/path-sensitive and can vary across builds.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_format_option.c`
- **Purpose:** Checks `archive_write_set_format_option` behavior in pristine vs preconfigured writer.
- **Important symbols/config:** `known_option_rv = pristine ? ARCHIVE_FAILED : ARCHIVE_OK`; tests `iso9660:joliet`.
- **Dependencies:** optional `archive_write_set_format_iso9660`.
- **Integration role:** Format-option API contract guardrail.
- **Risks / study notes:** Comment says `ARCHIVE_WARN` while code expects `ARCHIVE_FAILED` in pristine mode—worth reconciling with current API semantics.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_option.c`
- **Purpose:** Tests combined option entrypoint `archive_write_set_option`.
- **Important symbols/config:** Loads gzip + iso9660 when not pristine; same option matrix as format-option test.
- **Dependencies:** both filter and format modules.
- **Integration role:** Verifies option routing across module namespaces through unified API.
- **Risks / study notes:** Return-code-only checks; could miss misrouted options that still return success.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_options.c`
- **Purpose:** Tests comma-separated bulk options parser `archive_write_set_options`.
- **Important symbols/config:** Asserts exact error messages for unknown module/option; covers separators, empty items, negation (`!joliet`), mixed valid/invalid.
- **Dependencies:** parser + module option handlers.
- **Integration role:** Protects user-facing options-string grammar and diagnostics.
- **Risks / study notes:** Error-string assertions are precise and can break on wording changes; good for UX stability but maintenance-heavy.

---

### `sources/base-system/libarchive/libarchive/test/test_archive_write_set_passphrase.c`
- **Purpose:** Validates passphrase setting and callback retrieval paths.
- **Important symbols/config:** Uses internal symbol `__archive_write_get_passphrase(struct archive_write *)`; rejects empty/NULL passphrases; callback `callback1` should execute once and cache.
- **Dependencies:** write API internals and ZIP format path in callback test.
- **Integration role:** Security-related API behavior check for encryption configuration.
- **Risks / study notes:** Depends on non-public internal function (tight coupling to internals); callback caching semantics are asserted explicitly.

---

### `sources/base-system/libarchive/libarchive/test/test_bad_fd.c`
- **Purpose:** Ensures opening an invalid fd (`-1`) fails with `ARCHIVE_FATAL`.
- **Important symbols/config:** `archive_read_open_fd(a, -1, 1024)` and cleanup assertions.
- **Dependencies:** read API, filter support registration.
- **Integration role:** Basic negative-path robustness guard.
- **Risks / study notes:** Minimal but valuable sanity test; does not inspect errno/message detail.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_bzip2.c`
- **Purpose:** Compatibility checks for bzip2 behavior (concatenated streams, stop at trailing non-bzip data).
- **Important symbols/config:** `compat_bzip2(name)` expects six fixed tar entries and `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** external `.tbz` fixtures, bzip2 filter support.
- **Integration role:** Cross-tool interoperability parity with `bunzip2`.
- **Risks / study notes:** Fixture-dependent; skips when bzip2 unsupported.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_bzip2_1.tbz.uu`
- **Purpose:** Uuencoded bzip2 test fixture used by `test_compat_bzip2`.
- **Important symbols/config:** Encoded file `test_compat_bzip2_1.tbz`.
- **Dependencies:** harness extraction/decoding.
- **Integration role:** Provides concatenated/structured bzip2 sample for compatibility assertions.
- **Risks / study notes:** Binary opaque; cannot reason about content changes without decode.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_bzip2_2.tbz.uu`
- **Purpose:** Second uuencoded bzip2 fixture, likely stream+trailing-garbage variant.
- **Important symbols/config:** Encoded file `test_compat_bzip2_2.tbz`.
- **Dependencies:** same extraction pipeline.
- **Integration role:** Ensures reader stops correctly at end-of-stream.
- **Risks / study notes:** Same fixture opacity/integrity concerns.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_cpio.c`
- **Purpose:** Validates cpio hardlink heuristics to avoid false hardlinks when inode values collide but link count is 1.
- **Important symbols/config:** Checks `foo1/foo2` (not hardlinks), `bar2` hardlinks to `bar1`; asserts uid/gid/mode/mtime.
- **Dependencies:** cpio fixture, full format/filter support.
- **Integration role:** Regression test for metadata interpretation correctness in cpio reader.
- **Risks / study notes:** Strongly tied to fixture metadata values; good targeted semantic test.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_cpio_1.cpio.uu`
- **Purpose:** Uuencoded cpio fixture for hardlink-heuristic test.
- **Important symbols/config:** Encoded `test_compat_cpio_1.cpio`.
- **Dependencies:** fixture extraction path.
- **Integration role:** Deterministic input representing edge-case inode/linkcount combinations.
- **Risks / study notes:** Manual review difficult without decode.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gtar.c`
- **Purpose:** GNU tar compatibility tests: long path/symlink handling and numeric field edge case (UID/GID 2097152).
- **Important symbols/config:** `test_compat_gtar_1()` and `_2()`; asserts `ARCHIVE_FORMAT_TAR_GNUTAR`.
- **Dependencies:** `.tar` fixtures, read support for all formats/filters.
- **Integration role:** Interop validation with GNU tar encoding quirks (longlink, base256/octal boundary).
- **Risks / study notes:** Metadata assertions are exact; fixture updates must preserve intended quirks.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gtar_1.tar.uu`
- **Purpose:** Uuencoded GNU tar fixture for long filename/symlink tests.
- **Important symbols/config:** Encoded `test_compat_gtar_1.tar`.
- **Dependencies:** extraction utility.
- **Integration role:** Supplies GNU longlink-style sample archive.
- **Risks / study notes:** Very large opaque payload; accidental corruption hard to spot.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gtar_2.tar.uu`
- **Purpose:** Uuencoded GNU tar fixture for UID/GID boundary parsing.
- **Important symbols/config:** Encoded `test_compat_gtar_2.tar`.
- **Dependencies:** same.
- **Integration role:** Exercises mixed numeric encoding interpretation.
- **Risks / study notes:** Opaque binary fixture; semantic intent only from companion test.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gtar_large.c`
- **Purpose:** Verifies reading a GNU pax tar entry with size >8GB using a synthetic custom reader.
- **Important symbols/config:** `test_compat_gtar_large_data[]` prefix bytes; `my_reader` + `myread`; `zero_blocks_remaining = 16777218` (2^24 + end blocks); expects size `8589934592`.
- **Dependencies:** archive read open-callback API, in-memory synthetic stream generation.
- **Integration role:** Large-file parsing stress/regression without needing a real 8GB fixture file on disk.
- **Risks / study notes:** Heavy test (many callback iterations) may be slow; content verification TODO remains unresolved (header/size tested, not full payload read).

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gzip.c`
- **Purpose:** Compatibility checks for gzip stream concatenation and trailing-garbage behavior (gunzip parity).
- **Important symbols/config:** `verify(name)` reads six expected entries, confirms `ARCHIVE_FILTER_GZIP` and ustar format.
- **Dependencies:** gzip filter support, `.tgz` fixtures.
- **Integration role:** Interop safety net for common gzip edge behavior.
- **Risks / study notes:** If gzip support is partial, test skips; variable `r` check inside loop appears stale (it checks prior support result, not per-header call result).

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gzip_1.tgz.uu`
- **Purpose:** Uuencoded gzip fixture with split/compressed segments that should concatenate on read.
- **Important symbols/config:** Encoded `test_compat_gzip_1.tgz`.
- **Dependencies:** harness extraction.
- **Integration role:** Input for multi-stream concatenation compatibility.
- **Risks / study notes:** Encoded fixture readability is low; relies on companion test for intent.

---

### `sources/base-system/libarchive/libarchive/test/test_compat_gzip_2.tgz.uu`
- **Purpose:** Uuencoded gzip fixture with extra non-gzip trailing data.
- **Important symbols/config:** Encoded `test_compat_gzip_2.tgz`.
- **Dependencies:** extraction + gzip reader behavior.
- **Integration role:** Validates stop-at-end-of-stream behavior despite appended junk.
- **Risks / study notes:** Same opaque fixture concerns; trailing junk handling is implementation-sensitive and worth keeping stable.

