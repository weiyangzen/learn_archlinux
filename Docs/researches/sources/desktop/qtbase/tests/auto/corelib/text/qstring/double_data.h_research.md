# Research: sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h/chunk-947451668edc-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h/chunk-947451668edc-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h/chunk-947451668edc-00003-of-00004_research.md` |
| 4 | 786432-874768 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h/chunk-947451668edc-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-947451668edc-00001-of-00004`

## `sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h` (chunk `00001/00004`)

- **Purpose**
  - Defines a large data table for data-driven tests of floating-point formatting (`g`/`G`) in Qt’s QString/sprintf-style path.
  - Each row maps: format string (`fmt`) + raw double bytes (`bytes[8]`) -> expected formatted output (`expected`).

- **Important symbols/config**
  - `struct SprintfDoubleData { const char *fmt; const char *expected; int bytes[8]; };`
  - `static const SprintfDoubleData g_sprintf_double_data[]` contains thousands of test vectors.
  - Format coverage in this chunk includes combinations of flags: `'`, `-`, `0`, `+`, space, `#`, width, precision (`.0`, `.1`, `.3`, `.50`), and specifiers `g`/`G`.

- **What this chunk covers**
  - Special values: `0`, `nan/NAN`, `inf/INF`, signed infinities.
  - Signed behavior interactions: `+`, space, and negative sign precedence.
  - Alternate form `#` behavior (forced decimal point/trailing zeros).
  - Width/left/right/zero padding interactions.
  - Case behavior differences for `g` vs `G` (`nan` vs `NAN`, `e` vs `E`).
  - Magnitude transitions: fixed-like output vs exponent notation (`1.57e+03`, `1.57e-06`).
  - Grouping-like outputs with comma separators (e.g., `1,571.43`), implying locale/grouping-sensitive scenarios are being validated.

- **Dependencies and integration role**
  - Pure fixture data header; no logic in this chunk.
  - Intended to be included by test code in the same Qt test suite (`qstring` auto tests) that iterates rows and validates formatter output against `expected`.
  - Depends on harness-side conversion from `bytes[8]` to a `double` value.

- **Risks / fragility**
  - **Endianness sensitivity**: `bytes[8]` appears byte-ordered; incorrect reconstruction on non-little-endian paths could invalidate many cases.
  - **Locale sensitivity**: rows with grouping separators are brittle unless test locale is explicitly controlled.
  - **Algorithm drift sensitivity**: small formatter/rounding policy changes can break many expected strings.
  - **Maintainability**: very large literal table is hard to audit manually; accidental edit noise is likely.

- **Study notes**
  - Treat the matrix as: `value class × flags × precision × width × g/G`.
  - Good anchor cases for understanding intent: `0`, `±1`, `0.1`, repeating fractions (`1.571428...`, `0.636363...`), very large/small magnitudes, NaN/Inf.
  - This is only chunk 1/4; file-level conclusions (e.g., full value set, helper macros, terminators) require remaining chunks.

### Chunk 2: `chunk-947451668edc-00002-of-00004`

## Chunk Notes — `sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h` (chunk `00002/00004`)

- **Purpose (observed in this chunk):** Large golden-data table for floating-point string formatting tests. Each row maps a `printf`-style format string to an expected output string for a specific 64-bit double payload.

- **Row schema (inferred from repeated structure):**  
  `{ "<format>", "<expected text>", { <8 byte values> } }`  
  The last field appears to be raw IEEE-754 bytes (little-endian) used to reconstruct exact doubles, avoiding parser/runtime drift.

- **Important symbols/configuration exercised heavily:**
  - Conversion types: `g` and `G` (case-sensitive exponent output).
  - Flags: `#` (alternate form), `+`, space sign, `-` (left-justify), `0` (zero pad), `'` (grouping/thousands separator).
  - Width/precision sweeps: widths like `1`, `3`, `50`; precisions like `.0`, `.1`, `.3`, `.50`.
  - Locale/grouping-sensitive expectations, e.g. `100,000` and padded grouped forms.

- **Value coverage visible in this slice:**  
  Exact/rounding-sensitive values (`0.1`, `1e-6`), scale boundaries (`1e±50`, `1e+05`), and math constants (`pi`, `e`, `log2(e)`, `log10(e)`, `ln(2)`, `ln(10)`, `2/sqrt(pi)`), each combined with many flag permutations.

- **Integration role in test suite:**  
  This header is test data, likely included by a Qt Core text test (`qstring` double formatting path). It anchors behavior of Qt’s numeric formatter against regressions in rounding, sign handling, exponent formatting, grouping, and padding.

- **Risks / maintenance concerns:**
  - **Locale brittleness:** `'` grouping output assumes specific locale conventions (comma thousands separator in expected strings).
  - **Algorithm sensitivity:** changes in dtoa/rounding strategy can invalidate many rows at once.
  - **High churn cost:** giant literal tables are hard to review manually; a small semantic change triggers massive diff noise.

