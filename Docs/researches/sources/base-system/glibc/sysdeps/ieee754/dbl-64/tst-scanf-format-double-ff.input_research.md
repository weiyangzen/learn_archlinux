# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-ff.input

Source group: `group-002732-4e4c762d2bdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-ff.input`
- **Purpose:** Test vector table for `scanf` `%lF` parsing (double, fixed/decimal-style forms), including signs, infinities, NaNs, extreme magnitudes, subnormal boundaries, and width-limited parsing.
- **Important format/symbols:** Each row is colon-delimited and appears to encode `format : input : expected_assignments : expected_chars : expected_value`.  
  `*` in formats (`%*lF`) tests assignment suppression. Width variants (`%1lF`, `%2lF`, `%3lF`, `%4lF`, `%311lF`, `%350lF`) stress truncation behavior.
- **Coverage highlights:**  
  Max finite (`0x1.fffffffffffffp1023`), min normal (`0x1p-1022`), signed zero, payload NaNs (`nan(09A_Zaz)`), optional signs, leading zeros, and leading-space input cases.
- **Dependencies:** Consumed by a scanf-format test harness (not shown here) that must interpret this row schema and compare normalized outputs like `inf`, `nan(...)`, hex-float spellings.
- **Integration role:** Acts as golden-data regression input for libc floating parser behavior under `%lF`, especially field-width and token-consumption semantics.
- **Risks:** Extremely long literals and many near-duplicate rows are brittle for manual edits; one delimiter/width typo can silently invalidate expected parse-count/consumption logic.
- **Study notes:** `%lF` behavior here is mostly case-insensitive token acceptance with exact consumption checks; width-limited rows are the key to understanding partial-token parse rules.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-g.input`
- **Purpose:** Test vectors for `%lg` scanning, focused on hexadecimal-float input forms plus `infinity`/`nan`, with width controls.
- **Important format/symbols:** Same colon schema and `*` suppression pattern as above; widths range from `1` up to `32`, with special stress at `20`.
- **Coverage highlights:**  
  Hex forms like `0x2.3456789abcdfep+123`, alternate exponent spellings (`p0123`), boundary values near max finite, and lower-case special tokens (`infinity`, `nan`).
- **Dependencies:** Requires a test driver that parses expected value strings and validates both assignment count and consumed characters.
- **Integration role:** Verifies `%g` path accepts/normalizes hex-float tokens and correctly applies width truncation, including sign and leading-space handling.
- **Risks:** Width-sensitive expected outputs can be non-intuitive (partial token yields very different numeric result); easy to break if tokenizer logic or locale-sensitive behavior changes.
- **Study notes:** The `20`-width block is especially useful for understanding how truncation before/inside exponent sections changes final numeric interpretation.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-gg.input`
- **Purpose:** `%lG` counterpart to the `%lg` table, primarily validating uppercase token and hex-prefix handling.
- **Important format/symbols:** Same row schema; uppercase tokens dominate (`INFINITY`, `NAN`, `0X...P...`) with matching width/suppression patterns.
- **Coverage highlights:**  
  Mirrors `%lg` scenarios but in uppercase lexical space, including payload NaNs, signed inputs, width truncation, and leading-space variants.
- **Dependencies:** Same scanner test harness expectations as `...-g.input`; parser must treat case variants equivalently where required by spec.
- **Integration role:** Ensures `%lG` path is behaviorally consistent with `%lg` while preserving correct token recognition/consumption under uppercase notation.
- **Risks:** High duplication with `%lg` can drift over time; if only one file is updated during parser changes, case-specific regressions may slip.
- **Study notes:** Best read side-by-side with `...-g.input` to confirm intended case-insensitive semantics versus format-letter-specific behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/uasncs.h`
- **Purpose:** Constant table header from IBM Accurate Mathematical Library used by dbl-64 math code (likely asin/acos-related kernels, inferred from names and `pi/2` constants).
- **Important symbols/configuration:**  
  Endianness-gated `mynumber` constants `a1`, `a2`, `hp0`, `hp1` under `BIG_ENDI`/`LITTLE_ENDI`; polynomial/series coefficients `f1..f6`, `c2..c7`; scaling/constants `big`, `t24`, `t27`; extra coefficients `rt0..rt3`.
- **Dependencies:** Requires `mynumber` type and endianness macros from surrounding math infrastructure; include guard `UANSNCS_H`.
- **Integration role:** Shared numeric coefficients for deterministic, high-accuracy IEEE754 double computations in low-level libm routines.
- **Risks:**  
  Endianness branches are easy to misuse if macros are inconsistent.  
  Hex-word literals and long decimal constants are precision-critical; accidental edits can subtly degrade accuracy.  
  Guard name (`UANSNCS_H`) differs from filename spelling pattern, so consistency checks are worth verifying.
- **Study notes:** Track where `hp0/hp1` and `f*/c*` are consumed to map polynomial evaluation strategy and error-compensation design.

