# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/COLR/colrv1-closure.hh

Source group: `group-013981-63228d640977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/COLR/COLR.hh`

**Purpose**
- Core HarfBuzz OpenType `COLR` table model and logic (v0 + v1): parsing/sanitization, glyph painting dispatch, extents calculation, closure collection, and subsetting/serialization.
- Defines nearly all COLRv1 paint graph node types and variation-aware wrappers.

**Important symbols / configuration**
- `HB_OT_TAG_COLR`: table tag.
- `hb_paint_context_t`: runtime paint execution context (font, palette, foreground, var instancer, recursion/decycle guards).
- `hb_colrv1_closure_context_t`: collects reachable glyph/layer/palette/variation indices from paint graphs.
- `Variable<T>` / `NoVariable<T>`: shared machinery for Var vs non-Var COLRv1 formats and var-index remapping during subset.
- Paint nodes: `Paint*` structs (formats 1..32), `ColorLine`, `ColorStop`, `CompositeMode`, transforms, gradients, glyph indirection nodes.
- `ClipBox`/`ClipList`: COLRv1 clip extents support (including variable clip boxes).
- `COLR`: table root with v0 (`BaseGlyphRecord` + `LayerRecord`) and v1 additions (`BaseGlyphList`, `LayerList`, `ClipList`, `varIdxMap`, `varStore`).
- `COLR::accelerator_t`: cached table access + scratch object reuse for paint bounds/extents.

**Dependencies**
- HarfBuzz core OT/serialization/sanitize infra: `hb-open-type.hh`, serialize/check APIs, offset wrappers, array/sorted-array helpers.
- Variation system: `hb-ot-var-common.hh`, `ItemVariationStore`, `DeltaSetIndexMap`, `ItemVarStoreInstancer`.
- Paint API backends: `hb-paint.hh`, plus bounded/extents helper contexts.
- CPAL palette table: `../CPAL/CPAL.hh`.
- Decycle/recursion protection: `hb-decycler.hh`, `HB_MAX_NESTING_LEVEL`, graph edge limit.

**Integration role**
- Sits between font binary data and renderer callbacks (`hb_paint_funcs_t`), mapping COLR semantics into backend drawing ops.
- Supports both runtime rendering (`paint_glyph`) and compile-time/font-tool flows (`closure_*`, `subset`, varstore/index-map rewriting).
- Provides clip/extents paths used when clients request color glyph bounds.

**Risks / sharp edges**
- Paint graph complexity: recursion and cyclic references are mitigated but still a high-complexity area.
- Variation remapping is intricate (`varStore`, `varIdxMap`, delta-set mapping); easy to break subset correctness if modified.
- `PaintComposite::subset` uses `ret |= ...` for two child serializations; success semantics should be reviewed carefully.
- Multiple format downgrade paths (Var -> non-Var when axes pinned) require strict consistency with spec and serializer state.
- Boundedness fallback path in painting is subtle (clip unknown -> bounded pass).

**Study notes**
- Trace flow in this order: `COLR::paint_glyph` -> `Paint::dispatch` -> individual `Paint*::paint_glyph`.
- For subsetting, follow: `COLR::closure_forV1` -> subset plan maps -> `subset_varstore` / `subset_delta_set_index_map` -> paint/node subset methods.
- Keep spec format IDs nearby; this file encodes them directly in `Paint` union dispatch.

---

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/COLR/colrv1-closure.hh`

**Purpose**
- Out-of-line implementations of `closurev1` methods for COLRv1 paint nodes.
- Defines how traversal collects transitive dependencies (glyphs, layers, variation index spans) from a paint graph.

**Important symbols / behavior**
- `PaintColrLayers::closurev1`: records layer index range, dispatches each referenced layer paint.
- `PaintGlyph::closurev1`: adds referenced glyph and descends into child paint.
- `PaintColrGlyph::closurev1`: resolves target glyph’s base paint record in `COLR` table and descends.
- Transform/geometry paint closures (`PaintTranslate/Scale/.../Skew...`): dispatch source paint then set `c->num_var_idxes` to expected var tuple width.
- `PaintComposite::closurev1`: traverses both `src` and `backdrop`.

**Dependencies**
- Includes `COLR.hh`; relies on `hb_colrv1_closure_context_t`, `Paint` dispatch, and table accessors from main header.
- Uses pointer-offset idiom `(this+offset)` common in HarfBuzz OT table structs.

**Integration role**
- Complements `COLR.hh` declarations; closure traversal here feeds subset planning in `COLR::closure_forV1`.
- Ensures subsetter knows exactly which glyphs/layers/palette/variation entries must be retained.

**Risks / sharp edges**
- Correctness depends on exact `num_var_idxes` counts per format; wrong counts silently corrupt variation index collection.
- Traversal order/coverage changes can cause missing resources in subset fonts.
- Recursive `PaintColrGlyph` chains rely on higher-level visited/recursion guards from closure context.

**Study notes**
- Compare each `closurev1` with corresponding `paint_glyph` and `subset` methods in `COLR.hh`; they should describe the same dependency surface.
- This file is small but critical for subset closure completeness, especially for variable transform formats.

