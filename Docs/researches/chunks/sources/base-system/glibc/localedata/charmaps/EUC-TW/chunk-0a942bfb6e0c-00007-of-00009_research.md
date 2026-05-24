### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (`chunk-0a942bfb6e0c-00007-of-00009`)

**Purpose**
- This chunk is a dense mapping table from Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`), tagged as `<CJK>`.
- It represents the high-volume CJK portion of the charmap, including many rare and supplementary ideographs.

**Important symbols / configuration patterns**
- Record format is consistent: `<UXXXXXXXX> /x..(/x..)+ <CJK>`.
- Most entries are 4-byte EUC-TW forms beginning with `0x8E`, e.g. `/x8e/xa6/...` and later `/x8e/xa7/...`, indicating extended-plane mapping blocks.
- Unicode values include:
  - BMP ideographs (e.g. `<U38C9>`, `<U43CD>`)
  - Supplementary CJK and compatibility ideographs (many `U+2xxxx`, `U+2Fxxx`).
- Byte ordering appears primarily sequential by encoded byte space (third/fourth bytes progressing through `0xA1..0xFE`), not semantically by Unicode meaning.

**Dependencies / integration role**
- Depends on glibc charmap parser rules used by locale build tooling (`localedef`) and conversion infrastructure (`iconv` path for EUC-TW mappings).
- Serves as a source-of-truth table for EUC-TW⇄Unicode conversion behavior in locale/encoding handling.

**Risks in this area**
- Any single-byte error can corrupt round-trip conversion for one or more characters.
- Duplicate byte mappings or duplicate Unicode targets (not verifiable from this chunk alone) can create ambiguity.
- Supplementary-plane code points are numerous; parser/consumer bugs around non-BMP handling are a practical risk.
- This chunk ends mid-entry (`... <CJ`), so boundary integrity must be validated against adjacent chunks/files.

**Study notes**
- Focus review on plane transitions (`/x8e/xa6/...` to `/x8e/xa7/...`) and monotonic byte coverage.
- Track compatibility code points (`U+2F8xx`, `U+2F9xx`) separately during audits; they are easy to mis-handle in normalization-sensitive pipelines.
- Validate with automated round-trip tests (`Unicode -> EUC-TW -> Unicode`) for sampled ranges across each plane block.
