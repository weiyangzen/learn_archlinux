# Research: sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_with_gnulabel.tar.uu

Source group: `group-003666-f2e4a723609c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_sfx.exe.uu`
- **Purpose:** UU-encoded Windows SFX executable fixture used to test RAR reader behavior when archive data is wrapped in a PE/SFX binary.
- **Important content:** Starts like an MZ/PE executable and includes embedded RAR-related payload data.
- **Dependencies / integration:** Consumed by a corresponding `test_read_format_rar_*` test in the libarchive test harness via `extract_reference_file`.
- **Risks / notes:** Large opaque binary fixture; easy to accidentally corrupt during line-ending or whitespace normalization.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_subblock.rar.uu`
- **Purpose:** UU-encoded RAR sample targeting subblock parsing paths.
- **Important content:** Contains a tiny RAR archive plus a short text payload.
- **Dependencies / integration:** Read by RAR format tests to validate metadata/data handling for subblocks.
- **Risks / notes:** Regression-sensitive fixture; changing a byte can invalidate the specific parser edge case.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_symlink_huge.rar.uu`
- **Purpose:** Minimal UU-encoded RAR fixture focused on huge symlink handling.
- **Important content:** Very short binary indicates crafted metadata-focused sample rather than normal file content.
- **Dependencies / integration:** Used by RAR symlink/path tests.
- **Risks / notes:** Edge-case archive likely exercises length/overflow paths; keep byte-exact.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_unicode.rar.uu`
- **Purpose:** UU-encoded RAR fixture for Unicode filename/path decoding behavior.
- **Important content:** Includes multilingual filenames and mixed metadata patterns.
- **Dependencies / integration:** Paired with RAR Unicode tests verifying charset/pathname interpretation.
- **Risks / notes:** Locale/encoding regressions often show up here; fixture integrity is critical.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_windows.rar.uu`
- **Purpose:** UU-encoded RAR sample with Windows-specific metadata/entries.
- **Important content:** Contains items like shortcut-ish metadata and Windows path semantics.
- **Dependencies / integration:** Used by Windows-compat behavior checks in RAR reader tests.
- **Risks / notes:** Parser behavior can diverge across platform assumptions (path separators, attrs).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_raw.bufr.uu`
- **Purpose:** UU-encoded BUFR-like binary used as “raw” input to ensure format auto-detection does not misclassify.
- **Important content:** Large non-archive binary blob with structured bytes.
- **Dependencies / integration:** Referenced by `test_read_format_raw.c` as `test_read_format_raw.bufr`.
- **Risks / notes:** Historically fooled tar detection; key regression fixture for sniffing logic.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_raw.c`
- **Purpose:** Validates RAW format reader behavior on plain data and compressed wrappers.
- **Important symbols/config:**  
  - `DEFINE_TEST(test_read_format_raw)`  
  - Reference files: `.data`, `.data.Z`, `.bufr`, and conditionally `.data.gz` under `#ifdef HAVE_ZLIB_H`  
  - APIs: `archive_read_support_filter_all`, `archive_read_support_format_raw`, `archive_read_set_format`, `archive_read_next_header`, `archive_read_data`
- **Dependencies / integration:** Depends on `test.h` harness, fixture extraction, and optional zlib support.
- **Risks / notes:** Tests unknown metadata semantics (size/time unset) and misdetection regressions; gzip metadata path is build-config dependent.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_raw.data.Z.uu`
- **Purpose:** UU-encoded compressed (`.Z`) fixture for RAW reader tests.
- **Integration:** Used by `test_read_format_raw.c` as `reffile2`.
- **Risks / notes:** Tiny fixture; corruption likely causes filter-detection failures.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_raw.data.gz.uu`
- **Purpose:** UU-encoded gzip fixture with metadata (name/mtime) for RAW path.
- **Integration:** Used only when `HAVE_ZLIB_H` is enabled.
- **Risks / notes:** Verifies metadata propagation (`test-file-name.data`, `mtime`); sensitive to gzip header bytes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_raw.data.uu`
- **Purpose:** UU-encoded plain data fixture (`foo\n`) for RAW baseline.
- **Integration:** First scenario in `test_read_format_raw.c`.
- **Risks / notes:** Baseline sanity fixture for RAW single-entry behavior.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar.c`
- **Purpose:** Core in-memory TAR reader conformance test across many tar entry types.
- **Important symbols/config:**  
  - `DEFINE_TEST(test_read_format_tar)`  
  - Static byte arrays (`archiveEmpty`, `archive1..6`, `archiveK`, `archivexL`)  
  - Verifier callbacks (`verify1`, `verify2`, …) and common `verify()` helper  
  - Checks filetypes (hardlink/symlink/chr/blk/dir/fifo), names, links, mode, uid/gid, mtime, format code.
