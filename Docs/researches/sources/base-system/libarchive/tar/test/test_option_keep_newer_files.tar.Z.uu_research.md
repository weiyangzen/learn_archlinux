# Research: sources/base-system/libarchive/tar/test/test_option_keep_newer_files.tar.Z.uu

Source group: `group-003679-b4c7d9844d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/tar/test/CMakeLists.txt`
- **Purpose:** Builds and registers `bsdtar_test` when `ENABLE_TAR && ENABLE_TEST`.
- **Key config/symbols:** `bsdtar_test_SOURCES`, `GENERATE_LIST_H(...)`, `DISCOVER_TESTS(...)`, optional ACL link libs, `run_bsdtar_test` custom target.
- **Dependencies/integration/risk:** Pulls from `test_utils` and `tar/test`; test discovery depends on `DEFINE_TEST` scanning; source-list drift can silently skip tests.

### `sources/base-system/libarchive/tar/test/test.h`
- **Purpose:** Shared test harness config for bsdtar tests.
- **Key config/symbols:** `KNOWNREF`, `ENVBASE`, `PROGRAM`, `PROGRAM_ALIAS`, `EXTRA_VERSION`.
- **Dependencies/integration/risk:** Includes `test_common.h`; central macro changes affect every tar test.

### `sources/base-system/libarchive/tar/test/test_0.c`
- **Purpose:** Sanity preflight (binary exists/executable/runs).
- **Key config/symbols:** `DEV_NULL` platform switch, `DEFINE_TEST(test_0)`.
- **Dependencies/integration/risk:** Uses `stat`, `systemf`; hard-fails early and aborts suite if runtime setup is bad.

### `sources/base-system/libarchive/tar/test/test_basic.c`
- **Purpose:** Basic create/extract roundtrip for files, hardlinks, symlinks, dirs.
- **Key config/symbols:** `make_files`, `verify_files`, `run_tar`.
- **Dependencies/integration/risk:** Relies on symlink capability and clean stderr/stdout; validates baseline archive semantics.

### `sources/base-system/libarchive/tar/test/test_copy.c`
- **Purpose:** Stresses copy behavior with long path names, links, formats (`default`, `ustar`, `pax`).
- **Key config/symbols:** `compute_loop_max`, `compute_filenames`, `verify_tree`, `LIMIT_USTAR`.
- **Dependencies/integration/risk:** Heavy OS/path-limit branching; long-path edge logic is brittle and platform-sensitive.

### `sources/base-system/libarchive/tar/test/test_crlf_mtree.c`
- **Purpose:** Verifies CRLF mtree parsing and archive construction.
- **Key config/symbols:** absolute `@METALOG.mtree`, raw tar block checks via `slurpfile`.
- **Dependencies/integration/risk:** Windows path rewriting and manual malloc/string ops; raw offsets assume stable tar layout.

### `sources/base-system/libarchive/tar/test/test_empty_mtree.c`
- **Purpose:** Regression for empty mtree input handling.
- **Key config/symbols:** minimal `#mtree` file and `cf @test1.mtree`.
- **Dependencies/integration/risk:** Ensures no bogus stderr; guards historical Issue 51 behavior.

### `sources/base-system/libarchive/tar/test/test_extract.tar.Z.uu`
- **Purpose:** UU-encoded compressed tar fixture (`.Z`).
- **Dependencies/integration/risk:** Consumed by extraction test; opaque golden binary, hard to inspect/edit.

### `sources/base-system/libarchive/tar/test/test_extract.tar.bz2.uu`
- **Purpose:** UU-encoded bzip2 tar fixture.
- **Dependencies/integration/risk:** Used for codec support path checks; fixture corruption would break codec test.

### `sources/base-system/libarchive/tar/test/test_extract.tar.grz.uu`
- **Purpose:** UU-encoded grzip tar fixture.
- **Dependencies/integration/risk:** Supports optional grzip coverage; availability varies by platform/toolchain.

