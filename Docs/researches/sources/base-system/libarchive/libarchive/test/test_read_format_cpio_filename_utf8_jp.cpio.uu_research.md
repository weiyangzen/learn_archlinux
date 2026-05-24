# Research: sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_utf8_jp.cpio.uu

Source group: `group-003654-453e2655933c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_lzma2_riscv.7z.uu`
- Purpose: uuencoded 7z fixture targeting LZMA2 + RISC-V filter handling.
- Symbols/config: no code symbols; filename encodes codec/arch scenario.
- Dependencies/integration: decoded by test harness via `extract_reference_file()`, then consumed by a 7zip read test.
- Risks/study: binary corpus can drift from intended edge case; verify expected decoded metadata and failure/success mode in paired test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_lzma2_sparc.7z.uu`
- Purpose: uuencoded 7z fixture for LZMA2 + SPARC filter path.
- Symbols/config: fixture-only; no runtime config beyond test filename.
- Dependencies/integration: loaded through libarchive test framework as reference data.
- Risks/study: architecture-filter fixtures are brittle if decoder/filter semantics change.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_malformed.7z.uu`
- Purpose: malformed 7z sample for fatal-error path validation.
- Symbols/config: fixture-only.
- Dependencies/integration: used by malformed 7zip regression test.
- Risks/study: ensure it consistently triggers `ARCHIVE_FATAL` and not a crash/warn.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_malformed.c`
- Purpose: validates robust failure handling for three malformed 7z inputs.
- Symbols/config: `test_malformed1/2/3()`, `archive_read_support_filter_all()`, `archive_read_support_format_all()`, expects `ARCHIVE_FATAL` at open or header read.
- Dependencies/integration: depends on `.7z` fixtures and `test.h` assertions; part of 7zip parser negative-suite.
- Risks/study: broad `support_*_all` can hide format specificity; useful to add error-string assertions for tighter regression.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_malformed2.7z.uu`
- Purpose: second malformed 7z corpus variant.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_malformed2()`.
- Risks/study: overlap with malformed1 could reduce coverage if both hit same parser branch.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_malformed3.7z.uu`
- Purpose: malformed input expected to fail during open stage.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_malformed3()`.
- Risks/study: open-time failures can be backend-dependent; keep deterministic across platforms.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_packinfo_digests.7z.uu`
- Purpose: 7z fixture exercising PackInfo digest parsing.
- Symbols/config: fixture-only.
- Dependencies/integration: used by paired C test verifying file payload and metadata.
- Risks/study: digest-path regressions may pass if only payload checks are asserted; pair with structure-level checks.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_packinfo_digests.c`
- Purpose: validates reading a 7z archive with digests in PackInfo.
- Symbols/config: `DEFINE_TEST(...)`; optional skip when xz/lzma decode unavailable; checks `a.txt`/`b.txt` modes, mtime, size, payload, encryption flags, file count, final format/filter codes.
- Dependencies/integration: depends on `archive_read_support_filter_xz`, full reader stack, and fixture file.
- Risks/study: gated by decoder availability; strong functional assertions, but no direct digest-value assertion beyond successful decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_ppmd.7z.uu`
- Purpose: uuencoded 7z sample for PPMd decoding path.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by a PPMd-focused 7zip read test elsewhere in suite.
- Risks/study: ensure decoder-availability skip logic exists in paired test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_sfx_elf64trunc.elf.uu`
- Purpose: truncated ELF-like SFX fixture for 7zip/SFX detection robustness.
- Symbols/config: fixture-only.
- Dependencies/integration: used by tests that distinguish embedded archives vs malformed stubs.
- Risks/study: small/truncated binaries are high-value for parser bounds checks.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_sfx_modified_pe.exe.uu`
- Purpose: modified PE SFX sample containing/related to embedded 7z payload behavior.
- Symbols/config: fixture-only.
- Dependencies/integration: exercised by SFX parser tests.
- Risks/study: signature/offset heuristics may regress across platforms/endianness assumptions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_solid_zstd.7z.uu`
- Purpose: solid 7z + Zstandard fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used for solid-block decoding behavior.
- Risks/study: solid archives stress stream state reuse; good fuzz/regression seed.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_symbolic_name.7z.uu`
- Purpose: 7z fixture likely checking symbolic-name metadata handling.
- Symbols/config: fixture-only.
- Dependencies/integration: read by dedicated 7zip metadata test.
- Risks/study: filename/property encoding edge cases can affect portability.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_win_attrib.7z.uu`
- Purpose: 7z fixture for Windows attribute extraction.
- Symbols/config: fixture-only.
- Dependencies/integration: used by tests asserting attribute mapping.
- Risks/study: attribute translation differs by platform; assertions should be platform-aware.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_zstd.7z.uu`
- Purpose: baseline 7z+zstd fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by zstd-path tests.
- Risks/study: decoder feature availability may require conditional skips.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_zstd_arm.7z.uu`
- Purpose: 7z+zstd with ARM filter variant.
- Symbols/config: fixture-only.
- Dependencies/integration: architecture-filter validation.
- Risks/study: filter chains can be sensitive to off-by-one and buffer rewind bugs.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_zstd_bcj.7z.uu`
- Purpose: 7z+zstd with BCJ transform enabled.
- Symbols/config: fixture-only.
- Dependencies/integration: validates BCJ+zstd pipeline.
- Risks/study: BCJ transform ordering vs decompression is a common regression area.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_zstd_nobcj.7z.uu`
- Purpose: control fixture for 7z+zstd without BCJ.
- Symbols/config: fixture-only.
- Dependencies/integration: compared with BCJ variant to isolate transform effects.
- Risks/study: useful A/B fixture pair; keep both synchronized in content complexity.

### `sources/base-system/libarchive/libarchive/test/test_read_format_7zip_zstd_sparc.7z.uu`
- Purpose: 7z+zstd SPARC-filter fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: architecture-specific transform coverage.
- Risks/study: uncommon arch filters are easy to break unnoticed without CI coverage.

### `sources/base-system/libarchive/libarchive/test/test_read_format_ar.ar.uu`
- Purpose: uuencoded `ar` archive fixture with filename table and long names.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_ar`.
- Risks/study: long-name table semantics are format-specific; fixture is key for compatibility.

