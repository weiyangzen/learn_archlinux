## `sources/desktop/qtbase/src/corelib/text/qunicodetables.cpp` (chunk `00004/00005`)

### Purpose
This chunk is a **data-heavy core of Unicode normalization/mapping tables** used by Qt text handling. It includes:
- ligature/decomposition lookup structures,
- normalization correction metadata,
- IDNA mapping payloads and index tables,
- large compatibility mappings (Arabic presentation forms, CJK compatibility forms, fullwidth/halfwidth, mathematical alphanumeric symbols, etc.).

### Important symbols / configuration in this chunk
- `uc_ligature_trie[]`  
  Multi-level trie/index table for fast lookup by code point.
- `GET_LIGATURE_INDEX(ucs4)`  
  Macro selecting trie path for `< 0x3100` and `0x3100..0x1FBFF`, else `0xFFFF` (not found).
- `uc_ligature_map[]`  
  Flattened mapping payload (base+combining and other compatibility decompositions).
- `NormalizationCorrection` + `uc_normalization_corrections[]`  
  Encodes Unicode normalization corrigenda with version gating (`version`, `NormalizationCorrectionsVersionMax = 7`).
- `idnaMappingData[]`  
  Shared UTF-16 payload blob for IDNA remaps/decompositions.
- `IdnaMapEntry`  
  Packed entry with bitfields:
  - `codePoint : 24`
  - `size : 8`
  - `ucs[2]` where `ucs[0]` is an offset into `idnaMappingData` when `size > 2`.
  - `static_assert(sizeof(IdnaMapEntry) == 8)` enforces ABI/layout expectations.
- `idnaMap[]`  
  Per-codepoint IDNA mapping table, including case-fold-like mappings and compatibility expansions.

### Dependencies
- Depends on fixed-width integer types and UTF-16 storage (`char16_t`, surrogate pairs for non-BMP values).
- Implicitly tied to Unicode data generation pipeline/version used by Qt.
- Consumed by higher-level normalization/IDNA logic elsewhere in `corelib/text` (not visible in this chunk).

### Integration role
- Provides the **authoritative lookup data** backing:
  - canonical/compatibility decomposition,
  - ligature resolution,
  - legacy normalization corrections,
  - IDNA mapping for domain processing.
- Designed for **fast runtime lookup** with compact trie + payload indirection rather than algorithmic recomputation.

### Risks / maintenance concerns
- **Table corruption risk:** off-by-one/index bugs in trie offsets or payload offsets can silently produce wrong mappings.
- **Layout sensitivity:** `IdnaMapEntry` packing assumptions are critical; any compiler/layout deviation would break decoding.
- **Version drift:** if Unicode/IDNA specs advance, stale generated tables can cause non-compliant behavior.
- **Debuggability:** huge generated arrays are hard to review manually; regressions are difficult to spot without targeted tests.
- **Macro safety:** `GET_LIGATURE_INDEX` relies on strict range assumptions and valid `ucs4` type/limits.

### Study notes
- Treat this as **generated Unicode data**, not hand-maintained logic.
- To understand behavior, follow consumers of:
  - `GET_LIGATURE_INDEX`,
  - `uc_ligature_map`,
  - `idnaMap` decoding path (`size <= 2` inline vs `size > 2` offset into `idnaMappingData`).
- Good verification targets:
  - Arabic presentation form decompositions,
  - fullwidth/halfwidth normalization,
  - non-BMP mappings via surrogate pairs,
  - normalization correction application by Unicode version.
