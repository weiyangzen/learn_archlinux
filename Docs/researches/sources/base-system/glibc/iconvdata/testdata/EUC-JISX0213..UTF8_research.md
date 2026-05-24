# Research: sources/base-system/glibc/iconvdata/testdata/EUC-JISX0213..UTF8

Source group: `group-002316-fffad5e4ff1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/testdata/EUC-JISX0213..UTF8`

- **Purpose**: Expected UTF-8 output corpus for EUC-JISX0213 conversion tests (golden reference file).
- **Important symbols/data shape**:
  - Starts with ASCII rows, then halfwidth katakana, kana with combining marks, Greek/Cyrillic, symbols, box drawing, IPA, and very large CJK coverage (including rare/extension ideographs).
  - Grid-like layout (16-ish cells/row) is used as a visual/indexable mapping surface.
- **Dependencies**:
  - Depends on glibc iconv charmaps/tables for `EUC-JISX0213` and UTF-8.
  - Depends on matching source-side input file (not shown here) for byte-for-byte comparison.
- **Integration role**:
  - Acts as a golden output in roundtrip/one-way conversion validation.
  - Detects mapping correctness for common and edge-plane characters.
- **Risks**:
  - Extremely sensitive to normalization, Unicode version drift, and accidental editor rewrites.
  - Rare characters may be lost by tools lacking full Unicode support.
- **Study notes**:
  - Use this file to spot-check difficult classes: combining kana (`か゚` etc.), compatibility chars, and very high code points.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-JP`

- **Purpose**: Source corpus encoded in EUC-JP bytes for conversion tests.
- **Important symbols/data shape**:
  - ASCII is readable, but most multibyte payload appears as `��`/`���` in this view, indicating decode mismatch in the viewer.
  - Still appears structured in fixed-width table rows.
- **Dependencies**:
  - Requires reading as raw EUC-JP bytes; UTF-8 interpretation is incorrect for many rows.
- **Integration role**:
  - Input side for `EUC-JP -> UTF-8` tests (paired with `EUC-JP..UTF8`).
- **Risks**:
  - High risk of corruption if opened/saved with wrong encoding.
  - “Looks broken” in UTF-8 viewers can hide real byte-level correctness.
- **Study notes**:
  - Validate with hex/byte tools or iconv-based inspection, not plain UTF-8 rendering.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-JP..UTF8`

- **Purpose**: Expected UTF-8 output for EUC-JP test input.
- **Important symbols/data shape**:
  - Includes ASCII, halfwidth katakana, Japanese punctuation, kana, Greek/Cyrillic, box drawing, large kanji blocks, and many compatibility/extended forms.
  - Clearly mirrors table structure of the EUC-JP source corpus.
- **Dependencies**:
  - Depends on stable EUC-JP mapping tables in iconv and Unicode codepoint mapping choices.
- **Integration role**:
  - Golden file for comparing conversion output against expected Unicode text.
- **Risks**:
  - Subtle mapping disagreements (vendor/legacy variants) can cause noisy failures.
  - Line/spacing changes may break strict diff-based tests.
- **Study notes**:
  - Useful as canonical “human-readable” reference for what EUC-JP bytes should decode to.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-KR`

- **Purpose**: EUC-KR encoded source corpus for Korean conversion tests.
- **Important symbols/data shape**:
  - ASCII header readable; most multibyte content appears as replacement chars in this rendering.
  - Table/grid layout suggests systematic code coverage.
- **Dependencies**:
  - Must be treated as EUC-KR bytes; UTF-8 display is not authoritative for multibyte regions.
- **Integration role**:
  - Input corpus for `EUC-KR -> UTF-8` verification against paired output file.
- **Risks**:
  - Easy to damage by editor recoding.
  - Visual inspection alone is unreliable due to mojibake in UTF-8 contexts.
- **Study notes**:
  - Compare by conversion output and byte hashes, not by naïve text viewers.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-KR..UTF8`

- **Purpose**: Expected UTF-8 output for EUC-KR conversions.
- **Important symbols/data shape**:
  - Contains fullwidth punctuation/symbols, jamo blocks, Hangul syllable blocks (large contiguous coverage), and Hanja/CJK compatibility content.
  - Structured in rows for deterministic diffing.
- **Dependencies**:
  - Depends on EUC-KR mapping accuracy (KS X 1001 style tables) in glibc iconv.
- **Integration role**:
  - Golden output for Korean path; validates both symbol plane and Hangul/Hanja mappings.
- **Risks**:
  - Ambiguous legacy mappings and compatibility characters can cause regressions.
  - File is large; partial edits are hard to audit manually.
- **Study notes**:
  - Prioritize checks on Hangul syllable ordering continuity and Hanja sections.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-TW`

- **Purpose**: EUC-TW encoded source corpus for Traditional Chinese conversion tests.
- **Important symbols/data shape**:
  - ASCII visible; most non-ASCII appears as replacement chars in this view.
  - Maintains tabular organization and broad character inventory intent.
- **Dependencies**:
  - Requires EUC-TW-aware tooling for correct interpretation.
- **Integration role**:
  - Source input paired with `EUC-TW..UTF8` expected output.
- **Risks**:
  - EUC-TW is multi-plane/legacy-heavy; recoding or truncation can silently break mappings.
  - Mojibake in normal editors can mislead reviewers.
- **Study notes**:
  - Treat as binary test fixture from maintenance perspective.

---

### `sources/base-system/glibc/iconvdata/testdata/EUC-TW..UTF8`

- **Purpose**: Expected UTF-8 output for EUC-TW corpus.
- **Important symbols/data shape**:
  - Starts with CJK punctuation/fullwidth forms, Bopomofo, symbols, then very large Han ideograph coverage and rare characters.
  - Includes many compatibility and historic forms; designed for high mapping coverage.
- **Dependencies**:
  - Depends on glibc EUC-TW mapping tables and plane handling correctness.
- **Integration role**:
  - Golden reference to catch incorrect Traditional Chinese and extended-plane conversions.
- **Risks**:
  - Plane/index mistakes can shift many downstream characters.
  - Unicode tooling limitations may drop rare ideographs.
- **Study notes**:
  - Good target for regression diffing when updating iconv tables; verify rare-plane sections explicitly.

