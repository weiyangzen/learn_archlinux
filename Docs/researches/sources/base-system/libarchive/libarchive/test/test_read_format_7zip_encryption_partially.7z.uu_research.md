# Research: sources/base-system/libarchive/libarchive/test/test_read_format_7zip_encryption_partially.7z.uu

Source group: `group-003653-ba16d0b4ccbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_read_format_7zip_bcj2_lzma2_1.7z.uu`
- **Purpose:** Uuencoded 7z fixture for BCJ2 + LZMA2 decoding path.
- **Important config/symbols:** Embedded as `begin ... test_read_format_7zip_bcj2_lzma2_1.7z ... end`; large binary payload.
- **Integration/risk/study notes:** Used by 7zip reader tests via `extract_reference_file`; risk is silent fixture corruption in uu text; validate with `uudecode` + `7z t`.

### `test_read_format_7zip_bcj2_lzma2_2.7z.uu`
- **Purpose:** Second BCJ2+LZMA2 fixture variant (likely different stream/header layout than `_1`).
- **Important config/symbols:** Uuencoded archive blob; same codec family, distinct bytes.
- **Integration/risk/study notes:** Regression coverage for alternate BCJ2/LZMA2 behavior; keep both fixtures to catch edge-case parser assumptions.

### `test_read_format_7zip_bcj_bzip2.7z.uu`
- **Purpose:** Fixture for BCJ preprocessor + BZip2 compression in 7z.
- **Important config/symbols:** Uuencoded `.7z` data with BCJ/BZip2 chain.
- **Integration/risk/study notes:** Ensures mixed filter+compression stacks work; risk is reduced observability without decoded sample metadata.

### `test_read_format_7zip_bcj_copy.7z.uu`
- **Purpose:** Fixture for BCJ filter with COPY (no compression) stream.
- **Important config/symbols:** Contains uuencoded 7z with executable-like data patterns (symbol table strings visible).
- **Integration/risk/study notes:** Good for testing transform-only paths; risk: architecture-specific BCJ assumptions can regress.

### `test_read_format_7zip_bcj_deflate.7z.uu`
- **Purpose:** Fixture for BCJ + Deflate chain.
- **Important config/symbols:** Uuencoded 7z payload using deflate after BCJ.
- **Integration/risk/study notes:** Covers one common filter+compress combo; watch for accidental dependence on zlib-specific behavior.

### `test_read_format_7zip_bcj_lzma1.7z.uu`
- **Purpose:** Fixture for BCJ + LZMA1 stream decoding.
- **Important config/symbols:** Uuencoded binary, likely similar content to other BCJ fixtures with different coder IDs.
- **Integration/risk/study notes:** Helps guard old-LZMA coder support; risk if LZMA1 path gets less runtime exercise than LZMA2.

### `test_read_format_7zip_bcj_lzma2.7z.uu`
- **Purpose:** Fixture for BCJ + LZMA2 stream decoding.
- **Important config/symbols:** Uuencoded 7z binary; codec chain inferred from filename.
- **Integration/risk/study notes:** Key modern BCJ path test; verify both metadata and data extraction behavior in companion tests.

### `test_read_format_7zip_bzip2.7z.uu`
- **Purpose:** Plain (non-BCJ) BZip2-in-7z fixture.
- **Important config/symbols:** Uuencoded `.7z`; includes compressed textual payload.
- **Integration/risk/study notes:** Baseline bzip2 coder coverage for 7z reader; risk if bzip2 support is optional in some builds.

### `test_read_format_7zip_copy.7z.uu`
- **Purpose:** Minimal COPY-coded 7z fixture (`file1` content).
- **Important config/symbols:** Small uuencoded archive with literal text.
- **Integration/risk/study notes:** Sanity-check for uncompressed entries; useful as low-noise debugging sample.

### `test_read_format_7zip_copy_2.7z.uu`
- **Purpose:** Second COPY-coded fixture with repetitive patterns (`a/b/c/d` sequences).
- **Important config/symbols:** Uuencoded `.7z`; likely exercises chunking/entry boundary logic.
- **Integration/risk/study notes:** Complements tiny copy sample with larger repeated data; risk of overfitting tests to highly compressible patterns.

### `test_read_format_7zip_deflate.7z.uu`
- **Purpose:** Plain deflate-in-7z fixture.
- **Important config/symbols:** Uuencoded archive blob.
- **Integration/risk/study notes:** Core deflate coder coverage for 7z; ensure failures differentiate format vs codec errors.