- **Dependencies / integration:** Uses `test.h`, archive_read memory APIs; acts as broad regression net for tar header parsing variants.
- **Risks / notes:** Large embedded byte arrays are hard to maintain; format-specific assertions can fail if parser defaults change.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_V_negative_size.c`
- **Purpose:** Regression test for infinite-loop bug on `V` volume header with negative size.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_V_negative_size)` expects `ARCHIVE_FATAL` from `archive_read_next_header`.
- **Dependencies / integration:** Uses external fixture `test_read_format_tar_V_negative_size.tar`.
- **Risks / notes:** Guards parser forward-progress and signed-size validation logic.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_V_negative_size.tar.uu`
- **Purpose:** UU-encoded crafted tar containing problematic `V` header/size field.
- **Integration:** Fixture for the negative-size infinite-loop regression test.
- **Risks / notes:** Must remain byte-identical to reproduce the exact control-flow bug.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_acl_oob_read.c`
- **Purpose:** Regression test for out-of-bounds read in malformed PAX ACL parsing (`next_field()` zero remaining length case).
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_acl_oob_read)` loops through headers to ensure no crash.
- **Dependencies / integration:** Reads fixture `test_read_format_tar_acl_oob_read.tar`.
- **Risks / notes:** Crash-only regression style; may pass silently unless sanitizer/fuzzer context is considered.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_acl_oob_read.tar.uu`
- **Purpose:** UU-encoded crafted TAR with malformed ACL-related PAX attributes.
- **Integration:** Input for ACL OOB-read regression test.
- **Risks / notes:** Crafted malformed metadata; accidental cleanup can remove bug trigger.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_concatenated.c`
- **Purpose:** Verifies handling of concatenated tar streams with and without `read_concatenated_archives`.
- **Important symbols/config:**  
  - `DEFINE_TEST(test_read_format_tar_concatenated)`  
  - Option string: `"read_concatenated_archives"`  
  - Expected filenames: `file1` then optionally `file2`.
- **Dependencies / integration:** Reads `test_read_format_tar_concatenated.tar`.
- **Risks / notes:** Behavior is option-dependent; default EOF after first archive is intentional.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_concatenated.tar.uu`
- **Purpose:** UU-encoded tar fixture produced by concatenating two tar archives.
- **Integration:** Used by concatenated-archive option test.
- **Risks / notes:** Structural fixture; truncation can still yield first-file pass and hide second-archive regressions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_filename.c`
- **Purpose:** Ensures tar entries with empty pathname do not crash and metadata is parsed.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_empty_filename)` checks empty `archive_entry_pathname(ae)` and mode/uid/gid/mtime.
- **Dependencies / integration:** Uses fixture `test_read_format_tar_empty_filename.tar`.
- **Risks / notes:** Unusual but legal-ish edge case; protects against null/empty string handling bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_filename.tar.uu`
- **Purpose:** UU-encoded tar containing an entry with empty filename.
- **Integration:** Input for empty-filename robustness test.
- **Risks / notes:** Edge-case fixture; name-field changes will invalidate assertions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_pax.c`
- **Purpose:** Validates that a tar archive containing only a PAX global (`g`) record is treated as a valid empty tar.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_empty_pax)` expects EOF, filter `ARCHIVE_FILTER_COMPRESS`, format `ARCHIVE_FORMAT_TAR_PAX_INTERCHANGE`.
- **Dependencies / integration:** Uses compressed fixture `test_read_format_tar_empty_pax.tar.Z`.
- **Risks / notes:** Distinguishes “empty tar” vs generic “empty format” detection paths.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_pax.tar.Z.uu`
- **Purpose:** UU-encoded compressed tar containing only PAX metadata records.
- **Integration:** Fixture for empty-PAX archive detection.
- **Risks / notes:** Compression wrapper and tar content both matter for expected filter/format assertions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_with_gnulabel.c`
- **Purpose:** Ensures tar archives that contain only GNU label records are accepted as valid empty GNU tar archives.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_empty_with_gnulabel)` expects EOF with format `ARCHIVE_FORMAT_TAR_GNUTAR`.
- **Dependencies / integration:** Uses `test_read_format_tar_empty_with_gnulabel.tar`.
- **Risks / notes:** Prevents false-negative format detection on label-only archives.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_empty_with_gnulabel.tar.uu`
- **Purpose:** UU-encoded tar fixture carrying GNU label metadata and no file entries.
- **Integration:** Input for GNU-label empty archive test.
- **Risks / notes:** Massive zero/metadata-heavy fixture; accidental reformatting can break checksum/offset assumptions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_filename.c`
- **Purpose:** Charset conversion test for tar filenames with mixed encoding metadata (KOI8-R binary-like and UTF-8).
- **Important symbols/config:**  
  - `DEFINE_TEST(test_read_format_tar_filename)`  
  - Locale-specific helpers: `*_KOI8R_CP866`, `*_KOI8R_UTF8`, `*_KOI8R_CP1251`  
  - Uses `setlocale`, `archive_read_set_options(..., "hdrcharset=...")`  
  - Assertions compare exact byte sequences for pathnames.
