## CHUNK Notes — `sources/gaming/wine/nls/sortdefault.nls` (bytes `786432–1048576`)

### Purpose (from chunk evidence)
This chunk is binary collation payload, not source code. The data is highly regular and table-like, consistent with default sort/NLS mapping data used by Wine’s locale/sort behavior.

### Important symbols / configuration visible in this chunk
- Dominant fixed-width record pattern: many 4-byte groups (often ending with `0x02` in this region), suggesting packed mapping entries.
- Multiple large zero-filled regions, likely padding/reserved blocks or alignment gaps.
- Apparent sequential integer tables (little-endian `0x00000000`, `0x00000001`, …), indicating index/lookup sections.
- Repeated structured pattern blocks near later parts of the chunk, consistent with repeated mapping classes or fallback ranges.

### Dependencies
- This file is consumed by Wine NLS/sort runtime logic (loader/parser in Wine’s locale/NLS path), not directly human-maintained code paths.
- The chunk itself has no textual schema markers; interpretation depends on external parser expectations.

### Integration role
- Acts as one segment of a large global sort table (`sortdefault.nls`, ~3.38 MB total).
- Provides lookup material for character ordering/weight behavior under default collation rules.
- Because this is chunk `4/13`, it is a partial window into middle-table content, not header/metadata context.

### Risks
- Binary format fragility: any byte-level edit can silently corrupt collation behavior.
- Chunk-only inspection cannot confirm section boundaries or semantic labels; over-interpretation risk is high.
- Presence of repeated/padding regions means naive diffing tools may mislead about meaningful changes.

### Study notes
- Treat as immutable generated/reference data unless you also validate the producer/parser format.
- For deeper reverse mapping, inspect:
  - file header chunk(s) for section offsets/version tags,
  - Wine NLS loader code that reads `.nls` sort tables,
  - neighboring chunks for boundary transitions (index → mapping → tail tables).
- Use hex-structure tooling (`xxd`, binary parsers) rather than `strings`; text extraction is mostly noise here.
