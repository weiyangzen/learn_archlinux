## Chunk `chunk-cb283166df8d-00001-of-00002` — `sources/gaming/wine/libs/icucommon/uchar_props_data.h`

### Purpose
This file is a machine-generated ICU data blob that embeds Unicode character-property lookup tables directly in C headers for `uchar` internals. It is data-only (no algorithms), intended for fast runtime property queries.

### Key symbols / configuration
- `#ifdef INCLUDED_FROM_UCHAR_C`: hard include guard so this payload is only compiled from ICU’s `uchar.c` path.
- `static const UVersionInfo dataVersion={0xf,0,0,0};`
  - Indicates Unicode data version major `0x0f` (inference: Unicode 15.x).
- `static const uint16_t propsTrie_index[23016]`
  - Primary packed trie/index payload for core properties.
- `static const UTrie2 propsTrie={...}`
  - Binds `propsTrie_index` into a `UTrie2` structure; includes split point (`+4692`), sizes (`4692`, `18324`), and sentinel/default values (`0xa40`, `0x12d4`, etc.).
- `static const uint16_t propsVectorsTrie_index[32692]`
  - Start of a second large trie/index array for vector-style property data (chunk truncates deep into this table).

### Dependencies
- ICU base types/structs: `UVersionInfo`, `UTrie2`, fixed-width `uint16_t`.
- Generator provenance: `icu/tools/unicode/c/genprops/corepropsbuilder.cpp`.
- Build integration assumes surrounding ICU headers/macros define the trie struct layout and readers.

### Integration role
Within Wine’s ICU common layer, this file supplies the immutable Unicode property dataset used by `uchar` APIs (category checks, property masks, etc.), with `UTrie2` enabling O(1)-style indexed property retrieval across the full Unicode range.

### Risks / maintenance concerns
- **Do not hand-edit**: values are generated and tightly layout-coupled to ICU trie readers.
- **Version drift risk**: code and generated data must stay in sync; mismatches can silently corrupt property results.
- **Large static footprint**: substantial `.rodata` and compile-time overhead.
- **Partial-chunk visibility**: only beginning/mid of `propsVectorsTrie_index` is visible here; full interpretation requires chunk 2.

### Study notes
- Treat this as serialized runtime data, not source logic.
- For understanding semantics, inspect:
  - trie reader code in ICU (`UTrie2` accessors),
  - generator (`corepropsbuilder.cpp`),
  - and consuming `uchar` property lookup functions.
- When upgrading Unicode/ICU, regenerate tables rather than patching constants.