### `sources/base-system/libarchive/tar/test/test_extract.tar.gz.uu`
- **Purpose:** UU-encoded gzip tar fixture.
- **Dependencies/integration/risk:** Baseline gzip extraction validation asset.

### `sources/base-system/libarchive/tar/test/test_extract.tar.lrz.uu`
- **Purpose:** UU-encoded lrzip tar fixture.
- **Dependencies/integration/risk:** External codec support can be missing.

### `sources/base-system/libarchive/tar/test/test_extract.tar.lz.uu`
- **Purpose:** UU-encoded lzip tar fixture.
- **Dependencies/integration/risk:** Optional codec path; test may skip based on runtime capability.

### `sources/base-system/libarchive/tar/test/test_extract.tar.lz4.uu`
- **Purpose:** UU-encoded lz4 tar fixture.
- **Dependencies/integration/risk:** Used with internal/external lz4 path tests.

### `sources/base-system/libarchive/tar/test/test_extract.tar.lzma.uu`
- **Purpose:** UU-encoded lzma tar fixture.
- **Dependencies/integration/risk:** Validates legacy compression handling.

### `sources/base-system/libarchive/tar/test/test_extract.tar.lzo.uu`
- **Purpose:** UU-encoded lzop tar fixture.
- **Dependencies/integration/risk:** Optional codec dependency.

### `sources/base-system/libarchive/tar/test/test_extract.tar.xz.uu`
- **Purpose:** UU-encoded xz tar fixture.
- **Dependencies/integration/risk:** Core xz extraction regression asset.

### `sources/base-system/libarchive/tar/test/test_extract.tar.zst.uu`
- **Purpose:** UU-encoded zstd tar fixture.
- **Dependencies/integration/risk:** Newer codec coverage; external helper fallback may vary.

### `sources/base-system/libarchive/tar/test/test_extract_tar_Z.c`
- **Purpose:** Extract `.tar.Z` fixture and verify file payloads.
- **Key symbols:** `extract_reference_file`, `assertTextFileContents`.
- **Risk:** Assumes support is always available (no skip branch unlike other codecs).

### `sources/base-system/libarchive/tar/test/test_extract_tar_bz2.c`
- **Purpose:** Test bzip2 tar list/extract with capability-based skip.
- **Key symbols:** `canBzip2()`, `-tf` probe.
- **Risk:** Behavior differs if bsdtar supports codec internally vs external tool.

### `sources/base-system/libarchive/tar/test/test_extract_tar_grz.c`
- **Purpose:** grzip extraction validation with skip fallback.
- **Key symbols:** `canGrzip()`, preflight `-tf`.
- **Risk:** Platform-specific availability.

### `sources/base-system/libarchive/tar/test/test_extract_tar_gz.c`
- **Purpose:** gzip extraction validation with capability checks.
- **Key symbols:** `canGzip()`.
- **Risk:** External gzip resolution can alter outcome.

### `sources/base-system/libarchive/tar/test/test_extract_tar_lrz.c`
- **Purpose:** lrzip extraction test.
- **Key symbols:** `canLrzip()`.
- **Risk:** Optional runtime support.

### `sources/base-system/libarchive/tar/test/test_extract_tar_lz.c`
- **Purpose:** lzip extraction test.
- **Key symbols:** `canLzip()`.
- **Risk:** Optional codec path.

### `sources/base-system/libarchive/tar/test/test_extract_tar_lz4.c`
- **Purpose:** lz4 extraction test.
- **Key symbols:** `canLz4()`.
- **Risk:** Internal/external codec differences.

### `sources/base-system/libarchive/tar/test/test_extract_tar_lzma.c`
- **Purpose:** lzma extraction test.
- **Key symbols:** `canLzma()`.
- **Risk:** Legacy codec support variability.

