# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input/chunk-401b6939c1ab-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input/chunk-401b6939c1ab-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input/chunk-401b6939c1ab-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input/chunk-401b6939c1ab-00004-of-00005_research.md` |
| 5 | 1048576-1080045 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input/chunk-401b6939c1ab-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-401b6939c1ab-00001-of-00005`

## Chunk Notes — `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (`chunk-401b6939c1ab-00001-of-00005`)

- **Purpose**
  - Data-driven test vectors for `scanf`-family parsing of `long double` on `ldbl-96` (Intel 80-bit-in-96-bit storage path).
  - This chunk stresses `%LF` conversion correctness for normal values, extreme magnitudes, overflow boundaries, signed zero, infinities, NaNs (with payload), and very long decimal strings.

- **Important symbols / configuration visible**
  - Format patterns: `%LF`, `%*LF`, `%1LF`, `%*1LF`.
  - Colon-delimited records with fields matching the shared skeleton contract:
    - `format : input : expected_result : expected_count [: expected_value]`
    - `expected_value` appears when conversion is expected to assign.
  - Expected values use canonical forms like:
    - Hex float (`0x1.fffffffffffffffep16383`, `0x1p-16382`)
    - Signed zero (`-0x0`, `0x0`)
    - `inf`, `nan(...)`
  - `%*` rows mirror non-`*` rows to validate assignment suppression separately from token consumption and return/count behavior.
  - `%1LF` rows in this chunk intentionally enforce width-limited parsing (many become non-assignment / partial-consumption outcomes).

- **Dependencies**
  - Parsed by `tst-scanf-format-skeleton.c` record reader/validator.
  - Numeric reference parsing and bit-pattern comparison are handled via `tst-scanf-format-real.h` plus `sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c`.
  - Execution wrapper for this variant is provided by `tst-scanf-format-vf.h` (`vfscanf` path).

- **Integration role**
  - Acts as regression corpus for the long-double floating parser path used by `scanf`-family calls.
  - Verifies not only parsed value but also return code and `%lln`-based consumed-character count, which catches tokenizer/width behavior regressions.

- **Risks / fragility**
  - Extremely long literals and boundary exponents are sensitive to rounding-path bugs and performance cliffs.
  - Expectations are ABI-specific to `ldbl-96` representation/bitwise comparison behavior.
  - Locale drift (non-`.` radix) can invalidate many rows if the test environment is not controlled.

- **Study notes**
  - For debugging failures, map each line to: format parse path, conversion success (`result`), consumed length (`count`), then value match.
  - The `%LF` vs `%1LF` pairs are especially useful for isolating width-handling bugs from core numeric conversion bugs.

### Chunk 2: `chunk-401b6939c1ab-00002-of-00005`

## Chunk Research Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (chunk `00002/00005`)

- **Purpose**
  - Data-driven test vectors for `scanf`-family parsing of `long double` in the `ldbl-96` ABI path.
  - This chunk stresses extreme decimal lengths, signed zero forms, `INFINITY`, `NAN(...)`, optional sign prefixes, and width-limited formats (`%1LF`, `%2LF`, `%3LF`) plus assignment suppression (`%*...`).

- **Important symbols / structure**
  - Repeating record shape appears as: `format : input : expected-fields...` (exact column meaning is inferred from pattern only).
  - Format tokens seen heavily:
    - `%1LF`, `%2LF`, `%3LF` (field width before `L` length and `F` conversion)
    - `%*1LF`, `%*2LF`, `%*3LF` (assignment suppression)
  - Expected outputs include canonical forms like `0x0`, `-0x0`, `inf`, `nan`, and many large hex-float values (`0x1...p...`), indicating exact-result checking.
  - Uses many syntactic variants: `.0`, `0.0`, `+0.0`, `-0.0`, `-NAN()`, `NAN(09A_Zaz)`, `+INFINITY`, etc.

- **Dependencies / coupling**
  - Coupled to glibc `scanf` floating parser behavior and long-double conversion/rounding on IEEE754 extended precision (`ldbl-96`).
  - Likely consumed by a companion test driver (not shown in chunk) that parses each colon-delimited line and validates return count / value / end position.

