# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/types.hh

Source group: `group-013985-a3f375f3f412`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/types.hh`

### Purpose
Defines foundational type profiles for OpenType Layout internals in HarfBuzz, plus two fixed-size cache type aliases. It centralizes “width policy” (16-bit vs 24-bit style structures) so higher-level layout code can be templated over compact/extended table encodings.

### Important Symbols / Configuration
- `hb_ot_layout_mapping_cache_t = hb_cache_t<16, 8, 8>`
- `hb_ot_layout_binary_cache_t = hb_cache_t<14, 1, 8>`
- `static_assert(sizeof(...) == 512/256)` hard-checks ABI/layout size assumptions for cache objects.
- `OT::Layout::SmallTypes`
- `size = 2`
- `large_int = uint32_t`
- Uses 16-bit families: `HBUINT16`, `HBGlyphID16`, `Offset16`, `Offset16To`, `Array16Of`, `SortedArray16Of`.
- `OT::Layout::MediumTypes`
- `size = 3`
- `large_int = uint64_t`
- Uses 24-bit families: `HBUINT24`, `HBGlyphID24`, `Offset24`, `Offset24To`, `Array24Of`, `SortedArray24Of`.

### Dependencies
Relies on prior HarfBuzz core/OT type machinery:
- `hb_cache_t` template.
- Integer/glyph/offset wrapper types (`HBUINT16/24`, `HBGlyphID16/24`, `Offset16/24`).
- OT container templates (`Offset*To`, `Array*Of`, `SortedArray*Of`).

This header itself introduces no includes, so it depends on include-order guarantees from parent headers.

### Integration Role
Acts as a low-level adapter layer used by OT Layout code to write generic logic once and instantiate for different serialized field widths. This supports OpenType structures that may use 16-bit or 24-bit addressing/indexing while keeping API usage consistent via aliases.

### Risks
- Size assertions can fail on unexpected platform/compiler packing/alignment behavior, causing build breaks.
- Silent misuse risk if callers choose `SmallTypes` where 24-bit capacity is required (overflow/truncation concerns in related code paths).
- Include-order fragility: missing prerequisite type definitions will fail at compile time.
- 24-bit custom integer wrappers are nonstandard; correctness depends on wrapper semantics elsewhere.

### Study Notes
- This file is purely type-policy and compile-time guardrails; no runtime logic.
- `size` likely communicates serialized unit width to generic algorithms.
- To understand runtime impact, follow call sites that template on `SmallTypes`/`MediumTypes` in OT Layout lookup/subtable parsing and mapping logic.