### `sources/base-system/libarchive/tar/test/test_extract_tar_lzo.c`
- **Purpose:** lzop extraction test.
- **Key symbols:** `canLzop()`.
- **Risk:** External tool dependency.

### `sources/base-system/libarchive/tar/test/test_extract_tar_xz.c`
- **Purpose:** xz extraction test.
- **Key symbols:** `canXz()`.
- **Risk:** Compiler/runtime feature matrix differences.

### `sources/base-system/libarchive/tar/test/test_extract_tar_zstd.c`
- **Purpose:** zstd extraction test with skip fallback.
- **Key symbols:** `canZstd()`.
- **Risk:** External `zstd` may be required.

### `sources/base-system/libarchive/tar/test/test_format_newc.c`
- **Purpose:** Validates `--format newc` creation/extraction and hardlink behavior.
- **Key symbols:** two scenarios (`file3` included/excluded).
- **Risk:** Confirms cpio-newc semantics diverge from tar defaults.

### `sources/base-system/libarchive/tar/test/test_help.c`
- **Purpose:** Ensures help aliases output consistently.
- **Key symbols:** `in_first_line`, compares `--help`, `-h`, `-W help`.
- **Risk:** Output format tweaks can break strict equality checks.

### `sources/base-system/libarchive/tar/test/test_leading_slash.c`
- **Purpose:** Ensures absolute paths are sanitized on extract and warning emitted.
- **Key symbols:** expected substring `"Removing leading '/'..."`.
- **Risk:** Message wording changes can cause false failures.

### `sources/base-system/libarchive/tar/test/test_leading_slash.tar.uu`
- **Purpose:** Fixture tar containing leading-slash member names/hardlink.
- **Integration/risk:** Input for path-sanitization regression.

### `sources/base-system/libarchive/tar/test/test_list_item.c`
- **Purpose:** Verifies `tf`/`tvf` output formatting, including long uname/gname fields.
- **Key symbols:** platform-specific `tvf_out` literals.
- **Risk:** Locale/date/format differences are tightly asserted.

### `sources/base-system/libarchive/tar/test/test_list_item.tar.uu`
- **Purpose:** Fixture archive plus embedded generation script.
- **Key notes:** Script documents deterministic creation (timestamps, uid/gid, append order).
- **Risk:** Mixed binary+script file is unusual; accidental edits can corrupt fixture.

### `sources/base-system/libarchive/tar/test/test_missing_file.c`
- **Purpose:** Validates error paths for missing input files.
- **Key symbols:** `invalid_stderr = {"INTERNAL ERROR"}`.
- **Risk:** Guards against panic-like diagnostics leakage.

### `sources/base-system/libarchive/tar/test/test_option_C_mtree.c`
- **Purpose:** Tests `-C` interaction with mtree `@file` input.
- **Key symbols:** absolute mtree path, raw tar block assertions.
- **Risk:** platform quoting/path normalization sensitivity.

### `sources/base-system/libarchive/tar/test/test_option_C_upper.c`
- **Purpose:** Comprehensive `-C` behavior matrix (basic, multiple, failures, absolute, malformed).
- **Key symbols:** 8 subtests.
- **Risk:** Strong CLI parsing expectations; shell quoting differences can impact Windows.

### `sources/base-system/libarchive/tar/test/test_option_H_upper.c`
- **Purpose:** Tests `-H` (follow symlinks on command line only).
- **Key symbols:** comparison with/without `-H`, selective symlink dereference.
- **Risk:** Symlink capability and Windows wildcard path have conditional behavior.

### `sources/base-system/libarchive/tar/test/test_option_L_upper.c`
- **Purpose:** Tests `-L` (follow symlinks broadly).
- **Key symbols:** expected symlink-to-regular transformation.
- **Risk:** Depends on filesystem symlink support and wildcard behavior on Windows.

### `sources/base-system/libarchive/tar/test/test_option_O_upper.c`
- **Purpose:** Tests `-O` output-to-stdout semantics in `x` and `t` modes.
- **Key symbols:** `-xOf`, `-tOf`, expected stderr content.
- **Risk:** Output-stream routing is strict and can regress subtly.

