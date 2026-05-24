# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt/chunk-5ed0fbd41b87-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt/chunk-5ed0fbd41b87-00002-of-00003_research.md` |
| 3 | 524288-775973 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt/chunk-5ed0fbd41b87-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5ed0fbd41b87-00001-of-00003`

### CHUNK `chunk-5ed0fbd41b87-00001-of-00003`
**Source:** `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt` (bytes 0–262144)

**Purpose**
- Canonical conformance corpus for Unicode UTS #46 IDNA preprocessing (version 17.0.0, dated 2025-05-01).
- Defines expected outputs/status for `toUnicode`, `toASCII` non-transitional, and `toASCII` transitional processing.

**Important symbols/configuration**
- Semicolon-delimited 7-column schema:
  1. `source`
  2. `toUnicode` (Transitional=false)
  3. `toUnicodeStatus`
  4. `toAsciiN` (Transitional=false)
  5. `toAsciiNStatus`
  6. `toAsciiT` (Transitional=true)
  7. `toAsciiTStatus`
- Status code families: `Pn`, `Vn`, `U1`, `An`, `Bn`, `Cn`, `Xn`.
- Flag-related ignore guidance:
  - `VerifyDnsLength` → `A4_1`, `A4_2`
  - `CheckHyphens` → `V2`, `V3`
  - `CheckJoiners` → `Cn`
  - `CheckBidi` → `Bn`
  - `UseSTD3ASCIIRules` → `U1`
- Conformance notes include:
  - treat U+FFFD as wildcard in comparisons if implementation substitutes illegal input
  - `X4_2` compatibility behavior for empty-label handling in `toUnicode`.

**Coverage seen in this chunk**
- Structured sections: baseline cases, BIDI tests, CONTEXT tests, selected tests, and large randomized stress cases.
- Heavy edge coverage: joiners (`ZWJ`/`ZWNJ`), bidi mixing, combining marks, case-folding, NFC/NFKC-like mapping effects, Unicode dot variants, empty labels, trailing dots, hyphen validity, punycode decode/encode oddities, DNS label/domain length boundaries, ill-formed/surrogate scenarios, compatibility characters, and script-mixing stress strings.

**Dependencies and integration role**
- Depends conceptually on UTS #46 + IDNA2008 semantics and `IdnaMappingTable.txt` policy references.
- Inferred integration: consumed as golden test data by Qt `qurluts46` auto tests to validate URL/IDNA normalization + status signaling behavior.

**Risks**
- Parser fragility risk: escaped code points, blank vs `""`, and implicit “same as previous column” semantics are easy to mis-handle.
- Behavioral drift risk: transitional vs non-transitional (`toAsciiT` vs `toAsciiN`) differences are subtle and broad.
- False failures risk if harness doesn’t implement documented skip/ignore rules (flags, strict-IDNA2008 skips, ill-formed input handling).
- This is chunk 1/3: full-file guarantees (total section coverage, trailing cases) require remaining chunks.

**Study notes**
- Start by implementing a strict line parser honoring comments/escapes/blank-column inheritance.
- Build assertions per operation (`toUnicode`, `toAsciiN`, `toAsciiT`) and status set comparison with configurable ignored-code filtering.
- Add dedicated tests for:
  - empty-label + trailing-dot behavior (`X4_2`/`A4_2`)
  - bidi/context toggles (`Bn`, `Cn`)
  - length checks (`A4_1`, `A4_2`)
  - transitional mapping divergences (`ß`, sigma variants, joiner-sensitive labels).

### Chunk 2: `chunk-5ed0fbd41b87-00002-of-00003`

## `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt` (chunk `5ed0fbd41b87-00002-of-00003`)

### Purpose
This chunk is a dense IDNA/UTS #46 conformance corpus used by Qt URL tests. It enumerates tricky Unicode host-label cases and expected normalized/ASCII (`xn--`) outcomes, including both pass and fail-like status combinations.

### Important symbols / configuration visible in this chunk
- **Row structure** is semicolon-delimited with multiple expected-result columns plus status sets and a rendered comment after `#`.
- **Status tags** seen repeatedly: `B1..B6`, `C1/C2`, `V2/V3/V6/V7`, `U1`, `X4_2`, `A4_2`.
  - In this chunk they act as scenario classifiers and expected validation/mapping outcomes.
