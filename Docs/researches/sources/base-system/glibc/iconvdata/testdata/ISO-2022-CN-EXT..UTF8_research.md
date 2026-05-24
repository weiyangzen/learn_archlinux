# Research: sources/base-system/glibc/iconvdata/testdata/ISO-2022-CN-EXT..UTF8

Source group: `group-002326-868faa670183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/testdata/IBM939..UTF8`
- **Purpose:** UTF-8 oracle/output fixture for IBM939 conversion tests (very broad codepoint coverage).
- **Important content:** ASCII + halfwidth kana + Greek/Cyrillic + large CJK ranges, compatibility forms, and long Private Use Area runs (`U+E000`-style glyphs). Repeated `SUB`-looking placeholders (``) appear as explicit unmapped/placeholder expectations.
- **Dependencies:** Consumed by glibc iconv test harness and IBM939 mapping tables in `iconvdata`.
- **Integration role:** Validates byte→Unicode mapping correctness and regression stability for rare/legacy IBM939 code points.
- **Risks:** Easy to corrupt via editor re-encoding/normalization; PUA/compatibility characters can look identical but differ by codepoint; control/placeholder bytes are visually ambiguous.
- **Study notes:** Treat as golden data, not human-edited prose; compare by codepoint/hex, not glyph rendering.

### `sources/base-system/glibc/iconvdata/testdata/IBM943`
- **Purpose:** Raw encoded IBM943 test payload (input side for conversion tests).
- **Important content:** Dense byte-grid-like data with many non-printable/extended bytes shown as replacement glyphs in UTF-8 viewers; repeated patterned blocks indicate exhaustive table coverage.
- **Dependencies:** Paired with `IBM943..UTF8`; interpreted through IBM943 charmap logic in iconv.
- **Integration role:** Drives decode tests for Shift_JIS-family IBM943 variants and vendor extension zones.
- **Risks:** Opening/saving in UTF-8 editors can destroy original bytes; rendered text is misleading because display encoding differs from file semantics.
- **Study notes:** Inspect as binary/hex when debugging mapping mismatches.

### `sources/base-system/glibc/iconvdata/testdata/IBM943..UTF8`
- **Purpose:** Expected UTF-8 output corresponding to IBM943 input fixture.
- **Important content:** Full-width punctuation, kana, kanji, symbols, compatibility characters, NEC/IBM extension-like areas, and PUA sequences.
- **Dependencies:** Test harness compares iconv(IBM943→UTF-8) output against this file.
- **Integration role:** Regression oracle for mainstream + extended Japanese mapping behavior.
- **Risks:** Homoglyph confusion (e.g., full-width vs ASCII forms), compatibility ideographs, and duplicate-looking entries can hide subtle regressions.
- **Study notes:** Verify by Unicode scalar values and normalization expectations, not by visual similarity.

### `sources/base-system/glibc/iconvdata/testdata/IBM9448`
- **Purpose:** Raw encoded IBM9448 input fixture.
- **Important content:** Starts with ASCII then extended-byte region (rendered as replacement chars when mis-decoded), ending with NUL.
- **Dependencies:** Paired with `IBM9448..UTF8`.
- **Integration role:** Exercises decode path for IBM9448 legacy code page.
- **Risks:** Byte-exactness is critical; NUL terminator/control bytes are easy to miss; UTF-8 tools may silently rewrite.
- **Study notes:** Keep binary-safe workflows for edits/diffs.

### `sources/base-system/glibc/iconvdata/testdata/IBM9448..UTF8`
- **Purpose:** Expected UTF-8 decode output for IBM9448.
- **Important content:** ASCII + Latin punctuation + Arabic-script letters/diacritics (including Urdu/Persian forms), directionality marks, NBSP, and terminal NUL.
- **Dependencies:** Used by iconv test comparison for IBM9448→UTF-8.
- **Integration role:** Confirms right-to-left script mappings and control-mark handling.
- **Risks:** Bidi marks are invisible; Arabic shaping is font-dependent (do not infer codepoint errors from glyph shaping).
- **Study notes:** When triaging failures, inspect explicit codepoints for marks like LRM/RLM/ZWJ/ZWNJ.

### `sources/base-system/glibc/iconvdata/testdata/ISO-2022-CN`
- **Purpose:** Stateful ISO-2022-CN encoded sample text.
- **Important content:** Uses escape designators and shift states (`ESC`, `SO`/`SI`) around Chinese text segments.
- **Dependencies:** Depends on ISO-2022 state machine implementation in iconv (GB set switching).
- **Integration role:** Verifies escape parsing and state transitions, not just static byte mapping.
- **Risks:** Control bytes are invisible or mangled by editors; line/tab whitespace is semantically relevant in tests.
- **Study notes:** Debug with a byte-level view that highlights escape/state transitions.

### `sources/base-system/glibc/iconvdata/testdata/ISO-2022-CN-EXT`
- **Purpose:** Stateful ISO-2022-CN-EXT encoded sample including extension planes.
- **Important content:** Similar structure to ISO-2022-CN but with additional escape-designated extended set usage.
- **Dependencies:** ISO-2022-CN-EXT parser and extension charset mappings.
- **Integration role:** Ensures extended plane handling beyond base GB set.
- **Risks:** Mis-handled designation/reset logic can produce single-character drift that is hard to spot visually.
- **Study notes:** Compare alongside base CN sample to isolate extension-triggered differences.

### `sources/base-system/glibc/iconvdata/testdata/ISO-2022-CN-EXT..UTF8`
- **Purpose:** UTF-8 oracle for ISO-2022-CN-EXT sample.
- **Important content:** Chinese sentence output with extra character coverage versus base CN (`喲痓洈` tail).
- **Dependencies:** Paired with ISO-2022-CN-EXT input file.
- **Integration role:** Confirms extended escape path resolves to correct extra codepoints.
- **Risks:** One-codepoint differences are easy to overlook; font fallback can obscure mismatch.
- **Study notes:** Direct diff against base CN UTF-8 oracle is useful for extension regression checks.

### `sources/base-system/glibc/iconvdata/testdata/ISO-2022-CN..UTF8`
- **Purpose:** UTF-8 oracle for base ISO-2022-CN sample.
- **Important content:** Expected Chinese output text (`Chinese (中文,普通话,汉语)…喲洈`) without EXT-only character.
- **Dependencies:** Paired with ISO-2022-CN input fixture.
- **Integration role:** Baseline for stateful CN decode correctness.
- **Risks:** Tabs/newlines are part of expected output formatting and should not be normalized away.
- **Study notes:** Use this as control case when diagnosing CN-EXT differences.

### `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP`
- **Purpose:** Large stateful ISO-2022-JP encoded corpus for Japanese mapping/state tests.
- **Important content:** Extensive JIS table coverage with repeated `ESC $ B` (multibyte JIS) and `ESC ( B` (ASCII) transitions; ends with Japanese sample phrases.
- **Dependencies:** iconv ISO-2022-JP state machine plus JIS X 0208 mapping tables.
- **Integration role:** High-coverage regression fixture for both character mapping and escape-state correctness.
- **Risks:** Extremely sensitive to byte edits; escape/state corruption can desynchronize entire remainder of file.
- **Study notes:** Validate with tools that expose escape sequences and current designation/shift state per span.

