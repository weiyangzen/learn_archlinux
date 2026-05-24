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
