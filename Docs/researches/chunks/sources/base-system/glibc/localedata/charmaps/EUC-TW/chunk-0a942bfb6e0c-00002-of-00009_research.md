## Chunk Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes 262144–524288)

### Purpose
This chunk is a dense mapping table from Unicode code points (`<Uxxxx>`) to EUC-TW byte sequences, primarily for CJK ideographs. It defines how glibc should encode/decode Traditional Chinese text in the EUC-TW charmap.

### Important symbols / configuration seen
- Entry format: `<UXXXX> /x.. /x.. ... <CJK>`
- Frequent marker: `%IRREVERSIBLE%`
  - Indicates mappings that should not be used for lossless reverse conversion (round-trip ambiguity handling).
- Plane addressing pattern:
  - Large run of mappings using `/x8e/xa1/...` (CNS plane-indicated form).
  - Explicit section switch appears:
    - `% CNS 11643-1992 Planes 2-16`
  - Then mappings continue with `/x8e/xa2/...`, confirming multi-plane CNS coverage in EUC-TW extended form.

### Dependencies
- Depends on glibc charmap parser semantics (`localedef`/locale build tooling).
- Semantically tied to CNS 11643 mapping definitions and Unicode code point assignments.
- Used by iconv/locale conversion paths that consume compiled locale/charmap data.

### Integration role
- This is core data, not algorithmic code: it feeds libc’s encoding conversion behavior.
- It bridges Unicode and legacy Taiwanese CNS/EUC-TW byte encodings, including extended planes beyond base plane mappings.

### Risks
- High typo risk: single hex-byte mistakes silently corrupt specific character mappings.
- `%IRREVERSIBLE%` misuse can cause unexpected reverse-conversion behavior.
- Ambiguous/duplicate mappings across planes can break round-trip expectations.
- Chunk boundary truncation (ends mid-entry) means validation requires adjacent chunks/file context.

### Study notes
- Track plane transitions (`/x8e/xa1` → `/x8e/xa2` etc.) to understand CNS plane structure.
- Separate “reversible” vs `%IRREVERSIBLE%` entries when reasoning about encode vs decode behavior.
- For verification, focus on:
  - duplicate Unicode targets,
  - byte-sequence collisions,
  - and correctness around section headers/comments indicating standard planes.
