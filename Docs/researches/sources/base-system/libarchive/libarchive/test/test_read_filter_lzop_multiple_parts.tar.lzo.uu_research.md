# Research: sources/base-system/libarchive/libarchive/test/test_read_filter_lzop_multiple_parts.tar.lzo.uu

Source group: `group-003652-e62df96005fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_lzop_multiple_parts.tar.lzo.uu`
- **Purpose:** UU-encoded reference fixture for testing lzop filter behavior on a multipart/concatenated `.lzo` stream that ultimately contains a tar payload.
- **Important symbols/configuration:** `begin 664 test_read_filter_lzop_multiple_parts.tar.lzo` indicates intended decoded filename and mode; repeated `LZO`-looking member signatures suggest multiple compressed parts in one file.
- **Dependencies:** Consumed by libarchive test helpers (`copy_reference_file`/`extract_reference_file`) and decoder pipeline (`uudecode` -> `lzop` -> tar reader).
- **Integration role:** Provides deterministic binary input for regression tests around multi-member lzop stream handling.
- **Risks:** Binary fixture opacity makes failures hard to triage; accidental corruption in uu text silently changes test semantics.
- **Study notes:** If a related test fails, first re-decode and inspect member boundaries to verify expected concatenation is intact.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_program.c`
- **Purpose:** Verifies external program filter support via `archive_read_support_filter_program`.
- **Important symbols/configuration:** `archive[]` embedded gzip-compressed tar bytes; `canGzip()` gating; assertions on `ARCHIVE_FILTER_PROGRAM` and `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** External `gzip -d` availability, platform support for program filters, libarchive read/filter APIs.
- **Integration role:** Confirms fallback/error behavior for missing program and success path for shell program decompression.
- **Risks:** Environment-sensitive (missing gzip, restricted execution) can skip coverage; command-string behavior may vary by platform shell.
- **Study notes:** This is a critical contract test for “program filter” plumbing, not gzip internals.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_program_signature.c`
- **Purpose:** Tests program filter activation conditioned on magic/signature bytes.
- **Important symbols/configuration:** `signature`/`badsignature` macros over first bytes of `archive[]`; `signature_len 4`; API under test is `archive_read_support_filter_program_signature`.
- **Dependencies:** Same as prior file plus signature matcher path in libarchive.
- **Integration role:** Ensures program filter triggers only for matching leading bytes and fails appropriately for non-match.
- **Risks:** Small signature length can mask edge cases; still environment-gated by `canGzip()`.
- **Study notes:** Complements `test_read_filter_program.c` by validating filter selection policy, not just execution.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_uudecode.c`
- **Purpose:** Stress-tests uu/base64-uudecode filter detection and scan limits with noisy prefixes.
- **Important symbols/configuration:** `archive` and `archive64` inline samples; large `extradata`; helper `test_read_uu_sub`; varying leading junk sizes up to 64 KiB; hard limit check at 512 KiB; expected filter `ARCHIVE_FILTER_COMPRESS` and format `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** `archive_read_support_filter_all`, `read_open_memory`, uu decoder bidder logic.
- **Integration role:** Exercises robust detection in realistic mail-like content and protects against over-scanning.
- **Risks:** Assumes bidder scan threshold behavior; changes in bidder heuristics can flip pass/fail unexpectedly.
- **Study notes:** Key for security/perf posture: rejects huge preamble to avoid expensive scans.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_uudecode_base64_raw.uu`
- **Purpose:** Raw uu/base64 fixture representing one file payload (`LICENSE2.txt`) for raw-format tests.
- **Important symbols/configuration:** `begin-base64 600 LICENSE2.txt` and terminating `====`.
- **Dependencies:** Used by raw reader tests that enable uu filter + raw format.
- **Integration role:** Validates metadata extraction from base64 uu header (name + mode) without archive container format.
- **Risks:** Header/path/mode are the core assertions; any text edit breaks expected test metadata.
- **Study notes:** Compare with non-base64 `.uu` fixture to understand parser differences.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_uudecode_raw.c`
- **Purpose:** Verifies uu-decoded content can be exposed through `archive_read_support_format_raw`.
- **Important symbols/configuration:** Two tests: `test_read_filter_uudecode_raw` and `test_read_filter_uudecode_base64_raw`; expected names/modes are `LICENSE.txt` `0755` and `LICENSE2.txt` `0600`.
- **Dependencies:** Reference fixture files, uu filter auto-detection, raw format handler.
- **Integration role:** Guards filename/mode propagation from uu headers when no tar/zip container exists.
- **Risks:** File permission expectations can vary if parser behavior changes; block size `670` is test-tuned.
- **Study notes:** Good reference for how libarchive models single decoded blobs as raw entries.

### `sources/base-system/libarchive/libarchive/test/test_read_filter_uudecode_raw.uu`
- **Purpose:** Traditional uuencoded raw fixture for `LICENSE.txt`.
- **Important symbols/configuration:** `begin 755 LICENSE.txt` header; classic uu body and `end`.
- **Dependencies:** Paired with `test_read_filter_uudecode_raw.c`.
- **Integration role:** Baseline non-base64 uu sample for raw metadata/content path.
- **Risks:** Manual edits likely to corrupt encoded data or mismatch expected mode/path.
- **Study notes:** Serves as canonical “plain uu” counterpart to base64 variant.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip.c`
- **Purpose:** Main 7zip reader regression suite covering codecs, BCJ filters, encrypted-entry flags, SFX variants, platform-gated features, and metadata correctness.
- **Important symbols/configuration:** Many helpers (`test_copy`, `test_extract_all_files`, `test_bcj`, `test_delta_lzma`, `test_arm_filter`, `test_arm64_filter`, `test_riscv_filter`, `test_sparc_filter`, `test_powerpc_filter`, etc.); feature gates via `archive_read_support_filter_*`, `#ifdef LZMA_FILTER_*`; integrity checks via `bitcrc32`; assertions on `archive_entry_*`, `archive_format`, `archive_filter_code`, `archive_file_count`.
- **Dependencies:** libarchive 7zip reader stack, optional codec libs (`liblzma`, `libzstd`, `libbz2`, gzip/zlib), runtime filter support APIs, many `.7z` reference fixtures.
- **Integration role:** High-value compatibility net for broad 7z behaviors across compression/filter combinations and executable wrapper formats (PE/ELF SFX).
- **Risks:** Heavy conditional skipping reduces effective coverage on minimal builds; some assertions depend on archive producer ordering/version specifics.
- **Study notes:** This file is effectively the 7zip behavior spec for libarchive tests; helper naming maps directly to codec/filter scenario intent.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_bzip2.7z.uu`
- **Purpose:** UU-encoded `.7z` fixture using BCJ2 + bzip2 for 7zip tests.
- **Important symbols/configuration:** `begin 644 ...bcj2_bzip2.7z`; encoded binary archive.
- **Dependencies:** Decoded by test harness, consumed by `test_bcj(...)` paths.
- **Integration role:** Provides one compression+BCJ2 combination input for cross-codec validation.
- **Risks:** Fixture is opaque and large; corruption is difficult to spot by inspection.
- **Study notes:** Needed to ensure BCJ2 decoding is not coupled to only one backend codec.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_copy_1.7z.uu`
- **Purpose:** UU-encoded 7z “copy” method + BCJ2 fixture variant.
- **Important symbols/configuration:** Header names `.7z` file; payload appears to include executable-like data used for BCJ checks.
- **Dependencies:** Used by `test_read_format_7zip_copy` via `test_bcj("...copy_1.7z")`.
- **Integration role:** Validates BCJ2 transforms when main compression method is copy.
- **Risks:** Subtle fixture differences from `_copy_2` are easy to miss; both are needed for scenario breadth.
- **Study notes:** Pair with `_copy_2` to examine BCJ2 stream variations with same broad method family.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_copy_2.7z.uu`
- **Purpose:** Second UU-encoded BCJ2+copy fixture for additional case coverage.
- **Important symbols/configuration:** Similar structure to `_copy_1`, different archive content/stream layout.
- **Dependencies:** Consumed by `test_read_format_7zip_copy`.
- **Integration role:** Adds non-identical BCJ2 copy sample to prevent overfitting decoder behavior to one stream.
- **Risks:** If one fixture is removed, decoder regressions may remain undetected.
- **Study notes:** Treat as sibling regression corpus, not redundant duplicate.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_copy_lzma.7z.uu`
- **Purpose:** UU-encoded fixture for BCJ2 + LZMA/copy-related scenario.
- **Important symbols/configuration:** Named explicitly for BCJ2+copy+lzma combination.
- **Dependencies:** Used in 7zip BCJ tests in LZMA-enabled paths.
- **Integration role:** Bridges copy/BCJ2 cases with LZMA-capable builds and mixed method handling.
- **Risks:** Method-combination naming can be misread; ensure test caller mapping matches fixture intent.
- **Study notes:** Useful when isolating regressions specific to BCJ2 secondary streams + LZMA decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_deflate.7z.uu`
- **Purpose:** UU-encoded 7z fixture for BCJ2 + deflate scenario.
- **Important symbols/configuration:** Fixture name encodes method pairing; very large binary corpus.
- **Dependencies:** Exercised when gzip/deflate support is available.
- **Integration role:** Confirms BCJ2 path interoperates with deflate backend.
- **Risks:** Codec-gated skip can hide regressions on environments without zlib.
- **Study notes:** Cross-check with `test_read_format_7zip_deflate` entry points in C test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_lzma1_1.7z.uu`
- **Purpose:** First UU-encoded BCJ2 + LZMA1 fixture.
- **Important symbols/configuration:** `_lzma1_1` variant indicates one of multiple LZMA1 BCJ2 samples.
- **Dependencies:** Requires LZMA decode support.
- **Integration role:** Supplies regression input for BCJ2+LZMA1 stream handling.
- **Risks:** LZMA feature gating can skip this path; fixture-level issues are hard to debug without re-decoding.
- **Study notes:** Compare with `_lzma1_2` to catch stream-structure-sensitive defects.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_bcj2_lzma1_2.7z.uu`
- **Purpose:** Second UU-encoded BCJ2 + LZMA1 fixture for complementary coverage.
- **Important symbols/configuration:** `_lzma1_2` sibling file; distinct encoded archive body.
- **Dependencies:** Same LZMA/7zip stack as `_lzma1_1`.
- **Integration role:** Increases robustness against regressions tied to specific BCJ2/LZMA1 layouts.
- **Risks:** If only one variant is tested, edge-case handling in BCJ2 pack stream parsing may regress unnoticed.
- **Study notes:** Keep both fixtures in sync with expected assertions in `test_read_format_7zip.c` BCJ tests.

