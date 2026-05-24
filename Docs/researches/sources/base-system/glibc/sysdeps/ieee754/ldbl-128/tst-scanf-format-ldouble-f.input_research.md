# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input/chunk-ad36d6149947-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input/chunk-ad36d6149947-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input/chunk-ad36d6149947-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input/chunk-ad36d6149947-00004-of-00005_research.md` |
| 5 | 1048576-1080659 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input/chunk-ad36d6149947-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ad36d6149947-00001-of-00005`

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input` (chunk 1/5)

### Purpose
Data file for a **table-driven `scanf` test** focused on `%Lf` parsing when `long double` is IEEE-754 binary128 (`ldbl-128`).  
This chunk is mostly stress vectors for decimal floating-point text parsing.

### Important symbols / configuration seen in this chunk
- Format variants:
  - `%Lf` (store long double)
  - `%*Lf` (assignment suppression)
  - `%1Lf` / `%*1Lf` (field-width-limited parsing)
- Inputs cover:
  - Empty input
  - `infinity`, `-infinity`, `+infinity`
  - `nan()`, `nan(payload)`, signed NaNs
  - signed zero forms (`-0.0`, `-.0`, `+.0`)
  - very long decimal strings (extreme magnitude, underflow/subnormal boundary, overflow-edge)
- Record shape appears colon-delimited:
  - `format : input : expected-conversions : expected-chars-consumed : expected-value-repr`
  - Suppressed (`%*Lf`) lines omit value expectation.
  - `-1` frequently appears as sentinel for “no chars-consumed result recorded” / failure path behavior.

### Dependencies
- Consumed by a companion `glibc` test harness (not in this chunk) that reads this `.input` format.
- Coupled to:
  - glibc `vfscanf/scanf` floating parser
  - binary128 `long double` ABI (`sysdeps/ieee754/ldbl-128`)
  - expected `%a`-style hex float canonical outputs (`0x1...p...`) and `inf/nan` spellings.

### Integration role
Acts as **ground-truth fixtures** for parser correctness and regressions:
- conversion success/failure counts,
- token consumption boundaries,
- exact binary result after decimal-to-binary rounding,
- behavior under assignment suppression and field width truncation.

### Risks / fragility
- Extremely long literals are hard to review and easy to corrupt.
- Architecture-specific expectations (binary128) reduce portability.
- Potential sensitivity to parser behavior changes in edge handling (`nan` payload formatting, width cutoff rules).
- Chunk is partial; full behavior must be interpreted with remaining chunks + harness logic.

### Study notes
- Compare paired rows `%Lf` vs `%*Lf` to isolate conversion-count/consumption semantics from value storage.
- Compare `%Lf` vs `%1Lf` for same lexical class to understand width truncation expectations.
- Track boundary cases:
  - max finite-ish expectations (`0x1.ffffffff...p16383`)
  - tiny values near min normal/subnormal (`0x1p-16382`).
- To fully decode `-1` semantics, inspect the parser test driver that reads this file.