### `sources/base-system/libarchive/libarchive/test/test_read_format_ar.c`
- Purpose: verifies GNU/Unix `ar` reading, including `//` filename table and entry data.
- Symbols/config: checks entry metadata/content, `archive_file_count`, and encryption status API behavior (`UNSUPPORTED`).
- Dependencies/integration: uses `extract_reference_file`, full filter/format support, small read block (`7`) to stress streaming.
- Risks/study: asserts legacy API return `0/1` directly; modernized constants can improve readability.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab.c`
- Purpose: comprehensive CAB reader test across STORE, MSZIP, LZX and skip patterns.
- Symbols/config: `enum comp_type`, `verify/verify2/verify3`, checks multi-CFDATA handling (`zero` file 33000 bytes), format code `ARCHIVE_FORMAT_CAB`.
- Dependencies/integration: requires optional zlib for MSZIP; uses skip logic and data-block iteration behavior.
- Risks/study: compression-specific skip paths may mask parser errors; good candidate for sanitizer runs.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_1.cab.uu`
- Purpose: uncompressed CAB fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used by STORE branch in `test_read_format_cab`.
- Risks/study: baseline for comparing compressed variants.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_2.cab.uu`
- Purpose: MSZIP-compressed CAB fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by MSZIP branches.
- Risks/study: behavior depends on zlib availability.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_3.cab.uu`
- Purpose: LZX-compressed CAB fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by LZX branches.
- Risks/study: LZX state machine bugs are historically high risk; keep as regression corpus.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_filename.c`
- Purpose: validates CAB filename charset conversion (CP932 ↔ eucJP/UTF-8) with locale-sensitive assertions.
- Symbols/config: `test_read_format_cab_filename_CP932_eucJP/UTF8`, `archive_read_set_options("hdrcharset=CP932")`, Apple-specific NFD/NFC branches.
- Dependencies/integration: depends on locale availability and iconv-like conversion backend.
- Risks/study: locale-dependent flakiness; normalization differences are explicitly handled only for Apple.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_filename_cp932.cab.uu`
- Purpose: CAB fixture containing CP932-encoded names.
- Symbols/config: fixture-only.
- Dependencies/integration: source corpus for charset conversion tests.
- Risks/study: re-generating fixture with different toolchains may alter byte encoding.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_lzx_oob.c`
- Purpose: regression test for CAB LZX heap OOB write during malformed skip/read flow.
- Symbols/config: uses `archive_read_support_format_cab`, reads first header, `archive_read_data_block`, then `archive_read_data_skip`; success criterion is no crash.
- Dependencies/integration: relies on malformed fixture and fuzz-regression style behavior.
- Risks/study: weak oracle (survival-only) may miss logic regressions; consider asserting fatal/warn class.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_lzx_oob.cab.uu`
- Purpose: malformed CAB-LZX corpus for OOB regression.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_cab_lzx_oob`.
- Risks/study: preserve exact bytes; even small mutations may remove exploit trigger.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_mszip_oob.c`
- Purpose: crafts CAB in-memory to reproduce MSZIP OOB read/write boundary bug.
- Symbols/config: computes `LEN/NLEN`, derives `cbData/cbUncomp`, constructs CFHEADER/CFFOLDER/CFFILE/CFDATA manually, expects `ARCHIVE_FATAL` on data read and subsequent header.
- Dependencies/integration: no external fixture; exercises `archive_read_open_memory` and CAB parser internals.
- Risks/study: strong deterministic regression; high value for future decoder refactors.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_skip_malformed.c`
- Purpose: regression for malformed CAB skip path when reading from memory.
- Symbols/config: `slurpfile`, `archive_read_open_memory`, nested `archive_read_next_header` + `archive_read_data_block` consume loop.
- Dependencies/integration: uses malformed fixture and generic format/filter support.
- Risks/study: also survival-oriented; could add explicit expected error state checks.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cab_skip_malformed.cab.uu`
- Purpose: malformed CAB corpus for skip/implicit-skip parser path.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_cab_skip_malformed`.
- Risks/study: large binary fixture likely intentionally weird; keep immutable in VCS.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_afio.c`
- Purpose: tests mixed cpio parsing: odc + AFIO large ASCII, plus fuzz-derived broken AFIO rejection.
- Symbols/config: static `archive[]` and `archive2[]`; checks format transitions (`ARCHIVE_FORMAT_CPIO_POSIX` then `ARCHIVE_FORMAT_CPIO_AFIO_LARGE`), UID=65536 case, broken input returns `ARCHIVE_FATAL`.
- Dependencies/integration: fully in-memory; no external fixture.
- Risks/study: arithmetic `size = (sizeof(archive) + 5120 -1 / 5120) * 5120` is suspicious precedence; review for intended padding math.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin.c`
- Purpose: validates little-endian binary cpio detection from in-memory sample.
- Symbols/config: static binary buffer, expects `ARCHIVE_FORMAT_CPIO_BIN_LE`.
- Dependencies/integration: generic filter+format support path.
- Risks/study: minimal assertions; good smoke test, limited structural coverage.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_Z.c`
- Purpose: verifies `.Z` compressed filter + binary cpio format detection.
- Symbols/config: checks `ARCHIVE_FILTER_COMPRESS` and filter name `"compress (.Z)"`.
- Dependencies/integration: depends on compress decoder support.
- Risks/study: filter name assertions can break on wording changes; functionally useful.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_be.c`
- Purpose: verifies big-endian binary cpio fixture metadata extraction.
- Symbols/config: expects pathname, size, mtime, mode, uid/gid, and `ARCHIVE_FORMAT_CPIO_BIN_BE`.
- Dependencies/integration: external `.cpio` fixture.
- Risks/study: strong metadata assertions; no payload-content check.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_be.cpio.uu`
- Purpose: big-endian cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_cpio_bin_be`.
- Risks/study: fixture integrity critical for endianness regression coverage.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_bz2.c`
- Purpose: validates bzip2 filter + cpio-bin-le format.
- Symbols/config: conditional skip if `archive_read_support_filter_bzip2` unavailable.
- Dependencies/integration: in-memory compressed sample.
- Risks/study: decoder availability gates coverage in minimal builds.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_gz.c`
- Purpose: validates gzip filter + cpio-bin-le format.
- Symbols/config: checks for `ARCHIVE_WARN` from `archive_read_support_filter_gzip` and skips if partial support.
- Dependencies/integration: in-memory gzip sample.
- Risks/study: platform-dependent gzip backend behavior can reduce effective coverage.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_le.c`
- Purpose: verifies little-endian binary cpio fixture metadata.
- Symbols/config: asserts pathname, size, mtime, mode, uid/gid, format `CPIO_BIN_LE`.
- Dependencies/integration: external fixture decode/open.
- Risks/study: similar to BE test; combined pair protects endian parsing logic.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_le.cpio.uu`
- Purpose: little-endian cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_cpio_bin_le`.
- Risks/study: keep synchronized with assertions if fixture regenerated.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_lzip.c`
- Purpose: validates lzip filter + cpio-bin-le detection.
- Symbols/config: skip on `ARCHIVE_WARN` from lzip support.
- Dependencies/integration: in-memory sample.
- Risks/study: lzip support not universal; CI matrix should include enabled build.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_lzma.c`
- Purpose: validates lzma filter + cpio-bin-le detection.
- Symbols/config: skip on partial lzma support.
- Dependencies/integration: in-memory sample.
- Risks/study: minimal content checks; primarily filter-routing smoke test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_bin_xz.c`
- Purpose: validates xz filter + cpio-bin-le detection.
- Symbols/config: skip on partial xz support; asserts filter code `ARCHIVE_FILTER_XZ`.
- Dependencies/integration: in-memory xz sample.
- Risks/study: same smoke-test profile as other compressed-bin variants.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename.c`
- Purpose: large locale/charset conversion suite for cpio pathnames plus malformed-large-pathname hardening.
- Symbols/config: many `DEFINE_TEST` cases using `setlocale`, `archive_read_set_options("hdrcharset=...")`; includes `test_read_format_cpio_newc_large_pathname` expecting `ENOMEM` and specific error string for >1 MiB name.
- Dependencies/integration: relies on multiple fixture archives and platform locale availability; includes Windows-specific behavior branches.
- Risks/study: highly environment-sensitive; best run in controlled locale-capable CI images.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_cp866.cpio.uu`
- Purpose: CP866-encoded filename cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: charset conversion tests in `test_read_format_cpio_filename.c`.
- Risks/study: byte-encoding fidelity is essential for conversion assertions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_eucjp.cpio.uu`
- Purpose: EUC-JP filename cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used by EUC-JP conversion scenarios.
- Risks/study: fixture must preserve exact multibyte sequences.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_koi8r.cpio.uu`
- Purpose: KOI8-R filename cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used by KOI8-R/CP866/UTF-8/CP1251 conversion tests.
- Risks/study: locale encoding mismatch is a common false-failure source.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_utf8_jp.cpio.uu`
- Purpose: UTF-8 Japanese filename cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used for UTF-8 passthrough and conversion to EUC-JP/CP932.
- Risks/study: normalization form may vary by platform if converted.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_filename_utf8_ru.cpio.uu`
- Purpose: UTF-8 Russian filename cpio fixture.
- Symbols/config: fixture-only.
- Dependencies/integration: used by UTF-8↔KOI8-R/CP866/CP1251 tests.
- Risks/study: locale naming differences across OSes can skip tests.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_odc.c`
- Purpose: verifies classic POSIX/odc cpio parsing from in-memory archive.
- Symbols/config: expects `ARCHIVE_FORMAT_CPIO_POSIX` and no encryption.
- Dependencies/integration: no external file dependency.
- Risks/study: basic smoke coverage only; little metadata depth.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4_bzip2_rpm.c`
- Purpose: validates RPM payload filter + bzip2-compressed cpio SVR4 extraction.
- Symbols/config: requires `archive_read_support_filter_rpm` and bzip2; checks three `/etc/file*` entries and mtime `86401`.
- Dependencies/integration: external RPM fixture generated via documented script.
- Risks/study: RPM toolchain/version drift can affect reproducibility of regenerated fixtures.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4_bzip2_rpm.rpm.uu`
- Purpose: bzip2-RPM fixture containing cpio payload.
- Symbols/config: fixture-only.
- Dependencies/integration: consumed by `test_read_format_cpio_svr4_bzip2_rpm`.
- Risks/study: large binary; any regeneration should preserve timestamps and payload format.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4_gzip.c`
- Purpose: validates gzip-compressed SVR4 cpio detection.
- Symbols/config: checks filter `ARCHIVE_FILTER_GZIP` and format `CPIO_SVR4_NOCRC`.
- Dependencies/integration: in-memory sample; gzip support may be partial.
- Risks/study: minimal assertions make this a routing smoke test.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4_gzip_rpm.c`
- Purpose: validates gzip-RPM payload traversal into SVR4 cpio entries.
- Symbols/config: uses rpm+gzip filters, asserts three file paths and mtimes, checks format/filter identity.
- Dependencies/integration: external RPM fixture.
- Risks/study: same reproducibility concerns as bzip2-RPM variant; strong end-to-end coverage.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4_gzip_rpm.rpm.uu`
- Purpose: gzip-RPM fixture with cpio payload.
- Symbols/config: fixture-only.
- Dependencies/integration: used by gzip RPM test.
- Risks/study: archive metadata drift can invalidate strict mtime/path assertions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_cpio_svr4c_Z.c`
- Purpose: tests `.Z` compressed SVR4 CRC cpio handling.
- Symbols/config: expects `ARCHIVE_FILTER_COMPRESS` and `ARCHIVE_FORMAT_CPIO_SVR4_CRC`.
- Dependencies/integration: in-memory sample and compress decoder path.
- Risks/study: legacy compress support may be unavailable in some builds.

