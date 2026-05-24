## Chunk Notes: `sources/gaming/wine/nls/sortdefault.nls` (bytes 0–262144)

### Purpose
- This chunk is binary locale-collation data, not source code.
- From filename and location (`wine/nls`), it is most likely the default sort/compare table used by Wine’s NLS layer for string collation behavior.

### Important Symbols / Configuration in this chunk
- No human-readable symbols, constants, or comments are present.
- Data appears as dense, structured record streams with repeating control-like byte patterns (for example repeated `0x03 0x0D ...`, `0x02 ...`, and many paired/ranged entries), suggesting multiple indexed mapping sections.
- Large repeated table regions imply precomputed weight/mapping data (likely codepoint/rule -> sort weight data).

### Dependencies
- Depends on a loader/parser in Wine’s NLS runtime that understands `.nls` binary layout.
- Downstream behavior likely feeds collation-sensitive APIs (string compare/sort operations) rather than standalone execution.

### Integration Role
- Acts as a data asset backing default collation rules.
- Integration is indirect: NLS functions consult this table at runtime to produce locale-aware ordering/comparison behavior.

### Risks
- High fragility: binary table edits without format knowledge can silently corrupt collation behavior.
- Hard to review in diffs; regressions may only appear in specific Unicode ranges/locales.
- Version/format mismatch risk between table generator and runtime parser.

### Study Notes
- Treat this as generated/reference binary data unless there is strong evidence it should be hand-edited.
- To understand structure, next useful steps are:
  - Identify the Wine code path that opens/parses `sortdefault.nls`.
  - Compare with any documented `.nls` format or generation scripts.
  - Build a small parser/hexdump annotator to label section boundaries and entry types before deeper analysis.
