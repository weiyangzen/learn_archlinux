## CHUNK: `chunk-3af9aadb3676-00002-of-00003` (`sources/gaming/proton/fonts/noto/NotoSansSymbols2-Regular.ttf`, bytes `262144-524288`)

### Purpose
This chunk is a mid-file binary slice of a TrueType font (`NotoSansSymbols2-Regular.ttf`) used for symbol glyph coverage. It is not source code; it is compiled font data.

### Important symbols / configuration seen in this chunk
- No stable, human-readable identifiers or config keys are visible in this slice.
- Data is dominated by high-entropy binary plus short repeated byte patterns, consistent with packed glyph/program/metric structures in TTF internals.
- The repeated pseudo-text-like fragments in the dump are byte artifacts, not trustworthy semantic strings.

### Dependencies
- Consumer side: anything that can load TTF/OpenType fonts (e.g., FreeType/fontconfig/renderer stack in Proton/Linux).
- Producer side (implied): standard font tooling that generated this binary font (not visible in chunk).

### Integration role
- Acts as a runtime font asset for symbol rendering fallback/coverage in the Proton gaming font path.
- Likely supports UI/game text where symbol blocks are needed and default fonts are insufficient.

### Risks
- Binary corruption risk: any byte-level edit can break checksum/table offsets and make the font unusable.
- Debuggability risk: raw chunk inspection gives limited semantic insight without table-aware tooling.
- Supply-chain/version drift risk: replacing with a different Noto build may alter glyph availability/metrics and cause rendering diffs.

### Study notes
- To extract real structure, inspect with table-aware tools (`ttx`, `otfinfo`, `ftdump`, `fonttools`) rather than raw bytes.
- For research indexing, classify this chunk as **compiled asset / font binary**, not hand-authored logic.
- If deeper analysis is needed, map this byte range to concrete OpenType tables first (e.g., `cmap`, `glyf`, `GSUB`, `GPOS`, `name`).
