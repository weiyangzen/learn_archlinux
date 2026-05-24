# Research: sources/base-system/libarchive/libarchive/test/test_read_pax_xattr_rht_security_selinux.tar.uu

Source group: `group-003670-da18e8990e57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_large_splitted_rar_ab.uu`
- **Purpose**: UU-encoded fixture segment (`ab`) of a very large multi-part RAR archive.
- **Important symbols/config**: `begin 644 test_read_large_splitted_rar_ab`; no code symbols, raw test data.
- **Dependencies**: Decoded by test harness extraction helpers; consumed with other parts (`aa`..`ae`) via `archive_read_open_filenames`.
- **Integration role**: Used by `test_large_splitted_file()` in `test_archive_read_multiple_data_objects.c` to validate seamless multi-volume read behavior for a huge entry.
- **Risks**: Any byte drift/corruption breaks deterministic archive parsing; hard to inspect manually due to encoded binary bulk.
- **Study notes**: Treat as golden binary artifact; correctness is primarily validated through the consuming test’s size/content assertions.

### `sources/base-system/libarchive/libarchive/test/test_read_large_splitted_rar_ac.uu`
- **Purpose**: UU-encoded fixture segment (`ac`) for the same large split RAR corpus.
- **Important symbols/config**: File header `begin 644 test_read_large_splitted_rar_ac`.
- **Dependencies**: Must align byte-accurately with sibling parts.
- **Integration role**: Middle volume data required for long streaming decode path in `test_large_splitted_file()`.
- **Risks**: Segment ordering or content mismatch can surface as decompression failure or incorrect terminal payload.
- **Study notes**: Coverage target is cross-volume continuity, not readable source semantics.

### `sources/base-system/libarchive/libarchive/test/test_read_large_splitted_rar_ad.uu`
- **Purpose**: UU-encoded fixture segment (`ad`) of the large split RAR set.
- **Important symbols/config**: `begin 644 test_read_large_splitted_rar_ad`.
- **Dependencies**: Coupled with `aa/ab/ac/ae`; requires multi-object open support.
- **Integration role**: Exercises later-stage volume switch behavior near end of very large file stream.
- **Risks**: Late-volume corruption can evade simple header tests and only fail near EOF/data tail checks.
- **Study notes**: Valuable for regression detection around incremental volume transitions.

### `sources/base-system/libarchive/libarchive/test/test_read_large_splitted_rar_ae.uu`
- **Purpose**: Final UU-encoded fixture segment (`ae`) of the large split RAR.
- **Important symbols/config**: `begin 644 test_read_large_splitted_rar_ae`.
- **Dependencies**: Consumed last in ordered volume list.
- **Integration role**: Enables final payload verification in `test_large_splitted_file()` (tail bytes are asserted against expected HTML fragment).
- **Risks**: End-of-stream integrity and final CRC/decoder flush paths depend on this chunk.
- **Study notes**: Critical for confirming correct EOF/file-count behavior after massive streamed extraction.

---

### `sources/base-system/libarchive/libarchive/test/test_read_pax_empty_val_no_nl.c`
- **Purpose**: Regression test for malformed PAX attribute handling: empty value plus missing trailing newline.
- **Important symbols/config**:
  - `DEFINE_TEST(test_read_pax_empty_val_no_nl)`
  - Expects `ARCHIVE_WARN` on first `archive_read_next_header`.
  - Confirms entry metadata (`pathname`, `mtime`, uid/gid, mode) still parsed.
  - Confirms format: `ARCHIVE_FORMAT_TAR_PAX_INTERCHANGE`.
- **Dependencies**: `test.h`, libarchive read APIs, fixture `test_read_pax_empty_val_no_nl.tar`.
- **Integration role**: Verifies parser resilience: bad PAX record should warn and continue with tar entry parsing.
- **Risks**: Warning-vs-fatal policy regressions; metadata fallback logic may change if pax parser tightens.
- **Study notes**: Good example of “recoverable malformed extended header” behavior contract.

### `sources/base-system/libarchive/libarchive/test/test_read_pax_empty_val_no_nl.tar.uu`
- **Purpose**: UU-encoded tar fixture intentionally containing invalid PAX attribute syntax.
- **Important symbols/config**: `begin 600 test_read_pax_empty_val_no_nl.tar`.
- **Dependencies**: Decoded by test harness; consumed only by `test_read_pax_empty_val_no_nl`.
- **Integration role**: Supplies malformed on-disk structure needed to hit warning path.
- **Risks**: If fixture is regenerated accidentally as valid PAX, test loses edge-case coverage.
- **Study notes**: This is behavior-spec data, not arbitrary sample content.

---

