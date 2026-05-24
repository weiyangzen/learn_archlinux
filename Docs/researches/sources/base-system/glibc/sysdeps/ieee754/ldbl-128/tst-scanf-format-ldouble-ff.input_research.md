# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input/chunk-0c8faae46455-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input/chunk-0c8faae46455-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input/chunk-0c8faae46455-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input/chunk-0c8faae46455-00004-of-00005_research.md` |
| 5 | 1048576-1080659 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input/chunk-0c8faae46455-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0c8faae46455-00001-of-00005`

## Chunk Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (bytes 0–262144)

### Purpose
Data corpus for `scanf`-format tests targeting uppercase floating conversion forms for `long double` (`%LF`, plus width/suppression variants). This chunk stresses parser acceptance, token consumption, and exact value decoding for ldbl-128 builds.

### Important symbols/configuration in this chunk
- Record style is colon-separated test vectors beginning with format token, e.g.:
  - `%LF:...`
  - `%*LF:...` (assignment suppression)
  - `%1LF:...` / `%*1LF:...` (width-limited)
- Fields encode:
  - input lexeme
  - expected `scanf` return value
  - expected consumed character count (`%lln`-style count in harness)
  - expected normalized value (present when conversion is expected to assign)
- Value space covered here includes:
  - `INFINITY`/`-INFINITY`, signed zeros (`-0.0`, `-.0`, `+.0`)
  - `NAN(...)` payload spellings and sign variants
  - extremely large decimal literals mapping to max finite (`0x1.ffffffff...p16383`)
  - very small literals mapping near min normal/subnormal edge (`0x1p-16382`)
  - leading-zero decimal variants and explicit sign variants

### Dependencies
- Consumed by the generic scanf test harness (`tst-scanf-format-skeleton.c`) via long-double specialization (`tst-scanf-format-skeleton-ldouble.c`).
- Real-value parsing/comparison behavior comes from `tst-scanf-format-real.h`.
- Selected through sysdeps for the `ieee754/ldbl-128` long-double model.

### Integration role
Acts as architecture-specific golden input for the scanf-family long-double tests (`fscanf`/`vfscanf`/`sscanf` wrappers) to ensure ldbl-128 parsing behavior is correct and stable across case forms, width handling, and edge numeric values.

### Risks
- Very brittle maintenance surface: tiny lexer/count behavior changes can break many rows.
- Huge decimal constants are hard to audit manually; accidental edits are high risk.
- Tight coupling to ldbl-128 representation/normalization expectations.
- Potential drift versus sibling datasets (`...-f.input`, other ldbl formats) can hide case-specific regressions.

### Study notes
- Read this together with `stdio-common/tst-scanf-format-skeleton.c` to interpret `result/count/match` semantics.
- Compare against `tst-scanf-format-ldouble-f.input` to isolate uppercase/lowercase behavior differences.
- Width-1 rows (`%1LF`) are especially useful for understanding early-stop tokenization and partial-consumption rules.

### Chunk 2: `chunk-0c8faae46455-00002-of-00005`

### Chunk Notes — `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (bytes 262144–524288)

**Purpose**
- This chunk is a dense test-vector table for `scanf` floating parsing of `long double` (`L` + float conversion), focused on IEEE `ldbl-128` behavior.
- It stress-tests decimal-to-binary conversion, special tokens (`INFINITY`, `NAN(...)`), signed zero, optional sign, leading dot forms (`.0`), and very long mantissas.

**Important symbols / configuration seen in this chunk**
- Format tokens like `%1LF`, `%2LF`, `%3LF` and suppressed-assignment variants `%*1LF`, `%*2LF`, `%*3LF`.
- Inputs include:
  - Extremely long decimal literals (both positive/negative, with/without leading zeros).
  - `INFINITY`, `+INFINITY`, `-INFINITY`.
  - `NAN()`, `NAN(09A_Zaz)`, signed NaNs.
  - Zero spellings: `0.0`, `.0`, `-0.0`, `-.0`, very long subnormal-like decimals.
- Record layout is colon-delimited with multiple expected-result fields; exact column semantics are not visible in this chunk, but repeated patterns indicate parse status/assignment/normalized result (often hex float form like `0x...`, `-0x0`, `nan`, `inf`).

