# Research: sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.ustar.uu

Source group: `group-003615-32e10c9a5991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/libarchive/cpio/test/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/CMakeLists.txt)
- **Purpose/role:** Builds and registers `bsdcpio_test` when `ENABLE_CPIO` and `ENABLE_TEST` are on; this is the test-suite entry for cpio CLI behavior.
- **Key config/symbols:** `bsdcpio_test_SOURCES`, `GENERATE_LIST_H(...)`, `DISCOVER_TESTS(...)`, `run_bsdcpio_test` custom target, optional ACL linkage via `ENABLE_ACL` and `HAVE_LIBACL`/`HAVE_LIBRICHACL`.
- **Dependencies/integration:** Pulls in shared test harness files (`test_utils`, `lafe_err.c`, `cmdline.c`), generated `list.h`, and links against ACL libs when enabled.
- **Risks/study notes:** Source list is manual and large; missing entries silently skip tests. Generated `list.h` means test discovery relies on `DEFINE_TEST` grep patterns.

## [sources/base-system/libarchive/cpio/test/test.h](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test.h)
- **Purpose/role:** Local test harness config header for all cpio tests.
- **Key config/symbols:** `KNOWNREF`, `ENVBASE`, `PROGRAM`, `PROGRAM_ALIAS`, `EXTRA_VERSION`, includes `test_common.h`.
- **Dependencies/integration:** Must be first include in each test; binds generic test framework to `bsdcpio`.
- **Risks/study notes:** Central constants affect every test; changing `PROGRAM`/env prefix alters runner behavior globally.

## [sources/base-system/libarchive/cpio/test/test_0.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_0.c)
- **Purpose/role:** Bootstraps suite sanity: binary exists, executable, and can run version command.
- **Key config/symbols:** `DEV_NULL` platform switch, `DEFINE_TEST(test_0)`, fallback between `--version` and `-W version`.
- **Dependencies/integration:** Uses shared globals (`testprog`, `testprogfile`) and assertion helpers.
- **Risks/study notes:** Hard-fails early and exits process; intended as gatekeeper test.

## [sources/base-system/libarchive/cpio/test/test_basic.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_basic.c)
- **Purpose/role:** End-to-end create/extract/passthrough validation across multiple archive formats.
- **Key config/symbols:** `verify_files`, `basic_cpio`, `passthrough`, inode-truncation stderr expectations, format flags (`odc`, `newc`, `bin`, `ustar`).
- **Dependencies/integration:** Heavy use of harness filesystem helpers and `systemf` invocations of `bsdcpio`.
- **Risks/study notes:** Expected stderr varies with symlink and inode behavior; environment-sensitive and easy to break with message changes.

## [sources/base-system/libarchive/cpio/test/test_cmdline.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_cmdline.c)
- **Purpose/role:** Verifies option parser errors, ambiguity handling, and invalid mode combinations.
- **Key config/symbols:** Many `systemf` calls for invalid/valid combinations (`-Q`, missing args, `--badopt`, `-i/-o/-p` conflicts).
- **Dependencies/integration:** Only CLI surface; checks exit codes and stdout emptiness.
- **Risks/study notes:** Asserts behavior, not exact stderr text; robust to wording changes but strict on success/failure semantics.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.Z.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.Z.uu)
- **Purpose/role:** Uuencoded `.Z`-compressed cpio fixture.
- **Key config/symbols:** `begin ... test_extract.cpio.Z` header indicates decoded filename.
- **Dependencies/integration:** Consumed by `test_extract_cpio_Z.c` via `extract_reference_file`.
- **Risks/study notes:** Opaque binary payload; corruption is hard to inspect manually.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.bz2.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.bz2.uu)
- Fixture for bzip2 extraction test; decoded as `test_extract.cpio.bz2`.
- Used by `test_extract_cpio_bz2.c` to validate automatic decompression and extracted file content.
- Risk: codec/toolchain differences only visible at runtime; fixture is binary and not self-describing beyond filename.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.grz.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.grz.uu)
- Fixture for grzip extraction path (`test_extract.cpio.grz`).
- Integrated with `test_extract_cpio_grz.c` and optional support checks.
- Risk: relies on less common codec; failures may come from external tool availability.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.gz.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.gz.uu)
- Fixture for gzip extraction scenario (`test_extract.cpio.gz`).
- Used by `test_extract_cpio_gz.c`.
- Risk: minimal, but payload drift invalidates expected file content assertions.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.lrz.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.lrz.uu)
- Fixture for lrzip extraction (`test_extract.cpio.lrz`).
- Coupled to `test_extract_cpio_lrz.c` and `canLrzip()` behavior.
- Risk: external lrzip path may cause platform-specific skips/failures.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.lz.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.lz.uu)
- Fixture for lzip extraction (`test_extract.cpio.lz`).
- Exercised by `test_extract_cpio_lz.c`.
- Risk: feature gating via `canLzip()`; failures can be support-related, not parser-related.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.lz4.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.lz4.uu)
- Fixture for lz4 extraction (`test_extract.cpio.lz4`).
- Used in `test_extract_cpio_lz4.c`.
- Risk: lz4 backend may be internal/external, affecting portability.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.lzma.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.lzma.uu)
- Fixture for lzma extraction (`test_extract.cpio.lzma`).
- Used by `test_extract_cpio_lzma.c`.
- Risk: older/newer lzma handling differences may alter support detection.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.lzo.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.lzo.uu)
- Fixture for lzop/lzo extraction (`test_extract.cpio.lzo`).
- Used by `test_extract_cpio_lzo.c`.
- Risk: backend availability differs across platforms.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.xz.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.xz.uu)
- Fixture for xz extraction (`test_extract.cpio.xz`).
- Consumed by `test_extract_cpio_xz.c`.
- Risk: xz support may be compile-time optional.

## [sources/base-system/libarchive/cpio/test/test_extract.cpio.zst.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract.cpio.zst.uu)
- Fixture for zstd extraction (`test_extract.cpio.zst`).
- Used by `test_extract_cpio_zstd.c`.
- Risk: zstd may require external helper in some builds.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_Z.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_Z.c)
- **Purpose/role:** Validates reading `.Z` compressed cpio archive.
- **Key symbols:** `reffile = "test_extract.cpio.Z"`, extraction then content checks for `file1`/`file2`.
- **Dependencies/integration:** Uses fixture decode + `bsdcpio -i`; asserts `1 block` stderr.
- **Risks/study notes:** No optional-skip path; assumes `.Z` support exists in tested build/runtime.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_absolute_paths.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_absolute_paths.c)
- **Purpose/role:** Security behavior test: absolute path extraction blocked unless `--insecure`.
- **Key symbols:** dynamic absolute path under `testworkdir`, `UNLINK` portability macro, dual extraction attempts.
- **Dependencies/integration:** Depends on runtime path handling and `--insecure` semantics in `bsdcpio`.
- **Risks/study notes:** Uses heap allocation and cleanup; assertions assume strict fail/succeed split for secure/insecure modes.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_bz2.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_bz2.c)
- Tests `.bz2` extraction and file contents.
- Key pattern: probe with `-it`; proceed if probe succeeds or `canBzip2()`, else `skipping(...)`.
- Integration risk: pass/fail may hinge on codec availability rather than archive logic.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_grz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_grz.c)
- Tests `.grz` extraction with same probe/skip pattern.
- Depends on `canGrzip()` and `extract_reference_file`.
- Risk: uncommon format means frequent environment-based skips.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_gz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_gz.c)
- Tests `.gz` extraction and expected `1 block` stderr.
- Uses probe `-it` plus `canGzip()` fallback.
- Risk: minimal; mostly regression guard for gzip reader path.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_lrz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_lrz.c)
- Validates `.lrz` extraction behavior.
- Uses `canLrzip()` conditional path.
- Risk: external helper/toolchain differences.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_lz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_lz.c)
- Validates `.lz` extraction behavior.
- Uses `canLzip()` fallback after probe.
- Risk: codec support detection and actual decode path can diverge.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_lz4.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_lz4.c)
- Validates `.lz4` extraction behavior.
- Probe + `canLz4()` gating.
- Risk: lz4 backend may be external, so CI environment strongly affects result.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_lzma.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_lzma.c)
- Validates `.lzma` extraction.
- Probe + `canLzma()` gating.
- Risk: compile-time support variability.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_lzo.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_lzo.c)
- Validates `.lzo` extraction.
- Probe + `canLzop()` gating.
- Risk: naming mismatch (`.lzo` file vs `lzop` capability) can confuse maintenance.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_xz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_xz.c)
- Validates `.xz` extraction.
- Probe + `canXz()` fallback.
- Risk: optional xz support implies legitimate skips.

## [sources/base-system/libarchive/cpio/test/test_extract_cpio_zstd.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_extract_cpio_zstd.c)
- Validates `.zst` extraction.
- Probe + `canZstd()` fallback.
- Risk: external vs built-in zstd differences may affect reliability.

## [sources/base-system/libarchive/cpio/test/test_format_newc.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_format_newc.c)
- **Purpose/role:** Deep structural validation of `--format=newc` headers, padding, hardlink semantics, timestamps, trailer.
- **Key symbols/config:** `PAD`, `is_hex`, `from_hex`, extensive field-by-field checks (`magic`, mode, uid/gid, nlink, size, namesize, trailer).
- **Dependencies/integration:** Uses created filesystem entries + raw archive parsing from `slurpfile`.
- **Risks/study notes:** Highly environment-sensitive (uid/gid, Windows mode bits, symlink support, sgid propagation); fragile but high-value for format regressions.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat.c)
- **Purpose/role:** Compatibility checks with GNU cpio-produced reference archives (bin/crc/newc/ustar; with and without symlinks).
- **Key symbols:** `unpack_test(...)`, `--no-preserve-owner`, symlink-dependent fixture selection.
- **Dependencies/integration:** Uses multiple `.uu` fixtures and shared verification of links/dirs/modes.
- **Risks/study notes:** Compatibility expectations are historical and may diverge with tool version behavior.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.bin.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.bin.uu)
- GNU-cpio compatibility fixture in binary format (`.bin`).
- Consumed by `test_gcpio_compat.c` symlink-capable path.
- Risk: opaque payload; fixture provenance matters for compatibility claims.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.crc.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.crc.uu)
- GNU-cpio compatibility fixture in `crc` format.
- Used by `test_gcpio_compat.c`.
- Risk: regression attribution can be difficult because encoded fixture is not human-readable.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.newc.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.newc.uu)
- GNU-cpio compatibility fixture in `newc` format.
- Used by `test_gcpio_compat.c`.
- Risk: any regeneration must preserve historical metadata assumptions.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.ustar.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref.ustar.uu)
- GNU-cpio compatibility fixture in ustar container.
- Used by `test_gcpio_compat.c`, expected `7 blocks` note references gcpio-2.9 quirk.
- Risk: tar-like format plus legacy behavior assumptions increase brittleness.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.bin.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.bin.uu)
- No-symlink variant compatibility fixture (`bin`).
- Used when `canSymlink()` is false.
- Risk: split fixture sets increase maintenance overhead.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.crc.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.crc.uu)
- No-symlink compatibility fixture (`crc`).
- Consumed by non-symlink branch in `test_gcpio_compat.c`.
- Risk: needs consistency with symlink-capable fixture logic.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.newc.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.newc.uu)
- No-symlink compatibility fixture (`newc`).
- Used in no-symlink test path.
- Risk: fixture drift can mask real cross-platform differences.

## [sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.ustar.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_gcpio_compat_ref_nosym.ustar.uu)
- No-symlink compatibility fixture (`ustar`).
- Integrated into no-symlink branch of compatibility test.
- Risk: very large opaque fixture; hard to audit manually.

## [sources/base-system/libarchive/cpio/test/test_missing_file.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_missing_file.c)
- **Purpose/role:** Validates create-mode error handling for missing file entries in input list.
- **Key symbols:** `filelist1..4` scenarios (all present, mixed missing, empty list, all missing).
- **Dependencies/integration:** Uses `-o` and checks exit status + block count on success.
- **Risks/study notes:** Does not assert exact error text; focused on semantic success/failure.

## [sources/base-system/libarchive/cpio/test/test_option_0.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_0.c)
- **Purpose/role:** Tests `-0` null-delimited name handling in create mode.
- **Key symbols:** mixed-line-ending `filelist` vs null-delimited `filelistNull`, `-o0`.
- **Dependencies/integration:** Archive then extract to verify all files preserved.
- **Risks/study notes:** Ensures parser robustness for atypical delimiters and missing trailing delimiter.

## [sources/base-system/libarchive/cpio/test/test_option_B_upper.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_B_upper.c)
- Validates `-B` block size behavior: default 512-byte archive vs 5120-byte archive.
- Uses size assertions via `stat` and identical block-count stderr.
- Risk: assumes deterministic single-file archive sizing.

## [sources/base-system/libarchive/cpio/test/test_option_C_upper.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_C_upper.c)
- Validates custom block size `-C` parsing and effect (`513`, `12345`, invalid missing argument).
- Checks archive sizes and failure on bad invocation.
- Risk: tests interface contract strongly; future parser laxity would break this.

## [sources/base-system/libarchive/cpio/test/test_option_J_upper.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_J_upper.c)
- Tests `-J` (xz compression) output signature.
- Handles unsupported builds via stderr text `compression not available` and skip.
- Risk: relies on specific error substring; wording changes could cause false failures.

## [sources/base-system/libarchive/cpio/test/test_option_L_upper.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_L_upper.c)
- **Purpose/role:** Verifies `-L` dereference behavior in passthrough and archive creation/extraction paths.
- **Key symbols:** platform `CAT`/`SEP`, symlink precondition `canSymlink()`.
- **Dependencies/integration:** Compares `-p/-o` with and without `-L`, then inspects symlink vs regular file outcome.
- **Risks/study notes:** Cross-platform shell quoting/commands and symlink support are major variability points.

## [sources/base-system/libarchive/cpio/test/test_option_Z_upper.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_Z_upper.c)
- Tests `-Z` compress output signature (`0x1f 0x9d`).
- Supports skip when compression unavailable.
- Risk: legacy `compress` tooling/support is less common; platform flakiness possible.

## [sources/base-system/libarchive/cpio/test/test_option_a.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_a.c)
- **Purpose/role:** Verifies `-a` preserves source atime in copy/archive modes.
- **Key symbols:** `files[]`, `test_create()`, explicit `utime`, comparisons with and without `-a`.
- **Dependencies/integration:** Depends on filesystem atime behavior and mount options.
- **Risks/study notes:** Can skip/behave differently on `noatime`/platforms with coarse atime semantics.

## [sources/base-system/libarchive/cpio/test/test_option_b64encode.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_b64encode.c)
- Tests `--b64encode` wrapper output header (`begin-base64 644`), with and without `-Z`.
- Uses signature-level checks only.
- Risk: does not decode/round-trip; verifies container emission, not full correctness.

## [sources/base-system/libarchive/cpio/test/test_option_c.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_c.c)
- **Purpose/role:** Deep validation of legacy `-c`/`odc` header layout and metadata encoding.
- **Key symbols:** `is_octal`, `from_octal`, field-by-field header checks, trailer validation.
- **Dependencies/integration:** Environment-driven fields (uid/gid/time/symlink) and raw archive parse via `slurpfile`.
- **Risks/study notes:** Similar fragility profile as `test_format_newc.c`; high coverage, high sensitivity.

## [sources/base-system/libarchive/cpio/test/test_option_d.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_d.c)
- Tests extract behavior with nested path when `-d` absent/present.
- Asserts failure without directory creation and success with `-id`.
- Risk: straightforward semantic test; low fragility.

## [sources/base-system/libarchive/cpio/test/test_option_f.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_f.c)
- **Purpose/role:** Validates exclusion patterns via `-f`.
- **Key symbols:** helper `unpack(dirname, option)`, quoted glob patterns with Windows special case.
- **Dependencies/integration:** Uses `test_option_f.cpio` fixture and extraction presence/absence assertions.
- **Risks/study notes:** Shell glob/quoting differences are explicitly handled but still a portability hotspot.

## [sources/base-system/libarchive/cpio/test/test_option_f.cpio.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_f.cpio.uu)
- Fixture archive for `test_option_f.c`.
- Encodes files matching `a*` and `b*` patterns used by exclusion checks.
- Risk: fixture contents must stay aligned with pattern assertions.

## [sources/base-system/libarchive/cpio/test/test_option_grzip.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_grzip.c)
- Tests `--grzip` creation and magic signature `GRZipII...`.
- Skips early when `canGrzip()` false.
- Risk: dependent on optional codec and possible external binary path.

## [sources/base-system/libarchive/cpio/test/test_option_help.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_help.c)
- Tests help aliases: `--help`, `-h`, `-W help`.
- Checks return code, empty stderr, first-line contains `bsdcpio`, and output equivalence across aliases.
- Risk: intentionally light semantic checking; content format changes mostly tolerated.

## [sources/base-system/libarchive/cpio/test/test_option_l.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_l.c)
- Tests passthrough `-l` hardlink mode.
- Compares default copy (`-pd`) versus link copy (`-pld`).
- Risk: filesystem hardlink capability is assumed.

## [sources/base-system/libarchive/cpio/test/test_option_lrzip.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_lrzip.c)
- Tests `--lrzip` creation and magic `LRZI\0`.
- Skips when unsupported.
- Risk: codec availability and external integration variability.

## [sources/base-system/libarchive/cpio/test/test_option_lz4.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_lz4.c)
- **Purpose/role:** Tests `--lz4` creation and signature.
- **Key symbols:** extensive error-substring handling (`compression not available`, `Can't launch`, `Can't write`, `Error closing`) to classify skip vs failure.
- **Dependencies/integration:** accommodates both built-in and external lz4 compressor models.
- **Risks/study notes:** Text-matching on stderr is brittle but necessary for cross-platform spawn behavior differences.

## [sources/base-system/libarchive/cpio/test/test_option_lzma.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_lzma.c)
- Tests `--lzma` output and magic bytes.
- Supports skip on unavailable compression.
- Risk: relies on stderr wording for skip detection.

## [sources/base-system/libarchive/cpio/test/test_option_lzop.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_lzop.c)
- Tests `--lzop` output magic (`\x89LZO...`).
- Uses `canLzop()` for skip on failure.
- Risk: combines runtime failure and capability detection; may hide non-support-related failures if detection is wrong.

## [sources/base-system/libarchive/cpio/test/test_option_m.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_m.c)
- Tests mtime preservation flag `-m` during extraction.
- Uses `test_option_m.cpio` with known epoch+1 mtime; verifies recent mtime without `-m` and exact mtime with `-m`.
- Risk: time assertions are stable here due fixed fixture metadata.

## [sources/base-system/libarchive/cpio/test/test_option_m.cpio.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_m.cpio.uu)
- Fixture for mtime preservation test.
- Contains one file timestamped to epoch+1.
- Risk: if regenerated incorrectly, `test_option_m.c` loses determinism.

## [sources/base-system/libarchive/cpio/test/test_option_passphrase.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_passphrase.c)
- Tests `--passphrase` handling for encrypted zip input in cpio extract mode.
- Uses `test_option_passphrase.zip` and validates two files plus `1 block` stderr.
- Risk: depends on zip encryption support path in libarchive and passphrase plumbing.

## [sources/base-system/libarchive/cpio/test/test_option_passphrase.zip.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_passphrase.zip.uu)
- Encrypted zip fixture for passphrase test.
- Decoded and consumed by `test_option_passphrase.c`.
- Risk: binary fixture opacity; password/format drift breaks test instantly.

## [sources/base-system/libarchive/cpio/test/test_option_t.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_t.c)
- **Purpose/role:** Validates table-of-contents mode (`-t`, `-it`, verbose/numeric variants).
- **Key symbols:** compares against fixture stdout, checks invalid combinations (`-ot`, `-in`), locale/timezone-aware expected date formatting.
- **Dependencies/integration:** uses `.cpio` + `.stdout` reference files and localtime/locale APIs.
- **Risks/study notes:** locale/timezone dependence is explicitly mitigated but still complex; verbose owner-name output intentionally not strict.

## [sources/base-system/libarchive/cpio/test/test_option_t.cpio.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_t.cpio.uu)
- Fixture archive for TOC listing tests.
- Used by `test_option_t.c`.
- Risk: must match expected listing fixtures exactly.

## [sources/base-system/libarchive/cpio/test/test_option_t.stdout.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_t.stdout.uu)
- Fixture for non-verbose TOC expected output.
- Compared with `-it` and `-t` stdout.
- Risk: tiny fixture but critical for output contract.

## [sources/base-system/libarchive/cpio/test/test_option_tv.stdout.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_tv.stdout.uu)
- Fixture for verbose TOC output.
- Extracted in `test_option_t.c` but full equality intentionally disabled due UID/name variability.
- Risk: partial use indicates known portability mismatch.

## [sources/base-system/libarchive/cpio/test/test_option_u.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_u.c)
- Tests overwrite semantics with `-u` in passthrough mode.
- Scenario: destination has newer content; without `-u` unchanged, with `-u` overwritten.
- Risk: relies on timestamp ordering via manual `utime`; behavior tied to mtime comparison logic.

## [sources/base-system/libarchive/cpio/test/test_option_uuencode.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_uuencode.c)
- Tests `--uuencode` output header (`begin 644`) with and without `-Z`.
- Signature-only validation.
- Risk: no decode/round-trip verification.

## [sources/base-system/libarchive/cpio/test/test_option_version.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_version.c)
- Minimal version flag test via `assertVersion(testprog, "bsdcpio")`.
- Integrates common version-check helper.
- Risk: low; depends mostly on shared helper expectations.

## [sources/base-system/libarchive/cpio/test/test_option_xz.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_xz.c)
- Tests `--xz` compression magic bytes.
- Supports skip when stderr says compression unavailable.
- Risk: stderr-substring dependency.

## [sources/base-system/libarchive/cpio/test/test_option_y.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_y.c)
- Tests `-y` bzip2 compression mode and `BZh9` signature.
- Skips when `canBzip2()` false.
- Risk: simple but codec availability dependent.

## [sources/base-system/libarchive/cpio/test/test_option_z.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_z.c)
- Tests `-z` gzip compression mode and gzip magic.
- Skips when gzip unsupported.
- Risk: mostly runtime capability gating.

## [sources/base-system/libarchive/cpio/test/test_option_zstd.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_option_zstd.c)
- **Purpose/role:** Tests `--zstd` compression and magic bytes.
- **Key symbols:** rich skip classifier for unsupported/internal/external-tool failures (`Unsupported compression`, spawn/write/close errors).
- **Dependencies/integration:** supports both linked zstd and external `zstd` executable model.
- **Risks/study notes:** similar brittleness as lz4 test due stderr string matching and platform process semantics.

## [sources/base-system/libarchive/cpio/test/test_owner_parse.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_owner_parse.c)
- **Purpose/role:** Unit tests for `owner_parse` user/group parser used by ownership options.
- **Key symbols:** includes `../cpio.h`, `lafe_err.h`; OS-specific `ROOT` mappings; `free_cpio_owner`, numeric/name parse cases, error-message assertions.
- **Dependencies/integration:** Directly validates parser internals rather than CLI; ties cpio option parsing to system account resolution.
- **Risks/study notes:** platform account assumptions (`root`, `Administrator`) and exact error strings may vary across localized or customized systems.

## [sources/base-system/libarchive/cpio/test/test_passthrough_dotdot.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_passthrough_dotdot.c)
- Tests passthrough destination `..` (`cpio -p ..`) correctness.
- Verifies verbose stderr path output and restored file metadata.
- Risk: relative-path normalization behavior is explicitly under test; sensitive to formatting changes in verbose output.

## [sources/base-system/libarchive/cpio/test/test_passthrough_reverse.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/cpio/test/test_passthrough_reverse.c)
- Tests passthrough when directory entry is listed after child file (reverse order from `find -d` style).
- Validates deferred directory metadata restoration and expected verbose output ordering.
- Risk: good regression guard for directory-finalization logic; stderr text ordering is strict.

