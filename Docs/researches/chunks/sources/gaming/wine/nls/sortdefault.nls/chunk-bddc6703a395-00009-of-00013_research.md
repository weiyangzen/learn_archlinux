### CHUNK: `sources/gaming/wine/nls/sortdefault.nls` (bytes `2097152-2359296`)

**Purpose**
- This chunk is a raw binary segment of Wine’s default NLS sort data (`sortdefault.nls`), used to provide locale-aware string collation behavior (sort/comparison weights).

**Important Symbols / Configuration**
- No textual symbols, constants, or config keys are present in this chunk.
- Observed structure strongly suggests fixed-width records (repeating 8-byte pattern), likely table entries for codepoint/range-to-sort-weight mapping.

**Dependencies**
- Consumed by Wine NLS/collation runtime logic (loader/parser in Wine code, outside this chunk).
- Semantically aligned with Windows NLS sort tables; compatibility depends on parser expectations and table format stability.

**Integration Role**
- Acts as data-only backend for compare/sort APIs.
- This specific byte window appears to be an interior portion of the global mapping table, not header/metadata text, and likely contributes direct weight lookup entries.

**Risks**
- Binary format opacity: without schema/parser context, accidental edits are high risk and can silently corrupt sort behavior.
- Version coupling: if Wine’s NLS loader expects strict binary layout, any offset drift or record-size mismatch can break collation for multiple locales/scripts.
- Validation difficulty: regressions are hard to detect without dedicated collation test vectors across many languages.

**Study Notes**
- `file` reports generic `data`; no container signature was identified in this slice.
- File size is `3380468` bytes; this chunk (`262144` bytes) is mid-file.
- Hex at offset `0x200000` confirms repeating record-like pattern (e.g., `40 d8 ef dd 12 c7 e2 02`, `40 d8 f0 dd 13 c7 25 02`), consistent with encoded sort-table entries rather than prose or code.
- Best next step for deeper research is pairing this chunk with Wine’s NLS table reader implementation and decoding one full record format end-to-end.
