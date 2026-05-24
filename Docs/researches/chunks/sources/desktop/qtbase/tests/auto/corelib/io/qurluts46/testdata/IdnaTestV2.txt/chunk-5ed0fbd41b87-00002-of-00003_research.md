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
