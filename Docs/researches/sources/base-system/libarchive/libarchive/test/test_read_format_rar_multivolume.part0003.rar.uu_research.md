# Research: sources/base-system/libarchive/libarchive/test/test_read_format_rar_multivolume.part0003.rar.uu

Source group: `group-003664-7898fe231c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_multivolume.part0002.rar.uu`

- **Purpose**: UU-encoded RAR4 split-volume fixture segment (`part0002`) for multi-volume read tests.
- **Important symbols/configuration**:
  - UU header: `begin 644 test_read_format_rar_multivolume.part0002.rar`
  - Decodes to RAR signature `52 61 72 21 1a 07 00` (RAR v4 marker), size ~60000 bytes.
- **Dependencies**:
  - Consumed only via `extract_reference_files()` in multivolume tests in `test_read_format_rar.c`.
  - Requires companion parts `part0001`, `part0003`, `part0004`.
- **Integration role**:
  - Used by `test_read_format_rar_multivolume`, `_w`, `_skip` (`test_read_format_rar.c:1013+`, `1036+`, `1072+`), and fuzz corpus (`test_fuzz.c:360-365`).
  - Contributes to validating cross-volume streaming of a very large first file (`241647978` bytes) plus later entries (`test_read_format_rar.c:893+`).
- **Risks**:
  - Renaming/re-encoding breaks deterministic corpus behavior and filename-based `extract_reference_files()` lookup.
  - Corruption in any mid-part may surface as false parser regressions elsewhere.
- **Study notes**:
  - This file is data-only; behavior expectations are defined in `test_read_format_rar_multivolume_test_body_helper()` (`test_read_format_rar.c:891+`).

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_multivolume.part0003.rar.uu`

- **Purpose**: Third UU-encoded RAR4 split-volume segment for the same multivolume scenario.
- **Important symbols/configuration**:
  - UU header names `test_read_format_rar_multivolume.part0003.rar`.
  - Decoded signature is RAR4; size ~60000 bytes.
- **Dependencies**:
  - Same dependency chain as `part0002` (must be opened as a set in correct order).
- **Integration role**:
  - Participates in the same multivolume/open-filenames tests and fuzz fileset (`test_read_format_rar.c:1017-1020`, `1041-1044`, `1076-1079`; `test_fuzz.c:361-364`).
- **Risks**:
  - Order-sensitive: wrong ordering of split parts can produce misleading failures.
- **Study notes**:
  - Treat as immutable corpus artifact; semantics are externally asserted by entry-path/content checks in helper code (`test_read_format_rar.c:909-1008`).

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_multivolume.part0004.rar.uu`

- **Purpose**: Final split segment completing the 4-part multivolume RAR test archive.
- **Important symbols/configuration**:
  - UU header names `...part0004.rar`.
  - Decodes to RAR4, size ~9201 bytes (smaller terminal volume).
- **Dependencies**:
  - Required terminal chunk for archive completion and EOF/file-count assertions.
- **Integration role**:
  - Needed to reach successful `archive_file_count == 7` and EOF in helper-driven tests (`test_read_format_rar.c:1006-1009`).
- **Risks**:
  - Missing/faulty last part can manifest as truncated multi-volume parsing, impacting multiple tests and fuzz behavior.
- **Study notes**:
  - Terminal split size asymmetry is expected and useful for boundary handling.

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_newsub_huge.rar.uu`

- **Purpose**: Minimal malformed RAR fixture for oversized NEWSUB/extended-header truncation handling (32-bit relevant path).
- **Important symbols/configuration**:
  - UU header line is unusual: `begin 644 test_read_format_rar_newsub_huge.rar.uu` (embedded output name includes `.uu`).
  - Decodes to tiny RAR4 payload (~47 bytes).
  - Companion in-memory variant exists: `test_read_format_rar_newsub_huge64` with explicit bytes and expected error text (`test_read_format_rar.c:3909-3932`).
- **Dependencies**:
  - Used by `DEFINE_TEST(test_read_format_rar_newsub_huge)` (`test_read_format_rar.c:3885-3907`), skipped on 64-bit.
- **Integration role**:
  - Verifies parser rejects malformed overlarge extended header early (`ARCHIVE_FATAL` on first header read).
- **Risks**:
  - Tiny crafted corpus is easy to accidentally “normalize” and lose bug coverage.
  - Header output-name oddity can confuse tooling that assumes `.uu -> decoded-non-.uu` naming.
- **Study notes**:
  - Read this together with `test_read_format_rar_newsub_huge64` to understand intended failure mode and error-string contract.

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_noeof.rar.uu`

- **Purpose**: RAR fixture lacking explicit EOF header, used to confirm graceful end-of-archive handling.
- **Important symbols/configuration**:
  - UU header: `begin 644 test_read_format_rar_noeof.rar`
  - Decodes to small RAR4 payload (~90 bytes), contains `test.txt` and `test text document`.
- **Dependencies**:
  - Used by `test_read_format_rar_noeof` (`test_read_format_rar.c:165-198`).
  - Included in fuzz RAR filesets (`test_fuzz.c:340-343`).
- **Integration role**:
  - Confirms normal read path: one file, exact data payload, then EOF via `archive_read_next_header == 1`.
- **Risks**:
  - If this fixture is replaced by one with a proper EOF block, it silently invalidates the edge-case objective.
- **Study notes**:
  - Good baseline for end-of-stream semantics independent of explicit end markers.

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_overflow.c`

- **Purpose**: Regression test for RAR data-block overflow/decoder failure path (Issue #2565).
- **Important symbols/configuration**:
  - `DEFINE_TEST(test_read_format_rar_overflow)` (`line 27`).
  - Fixture constant: `test_read_format_rar_overflow.rar` (`line 31`).
  - Critical assertion: `archive_read_data_block(...)` must return `ARCHIVE_FAILED` after header is read (`line 44`).
  - Entry size expected `48` (`line 42`).
- **Dependencies**:
  - Requires matching crafted fixture `test_read_format_rar_overflow.rar.uu`.
  - Uses full-format/full-filter support to emulate normal reader pipeline.
- **Integration role**:
  - Ensures malformed stream causes controlled failure, not crash/overflow/UAF.
- **Risks**:
  - If parser behavior changes to `ARCHIVE_FATAL` or `ARCHIVE_WARN`, this test will fail even if safety is maintained; semantics are strict.
- **Study notes**:
  - One of the most explicit security-regression checks in this group; keep assertion granularity aligned with intended API contract.

---

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar_overflow.rar.uu`

- **Purpose**: Crafted malformed RAR corpus input for overflow regression test.
- **Important symbols/configuration**:
  - UU header: `begin 644 test_read_format_rar_overflow.rar`
  - Decodes to RAR4 payload (~328 bytes).
- **Dependencies**:
  - Consumed by `test_read_format_rar_overflow.c` (`line 31`, `36-45`).
- **Integration role**:
  - Drives parser to a state where header is readable but data-block decode fails predictably (`ARCHIVE_FAILED`).
- **Risks**:
  - Any byte drift can alter failure point (open/header/data path), causing false regressions or reduced security coverage.
- **Study notes**:
  - Pair-analysis with test code is mandatory; fixture alone does not encode expected behavior.



