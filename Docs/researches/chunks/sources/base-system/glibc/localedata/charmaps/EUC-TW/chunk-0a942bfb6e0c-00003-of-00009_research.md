### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes `524288-786432`)

**Purpose**
- This chunk is a dense part of the `CHARMAP` mapping table: Unicode code points (`<U....>`) to EUC‑TW byte sequences.
- It is focused almost entirely on CJK ideographs and related Han variants (`<CJK>` tag on each line).

**Important symbols / configuration**
- Entry pattern is consistent: ``<UXXXX> /x..../x..../x..../x.... <CJK>``.
- Most mappings here are 4-byte EUC‑TW extended form beginning with `0x8E`, then plane selector bytes like `0xA2` and later `0xA3`.
- Byte pairs mostly stay in `0xA1–0xFE`, matching CNS-style row/cell layout.
- This chunk includes BMP and non-BMP code points (examples visible: `<U0002000B>`, `<U0002F817>`), so supplementary mappings are present.

**Dependencies**
- Consumed by glibc locale tooling (`localedef`) to build compiled locale data.
- Used by EUC‑TW conversion paths (iconv/charmap-driven conversion tables).
- Indirectly depends on locale definitions that reference this charmap.

**Integration role**
- Serves as core conversion truth data for EUC‑TW in glibc localedata.
- Ensures round-trip behavior between Unicode and legacy Traditional Chinese encoding planes.

**Risks / quality concerns**
- High risk of silent corruption from any single-byte typo in these 4-byte sequences.
- Duplicate or conflicting Unicode mappings would be hard to spot manually in this volume.
- Chunk ends mid-entry (`<U518B> /x8e/xa3/...`), so this excerpt alone is not self-validating.
- Supplementary code point handling is fragile if downstream tools assume BMP-only behavior.

**Study notes**
- Treat this as machine-maintained table data, not hand-edit material.
- For auditing, focus on:
  1. plane transitions (`/x8e/xa2/...` to `/x8e/xa3/...`),
  2. uniqueness of Unicode keys,
  3. continuity of row/cell byte ranges,
  4. non-BMP entries and compatibility ideographs.
