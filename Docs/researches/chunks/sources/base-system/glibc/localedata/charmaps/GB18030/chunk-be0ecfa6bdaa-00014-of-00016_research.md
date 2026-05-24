### File: `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk `chunk-be0ecfa6bdaa-00014-of-00016`)

**Purpose**
- This chunk is part of glibc’s GB18030 charmap table, defining Unicode-to-GB18030 byte mappings for supplementary-plane code points.
- It primarily covers high-range mappings: CJK compatibility ideographs, tag characters, variation selectors, and large private-use blocks.

**Important symbols/configuration**
- Entry forms:
  - Single code point mapping: `<UXXXXXXXX> /xNN/xNN/xNN/xNN NAME`
  - Range mapping: `<UXXXXXXXX>..<UXXXXXXXX> /xNN/xNN/xNN/xNN <Private Use>`
- Notable blocks visible here:
  - `U+2F937..U+2FA1D` (CJK compatibility ideographs).
  - `U+E0001`, `U+E0020..U+E007F` (language/tag characters).
  - `U+E0100..U+E01EF` (Variation Selectors-17..256).
  - Extensive `U+F0000+` private-use ranges with dense sequential 4-byte mappings.
- Mapping bytes are 4-byte GB18030 sequences and appear monotonic/structured (likely generated from standard mapping rules).

**Dependencies**
- Consumed by glibc locale/charmap tooling (`localedef`) and iconv conversion paths using GB18030.
- Semantically tied to Unicode code point allocation and GB18030 standard mapping space.

**Integration role**
- Enables conversion coverage for non-BMP and special-purpose code points in GB18030 locales.
- Supports round-trip conversion behavior where mappings are explicitly defined, especially for compatibility and private-use ranges.

**Risks**
- High risk of off-by-one/range-boundary errors in such dense contiguous tables.
- Private-use mappings are interoperable only by convention; cross-system meaning is not guaranteed.
- Tag/variation-selector characters may be filtered or normalized away by downstream software despite valid mapping.
- Chunk is truncated at the end (`<U000FA09C>..<U...`), so boundary correctness cannot be fully verified from this slice alone.

**Study notes**
- This section is data-heavy and mostly mechanical; best reviewed with automated validators rather than manual line checks.
- Focus future verification on block transition edges (end/start of CJK compat, tags, VS-17..256, private-use ranges) and monotonicity of range expansions.
