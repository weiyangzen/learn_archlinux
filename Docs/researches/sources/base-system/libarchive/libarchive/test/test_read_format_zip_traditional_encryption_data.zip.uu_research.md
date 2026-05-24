# Research: sources/base-system/libarchive/libarchive/test/test_read_format_zip_traditional_encryption_data.zip.uu

Source group: `group-003668-7d73b48c6c1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_partially.c`
- **Purpose:** Verifies mixed ZIP encryption handling when one entry is plaintext (`bar.txt`) and one is encrypted (`foo.txt`), with unencrypted metadata.
- **Key symbols/config:** `DEFINE_TEST(test_read_format_zip_encryption_partially)`, `archive_read_has_encrypted_entries`, `archive_entry_is_data_encrypted`, `archive_entry_is_metadata_encrypted`, `archive_read_data`.
- **Dependencies/integration:** Uses libarchive read APIs plus `extract_reference_file` from `test.h`; ensures ZIP reader reports encryption state correctly before/after header scans.
- **Risks/study notes:** Confirms expected `ARCHIVE_FAILED` for encrypted data without password and checks state transition from `ARCHIVE_READ_FORMAT_ENCRYPTION_DONT_KNOW` to known encrypted entries.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_encryption_partially.zip.uu`
- **Purpose:** Uuencoded fixture for partial-encryption ZIP scenario used by the above test.
- **Important contents:** Contains `bar.txt` (readable) and `foo.txt` (encrypted; password noted in test as `12345678`).
- **Integration role:** Decoded by test harness via `extract_reference_file`.
- **Risks/study notes:** Binary fixture is opaque in source form; behavior expectations are defined by assertions in the `.c` test.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_extra_padding.c`
- **Purpose:** Regression test for ZIP extra-field padding tolerance (unconsumed bytes, type-0 fields, short trailing padding).
- **Key symbols/config:** `verify(struct archive *a)` helper; checks mtime/atime from UX field; runs both seeking (`archive_read_open_filename`) and streaming (`read_open_memory`) modes.
- **Dependencies/integration:** Relies on ZIP extra-field parser behavior in both readers.
- **Risks/study notes:** Guards against strict parsing regressions that reject archives with nonstandard but common padding.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_extra_padding.zip.uu`
- **Purpose:** Fixture containing crafted extra fields with valid/invalid/padded segments.
- **Integration role:** Drives parser coverage for local-header and central-directory extra-field handling.
- **Risks/study notes:** Critical for compatibility with ZIP producers that pad extra fields outside APPNOTE expectations.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename.c`
- **Purpose:** Large charset/locale conversion matrix for ZIP entry names across Japanese and Russian encodings.
- **Key symbols/config:** Many `DEFINE_TEST(...)`; frequent `setlocale(...)`, `archive_read_set_options(a, "hdrcharset=...")`; Apple-specific NFC/NFD branches via `#if defined(__APPLE__)`; checks UTF-8 flag (bit 11) behavior indirectly through fixtures.
- **Dependencies/integration:** Depends on platform locale availability and iconv-like conversion support; validates libarchive ZIP filename decoding policy (default vs forced header charset).
- **Risks/study notes:** High environment sensitivity (locale names vary by OS); many tests may skip legitimately. Good map of expected behavior for mixed-encoding ZIP interoperability.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_cp866.zip.uu`
- **Purpose:** CP866-encoded filename fixture (Cyrillic cases) for conversion tests.
- **Integration role:** Used by CP866->KOI8-R/UTF-8/CP1251 and Windows-default behavior tests.
- **Risks/study notes:** Charset correctness is validated only through expected byte-sequence path assertions in test code.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_cp932.zip.uu`
- **Purpose:** CP932/SJIS Japanese filename fixture.
- **Integration role:** Used in CP932 conversion tests to EUC-JP, UTF-8, and CP932 locale.
- **Risks/study notes:** Platform conversion libraries and normalization rules can affect outcomes.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_koi8r.zip.uu`
- **Purpose:** KOI8-R filename fixture.
- **Integration role:** Used by KOI8-R conversion tests to CP866/UTF-8/CP1251.
- **Risks/study notes:** Useful for distinguishing explicit `hdrcharset` handling from default behavior.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_utf8_jp.zip.uu`
- **Purpose:** UTF-8 Japanese filename fixture with UTF-8 flag semantics.
- **Integration role:** Validates that UTF-8 flagged entries decode correctly without forced charset, plus explicit conversion cases.
- **Risks/study notes:** Paired with Apple NFC/NFD checks in test code.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_utf8_ru.zip.uu`
- **Purpose:** UTF-8 Russian filename fixture.
- **Integration role:** Used for UTF-8 default decoding and explicit conversion to KOI8-R/CP866/CP1251.
- **Risks/study notes:** Ensures bit-11 semantics override ambiguous legacy charset assumptions.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_filename_utf8_ru2.zip.uu`
- **Purpose:** Mixed-encoding fixture (one KOI8-R-like entry, one UTF-8-flagged entry) for hybrid archive behavior.
- **Integration role:** Exercises per-entry charset decision logic.
- **Risks/study notes:** Important edge case: forced `hdrcharset` should not break UTF-8-flagged entries.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_high_compression.c`
- **Purpose:** Regression tests for truncated-output bug at end-of-entry with highly compressible deflate data (Issue 748).
- **Key symbols/config:** `test_read_format_zip_high_compression` checks two `archive_read_data_block` sizes (`262144` then remainder); `test_read_format_zip_high_compression2` synthesizes many archives via `archive_write_set_format_zip`.
- **Dependencies/integration:** Requires zlib (`archive_zlib_version()` gating).
- **Risks/study notes:** Targets boundary at internal 256 KiB buffer limits; strong guard against off-by-end decompression bugs.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_high_compression.zip.uu`
- **Purpose:** Real-world reproducer archive used for Issue 748.
- **Integration role:** Baseline fixture for deterministic regression check.
- **Risks/study notes:** Complements synthetic loop test in `.c` file.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_jar.c`
- **Purpose:** Regression for Issue 822: JAR entry with empty external attributes must still be interpreted as directory correctly.
- **Key symbols/config:** `archive_read_support_format_zip_seekable`, checks `somedir/` mode `AE_IFDIR | 0775`.
- **Dependencies/integration:** Uses seekable ZIP parser path where central directory attrs are available.
- **Risks/study notes:** Prevents MS-DOS attribute misclassification as regular file.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_jar.jar.uu`
- **Purpose:** Minimal JAR-like fixture with problematic external attribute encoding.
- **Integration role:** Input for directory-type inference regression.
- **Risks/study notes:** Small binary fixture isolates attribute-decoding bug surface.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_length_at_end.zip.uu`
- **Purpose:** ZIP fixture for “length at end” style layout (likely data descriptor/end-of-entry length handling).
- **Integration role:** Consumed by a corresponding test file outside this work item.
- **Risks/study notes:** No direct `.c` context here; treat as parser edge-case corpus.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_lzma.zipx.uu`
- **Purpose:** LZMA-compressed ZIPX fixture.
- **Integration role:** Used by ZIPX/LZMA decode tests.
- **Risks/study notes:** Exercises non-deflate compression method handling and ZIPX metadata parsing.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_lzma_alone_leak.zipx.uu`
- **Purpose:** Minimal malformed ZIPX/LZMA input likely tied to leak/crash regression.
- **Integration role:** Negative/fuzz-style corpus for robustness tests.
- **Risks/study notes:** Security-relevant: validates safe failure on malformed streams.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_lzma_multi.zipx.uu`
- **Purpose:** Multi-entry ZIPX with LZMA data for broader path coverage.
- **Integration role:** Validates repeated-entry decode and central-directory consistency under ZIPX.
- **Risks/study notes:** Larger fixture supports multi-object state-machine checks.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_lzma_stream_end.zipx.uu`
- **Purpose:** LZMA stream-end boundary fixture.
- **Integration role:** Tests correct end-of-stream detection and non-overread behavior.
- **Risks/study notes:** Useful for regressions around truncated/overlong stream termination logic.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_mac_metadata.c`
- **Purpose:** Verifies extraction of Mac metadata (AppleDouble) from ZIP when `zip:mac-ext=1` is enabled.
- **Key symbols/config:** Hardcoded expected `appledouble[]`; uses `archive_entry_mac_metadata`; zlib-dependent branch (`ARCHIVE_OK` vs `ARCHIVE_WARN` on deflate unsupported).
- **Dependencies/integration:** Requires seekable reader (`read_open_memory_seek`) and ZIP option `archive_read_set_option(a, "zip", "mac-ext", "1")`.
- **Risks/study notes:** Ensures metadata attachment to primary file entry (`file3`) is correct; tests both success and degraded-no-zlib paths.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_mac_metadata.zip.uu`
- **Purpose:** Fixture with Mac metadata sidecar (`__MACOSX` style) and target file.
- **Integration role:** Drives AppleDouble payload comparison in test.
- **Risks/study notes:** Binary fidelity matters; expected byte-for-byte metadata comparison is strict.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_malformed.c`
- **Purpose:** Robustness test ensuring a malformed ZIP sample can still be parsed to first header without failure/crash.
- **Key symbols/config:** `test_malformed1()` helper, exercised in both seeking and streaming modes.
- **Dependencies/integration:** Uses full filter/format support and memory/file opening helpers.
- **Risks/study notes:** Regression guard for tolerant parsing; limited scope (does not deeply validate payload correctness).

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_malformed1.zip.uu`
- **Purpose:** Intentionally malformed/minimal ZIP-like corpus.
- **Integration role:** Input for parser hardening test.
- **Risks/study notes:** Acts as “must not crash” artifact more than semantic correctness fixture.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_msdos.c`
- **Purpose:** Tests filetype inference when only MS-DOS attributes are present.
- **Key symbols/config:** `verify(a, streaming)` helper with diverging expectations for `def` entry; checks slash normalization and “xl extension” directory hints.
- **Dependencies/integration:** Contrasts seekable vs streaming ZIP behavior (central directory info availability).
- **Risks/study notes:** Explicitly documents unavoidable ambiguity in streaming mode.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_msdos.zip.uu`
- **Purpose:** Fixture with mixed directory/file naming patterns and DOS-only attrs (`abc`, `def`, `def/foo`, `ghi/`, `jkl`, `mno/`).
- **Integration role:** Supports inference-path comparison in `test_read_format_zip_msdos.c`.
- **Risks/study notes:** Key compatibility fixture for ZIPs lacking POSIX mode metadata.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_nested.c`
- **Purpose:** Confirms nested ZIP handling by reading inner ZIP as entry data from outer ZIP and reopening it.
- **Key symbols/config:** Reads `small.zip` bytes into heap buffer, then `read_open_memory_seek` on inner buffer; checks file names/sizes in both levels.
- **Dependencies/integration:** Demonstrates composability of libarchive read APIs for archive-in-archive workflows.
- **Risks/study notes:** Validates that entry data extraction preserves exact inner archive bytes.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_nested.zip.uu`
- **Purpose:** Outer ZIP fixture containing another ZIP (`small.zip`) plus `file.txt`.
- **Integration role:** Input for two-stage parsing in nested test.
- **Risks/study notes:** Encodes realistic packaging pattern used in distribution bundles.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_nofiletype.c`
- **Purpose:** Regression for Issue 332: bogus external file attributes (seen in some EPUB/ZIPs) should not break type inference.
- **Key symbols/config:** Checks `file1` as regular file, `dir2/` as directory despite bad attrs.
- **Dependencies/integration:** Uses seekable ZIP reader to inspect central directory.
- **Risks/study notes:** Important compatibility case for nonconforming ZIP creators.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_nofiletype.zip.uu`
- **Purpose:** Fixture with nonsensical external attrs and mixed file/dir entries.
- **Integration role:** Reproducer corpus for nofiletype regression.
- **Risks/study notes:** Parser should degrade gracefully to pathname heuristics.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_padded.c`
- **Purpose:** Verifies tolerance for ZIP padding before archive, after archive, and both.
- **Key symbols/config:** Shared `verify_padded_archive`; three tests `...padded1/2/3`.
- **Dependencies/integration:** Uses seekable ZIP path; checks central-directory lookup resilience with offset noise.
- **Risks/study notes:** Covers SFX-adjacent malformed layouts where offsets are not perfectly adjusted.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_padded1.zip.uu`
- **Purpose:** ZIP with prepended padding.
- **Integration role:** Input for front-padding tolerance test.
- **Risks/study notes:** Validates scanning/backtracking logic for central directory discovery.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_padded2.zip.uu`
- **Purpose:** ZIP with trailing padding.
- **Integration role:** Input for end-padding tolerance test.
- **Risks/study notes:** Ensures reader ignores small tail garbage.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_padded3.zip.uu`
- **Purpose:** ZIP with both front and trailing padding.
- **Integration role:** Combined-stress fixture for padding heuristics.
- **Risks/study notes:** Most permissive malformed variant among padded fixtures.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_ppmd8.zipx.uu`
- **Purpose:** ZIPX fixture using PPMd8 compression.
- **Integration role:** Positive decode coverage for PPMd8 method support.
- **Risks/study notes:** Non-deflate codec path; useful for optional-decoder compatibility validation.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_ppmd8_crash_1.zipx.uu`
- **Purpose:** Minimal malformed/crash reproducer for PPMd8 path.
- **Integration role:** Hardening/fuzz corpus.
- **Risks/study notes:** Security stability regression target (must fail safely).

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_ppmd8_crash_2.zipx.uu`
- **Purpose:** Second malformed/crash variant for PPMd8 path.
- **Integration role:** Expands malformed-state coverage beyond crash_1.
- **Risks/study notes:** Helps catch parser assumptions tied to tiny header differences.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_ppmd8_multi.zipx.uu`
- **Purpose:** Multi-entry PPMd8 ZIPX fixture.
- **Integration role:** Exercises repeated PPMd8 decoding and entry transitions.
- **Risks/study notes:** Larger corpus can expose state leakage across entries.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_sfx.c`
- **Purpose:** Verifies reading of self-extracting (SFX) ZIP with executable/stub prefix.
- **Key symbols/config:** `test_read_format_zip_sfx`; seekable ZIP reader; validates `file0` and executable `build.sh` metadata.
- **Dependencies/integration:** Confirms ZIP signature/location search can skip arbitrary preamble.
- **Risks/study notes:** Closely related to padded/front-offset logic; essential for Windows/Linux SFX compatibility.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_sfx.uu`
- **Purpose:** SFX binary fixture with non-ZIP prefix and embedded ZIP archive.
- **Integration role:** Input for SFX parsing test.
- **Risks/study notes:** Ensures reader does not assume ZIP starts at byte 0.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_symlink.zip.uu`
- **Purpose:** Fixture containing regular file plus symlink entry (`symlink`).
- **Integration role:** Used by symlink-related ZIP tests (not included in this item).
- **Risks/study notes:** Symlink semantics require careful mode/type interpretation across platforms.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_traditional_encryption_data.c`
- **Purpose:** End-to-end test for traditional PKWARE data encryption: failure without passphrase, success with passphrase list.
- **Key symbols/config:** Preflight crypto capability via `archive_write_set_options("zip:encryption=traditional")`; checks `archive_read_add_passphrase` ordering; zlib-dependent read success for deflated entries.
- **Dependencies/integration:** Combines encryption metadata checks with actual data extraction path.
- **Risks/study notes:** Distinguishes encryption capability from compression capability; good model for feature-gated tests.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_traditional_encryption_data.zip.uu`
- **Purpose:** Fixture with two traditionally encrypted files (`bar.txt`, `foo.txt`; password in test is `12345678`).
- **Integration role:** Reproducer for both no-passphrase and multi-passphrase flows.
- **Risks/study notes:** Verifies consistent encrypted-entry reporting across files.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_ux.zip.uu`
- **Purpose:** Fixture likely focused on UNIX/UX extra field timestamp metadata.
- **Integration role:** Consumed by a corresponding UX test outside this work item.
- **Risks/study notes:** Useful for validating mtime/uid/gid extra-field parsing behavior.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes.c`
- **Purpose:** Shared AES test harness for WinZip AES-128/AES-256/stored variants.
- **Key symbols/config:** `test_winzip_aes(refname, need_libz)`; crypto preflight with `zip:encryption=aes256`; no-password failure then passphrase success (`password`); optional zlib dependency based on compression type.
- **Dependencies/integration:** Validates encrypted ZIP reading across AES strengths and compression methods.
- **Risks/study notes:** Separates decryption success from decompressor availability; protects against regression in encrypted-entry metadata and read paths.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes128.zip.uu`
- **Purpose:** AES-128 encrypted ZIP fixture (README entry).
- **Integration role:** Input for `test_read_format_zip_winzip_aes128`.
- **Risks/study notes:** Deflated payload path requires zlib for successful data read after decryption.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes256.zip.uu`
- **Purpose:** AES-256 encrypted ZIP fixture (README entry).
- **Integration role:** Input for `test_read_format_zip_winzip_aes256`.
- **Risks/study notes:** Mirrors AES128 flow but covers stronger encryption variant and associated metadata parsing.