### `test_read_format_7zip_deflate_arm64.7z.uu`
- **Purpose:** Deflate fixture targeting ARM64-related decoding behavior.
- **Important config/symbols:** File mode `664`; uuencoded binary likely contains ARM64 code/data.
- **Integration/risk/study notes:** Architecture-focused regression input; risk if tests only run on non-ARM CI and never validate semantic intent.

### `test_read_format_7zip_deflate_powerpc.7z.uu`
- **Purpose:** Deflate fixture targeting PowerPC-related behavior.
- **Important config/symbols:** File mode `664`; uuencoded PPC-oriented payload.
- **Integration/risk/study notes:** Preserves cross-arch BCJ/decoder robustness; risk of stale fixture if parser logic evolves but platform sample doesn’t.

### `test_read_format_7zip_delta4_lzma1.7z.uu`
- **Purpose:** 7z fixture for Delta (distance 4) + LZMA1.
- **Important config/symbols:** Uuencoded stream; filename conveys delta parameter.
- **Integration/risk/study notes:** Tests delta filter parameter handling; risk: delta distance interpretation bugs are easy to miss without explicit assertions.

### `test_read_format_7zip_delta4_lzma2.7z.uu`
- **Purpose:** Delta(4) + LZMA2 variant fixture.
- **Important config/symbols:** Uuencoded archive payload.
- **Integration/risk/study notes:** Ensures both LZMA generations work with delta4; keep paired with LZMA1 to catch coder-ID branching issues.

### `test_read_format_7zip_delta_lzma1.7z.uu`
- **Purpose:** Delta + LZMA1 fixture (non-`delta4` variant).
- **Important config/symbols:** Uuencoded data; delta config inferred from test name.
- **Integration/risk/study notes:** Covers additional delta parameterization path; risk if tests don’t assert decoded content correctness.

### `test_read_format_7zip_delta_lzma2.7z.uu`
- **Purpose:** Delta + LZMA2 companion fixture.
- **Important config/symbols:** Uuencoded `.7z` blob.
- **Integration/risk/study notes:** Important for modern delta+LZMA2 support; corrupted uu lines can create hard-to-diagnose false negatives.

### `test_read_format_7zip_empty_archive.7z.uu`
- **Purpose:** Empty 7z archive fixture.
- **Important config/symbols:** Extremely small uuencoded payload.
- **Integration/risk/study notes:** Verifies EOF handling and zero-entry behavior; useful sentinel for parser control-flow regressions.

### `test_read_format_7zip_empty_file.7z.uu`
- **Purpose:** 7z fixture containing an empty file entry.
- **Important config/symbols:** Small uuencoded archive with filename metadata only.
- **Integration/risk/study notes:** Distinguishes “empty archive” vs “archive with empty entry”; key for entry counting and size checks.

### `test_read_format_7zip_encryption.7z.uu`
- **Purpose:** AES-256 encrypted-data fixture with unencrypted headers.
- **Important config/symbols:** Referenced by encryption tests; password documented in test code (`12345678`).
- **Integration/risk/study notes:** Used to verify encrypted data detection and read failure without password.

### `test_read_format_7zip_encryption_data.c`
- **Purpose:** Validates behavior for encrypted **data** with readable headers.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_7zip_encryption_data)`, `archive_read_has_encrypted_entries`, `archive_entry_is_data_encrypted`, expects `ARCHIVE_FAILED` on `archive_read_data`.
- **Dependencies/integration:** Uses `test.h` harness + libarchive read APIs; tied to `test_read_format_7zip_encryption.7z`.
- **Risks/study notes:** Asserts exact mode/mtime/size/path; brittle if fixture regenerated. Good reference for encryption-state API semantics.

### `test_read_format_7zip_encryption_header.7z.uu`
- **Purpose:** AES-256 fixture with **encrypted headers**.
- **Important config/symbols:** Uuencoded archive, consumed by header-encryption test.
- **Integration/risk/study notes:** Exercises metadata-unavailable path; critical for distinguishing data vs metadata encryption flags.

### `test_read_format_7zip_encryption_header.c`
- **Purpose:** Confirms fatal behavior when 7z headers are encrypted and password is absent.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_7zip_encryption_header)`, expects `ARCHIVE_FATAL` from `archive_read_next_header`, metadata fields zero/null, both encryption flags set.
- **Dependencies/integration:** libarchive read API + test harness, fixture `...encryption_header.7z`.
- **Risks/study notes:** Uses `ae` even after fatal header parse; intentional contract test for partial entry state.

### `test_read_format_7zip_encryption_partially.7z.uu`
- **Purpose:** Mixed archive fixture: one unencrypted file, one encrypted file.
- **Important config/symbols:** Uuencoded binary with headers unencrypted.
- **Integration/risk/study notes:** Supports dynamic `has_encrypted_entries` transition checks.

