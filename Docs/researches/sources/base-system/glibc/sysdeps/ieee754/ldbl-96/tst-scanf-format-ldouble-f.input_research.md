# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input/chunk-cc8a83698cbf-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input/chunk-cc8a83698cbf-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input/chunk-cc8a83698cbf-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input/chunk-cc8a83698cbf-00004-of-00005_research.md` |
| 5 | 1048576-1080045 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input/chunk-cc8a83698cbf-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cc8a83698cbf-00001-of-00005`

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (chunk 1/5)

### Purpose
Test-vector data for glibc `scanf` floating parsing with `long double` (`%Lf`) on the `ldbl-96` ABI.  
This chunk is mostly edge/rounding and special-value coverage, not executable code.

### Important symbols / configuration in this chunk
- Record pattern appears to be colon-delimited:
  `format : input : expected_return : expected_chars_consumed : expected_value`
  (for suppressed assignments, value field is empty).
- Format variants:
  - `%Lf` normal assignment.
  - `%*Lf` assignment suppression.
  - `%1Lf` width-limited parse behavior.
- Special inputs covered:
  - `infinity`, `-infinity`, `+infinity`, `inf`
  - `nan()`, `nan(payload)`, signed NaNs
  - signed zero forms (`-0.0`, `-.0`, `+.0`, etc.)
- Extreme numeric boundaries:
  - very large decimal strings expected to round to max finite (`0x1.fffffffffffffffep16383`)
  - tiny decimal strings near min-normal threshold (`0x1p-16382`)
  - large positive/negative decimal stress cases with and without leading zero.

### Dependencies
- Consumed by glibc scanf-format test harness for `long double` (the `.input` data file is interpreted by test driver code).
- Depends on `ldbl-96` long-double semantics and scanner/strto* rounding behavior in libc.
- Assumes C-locale decimal syntax (`.`).

### Integration role
Acts as architecture-specific oracle data for regression testing parse correctness, return value semantics, consumed-length accounting, and canonicalized result formatting for `%Lf`.

### Risks / fragility
- Highly ABI-specific expected values: unsuitable for non-`ldbl-96` long-double formats.
- Locale sensitivity if harness locale setup regresses.
- Extremely long literals are hard to review/edit and easy to accidentally truncate.
- This chunk ends mid-record, so full-file case coverage/order cannot be concluded from this part alone.

### Study notes
- Read cases in families: `%Lf` then `%*Lf`, then `%1Lf` mirrors.
- Use `expected_chars_consumed` to diagnose scanner stop points.
- `expected_return = -1` cases likely represent input failure/EOF semantics in harness logic.
- Width-1 cases are useful for confirming early termination and non-conversion behavior.

### Chunk 2: `chunk-cc8a83698cbf-00002-of-00005`

## Source Chunk: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes 262144–524288)

### Purpose
This chunk is test-vector data for glibc `scanf` long-double (`%Lf`) parsing on the `ldbl-96` target. It stresses conversion correctness, rounding, and edge-case handling with very large decimal inputs and special tokens.

### Important Symbols / Data Conventions
- Format patterns in this chunk include `%1Lf`, `%2Lf`, `%3Lf` and assignment-suppressed variants `%*1Lf`, `%*2Lf`, `%*3Lf`.
- Inputs include:
  - Extremely long signed/unsigned decimal strings (many thousands of digits).
  - `infinity`, `+infinity`, `-infinity`.
  - `nan()`, `nan(09A_Zaz)`, signed NaNs.
  - Signed zero forms: `-0.0`, `-.0`, `.0`, very long subnormal-looking zero-prefixed decimals.
- Records are colon-delimited with trailing expected-result fields (for example hex-float-like outputs such as `-0x0`, `0x1.6p3`, `inf`, `nan`), plus numeric status fields. Exact field semantics are not fully visible in this chunk alone.

### Dependencies
- Consumed by a glibc scanf-format test harness for this input file.
- Behavior depends on:
  - glibc `vfscanf`/float parsing implementation,
  - `long double` layout and rounding for `ieee754/ldbl-96`,
  - special-token parsing rules for INF/NAN payloads.

### Integration Role
This file is a golden-input corpus: the test runner reads each row, runs a scan with the provided format/input, and compares scan outcome plus normalized floating result against expected metadata.

### Risks / Fragility
- Very high brittleness: tiny parser or rounding changes can flip expected hex-float outputs.
- Width-limited scans (`%1Lf`, `%2Lf`, `%3Lf`) can be easy to regress due to partial-token consumption rules.
- Signed zero and NaN payload/sign behavior are platform-sensitive.
- Chunk ends mid-record (`%*3Lf:+1189...`), so this view is incomplete and should not be interpreted as a standalone valid dataset.

### Study Notes
- This segment heavily targets boundary behavior rather than typical numeric inputs.
- Repeated paired cases (`%Lf` vs `%*Lf`) verify both conversion semantics and assignment-suppression behavior.
- Presence of both decimal giant literals and special literals suggests coverage of normal conversion path plus fast-path token recognition.

### Chunk 3: `chunk-cc8a83698cbf-00003-of-00005`

### CHUNK `chunk-cc8a83698cbf-00003-of-00005`  
Source: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes 524288–786432)

**Purpose**
- This chunk is raw test-vector data for `scanf` `%Lf` decimal floating parsing on `ldbl-96` (80-bit extended in 96-bit storage).
- It stress-tests extreme decimal lengths, signs, special values (`inf`, `nan(payload)`), and width-limited parsing (`%4935Lf`, `%5000Lf`, with and without `*` assignment suppression).

**Important symbols / format semantics (from skeleton)**
- Record grammar used here:
  - Assigned: `%[width]Lf:<input>:<result!=0>:<count>:<match>:`
  - Suppressed: `%*[width]Lf:<input>:<result>:<count>:`
- Fields map to:
  - `result`: expected scanf assignment count.
  - `count`: expected `%lln` character count appended by harness.
  - `match`: expected value encoded in harness-readable form (hex float or `nan(...)`/`inf` form).
- The chunk includes many paired lines (`%...` and `%*...`) to verify count behavior with and without assignment.

**What this chunk specifically exercises**
- Very long signed decimal mantissas near `long double` max finite boundaries:
  - Expected clamp/round to `±0x1.fffffffffffffffep16383`.
- Large positive numbers mapping to non-max finite outputs:
  - e.g. expected `0x1.1a2b3c4d5e6f7808p12346`.
- Huge runs of zeros near underflow boundary:
  - cases producing signed zero and minimal/subnormal boundary representations.
- `infinity`, `+infinity`, `-infinity` variants.
- NaN payload acceptance and sign preservation:
  - `nan()`, `nan(09A_Zaz)`, `-nan(...)`, `+nan(...)`.
- Width edge behavior around very large widths (`4935`, `5000`) and input truncation effects via expected `count`.

**Dependencies / integration role**
- Consumed by:
  - `stdio-common/tst-scanf-format-skeleton.c` (line parser + `%lln` verification).
  - `stdio-common/tst-scanf-format-real.h` (`read_real`, `verify_input`).
  - `sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c` (bitwise compare via `ieee_long_double_shape_type`).
  - `stdio-common/tst-scanf-format-f-ldouble.c` (fscanf variant wiring).
- Integration role: acts as authoritative expected-results corpus for decimal-to-`long double` scan behavior on this ABI.

**Risks / fragility**
- Highly brittle by design: any parser rounding/counting change will flip many vectors.
- Manual-edit risk is high because lines are enormous and delimiter-sensitive.
- Width/count expectations depend on exact tokenization and where parsing stops; off-by-one regressions are easy.
- Chunk is partial file view, so local interpretation must avoid assuming global case ordering/completeness.

**Study notes**
- For this file family, read vectors as parser contracts, not human-readable examples.
- Focus when debugging failures:
  1. assignment count (`result`),  
  2. consumed chars (`count` / `%lln`),  
  3. bitwise value match (`match`, including NaN payload/sign and signed zero).

### Chunk 4: `chunk-cc8a83698cbf-00004-of-00005`

### CHUNK Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is test data for long-double `%f`-family `scanf` parsing on the `ldbl-96` ABI.
  - It stress-tests very long decimal inputs, width-limited parsing, sign handling, `inf`/`infinity`, `nan(...)`, negative zero, and overflow/underflow edge behavior.

- **Record format and key symbols**
  - Each line follows the skeleton contract:  
    `%<[*][width]L f>:<INPUT>:<EXPECTED_RESULT>:<EXPECTED_COUNT>[:<EXPECTED_VALUE>]:`
  - Observed variants here:
    - `%5000Lf` and `%*5000Lf` (extreme width, with/without assignment suppression).
    - `%3Lf` and `%*3Lf` (small width truncation behavior).
  - Field meaning (from harness logic):
    - `EXPECTED_RESULT`: expected `scanf` assignment count (`0`/`1`, mapped negatives for errors/EOF in harness).
    - `EXPECTED_COUNT`: expected `%lln` character count (or `-1` if `%lln` not reached).
    - `EXPECTED_VALUE`: expected parsed value for successful conversions, represented as hex float (`0x...p...`), `inf`, `nan(...)`, or signed zero forms.

- **What this chunk specifically covers**
  - Massive decimal mantissas (thousands of digits) mapped to boundary results like `0x1.fffffffffffffffep16383` (max finite `ldbl-96`-range target in this suite).
  - Signed and zero-padded huge numbers (`+...`, `-...`, leading zeros).
  - Explicit `infinity`/`inf` acceptance and cases where short width (`%3Lf`) causes non-match (`result 0`, `count -1`) due to incomplete token.
  - `nan()` and `nan(09A_Zaz)` token handling, including sign variants and width interactions.
  - Negative zero textual forms (`-0.0`, `-.0`, long fractional zeros) expecting signed-zero value encodings.

- **Dependencies / integration role**
  - Consumed by `tst-scanf-format-skeleton.c` record parser and `do_scanf`.
  - Semantic verification uses `tst-scanf-format-real.h` (`read_real`, `verify_input`) and `ldbl-96` compare override (`sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c`) for architecture-specific bytewise long-double matching.
  - Executed through wrapper tests like `stdio-common/tst-scanf-format-f-ldouble.c` (and analogous scanf-family wrappers).

- **Risks / fragility**
  - **Width-sensitive correctness:** tiny width changes (e.g., `%3Lf`) can legitimately flip expected `(result,count)` without changing numeric text.
  - **ABI-coupled expectations:** expected hex results and bytewise comparisons are tied to `ldbl-96`; reuse on other long-double formats would be wrong.
  - **Colon-delimited grammar is strict:** malformed separators or truncated lines break parser assumptions before numeric logic is tested.
  - **Token-completion edge cases:** partial `inf`/`nan` under width limits are easy regression points in scanner state machines.

- **Study notes**
  - Treat this file as a declarative spec for scanner behavior, not just data.
  - For debugging failures, first compare `(result,count)` before value bytes; many failures in this chunk are tokenization/width, not rounding.
  - The paired `%...` and `%*...` lines are intentional checks that assignment suppression affects only assignment count/value storage, not input consumption semantics.

### Chunk 5: `chunk-cc8a83698cbf-00005-of-00005`

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (chunk `00005/00005`)

- **Purpose**
  - Tail of a generated test-vector file for `scanf` `%f`-family parsing on `long double` (`%Lf`) in the `ldbl-96` sysdeps path.
  - Focuses on extreme-width decimal inputs and boundary values (very large finite values, max finite long double, and `infinity`).

- **Important symbols / configuration seen in this chunk**
  - Format strings: ``%5000Lf`` and ``%*5000Lf``.
  - Width `5000` is intentionally huge to stress width-limited scanning logic.
  - Assignment suppression (`*`) variant validates consumption/parsing without storing.
  - Hex-float expectations appear in records, including:
    - `0x1.1a2b3c4d5e6f7808p12346`
    - `0x1.fffffffffffffffep16383` (near max finite extended precision)
    - `inf`
  - Decimal strings include very long mantissas, sign/zero-padding variants, and explicit `.0`.

- **Likely record structure (inferred from repeated pattern)**
  - Colon-delimited fields encode: input token, expected assignment count, consumed length, expected normalized result text.
  - Suppressed-conversion lines (`%*5000Lf`) consistently show assignment count `0`.
  - Non-suppressed lines (`%5000Lf`) show assignment count `1` for successful conversions.

- **Dependencies**
  - Consumed by the corresponding `tst-scanf-format-ldouble-f` test harness (same basename).
  - Semantics depend on glibc `scanf` float parser and `long double` representation in `ldbl-96`.
  - Assumes C-locale style tokens (`.` decimal point, `inf` spelling).

- **Integration role**
  - Provides golden input/expected-output vectors for regression testing of parser correctness, rounding/overflow handling, and width behavior under massive numeric tokens.
  - This tail chunk specifically anchors overflow/saturation and special-token behavior (`infinity`).

- **Risks / fragility**
  - High runtime/CPU cost from very long digit strings and very large field widths.
  - Platform/ABI sensitivity: expectations are tied to `ldbl-96`; mismatched `long double` formats will diverge.
  - Locale-sensitive parsing could break if test environment is not forced to C locale.
  - Off-by-one bugs in width/consumed-length accounting are easy to miss without these vectors.

- **Study notes**
  - Compare paired `%5000Lf` vs `%*5000Lf` cases to isolate assignment-count behavior from token-consumption behavior.
  - `+infinity` cases at the end are useful quick checks: successful parse, finite consumed length (`10`), expected canonical output `inf`.
  - Max-finite cases (`p16383`) are key for distinguishing overflow-to-inf vs correctly representable boundary values.
