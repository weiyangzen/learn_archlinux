# Research: sources/base-system/libarchive/libarchive/test/test_read_format_zip_with_invalid_traditional_eocd.zip.uu

Source group: `group-003669-9b758371a17b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes256_large.zip.uu`
- **Purpose:** UU-encoded ZIP fixture for WinZip AES-256 encrypted entries with large payloads.
- **Important configuration:** Used with passphrase-based ZIP decryption tests; companion C test expects 4 encrypted files (`Makefile`, `NEWS`, `README`, `config.h`) and deflate behavior.
- **Dependencies:** `extract_reference_file()`/uudecode path, ZIP AES support in libarchive, crypto backend, and zlib for successful deflate read.
- **Integration role:** Core regression fixture for “no password vs password” AES read paths and encrypted-entry metadata APIs.
- **Risks:** Large binary fixture is hard to review in diffs; accidental regeneration can silently alter expected sizes/CRC and break assertions.
- **Study notes:** Decode then inspect with `zipinfo -v` and compare file sizes/method/encryption flags to assertions in the paired test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes256_stored.zip.uu`
- **Purpose:** UU-encoded ZIP fixture for WinZip AES-256 with stored (uncompressed) data path.
- **Important configuration:** Filename indicates AES-256 + “stored” method; payload includes at least a `README` entry marker in central/local headers.
- **Dependencies:** ZIP AES decryption path (crypto backend), but not deflate decoding for data path itself.
- **Integration role:** Complements deflated AES fixtures by covering method-0 behavior.
- **Risks:** Binary-only reviewability; easy to confuse with deflated AES fixture if renamed/moved.
- **Study notes:** Validate compression method and AES extra fields after decode with `zipinfo -v`.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_winzip_aes_large.c`
- **Purpose:** Verifies reading a large WinZip AES-256 ZIP both without and with passphrase.
- **Important symbols/configuration:**  
  - `DEFINE_TEST(test_read_format_zip_winzip_aes256_large)`  
  - `archive_write_set_options(..., "zip:encryption=aes256")` as feature probe  
  - `archive_read_add_passphrase(a, "password")`  
  - Encrypted-entry checks via `archive_read_has_encrypted_entries`, `archive_entry_is_data_encrypted`, `archive_entry_is_metadata_encrypted`
- **Dependencies:** libarchive ZIP reader/writer APIs, crypto backend, zlib (`archive_zlib_version()` gates expected read success for method 8).
- **Integration role:** Exercises encrypted metadata reporting, failure mode without password, and codec-dependent behavior with password.
- **Risks:** Assertions are tightly coupled to fixture sizes and filenames; zlib-absent branch must keep exact error text in sync.
- **Study notes:** Focus on the two-pass structure (no passphrase / passphrase) and why `ARCHIVE_READ_FORMAT_ENCRYPTION_DONT_KNOW` appears before first header parse.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_with_invalid_traditional_eocd.c`
- **Purpose:** Regression for Issue 869: invalid classic EOCD should not block ZIP64 EOCD parsing.
- **Important symbols/configuration:**  
  - `DEFINE_TEST(test_read_format_zip_with_invalid_traditional_eocd)`  
  - `archive_read_support_format_zip_seekable()`  
  - `read_open_memory_seek()` with `slurpfile()` buffer
- **Dependencies:** Seekable ZIP parser path and ZIP64 central-directory logic.
- **Integration role:** Guards fallback/precedence logic between traditional EOCD and ZIP64 structures.
- **Risks:** If parser heuristics change, this can regress silently toward rejecting valid ZIP64 archives with damaged legacy footer.
- **Study notes:** The test intentionally validates two empty files and EOF only; it is about container metadata resilience, not decompression.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_with_invalid_traditional_eocd.zip.uu`
- **Purpose:** UU-encoded ZIP fixture with deliberately invalid traditional EOCD but valid ZIP64 records.
- **Important configuration:** Contains `test1.txt` and `test2.txt` as zero-length entries per paired test.
- **Dependencies:** ZIP64-aware seekable parser.
- **Integration role:** Data companion to Issue 869 regression test.
- **Risks:** Small structural corruption in wrong bytes can invalidate the intended “invalid legacy / valid ZIP64” shape.
- **Study notes:** After decoding, inspect EOCD and ZIP64 locator/record offsets with a hex viewer or `zipdetails`.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_xz_multi.zipx.uu`
- **Purpose:** UU-encoded multi-entry ZIPX fixture using XZ/LZMA-family compression.
- **Important configuration:** Embedded names are visible (`bash.bashrc`, `pacman.conf`, `profile`), indicating multi-file coverage.
- **Dependencies:** ZIPX method handling plus XZ/LZMA decoder support.
- **Integration role:** Exercises ZIPX + multi-entry traversal under non-deflate compression.
- **Risks:** Codec support varies by build; failures may be environment-driven rather than parser regressions.
- **Study notes:** Check per-entry compression method IDs and extra fields after decode; compare against any matching ZIPX/XZ test source.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zip64.c`
- **Purpose:** Tests ZIP64 reading in both seekable and streamable modes for two fixture variants.
- **Important symbols/configuration:**  
  - Helpers: `verify_file0_seek()`, `verify_file0_stream()`  
  - Tests: `test_read_format_zip_zip64a`, `test_read_format_zip_zip64b`  
  - `archive_read_support_format_zip_seekable()` vs `..._streamable()`
  - `size_known` toggles expectations for `archive_entry_size_is_set()`
