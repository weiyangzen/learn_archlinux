# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GDEF/GDEF.hh

Source group: `group-013987-3b3ff74ad5e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GDEF/GDEF.hh`

### Purpose
Defines HarfBuzz’s in-memory OpenType `GDEF` table model and core operations for:
- parsing/sanitizing table data from font blobs,
- querying glyph metadata (class, mark attachment, attachment points, ligature caret positions),
- subsetting/serializing `GDEF` (including variation data),
- lightweight acceleration/caching for shaping-time lookups.

### Important symbols and configuration
- `AttachPoint`, `AttachList`: attachment contour points per covered glyph; queried via `get_attach_points`.
- `CaretValueFormat1/2/3`, `CaretValue`: ligature caret location encodings.
  - Format 1: design-unit coordinate.
  - Format 2: contour point index lookup through `hb_font_t`.
  - Format 3: coordinate + `Device`/variation delta from `ItemVariationStore`.
- `LigGlyph`, `LigCaretList`: caret arrays for ligature glyphs, coverage-indexed.
- `MarkGlyphSetsFormat1`, `MarkGlyphSets`: mark filtering sets (coverage tables).
- `GDEFVersion1_2<Types>`: versioned header/body handling for v1.0/v1.2/v1.3 features and offset-size variants (`SmallTypes`, `MediumTypes`).
- `GDEF`: top-level API (`get_glyph_props`, `get_lig_carets`, mark-set coverage, var-store access, subsetting, sanitize).
- `GDEF::accelerator_t`: sanitized table handle + optional caches.
- Compile-time flags:
  - `HB_NO_BEYOND_64K`: disables major version 2 (`MediumTypes`) path.
  - `HB_NO_GDEF_CACHE`: disables mark-set digest + glyph props cache in accelerator.

### Dependencies
- HarfBuzz core types/infrastructure: `hb-font.hh`, `hb-cache.hh`, `hb-ot-var-common.hh`.
- OpenType helpers from surrounding OT code: `Coverage`, `ClassDef`, `Device`, `ItemVariationStore`, offset/array wrappers, serializer/sanitizer contexts, iterator/pipeline utilities (`hb_zip`, `hb_filter`, etc.).
- Variation machinery: `item_variations_t`, varidx remapping map (`layout_variation_idx_delta_map`).

### Integration role
- Serves as the canonical `GDEF` backend used during shaping to resolve:
  - glyph classification bits,
  - mark attachment filtering behavior,
  - ligature caret metrics for cursoring/editing behavior.
- Feeds lookup-props compatibility: explicit static assertions align `GDEF` glyph-prop bits with GSUB/GPOS `LookupFlag` semantics.
- Subsetting path is tightly integrated with global subset plans (`glyphset_gsub`, `glyph_map`, axis pinning/instancing state).
- Variation integration is `GDEF`-specific for caret/device adjustments and var-store persistence during subset/instantiation.

### Risks and edge cases
- Version-sensitive optional fields (`markGlyphSetsDef`, `varStore`) require correct minor-version gating; incorrect downgrade/upgrade would break consumers.
- Subsetting logic intentionally serializes varStore late and uses snapshot/revert/repack; ordering assumptions are fragile but documented by issue reference.
- CaretValue format dispatch defaults to zero/true on unknown format in some paths; malformed fonts may degrade behavior silently after sanitize pass.
- Mark filtering set indices can be invalid in lookups; `sanitize_lookup_props` clears invalid flag only when cache support is enabled.
- Variation remap after instantiation maps missing rows to `HB_OT_LAYOUT_NO_VARIATIONS_INDEX`; correctness depends on upstream map completeness and zero-delta interpretation.

### Study notes
- Start from `GDEF::get_glyph_props` and `accelerator_t::get_glyph_props` to understand shaping hot path and caching.
- Then trace `GDEFVersion1_2::subset` for real complexity: version negotiation, var-store handling, and serializer snapshots.
- For variation behavior, focus on `CaretValueFormat3` + `remap_varidx_after_instantiation`.
- Sanitization pattern (`sanitize` + `hb_barrier` + version switch) is a reusable HarfBuzz idiom worth noting across OT tables.

