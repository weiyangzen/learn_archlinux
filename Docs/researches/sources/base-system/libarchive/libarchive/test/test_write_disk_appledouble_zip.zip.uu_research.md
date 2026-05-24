# Research: sources/base-system/libarchive/libarchive/test/test_write_disk_appledouble_zip.zip.uu

Source group: `group-003671-6e9f2559c046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_too_many_filters.gz.uu`
- **Purpose:** Uuencoded gzip fixture that recursively decompresses to itself, used to stress filter-chain handling.
- **Important symbols/config:** `begin ... test_read_too_many_filters.gz` payload; comment ties it to `test_read_too_many_filters`.
- **Dependencies/integration:** Consumed by libarchive test harness via `extract_reference_file()`-style fixture loading.
- **Risks/study notes:** Security-regression sentinel (infinite gunzip filter spawning / crash risk). Any byte change invalidates the test intent.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_truncated.c`
- **Purpose:** Verifies `archive_read_*` behavior on progressively truncated tar streams.
- **Important symbols/config:** `DEFINE_TEST(test_read_truncated)`, `buff/buff2`, loops over truncation size; checks `ARCHIVE_FATAL` vs `ARCHIVE_OK/EOF`.
- **Dependencies/integration:** Uses in-memory writer/reader APIs (`archive_write_open_memory`, `archive_read_open_memory`) and test helpers (`fill_with_pseudorandom_data`, assert macros).
- **Risks/study notes:** Encodes exact tar block-boundary assumptions (512-byte logic); sensitive to reader error-policy changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_read_truncated_filter.c`
- **Purpose:** Checks truncated compressed streams (gzip/bzip2/xz/lzma/lzip/lzop/compress) produce errors and non-null diagnostics.
- **Important symbols/config:** `test_truncation(...)`, `set_compression` callback, `can_prog`/`use_prog`, truncation via `used1 - used1/64`.
- **Dependencies/integration:** Relies on optional filter support and external compressor fallback paths (`ARCHIVE_WARN` behavior).
- **Risks/study notes:** Platform-dependent outcomes (native vs program filter); test guards this but still fragile around error string specifics.

### FILE: `sources/base-system/libarchive/libarchive/test/test_short_writes.c`
- **Purpose:** Validates writer correctness when client callback performs short writes.
- **Important symbols/config:** `struct checker`, `short_write_callback` (max 100 bytes), `full_write_callback`, `archive_write_set_bytes_in_last_block(1)`.
- **Dependencies/integration:** Exercises buffered/unbuffered write paths and compares byte-identical outputs.
- **Risks/study notes:** `checker_free` uses `archive_read_free` on write archives (likely intentional tolerance test or bug smell); worth targeted follow-up.

### FILE: `sources/base-system/libarchive/libarchive/test/test_sparse_basic.c`
- **Purpose:** Cross-platform sparse-file detection/encoding tests for `archive_read_disk`.
- **Important symbols/config:** `struct sparse {DATA,HOLE,END}`, `MIN_HOLE` (32 MiB), `verify_sparse_file`, `verify_sparse_file2`, `ARCHIVE_READDISK_NO_SPARSE`.
- **Dependencies/integration:** Heavy OS-conditional logic (`SEEK_HOLE`, FIEMAP, Windows FSCTL sparse APIs, ZFS/pathconf behavior).
- **Risks/study notes:** Filesystem-dependent semantics are core risk; test includes skip logic and large hole sizes to reduce flakiness.

### FILE: `sources/base-system/libarchive/libarchive/test/test_splitted_rar_seek_support_aa.uu`
- **Purpose:** First uuencoded part of split RAR seek-support fixture.
- **Important symbols/config:** `begin 644 test_splitted_rar_seek_support_aa`.
- **Dependencies/integration:** Used with `_ab` and `_ac` counterparts to reconstruct multi-part sample for seek tests.
- **Risks/study notes:** Opaque binary fixture; order and integrity of parts are mandatory.

