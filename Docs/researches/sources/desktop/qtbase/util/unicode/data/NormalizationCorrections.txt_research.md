# Research: sources/desktop/qtbase/util/unicode/data/NormalizationCorrections.txt

Source group: `group-017497-e16dc0491fd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/unicode/data/GraphemeBreakProperty.txt`

- **Purpose**: Unicode 17.0.0 Grapheme Cluster Break property table (UCD data) used to classify code points for grapheme boundary decisions.
- **Important symbols/configuration**:
  - Declares `Grapheme_Cluster_Break` with default `@missing ... ; Other`.
  - Enumerates key classes used by UAX #29-style segmentation: `Prepend`, `CR`, `LF`, `Control`, `Extend`, `Regional_Indicator`, `SpacingMark`, `L`, `V`, `T`, `LV`, `LVT`, `ZWJ`.
  - Contains very large Hangul blocks (`L/V/T/LV/LVT`) and combining-mark-heavy `Extend` ranges.
- **Dependencies**:
  - Normatively tied to Unicode UCD + UAX #29 grapheme segmentation rules.
  - Practically depends on consumer logic that applies boundary rules on top of these class assignments.
- **Integration role**:
  - In Qt `util/unicode/data`, this is a source data input for generated Unicode/grapheme-break tables used in text editing/layout behavior (cursor movement, deletion units, cluster-safe iteration).
- **Risks**:
  - Parser fragility (range syntax, comments, class names) can silently misclassify code points.
  - Unicode version skew versus other segmentation-related datasets/rules can cause boundary regressions.
  - Mishandling CR/LF/Control/ZWJ/RI classes can break emoji flags, ZWJ sequences, and line-end grapheme behavior.
- **Study notes**:
  - Treat as data, not algorithm; correctness requires pairing with boundary rules.
  - `@missing => Other` is critical fallback logic for code points not listed.

---

### FILE: `sources/desktop/qtbase/util/unicode/data/NormalizationCorrections.txt`

- **Purpose**: Normative contributory UCD file listing rare, approved exceptions to normalization decomposition stability (corrigenda history support).
- **Important symbols/configuration**:
  - Semicolon fields: `codepoint ; original_decomp ; corrected_decomp ; Unicode_version`.
  - Exactly 6 entries (1 from Corrigendum #3, 5 from #4), all currently CJK compatibility-related fixes.
- **Dependencies**:
  - Depends on Unicode normalization model (UAX #15) and `UnicodeData.txt` decomposition mappings.
- **Integration role**:
  - Needed for implementations that must reconstruct/version historical normalization behavior exactly, including legacy erroneous mappings.
  - Useful in conformance and regression harnesses for normalization stability claims.
- **Risks**:
  - Ignoring this file can break strict historical reproducibility across Unicode versions.
  - Misreading “original vs corrected” direction can invert compatibility behavior.
- **Study notes**:
  - Low-churn/high-stability file; changes are intentionally rare and policy-constrained.

---

### FILE: `sources/desktop/qtbase/util/unicode/data/REUSE.toml`

- **Purpose**: REUSE/SPDX licensing metadata for the Unicode data text files in this directory.
- **Important symbols/configuration**:
  - `version = 1`
  - Annotation applies to `*.txt`
  - `precedence = "closest"`
  - `SPDX-License-Identifier = "Unicode-3.0"`
  - `SPDX-FileCopyrightText = "© 2023 Unicode®, Inc."`
- **Dependencies**:
  - Depends on REUSE tooling and SPDX interpretation in CI/compliance workflows.
- **Integration role**:
  - Central license declaration for bundled Unicode `.txt` data, reducing per-file license boilerplate needs.
- **Risks**:
  - If files move out of this scope or pattern, they may become unannotated.
  - Year text in SPDX annotation may differ from per-file headers; usually acceptable but worth consistency checks for strict audits.
- **Study notes**:
  - Verify downstream packaging/compliance jobs honor `closest` precedence and wildcard coverage.

