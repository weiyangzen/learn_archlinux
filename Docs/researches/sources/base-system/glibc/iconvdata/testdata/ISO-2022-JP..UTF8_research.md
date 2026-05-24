# Research: sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP..UTF8

Source group: `group-002328-b6189c88ff87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP-3`
- **Purpose:** Source-side test corpus for `ISO-2022-JP-3` stateful decoding.
- **Important symbols/config:** Heavy use of escape designations (`ESC ( B`, `ESC ( I`, `ESC $ B`, `ESC $ ( O/P/Q`-style sequences) and mixed graphic sets.
- **Dependencies:** `iconv` state machine for ISO-2022-JP-3 and matching expected-output fixture (`..UTF8`).
- **Integration role:** Feeds decoder tests that validate shift/designation handling and table lookups across many planes.
- **Risks:** Stateful desync bugs, incorrect reset behavior, and edge-case handling of rare designated sets.
- **Study notes:** Track transitions by escape sequence first, then verify mapped Unicode blocks.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP-3..UTF8`
- **Purpose:** Expected Unicode output for the previous ISO-2022-JP-3 input.
- **Important symbols/config:** Includes ASCII, halfwidth katakana, kana/kanji, symbols, Greek/Cyrillic, compatibility marks, combining forms, and many CJK ideographs.
- **Dependencies:** Must align byte-for-byte with `ISO-2022-JP-3` input progression.
- **Integration role:** Oracle file for decode correctness comparisons.
- **Risks:** Normalization/combining-mark mismatches and hard-to-spot off-by-one mapping errors.
- **Study notes:** Useful as a coverage map of what glibc expects ISO-2022-JP-3 to support.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP..UTF8`
- **Purpose:** Expected UTF-8 output for classic `ISO-2022-JP` test streams.
- **Important symbols/config:** JIS-era symbols, kana, kanji, plus embedded Japanese sample strings.
- **Dependencies:** Paired with an `ISO-2022-JP` source fixture (not shown here) and JP converter tables.
- **Integration role:** Regression baseline for older JP profile behavior vs JP-3.
- **Risks:** Confusing JP vs JP-3 feature boundaries; accidental acceptance/rejection of unsupported sets.
- **Study notes:** Compare this file with JP-3 output to isolate profile-specific mappings.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-KR`
- **Purpose:** Source corpus for ISO-2022-KR decoding.
- **Important symbols/config:** Starts with designation `ESC $ ) C`; uses `SO`/`SI` (`0x0E/0x0F`) to enter/leave multibyte Korean set.
- **Dependencies:** ISO-2022-KR stateful converter and expected UTF-8 fixture.
- **Integration role:** Validates Korean shift-state handling and KS X 1001 mapping behavior.
- **Risks:** Shift leakage across lines/segments, incorrect SO/SI handling, and malformed-stream recovery.
- **Study notes:** Verify parser state at each SO/SI boundary before checking character tables.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-KR..UTF8`
- **Purpose:** Expected UTF-8 output for the ISO-2022-KR input.
- **Important symbols/config:** Broad symbol set, full Hangul syllables, Hanja blocks, and sample Korean phrases.
- **Dependencies:** Exact sequencing with `ISO-2022-KR` source and glibc conversion tables.
- **Integration role:** Decode oracle for stateful KR tests.
- **Risks:** Large mapping surface increases chance of isolated table regressions.
- **Study notes:** Good dataset for checking both modern Hangul and legacy Hanja paths.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-1`
- **Purpose:** Raw single-byte test data for Latin-1.
- **Important symbols/config:** 0x00–0xFF coverage; high bytes appear as non-printables/replacement glyphs in this rendering.
- **Dependencies:** ISO-8859-1 decoder and `..UTF8` expected file.
- **Integration role:** Baseline single-byte mapping/regression test.
- **Risks:** Viewer-dependent rendering can hide whether bytes are controls vs invalid glyph display.
- **Study notes:** Treat file as raw bytes, not visual text.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-1..UTF8`
- **Purpose:** Expected Unicode mapping for Latin-1 bytes.
- **Important symbols/config:** Standard Latin-1 printable range `U+00A0..U+00FF` shown explicitly.
- **Dependencies:** Paired with `ISO-8859-1` source.
- **Integration role:** Direct decode comparison target.
- **Risks:** None major beyond byte-order/read-mode mistakes.
- **Study notes:** Useful sanity baseline for testing harness integrity.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-10`
- **Purpose:** Raw ISO-8859-10 (Nordic) source bytes.
- **Important symbols/config:** Full 8-bit range; visually ambiguous high bytes in plain-text view.
- **Dependencies:** Converter tables and `..UCS-2BE` expected output.
- **Integration role:** Exercises Nordic-specific upper-half mappings.
- **Risks:** Misreading displayed replacement symbols as decode failures.
- **Study notes:** Validate via hex-level comparison.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-10..UCS-2BE`
- **Purpose:** Expected output for ISO-8859-10 in UCS-2 big-endian form.
- **Important symbols/config:** 16-bit BE code units; includes mapped Nordic letters and control/undefined handling.
- **Dependencies:** Test harness must compare binary UCS-2BE, not text-decoded host output.
- **Integration role:** Confirms non-UTF target encoding output path.
- **Risks:** Endianness and text-mode corruption (NUL bytes) during test handling.
- **Study notes:** Check toolchain preserves binary fixtures unchanged.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-14`
- **Purpose:** Raw ISO-8859-14 (Celtic) source bytes.
- **Important symbols/config:** Includes DEL (`0x7F`) and full upper-half byte range.
- **Dependencies:** Converter mapping + UTF-8 expected fixture.
- **Integration role:** Verifies Celtic extensions (e.g., dotted letters, W/Y diacritics).
- **Risks:** Font/rendering may hide distinct dotted/diacritic characters.
- **Study notes:** Pair-check against UTF-8 output for exact diacritic code points.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-14..UTF8`
- **Purpose:** Expected UTF-8 output for ISO-8859-14 input.
- **Important symbols/config:** Contains Celtic-specific letters (`Ḃ`, `Ẁ`, `Ŵ`, `Ŷ`, etc.) and standard Latin.
- **Dependencies:** Strict byte alignment with source file.
- **Integration role:** Decode oracle for ISO-8859-14 regression tests.
- **Risks:** Confusion with visually similar characters from other Latin encodings.
- **Study notes:** Good reference for distinguishing 8859-14 from 8859-1/15.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-15`
- **Purpose:** Raw ISO-8859-15 (Latin-9) source bytes.
- **Important symbols/config:** Includes bytes whose meanings differ from ISO-8859-1.
- **Dependencies:** Mapping tables + `..UTF8` expected output.
- **Integration role:** Ensures Latin-9-specific substitutions are respected.
- **Risks:** Accidental fallback to Latin-1 tables.
- **Study notes:** Focus on changed slots (`€`, `Š/š`, `Ž/ž`, `Œ/œ`, `Ÿ`).

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-15..UTF8`
- **Purpose:** Expected UTF-8 output for Latin-9.
- **Important symbols/config:** Explicitly shows the Latin-9 replacements vs Latin-1.
- **Dependencies:** Must be tested against ISO-8859-15 source bytes.
- **Integration role:** Oracle for Latin-9 decode correctness.
- **Risks:** Subtle regressions if tests only cover ASCII or common Western letters.
- **Study notes:** Compare directly with ISO-8859-1 UTF-8 fixture to catch table mixups.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-2`
- **Purpose:** Raw ISO-8859-2 (Central European) source bytes.
- **Important symbols/config:** Full 8-bit span; upper-half bytes represent CE diacritics.
- **Dependencies:** Paired with `..UCS4` and `..UTF8` expected fixtures.
- **Integration role:** Source for multi-target output validation from one legacy charset.
- **Risks:** Rendering ambiguity in raw view.
- **Study notes:** Use both expected files to test UTF-8 and UCS4 output paths.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-2..UCS4`
- **Purpose:** Expected UCS-4 output for ISO-8859-2 input.
- **Important symbols/config:** 32-bit code units with embedded NULs and CE mappings.
- **Dependencies:** Binary-safe comparison logic in test harness.
- **Integration role:** Validates wide-character conversion path, not just UTF-8 path.
- **Risks:** Endianness/width handling mistakes and accidental text-mode processing.
- **Study notes:** Confirm host tools do not reinterpret NUL-padded content.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-2..UTF8`
- **Purpose:** Expected UTF-8 output for ISO-8859-2.
- **Important symbols/config:** CE letters (`Ą`, `Ł`, `Š`, `Ž`, etc.) mapped from upper-half bytes.
- **Dependencies:** Alignment with raw ISO-8859-2 bytes.
- **Integration role:** Main decode oracle for runtime `iconv` UTF-8 conversion.
- **Risks:** Wrong table selection among similar ISO-8859 families.
- **Study notes:** Cross-check against 8859-1/15 outputs to verify family-specific behavior.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-8859-3`
- **Purpose:** Raw ISO-8859-3 (South European) source test bytes.
- **Important symbols/config:** Sparse/undefined positions visible as blanks in rendered table.
- **Dependencies:** Expected-output counterpart is not included in this work item snippet.
- **Integration role:** Input fixture for 8859-3 mapping tests elsewhere in suite.
- **Risks:** Undefined-byte policy (replacement vs error) may vary by test mode and can be missed without paired oracle.
- **Study notes:** Locate its matching `..UTF8`/wide-output file before asserting behavior for undefined slots.