- **Dependencies:** ZIP reader mode-specific logic; zlib controls whether payload content is validated (`HAVE_ZLIB_H`).
- **Integration role:** Protects subtle ZIP64 differences around where size is recorded (header vs data descriptor).
- **Risks:** Mode/permission assertions (`0660` vs `0664`) and size-known semantics are sensitive to parser behavior changes.
- **Study notes:** The key distinction is not content but metadata availability during streaming parse.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zip64a.zip.uu`
- **Purpose:** Minimal UU-encoded ZIP64 fixture variant “a”.
- **Important configuration:** Companion test treats stream mode size as unknown up front.
- **Dependencies:** ZIP64 parser in seekable and streamable code paths.
- **Integration role:** Baseline for “no initial uncompressed size” ZIP64 case.
- **Risks:** Tiny fixture means any byte drift can invalidate the specific ZIP64 descriptor pattern.
- **Study notes:** Decode and confirm path `"-"` and payload `file0\n` if inspecting manually.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zip64b.zip.uu`
- **Purpose:** Minimal UU-encoded ZIP64 fixture variant “b”.
- **Important configuration:** Companion test expects stream mode size to be known at header time.
- **Dependencies:** Same ZIP64 parser paths as `zip64a`.
- **Integration role:** Contrasts with `zip64a` to ensure both ZIP64 metadata layouts are accepted.
- **Risks:** Easy to accidentally swap fixture contents between `a` and `b`.
- **Study notes:** Validate that uncompressed size appears early while other fields may still use descriptor-at-end.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zipx_lzma_oom.c`
- **Purpose:** OOM-safety regression for ZIPX/LZMA decoder memory limit handling.
- **Important symbols/configuration:**  
  - `DEFINE_TEST(test_read_format_zip_zipx_lzma_oom)`  
  - Requires `archive_read_support_filter_lzma(a)`  
  - Expects `archive_read_data(...) == ARCHIVE_FATAL` and `archive_errno(a) == ENOMEM`
- **Dependencies:** ZIP reader + LZMA filter integration and correct liblzma memlimit propagation.
- **Integration role:** Prevents multi-GB allocation attempts from malicious LZMA properties.
- **Risks:** Platform-specific lzma availability can skip the test; skip paths can hide regressions in CI matrices without lzma.
- **Study notes:** Core invariant is graceful failure classification (`ENOMEM`) rather than successful decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zipx_lzma_oom.zipx.uu`
- **Purpose:** Tiny UU-encoded malicious ZIPX fixture for LZMA dictionary-size abuse.
- **Important configuration:** Crafted LZMA properties encode `0xFFFFFFFF`-scale dictionary intent.
- **Dependencies:** ZIPX + LZMA parser path.
- **Integration role:** Data trigger for the OOM-regression test.
- **Risks:** Over-minimized fixture can become invalid ZIPX if edited carelessly.
- **Study notes:** Keep as raw fixture; regenerate only with exact byte-level intent documented in test comment.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zstd.zipx.uu`
- **Purpose:** UU-encoded ZIPX fixture using Zstandard compression.
- **Important configuration:** Appears to include a `vimrc` entry.
- **Dependencies:** ZIPX method support and zstd decompressor availability.
- **Integration role:** Covers ZIPX+zstd decode path.
- **Risks:** Build-time zstd optionality can cause environment-sensitive outcomes.
- **Study notes:** Verify method ID and decoder dispatch target after decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_zip_zstd_multi.zipx.uu`
- **Purpose:** UU-encoded multi-file ZIPX fixture with zstd compression.
- **Important configuration:** Visible entry names include `smartd.conf`, `ts.conf`, `vimrc`.
- **Dependencies:** ZIPX multi-entry iteration + zstd codec.
- **Integration role:** Multi-entry variant for zstd ZIPX coverage.
- **Risks:** Large compressed fixture can obscure which entry triggers failures.
- **Study notes:** When debugging, extract entry-by-entry and correlate first failing header/data read.

### `sources/base-system/libarchive/libarchive/test/test_read_large.c`
- **Purpose:** Stress test for large read paths (~10 MiB) and `archive_read_data_into_fd`.
- **Important symbols/configuration:**  
  - Static buffers: `testdata`, `testdatacopy` (10 MiB), `buff` (11 MiB)  
  - `fill_with_pseudorandom_data()`  
  - Writes ustar archive in memory, reads back via two methods
- **Dependencies:** Core archive write/read APIs, ustar format support, filesystem temp file I/O.
- **Integration role:** Guards against truncation/corruption in large contiguous reads and FD-output path.
- **Risks:** Uses fixed temp filename template; relies on test harness/environment cleanup behavior.
- **Study notes:** Compare the two verification legs: direct `archive_read_data` memory compare vs `archive_read_data_into_fd` file compare.

### `sources/base-system/libarchive/libarchive/test/test_read_large_splitted_rar_aa.uu`
- **Purpose:** UU-encoded split-RAR volume segment (`..._aa`) fixture for large multipart RAR scenarios.
- **Important configuration:** First-part naming convention (`aa`) indicates multi-volume test dependency.
- **Dependencies:** RAR reader multipart assembly logic and fixture sibling parts.
- **Integration role:** Supplies realistic large split-volume data for robustness/regression tests.
- **Risks:** Single-part inspection is misleading; missing or mismatched companion parts produce false negatives.
- **Study notes:** Always treat with its complete volume set; validate sequence and checksums before parser debugging.