### `sources/base-system/libarchive/libarchive/test/test_read_pax_truncated.c`
- **Purpose**: Stress test for truncated/damaged PAX tar handling across open/header/body/EOF phases.
- **Important symbols/config**:
  - In-memory archive generation using `archive_write_set_format_pax`.
  - Truncation loop increments: `for (i = 1; i < used + 100; i += 100)`.
  - Key thresholds: `<512` detection fail, `<1536` header fail, `<1536+filedata_size` body fail.
  - PAX corruption mutations at offsets around `buff2[512...]`.
- **Dependencies**: `test.h`, read/write libarchive APIs, pseudorandom data helper.
- **Integration role**: Broad negative-path coverage: truncation, skip/read divergence, malformed pax size field, broken ustar checksum.
- **Risks**: Magic offsets (`512`, `1536`) encode tar-layout assumptions; format internals changes may require test updates.
- **Study notes**: Particularly valuable for validating fatal/warn boundaries and robustness against malformed attribute lengths.

---

### `sources/base-system/libarchive/libarchive/test/test_read_pax_xattr_rht_security_selinux.c`
- **Purpose**: Validates import of SELinux xattr from RHT-style PAX keyword into archive entry xattrs.
- **Important symbols/config**:
  - `DEFINE_TEST(test_read_pax_xattr_rht_security_selinux)`
  - Expects `archive_entry_xattr_count(ae) == 1`
  - Expects key `security.selinux`, value `"system_u:object_r:admin_home_t:s0"`.
- **Dependencies**: `test.h`, fixture `test_read_pax_xattr_rht_security_selinux.tar`, xattr iteration APIs.
- **Integration role**: Confirms compatibility path for non-SCHILY/libarchive namespace used by some GNU tar/Red Hat workflows.
- **Risks**: Namespace mapping regressions (RHT key not translated) would silently drop security labels.
- **Study notes**: Focus is key translation + value preservation, not file payload content.

### `sources/base-system/libarchive/libarchive/test/test_read_pax_xattr_rht_security_selinux.tar.uu`
- **Purpose**: UU-encoded tar fixture with PAX extended headers carrying RHT SELinux xattr metadata.
- **Important symbols/config**: `begin 664 ...`; embedded PAX text includes RHT security key/value.
- **Dependencies**: Consumed by `test_read_pax_xattr_rht_security_selinux`.
- **Integration role**: Reproduces real-world xattr header encoding for parser mapping test.
- **Risks**: Any fixture drift can invalidate expected `xattr_count`/value bytes.
- **Study notes**: Keep fixture immutable unless parser semantics are intentionally changed.

---

### `sources/base-system/libarchive/libarchive/test/test_read_pax_xattr_schily.c`
- **Purpose**: Tests SCHILY PAX xattr parsing for multiple attributes including binary-valued `security.ima`.
- **Important symbols/config**:
  - Expects two xattrs via `archive_entry_xattr_count/reset == 2`.
  - First xattr: `security.selinux`, value string with terminating `\0` (`xsize == strlen + 1`).
  - Second xattr: `security.ima`, `xsize == 265`, validates first 12 bytes via `assertEqualMem`.
- **Dependencies**: `test.h`, fixture `test_read_pax_xattr_schily.tar`.
- **Integration role**: Confirms SCHILY namespace support and binary-value handling (not just text).
- **Risks**: Off-by-one/string termination regressions; binary xattr truncation/encoding issues.
- **Study notes**: This test distinguishes exact-size behavior from C-string equality behavior.

### `sources/base-system/libarchive/libarchive/test/test_read_pax_xattr_schily.tar.uu`
- **Purpose**: UU-encoded tar fixture with SCHILY xattr PAX records (`security.ima`, `security.selinux`).
- **Important symbols/config**: `begin 644 ...`; encoded payload includes long binary IMA xattr.
- **Dependencies**: Decoder + xattr test reader.
- **Integration role**: Supplies mixed text/binary xattr corpus for SCHILY-path parsing.
- **Risks**: Binary record corruption may still parse but fail byte-prefix assertions.
- **Study notes**: Fixture is central for interoperability with star/SCHILY-style metadata.

---

### `sources/base-system/libarchive/libarchive/test/test_read_position.c`
- **Purpose**: Verifies `archive_read_header_position()` accounting across headers, read/skip patterns, and close.
- **Important symbols/config**:
  - `data_sizes[] = {0, 5, 511, 512, 513}` to exercise block-boundary rounding.
  - `read_position += 512 + ((size+511)&~511)` model.
  - `verify_read_positions()` checks header position before/after `archive_read_data_skip`.
  - Runs both `read_open_memory` and `read_open_memory_minimal`.