**Dependencies**
- Consumed by the glibc scanf-format test harness (data-driven test input file).
- Depends on `ldbl-128` build/config path (`sysdeps/ieee754/ldbl-128`) and libc scanf/strto* floating parser behavior.
- Implicit dependency on C-locale decimal-point expectations (`.`).

**Integration role**
- Acts as a large regression corpus for boundary/rounding correctness and token recognition in long-double scanning.
- The `%*` mirrored cases validate assignment suppression behavior separately from parse success/consumption behavior.

**Risks / fragility points**
- Very large literals can expose performance/pathological parsing cost and edge rounding regressions.
- Exact expected outputs are highly ABI/format sensitive (`ldbl-128` specific); portability across other `long double` formats is limited.
- Colon-delimited schema is brittle if future tokens introduce unexpected delimiters.
- Special values and signed-zero expectations can vary if parser/token handling changes subtly.

**Study notes**
- To fully decode each field, inspect the beginning of this `.input` file (schema/examples) and the corresponding driver test source that parses these lines.
- Useful follow-up: compare `%nLF` vs `%*nLF` paired rows to infer which columns represent assignment count vs conversion value vs match/consumption status.

### Chunk 3: `chunk-0c8faae46455-00003-of-00005`

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (chunk `00003/00005`)

- **Purpose**
  - This chunk is a dense test-vector corpus for `scanf` floating parsing on `ldbl-128` (`long double` IEEE binary128 target).
  - It stresses conversion correctness for decimal text into `%LF` with extreme magnitudes, width limits, signs, `INF/INFINITY`, `NAN(...)`, and zero/subnormal edge cases.

- **Important symbols/configuration seen**
  - Format patterns: `%3LF`, `%*3LF`, `%4935LF`, `%*4935LF`, `%5000LF`, `%*5000LF`.
  - Widths (`3`, `4935`, `5000`) are intentional stress knobs: tiny width truncation and very large width parsing.
  - Inputs include:
    - Very long signed decimals (thousands of digits).
    - `INFINITY`, `+INFINITY`, `-INFINITY`.
    - `NAN()`, `NAN(09A_Zaz)` and signed variants.
    - `0.0`, `.0`, `-0.0`, plus extremely long zero strings.
  - Expected numeric outputs are expressed in hex-float style (`0x1....p16383`, `0x1p-16382`, `-0x0`, `nan(...)`, `inf`), indicating exact expected `long double` result.
  - Each line is colon-delimited and appears to encode: `format : input : expected-assignment-count : consumed-length : expected-value` (with some fields empty for no-assignment cases).

- **Dependencies**
  - Consumed by the glibc test harness for `tst-scanf-format-ldouble-ff` (not shown in this chunk).
  - Relies on libc `scanf`/floating parser behavior for binary128 long double.
  - Implicitly assumes C-locale decimal formatting (`.` as radix) and case-insensitive handling of `inf`/`nan`.

- **Integration role**
  - Acts as data-driven verification input for architecture-specific `sysdeps/ieee754/ldbl-128` behavior.
  - Validates both assignment and suppression (`*`) semantics plus character-consumption counts, not just final numeric value.

- **Risks / fragility**
  - Very high precision and boundary expectations can be toolchain/architecture sensitive if binary128 handling differs.
  - Width/consumed-count checks are brittle if parser behavior changes subtly.
  - Locale leakage could break `.`-based cases.
  - Huge literals can make failures hard to triage without helper tooling.

- **Study notes**
  - Confirm exact field schema from the matching test driver before interpreting failures.
  - Pay attention to overflow/near-overflow expectations (`...p16383`) versus infinity transitions.
  - Compare `%4935LF` and `%5000LF` cases to understand width clipping effects on both parsed value and consumed count.

### Chunk 4: `chunk-0c8faae46455-00004-of-00005`

### `tst-scanf-format-ldouble-ff.input` (chunk `00004/00005`)

