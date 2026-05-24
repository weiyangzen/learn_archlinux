## CHUNK: `sources/gaming/wine/nls/sortdefault.nls` (bytes `2359296-2621440`)

- **Purpose (inferred from filename and content):** this is a late-file binary segment of Wine’s default collation/sort data (`sortdefault.nls`), likely storing sort-weight mappings rather than human-readable logic.
- **Observed structure:** the chunk is dense binary with repeating fixed-looking record patterns and many script-range hints visible in decoded noise (Arabic, Greek, Cyrillic, Armenian, Hebrew codepoint glyphs appear intermittently), consistent with Unicode collation tables.
- **Important symbols/configuration in this chunk:** no explicit textual symbols, constants, or config keys are visible. The data appears table-driven only.
- **Dependencies:** this chunk depends on Wine NLS loaders/parsers that expect exact binary layout, ordering, and record width for `sortdefault.nls`.
- **Integration role:** provides part of the default sort behavior used by locale/collation APIs; this specific range likely covers non-Latin script weights and related ordering data.
- **Risks:**
  - Binary format is opaque in raw diffs; accidental byte shifts can corrupt all following records.
  - Endianness/record-structure assumptions are critical; manual edits are high risk.
  - Regeneration/parsing mismatches can silently change sort order across scripts.
- **Study notes:**
  - Treat this as generated/authoritative binary data, not hand-edited source.
  - Reverse-engineering should start from the corresponding Wine NLS reader implementation, then decode records with fixed-width parsing.
  - Validate any change with collation regression tests across multiple scripts/locales, not just ASCII/Latin cases.
