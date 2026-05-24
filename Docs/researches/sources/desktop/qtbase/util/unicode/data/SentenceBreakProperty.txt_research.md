# Research: sources/desktop/qtbase/util/unicode/data/SentenceBreakProperty.txt

Source group: `group-017499-c522b1c24d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/unicode/data/SentenceBreakProperty.txt`

- **Purpose:** Defines `Sentence_Break` property assignments for Unicode 17.0.0 (dated 2025-06-30), used to classify code points for sentence boundary detection; unspecified code points default to `Other (XX)` via `@missing`.
- **Important symbols/config:** Core classes present include `CR`, `LF`, `Extend`, `Sep`, `Format`, `Sp`, `Lower`, `Upper`, `OLetter`, `Numeric`, `ATerm`, `STerm`, `Close`, `SContinue`, plus implicit `Other`. The file is range-based and includes per-block totals.
- **Dependencies:** Normatively tied to Unicode Character Database conventions (`UAX #44`) and semantically aligned with sentence boundary logic from Unicode text segmentation rules (the property taxonomy used by sentence break algorithms).
- **Integration role:** Serves as raw upstream property data in the repo’s Unicode data bundle; downstream generators/parsers can compile this into lookup tables for runtime sentence segmentation and text boundary handling.
- **Risks:**  
  - Parser fragility if code assumes fixed categories/order instead of tokenized property labels.  
  - Boundary regressions if updates to ranges/classes are partially applied or mixed with older Unicode-derived files.  
  - Large `Extend`/`OLetter` inventories make hand edits error-prone; this file should be treated as generated upstream data.
- **Study notes:**  
  - Read this as a classification table, not algorithm logic.  
  - Validate consumers against tricky boundary classes: `ATerm` vs `STerm`, trailing `Close`, and `SContinue` behavior around punctuation chains.  
  - The `@missing` rule is essential for correctness; do not infer “unknown” as error.

## FILE: `sources/desktop/qtbase/util/unicode/data/SpecialCasing.txt`

- **Purpose:** Provides full case mappings (`lower`, `title`, `upper`) that go beyond simple one-to-one mappings in `UnicodeData.txt`, including multi-code-point and conditional mappings (Unicode 17.0.0, dated 2025-07-31).
- **Important symbols/config:**  
  - Format: `<code>; <lower>; <title>; <upper>; (<condition_list>;)?`.  
  - Unconditional specials include `00DF` (sharp s), `0130` handling, ligatures (`FB00`..`FB06`, Armenian ligatures), and many Greek composed forms.  
  - Conditional rules include context (`Final_Sigma`, `After_I`, `More_Above`, etc.) and language-sensitive branches (`lt`, `tr`, `az`).
- **Dependencies:** Explicitly depends on `UnicodeData.txt` simple mappings plus Unicode default case algorithms and context definitions from the core standard; locale tags follow BCP 47 conventions.
- **Integration role:** Complements base case tables so casing operations in Unicode-aware code can be correct for locale/context-sensitive behavior, not just simple uppercase/lowercase transforms.
- **Risks:**  
  - Incorrect casing if implementation ignores condition lists or applies them to transformed output instead of original context.  
  - Locale bugs around Turkish/Azeri dotted/dotless I and Lithuanian dotted-i + accents.  
  - Greek sigma final-form and iota-subscript handling can fail without normalization-aware processing.
- **Study notes:**  
  - Treat `UnicodeData.txt` + this file as a combined contract.  
  - Pay special attention to multi-code-point outputs and empty fields (e.g., removal mappings).  
  - For Greek combining-mark edge cases, normalization strategy materially affects practical correctness.

