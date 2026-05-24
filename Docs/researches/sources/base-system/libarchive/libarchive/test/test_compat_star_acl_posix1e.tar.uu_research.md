# Research: sources/base-system/libarchive/libarchive/test/test_compat_star_acl_posix1e.tar.uu

Source group: `group-003649-bf4b67a7bb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_compat_star_acl.c`
- **Purpose:** Validates ACL parsing compatibility for `star`-created tar archives, covering POSIX.1e ACLs and NFSv4 ACLs without requiring host FS ACL support.
- **Key symbols/config:** `acls0..acls5` expected ACL vectors; `DEFINE_TEST(test_compat_star_acl_posix1e)` and `DEFINE_TEST(test_compat_star_acl_nfs4)`; uses `archive_entry_acl_reset`, `assertEntryCompareAcls`, and mode checks (`0142`, `0543`).
- **Dependencies:** libarchive read APIs (`archive_read_*`), test harness helpers (`extract_reference_file`, `assertA`, `assertEqualIntA`), ACL constants from `archive_entry`.
- **Integration role:** Regression/compatibility gate for ACL interpretation in tar reader and pax/ACL metadata decoding.
- **Risks:** Subtle ACL-mask/mode regressions are easy; one size expression is odd (`sizeof(acls4)/sizeof(acls0[4])`) though equivalent in practice (same struct type), so readability risk.

### `sources/base-system/libarchive/libarchive/test/test_compat_star_acl_nfs4.tar.uu`
- **Purpose:** UU-encoded binary fixture for NFSv4 ACL compatibility test.
- **Important content:** Encoded tar appears to include pax extended headers and ACL text records (including allow/deny/inheritance semantics).
- **Dependencies:** Decoded by test harness via reference-file extraction before `archive_read_open_filename`.
- **Integration role:** Golden input for `test_compat_star_acl_nfs4`.
- **Risks:** Binary fixture opacity; corruption or accidental re-encoding changes can silently invalidate test intent.

### `sources/base-system/libarchive/libarchive/test/test_compat_star_acl_posix1e.tar.uu`
- **Purpose:** UU-encoded tar fixture for POSIX.1e ACL compatibility.
- **Important content:** Includes pax ACL keys (`SCHILY.acl.access`, `SCHILY.acl.default`) used to verify libarchive ACL mapping and mode derivation.
- **Dependencies:** Same fixture pipeline as other `.uu` files.
- **Integration role:** Golden source for `test_compat_star_acl_posix1e`.
- **Risks:** Hard to review manually; ACL semantics are encoded in payload, not declarative metadata.

### `sources/base-system/libarchive/libarchive/test/test_compat_tar_directory.c`
- **Purpose:** Ensures legacy tar directory detection works when directories are represented by trailing slash in regular-file headers and bogus size fields.
- **Key symbols/config:** `test_compat_tar_directory_1`; asserts `AE_IFDIR`, checks sizes (`1` then `0`), EOF, and `ARCHIVE_FORMAT_TAR`.
- **Dependencies:** Generic `archive_read_support_filter_all/format_all`.
- **Integration role:** Protects tar reader block-skip logic from misusing directory size fields.
- **Risks:** Regression could cause misaligned reads and downstream header parse failures.

### `sources/base-system/libarchive/libarchive/test/test_compat_tar_directory_1.tar.uu`
- **Purpose:** UU-encoded tar fixture with legacy and ustar directory entries.
- **Integration role:** Exercises the exact malformed/legacy directory header patterns targeted by `test_compat_tar_directory.c`.
- **Risks:** Fixture brittleness; if regenerated differently, boundary behavior under test may disappear.

