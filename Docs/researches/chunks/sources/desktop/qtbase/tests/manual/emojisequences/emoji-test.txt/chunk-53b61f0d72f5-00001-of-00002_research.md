## `sources/desktop/qtbase/tests/manual/emojisequences/emoji-test.txt` (CHUNK `chunk-53b61f0d72f5-00001-of-00002`)

### Purpose
- Large emoji conformance-style data fixture for Qt manual tests (`tests/manual/emojisequences`).
- Encodes expected emoji sequences and qualification state so the test app can verify parsing/rendering behavior across simple code points and composed sequences.

### Important Symbols / Configuration in This Chunk
- Line format is structured and machine-parseable:  
  `CODEPOINTS ; QUALIFIER # GLYPH DESCRIPTION`
- `QUALIFIER` values seen here:
  - `fully-qualified`
  - `non-fully-qualified`
- Structural comments drive taxonomy:
  - `# group: ...`
  - `# subgroup: ...`
  - subtotal lines (for consistency checks/human auditing).
- Key composition markers repeatedly used:
  - `200D` (ZWJ for joined emoji)
  - `FE0F` (VS16 emoji presentation selector)
  - skin-tone modifiers `1F3FB..1F3FF`
  - gender selectors via ZWJ + `2640/2642`
- Data coverage in this chunk:
  - Most of `Smileys & People` (very large, includes many skin-tone/gender variants)
  - All `Animals & Nature` shown in this portion
  - All `Food & Drink` shown in this portion
  - Start of `Travel & Places`

### Dependencies
- Depends on Unicode emoji sequence semantics and code point normalization expectations.
- Consumed by Qt manual test tooling that must parse this text format correctly.
- Indirectly exercises text shaping, grapheme/ZWJ handling, and emoji-presentation behavior in the Qt text stack.

### Integration Role
- Acts as canonical test input data, not application logic.
- Bridges Unicode sequence definitions to Qt manual validation workflows (rendering/sequence recognition checks).
- High-coverage fixture for regression detection when updating text/emoji handling in Qt.

### Risks
- Version drift: file can become outdated relative to newer Unicode emoji releases.
- Parser fragility risk if whitespace/comment conventions change.
- Qualification handling risk: `non-fully-qualified` lines must not be treated identically to canonical sequences.
- High combinatorial volume (skin tone + gender + ZWJ variants) can hide edge-case regressions if test harness short-circuits or deduplicates incorrectly.
- Subtotal comments can become stale if entries are edited manually.

### Study Notes
- Build parser around delimiter semantics (`;`, `#`) rather than fixed spacing.
- Preserve full code-point sequence order; ZWJ and VS16 placement is semantically significant.
- Treat this chunk as partial-file context; verify version/header metadata and end-of-file totals in chunk `00002-of-00002`.