### `sources/base-system/libarchive/tar/test/test_option_P_upper.c`
- **Purpose:** Validates `--absolute-paths` (`-P`) extraction semantics.
- **Key symbols:** constructs absolute path under `testworkdir`, checks mangled vs absolute outputs.
- **Risk:** manual path arithmetic/quoting and Windows-space caveat.

### `sources/base-system/libarchive/tar/test/test_option_T_upper.c`
- **Purpose:** Tests `-T` file lists, mixed line endings, `--null`, and append/update flows.
- **Key symbols:** `gnarlyFilesSupported`, `filelist`/`filelist2`.
- **Risk:** newline-in-filename portability and TODO about `-C` in list files.

### `sources/base-system/libarchive/tar/test/test_option_U_upper.c`
- **Purpose:** Tests `-U` unlink behavior and interaction with symlinks/`-P`.
- **Key symbols:** 8 scenarios covering hardlinks and intermediate/final symlinks.
- **Risk:** Security-sensitive path-following behavior; easy regression target.

### `sources/base-system/libarchive/tar/test/test_option_X_upper.c`
- **Purpose:** Tests `-X` exclusion-file extraction behavior.
- **Key symbols:** exclusions file variants, overlap with includes, wildcard patterns.
- **Risk:** Pattern parser edge cases (newline handling, empty file).

### `sources/base-system/libarchive/tar/test/test_option_a.c`
- **Purpose:** Tests `-a/--auto-compress` suffix-based format/compression selection.
- **Key symbols:** magic-byte assertions for `.Z`, `.zip`, `.uu`.
- **Risk:** precedence rules (`--uuencode` vs suffix) are subtle and explicitly asserted.

### `sources/base-system/libarchive/tar/test/test_option_acls.c`
- **Purpose:** Cross-platform ACL preservation/omission tests for archive/extract flags.
- **Key symbols:** large ACL compare helpers (`compare_acl_entry`, `compare_acls`), many platform macros.
- **Dependencies/risk:** OS ACL APIs vary widely (Darwin/FreeBSD/Linux/Solaris/richacl); highest complexity and fragility in this set.

### `sources/base-system/libarchive/tar/test/test_option_b.c`
- **Purpose:** Tests blocking factor `-b` and padding differences (file vs pipe output).
- **Key symbols:** `USTAR_OPT`, expected archive sizes.
- **Risk:** relies on external `cat`; behavior tied to stream type detection.

### `sources/base-system/libarchive/tar/test/test_option_b64encode.c`
- **Purpose:** Tests `--b64encode` output wrapper.
- **Key symbols:** magic header `begin-base64 644`.
- **Risk:** Encapsulation format must remain stable.

### `sources/base-system/libarchive/tar/test/test_option_exclude.c`
- **Purpose:** Tests `--exclude` filtering with include selections and missing entries.
- **Key symbols:** 9 extraction scenarios.
- **Risk:** include/exclude precedence and exit code semantics are tightly checked.

### `sources/base-system/libarchive/tar/test/test_option_exclude_vcs.c`
- **Purpose:** Verifies `--exclude-vcs` removes common VCS metadata across create/extract combinations.
- **Key symbols:** exhaustive list (`.git`, `.svn`, `CVS`, `.hg`, `_darcs`, etc.).
- **Risk:** Long assertion list is maintenance-heavy but good coverage of canonical patterns.

### `sources/base-system/libarchive/tar/test/test_option_fflags.c`
- **Purpose:** Tests filesystem flags (`nodump`) preservation with `--fflags`.
- **Key symbols:** `clear_fflags`, `assertEqualFflags`/`assertUnequalFflags`.
- **Risk:** Heavily filesystem/OS-dependent; ioctl/chflags paths differ.

