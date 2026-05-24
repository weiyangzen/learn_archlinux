# Research: sources/graphics/mesa/src/etnaviv/hwdb/eys3d/gc_feature_database.h

Source group: `group-020908-afb68249db3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/graphics/mesa/src/etnaviv/hwdb/eys3d/gc_feature_database.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/etnaviv/hwdb/eys3d/gc_feature_database.h)

- **Purpose**
  - Auto-generated Vivante/Etnaviv hardware feature database for specific chips (here: `vip9000nano-di+` variants).
  - Encodes both numeric capabilities (sizes/counts/limits) and hundreds of boolean feature/fix flags in one record type.

- **Important symbols/configuration**
  - `gcsFEATURE_DATABASE`: central struct containing:
    - Identity fields (`chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`).
    - Numeric capability fields (shader/USC/cache/NN/TP limits, SRAM sizes, stride/size bit-widths).
    - Large bitfield block (`:1`) for GPU/2D/VG/NN/VIP features and errata fixes.
  - `FEATURE_BIT_START 119` / `FEATURE_BIT_END 886`: indicates packed feature-bit span within the schema.
  - `static gcsFEATURE_DATABASE gChipInfo[]`:
    - Two entries for same product family with different `chipVersion`/`customerID` and capability toggles.
    - Example deltas include `VIP_SRAM_SIZE` (`0x100000` vs `0x40000`), some NN datapath lanes, and many late fix bits.
  - `gcQueryFeatureDB(...)`:
    - First pass: exact match requiring `formalRelease != 0`.
    - Second pass: fallback for non-formal entries, using masked version compare `chipVersion & 0xFFF0`.
    - Returns pointer to matched entry or `gcvNULL`.

- **Dependencies**
  - Relies on Vivante HAL typedefs/macros from elsewhere: `gctUINT32`, `gctINT`, `gcvNULL`.
  - No local includes in this header, so include ordering in consumers must provide those core types first.

- **Integration role**
  - Acts as runtime capability source for feature gating and workaround selection in the Etnaviv/Vivante stack.
  - Query function provides chip-to-feature resolution used by higher layers to decide supported paths and enabled fixes.

- **Risks**
  - Header defines `static` data + function: each translation unit gets its own private copy (safe linkage-wise, but can duplicate memory/code).
  - Very large auto-generated bitfield surface is brittle for manual diff/review; typo-prone identifiers (`ALGIN`, `CONFICT`, etc.) can complicate search/use.
  - Matching requires exact `customerID` and `ecoID`; unknown variants may fail lookup and return `NULL`.
  - Informal fallback version mask (`0xFFF0`) may over/under-match depending on vendor versioning semantics.

- **Study notes**
  - Treat this file as generated schema + data, not hand-maintained logic.
  - For debugging capability issues:
    - Confirm which `gChipInfo` entry is selected by `gcQueryFeatureDB`.
    - Compare relevant feature bits and numeric limits between close chip revisions.
  - If extending DB, validate both identity matching behavior and feature-bit ordering consistency with generator output.