- **Integration role**
  - Acts as a regression corpus for edge-case numeric text parsing, especially:
    - overflow/underflow boundaries
    - sign preservation for zero
    - NaN/Inf token acceptance rules
    - field-width truncation behavior
    - interaction of assignment suppression with match count

- **Risks / fragility**
  - Very large literals and dense records are hard to audit manually; small transcription errors are difficult to spot.
  - Behavior can be sensitive to exact parser rules and locale assumptions (decimal point appears fixed as `.`).
  - Partial-chunk view ends mid-record (`%*3LF:+1189...`), so local consistency cannot be fully verified here.

- **Study notes**
  - To understand semantics, inspect the beginning of file for column definitions and the associated `tst-scanf-format-ldouble-ff*` test driver.
  - Pay special attention to how expected “return/match count” differs between `%LF` and `%*LF`, and to cases where forms like `+.0` are accepted/rejected by width.

### Chunk 3: `chunk-401b6939c1ab-00003-of-00005`

**CHUNK Notes — `tst-scanf-format-ldouble-ff.input` (chunk-401b6939c1ab-00003-of-00005)**

- **Scope observed:** This chunk is a mid-file slice of high-stress test vectors for long-double `%LF` scanning, especially with explicit field widths (`%3LF`, `%4935LF`, `%5000LF`) and assignment-suppression variants (`%*...`).

- **Purpose:** Provide data-driven expected outcomes for `scanf`-family parsing of extreme real literals, including very long decimal strings, infinities, NaNs (with payloads), signed zero, overflow/underflow boundaries, and width-limited partial-consumption behavior.

- **Record structure (confirmed from harness):**  
  Each line is `FORMAT:INPUT:RESULT:COUNT[:MATCH]:` (with `MATCH` present when `RESULT > 0`).  
  The harness appends `%lln` and validates:
  1. assignment count (`RESULT`),  
  2. consumed char count (`COUNT`),  
  3. parsed value equality against `MATCH` when conversion succeeded.

- **Important symbols/configuration visible in this chunk:**
  - Conversion specs: `%LF`, `%3LF`, `%4935LF`, `%5000LF` and `*` suppression forms.
  - Expected special outputs: `inf`, `-inf`, `nan()`, `nan(payload)`, `-nan(payload)`, `-0x0`, `0x0`.
  - Boundary hex references for `ldbl-96` extremes/subnormals, e.g. `-0x1.fffffffffffffffep16383`, `0x1p-16382`.
  - Large-width behavior explicitly tested around 4935/5000 chars with matching `COUNT`.

- **Dependencies and consumers:**
  - Parsed by scanf format skeleton logic in [tst-scanf-format-skeleton.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton.c).
  - Real-value reference decoding and verification in [tst-scanf-format-real.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdio-common/tst-scanf-format-real.h).
  - Target-specific long-double bit-pattern comparison (including ldbl-96 layout handling) via [tst-scanf-format-skeleton-ldouble.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c).

- **Integration role:** This chunk is part of the canonical input corpus feeding long-double `fscanf` format tests; it validates both lexical acceptance and exact binary result behavior for architecture-specific long-double representation.

- **Risks/fragility:**
  - Extremely long decimal literals + very large widths are sensitive to off-by-one consumption/count bugs.
  - NaN payload/sign and signed-zero checks are bit-level, so any parser normalization differences can fail even when numerically equivalent.
  - Width-limited lines near max finite/subnormal boundaries are regression hotspots for rounding and overflow/underflow transitions.
  - This chunk ends mid-record (partial line), so interpretation is intentionally limited to visible content only.

- **Study notes:**
  - Treat this file as a grammar+oracle dataset, not readable “examples.”
  - When debugging failures, first map failing line to `RESULT/COUNT/MATCH` mismatch category.
  - For `ldbl-96`, prioritize bit-pattern reasoning over arithmetic equivalence.

### Chunk 4: `chunk-401b6939c1ab-00004-of-00005`

## Chunk Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-ff.input` (chunk 4/5)

### Purpose
This chunk is a dense set of `scanf` test vectors for `long double` (`L` length modifier) in the `ldbl-96` target. It stresses parsing behavior with extreme decimal lengths, width limits, special values, sign handling, and assignment suppression.