### `sources/base-system/libarchive/tar/test/test_option_gid_gname.c`
- **Purpose:** Validates `--gid/--gname` header-field encoding in ustar.
- **Key symbols:** byte-offset checks (`+116`, `+297`).
- **Risk:** Low-level header layout assumptions.

### `sources/base-system/libarchive/tar/test/test_option_group.c`
- **Purpose:** Validates combined `--group` parsing (`id`, `name`, `name:id`).
- **Key symbols:** same header offsets as gid/gname test.
- **Risk:** Parsing precedence regressions.

### `sources/base-system/libarchive/tar/test/test_option_grzip.c`
- **Purpose:** Tests `--grzip` creation and magic signature.
- **Key symbols:** checks `GRZipII...` prefix.
- **Risk:** Optional external/internal codec availability.

### `sources/base-system/libarchive/tar/test/test_option_ignore_zeros.c`
- **Purpose:** Tests `--ignore-zeros` in list/extract/create/update modes over concatenated tar streams.
- **Key symbols:** `make_files`, mode-specific tests including `r/u`.
- **Risk:** includes Windows skip note; depends on external `cat`.

### `sources/base-system/libarchive/tar/test/test_option_j.c`
- **Purpose:** Tests `-j` bzip2 creation path.
- **Key symbols:** signature `BZh9`, fallback on `canBzip2`.
- **Risk:** external helper vs built-in variation.

### `sources/base-system/libarchive/tar/test/test_option_k.c`
- **Purpose:** Tests `-k` keep-old-files during extraction and duplicate member resolution.
- **Key symbols:** archive with multiple versions of same names.
- **Risk:** overwrite policy regressions.

### `sources/base-system/libarchive/tar/test/test_option_keep_newer_files.c`
- **Purpose:** Tests `--keep-newer-files` extraction timestamp policy.
- **Dependencies:** uses reference `.tar.Z` fixture with old mtime.
- **Risk:** mtime comparison semantics can vary if timestamp handling changes.

### `sources/base-system/libarchive/tar/test/test_option_keep_newer_files.tar.Z.uu`
- **Purpose:** Fixture archive containing old `file` entry for keep-newer test.
- **Integration/risk:** Golden compressed payload; hard to regenerate without toolchain.

### `sources/base-system/libarchive/tar/test/test_option_lrzip.c`
- **Purpose:** Tests `--lrzip` creation and signature.
- **Key symbols:** magic `LRZI\0`.
- **Risk:** optional codec support.

### `sources/base-system/libarchive/tar/test/test_option_lz4.c`
- **Purpose:** Tests `--lz4` with nuanced external-tool failure modes.
- **Key symbols:** multiple error-string branches (`Can't launch/write/Error closing`), magic `\x04\x22\x4d\x18`.
- **Risk:** Error text matching is brittle but captures real portability differences.

### `sources/base-system/libarchive/tar/test/test_option_lzma.c`
- **Purpose:** Tests `--lzma` create path and magic bytes.
- **Key symbols:** handles `"Unsupported compression"` specially.
- **Risk:** legacy codec availability differences.

### `sources/base-system/libarchive/tar/test/test_option_lzop.c`
- **Purpose:** Tests `--lzop` create path and magic bytes.
- **Key symbols:** lzop header check.
- **Risk:** external dependency variability.

### `sources/base-system/libarchive/tar/test/test_option_mtime.c`
- **Purpose:** Tests `--mtime` and `--clamp-mtime`, including archive-to-archive transform.
- **Key symbols:** Windows `systemf` macro workaround, explicit UTC timestamps.
- **Risk:** timestamp precision/epoch handling portability.

### `sources/base-system/libarchive/tar/test/test_option_n.c`
- **Purpose:** Tests `-n` no-recursion behavior in create/list flows.
- **Key symbols:** validates selection behavior and non-existent path errors.
- **Risk:** exit-status assertions are platform-conditional (`WEXITSTATUS` guarded).

