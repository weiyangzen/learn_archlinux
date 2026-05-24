## CHUNK Research Notes — `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `da1702f41eeb-00009-of-00009`)

### Purpose
This chunk is the tail of `UnicodeData.txt`, defining Unicode scalar properties for high code points (mostly supplementary planes). It provides canonical per-code-point metadata that `unicode-gen`-style tooling uses to build libc locale/character tables.

### Important symbols and configuration in this chunk
- **General category + bidi-heavy symbol blocks**:
  - Large sets of `So`/`Sm` symbols and emoji-like entries (`1F7xx`..`1FAxx`, `1FBxx`).
  - Many entries are `Bidi_Class=ON`; segmented digits are `Nd` with `EN`.
- **Range encoding via sentinel rows**:
  - Uses `<..., First>` / `<..., Last>` pairs for CJK extensions (B..J), private-use planes, etc.
  - Parser must expand ranges, not treat only endpoints as defined characters.
- **Compatibility mappings**:
  - `2F800..2FA1D` CJK compatibility ideographs include decomposition mappings to base ideographs (field 6), critical for normalization/mapping logic.
- **Invisible/control-like code points**:
  - Tag characters `E0001`, `E0020..E007F` as `Cf` with `BN`.
  - Variation selectors `E0100..E01EF` as `Mn` with `NSM`.
- **Private-use blocks**:
  - Plane 15/16 private use ranges (`F0000..FFFFD`, `100000..10FFFD`) marked `Co`.

### Dependencies
- Depends on UnicodeData row schema (semicolon-separated fields with fixed positions).
- Downstream generators typically combine this with other UCD files (for full behavior such as width, grapheme, line-break, emoji properties), but this chunk alone supplies core category/bidi/decomposition data.

### Integration role
- Feeds generated libc/localedata artifacts for:
  - character classification (`isw*`, wide-char classes),
  - case/normalization-related metadata inputs (where applicable),
  - bidi/category-aware behavior in Unicode-capable components.
- This final chunk is especially important for supplementary-plane coverage and modern emoji/symbol completeness.

### Risks
- **Range handling bugs**: missing expansion of `<First>/<Last>` causes massive data loss.
- **Invisible characters**: `Cf` tags and variation selectors can introduce security/logging/display edge cases if mishandled.
- **Compatibility ideograph mapping errors**: wrong decomposition parsing impacts normalization/search equivalence.
- **Version skew**: this chunk includes very recent blocks; mismatched tooling assumptions may silently drop new code points.

### Study notes
- Treat this as a high-value conformance segment for parser tests:
  - range expansion,
  - decomposition field parsing,
  - supplementary-plane code point handling (`> U+FFFF`),
  - `Cf`/`Mn` invisibles and `Co` private-use behavior.
- Good smoke tests: sample one code point from each major block type in this chunk (emoji/symbol, CJK range, compatibility ideograph, tag, variation selector, private-use).
