# Research: sources/graphics/mesa/src/etnaviv/hwdb/d-robotics/gc_feature_database.h

Source group: `group-020907-a57800d4a098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/etnaviv/hwdb/d-robotics/gc_feature_database.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/etnaviv/hwdb/d-robotics/gc_feature_database.h)

- **Purpose**
  - Auto-generated hardware capability database for Vivante/D-Robotics GPU/VIP variants.
  - Defines one large `gcsFEATURE_DATABASE` record with scalar hardware limits plus hundreds of 1-bit capability/fix flags.
  - Provides lookup helper `gcQueryFeatureDB(...)` to select the matching chip entry.

- **Important symbols / configuration**
  - `gcsFEATURE_DATABASE`: central schema. Includes:
    - Identity keys: `chipID`, `chipVersion`, `productID`, `ecoID`, `customerID`, `patchVersion`.
    - Numeric capability fields (shader/core/cache/NN/VIP sizing and limits).
    - Bitfield feature flags (`REG_*`, `*_FIX`, `NN_*`, `G2D_*`, etc.).
  - `FEATURE_BIT_START 114` / `FEATURE_BIT_END 852`: implicit bit-index range for feature-flag mapping.
  - `gChipInfo[]`: static table of chip entries; in this snippet contains one entry (`gc8000L_V2`) with many 3D flags enabled and most NN/VIP-specific flags disabled.
  - `gcQueryFeatureDB(...)`:
    - Pass 1: exact match + `formalRelease == 1`.
    - Pass 2: fallback for informal entries (`formalRelease == 0`) with relaxed version match `chipVersion & 0xFFF0`.
    - Returns `gcvNULL` if no match.

- **Dependencies**
  - Relies on external Vivante base types/macros: `gctUINT32`, `gctINT`, `gcvNULL`.
  - Pure header/static data; no external function calls beyond C language constructs.

- **Integration role**
  - Acts as a compile-time hardware DB used by driver/runtime code to gate behavior, workarounds, and feature exposure by chip identity.
  - Query API provides the per-chip feature record consumed by higher-level init/capability code.

- **Risks / maintenance concerns**
  - **Schema-order fragility**: designated comments imply strict positional initialization; regenerating tools and consumers must stay in lockstep.
  - **Bitfield portability**: C bitfield layout/packing is compiler/ABI-sensitive; safe only if used as logical fields, not serialized ABI.
  - **Header-static duplication**: `static` table/function in a header creates per-translation-unit copies; intentional but can increase binary size.
  - **Matching strictness**: requires exact `productID/ecoID/customerID`; missing variants may silently yield `gcvNULL`.
  - **Version-mask fallback**: informal matching on `0xFFF0` may over/under-match if revision semantics change.

- **Study notes**
  - This file is data-heavy and likely generated from an internal feature source; manual edits are high risk.
  - For behavior tracing, map driver feature checks back to corresponding `REG_*`/`*_FIX` flags here, then verify chip row values.
  - If adding chips, confirm both identity fields and `formalRelease` policy, since lookup precedence depends on them.