- **Dependencies / integration:** Strong dependency on system locales and iconv/charset conversion support; fixture `test_read_format_tar_filename_koi8r.tar.Z`.
- **Risks / notes:** High platform variability; includes explicit `skipping(...)` paths when locale/conversion unavailable.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_filename_koi8r.tar.Z.uu`
- **Purpose:** UU-encoded compressed tar with two files using different filename encoding semantics.
- **Integration:** Shared fixture for charset conversion scenarios in `test_read_format_tar_filename.c`.
- **Risks / notes:** Subtle encoding bytes are the test; any normalization destroys intent.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_invalid_pax_size.c`
- **Purpose:** Regression for invalid (large negative) PAX `size=` override handling.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_tar_invalid_pax_size)` expects `ARCHIVE_FATAL`; comment references OSS-Fuzz issue.
- **Dependencies / integration:** Reads `test_read_format_tar_invalid_pax_size.tar`.
- **Risks / notes:** Signedness/overflow sanitizer-sensitive path; protects against unsafe size override behavior.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_invalid_pax_size.tar.uu`
- **Purpose:** UU-encoded crafted tar with malformed negative PAX `size` attribute.
- **Integration:** Fixture for invalid PAX size regression test.
- **Risks / notes:** Must preserve exact malformed field encoding to reproduce parser failure mode.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_mac_metadata.c`
- **Purpose:** Regression test for tar `mac-ext` behavior when AppleDouble-like `._` file with PAX path precedes a normal file with PAX header lacking path.
- **Important symbols/config:**  
  - `DEFINE_TEST(test_read_format_tar_mac_metadata)`  
  - Uses `archive_read_set_option(a, "tar", "mac-ext", "1")`  
  - Reads whole fixture via `slurpfile` + `read_open_memory_seek`  
  - Validates `archive_entry_mac_metadata()` bytes and pathname `"goodname"`.
- **Dependencies / integration:** Depends on tar reader mac metadata path, `test.h` helpers, and crafted fixture generation details (GNU tar recipe documented in comments).
- **Risks / notes:** Order-dependent metadata association bug regression; byte-for-byte metadata comparison means fixture drift will fail test.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_mac_metadata_1.tar.uu`
- **Purpose:** UU-encoded crafted tar for mac metadata regression scenario.
- **Important content:** Includes `._`-prefixed entry, PAX headers, then `goodname`; designed to verify metadata attachment to correct entry.
- **Dependencies / integration:** Consumed by `test_read_format_tar_mac_metadata.c`.
- **Risks / notes:** Crafted sequencing is the key property; reordering or tool regeneration may remove bug trigger.