### `sources/base-system/libarchive/libarchive/test/test_compat_tar_hardlink.c`
- **Purpose:** Tests tar hardlink size-handling compatibility between POSIX-1988 vs pax-2001 expectations.
- **Key symbols/config:** `test_compat_tar_hardlink_1`; validates first regular file then hardlink entry with `size==0`; verifies EOF to catch past over-read bug.
- **Dependencies:** tar reader autodetection behavior in libarchive.
- **Integration role:** Regression test for historical bug (libarchive 2.4.12 overran EOF by obeying hardlink size).
- **Risks:** Format autodetect changes can reintroduce overread or truncated-parse issues.

### `sources/base-system/libarchive/libarchive/test/test_compat_tar_hardlink_1.tar.uu`
- **Purpose:** UU-encoded tar fixture modeling real-world hardlink ambiguity.
- **Integration role:** Reproduces edge case where hardlink appears near archive end.
- **Risks:** If altered, test may no longer cover EOF-overrun condition.

### `sources/base-system/libarchive/libarchive/test/test_compat_uudecode.c`
- **Purpose:** Verifies UU filter ignores junk bytes after `end` marker, matching classic `uudecode` behavior.
- **Key symbols/config:** Inline `archive_data` with uuencoded compressed tar and trailing NUL junk; checks filter chain order (`COMPRESS`, then `UU`) and format `TAR_USTAR`.
- **Dependencies:** `read_open_memory`, uu + compress filters.
- **Integration role:** Ensures tolerant text-wrapped decoder behavior for messy inputs.
- **Risks:** Strict parser changes could reject valid-in-practice uu data.

### `sources/base-system/libarchive/libarchive/test/test_compat_uudecode_large.c`
- **Purpose:** Large-file variant of uu decode compatibility.
- **Key symbols/config:** Reads `test_compat_uudecode_large.tar.Z.uu`, expects entries `file1`, `file2`, `file3`, same filter chain checks.
- **Dependencies:** file-based open path (`archive_read_open_filename(..., 2)` very small block size).
- **Integration role:** Stresses streaming/line handling on larger uu payloads.
- **Risks:** Buffering regressions, short-read behavior, or line-length handling issues.

### `sources/base-system/libarchive/libarchive/test/test_compat_uudecode_large.tar.Z.uu`
- **Purpose:** UU-encoded compressed tar fixture for large-uu decode scenario.
- **Integration role:** Data source for large uudecode compatibility test.
- **Risks:** Very large opaque blob; accidental truncation/whitespace damage is hard to detect visually.

### `sources/base-system/libarchive/libarchive/test/test_compat_xz.c`
- **Purpose:** Validates xz decompression compatibility, including concatenated stream handling.
- **Key symbols/config:** `compat_xz(name)` expected entry names `f1,f2,f3,d1/f1,d1/f2,d1/f3`; checks filter code/name (`XZ`/`"xz"`), format `TAR_USTAR`.
- **Dependencies:** `archive_read_support_filter_xz`; skips if unsupported (`ARCHIVE_WARN`).
- **Integration role:** Filter-layer compatibility gate and archive enumeration sanity check.
- **Risks:** Multi-stream xz behavior can regress if decompressor backend or wrapper logic changes.

