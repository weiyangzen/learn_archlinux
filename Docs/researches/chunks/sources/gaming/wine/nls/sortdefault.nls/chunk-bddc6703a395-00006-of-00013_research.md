## Chunk Notes: `sources/gaming/wine/nls/sortdefault.nls` (bytes `1310720-1572864`)

### Purpose
This chunk is binary NLS collation data, not source code. It appears to be part of Wine’s default sort table payload used to emulate Windows string sorting/comparison behavior.

### Important Symbols / Configuration (inferred from structure)
- No textual symbols or function names exist in this chunk.
- The dominant content is dense 16-bit/record-like numeric data, consistent with collation weight tables.
- Near the latter part of the chunk, there are many repeated fixed-size patterns and monotonic-looking value blocks, likely index/offset tables into other collation sub-tables.
- There are long zero/padding regions between structured regions, suggesting alignment or section boundaries in the `.nls` binary format.

### Dependencies
- Depends on Wine NLS loader/parser code that understands Windows `.nls` layout.
- Consumed by locale-sensitive APIs (string compare/sort/map behavior), not directly by build-time compilation.

### Integration Role
- Acts as a data backend for Unicode collation semantics.
- Likely shared across many locale operations as the fallback/default sort dataset.
- Any change here can alter ordering/comparison results globally.

### Risks
- Binary-only diffs are hard to review; accidental corruption is easy to miss.
- Format/version mismatch with loader expectations can cause wrong sort results or runtime faults.
- Subtle weight/index errors can cause behavioral regressions in `CompareString`-style APIs.
- Locale/security-sensitive logic (canonicalization, case-insensitive checks) may be impacted by incorrect collation data.

### Study Notes
- Treat this as generated/reference data, not hand-edited content.
- To understand this chunk, parse with an `.nls`-aware decoder and map sections by offsets from the file header.
- Validate by regression tests around locale sorting and case/diacritic handling rather than manual binary inspection alone.