### `sources/base-system/libarchive/tar/test/test_option_newer_than.c`
- **Purpose:** Tests `--newer-than` on create and extract.
- **Key symbols:** staged mtimes with `sleepUntilAfter`, directory inclusion interactions.
- **Risk:** time-based tests can be flaky on coarse timestamp filesystems.

### `sources/base-system/libarchive/tar/test/test_option_nodump.c`
- **Purpose:** Tests `--nodump` excluding nodump-flagged files.
- **Key symbols:** `assertSetNodump`, with/without flag comparison.
- **Risk:** requires filesystem support for nodump.

### `sources/base-system/libarchive/tar/test/test_option_older_than.c`
- **Purpose:** Tests `--older-than` inclusion filtering on create/extract.
- **Key symbols:** mirrors newer-than but inverse expectations.
- **Risk:** time ordering assumptions.

### `sources/base-system/libarchive/tar/test/test_option_owner.c`
- **Purpose:** Validates `--owner` parsing (`id`, `name`, `name:id`) and header fields.
- **Key symbols:** uid/uname offsets (`+108`, `+265`).
- **Risk:** strict ustar-field assumptions.

### `sources/base-system/libarchive/tar/test/test_option_passphrase.c`
- **Purpose:** Tests extracting encrypted zip with `--passphrase`.
- **Dependencies:** uses `test_option_passphrase.zip` fixture.
- **Risk:** crypto backend/zip-encryption support differences.

### `sources/base-system/libarchive/tar/test/test_option_passphrase.zip.uu`
- **Purpose:** UU-encoded encrypted zip fixture for passphrase test.
- **Integration/risk:** Sensitive to encoding corruption; opaque payload.

### `sources/base-system/libarchive/tar/test/test_option_q.c`
- **Purpose:** Tests `-q/--fast-read` early-stop extraction behavior with duplicate entries.
- **Key symbols:** first-match vs full-scan expected contents.
- **Risk:** performance optimization must preserve deterministic selection semantics.

### `sources/base-system/libarchive/tar/test/test_option_r.c`
- **Purpose:** Deep test of append mode `-r` and archive structural correctness.
- **Key symbols:** raw block-offset checks, randomized large payload, end-of-archive markers.
- **Risk:** low-level tar layout assumptions; strong regression detector.

### `sources/base-system/libarchive/tar/test/test_option_s.c`
- **Purpose:** Extensive substitution (`-s`) coverage for names, symlink targets, hardlinks, flags (`g`, `b`, `S`, `R`, etc.).
- **Key symbols:** multi-stage create/extract pipelines plus prebuilt fixture use.
- **Risk:** very broad and complex; high maintenance but critical for rename semantics.

### `sources/base-system/libarchive/tar/test/test_option_s.tar.Z.uu`
- **Purpose:** Prebuilt fixture enabling deterministic hardlink/symlink substitution edge tests.
- **Integration/risk:** Supports cases that are hard to synthesize reliably at runtime.

### `sources/base-system/libarchive/tar/test/test_option_safe_writes.c`
- **Purpose:** Tests `--safe-writes` overwrite behavior across regular files, links, and dirs.
- **Key symbols:** crafted conflicting destination object types.
- **Risk:** filesystem semantics can vary; ensures safer replacement path works.

### `sources/base-system/libarchive/tar/test/test_option_uid_uname.c`
- **Purpose:** Validates `--uid/--uname` header encoding combinations.
- **Key symbols:** header checks at uid/uname offsets.
- **Risk:** strict binary header assertions.

### `sources/base-system/libarchive/tar/test/test_option_uuencode.c`
- **Purpose:** Tests `--uuencode` output wrapper (with and without compression).
- **Key symbols:** checks `begin 644` prefix.
- **Risk:** wrapper format stability.