### `test_read_format_7zip_encryption_partially.c`
- **Purpose:** Tests mixed encrypted/unencrypted entries in one archive.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_7zip_encryption_partially)`, checks `archive_read_has_encrypted_entries` before/after encrypted member, verifies `ARCHIVE_FAILED` only on encrypted data read.
- **Dependencies/integration:** libarchive read API + fixture `...encryption_partially.7z`.
- **Risks/study notes:** Wrapped in `if (archive_read_next_header == ARCHIVE_OK)`; if first step fails, most assertions are skipped.

### `test_read_format_7zip_entries_oom.7z.uu`
- **Purpose:** Malicious/truncated header fixture for OOM regression.
- **Important config/symbols:** Declares absurd file count relative to header bytes.
- **Integration/risk/study notes:** Designed to trigger historical huge allocation path; should now fail fast.

### `test_read_format_7zip_entries_oom.c`
- **Purpose:** Regression test for issue where parser attempted ~2.5 GiB `calloc`.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_7zip_entries_oom)`, expects `ARCHIVE_FATAL` at `archive_read_next_header`; comment explains `kEmptyStream` bitmap bound (`8 * header_bytes_remaining`).
- **Dependencies/integration:** libarchive parser hardening behavior, fixture `...entries_oom.7z`.
- **Risks/study notes:** High-security-value test; preserves memory-safety invariant during header parsing.

### `test_read_format_7zip_extract_second.7z.uu`
- **Purpose:** Fixture likely used to validate extraction/reading of non-first entry.
- **Important config/symbols:** Uuencoded `.7z`; filename indicates “extract second” scenario.
- **Integration/risk/study notes:** Guards iterator/seek logic across multiple members; ensure companion test asserts ordering and content.

### `test_read_format_7zip_issue2765.7z.uu`
- **Purpose:** Reproducer sample from GitHub issue #2765.
- **Important config/symbols:** Very small/malformed blob (looks nonstandard for 7z header).
- **Integration/risk/study notes:** Negative test input to ensure robust rejection.

### `test_read_format_7zip_issue2765.c`
- **Purpose:** Confirms malformed issue-2765 sample fails safely.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_7zip_issue2765)`, expects `ARCHIVE_FATAL` on `archive_read_open_filename` and subsequent `archive_read_next_header`, `archive_file_count == 0`.
- **Dependencies/integration:** libarchive open/parse error path + fixture `...issue2765.7z`.
- **Risks/study notes:** Good guard against crash-on-open regressions.

### `test_read_format_7zip_lzma1.7z.uu`
- **Purpose:** Plain LZMA1-in-7z fixture.
- **Important config/symbols:** Uuencoded payload.
- **Integration/risk/study notes:** Baseline legacy-LZMA coder coverage.

### `test_read_format_7zip_lzma1_2.7z.uu`
- **Purpose:** Second LZMA1 fixture variant.
- **Important config/symbols:** Small uuencoded stream distinct from main `lzma1` sample.
- **Integration/risk/study notes:** Adds structural diversity for same coder path.

### `test_read_format_7zip_lzma1_lzma2.7z.uu`
- **Purpose:** Mixed-coder fixture combining LZMA1 and LZMA2.
- **Important config/symbols:** Uuencoded archive with multiple coder types.
- **Integration/risk/study notes:** Validates per-entry/per-folder coder switching in parser.

### `test_read_format_7zip_lzma2.7z.uu`
- **Purpose:** Plain LZMA2-in-7z fixture.
- **Important config/symbols:** Uuencoded payload.
- **Integration/risk/study notes:** Core modern 7z decompression path coverage.

### `test_read_format_7zip_lzma2_arm.7z.uu`
- **Purpose:** LZMA2 fixture targeting ARM-specific behavior.
- **Important config/symbols:** Uuencoded archive, mode `664`.
- **Integration/risk/study notes:** Cross-architecture regression coverage; ensure tests run where intended.

### `test_read_format_7zip_lzma2_arm64.7z.uu`
- **Purpose:** LZMA2 fixture targeting ARM64 behavior.
- **Important config/symbols:** Uuencoded archive, mode `664`.
- **Integration/risk/study notes:** Complements ARM sample for 64-bit relocation/filter nuances.

### `libarchive/test/test_read_format_7zip_lzma2_powerpc.7z.uu`
- **Purpose:** LZMA2 fixture targeting PowerPC behavior.
- **Important config/symbols:** Path includes `libarchive/test/...`; mode `664`.
- **Integration/risk/study notes:** Architecture-specific regression asset; verify path consistency with other fixtures when scripting test data discovery.