### Chunk 2: `chunk-ad36d6149947-00002-of-00005`

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input` (chunk 2/5)

- **Purpose**: This chunk is a dense test-vector table for `scanf` long-double (`%Lf`) parsing on the `ldbl-128` target, focused on `%f`-style decimal inputs and width-limited scanning behavior.
- **Observed record shape**: Repeated colon-delimited rows like  
  ``%2Lf:<input>:<status/count fields>:<expected value>`` and variants with assignment suppression (`%*2Lf`), suggesting fixture-driven expected outcomes.
- **Important format symbols/config in this chunk**:
  - Width variants: `%1Lf`, `%2Lf`, `%3Lf` and suppressed forms `%*1Lf`, `%*2Lf`, `%*3Lf`.
  - Special values: `infinity`, `+infinity`, `-infinity`, `nan()`, `nan(payload)`, signed zero forms (`-0.0`, `-.0`, very long `-0.000...`).
  - Extremely long decimal mantissas, with/without leading zeros, plus explicit signs.
- **Expected-value style**: Canonical-looking float outputs such as `0x0`, `-0x0`, `0x1`, `0x1.8p1`, `inf`, `nan`, implying comparison against normalized floating representations (likely `%La`-style rendering in the harness).
- **Dependencies**: This file depends on a glibc scanf test harness that parses these rows and checks conversion count/consumed input/value for `long double` in the IEEE-754 binary128 configuration.
- **Integration role**: Serves as regression coverage for edge parsing paths: sign handling, width truncation, assignment suppression semantics, special-token recognition, underflow-to-signed-zero, and huge-decimal normalization.
- **Risks / fragility**:
  - Very brittle to parser-rule changes (token acceptance and width semantics).
  - Locale sensitivity risk if decimal-point handling isn’t forced to `"."`.
  - Huge literals can stress performance and expose slow paths in decimal-to-binary128 conversion.
- **Study notes**:
  - Compare `%nLf` vs `%*nLf` pairs to isolate assignment-count vs input-consumption expectations.
  - Track transitions where similar numeric strings map to different expected hex outputs under width changes.
  - Signed-zero and `nan(payload)` cases are key for standards-compliance edge behavior.

### Chunk 3: `chunk-ad36d6149947-00003-of-00005`

## CHUNK Notes — `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input` (bytes 524288–786432)

**Purpose**
- This chunk is dense test-vector data for `fscanf` long-double `%f`-style parsing on the `ldbl-128` ABI variant.
- It validates parsing result count, `%n` character count, and exact parsed value (byte-level equality via the harness) across extreme decimal inputs.

**Important symbols / configuration in this chunk**
- Formats heavily used: `%4935Lf`, `%5000Lf`, `%*4935Lf`, `%*5000Lf`, plus smaller `%3Lf`.
- Record layout (from harness):  
  `FORMAT:INPUT:EXPECTED_RESULT:EXPECTED_COUNT[:EXPECTED_VALUE]:`
- `*`-suppressed forms expect no assignment (`result == 0`) and usually `count == -1` or checked count behavior.
- Unsuppressed forms (`%...Lf`) include expected value tokens such as:
  - finite hex float literals (`0x...p...`)
  - `inf`/`-inf`
  - `nan(...)`/`-nan(...)`
  - signed zero forms (`-0x0`, `0x0`).

**What this specific chunk stresses**
- Very long numeric strings (thousands of digits), including leading zeros and explicit signs.
- Width-limited parsing behavior at very large widths (`4935`, `5000`) and resulting consumed-character counts.
- Boundary behavior near representable extremes:
  - max-finite-style expectations (`0x1.ffffffff...p16383`)
  - tiny/subnormal-region expectations (very small `p-16383` / `p-16382` outputs).
- Special values and syntax variants:
  - `infinity`, `+infinity`, `-infinity`
  - `nan()`, `nan(payload)`, signed NaNs
  - `.0`, `0.0`, signed zero with long fractional tails.

**Dependencies**
- Consumed by `stdio-common/tst-scanf-format-f-ldouble.c` (`fscanf` wrapper path).
- Parsed by shared harness logic in:
  - `stdio-common/tst-scanf-format-skeleton.c`
  - `stdio-common/tst-scanf-format-real.h`
  - `stdio-common/tst-scanf-format-skeleton-ldouble.c`.

**Integration role**
- This file is an architecture/ABI-specific oracle for `ldbl-128`; it complements parallel datasets under other `ldbl-*` directories.
- It is part of glibc regression coverage to detect parsing, rounding, count, or special-value handling regressions in `scanf` floating parsing.

**Risks / fragility**
- Extremely brittle by design: tiny parser/count/rounding differences will fail.
- High maintenance cost: manual edits are error-prone due to huge literals and strict field grammar.
- Platform/ABI coupling: expectations are tied to `ldbl-128` representation and byte-wise comparison semantics.

**Study notes**
- To interpret any line, map it through `do_scanf` logic in `tst-scanf-format-skeleton.c` and `read_real` in `tst-scanf-format-real.h`.
- Key reading heuristic:  
  `result` checks assignment success; `count` checks `%lln`; optional trailing field checks exact parsed `long double` value.

### Chunk 4: `chunk-ad36d6149947-00004-of-00005`

### Chunk Research Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is a dense test-vector segment for long-double `%f` scanning, focused on very long decimal inputs, sign handling, special values (`inf`, `nan(...)`), and width/assignment-suppression behavior.
  - It encodes expected `scanf` outcomes as data, not code.

- **Record structure seen in this chunk**
  - Matches the shared scanf test skeleton contract:  
    `FORMAT:INPUT:EXPECTED_RESULT:EXPECTED_COUNT[:EXPECTED_MATCH]:`
  - `EXPECTED_MATCH` appears only when conversion succeeds (`result > 0`).
  - The chunk contains both normal and suppressed-assignment formats (for example `%3Lf` vs `%*3Lf`, `%5000Lf` vs `%*5000Lf`).

- **Important symbols / configuration exercised**
  - Format variants: `%3Lf`, `%5000Lf`, `%*3Lf`, `%*5000Lf`.
  - Extreme/reference values repeatedly used:
    - Max finite binary128: `0x1.ffffffffffffffffffffffffffffp16383`
    - Near smallest normal/subnormal boundary expectations: `0x1p-16382`, signed zero forms (`-0x0`, `0x0`)
    - Large finite hex expectations like `0x1.1a2b3c4d5e6f78091a2b3c4d5e6fp12346`
  - Special-token cases:
    - Accepted: `infinity`, `nan()`, `nan(09A_Zaz)`, plus signed/`+` prefixed numeric forms.
    - Rejected in this corpus for `%Lf`: explicit `+nan(...)` and `+infinity` rows expect failure (`result 0`, count `-1`).

- **Dependencies**
  - Consumed by the generic scanf-format harness (`tst-scanf-format-skeleton.c`) and real-value verifier logic (`tst-scanf-format-real.h`).
  - Executed through the `%fscanf` long-double test binary (`tst-scanf-format-f-ldouble.c` + `tst-scanf-format-f.h` wrapper).
  - Semantics are tied to `ldbl-128` representation and exact character-count (`%lln`) behavior.

- **Integration role**
  - Acts as architecture-specific oracle data for glibc’s formatted input conformance/regression tests.
  - Validates tokenizer stopping rules under huge field widths, overflow-to-infinity behavior, signed zero preservation, and case/sign acceptance policy for special strings.

- **Risks / fragility**
  - Highly brittle to lexer/parser behavior changes because expected consumed-character counts are exact.
  - Easy to introduce silent drift when editing giant literals or colon-delimited fields.
  - Cross-ABI portability risk: expectations are binary128-specific.

- **Study notes**
  - This chunk is a **mid-file partial view**; it begins/ends inside long datasets, so nearby context may define additional paired cases.
  - A useful reading strategy is to compare each `%N` row with its `%*N` twin to isolate assignment-count vs tokenization behavior.
  - The repeated triads around huge positive/negative numbers, `inf/nan`, and ultra-long zeros are deliberate boundary-pattern families, not duplication noise.

### Chunk 5: `chunk-ad36d6149947-00005-of-00005`

## CHUNK `chunk-ad36d6149947-00005-of-00005`  
Source: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-f.input`

