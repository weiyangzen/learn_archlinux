# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-opbd-table.hh

Source group: `group-013959-946b78871e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/failing-alloc.c`
- **Purpose**: Test helper allocator that randomly fails allocations to exercise HarfBuzz OOM/error paths.
- **Important symbols/config**: `alloc_state`, `fastrand()`, and malloc hooks `hb_malloc_impl`, `hb_calloc_impl`, `hb_realloc_impl`, `hb_free_impl`; failure probability is `1/16` (`fastrand() % 16 == 0`).
- **Dependencies**: `stdlib.h`, `stdio.h`; relies on HarfBuzz expecting these replacement symbols.
- **Integration role**: Swapped in during fuzzing/testing builds, not normal production allocator.
- **Risks**: Global `alloc_state` is non-thread-safe and deterministic unless seeded externally; could hide or skew concurrency-related behavior.
- **Study notes**: `no_sanitize("integer")` intentionally suppresses overflow checks in RNG step.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/harfbuzz-subset.cc`
- **Purpose**: Unity translation unit for HarfBuzz subset-enabled build.
- **Important symbols/config**: No functions defined directly; behavior comes from aggregated `#include "...cc"` sources, especially `hb-subset-*` and shaping/core modules.
- **Dependencies**: Pulls in core shaping, OT logic, VARC, graph utilities, and all subset planners/serializers.
- **Integration role**: Build-system convenience for producing subset-capable library/object with one compile unit.
- **Risks**: ODR/compile-time cost sensitivity; include order can subtly affect static initialization/macros.
- **Study notes**: Presence of both shaping and subset code means subset pipeline depends on broad core internals.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/harfbuzz-world.cc`
- **Purpose**: “Full world” unity build unit with feature-gated optional backends.
- **Important symbols/config**: Compile-time flags `HB_HAS_*`, `HB_FEATURES_H`, backend `HAVE_*` defines (CoreText, DirectWrite, FreeType, etc.).
- **Dependencies**: Core modules + optional integration modules (`hb-ft.cc`, `hb-icu.cc`, `hb-wasm-*`, vector/raster/gpu, subset).
- **Integration role**: Produces a configurable “all-in” library binary based on platform/features.
- **Risks**: Conditional duplicate includes (`hb-static.cc` repeated under feature blocks) rely on internals being idempotent/safe.
- **Study notes**: Good map of platform surface area and which feature macro unlocks which subsystem.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/harfbuzz.cc`
- **Purpose**: Single unity build with many platform modules unconditionally included.
- **Important symbols/config**: Aggregates core + CoreText + DirectWrite + FT + GDI + GLib + Graphite + Uniscribe + WASM.
- **Dependencies**: Assumes build environment/macro guards inside included files handle unsupported platforms.
- **Integration role**: Alternative monolithic build target versus feature-gated `harfbuzz-world.cc`.
- **Risks**: Larger compile surface; potential dead code or platform guard drift if internal guards regress.
- **Study notes**: Useful to compare with `harfbuzz-world.cc` for packaging strategies.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-ankr-table.hh`
- **Purpose**: Parser/accessor for AAT `ankr` (anchor point) table.
- **Important symbols/config**: `AAT::Anchor`, `GlyphAnchors`, `AAT::ankr::get_anchor`, `HB_AAT_TAG_ankr`.
- **Dependencies**: `hb-aat-layout-common.hh` and shared OT offset/lookup templates.
- **Integration role**: Used by kerning/mark-attachment logic (notably `kerx` format 4 anchor actions).
- **Risks**: `get_anchor()` uses glyph+index lookup; malformed fonts rely on sanitize path to prevent OOB.
- **Study notes**: `version == 0` enforced during sanitize.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-bsln-table.hh`
- **Purpose**: Structural/sanitize support for AAT `bsln` baseline table.
- **Important symbols/config**: Format-specific structs 0..3 with either deltas or control-point models; `defaultBaseline < 32`.
- **Dependencies**: `hb-aat-layout-common.hh`.
- **Integration role**: Currently mostly parse/sanitize coverage; not actively used in shaping path in shown code.
- **Risks**: Unknown format defaults to `true` sanitize (forward compatibility, but may hide unsupported semantics).
- **Study notes**: Includes lookup-mapped per-glyph baseline variants (formats 1/3).

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-common.hh`
- **Purpose**: Core AAT shaping infrastructure: apply context, lookup formats, state-machine framework.
- **Important symbols/config**: `hb_aat_apply_context_t`, `Lookup<...>` formats 0/2/4/6/8/10, `StateTable`, `StateTableDriver`, `DELETED_GLYPH`.
- **Dependencies**: AAT map/layout headers, OT common/GDEF, cache and bitset utilities.
- **Integration role**: Shared engine behind `morx/mort`, `kerx`, and related AAT table interpreters.
- **Risks**: Complex offset arithmetic + state transitions; heavily sanitize-guarded but high bug surface for malformed font inputs/perf pitfalls.
- **Study notes**: Significant optimization hooks (`buffer_glyph_set`, class cache, null-transition fast path, safe-to-break logic).

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-feat-table.hh`
- **Purpose**: Parser/query interface for AAT `feat` table (feature types/selectors and names).
- **Important symbols/config**: `SettingName`, `FeatureName`, `feat`; exclusivity flags (`Exclusive`, `NotDefault`, `IndexMask`).
- **Dependencies**: `hb-aat-layout-common.hh`.
- **Integration role**: Powers public feature enumeration APIs and mapping from requested features to selectors.
- **Risks**: Default-selector handling depends on exclusivity metadata; malformed flags could misreport defaults if sanitize bypassed.
- **Study notes**: Uses HarfBuzz iterator pipelines (`hb_map`, `hb_sink`) for compact extraction.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-just-table.hh`
- **Purpose**: Data model/sanitize support for AAT `just` justification table.
- **Important symbols/config**: Action record types (`DecompositionAction`, `ConditionalAddGlyphAction`, etc.), `JustificationCategory`, `JustificationHeader`.
- **Dependencies**: `hb-aat-layout-common.hh`, OT layout headers, and `hb-aat-layout-morx-table.hh` state machinery.
- **Integration role**: Primarily table parsing coverage; practical shaping usage appears limited in shown code.
- **Risks**: Variable-length action chain parsing (`actionLength`) is sensitive to malformed lengths.
- **Study notes**: Contains many spec fields not fully acted on (e.g., stretch action comment, kashida semantics elsewhere).

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-kerx-table.hh`
- **Purpose**: Full implementation of AAT `kerx` extended kerning table formats and application.
- **Important symbols/config**: `KerxSubTableFormat0/1/2/4/6`, `KerxTable<T>`, coverage flags (`Vertical`, `CrossStream`, `Backwards`, `Variation`), accelerators.
- **Dependencies**: `hb-kern.hh`, `ankr` table, common state/lookup framework, GPOS attachment types.
- **Integration role**: Main AAT positioning engine (`hb_aat_layout_position`) including pair/class/state-machine kerning and mark attachments.
- **Risks**: High complexity (direction reversals, tuple variation, cross-stream attach chains, runtime offset checks); correctness/perf sensitive.
- **Study notes**: Accelerator precomputes glyph sets per subtable to skip irrelevant passes quickly.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-morx-table.hh`
- **Purpose**: Implements AAT `morx`/`mort` glyph metamorphosis substitution chains.
- **Important symbols/config**: Subtable types (Rearrangement, Contextual, Ligature, Noncontextual, Insertion), `ChainSubtable`, `Chain`, `mortmorx` template, feature flag compilation.
- **Dependencies**: `hb-open-type.hh`, `hb-aat-layout-common.hh`, OT layout, AAT map.
- **Integration role**: Core AAT substitution path (`hb_aat_layout_substitute`) with chain-level accelerators and per-feature enable/disable flags.
- **Risks**: Stateful transformations with buffer mutation (including deletions/insertions) are fragile; strong reliance on sanitizer and max-ops bounds.
- **Study notes**: Includes blocklist hook for known-bad fonts; supports both obsolete and extended table encodings via `Types`.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-opbd-table.hh`
- **Purpose**: Parser/accessor for AAT `opbd` optical bounds.
- **Important symbols/config**: `opbdFormat0` (direct bounds), `opbdFormat1` (control-point-based bounds), `opbd::get_bounds`.
- **Dependencies**: `hb-aat-layout-common.hh`, `hb-open-type.hh`.
- **Integration role**: Provides glyph optical extents query support where available.
- **Risks**: Format 1 depends on contour point availability; may return partial/no bounds.
- **Study notes**: Version check requires major version 1; unknown format sanitize returns true (forward-compat pattern).

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout-trak-table.hh`
- **Purpose**: Implements AAT `trak` tracking table lookup/interpolation and application.
- **Important symbols/config**: `TrackTableEntry`, `TrackData`, `trak::get_tracking`, `HB_CORETEXT_DEFAULT_FONT_SIZE`.
- **Dependencies**: common AAT headers, OT layout, STAT table (`hb-ot-stat-table.hh`).
- **Integration role**: Adds per-grapheme advance adjustments after shaping (`hb_aat_layout_track`).
- **Risks**: Behavior gated by STAT presence (`HB_NO_STYLE` path returns 0); interpolation depends on potentially inconsistent size tables.
- **Study notes**: Handles malformed ascending order by swapping bounds before interpolation.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout.cc`
- **Purpose**: High-level AAT layout implementation and public API backing.
- **Important symbols/config**: `hb_aat_apply_context_t` ctor/dtor, large OT→AAT `feature_mappings[]`, APIs for substitution/positioning/tracking/feature queries.
- **Dependencies**: AAT table modules (`ankr/feat/kerx/morx/trak/...`), OT GDEF/GSUB tables, shape plan/buffer/font internals.
- **Integration role**: Orchestrates end-to-end AAT shaping stages and map compilation; entry point used by HarfBuzz shaping pipeline.
- **Risks**: Feature mapping table is static data-heavy and must stay consistent with Apple registry; blocklist heuristics are brittle by nature.
- **Study notes**: Explicit morx-before-mort fallback; deleted glyph cleanup is separate post-pass.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout.h`
- **Purpose**: Public C API declarations and enums for AAT layout features/selectors.
- **Important symbols/config**: `hb_aat_layout_feature_type_t`, `hb_aat_layout_feature_selector_t`, selector info struct, query APIs, `HB_AAT_LAYOUT_NO_SELECTOR_INDEX`.
- **Dependencies**: `hb.h`, `hb-ot.h`, include discipline via `HB_AAT_H_IN`.
- **Integration role**: Stable ABI surface for clients querying AAT capabilities and names.
- **Risks**: Very large enum space; compatibility expectations are strict once published.
- **Study notes**: Documents many deprecated selectors but preserves them for API continuity.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-layout.hh`
- **Purpose**: Internal AAT layout header tying public concepts to shaping internals.
- **Important symbols/config**: `hb_aat_feature_mapping_t`, internal function declarations (`compile_map`, `substitute`, `position`, `track`), default CoreText size constant.
- **Dependencies**: `hb.hh`, OT shaping internals, `hb-aat-ltag-table.hh`.
- **Integration role**: Internal contract between AAT table implementations and HarfBuzz shaping pipeline.
- **Risks**: Internal ABI only; changes require synchronized updates across multiple AAT source units.
- **Study notes**: Thin but central; mainly declarations and shared mapping struct.

