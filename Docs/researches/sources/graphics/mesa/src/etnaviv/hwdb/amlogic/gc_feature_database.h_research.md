# Research: sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h/chunk-7bb012239869-00001-of-00002_research.md` |
| 2 | 262144-436159 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h/chunk-7bb012239869-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7bb012239869-00001-of-00002`

### CHUNK: `sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h` (bytes `0-262144`)

**Purpose**
- Auto-generated Vivante/Amlogic hardware capability database header for Mesa `etnaviv` (`/*Auto created on 2022-07-14 06:03*/`).
- Encodes per-chip numeric limits and feature/workaround flags so runtime code can gate behavior by detected GPU/VIP revision.

**Important symbols/configuration**
- `gcsFEATURE_DATABASE`: central record with:
  - Identity fields: `chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`, `productName`.
  - Numeric capability fields (shader/core/cache/memory/NN/TP/VIP limits), e.g. `ThreadCount`, `NumShaderCores`, `VIP_SRAM_SIZE`, `NNCoreCount`, stride/offset bit-widths.
  - Huge bitfield capability matrix (`REG_*` and later feature/fix bits like `SECURITY`, `ROBUSTNESS`, many `*_FIX` flags).
- `#define FEATURE_BIT_START 104` / `FEATURE_BIT_END 825`: documents bit-feature index range expected by generator/consumers.
- `static gcsFEATURE_DATABASE gChipInfo[]`: table of chip profiles with full positional initializers; observed entries include `vip9000nano-di`, `vip9000nano-si`, and multiple `vipnano-qi` variants (different `ecoID`/`chipVersion`/customer combinations).

**Dependencies**
- Relies on external typedefs/macros (not in this chunk), especially `gctUINT32`.
- Meant to be consumed by etnaviv/Vivante feature-query logic elsewhere in Mesa hwdb code.

**Integration role**
- Acts as authoritative per-SKU capability/quirk source for:
  - Feature enable/disable (graphics + NN/VIP/TP paths).
  - Hardware-specific workarounds (`*_FIX` bits).
  - Limits for command generation and memory/layout decisions.

**Risks**
- Extremely large positional initializers are fragile: struct field reorder/addition can silently corrupt mapping if generator/consumer drift.
- Duplicate/near-duplicate entries (same chip with small ECO/customer deltas) increase maintenance and divergence risk.
- `static` table in a header can duplicate storage per translation unit if included in multiple C files.
- Bitfields are compiler-layout-sensitive in general; safe only if accessed by field name (not raw packed representation).
- This is chunk 1/2 and ends mid-entry, so full table completeness/terminator visibility is not confirmed here.

**Study notes**
- Most early graphics `REG_*` bits are stable across shown entries; major variation is in NN/TP/VIP capability and workaround flags.
- `vipnano-qi` profiles differ subtly by ECO/customer (e.g., some TP/NN reorder/fix flags flip), indicating revision-specific behavior tuning.
- Presence of both capability bits (`*_SUPPORT`) and negative bits (`NO_ASTC`, `NO_DXT`, etc.) implies consumers must handle both positive and exclusion semantics carefully.

### Chunk 2: `chunk-7bb012239869-00002-of-00002`

## `sources/graphics/mesa/src/etnaviv/hwdb/amlogic/gc_feature_database.h` (chunk `...00002-of-00002`)

### Purpose
This chunk is the tail of a large static hardware feature database (`gChipInfo`) that maps specific Vivante/Amlogic GPU/VIP chip identifiers to:
- numeric capability limits (`gcFEATURE_VALUE_*`),
- boolean feature/fix flags (`gcFEATURE_BIT_*`, `gcFEATURE_BIT_REG_*`),
- release metadata (`formalRelease`, IDs/revisions).

It also contains the lookup API `gcQueryFeatureDB(...)` used to retrieve the matching feature record.

### Important symbols and configuration
- `gChipInfo[]` entries shown include profiles like `vipnano-qi`, `vippico_v3`, `vip9000nano-s`.
- Per-entry identity keys:
  - `ChipID`, `ChipRevision` (used as `chipVersion` in query), `ProductID`, `EcoID`, `CustomerID`, `FormalRelease`.
- Capability-value fields (`gcFEATURE_VALUE_*`) encode hardware limits and sizes (threads, cores, SRAM sizes, kernel dimensions, stride bits, etc.).
- Bit flags (`gcFEATURE_BIT_*`) encode support/quirks/fixes for 3D, 2D, MMU, NN/TP/VIP features and many silicon bugfix gates.
- `gcQueryFeatureDB(...)` matching logic:
  1. First pass: exact match on all IDs + `formalRelease == true`.
  2. Second pass: fallback to non-formal entries with masked revision match  
     `((chipVersion & 0xFFF0) == (ChipVersion & 0xFFF0))`.
  3. Returns `gcvNULL` if no match.

### Dependencies
- Relies on types/macros not defined in this chunk: `gcsFEATURE_DATABASE`, `gctUINT32`, `gctINT`, `gcvNULL`.
- Depends on the full `gChipInfo` and struct field layout declared earlier in the same header.

### Integration role
- Acts as a static “HWDB” source of truth for runtime capability detection in the etnaviv/Amlogic path.
- Downstream driver/compiler/runtime code likely branches on these flags/values to enable features, apply workarounds, and size resources safely.

### Risks and maintenance concerns
- High risk of silent misconfiguration: one incorrect bit/value can enable unsupported paths or disable required fixes.
- Matching is strict on multiple IDs; any upstream ID reporting drift can lead to `NULL` and loss of capability mapping.
- Informal fallback uses coarse revision masking (`0xFFF0`), which may over-group nearby revisions.
- File is large and repetitive; manual edits are error-prone and hard to review without tooling.

### Study notes
- Treat each entry as a silicon contract: identity tuple + feature matrix.
- For debugging chip bring-up, verify query inputs against both formal and masked-informal matching.
- Compare nearby chip profiles (`vipnano-qi` vs `vippico_v3` vs `vip9000nano-s`) to understand which NN/TP/VIP features are generation-dependent vs common baseline.
