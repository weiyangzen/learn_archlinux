# Research: sources/base-system/libarchive/libarchive/test/test_write_format_zip_long_pathname.c

Source group: `group-003676-35a9eeb9d540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/test/test_write_format_zip_long_pathname.c`
**Purpose**
- Regression/safety test for ZIP pathname length limits (16-bit length field).
- Ensures overlong names are rejected with `ARCHIVE_FAILED` instead of truncation/OOB writes.

**Important symbols/config**
- `DEFINE_TEST(test_write_format_zip_long_pathname)`
- Boundary cases:
  - 65535-byte pathname: must succeed.
  - 65536-byte pathname: must fail.
  - 131072-byte pathname: must fail (bug-report-sized stress case).
- Uses `archive_write_set_format_zip`, `archive_write_open_memory`, `archive_write_header`.

**Dependencies**
- libarchive write API + `archive_entry`.
- test harness assertions/macros from `test.h`.

**Integration role**
- Guards ZIP writer central-directory/header handling at exact protocol boundary.
- Encodes a security contract for writer behavior under oversized metadata inputs.

**Risks**
- Large in-memory allocations and fixed `bufsize` assumptions; future ZIP metadata changes could require larger buffer and cause false failures.
- Only validates return codes, not emitted partial output state.

**Study notes**
- Good example of “accept max, reject max+1” boundary testing.
- Directly ties protocol field width (16-bit) to API-level error expectation.

---

## `sources/base-system/libarchive/libarchive/test/test_write_format_zip_stream.c`
**Purpose**
- Byte-level verification of ZIP produced in streaming mode with Zip64 disabled (`zip:!zip64`).
- Validates local header, data descriptor, central directory, EOCD, and extra fields.

**Important symbols/config**
- `DEFINE_TEST(test_write_format_zip_stream)`
- Conditional compression behavior by `HAVE_ZLIB_H` (`zip_version` 20/10, compression 8/0).
- Checks signatures: `PK\003\004`, `PK\007\010`, `PK\001\002`, `PK\005\006`.
- Verifies `ux` (0x7875) and `UT` (0x5455) extras and CRC via `bitcrc32`.
- Assumes no ZIP comment (`EOCD` at `buffend - 22`).

**Dependencies**
- libarchive ZIP writer; zlib optional.
- test helpers: endian readers (`i2le`, `i4le`), `dumpfile`, assertions.

**Integration role**
- Serves as low-level format contract test for stream-writing semantics and metadata layout.

**Risks**
- Brittle against intentional format evolution (extra fields, comments, flag behavior).
- Hardcoded offsets/signature scanning can produce fragile failures.

**Study notes**
- Useful map of ZIP structure ordering in streaming mode:
  local header → data → descriptor → central header → EOCD.

---