- **Core IDNA artifacts**:
  - `xn--...` punycode expectations.
  - Mixed separator handling (`.`, `。`, `｡`, `．`) and effects on label splitting.
  - Joiner/control handling (`\u200C`, `\u200D`) with context-sensitive outcomes.
  - Case/mapping stress: `ß` vs `ss`, `Σ/σ/ς`, script-specific canonicalization.
  - Compatibility digits/symbols (`⒈`, `𝟕`, etc.) and normalization behavior.
  - Empty-label / structural edge cases (`..`, leading/trailing separators, `-` labels).

### Dependencies
- Consumed by Qt’s `qurluts46` auto tests (parser + comparison logic).
- Implicitly depends on:
  - UTS #46 processing rules,
  - Unicode normalization/casefold behavior,
  - IDNA punycode encode/decode implementation used by Qt.

### Integration role
This file is a **golden expected-output dataset**. The test harness reads each line, applies UTS46/IDNA processing in code, and checks produced Unicode/ASCII/status results against these fixtures. It guards against regressions in URL hostname canonicalization across scripts and edge cases.

### Risks / maintenance concerns
- **Format fragility**: semicolon-column parsing must be exact; escaped code points and empty fields are common.
- **Spec/version drift**: expectations may change with Unicode/UTS46 updates; stale fixtures can cause false failures.
- **Status-code ambiguity**: without legend context, misinterpreting `B/C/V/U/X/A` categories can hide real regressions.
- **High confusability density**: many cases differ by subtle codepoint variants, easy to break in normalization code.

### Study notes
- Verify the **column contract and status legend** from file header/chunk 1 before modifying tests.
- Map rows by category when debugging:
  1. Separator normalization and label boundaries,
  2. Joiner/contextual rules,
  3. Casefold/special mappings (`ß`, sigma),
  4. Structural invalid forms (`..`, trailing dot/hyphen),
  5. Transitional vs non-transitional-like divergences.
- For failures, compare both the produced punycode and the status-set deltas; both are required to diagnose correctly.

### Chunk 3: `chunk-5ed0fbd41b87-00003-of-00003`

### CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/IdnaTestV2.txt` (chunk `...00003-of-00003`)

- **Purpose**
  - Final segment of a large **UTS #46 / IDNA conformance corpus** used by Qt URL/IDN tests.
  - Encodes expected behavior for Unicode domain processing, normalization/mapping, and ASCII (`xn--`) conversion.

- **Important symbols / structure observed**
  - Data is **semicolon-delimited test vectors** with repeated variant inputs and expected canonical/ASCII forms.
  - Frequent status/tag fields include `B1..B6`, `C1/C2`, `V2/V3/V6/V7`, `U1`, `X4_2`, `A4_2` (test-condition markers).
  - Heavy use of:
    - dot variants (`.`, `。`, `．`, `︒`)
    - joiners (`\u200C`, `\u200D`)
    - confusables / compatibility forms
    - casefold-sensitive chars (notably `ß`/`ss`, Greek `Σ/σ/ς`)
    - mixed-script and combining-mark edge cases
    - punycode labels and case variants (`xn--`, `XN--`, mixed-case prefixes).

- **Dependencies**
  - Depends on Qt’s UTS46/IDNA test harness parser in `qurluts46` tests.
  - Indirectly validates Unicode mapping and Punycode handling behavior in Qt core URL logic.

- **Integration role**
  - Acts as **golden test data** for regression checking: input domain → mapped Unicode/ASCII outputs + validity expectations.
  - This chunk appears to stress late-file edge patterns (joiners, empty labels, odd punctuation, case-variant ACE labels).

- **Risks / fragility**
  - Parser fragility risk from extreme Unicode/control chars and multi-empty-label patterns (`..`, trailing dot behaviors).
  - Easy to introduce false regressions if normalization order or mapping policy changes.
  - Mixed acceptance/rejection markers (`X4_2` vs `A4_2`) imply nuanced expected-failure semantics; misreading these can invert assertions.
  - Case-handling of ACE labels (`xn--` vs `XN--`) and compatibility folds (`ß`, sigma forms) is especially regression-prone.

- **Study notes**
  - Treat this file as **spec-driven fixtures**, not human-edited samples.
  - If debugging failures, first group by marker families (`C*`, `V*`, `X*/A*`) and by transformation type (dot mapping, joiners, casefold, ACE).
  - Preserve exact escaping/comments when updating; tiny textual edits can change test meaning dramatically.