### `sources/base-system/libarchive/libarchive/test/test_compat_xz_1.txz.uu`
- **Purpose:** UU-encoded `.txz` fixture for xz compatibility test.
- **Integration role:** Encapsulates known-good xz stream composition used by `test_compat_xz`.
- **Risks:** Encoded fixture may hide whether concatenated-stream property remains represented.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip.c`
- **Purpose:** Broad ZIP compatibility/regression suite (junk between entries, data-descriptor handling, SFX leading garbage, seek/non-seek behavior, path normalization, hang regression).
- **Key symbols/config:** `DEFINE_TEST(test_compat_zip_1..8)` plus helper `compat_zip_6_verify`; uses `archive_zlib_version()` gating, `read_open_memory_seek`, `read_open_memory_minimal`.
- **Dependencies:** ZIP format reader, zlib availability, seek-capable vs streaming readers.
- **Integration role:** Critical long-tail ZIP interoperability coverage across producer quirks and historical issues (#185, #152, #225, #226).
- **Risks:** Highly stateful parser paths; regressions often appear only with specific buffering/block sizes.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_1.zip.uu`
- **Purpose:** ZIP fixture with manifest and compressed class entry.
- **Integration role:** Tests basic zip parse + compression path in `test_compat_zip_1`.
- **Risks:** Depends on zlib runtime; without zlib, branch skips verification.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_2.zip.uu`
- **Purpose:** ZIP fixture containing junk bytes between entries.
- **Integration role:** Ensures parser skips inter-entry garbage.
- **Risks:** Tight parser refactors may reject non-canonical but common archives.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_3.zip.uu`
- **Purpose:** ZIP fixture for data-descriptor/length-at-end regression.
- **Integration role:** Used to verify extraction correctness and written bytes.
- **Risks:** Subtle CRC/size-at-end handling bugs can pass header checks but fail extraction.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_4.zip.uu`
- **Purpose:** ZIP fixture with leading garbage (SFX-like).
- **Integration role:** Validates seek reader can find central directory despite prefix junk.
- **Risks:** Non-seek readers expected to fail; behavior split must remain explicit.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_5.zip.uu`
- **Purpose:** ZIP fixture with sparse/absent local headers (central-directory-driven metadata).
- **Integration role:** Exercises issue #152, including degraded metadata when no seek.
- **Risks:** Streaming mode may expose unknown sizes; consumers must tolerate unset size fields.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_6.zip.uu`
- **Purpose:** MSDOS-style ZIP with directories.
- **Integration role:** Regression for issue #225; validates directory/file typing and sizes.
- **Risks:** Timestamp assertions intentionally omitted due timezone ambiguity.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_7.xps.uu`
- **Purpose:** XPS (ZIP container) fixture for block-boundary data-descriptor hang regression.
- **Integration role:** Used in loop over buffer granularities (1..999) to catch parser hangs.
- **Risks:** Time-consuming and sensitive to I/O buffering; good at finding liveness bugs.

### `sources/base-system/libarchive/libarchive/test/test_compat_zip_8.zip.uu`
- **Purpose:** ZIP fixture with backslash separators (`arc\test`).
- **Integration role:** Validates path normalization to forward slashes (`arc/test`).
- **Risks:** Platform-specific path semantics could regress normalization logic.

### `sources/base-system/libarchive/libarchive/test/test_compat_zstd.c`
- **Purpose:** Validates zstd filter compatibility with `zstd -d`, including concatenated streams and skippable frames.
- **Key symbols/config:** `compat_zstd(name)` same expected six entry names; filter checks (`ZSTD`, `"zstd"`); tests two fixtures (`_1` multistream+skippable, `_2` pzstd).
- **Dependencies:** `archive_read_support_filter_zstd`; skips when only partially supported.
- **Integration role:** Modern compression compatibility gate for tar+zstd.
- **Risks:** Backend library differences around skippable frames and concatenated streams.

### `sources/base-system/libarchive/libarchive/test/test_compat_zstd_1.tar.zst.uu`
- **Purpose:** UU-encoded zstd fixture with multiple streams and embedded skippable frame.
- **Integration role:** Core edge-case input for zstd compatibility path.
- **Risks:** Hard to inspect; correctness depends on preserving exact frame layout.

### `sources/base-system/libarchive/libarchive/test/test_compat_zstd_2.tar.zst.uu`
- **Purpose:** UU-encoded zstd fixture produced by `pzstd`.
- **Integration role:** Cross-tool compatibility confirmation.
- **Risks:** Producer-specific framing differences could change over time if fixture regenerated.