- **Dependencies**: tar writer/reader APIs, `test.h` helpers.
- **Integration role**: Protects API contract for callers relying on stable header-position reporting.
- **Risks**: Subtle regressions in skip semantics or block-padding math.
- **Study notes**: Strong coverage of edge sizes around 512-byte tar block boundaries.

---

### `sources/base-system/libarchive/libarchive/test/test_read_set_format.c`
- **Purpose**: Tests explicit format/filter selection APIs and behavior with correct/incorrect format/filter combinations.
- **Important symbols/config**:
  - `test_read_set_format`: force `ARCHIVE_FORMAT_RAR`, `ARCHIVE_FILTER_NONE`; validates 5-entry RAR fixture.
  - `test_read_set_wrong_format`: force RAR on ZIP; expects header read failure.
  - `test_read_append_filter*` family: probes filter availability and fallback to external tools (`gzip`, `bzip2`, `lz4`, `lzma`, `zstd`, etc.).
  - Embedded gzip-compressed tar byte array used for filter tests.
- **Dependencies**: `test.h`, runtime tool availability helpers (`canGzip`, `canXz`, etc.), optional linked libs (zlib/bzlib/lzma/lz4/zstd/lzo).
- **Integration role**: Exercises explicit reader configuration paths instead of auto-detection; validates warning/error behavior across platform capability matrices.
- **Risks**: Environment-sensitive outcomes (`ARCHIVE_WARN` when external helper used) can cause flaky expectations if helper availability changes.
- **Study notes**: Key file for portability behavior and external decompressor fallback correctness.

---

### `sources/base-system/libarchive/libarchive/test/test_read_splitted_rar_aa.uu`
- **Purpose**: First segment of small split RAR fixture set.
- **Important symbols/config**: `begin 644 test_read_splitted_rar_aa`.
- **Dependencies**: Combined with `ab/ac/ad`.
- **Integration role**: Used by `test_splitted_file()` and callback-based `test_customized_multiple_data_objects()` to validate multi-object reading/switch callbacks.
- **Risks**: First segment corruption prevents archive identification and all downstream assertions.
- **Study notes**: Small corpus counterpart to large split RAR set; useful for debugging.

### `sources/base-system/libarchive/libarchive/test/test_read_splitted_rar_ab.uu`
- **Purpose**: Second segment of small split RAR fixture.
- **Important symbols/config**: `begin 644 test_read_splitted_rar_ab`.
- **Dependencies**: Ordered part of `aa`..`ad`.
- **Integration role**: Validates mid-stream segment transition during normal and callback-driven reads.
- **Risks**: Order dependency is strict; wrong list ordering can mimic parser defect.
- **Study notes**: Provides minimal repro volume switching in manageable fixture size.

### `sources/base-system/libarchive/libarchive/test/test_read_splitted_rar_ac.uu`
- **Purpose**: Third segment of small split RAR fixture.
- **Important symbols/config**: `begin 644 test_read_splitted_rar_ac`.
- **Dependencies**: Part of same split chain.
- **Integration role**: Supports traversal to later directory/symlink entries asserted by consumer test.
- **Risks**: Segment byte errors can appear as metadata mismatch, not just hard read failure.
- **Study notes**: Good for checking deterministic metadata decode across segment boundaries.

### `sources/base-system/libarchive/libarchive/test/test_read_splitted_rar_ad.uu`
- **Purpose**: Final segment of small split RAR fixture.
- **Important symbols/config**: `begin 644 test_read_splitted_rar_ad`.
- **Dependencies**: Terminates volume set.
- **Integration role**: Required for EOF/file-count checks (5 entries expected).
- **Risks**: End-marker or final-entry corruption impacts EOF semantics and count assertions.
- **Study notes**: Completes callback switch-path coverage in `test_customized_multiple_data_objects`.

---

### `sources/base-system/libarchive/libarchive/test/test_read_too_many_filters.c`
- **Purpose**: Verifies rejection path when opening input that implies excessive filter nesting.
- **Important symbols/config**:
  - Fixture: `test_read_too_many_filters.gz`
  - Enables gzip filter support, then expects `ARCHIVE_FATAL` from `archive_read_open_filename(..., 200)`.
  - Notes close() return may vary (`OK` vs `WARN`) depending on internal zlib vs external gzip process behavior.
- **Dependencies**: `test.h`, gzip support/runtime.
- **Integration role**: Security/robustness guardrail for filter-chain depth limits.
- **Risks**: Platform-dependent decompressor backend may alter close-time status; test intentionally avoids strict close-code assert.
- **Study notes**: Useful when auditing decompression bomb defenses and recursive filter handling.

