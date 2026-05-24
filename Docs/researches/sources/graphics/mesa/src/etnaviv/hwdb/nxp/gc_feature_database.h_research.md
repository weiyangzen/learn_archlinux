# Research: sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00005-of-00006_research.md` |
| 6 | 1310720-1346843 | `Docs/researches/chunks/sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h/chunk-7debd1f802ef-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7debd1f802ef-00001-of-00006`

## `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk 1/6)

### Purpose
Auto-generated hardware feature database header for Vivante/NXP GPUs (etnaviv path). It defines a canonical per-chip capability record and a large static table of chip entries (`gChipInfo`) used to map `(chipID, chipVersion, productID, ...)` to feature/capability flags.

### Important symbols and configuration
- `gcsFEATURE_DATABASE`
  - Identity fields: `chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`, `productName`, `formalRelease`.
  - Numeric capability fields: shader/thread/cache/memory/pipe limits (e.g., `ThreadCount`, `NumShaderCores`, `NumPixelPipes`, address bits, etc.).
  - Large bitfield block (`gctUINT32 ...:1`) for hundreds of feature toggles and fix/workaround flags:
    - Legacy `REG_*` capability bits.
    - Later generic bits like `SECURITY`, `ROBUSTNESS`, `DEC400`, `MULTI_CLUSTER`, many `*_FIX` flags, NN/TP/VIP/EVIS capability flags.
- `#define FEATURE_BIT_START 119`
- `#define FEATURE_BIT_END 899`
  - Suggests feature-bit index range expected by consumers.
- `static gcsFEATURE_DATABASE gChipInfo[]`
  - In this chunk, entries start with `gc320_5007`, `gc320_5303`, `gc320_5341`, `gc355_v121_rc5`, `gc400_4645`, etc.
  - Initializers are positional and must match struct field order exactly.

### Dependencies
- Uses `gctUINT32` type and C bitfields; these are defined elsewhere (not in this chunk).
- No local includes shown in this section; header relies on prior type definitions from surrounding driver codebase.

### Integration role
This file is effectively the hardware capability truth table for etnaviv’s Vivante/NXP backend. Runtime or init code can select a matching `gChipInfo` entry and gate behavior/features/workarounds based on these flags and numeric limits.

### Risks and maintenance concerns
- **Generated + positional initializer risk**: any struct-order change can silently corrupt all entries.
- **Bitfield portability risk**: C bitfield layout can vary by compiler/ABI; correctness assumes controlled build targets.
- **Staleness risk**: hardware errata/fixes encoded here must stay synchronized with kernel/firmware expectations.
- **Sparse semantics**: many flags are cryptic (`*_FIX`, `*_PHASE*`, typo-like names), increasing misuse risk.
- **Chunk limitation**: this is only part of the file; full chip coverage and any helper macros/functions are not visible here.

### Study notes
- This chunk shows mostly older-class GPU entries where many NN/VIP flags are zero; feature growth appears in later generations.
- Comparing nearby entries (`gc320_5007` vs `gc320_5303/5341`) highlights per-revision toggles (e.g., MMU/HierarchicalZ/MultiSourceBlt differences), reinforcing that revision-level gating is essential.
- License block is dual MIT/GPL with explicit “choose one” guidance; keep that intact when copying/regenerating.

### Chunk 2: `chunk-7debd1f802ef-00002-of-00006`

### Chunk Notes: `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00002-of-00006)

**Purpose**
- This chunk is a large, static hardware capability table: per-chip records with scalar `gcFEATURE_VALUE_*` fields and many boolean `gcFEATURE_BIT_*` / `gcFEATURE_BIT_REG_*` flags.
- It encodes GPU SKU/revision behavior for runtime capability gating (3D/2D paths, formats, bug fixes, optional blocks).

**Important symbols/configuration seen**
- Identity keys per record: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `PatchVersion`, `FormalRelease`.
- Capacity/config values: `gcFEATURE_VALUE_ThreadCount`, `NumShaderCores`, `InstructionCount`, `NumberOfConstants`, `NumPixelPipes`, `Streams`, `VaryingCount`, etc.
- Feature families:
  - Core register capabilities: `gcFEATURE_BIT_REG_*` (e.g., `Pipe3D`, `Pipe2D`, `MMU`, `MSAA`, `Texture8K`, `Halti*`).
  - Extended/fix flags: many `*_FIX` bits (shader, USC, cacheline, tensor/NN, TP, burst collector, etc.).
  - NN/VIP/TP feature bands: extensive `gcFEATURE_BIT_NN_*`, `gcFEATURE_BIT_TP_*`, `gcFEATURE_BIT_VIP_*` (mostly `0x0` in this chunk’s entries).

