## CHUNK Notes — `sources/gaming/wine/libs/icucommon/uchar_props_data.h` (bytes `262144-364448`)

### Purpose
This chunk is a generated Unicode property data block for ICU-in-Wine. It contains dense lookup tables (not logic) used by Unicode character property APIs for fast, in-process resolution.

### Important symbols / configuration
- `propsVectorsTrie` (`UTrie2`): trie metadata + pointers into `propsVectorsTrie_index` (defined earlier in file) for code point to property-vector row lookup.
- `propsVectors[7230]` with `propsVectorsColumns=3`: packed property vectors stored as 3 `uint32_t` columns per row.
- `countPropsVectors=7230`: row count for the vector table.
- `scriptExtensions[282]`: packed script-extension data (looks like compressed/ranged encoding via high-bit markers such as `0x8000`-prefixed values).
- `indexes[UPROPS_INDEX_COUNT]`: index/offset table for this data bundle; consumed by property code as section boundaries/metadata.

### Dependencies
- ICU/Wine Unicode property runtime types/macros: `UTrie2`, `UPROPS_INDEX_COUNT`.
- C integer types: `uint16_t`, `uint32_t`, `int32_t`.
- Compile-time linkage to sibling tables in this same header (for example `propsVectorsTrie_index`, and likely other data arrays in earlier chunks).
- Guard coupling: `#endif  // INCLUDED_FROM_UCHAR_C` indicates intended inclusion path from `uchar.c`.

### Integration role
- Acts as static, compiled-in backing data for Unicode property queries (general properties + script/script-extension related lookups).
- `propsVectorsTrie` maps code points to vector rows; `propsVectors` provides packed property bits/fields; `scriptExtensions` resolves multi-script associations.

### Risks
- High fragility to manual edits: offsets, counts, and trie/table alignment must stay consistent.
- Any mismatch between `propsVectorsTrie` metadata and underlying arrays can silently corrupt lookups.
- Packed bitfields are opaque; changing values without generator context risks semantic breakage across many APIs.
- Partial-chunk context means field semantics for each bit pattern are not recoverable here without generator docs/source.

### Study notes
- Treat this file as generated artifact; inspect generation pipeline and consumer decode paths instead of reading raw constants directly.
- To understand meaning of vector columns, trace where `propsVectorsColumns` and `indexes[]` are interpreted in `uchar` property lookup code.
- For script-extension decoding, focus on parser logic that handles `0x8000`-style markers in `scriptExtensions`.