- **Study notes:**
  - Read by grouping rows per input byte-pattern, then compare across format flag permutations.
  - Treat as conformance vectors, not hand-written logic.
  - For debugging failures, isolate by format family first (`g`/`G`, with/without `#`, then width/padding/sign).

### Chunk 3: `chunk-947451668edc-00003-of-00004`

### CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h` (`chunk-947451668edc-00003-of-00004`)

**Purpose**
- This chunk is a dense test-data table for floating-point string formatting behavior.
- Each row maps a format specifier + raw 8-byte double payload to an exact expected output string.

**Important Symbols / Configuration Observed**
- Repeating tuple shape: `{ "<printf-like format>", "<expected text>", { <8 bytes> } }`.
- Format variants heavily cover `g`/`G` with flags: `#`, `0`, `-`, `+`, space, `'` (grouping), width, and precision.
- Cases span normal values and edge-like magnitudes:
  - ~`1.128379...`, `1.414213...`, `0.707106...`
  - tiny/huge scientific ranges (`1e-14`, `1e±50`, `1e±150`, `1e±200`)
  - near-1 rounding (`0.99999999999999...`)
  - `DBL_MAX`-like value (`1.7976931348623157e+308`) and rounded outputs like `2e+308`.
- `#` alternate form behavior is explicitly asserted (`1.` / `1.00e...` / `2.e+308`).
- `G` cases assert uppercase exponent (`E`).

**Dependencies (inferred from visible data shape)**
- Depends on IEEE-754 double interpretation of raw bytes.
- Depends on formatter implementation honoring C/Qt-style flag semantics and locale-aware grouping (comma-grouped outputs appear in expected strings).
- Consumed by a companion test source (not visible in this chunk) that iterates these rows.

**Integration Role**
- Acts as an oracle dataset for regression testing number-to-string conversion in Qt core text formatting paths (likely `QString` formatting APIs under `qstring` auto tests).

**Risks / Fragility**
- Extremely strict literal matching: any formatter/locale behavior change can cause broad failures.
- Locale/grouping assumptions are baked into expected strings (comma grouping and spacing/padding details).
- Rounding boundary cases (e.g., `DBL_MAX` -> `2e+308` at low precision) are sensitive to algorithm changes and platform differences.

**Study Notes**
- Read this as a Cartesian matrix: same numeric value tested across many flag/width/precision permutations.
- The raw-byte field is key for deterministic bit-exact inputs, avoiding parser ambiguity from decimal literals.
- Good anchor cases for understanding intent: alternate form (`#`), sign handling (`+` vs space), zero-padding with width 50, and `g` precision collapse at extreme exponents.

### Chunk 4: `chunk-947451668edc-00004-of-00004`

## Chunk Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qstring/double_data.h` (chunk 4/4)

### Purpose
This chunk is the tail of a large static test-vector table for floating-point string formatting in Qt Core (`QString`/printf-style formatting paths). It encodes expected output strings for many format-flag combinations against exact binary inputs.

### Important Symbols / Configuration Observed
- Repeating tuple shape appears to be:
  1. format specifier string (e.g. `"%#0- +'50.50G"`)
  2. expected formatted output
  3. 8-byte raw value payload (`{ ..., ... }`)
- Final sentinel terminator:
  - `{ 0, 0, { 0, 0, 0, 0, 0, 0, 0, 0 } }`
  - Indicates table end for iterator-based test loops.
- Flags heavily covered:
  - `#`, `+`, space, `-`, `0`, `'` (grouping), width and precision variants, `g` vs `G`.
- Numeric edge cases in this chunk include canonical boundaries:
  - near `DBL_MAX` (`1.797693...e+308`)
  - `FLT_MAX` (`3.40282e+38`)
  - `DBL_EPSILON` (`2.220446049250313...e-16`)
  - `DBL_MIN` (`2.225073858507201...e-308`)
  - `FLT_MIN` (`1.175494350822287...e-38`)

### Dependencies
- Depends on C/Qt printf-compatible formatting semantics (especially `g/G` behavior).
- Depends on locale/grouping assumptions for `'` flag (comma-separated outputs in expected strings).

### Integration Role
- Acts as golden data for auto-tests validating that Qt formatting code matches expected rounding, sign handling, padding/alignment, alternate form decimal-point behavior, exponent case, and grouping.

### Risks
- Locale sensitivity: grouping outputs (`340,282,...`) can fail if locale assumptions differ.
- Portability sensitivity: `'` flag support/behavior may vary by libc/platform.
- High maintenance cost: very large combinatorial table is hard to review/regenerate safely.

### Study Notes
- This chunk emphasizes **boundary values + exhaustive flag cross-product** rather than algorithm logic.
- The `#` alternate form cases are especially useful to verify forced decimal-point outputs like `2.e-16` / `1.E-38`.
