## CHUNK: `sources/base-system/glibc/localedata/charmaps/WINDOWS-31J` (00002/00002)

### Purpose
This chunk is the tail of the `WINDOWS-31J` charmap, defining byte-to-Unicode mappings for the high vendor-extension area and finalizing display width rules used by glibc locale tooling.

### Important symbols and configuration
- Large contiguous mappings of `<UE0EA>` through `<UE757>` to byte pairs `/xf1.. /xf9..`, all marked `<Private Use>`.
- Several `%IRREVERSIBLE%` entries (for example Roman numerals, symbols like `NUMERO SIGN`, `TELEPHONE SIGN`, `FULLWIDTH NOT SIGN`) indicate non-round-trip-safe conversions.
- Extended kanji/symbol zone mappings start at `/xfa/..` and continue through `/xfc/x4b`, including:
  - CJK ideographs (`<CJK>` placeholders).
  - CJK compatibility ideographs (`<UFA0E>...`, `<UF929>`, etc.).
- Terminators:
  - `END CHARMAP`
  - `WIDTH ... END WIDTH`
- Width rules in this chunk set double-width rendering (`2`) for:
  - broad CJK/fullwidth ranges,
  - private-use range `<UE000>...<UE757>`,
  - and additional extension ranges `<U2170>...<U9ED1>`.

### Dependencies
- Consumed by glibc `localedef`/charmap parser format (`<UXXXX> /xhh/xhh`, section delimiters).
- Semantically tied to Unicode code points, CJK compatibility blocks, and private-use areas.
- Affects conversion/runtime behavior in components using glibc charmap/iconv-style locale data.

### Integration role
- Supplies the Windows-31J extension table needed for interoperability with legacy Japanese encodings, especially vendor/private-use bytes.
- The `WIDTH` section influences terminal/UI column width behavior under locales built from this charmap.

### Risks
- Private-use mappings are implementation/vendor-specific and can break portability across systems/fonts.
- `%IRREVERSIBLE%` mappings can lose source-byte fidelity on reverse conversion.
- Width assumptions (`2`) for private-use and compatibility characters may mismatch some modern renderers/fonts, causing alignment issues.

### Study notes
- This is clearly a continuation chunk (starts mid-stream, ends file sections).
- The final width block is operationally important: it is not just metadata, it changes runtime display-width classification.
- For auditing behavior, focus on:
  - `%IRREVERSIBLE%` entries around `0xFA40+`,
  - private-use range `<UE000>...<UE757>`,
  - and where compatibility ideographs are intentionally preserved as separate code points.
