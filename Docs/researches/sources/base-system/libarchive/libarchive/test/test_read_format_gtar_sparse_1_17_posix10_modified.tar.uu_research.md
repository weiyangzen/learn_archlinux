# Research: sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix10_modified.tar.uu

Source group: `group-003657-a8d8537b8c22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix10.tar.uu`
- **Purpose:** Uuencoded GNU tar sparse-format `1.0` fixture (POSIX/PAX sparse map style) used to validate sparse-file reconstruction.
- **Important symbols/configuration:** Consumed by `test_read_format_gtar_sparse.c` via `verify_archive_file("test_read_format_gtar_sparse_1_17_posix10.tar", files)`.
- **Dependencies:** Requires test harness `extract_reference_file()` (uu decode) and tar reader with `archive_read_support_filter_all()` + `archive_read_support_format_tar()`.
- **Integration role:** Part of the sparse compatibility matrix (`1.13`, `1.17`, `posix00`, `posix01`, `posix10`) ensuring identical logical contents are produced across variants.
- **Risks:** Binary fixture is opaque; regressions are hard to diagnose without regenerating/inspecting decoded tar.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix10_modified.tar.uu`
- **Purpose:** Variant of the `posix10` sparse tar intentionally containing leading comment lines before sparse map metadata.
- **Important symbols/configuration:** `test_read_format_gtar_sparse.c` comments state this archive is uncompressed and meant to test ignoring pre-map comments (look for `#!gnu-sparse-format` near byte `0x600`).
- **Dependencies:** Used both by structured sparse test and `test_fuzz.c` (`test_fuzz_tar` fileset) for robustness coverage.
- **Integration role:** Regression guard for parser tolerance in sparse-map preamble handling and block reassembly paths.
- **Risks:** If comment-handling logic changes, this fixture can fail in ways that look like generic tar parse failures instead of sparse-specific bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_length.c`
- **Purpose:** Regression test that opens a compressed sparse tar and verifies exactly two entries then EOF.
- **Important symbols/configuration:** `DEFINE_TEST(test_read_format_gtar_sparse_length)`, `archive_read_support_filter_all`, `archive_read_support_format_tar`, tiny read buffer (`3` bytes).
- **Dependencies:** Fixture `test_read_format_gtar_sparse_length.tar.Z` (decoded from `.uu` by harness).
- **Integration role:** Checks header progression/termination behavior for sparse tar length handling, not payload data correctness.
- **Risks:** Minimal assertions; can miss wrong data reconstruction as long as header count/EOF behavior remains unchanged.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_length.tar.Z.uu`
- **Purpose:** Uuencoded `compress` (`.Z`) sparse-tar fixture for sparse-length EOF/header-count regression.
- **Important symbols/configuration:** Used only by `test_read_format_gtar_sparse_length.c`.
- **Dependencies:** Decoded by `extract_reference_file()`, then decompressed by libarchive filter stack at read time.
- **Integration role:** Supplies real-world-ish sparse+compressed input to validate archive traversal termination.
- **Risks:** `.Z` toolchain/format is legacy; fixture maintenance is harder than gzip/xz equivalents.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_skip_entry.c`
- **Purpose:** Verifies skipping of a huge sparse entry without fully reading it.
- **Important symbols/configuration:** `LITERAL_LL` macro for old compilers; first file size asserted as `10737418244`; second file `b` size `4`; second pass reads one block (`4096` at offset `0`) then advances.
- **Dependencies:** Uses `copy_reference_file()` on `.tar.Z.uu` so reader exercises uudecode+compress+tar pipeline; requires `archive_read_support_format_all()`.
- **Integration role:** Regression guard for sparse skip semantics and entry boundary alignment (`next_header` after partial read).
- **Risks:** No content-byte assertions for sparse data; mostly state-transition coverage.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_skip_entry.tar.Z.uu`
- **Purpose:** Uuencoded compressed sparse tar fixture with a very large sparse file followed by a small regular file.
- **Important symbols/configuration:** Opened directly as `.uu` in test, relying on auto filter detection (`uudecode` then `compress`).
- **Dependencies:** Bound to `test_read_format_gtar_sparse_skip_entry.c`.
- **Integration role:** Stress input for skip/seek correctness across layered filters and sparse extents.
- **Risks:** Coupled to filter auto-detection order; failures may appear as filter issues rather than sparse logic bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_huge_rpm.c`
- **Purpose:** Ensures malformed/huge-header RPM probe does not produce false archive entries.
- **Important symbols/configuration:** Asserts `archive_read_next_header == ARCHIVE_EOF`; asserts `archive_filter_code==ARCHIVE_FILTER_RPM`, `archive_filter_name=="rpm"`, `archive_format==ARCHIVE_FORMAT_EMPTY`.
- **Dependencies:** Fixture `test_read_format_huge_rpm.rpm` decoded by harness.
- **Integration role:** Bid/probe correctness and safety check for extreme RPM header metadata.
- **Risks:** Only checks empty result + filter/format IDs; does not inspect diagnostic error messages.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_huge_rpm.rpm.uu`
- **Purpose:** Uuencoded crafted RPM-like blob with oversized header section count.
- **Important symbols/configuration:** Embedded generation recipe sets RPM lead bytes and header with `0x800000` sections, then appends a tar archive (`input.txt`) to catch mis-bids.
- **Dependencies:** Consumed by `test_read_format_huge_rpm.c`.
- **Integration role:** Security/regression fixture for integer-overflow/over-allocation and wrong-format handoff risks in RPM reader.
- **Risks:** Highly synthetic; behavior may differ from in-the-wild RPM corruption patterns.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso.iso.Z.uu`
- **Purpose:** Uuencoded compressed ISO9660 fixture with only root directory.
- **Important symbols/configuration:** Used by `test_read_format_iso_Z.c:test1()`.
- **Dependencies:** Decoded via `extract_reference_file()`, read with `archive_read_support_filter_all/format_all`.
- **Integration role:** Baseline ISO parse test for root metadata/time fields, file count `1`, and format/filter IDs.
- **Risks:** Single-entry case has low structural complexity; limited parser-path coverage.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_2.iso.Z.uu`
- **Purpose:** Uuencoded compressed small ISO9660 tree fixture.
- **Important symbols/configuration:** Used by `test_read_format_iso_Z.c:test_small("...iso_2...")`.
- **Dependencies:** Same ISO read stack as other ISO_Z tests.
- **Integration role:** Validates mixed directory/file traversal and expected metadata for `.`/`A`/`A/B`/`C`/`C/D`.
- **Risks:** Content bytes for files are not verified in this test (`TODO` comments remain).

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_3.iso.Z.uu`
- **Purpose:** Same logical ISO as `iso_2`, but with non-standard PVD root directory record size (`68` bytes instead of `34`).
- **Important symbols/configuration:** Inline fixture note documents this as real-world non-standard data.
- **Dependencies:** Exercised by `test_read_format_iso_Z.c:test_small("...iso_3...")`.
- **Integration role:** Compatibility regression for tolerant ISO9660 parsing of malformed-but-seen-in-wild metadata.
- **Risks:** Tolerance behavior can conflict with strict validation hardening if policy changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_Z.c`
- **Purpose:** Core ISO9660 `.Z` regression test suite (`test1` + `test_small` shared checks).
- **Important symbols/configuration:** Uses small open buffer (`512`), asserts many `archive_entry_*` fields, filter `ARCHIVE_FILTER_COMPRESS`, format `ARCHIVE_FORMAT_ISO9660`.
- **Dependencies:** Fixtures `test_read_format_iso.iso.Z`, `test_read_format_iso_2.iso.Z`, `test_read_format_iso_3.iso.Z`.
- **Integration role:** Baseline ISO reader correctness and malformed-root-directory compatibility check.
- **Risks:** Timestamp/nlink expectations are strict and may be brittle across parser normalization changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_joliet.iso.Z.uu`
- **Purpose:** Uuencoded compressed Joliet ISO fixture with long filename, hardlink pair, symlink, and directory.
- **Important symbols/configuration:** Generated via documented `mkhybrid -J` script in `test_read_format_isojoliet_bz2.c`.
- **Dependencies:** Consumed by `test_read_format_isojoliet_bz2.c` with option `iso9660:rockridge` enabled.
- **Integration role:** Verifies Joliet path decoding and hardlink/symlink semantics under that option mix.
- **Risks:** Dual-extension precedence (Joliet vs Rock Ridge optioning) can be subtle and regression-prone.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_joliet_by_nero.iso.Z.uu`
- **Purpose:** Nero-produced Joliet fixture with versioned names (e.g., `;1`) to test stripping behavior.
- **Important symbols/configuration:** Used by `test_read_format_isojoliet_versioned.c`; comment credits external sample provider.
- **Dependencies:** Read with `archive_read_set_option(a, "iso9660", "rockridge", NULL)`.
- **Integration role:** Regression for vendor-specific Joliet naming quirks where version suffix should not leak into final pathname.
- **Risks:** Narrowly targets Nero behavior; may not generalize to other authoring tools.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_joliet_long.iso.Z.uu`
- **Purpose:** Uuencoded compressed Joliet fixture with very long names (built using `-joliet-long`).
- **Important symbols/configuration:** Generated by script in `test_read_format_isojoliet_long.c` using 100+ character basename patterns.
- **Dependencies:** Consumed by `test_read_format_isojoliet_long.c` with `iso9660:!rockridge`.
- **Integration role:** Stress test for long-path handling, hardlink resolution, and Joliet-long name decode paths.
- **Risks:** Edge-length cases are sensitive to off-by-one and buffer-limit bugs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_joliet_rockridge.iso.Z.uu`
- **Purpose:** Uuencoded compressed fixture containing both Joliet and Rock Ridge metadata.
- **Important symbols/configuration:** Used by `test_read_format_isojoliet_rr.c`.
- **Dependencies:** Opened with full auto format/filter support; test asserts `ARCHIVE_FORMAT_ISO9660_ROCKRIDGE`.
- **Integration role:** Confirms metadata precedence/merge behavior: UID/GID, symlink target, hardlink relation, timestamps, link counts.
- **Risks:** Cross-extension precedence rules are complex and easy to regress during parser refactors.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_iso_joliet_utf16be_overflow.c`
- **Purpose:** Security regression for UTF-16BE Joliet pathname buffer overflow in deep recursion.
- **Important symbols/configuration:** `DEFINE_TEST(test_read_format_iso_joliet_utf16be_overflow)` loops `archive_read_next_header` + `archive_read_data_skip` until failure; expects `ARCHIVE_FATAL`.
- **Dependencies:** Fixture `test_read_format_iso_joliet_utf16be_overflow.iso` (not `.Z`) and ISO reader path-building logic (`build_pathname_utf16be()` per comment).
- **Integration role:** Guards a heap-buffer-overflow fix by asserting fail-closed behavior (`Pathname is too long`) instead of overwrite/crash.
- **Risks:** Result is intentionally fatal; if error-classification policy changes, test may need synchronized updates.