### `sources/base-system/libarchive/tar/test/test_option_xattrs.c`
- **Purpose:** Tests xattr preservation with `--xattrs/--no-xattrs`.
- **Key symbols:** `setXattr/getXattr`, four archive/extract combinations.
- **Risk:** xattr namespace/filesystem support variability.

### `sources/base-system/libarchive/tar/test/test_option_xz.c`
- **Purpose:** Tests `--xz` create path and xz magic bytes.
- **Key symbols:** handles `"Unsupported compression"` skip.
- **Risk:** optional codec availability.

### `sources/base-system/libarchive/tar/test/test_option_z.c`
- **Purpose:** Tests `-z` gzip create path and gzip signature.
- **Key symbols:** `canGzip()` fallback.
- **Risk:** external gzip dependency differences.

### `sources/base-system/libarchive/tar/test/test_option_zstd.c`
- **Purpose:** Tests `--zstd` create path with nuanced external-helper error handling.
- **Key symbols:** multiple error-string branches, zstd magic check.
- **Risk:** fragile string matching; necessary for cross-platform process-spawn behavior.

### `sources/base-system/libarchive/tar/test/test_patterns.c`
- **Purpose:** Pattern-matching regression tests across POSIX absolute paths and Windows drive/UNC variants.
- **Key symbols:** `tar2aExpected`, large matrix of expected extracted/non-extracted files.
- **Risk:** very sensitive to path normalization/security hardening changes.

### `sources/base-system/libarchive/tar/test/test_patterns_2.tar.uu`
- **Purpose:** Fixture archive for absolute-path pattern tests.
- **Integration/risk:** Includes `/tmp/...` paths; used to validate exact matching semantics.

### `sources/base-system/libarchive/tar/test/test_patterns_3.tar.uu`
- **Purpose:** Fixture with mixed leading-slash and relative entries.
- **Integration/risk:** Enables mismatch/match regression checks for pattern prefixes.

### `sources/base-system/libarchive/tar/test/test_patterns_4.tar.uu`
- **Purpose:** Fixture containing Windows drive/UNC style path entries.
- **Integration/risk:** Security/path-sanitization edge-case corpus; large opaque golden file.

### `sources/base-system/libarchive/tar/test/test_print_longpath.c`
- **Purpose:** Verifies `-t` printing of very long paths from fixture.
- **Key symbols:** generated expected output buffer with repeated segments.
- **Risk:** strict textual comparison; formatting changes break test.

### `sources/base-system/libarchive/tar/test/test_print_longpath.tar.Z.uu`
- **Purpose:** Fixture archive containing long nested path names.
- **Integration/risk:** Supports long-path listing regression coverage.

### `sources/base-system/libarchive/tar/test/test_stdio.c`
- **Purpose:** Validates stdout/stderr conventions across `c/t/x`, verbose modes, stdin/stdout archive streams, and `-O`.
- **Key symbols:** expected `cvf_err`, `tf_out`, `xvf_err`, `tvf_contains`.
- **Risk:** CLI UX compatibility checks (esp SUSv2 expectations) are strict and platform-visible.

### `sources/base-system/libarchive/tar/test/test_strip_components.c`
- **Purpose:** Tests `--strip-components` on extract and create, including symlink/hardlink corner cases.
- **Key symbols:** paired tests `test` vs `test2`, fixture-independent plus nuanced hardlink notes.
- **Risk:** hardlink ordering dependence makes behavior subtle; comments document ambiguity.

### `sources/base-system/libarchive/tar/test/test_symlink_dir.c`
- **Purpose:** Tests symlink handling for directory extraction with and without `-P`.
- **Key symbols:** compares replacement vs following behavior for dir symlinks; includes hardlink case.
- **Risk:** security-relevant semantics (symlink traversal) across multiple object types.

### `sources/base-system/libarchive/tar/test/test_version.c`
- **Purpose:** Smoke test for `--version` output.
- **Key symbols:** `assertVersion(testprog, "bsdtar")`.
- **Integration/risk:** Minimal but central CLI identity check.