### `sources/base-system/libarchive/libarchive/test/test_empty_write.c`
- **Purpose:** Regression test for zero-length `archive_write_data` on empty file entries (historical crash).
- **Key symbols/config:** Repeats same scenario with gzip, bzip2, and no compression; uses `archive_write_open_memory`.
- **Dependencies:** optional compressor availability (`canGzip`, `canBzip2`), write filters.
- **Integration role:** Protects write-path invariants for empty payloads across filter stacks.
- **Risks:** Filter wrappers may mishandle zero-byte writes or state transitions on close.

### `sources/base-system/libarchive/libarchive/test/test_entry.c`
- **Purpose:** Comprehensive API contract test for `archive_entry` getters/setters, normalization, cloning, clearing, stat mapping, ACL/xattr handling, encoding conversion, device fields.
- **Key symbols/config:** `DEFINE_TEST(test_entry)`; exercises nearly all `archive_entry_*` APIs, including `*_utf8`, `*_w`, `archive_entry_clone`, `archive_entry_stat`, ACL/xattr iterators.
- **Dependencies:** platform macros (`S_IF*`, FreeBSD/Linux/Windows flags), locale support (`setlocale`), optional `wcscpy` fallback.
- **Integration role:** Foundational correctness suite for metadata object semantics used by all readers/writers.
- **Risks:** Very broad and partly platform-conditional; failures may indicate ABI/semantic drift, charset bugs, or config mismatches.

### `sources/base-system/libarchive/libarchive/test/test_entry_strmode.c`
- **Purpose:** Verifies textual mode rendering (`archive_entry_strmode`) across file types, permission bits, suid/sgid/sticky, hardlink indicator, ACL `+`.
- **Key symbols/config:** multiple `archive_entry_set_mode` permutations and expected 11-char mode strings.
- **Dependencies:** `archive_entry_acl_add_entry` for ACL marker.
- **Integration role:** Guards user-visible permission formatting logic.
- **Risks:** Formatting regressions are easy when mode logic changes; snapshot-style expectations are strict.

### `sources/base-system/libarchive/libarchive/test/test_extattr_freebsd.c`
- **Purpose:** FreeBSD-specific test for extended attribute extraction/restoration and readback.
- **Key symbols/config:** `extattr_set_fd/get_file`, `archive_write_disk_new` with `ARCHIVE_EXTRACT_XATTR`, `archive_read_disk_entry_from_file`.
- **Dependencies:** FreeBSD kernel/filesystem extattr support; skips on unsupported OS/version/fs.
- **Integration role:** Validates disk-writer xattr application and disk-reader xattr import.
- **Risks:** Environment-sensitive (filesystem mount options, permissions, root/non-root behavior).

### `sources/base-system/libarchive/libarchive/test/test_filter_count.c`
- **Purpose:** Checks `archive_filter_count()` reports layered filters correctly for read and write pipelines.
- **Key symbols/config:** expects count `2` (bzip2 + none) in both read and write tests.
- **Dependencies:** bzip2 support gating (`canBzip2`, `archive_read_support_filter_bzip2`, `archive_write_add_filter_bzip2`).
- **Integration role:** Small API-behavior contract test for filter stack introspection.
- **Risks:** Changes in implicit filter representation/order could break assumptions.

### `sources/base-system/libarchive/libarchive/test/test_fuzz.c`
- **Purpose:** Crash-resistance fuzz harness for many formats; mutates ~1% bytes and repeatedly parses archives.
- **Key symbols/config:** `struct files { uncompress, names }`; `test_fuzz(filesets)` loops 1000 mutations per fileset, two parse modes (read data vs headers only), optional pre-decompression via `format_raw`; env gate `SKIP_TEST_FUZZ`.
- **Dependencies:** large corpus of reference files across ar/cab/cpio/iso/lzh/mtree/rar/tar/zip; conditional compression libs.
- **Integration role:** Security/stability stress test to catch parser crashes/hangs on malformed inputs.
- **Risks:** Non-deterministic reproduction (`srand(time(NULL))`), heavy runtime, limited diagnostics beyond crash artifact output.