### Purpose
Tail section of a glibc `scanf` test-vector file for 128-bit `long double` (`ldbl-128`) `%f`-family parsing.  
This chunk stresses extreme decimal inputs, very large field widths, conversion suppression, and overflow behavior near the maximum finite quad value and `+infinity`.

### Important Symbols / Configuration
- Format strings appearing in this chunk:
  - `%5000Lf`
  - `%*5000Lf` (assignment suppressed)
- `L` length modifier targets `long double`.
- Width `5000` forces bounded scan over huge digit sequences.
- Expected canonical results include hex-float forms such as:
  - `0x1.1a2b3c4d5e6f78091a2b3c4d5e6fp12346`
  - `0x1.ffffffffffffffffffffffffffffp16383` (max finite quad)
  - `inf` / `+infinity` for overflow.
- Colon-separated records encode expected outcomes (assignment success vs suppression, consumed length/counts, normalized parsed value). Exact field semantics are inferred from pattern, not fully derivable from this chunk alone.

### Dependencies
- Consumed by the glibc scanf long-double test harness for `ldbl-128` sysdeps.
- Depends on:
  - Correct decimal-to-binary conversion for quad precision.
  - `scanf` width handling and suppression (`*`) semantics.
  - libc recognition of infinity tokens.

### Integration Role
- Acts as data-only oracle input for regression tests.
- Verifies parser correctness under:
  - Very long mantissas and leading zeros.
  - Boundary exponent/magnitude behavior.
  - Distinction between finite max and overflow-to-inf.
  - Suppressed vs non-suppressed conversions using same numeric payloads.

### Risks / Fragility
- Extremely long literals make manual review/error spotting difficult.
- Tiny digit changes can silently alter expected rounding class.
- If parser internals or rounding behavior change, these vectors may fail in non-obvious ways.
- Width-boundary assumptions (e.g., `3722`, `4938`-like counters) are brittle if harness interpretation changes.

### Study Notes
- Compare paired records (`%5000Lf` vs `%*5000Lf`) to isolate assignment-count expectations while keeping parse path constant.
- Focus on the transition from max finite (`0x1.ffff...p16383`) to `+infinity` cases; this is the key boundary in this chunk.
- If investigating failures, first verify which colon field is mismatching (value vs count/consumed-length), since both are heavily exercised here.