### FILE: `sources/base-system/libarchive/libarchive/test/test_splitted_rar_seek_support_ab.uu`
- **Purpose:** Second uuencoded segment of split RAR fixture set.
- **Important symbols/config:** `begin 644 test_splitted_rar_seek_support_ab`.
- **Dependencies/integration:** Continuation chunk required for full test asset.
- **Risks/study notes:** Partial corruption yields misleading parser/seek failures unrelated to code changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_splitted_rar_seek_support_ac.uu`
- **Purpose:** Third uuencoded segment completing split RAR seek-support fixture.
- **Important symbols/config:** `begin 644 test_splitted_rar_seek_support_ac`.
- **Dependencies/integration:** Final piece in aa/ab/ac fixture chain.
- **Risks/study notes:** Treat as immutable test corpus; avoid normalization/line-ending edits.

### FILE: `sources/base-system/libarchive/libarchive/test/test_tar_filenames.c`
- **Purpose:** Exercises tar pathname edge lengths near split boundaries and dir trailing-slash normalization.
- **Important symbols/config:** `test_filename(prefix,dlen,flen)`, `archive_write_set_format_pax_restricted`, parameter sweeps around boundary sizes.
- **Dependencies/integration:** In-memory write/read round-trip through generic format/filter support.
- **Risks/study notes:** Encodes expectations for tar directory canonicalization (`dirname + "/"`).

### FILE: `sources/base-system/libarchive/libarchive/test/test_tar_large.c`
- **Purpose:** Stress-tests very large tar entry sizes (2GB to 1TB) without high memory cost.
- **Important symbols/config:** `tests[]` with overflow boundaries; custom `memory_write/read/read_skip` and `memblock/memdata` structures.
- **Dependencies/integration:** Uses tar pax-restricted writer + tar reader, simulating zero-copy large data streaming.
- **Risks/study notes:** Critical for 32-bit/64-bit size-overflow regressions; subtle callback logic makes maintenance error-prone.

### FILE: `sources/base-system/libarchive/libarchive/test/test_ustar_filename_encoding.c`
- **Purpose:** Validates ustar header charset conversions across locales/encodings and Windows UTF-16 APIs.
- **Important symbols/config:** Multiple `DEFINE_TEST(...)` cases; `archive_write_set_options("hdrcharset=...")`; byte-level `assertEqualMem`.
- **Dependencies/integration:** Depends on locale availability (`setlocale`) and iconv conversion support; Windows-only `_w` API paths.
- **Risks/study notes:** High environment sensitivity; many tests skip correctly when locale/charset conversion unavailable.

### FILE: `sources/base-system/libarchive/libarchive/test/test_ustar_filenames.c`
- **Purpose:** Verifies strict ustar filename and dirname length constraints and prefix/suffix handling.
- **Important symbols/config:** Failure thresholds: files fail when `flen > 100`, dirs fail when `flen >= 100`; multiple boundary loops.
- **Dependencies/integration:** Uses pure ustar writer (`archive_write_set_format_ustar`) and read-back validation.
- **Risks/study notes:** Encodes nuanced file-vs-dir limit behavior; TODO comments indicate incomplete coverage (255 total limit not fully probed).

### FILE: `sources/base-system/libarchive/libarchive/test/test_v7tar_filename_encoding.c`
- **Purpose:** Windows-only negative test for v7tar UTF-16 pathname conversion failure to CP437.
- **Important symbols/config:** `test_v7tar_filename_encoding_fail_UTF16_win`, expected `ARCHIVE_FAILED` and exact error string.
- **Dependencies/integration:** Mirrors ustar fail-path behavior but for v7 tar format.
- **Risks/study notes:** Error-message exact match may break with wording changes.

### FILE: `sources/base-system/libarchive/libarchive/test/test_warn_missing_hardlink_target.c`
- **Purpose:** Ensures clear failure when writing a hardlink whose target does not exist.
- **Important symbols/config:** Expects `ARCHIVE_FAILED`, `archive_errno == ENOENT`, specific diagnostic string.
- **Dependencies/integration:** Direct `archive_write_disk_new` behavior contract test.
- **Risks/study notes:** Diagnostic string stability is part of API UX here.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk.c`
- **Purpose:** Broad functional coverage of `archive_write_disk` creation semantics (files/dirs/overwrite/size rules/Windows path sanitization).
- **Important symbols/config:** Helpers `create*`, `UMASK`, `MODE_MASK`; tests for explicit size truncation, unset size, mtime, and `..` path handling.
- **Dependencies/integration:** Heavy filesystem interaction; platform branches for Windows vs POSIX.
- **Risks/study notes:** Central regression surface for extraction semantics; contains historical API-behavior rationale in comments (size as write cap).

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_appledouble.c`
- **Purpose:** macOS-specific AppleDouble merge behavior and optional HFS compression interaction tests.
- **Important symbols/config:** `has_xattr`, `clean_acl`, options including `ARCHIVE_EXTRACT_HFS_COMPRESSION_FORCED`.
- **Dependencies/integration:** Requires Apple platform features (`UF_COMPRESSED`, xattr, zlib, ACL APIs) and reference fixtures.
- **Risks/study notes:** Highly environment-sensitive; validates metadata merge/removal of `._*` files and xattr/ACL correctness.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_appledouble.cpio.gz.uu`
- **Purpose:** Uuencoded compressed cpio fixture for AppleDouble extraction tests.
- **Important symbols/config:** `begin 644 test_write_disk_appledouble.cpio.gz`.
- **Dependencies/integration:** Input corpus for `test_write_disk_appledouble`.
- **Risks/study notes:** Binary golden data; preserve byte-for-byte.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_appledouble_zip.zip.uu`
- **Purpose:** Uuencoded zip fixture containing AppleDouble entries for zip-path coverage.
- **Important symbols/config:** `begin 644 test_write_disk_appledouble_zip.zip`.
- **Dependencies/integration:** Used by `test_write_disk_appledouble_zip`.
- **Risks/study notes:** Verifies cross-format AppleDouble handling; fixture corruption can masquerade as parser bug.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_failures.c`
- **Purpose:** Confirms extraction failure into non-writable directories.
- **Important symbols/config:** POSIX-only path; pre-check whether environment actually blocks write; expects `ARCHIVE_FAILED` on header write.
- **Dependencies/integration:** Uses real permissions and `archive_write_disk` error handling.
- **Risks/study notes:** Defensive skip avoids false negatives on unusual permission models.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_fixup.c`
- **Purpose:** Ensures fixup logic does not follow symlinks when applying metadata.
- **Important symbols/config:** Creates `dir1/dir2` then symlinks with same names pointing to file/dir; verifies link targets and original modes unchanged.
- **Dependencies/integration:** POSIX symlink support required (`canSymlink()` gating).
- **Risks/study notes:** Security-relevant symlink traversal guard.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_hardlink.c`
- **Purpose:** Comprehensive hardlink restoration semantics across tar/cpio-style entry patterns.
- **Important symbols/config:** `UMASK`, multiple scenarios (`link1..link5`), size `0` vs unset size behavior, dangling symlink hardlink case (`HAVE_LINKAT`).
- **Dependencies/integration:** Filesystem hardlink/symlink support; platform-conditional behavior.
- **Risks/study notes:** Encodes authoritative metadata rules and data-carrying semantics for hardlink entries; high regression value.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_hfs_compression.c`
- **Purpose:** macOS-specific validation of forced HFS+ compression extraction vs normal extraction.
- **Important symbols/config:** Checks `UF_COMPRESSED`, `com.apple.decmpfs`, `com.apple.ResourceFork`, footer bytes via `get_rsrc_footer`.
- **Dependencies/integration:** Needs Apple xattr/compression support plus reference tgz fixture.
- **Risks/study notes:** Strongly platform/version dependent; test compares extracted content equality between compressed/uncompressed paths.

