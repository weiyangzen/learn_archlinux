# Research: sources/base-system/libarchive/libarchive/test/test_read_format_xar_duplicate_filename_node.xar.uu

Source group: `group-003667-bcc7cff4769f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_g_large.c`
- **Purpose:** Regression test for PAX TAR with an extremely large global header (~4GB), ensuring reader skips it and finds no entries.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_tar_pax_g_large)`, `archive_read_support_filter_all`, `archive_read_support_format_all`, expects `ARCHIVE_FORMAT_TAR_PAX_INTERCHANGE`.
- **Dependencies:** libarchive read API + test harness (`test.h`) + fixture `test_read_format_tar_pax_g_large.tar`.
- **Integration role:** Guards against overflow/seek bugs in PAX global-header handling.
- **Risks/Study notes:** Uses `archive_read_next_header(...) != ARCHIVE_OK` (broad); does not distinguish EOF vs harder failures.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_g_large.tar.uu`
- **Purpose:** Uuencoded TAR fixture backing the large-global-header PAX test.
- **Symbols/Config:** `begin/end` uu blocks; extracted via harness `extract_reference_file`.
- **Dependencies:** `uudecode` path in test data pipeline.
- **Integration role:** Reproducible binary corpus for parser edge case.
- **Risks/Study notes:** Binary content is opaque in-source; correctness relies on fixture generation provenance.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_large_attr.c`
- **Purpose:** Verifies unknown huge PAX attribute (~8,000,000 bytes) is skipped and real file entry remains readable.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_tar_pax_large_attr)`, expects first entry metadata (`foo`, uid/uname/gname/mode), filter `ARCHIVE_FILTER_COMPRESS`.
- **Dependencies:** libarchive TAR+compress support; fixture `.tar.Z`.
- **Integration role:** Regression for large-attribute robustness in PAX extended headers.
- **Risks/Study notes:** Good metadata assertions; only one-entry scenario, so multi-entry propagation isn’t covered.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_large_attr.tar.Z.uu`
- **Purpose:** Uuencoded compressed TAR fixture with huge unknown PAX attribute.
- **Symbols/Config:** Inline decode instructions show `8000000 unknown=...` payload.
- **Dependencies:** `uudecode`, `uncompress` for human inspection.
- **Integration role:** Corpus for large-attribute parsing stress.
- **Risks/Study notes:** Very large synthetic attribute can stress memory/time paths in downstream tooling.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_negative_time.c`
- **Purpose:** Tests PAX TAR parsing of negative `atime`/`mtime` and nanosecond fields.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_tar_pax_negative_time)`, asserts exact signed timestamps and ns parts.
- **Dependencies:** libarchive TAR PAX reader, reference `.tar`.
- **Integration role:** Protects timestamp signedness/time_t parsing behavior.
- **Risks/Study notes:** Explicit values are good for regressions; portability assumptions still hinge on archive_entry integer width.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_negative_time.tar.uu`
- **Purpose:** Uuencoded TAR fixture containing negative PAX time records.
- **Symbols/Config:** Embedded PAX text lines include negative `atime`/`mtime`.
- **Dependencies:** Fixture decode/extract path.
- **Integration role:** Deterministic sample for signed timestamp parsing.
- **Risks/Study notes:** Opaque binary otherwise; tests depend on exact fixture fidelity.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_timestamps.c`
- **Purpose:** Validates behavior when PAX timestamp field is malformed/partially invalid; expects warning but still returns entry.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_tar_pax_timestamps)`, expects `ARCHIVE_WARN`, pathname `empty`, `mtime=224165920`.
- **Dependencies:** libarchive PAX parser + fixture `.tar`.
- **Integration role:** Regression for error-tolerant timestamp parsing.
- **Risks/Study notes:** Comment says “negative modification time” but test semantics are warning/fallback; comment drift may confuse maintenance.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_pax_timestamps.tar.uu`
- **Purpose:** Uuencoded TAR fixture with problematic PAX timestamp line.
- **Symbols/Config:** PAX record appears to include malformed suffix (`...mtime=...a`).
- **Dependencies:** Fixture extraction path.
- **Integration role:** Corpus for warning-path parser behavior.
- **Risks/Study notes:** Encodes nuanced malformed case; easy to break if regenerated without preserving defect.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_timestamp_overflow.c`
- **Purpose:** Ensures oversized TAR timestamp does not cause infinite loop/hang.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_tar_timestamp_overflow)`, reads one file, touches `archive_entry_mtime(ae)` without strict value assert.
- **Dependencies:** libarchive TAR reader + fixture `.tar`.
- **Integration role:** Safety regression focused on parser termination.
- **Risks/Study notes:** Only liveness is verified; correctness of converted time on 32-bit `time_t` is intentionally not asserted.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tar_timestamp_overflow.tar.uu`
- **Purpose:** Uuencoded TAR fixture with oversized timestamp field.
- **Symbols/Config:** Raw TAR bytes embedded.
- **Dependencies:** fixture decode/extract.
- **Integration role:** Reproducer for overflow-loop bug class.
- **Risks/Study notes:** Hard to audit manually; rely on test intent and history.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tbz.c`
- **Purpose:** Basic in-memory `.tbz` read test (bzip2-compressed ustar tar).
- **Symbols/Config:** Static `archive[]` bytes; `archive_read_support_filter_bzip2`; format expects `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** bzip2 support in build/runtime.
- **Integration role:** Smoke test for filter+format autodetection chain.
- **Risks/Study notes:** Skips entirely when bzip2 unavailable, reducing coverage on constrained platforms.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tgz.c`
- **Purpose:** Basic in-memory `.tgz` read test.
- **Symbols/Config:** Static gzip byte array; checks `ARCHIVE_FILTER_GZIP` and ustar format.
- **Dependencies:** gzip/deflate support.
- **Integration role:** Verifies gzip filter integration with tar format probe.
- **Risks/Study notes:** Has `ARCHIVE_WARN` skip path for partial gzip support.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tlz.c`
- **Purpose:** Basic in-memory `.tlz` (LZMA-compressed tar) read test.
- **Symbols/Config:** Static bytes; `archive_read_support_filter_lzma`; expects `ARCHIVE_FILTER_LZMA`.
- **Dependencies:** lzma filter support.
- **Integration role:** Filter-specific compatibility check.
- **Risks/Study notes:** Conditional skip means CI matrix should include lzma-enabled jobs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_txz.c`
- **Purpose:** Basic in-memory `.txz` (xz-compressed tar) read test.
- **Symbols/Config:** `archive_read_support_filter_xz`, expect `ARCHIVE_FILTER_XZ`, format ustar.
- **Dependencies:** xz filter support.
- **Integration role:** Validates xz filter dispatch and tar parsing.
- **Risks/Study notes:** Similar skip coverage caveat as other codec-gated tests.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_tz.c`
- **Purpose:** In-memory traditional UNIX `compress` (`.Z`) tar read test.
- **Symbols/Config:** Expects `ARCHIVE_FILTER_COMPRESS` and `ARCHIVE_FORMAT_TAR_USTAR`; uses `failure(...)` diagnostics.
- **Dependencies:** compress filter support.
- **Integration role:** Legacy filter compatibility regression.
- **Risks/Study notes:** Legacy formats often under-tested in modern environments; useful for preventing silent regressions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_ustar_filename.c`
- **Purpose:** Charset conversion tests for ustar filenames across locales/encodings.
- **Symbols/Config:** Multiple helpers (`..._eucJP_UTF8`, `..._CP866_KOI8R`, etc.), `archive_read_set_options("hdrcharset=...")`, locale setup via `setlocale`.
- **Dependencies:** system locales + charset conversion backend; compressed `.tar.Z` fixtures.
- **Integration role:** Cross-platform filename decoding correctness and Windows-specific behavior checks.
- **Risks/Study notes:** Heavy skip behavior if locales missing; coverage quality depends strongly on CI locale provisioning.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_ustar_filename_cp866.tar.Z.uu`
- **Purpose:** Uuencoded CP866-encoded filename fixture.
- **Symbols/Config:** Compressed ustar test corpus.
- **Dependencies:** decode/extract + compress filter.
- **Integration role:** Input corpus for `hdrcharset=CP866` conversion tests.
- **Risks/Study notes:** Encoding-sensitive fixture; accidental re-encoding would invalidate tests.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_ustar_filename_eucjp.tar.Z.uu`
- **Purpose:** Uuencoded EUC-JP filename fixture.
- **Symbols/Config:** Compressed ustar bytes.
- **Dependencies:** decode/extract + charset conversion.
- **Integration role:** Input for EUC-JP -> UTF-8/CP932 conversion paths.
- **Risks/Study notes:** Locale-dependent assertions can differ across OS behavior.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_ustar_filename_koi8r.tar.Z.uu`
- **Purpose:** Uuencoded KOI8-R filename fixture.
- **Symbols/Config:** Compressed bytes for KOI8-R path tests.
- **Dependencies:** decode/extract + KOI8-R conversion support.
- **Integration role:** Corpus for KOI8-R conversion matrix.
- **Risks/Study notes:** As above, strong environment dependence.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_warc.c`
- **Purpose:** Tests WARC reader for valid archive and malformed/incomplete archive failure.
- **Symbols/Config:** `DEFINE_TEST(test_read_format_warc)` checks two entries content; `test_read_format_warc_incomplete` expects `ARCHIVE_FATAL`.
- **Dependencies:** WARC format support in libarchive + reference `.warc` fixtures.
- **Integration role:** Functional and negative-path coverage for WARC parser.
- **Risks/Study notes:** Good payload verification; incomplete test validates fatal path but not detailed error string.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_warc.warc.uu`
- **Purpose:** Uuencoded valid WARC fixture with two text resources.
- **Symbols/Config:** Decodes to WARC records and payloads used in content assertions.
- **Dependencies:** decode/extract workflow.
- **Integration role:** Golden corpus for successful WARC parsing.
- **Risks/Study notes:** Fixture directly encodes textual payload; easy to diff when debugging.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_warc_incomplete.warc.uu`
- **Purpose:** Uuencoded malformed/incomplete WARC fixture.
- **Symbols/Config:** Used to trigger fatal header parse.
- **Dependencies:** decode/extract workflow.
- **Integration role:** Negative corpus for parser robustness.
- **Risks/Study notes:** Ensures failure handling does not over-read or mis-detect format success.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_xar.c`
- **Purpose:** Comprehensive XAR read regression suite across file types, links, compression/checksum variants, missing timestamps, duplicate nodes, large-mode errors.
- **Symbols/Config:** Large static archives (`archive1..archive14`), validators (`verify0..verify12`), orchestration helpers `verify`, `verifyB`, `verify_xattr_fstype_cleanup`, multiple `DEFINE_TEST`s.
- **Dependencies:** XAR format support; gzip/bzip2 optional filters; test harness memory-open APIs.
- **Integration role:** Core compatibility and bug-regression coverage for XAR reader semantics.
- **Risks/Study notes:** Broad but complex; codec-gated skips reduce coverage; many embedded binary blobs increase maintenance burden.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_xar_doublelink.c`
- **Purpose:** Ensures XAR entry with multiple link attributes fails with `ARCHIVE_FATAL`.
- **Symbols/Config:** Checks exact error string `"File with multiple link attributes"`.
- **Dependencies:** XAR support + fixture `test_read_format_xar_doublelink.xar`.
- **Integration role:** Security/validation regression for malformed metadata.
- **Risks/Study notes:** Error-string assertion can be brittle if wording changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_xar_doublelink.xar.uu`
- **Purpose:** Uuencoded malformed XAR with duplicate link attributes.
- **Symbols/Config:** Binary corpus for the fatal-path test.
- **Dependencies:** decode/extract path.
- **Integration role:** Reproducer fixture for link-attribute validation.
- **Risks/Study notes:** Small targeted corpus; strong coupling to parser’s validation order/message.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_xar_duplicate_filename_node.xar.uu`
- **Purpose:** Uuencoded XAR fixture containing duplicate filename node case.
- **Symbols/Config:** Consumed by `test_read_format_xar_duplicate_filename_node`.
- **Dependencies:** decode/extract path.
- **Integration role:** Ensures deterministic entry pathname resolution in malformed TOC.
- **Risks/Study notes:** Behavior may differ across parsers; this fixes libarchive expectation.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_xar_large_mode.xar.uu`
- **Purpose:** Uuencoded XAR fixture with oversized/invalid mode field.
- **Symbols/Config:** Expected to trigger `ARCHIVE_FATAL` in test.
- **Dependencies:** decode/extract.
- **Integration role:** Input-validation regression.
- **Risks/Study notes:** Filename line appears unusual (`...xar.uu` in uu header), worth checking fixture naming consistency.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip.c`
- **Purpose:** Large ZIP reader regression suite: basic parsing, Unix extra fields, length-at-end, symlinks, many codecs (ppmd/lzma/bzip2/zstd/xz), block-vs-buffer read paths, malformed crash/hang/leak regressions.
- **Symbols/Config:** Helpers `extract_one`, `extract_one_using_blocks`, `verify_basic`, codec-specific `DEFINE_TEST` cases, many fixtures.
- **Dependencies:** ZIP format + optional codec support (zlib/lzma/bzip2/zstd); test harness open/read helpers.
- **Integration role:** Primary integration safety net for ZIP reader behavior and fuzz-found bugs.
- **Risks/Study notes:** Heavy conditional paths by codec availability; several tests assert fail behavior when codecs absent. Also notable use of `char *buff[128]` as data buffers in some helpers (unusual typing).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip.zip.uu`
- **Purpose:** Uuencoded baseline ZIP fixture used in `test_basic`.
- **Symbols/Config:** Contains `dir/`, `file1`, `file2` (with intentionally bad CRC on one entry per test comment).
- **Dependencies:** decode/extract workflow.
- **Integration role:** Core corpus for basic ZIP format behavior and CRC failure path.
- **Risks/Study notes:** Designed inconsistency (bad CRC) is intentional; avoid “fixing” fixture.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_7075_utf8_paths.c`
- **Purpose:** Tests Info-ZIP Unicode Path Extra Field (`0x7075`) handling for UTF-8 names and CRC fallback behavior.
- **Symbols/Config:** `archive_entry_pathname_utf8`, Apple NFD vs non-Apple NFC checks, helper `verify`.
- **Dependencies:** UTF-8 locale availability (`en_US.UTF-8`), ZIP reader.
- **Integration role:** Ensures portable Unicode pathname decoding behavior.
- **Risks/Study notes:** Locale-gated skip; normalization differs by platform and is explicitly encoded.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_7075_utf8_paths.zip.uu`
- **Purpose:** Uuencoded ZIP fixture with Unicode-path extra fields, including one bad-name-CRC fallback case.
- **Symbols/Config:** Entries “File 1..4 …”; 4th should fall back to CDE name.
- **Dependencies:** decode/extract.
- **Integration role:** Corpus for UTF-8 path handling edge cases.
- **Risks/Study notes:** Sensitive to normalization and exact extra-field bytes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_7z_deflate.zip.uu`
- **Purpose:** Uuencoded 7-Zip-produced deflate ZIP fixture, includes symlink entries.
- **Symbols/Config:** Used by `test_read_format_zip_7z_deflate`.
- **Dependencies:** decode/extract + deflate support for symlink target decode.
- **Integration role:** Interop corpus for 7-Zip symlink semantics.
- **Risks/Study notes:** Behavior diverges if zlib absent (expected failure path tested in C file).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_7z_lzma.zip.uu`
- **Purpose:** Uuencoded 7-Zip LZMA ZIP fixture with directory/symlink hierarchy.
- **Symbols/Config:** Used by `test_read_format_zip_7z_lzma`.
- **Dependencies:** decode/extract + lzma filter support.
- **Integration role:** 7-Zip interoperability for LZMA-compressed ZIP symlink parsing.
- **Risks/Study notes:** Large fixture, codec-gated coverage.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_bz2_hang.zip.uu`
- **Purpose:** Minimal malformed bzip2 ZIP fixture designed to trigger fail-not-hang behavior.
- **Symbols/Config:** Consumed by `test_read_format_zip_bz2_hang_on_invalid`.
- **Dependencies:** bzip2 support.
- **Integration role:** Regression against decompressor hangs.
- **Risks/Study notes:** Extremely small malformed corpus can be parser-version sensitive.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_bzip2.zipx.uu`
- **Purpose:** Uuencoded ZIPX fixture with single bzip2-compressed entry.
- **Symbols/Config:** Used by `test_read_format_zip_bzip2_*_one_file`.
- **Dependencies:** decode/extract + bzip2 filter.
- **Integration role:** ZIPX bzip2 compatibility corpus.
- **Risks/Study notes:** Skip path when bzip2 unsupported.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_bzip2_multi.zipx.uu`
- **Purpose:** Uuencoded ZIPX fixture with multiple bzip2 entries.
- **Symbols/Config:** Used by multi-entry and blockread tests.
- **Dependencies:** decode/extract + bzip2 filter.
- **Integration role:** Multi-entry ZIPX bzip2 streaming correctness.
- **Risks/Study notes:** Large corpus; good for sequence/state bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_comment_stored.c`
- **Purpose:** Verifies ZIP archives with EOCD comments (including long comments) are still read correctly.
- **Symbols/Config:** `verify(refname)` runs on two fixtures; checks `file0`, `build.sh`.
- **Dependencies:** ZIP reader + seek-capable memory reader (`read_open_memory_seek`).
- **Integration role:** Regression for EOCD scanning with trailing comment bytes.
- **Risks/Study notes:** Requires seeking reader path; no streaming variant here.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_comment_stored_1.zip.uu`
- **Purpose:** Uuencoded ZIP fixture with short EOCD comment.
- **Symbols/Config:** Contains two files and sample comment text.
- **Dependencies:** decode/extract.
- **Integration role:** Baseline comment-handling corpus.
- **Risks/Study notes:** Simple control case for comment parsing.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_comment_stored_2.zip.uu`
- **Purpose:** Uuencoded ZIP fixture with very long EOCD comment (padding text).
- **Symbols/Config:** Same logical files as `_1`, much larger trailing comment.
- **Dependencies:** decode/extract.
- **Integration role:** Stress case for EOCD search bounds/logic.
- **Risks/Study notes:** Useful for off-by-one/backward-scan regressions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_data.c`
- **Purpose:** Tests ZIP entries where payload is encrypted but headers/metadata remain readable.
- **Symbols/Config:** Expects `archive_read_has_encrypted_entries` transitions (`DONT_KNOW` -> `1`), `archive_entry_is_data_encrypted=1`, metadata not encrypted, `archive_read_data` fails without password.
- **Dependencies:** ZIP reader + encrypted fixture.
- **Integration role:** Encryption capability reporting and failure behavior without decryption key.
- **Risks/Study notes:** Does not test successful decrypt path (password known but unused).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_data.zip.uu`
- **Purpose:** Uuencoded password-protected ZIP fixture (data encrypted).
- **Symbols/Config:** Contains `bar.txt` and `foo.txt`; password noted in C test.
- **Dependencies:** decode/extract.
- **Integration role:** Corpus for data-encryption metadata/reporting tests.
- **Risks/Study notes:** Fixture must preserve encryption flags exactly.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_header.c`
- **Purpose:** Tests ZIP with encrypted headers (AES), where metadata should be unavailable/invalid and operations fail fatally.
- **Symbols/Config:** Expects `ARCHIVE_FATAL` on header read, null pathname, zeroed mode/size/mtime, both `data` and `metadata` encryption flags set.
- **Dependencies:** ZIP reader + encrypted-header fixture.
- **Integration role:** Validates handling/reporting of metadata-encrypted ZIP entries.
- **Risks/Study notes:** Asserts on `ae` fields after fatal read rely on libarchive’s partial-entry behavior contract.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_header.zip.uu`
- **Purpose:** Uuencoded AES-encrypted-header ZIP fixture.
- **Symbols/Config:** Backing corpus for fatal metadata-encryption path.
- **Dependencies:** decode/extract.
- **Integration role:** Reproducer for encrypted-header failure semantics.
- **Risks/Study notes:** Highly parser-specific edge case; useful for preventing silent metadata leakage/undefined fields.