## `sources/base-system/libarchive/libarchive/test/test_write_format_zip_windows_path.c`
**Purpose**
- Tests path separator handling for ZIP writing with mixed `\` and `/`, especially Windows behavior.

**Important symbols/config**
- Helper `test_with_hdrcharset(const char *charset)`.
- Input `raw_path = "dir_stored\\dir1/file"` and alternative `replaced = "dir_stored/dir1/file"`.
- Platform-dependent expectation:
  - Windows: expect `/`-normalized path in archive.
  - Non-Windows: expect raw mixed path preserved.
- Optional `zip` format option: `hdrcharset`.

**Dependencies**
- libarchive ZIP writer, format options.
- Compile-time platform macros and `HAVE_ICONV`.

**Integration role**
- Locks down path canonicalization behavior across OS/charset configurations.
- Avoids reader-side normalization by scanning raw archive bytes directly.

**Risks**
- Raw byte scanning may match unintended payload data in more complex archives.
- Charset/platform matrix can make failures environment-specific.

**Study notes**
- Important nuance: archive readers may normalize separators, so this test intentionally inspects raw bytes.

---

## `sources/base-system/libarchive/libarchive/test/test_write_format_zip_zip64.c`
**Purpose**
- Verifies ZIP size limits when Zip64 extensions are disabled.

**Important symbols/config**
- `verify_zip_filesize(uint64_t size, int expected)`.
- Sets format option `"zip64"` to `NULL` (disable Zip64).
- Expected results:
  - `0xffffffff` bytes: `ARCHIVE_OK`.
  - `0x100000000` bytes: `ARCHIVE_FAILED`.

**Dependencies**
- libarchive ZIP writer header validation.
- No large data writes; header-only behavior test.

**Integration role**
- Enforces 32-bit size ceiling without Zip64 and protects against silent overflow acceptance.

**Risks**
- Small memory buffer (`char buff[256]`) is sufficient here because no payload is written; assumptions break if test logic later changes.

**Study notes**
- Clean API-contract test: declared entry size should be rejected at header phase when unsupported.

---

## `sources/base-system/libarchive/libarchive/test/test_write_open_memory.c`
**Purpose**
- Stress-tests `archive_write_open_memory`/writer buffering for overflow safety and correct failure thresholds.

**Important symbols/config**
- `DEFINE_TEST(test_write_open_memory)`
- Static buffer `buff[16384]`; loop over buffer sizes `100..1599`.
- Uses `ustar`, block size `94`, `bytes_in_last_block=1`.
- Sentinel check `buff[i] = 0xAE` to detect overwrite past provided size.
- Threshold assertions:
  - Too small for header → `archive_write_header` fatal.
  - Too small for final markers (`<1536`) → `archive_write_close` fatal.

**Dependencies**
- libarchive tar writer behavior + in-memory backend.
- test helpers and `archive_filter_bytes`.

**Integration role**
- Regression guard for memory writer bounds checks and `used` accounting.

**Risks**
- Threshold math is tightly coupled to current tar/block behavior; implementation changes may require test updates.

**Study notes**
- Strong pattern for bounds testing: vary size, assert error mode, verify sentinel and byte counters.

---

## `sources/base-system/libarchive/libarchive/test/test_write_read_format_zip.c`
**Purpose**
- End-to-end ZIP roundtrip tests (write then read) across compression modes, streaming/seeking readers, Zip64, and “experimental/improved streaming” option.

**Important symbols/config**
- Core helpers:
  - `write_contents(struct archive *a)` writes regular files, unknown-size files, symlinks, directories; tests default/deflate/store compression.
  - `verify_contents(struct archive *a, int seeking, int improved_streaming)` checks metadata/data with mode-dependent expectations.
- Test entry points:
  - `test_write_read_format_zip`
  - `test_write_read_format_zip_improved_streaming` (`zip:experimental`)
  - `test_write_read_format_zip64` (`zip:zip64`, optional experimental by `ZIP_IMPROVED_STREAMING`)
  - `test_write_read_format_zip64_improved_streaming`
- Reader modes:
  - `archive_read_open_memory` (normal)
  - `read_open_memory(..., 7)` (streaming)
  - `read_open_memory_seek(..., 7)` (seeking simulation)

**Dependencies**
- libarchive read/write ZIP stack, optional zlib (`HAVE_ZLIB_H`), test memory-reader utilities.

**Integration role**
- Major compatibility matrix test between writer features and reader capabilities.
- Captures known streaming limitations (e.g., incomplete mode/type without central directory).

**Risks**
- Large, broad-scope test can be hard to debug on failure.
- Some assertions intentionally differ by mode; behavior shifts in streaming metadata could require coordinated updates.

**Study notes**
- Good reference for expected ZIP semantics across reader capabilities.
- Demonstrates why central directory access matters for full metadata fidelity.

---

## `sources/base-system/libarchive/libarchive/test/test_xattr_platform.c`
**Purpose**
- Platform/filesystem integration test for extended attributes (xattr) read/write through libarchive disk APIs.

**Important symbols/config**
- Guarded by `ARCHIVE_XATTR_SUPPORT`.
- Reads xattr from real file (`readtest`) using `archive_read_disk_entry_from_file` and `archive_entry_xattr_next`.
- Writes xattr to `writetest` via `archive_write_disk_new` with `ARCHIVE_EXTRACT_XATTR` (plus time/perm).
- Uses helper functions `setXattr`, `getXattr`.

**Dependencies**
- OS/filesystem xattr support.
- libarchive disk read/write APIs.
- test harness FS/xattr helpers.

**Integration role**
- Confirms archive entry xattr metadata roundtrips to/from actual filesystem objects.

**Risks**
- Highly environment-dependent (filesystem mount options, privileges, xattr namespace support).
- May skip rather than fail on unsupported configurations, reducing coverage in some CI targets.

**Study notes**
- Distinguishes platform capability vs filesystem capability (initial compile-time guard + runtime skip).

---

## `sources/base-system/libarchive/libarchive/test/test_zip_filename_encoding.c`
**Purpose**
- Verifies ZIP filename charset handling, conversion, and UTF-8 flag (general-purpose bit 11) across locales and Windows UTF-16 paths.

**Important symbols/config**
- Test cases by locale/encoding:
  - UTF-8, KOI8-R, CP1251 (`ru_RU.CP1251`), `Russian_Russia`, EUC-JP, CP932/SJIS.
  - Windows-only UTF-16 path/symlink tests (`archive_entry_copy_pathname_w`, `archive_entry_copy_symlink_w`).
- Option under test: `archive_write_set_options(a, "hdrcharset=...")`.
- Key assertion byte: `buff[7]` (checks UTF-8 flag bit 11).
- Raw filename bytes validated at expected offsets (mostly `buff + 30`).

**Dependencies**
- Locale availability (`setlocale`), iconv/charset conversion support, Windows wide-char path APIs.
- libarchive ZIP writer.

**Integration role**
- Encodes cross-platform filename interoperability expectations, including conversion and failure modes.
- Protects correctness of both metadata flagging and byte-level name serialization.

**Risks**
- Locale-dependent and platform-dependent; many tests may skip on minimal environments.
- Offset-based checks assume stable header layout for these simple single-entry archives.

**Study notes**
- Strong example of testing both success conversions and explicit conversion failures (`CP437` case on Windows UTF-16).
- Highlights that ASCII names should not set UTF-8 flag even when `hdrcharset=UTF-8` is configured.

