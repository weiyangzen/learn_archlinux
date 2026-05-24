# Research: sources/base-system/libarchive/libarchive/test/test_read_format_rar5_window_buf_and_size_desync.rar.uu

Source group: `group-003662-aef2a58b8577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-003662-aef2a58b8577

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part06.rar.uu`
- **Purpose:** UU-encoded volume 6 of a split RAR5 multi-volume test archive.
- **Important symbols/config:** `begin 644 ...part06.rar`; raw fixture data only.
- **Dependencies / integration:** Coupled to sibling parts (`part01..`) and corresponding RAR5 multiarchive reader tests by basename.
- **Risks:** Missing/corrupt any part invalidates the full reconstruction path and can mask parser regressions.
- **Study notes:** Treat as immutable corpus fixture; inspect only through tests, not manual edits.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part07.rar.uu`
- **Purpose:** UU-encoded volume 7 for RAR5 multi-volume coverage.
- **Important symbols/config:** `begin 644 ...part07.rar`; no source logic.
- **Dependencies / integration:** Must align with adjacent volumes and test expectations for cross-volume continuation.
- **Risks:** Off-by-one volume handling and recovery from partial streams are key failure modes this corpus helps expose.
- **Study notes:** Useful for validating boundary transitions between compressed blocks across volume edges.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part08.rar.uu`
- **Purpose:** UU-encoded volume 8 (continuation/end segment) of RAR5 multiarchive fixture.
- **Important symbols/config:** Binary payload in uuencode container.
- **Dependencies / integration:** Consumed with preceding parts by multiarchive tests.
- **Risks:** End-of-series parsing bugs (EOF, footer, CRC) often surface at final volume.
- **Study notes:** Keep in sync with the exact expected part count in tests.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive_solid.part01.rar.uu`
- **Purpose:** Volume 1 of split **solid** RAR5 multiarchive fixture.
- **Important symbols/config:** Naming signals both split and solid compression mode.
- **Dependencies / integration:** Works with `solid.part02..part04` and solid-specific tests.
- **Risks:** Solid state propagation across files/volumes is fragile; this corpus targets that.
- **Study notes:** Good case for dictionary/state carry-over validation.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive_solid.part02.rar.uu`
- **Purpose:** Volume 2 of split solid RAR5 fixture.
- **Important symbols/config:** UU-encoded binary only.
- **Dependencies / integration:** Middle volume; verifies state continuity.
- **Risks:** Desync in solid window/dictionary after volume switch.
- **Study notes:** Pair with part01/03 when debugging wrong-output but non-fatal decode.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive_solid.part03.rar.uu`
- **Purpose:** Volume 3 of split solid RAR5 fixture.
- **Important symbols/config:** Same corpus family.
- **Dependencies / integration:** Needed for full-chain decode in solid mode tests.
- **Risks:** Header/data offset errors accumulate mid-stream in solid archives.
- **Study notes:** Useful to test resumability after skipped entry attempts.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive_solid.part04.rar.uu`
- **Purpose:** Final volume of split solid RAR5 fixture.
- **Important symbols/config:** End segment in uuencoded form.
- **Dependencies / integration:** Completes `solid.part01..04`.
- **Risks:** Finalization checks (CRC/end markers) across solid multi-volume streams.
- **Study notes:** Key for EOF correctness and trailer parsing.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiple_files.rar.uu`
- **Purpose:** Non-solid RAR5 archive with multiple files.
- **Important symbols/config:** Fixture name indicates multi-entry but single-volume scenario.
- **Dependencies / integration:** Used by tests validating per-entry metadata/data traversal.
- **Risks:** Entry ordering, per-file encryption flags, and file-count accounting.
- **Study notes:** Baseline corpus for “normal” multi-file reads.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiple_files_solid.rar.uu`
- **Purpose:** Solid variant of multiple-files RAR5 fixture.
- **Important symbols/config:** Solid compression behavior in one archive.
- **Dependencies / integration:** Complements non-solid fixture for behavior comparison.
- **Risks:** Incorrect random access/skip semantics in solid streams.
- **Study notes:** Validate that unencrypted metadata still coexists with solid-compressed data.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_nonempty_dir_stream.rar.uu`
- **Purpose:** Fixture for non-empty directory stream behavior in RAR5.
- **Important symbols/config:** Small binary corpus likely focused on directory entry semantics.
- **Dependencies / integration:** Paired with tests checking directory handling and stream flags.
- **Risks:** Misclassifying directory entries as files or mishandling embedded data.
- **Study notes:** Check entry mode/type and size semantics carefully.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_only_crypt_exfld.rar.uu`
- **Purpose:** RAR5 fixture with only crypto extra field present.
- **Important symbols/config:** `begin 644 -` (no explicit filename in uu header) is notable.
- **Dependencies / integration:** Used by tests around extra-field parsing and encryption detection.
- **Risks:** Reader may mis-handle minimal/edge extra-field sets.
- **Study notes:** Good target for metadata-encryption flag logic.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_owner.rar.uu`
- **Purpose:** Fixture for owner/group metadata decoding in RAR5.
- **Important symbols/config:** Embedded names visible (`root`, `nobody`, numeric forms).
- **Dependencies / integration:** Supports tests verifying owner/group string and numeric handling.
- **Risks:** Platform-dependent uid/gid mapping assumptions.
- **Study notes:** Ensure tests assert raw archive metadata, not local system resolution.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_readtables_overflow.rar.uu`
- **Purpose:** Malformed/hostile fixture targeting read-table overflow logic.
- **Important symbols/config:** Name indicates table parsing overflow condition.
- **Dependencies / integration:** Used in robustness/security tests.
- **Risks:** Potential OOB read/write if bounds checks regress.
- **Study notes:** Critical negative corpus for fuzz-regression protection.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_solid.rar.uu`
- **Purpose:** Standard solid RAR5 fixture (single archive).
- **Important symbols/config:** Contains multiple entries in solid block.
- **Dependencies / integration:** Baseline for solid decoding behavior.
- **Risks:** Incorrect dependency between entry decode order and data availability.
- **Study notes:** Compare against non-solid fixture to isolate solid-only bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_solid_encrypted.rar.uu`
- **Purpose:** Solid + encrypted RAR5 fixture.
- **Important symbols/config:** UU mode `0744`; encrypted data path.
- **Dependencies / integration:** Used by encryption tests (`test_read_format_rar_encryption.c`).
- **Risks:** Solid-state plus decryption interaction can produce misleading failures.
- **Study notes:** Validate both `archive_entry_is_data_encrypted` and read failure semantics.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_solid_encrypted_filenames.rar.uu`
- **Purpose:** Solid + encrypted headers/filenames RAR5 fixture.
- **Important symbols/config:** Header encryption expected; metadata unreadable without password.
- **Dependencies / integration:** Exercised by encrypted-filename test path.
- **Risks:** Fatal-header handling and encryption state reporting regressions.
- **Study notes:** Ensure reader marks both data and metadata encrypted.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_stored.rar.uu`
- **Purpose:** RAR5 “stored” (no compression) fixture.
- **Important symbols/config:** Simple payload (`helloworld.txt`) visible in encoded text.
- **Dependencies / integration:** Baseline for uncompressed decode and content integrity.
- **Risks:** Wrong method dispatch or size handling.
- **Study notes:** Useful sanity corpus before complex compression cases.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_stored_manyfiles.rar.uu`
- **Purpose:** Stored-method RAR5 fixture with many entries.
- **Important symbols/config:** Contains script/text content and long dataset for file-count/path handling.
- **Dependencies / integration:** Stress-tests iteration across many stored entries.
- **Risks:** Off-by-one entry loops, memory growth, path/encoding edge cases.
- **Study notes:** Strong corpus for performance and count assertions.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_symlink.rar.uu`
- **Purpose:** RAR5 fixture containing symlink and dirlink semantics.
- **Important symbols/config:** Entry names indicate `symlink.txt`, `dirlink`, directory target.
- **Dependencies / integration:** Used by tests asserting link type and link target parsing.
- **Risks:** Symlink vs regular file confusion; link target truncation.
- **Study notes:** Verify `archive_entry_filetype` and linkpath behavior.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_truncated_huff.rar.uu`
- **Purpose:** Corrupted/truncated Huffman stream fixture.
- **Important symbols/config:** Name indicates truncation in compressed codes.
- **Dependencies / integration:** Negative test for graceful failure in decoder.
- **Risks:** Infinite loop / overread on incomplete code tables.
- **Study notes:** Ensure failure code is stable and not ARCHIVE_OK with garbage output.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_unicode.rar.uu`
- **Purpose:** Unicode filename/content handling fixture.
- **Important symbols/config:** Contains multibyte UTF-8 names (including non-Latin and emoji-like sequences).
- **Dependencies / integration:** Tests pathname decoding and normalization correctness.
- **Risks:** Encoding regressions, replacement-char corruption, locale-dependent behavior.
- **Study notes:** Assert exact byte-level pathname strings where possible.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_unsupported_exfld.rar.uu`
- **Purpose:** Fixture with unsupported extra field in RAR5.
- **Important symbols/config:** `begin 644 -` header anomaly again; unsupported ex-field marker implied.
- **Dependencies / integration:** Robustness path for unknown extra-field handling.
- **Risks:** Reader aborting too hard vs soft-failing unexpectedly.
- **Study notes:** Confirm compatibility behavior matches test intent (ignore vs fail).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_win32.rar.uu`
- **Purpose:** RAR5 fixture for Win32-specific metadata/attributes/path behavior.
- **Important symbols/config:** Likely includes Windows path semantics and attributes.
- **Dependencies / integration:** Used by platform-neutral parser tests for Win32-origin archives.
- **Risks:** Incorrect slash/attribute interpretation on non-Windows builds.
- **Study notes:** Check mode translation and pathname canonicalization.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_window_buf_and_size_desync.rar.uu`
- **Purpose:** Crafted fixture for desynchronization between window buffer and declared size.
- **Important symbols/config:** Name indicates internal-state consistency bug target.
- **Dependencies / integration:** Security/robustness regression corpus.
- **Risks:** Memory safety issues from mismatch between logical size and buffer state.
- **Study notes:** Important for decoder invariant checks.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_compress_best.rar.uu`
- **Purpose:** RAR (legacy) fixture compressed with “best” level.
- **Important symbols/config:** Not RAR5-specific; legacy RAR compression path.
- **Dependencies / integration:** Compared with normal compression fixture for compatibility.
- **Risks:** Method/level-specific decode bugs and output mismatch.
- **Study notes:** Useful when changing generic RAR decompression code paths.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_compress_normal.rar.uu`
- **Purpose:** RAR fixture compressed at “normal” level.
- **Important symbols/config:** Companion to “compress_best”.
- **Dependencies / integration:** Ensures broad support across compression settings.
- **Risks:** Assumptions tuned to one compression profile only.
- **Study notes:** Cross-validate with best-level output equivalence.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption.c`
- **Purpose:** Core shared test logic for encrypted RAR4/RAR5 scenarios (data-only and filename/header encryption; solid/non-solid).
- **Important symbols/config:** `test_encrypted_rar_archive(...)`; expected file set `a.txt..d.txt`; passwords documented; uses `archive_read_has_encrypted_entries`, `archive_entry_is_data_encrypted`, `archive_entry_is_metadata_encrypted`; conditional skip for unsupported solid RAR4.
- **Dependencies / integration:** Depends on many fixture archives by exact filenames; uses libarchive test harness (`extract_reference_file`, `assertEqualIntA`, etc.).
- **Risks:** Logic intentionally assumes no passwords supplied, so data reads should fail for encrypted entries; behavior changes in encryption detection API will break many assertions.
- **Study notes:** This file defines expected semantics for encryption flags and failure codes across formats.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_data.c`
- **Purpose:** Verifies RAR archive with encrypted file data but unencrypted headers.
- **Important symbols/config:** Fixture `test_read_format_rar_encryption_data.rar`; expects two files (`foo.txt`, `bar.txt`) both encrypted data, metadata not encrypted; reads should return `ARCHIVE_FAILED`.
- **Dependencies / integration:** Uses generic archive read setup and encryption-status API.
- **Risks:** Sensitive to behavior of `archive_read_has_encrypted_entries` transition from DONT_KNOW to true.
- **Study notes:** Good minimal validation of data-encryption-only detection.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_data.rar.uu`
- **Purpose:** Binary fixture for `test_read_format_rar_encryption_data.c`.
- **Important symbols/config:** Contains encrypted `foo.txt` and `bar.txt` with visible headers.
- **Dependencies / integration:** Extracted by test harness via exact basename.
- **Risks:** Fixture drift invalidates expected sizes/modes in C test.
- **Study notes:** Keep immutable; test assumes password unknown and read failure.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_header.c`
- **Purpose:** Tests header-encrypted RAR behavior (AES-256), where metadata cannot be read.
- **Important symbols/config:** Expects `archive_read_next_header` => `ARCHIVE_FATAL`; metadata fields zero/NULL; both data+metadata encrypted flags true.
- **Dependencies / integration:** Fixture `test_read_format_rar_encryption_header.rar`.
- **Risks:** If parser starts partial header recovery, assertions may need updates.
- **Study notes:** Defines strict failure semantics for encrypted headers.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_header.rar.uu`
- **Purpose:** Header-encrypted RAR fixture for fatal-header path.
- **Important symbols/config:** Encrypted headers; no usable pathname/mode without password.
- **Dependencies / integration:** Consumed by previous C test.
- **Risks:** Any accidental re-generation with different encryption options will alter expected status codes.
- **Study notes:** Critical negative fixture for metadata-encryption detection.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_partially.c`
- **Purpose:** Validates mixed archive: one encrypted entry (`foo.txt`) and one plaintext (`bar.txt`).
- **Important symbols/config:** Asserts encrypted first entry fails data read; second reads 16 bytes successfully; `archive_read_has_encrypted_entries` remains true.
- **Dependencies / integration:** Fixture `test_read_format_rar_encryption_partially.rar`.
- **Risks:** Order-sensitive assertions; if fixture entry order changes, test fails.
- **Study notes:** Important for mixed-mode archives and state carry-over checks.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_encryption_partially.rar.uu`
- **Purpose:** Mixed encrypted/plaintext RAR fixture for partial-encryption test.
- **Important symbols/config:** Headers unencrypted; entry-level encryption differs.
- **Dependencies / integration:** Tied directly to previous C test’s expected entry names/sizes.
- **Risks:** Any content/ordering change breaks deterministic assertions.
- **Study notes:** Useful for regression of per-entry encryption flag reset logic.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_endarc_huge.rar.uu`
- **Purpose:** Minimal malformed corpus targeting huge/abnormal end-of-archive marker handling.
- **Important symbols/config:** Very short payload; crafted structure.
- **Dependencies / integration:** Used by parser boundary checks for end-archive block.
- **Risks:** Integer overflow or invalid seek arithmetic if end markers are trusted.
- **Study notes:** Security-focused tiny corpus.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_rar_filter.c`
- **Purpose:** Validates RAR filter decoding pipeline using known executable signature bytes.
- **Important symbols/config:** Fixture `test_read_format_rar_filter.rar`; expects `bsdcat.exe`, size `204288`; first 12 bytes match MZ header signature array.
- **Dependencies / integration:** Uses `archive_read_support_format_all/filter_all`; checks file count and EOF behavior.
- **Risks:** Filter implementation regressions may return right metadata but wrong transformed data.
- **Study notes:** Strong integration test for post-decompression filter stage correctness.