**Notable entries in this chunk**
- `gc520l_5341_rc1b` and `gc520l_5341_rc1i`:
  - Mostly 2D-oriented (`REG_Pipe2D=1`, `REG_Pipe3D=0`), many classic Vivante 2D/legacy bits enabled.
  - `rc1i` differs by customer/patch IDs and toggles some fix/enhancement flags (example: some DE/fast-clear/fix bits change).
- `gc7000nanoultra_4_6_5_rc3a` and `rc3e`:
  - 3D path enabled (`REG_Pipe3D=1`, `REG_Pipe2D=0`) with modern baseline bits and many optional/future flags disabled.
  - Variant-level bit differences exist despite same ChipID/Revision/ProductID family.
- `gc880_5106` and start of `gc2000_5108`:
  - Older 3D-class records with higher stream/varying/thread/core counts than gc520l; `gc2000` shows larger shader/pixel resources.

**Dependencies / integration role**
- This table depends on a strict, shared ordering of `gcFEATURE_VALUE_*` and `gcFEATURE_BIT_*` definitions (defined elsewhere in this header/source set).
- Integration is index-driven: driver/hwdb selection logic matches chip identity, then consumes these values/flags to enable code paths and apply hardware workarounds.

**Risks**
- High risk of silent misconfiguration if field order changes or a row is edited with wrong positional alignment.
- Variant rows are highly repetitive; copy/paste drift across near-identical SKUs is likely.
- Large number of always-zero NN/TP/VIP flags in these records can hide meaningful future toggles if reviews are shallow.

**Study notes**
- Track diffs by `{ChipID, ChipRevision, ProductID, CustomerID, PatchVersion}` as a composite key.
- For auditing, focus on nonzero `*_FIX` and pipeline-selection bits first; they are most likely to affect correctness/perf.
- Verify whether this file is generated from an upstream DB; if generated, edits should target the generator/source schema rather than manual row editing.

### Chunk 3: `chunk-7debd1f802ef-00003-of-00006`

## `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (CHUNK `chunk-7debd1f802ef-00003-of-00006`)

### Purpose
This chunk is part of a large static hardware-capability table: per-chip records map Vivante/NXP GPU IDs/revisions to numeric limits (`gcFEATURE_VALUE_*`) and boolean feature/fix flags (`gcFEATURE_BIT_REG_*`, `gcFEATURE_BIT_*`). It is data-only, used for runtime capability selection.

### Important symbols/configuration seen
- Record identity fields: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `PatchVersion`, `FormalRelease`.
- Capacity/architecture values: `ThreadCount`, `NumShaderCores`, `InstructionCount`, `VaryingCount`, cache/local storage sizes, etc.
- Massive feature bitmap sets:
  - Legacy register-level flags: `gcFEATURE_BIT_REG_*` (3D/2D pipeline features, MMU, shader/compiler-era capabilities, bugfix groups).
  - Newer generic flags: `gcFEATURE_BIT_*` (fine-grained fixes/features such as `*_FIX`, fencing, shader behavior, tiling, robustness/security, NN/VIP capabilities).
- Entries visible include:
  - `gc2000_ffff5450`
  - `gc7000L_5514`
  - `gc7000XSVX_6008`
  - `gc7000XSVX_6009` (appears at least twice, including variant with `EcoID = 1`).

### Dependencies
- Strong positional dependency on the struct layout and enum ordering of all `gcFEATURE_VALUE_*` / `gcFEATURE_BIT_*` fields defined elsewhere in the same hwdb subsystem.
- Consumer code in etnaviv must interpret these bits consistently; any enum reorder breaks all entries silently.

### Integration role
This database drives feature gating and workarounds for command stream generation, shader/compiler paths, memory behavior (MMU/fence/cache), and bugfix activation by exact chip revision. It is likely consulted very early during GPU identification.

### Risks
- High maintenance risk: very long positional initializers are error-prone.
- Duplicate-near-duplicate records (e.g., `6009` variants) can drift unintentionally.
- Many NN/VIP fields are zero for these entries; if consumer code assumes nonzero defaults, behavior can regress.
- Bit flips for bugfix flags can cause subtle rendering/correctness issues that are hard to bisect.