### `sources/base-system/libarchive/libarchive/test/test_read_format_empty.c`
- Purpose: validates empty-input format detection.
- Symbols/config: opens zero-length memory and expects `ARCHIVE_FORMAT_EMPTY` + immediate `ARCHIVE_EOF`.
- Dependencies/integration: pure in-memory smoke test.
- Risks/study: low risk but foundational for graceful empty-stream behavior.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_filename.c`
- Purpose: extensive GNU tar filename charset-conversion suite for `.tar.Z` fixtures across JP/RU encodings.
- Symbols/config: multiple `DEFINE_TEST` cases with `setlocale`, `hdrcharset=` options; checks format `ARCHIVE_FORMAT_TAR_GNUTAR` and filter `ARCHIVE_FILTER_COMPRESS`.
- Dependencies/integration: locale availability and compress-decoder support are required; fixture-driven tests.
- Risks/study: heavy environment dependence; frequent skips can hide regressions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_filename_cp866.tar.Z.uu`
- Purpose: GNU tar `.Z` fixture with CP866 filenames.
- Symbols/config: fixture-only.
- Dependencies/integration: used by CP866 conversion tests.
- Risks/study: CP866 bytes must remain exact for deterministic conversion assertions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_filename_eucjp.tar.Z.uu`
- Purpose: GNU tar `.Z` fixture with EUC-JP filenames.
- Symbols/config: fixture-only.
- Dependencies/integration: used by EUC-JP conversion tests.
- Risks/study: encoding-sensitive corpus; tool-based re-creation can alter bytes.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_filename_koi8r.tar.Z.uu`
- Purpose: GNU tar `.Z` fixture with KOI8-R filenames.
- Symbols/config: fixture-only.
- Dependencies/integration: used by KOI8-R conversion tests.
- Risks/study: locale mapping differences can affect expected output on some OSes.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_gz.c`
- Purpose: validates gzip-compressed GNU tar detection.
- Symbols/config: checks file count, filter `GZIP`, format `TAR_GNUTAR`.
- Dependencies/integration: in-memory gzip tar sample.
- Risks/study: mostly smoke-level; no payload bytes validated.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_lzma.c`
- Purpose: validates lzma-compressed GNU tar handling, including small blocksize open path.
- Symbols/config: `archive_read_open_memory2(..., 3)` stresses reader buffering; skip on lzma unsupported; checks filter/format and encryption status.
- Dependencies/integration: in-memory fixture.
- Risks/study: tiny read block is good stressor; keep for block-boundary regressions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_redundant_L.c`
- Purpose: regression for redundant GNU longname (`L`) headers producing `ARCHIVE_WARN` not hard failure.
- Symbols/config: asserts `archive_errno(a) == -1` and error string contains `"Redundant 'L'"`.
- Dependencies/integration: external `.tar.Z` fixture; integrates warning-path expectations.
- Risks/study: message text assertions are brittle but intentionally enforce diagnostic quality.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_redundant_L.tar.Z.uu`
- Purpose: GNU tar `.Z` fixture with redundant `L` longname headers.
- Symbols/config: fixture-only.
- Dependencies/integration: drives warning-path test above.
- Risks/study: corpus should remain unchanged to preserve exact warning behavior.

### `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse.c`
- Purpose: deep validation of GNU tar sparse file decoding across multiple sparse-format variants and tar versions.
- Symbols/config: `struct contents`, expected sparse maps (`archive_contents_sparse`, `archive_contents_sparse2`, `archive_contents_nonsparse`), `verify_archive_file()` reads `archive_read_data_block()` offsets/sizes and checks zero-filled holes.
- Dependencies/integration: multiple external sparse tar fixtures (`1.13`, `1.17`, POSIX 0.0/0.1/1.0, modified comments variant).
- Risks/study: strongest semantic sparse coverage in this group; ideal reference when changing tar sparse parser, especially block-offset and hole-filling logic.