- **Purpose (inferred):** Data vectors for glibc `scanf` long-double parsing tests on `ldbl-128` targets, stressing `%LF` conversion correctness with extreme decimal strings, width limits, sign handling, `inf`/`nan`, overflow, and near-zero behavior.
- **Key symbols/configuration seen:**
  - Format variants: `%3LF`, `%5000LF`, `%*3LF`, `%*5000LF`.
  - Width + assignment suppression are heavily exercised (`*` cases consume input but should not assign).
  - Special spellings: `INFINITY`, `+INFINITY`, `-INFINITY`, `NAN()`, `NAN(09A_Zaz)`, signed NaN forms.
  - Expected canonical outputs include hex-float-style long-double strings like `0x1.ffffffff...p16383`, `-0x0`, `0x1p-16382`, and textual `inf`/`nan(...)`.
- **Record structure (inferred from patterns):** `format : input : expected_assign_count : expected_chars_consumed : expected_value` (value often omitted for suppressed assignments or failed conversions).
- **Dependencies/integration role:** This input chunk is consumed by a companion test harness (likely in the same glibc test family) that runs `scanf` and compares return count, consumed length, and parsed long-double value for IEEE-754 binary128 (`sysdeps/ieee754/ldbl-128`).
- **Risks/fragility:**
  - Very long numeric literals and large field widths can be expensive and sensitive to parser edge bugs.
  - Assumes exact `long double` model and canonicalization rules for `ldbl-128`; non-matching ABIs would diverge.
  - NaN payload/sign acceptance and zero-sign expectations (`-0x0`) are implementation-sensitive.
  - Locale-sensitive decimal parsing could affect behavior if harness does not force `C` locale.
- **Study notes:**
  - This chunk is dominated by boundary regressions: max finite vs overflow-to-inf, tiny positive/negative values near minimum normal/subnormal, and sign-preserving zero parsing.
  - `*`-suppressed lines are useful for separating tokenization/consumption behavior from assignment/value behavior.

### Chunk 5: `chunk-0c8faae46455-00005-of-00005`

## CHUNK Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (chunk `chunk-0c8faae46455-00005-of-00005`)

**Purpose**
- This tail chunk is the high-width stress section for uppercase `%LF` long-double scanning on `ldbl-128`.
- It validates that extremely long decimal tokens are parsed to the expected binary128 value, with correct assignment result and consumed-character count.

**Important symbols/configuration**
- Record protocol (from the shared scanf test skeleton):  
  `%...LF:<input>:<result>:<count>[:<expected-value>]:`
- `*` suppression rows (`%*5000LF`) intentionally expect `result=0` and omit `<expected-value>`.
- Width under test here is `5000`, so token truncation should not occur for these inputs.
- Key expected normalized outputs in this chunk:
  - `0x1.1a2b3c4d5e6f78091a2b3c4d5e6fp12346`
  - `0x1.ffffffffffffffffffffffffffffp16383` (max finite binary128)
  - `inf` for `+/-INFINITY`
- Observed large `count` checks (e.g., `3719`, `3722`, `4935`, `4938`) assert exact `%lln` behavior.

**Dependencies**
- Consumed by the `tst-scanf-format` skeleton driver in `stdio-common`, which checks return value, `%lln` count, and parsed value.
- Value comparison for real types uses the real-format verifier logic (`tst-scanf-format-real.h`) with canonical hex/special-value parsing.
- ABI-dependent expectations rely on `ldbl-128` semantics.

**Integration role**
- Acts as regression oracle for:
  - long-token decimal-to-binary128 rounding,
  - sign handling and leading-zero variants,
  - exact input-consumption accounting,
  - assignment suppression behavior,
  - special token acceptance (`INFINITY`).

**Risks**
- Very brittle to parser/tokenization changes because counts are exact.
- Hand-maintained giant literals are typo-prone and hard to review.
- Performance-sensitive path: huge-width, huge-digit scans can expose O(n²)-style regressions if implementation changes.

**Study notes**
- Read rows in pairs: `%5000LF` vs `%*5000LF` for the same input.
- Compare same numeric payload with formatting variants (`+`, leading `0`, trailing `.0`) to understand `count` deltas.
- The file ending with `+INFINITY` rows marks completion of extreme finite + special-value coverage for this width tier.