### Study notes
- Compare `gc7000XSVX_6008` vs `6009` to isolate revision-introduced fixes/features.
- Track which flags differ between `gc2000` and `gc7000*` to understand generation jumps (MMU/fencing/perf counters/shader features).
- Build a diff script for this header to detect accidental table regressions (especially around repeated SKUs).

### Chunk 4: `chunk-7debd1f802ef-00004-of-00006`

## Chunk Notes: `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00004-of-00006)

- **Purpose**
  - This chunk is part of a large static hardware capability table: one struct initializer per GPU variant/revision.
  - It maps `(ChipID, ChipRevision, ProductID, EcoID, CustomerID)` to numeric limits (`gcFEATURE_VALUE_*`) and boolean capability/workaround bits (`gcFEATURE_BIT_REG_*`, `gcFEATURE_BIT_*`).

- **Important symbols/configuration**
  - Identity keys: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `ProductName`.
  - Capacity fields: `gcFEATURE_VALUE_NumShaderCores`, `ThreadCount`, `LocalStorageSize`, `L1CacheSize`, `Streams`, `VIRTUAL_ADDRESS_BITS`, etc.
  - Capability fields:
    - Legacy/register-style flags: `gcFEATURE_BIT_REG_*` (MMU, Halti levels, compression, shader/PE/FE enhancements, etc.).
    - Extended/fix flags: `gcFEATURE_BIT_*` (security/robustness, MSAA/texture behavior, and many errata/workarounds).
  - The table in this chunk covers entries including `gc7000UL_6200`, `GCNANOULTRA31` (multiple ECOs), `gc7000ULN_v122`, and beginning of `gc7000ULN_v123`.

- **Observed integration-relevant patterns**
  - `gc7000UL_6200`: 2 shader cores, larger local/L1 (`0x10`), many 3D features enabled, many newer/NN/VIP fields disabled (`0x0`).
  - `GCNANOULTRA31` variants: 1 shader core, smaller local/L1 (`0x8`), but several newer shader/texture/workaround flags enabled compared with `gc7000UL_6200`.
  - ECO-dependent deltas exist for same product ID/name (notably EVIS-related flags and some fix bits), so matching by full identity tuple matters.
  - `gc7000ULN_v122` vs `v123` are very similar but not identical (e.g., specific fix/fast-clear-related flags differ).

- **Dependencies**
  - Positional dependency is critical: each numeric literal relies on fixed feature-field ordering defined by the surrounding struct/enum declarations in this header or companion headers.
  - Downstream driver capability logic depends on these flags being exact for feature exposure and workaround activation.

- **Risks**
  - High risk of silent misconfiguration from copy/paste drift across near-duplicate entries.
  - Negative/absence-style flags (for example names containing `NO_...`) are easy to misread; `1` can mean “feature absent/disabled.”
  - Wrong bit values can cause incorrect feature enablement, rendering bugs, or GPU hangs.
  - Chunk ends mid-entry (`gc7000ULN_v123`), so this view is incomplete for final flag state verification.

- **Study notes**
  - Treat this as declarative HWDB data, not algorithmic logic.
  - For auditing, diff entries by identity tuple and focus on non-zero deltas in `gcFEATURE_BIT_*`.
  - Build a small parser/script for structured comparison rather than manual scanning; manual review is error-prone at this scale.

### Chunk 5: `chunk-7debd1f802ef-00005-of-00006`

### `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00005-of-00006, partial)

- **Purpose**
  - This chunk is a large slice of the NXP/Vivante hardware feature database table: per-chip records mapping `(ChipID, ChipRevision, ProductID, EcoID, CustomerID, PatchVersion)` to numeric capability fields (`gcFEATURE_VALUE_*`) and boolean feature/workaround flags (`gcFEATURE_BIT_*`).

- **Important symbols/configuration**
  - Identification keys: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `PatchVersion`.
  - Capacity/profile fields: e.g. `gcFEATURE_VALUE_ThreadCount`, `NumShaderCores`, `NumPixelPipes`, `VIRTUAL_ADDRESS_BITS`, `PHYSICAL_ADDRESS_BITS`, NN/TP fields like `NNCoreCount`, `VIP_SRAM_SIZE`, `TPEngine_CoreCount`.
  - Boolean capability/workaround switches: very long `gcFEATURE_BIT_*` list, including base GPU features (`REG_*`), pipeline features, and many `*_FIX` errata toggles.
  - Visible entries include `gc7000ULN_v123`, multiple `gc7000L_DEC400` variants, `gc8203_6401_pid0x70`, and `vipnano-si+` variants (customer IDs `0x9f` and `0xa0`).