### Important Symbols / Configuration
- Format patterns seen heavily:
  - `%3LF`, `%5000LF`
  - `%*3LF`, `%*5000LF` (`*` = suppress assignment)
- Input classes:
  - Huge decimal magnitudes (with/without leading zeros), extreme tiny decimals, `.0`, `-.0`, signed forms.
  - `INFINITY`, `NAN()`, `NAN(09A_Zaz)`, signed variants.
- Expected-result fields (inferred from structure):
  - Conversion success/count (`1` vs `0`)
  - Consumed length / parse position
  - Canonical expected value (`inf`, `nan(...)`, hex float like `0x1.fffffffffffffffep16383`, signed zero `-0x0`, min-normal boundary `±0x1p-16382`).

### Dependencies / Integration Role
- This is data-only input for a glibc test harness that reads these vectors and validates `scanf` behavior.
- Tied to `ldbl-96` semantics (x87-style extended precision), so expected hex results are target-specific and used as regression guards for float parser behavior.

### Risks
- Very brittle boundary vectors: tiny parser/rounding changes can flip expected outcomes.
- Width-sensitive cases (`%3LF` vs `%5000LF`) can fail if tokenization rules change.
- Special-token handling (`NAN(...)`, `INFINITY`, sign rules) is portability-sensitive.
- Likely locale-sensitive unless harness forces `C` locale (not visible in this chunk).

### Study Notes
- `%*...` cases confirm “consume but do not assign” semantics.
- Width-3 cases intentionally reject/truncate otherwise valid long tokens.
- Signed-zero expectations are explicitly checked.
- Several vectors appear crafted exactly at overflow/underflow rounding boundaries for 96-bit `long double`.

### Chunk 5: `chunk-401b6939c1ab-00005-of-00005`

### Chunk `chunk-401b6939c1ab-00005-of-00005` (`tst-scanf-format-ldouble-ff.input` tail)

- **Purpose**: This tail chunk stress-tests long-double `scanf` parsing for very long decimal inputs under `%LF`/`%5000LF`, including boundary values and special value parsing (`INFINITY`), on the `ldbl-96` target.
- **Record format in this file**: `FORMAT:INPUT:EXPECTED_RESULT:EXPECTED_NCHARS[:EXPECTED_VALUE]:`
- **Important symbols/config in this chunk**:
  - `%5000LF` and `%*5000LF` (assignment vs assignment-suppressed).
  - Extremely long decimal mantissas (thousands of digits), with and without leading zero padding.
  - Expected parsed references like `0x1.1a2b3c4d5e6f7808p12346` and `0x1.fffffffffffffffep16383` (max finite).
  - Final special-case lines for `+INFINITY` expecting parsed `inf`.
  - Expected assignment counts `1` (normal) and `0` (suppressed), plus exact consumed-character counts (e.g. `3719`, `3722`, `4935`, `4938`, `10`).
- **Dependencies**:
  - Parsed by the generic scanf test skeleton (`do_scanf` line grammar + `%lln` character-count validation).
  - Value verification uses real-number parser/comparator logic (`read_real` + bytewise `compare_real`).
  - Executed through long-double `fscanf` test wiring (`tst-scanf-format-f-ldouble.c` + wrappers), with this `ldbl-96` input selected by sysdeps.
- **Integration role**:
  - Provides architecture-specific golden cases for long-double conversion correctness, width handling, suppression semantics, and exact character-consumption behavior.
- **Risks / fragility**:
  - Very high maintenance risk if edited manually: one digit/colon/width mismatch can invalidate expected count or value.
  - Exact `nchars` expectations are brittle and tightly coupled to literal input formatting.
  - Chunk starts mid-record, so this view is partial and lacks full local case grouping context.
- **Study notes**:
  - In this framework, suppressed conversions (`%*...`) still validate return value and `%lln` count, but omit expected parsed-value field.
  - Positive parse cases include a fifth field (expected canonical hex/`inf`), which is compared bytewise to parsed output.
  - This tail specifically emphasizes upper-range magnitude behavior near long-double max finite and infinity handling.