- **Observed patterns in this chunk**
  - `gc7000ULN_v123`: mostly graphics-centric; NN/TP-related value fields are mostly `0x0`.
  - `gc7000L_DEC400`: repeated near-duplicate records with different `EcoID`; feature bits differ subtly, implying silicon stepping-specific behavior.
  - `gc8203_6401_pid0x70`: much larger shader/local storage profile and more advanced graphics flags.
  - `vipnano-si+`: strong NN/TP profile (`NNCoreCount=0x6`, `VIP_SRAM_SIZE=0x40000`, many NN/TP fix bits enabled), indicating this table also drives NPU/VIP capability gating.

- **Dependencies**
  - This table depends on stable enum/field ordering for `gcFEATURE_VALUE_*` and `gcFEATURE_BIT_*` definitions elsewhere in the same header or companion headers.
  - Runtime consumers in etnaviv/Mesa must match hardware IDs from registers against these entries and then gate features/workarounds accordingly.

- **Integration role**
  - Central hardware policy source for capability exposure and errata handling.
  - Likely used during device init to determine what paths are enabled (format support, compression, cache behavior, NN/TP pipeline options, workaround activation).

- **Risks**
  - Positional initializer fragility: any enum reorder/addition can silently corrupt mapping.
  - High duplication across near-identical chip entries raises drift risk during manual edits.
  - Many flags are similarly named and typo-prone (`...CONFICT...`, `...ALGINE...`), increasing maintenance error risk.
  - Same base chip with multiple steppings/customers means matching precedence/order must be correct or wrong profile may be selected.

- **Study notes**
  - Next pass should diff sibling records (`gc7000L_DEC400` variants, `vipnano-si+` customer variants) to isolate meaningful deltas.
  - Confirm whether this file is generated from a vendor database; if generated, edits should happen at source, not directly here.
  - Cross-check lookup logic to verify tie-break behavior when multiple rows share ChipID/ProductID but differ in `EcoID`/`CustomerID`.

### Chunk 6: `chunk-7debd1f802ef-00006-of-00006`

### `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk `...00006-of-00006`)

**Purpose**
- This tail chunk contains per-chip feature-bit values (`0x0`/`0x1`) and the lookup helper `gcQueryFeatureDB(...)`.
- It finalizes a static hardware capability database used to map `(ChipID, ChipVersion, ProductID, EcoID, CustomerID)` to one `gcsFEATURE_DATABASE` entry.

**Important symbols/configuration**
- `gChipInfo[...]`: static table of chip records; each record includes identity fields, `formalRelease`, and a long ordered feature-bit vector.
- Feature bits span graphics/2D/VG/NN/VIP capabilities and many `*_FIX` flags (workarounds/perf fixes).
- `gcQueryFeatureDB(...)` lookup policy:
  - Pass 1: exact match on all IDs, `formalRelease == true`.
  - Pass 2: fallback to non-formal entries, matching `chipVersion` by masked major bits: `(entry.chipVersion & 0xFFF0) == (ChipVersion & 0xFFF0)`.
  - Returns `gcvNULL` if no entry matches.

**Dependencies**
- Relies on Vivante-style typedefs/macros: `gctUINT32`, `gctINT`, `gcsFEATURE_DATABASE`, `gcvNULL`.
- Depends on compile-time layout consistency of `gChipInfo` and feature-bit ordering against feature enum definitions elsewhere in the driver stack.

**Integration role**
- Core hardware-dispatch point for capability gating in etnaviv/NXP GC support.
- Higher layers can enable/disable code paths and apply workarounds based on returned database flags instead of probing each feature dynamically.

**Risks**
- Feature vector is positional and very long; enum/order drift can silently mis-map capabilities.
- Fallback masking (`0xFFF0`) may over-match nearby chip revisions if table coverage is incomplete.
- Dual-pass (formal first, informal second) depends on correct `formalRelease` tagging; bad metadata can pick wrong config.
- Many fix flags imply fragile silicon-specific behavior; incorrect entry selection can cause subtle rendering/compute issues.

**Study notes**
- Cross-check feature-bit index definitions against the struct field ordering and any generator scripts.
- Inspect callers of `gcQueryFeatureDB` to confirm null-handling and fallback behavior when no DB entry exists.
- Verify whether duplicate ID tuples exist across formal/informal entries and how tie-breaking is intended.
