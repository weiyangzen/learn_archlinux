# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Var/VARC/coord-setter.hh

Source group: `group-013990-46532492248d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Var/VARC/VARC.cc`

**Purpose**
- Implements runtime traversal/rendering/extents resolution for OpenType `VARC` (variable composite glyphs).
- Parses per-component records, applies conditionals/axis overrides/variation deltas/transforms, and recursively resolves component glyph paths.

**Important symbols/configuration**
- `hb_transforming_pen_context_t` + `hb_transforming_pen_*` callbacks: adapter layer that applies a transform before forwarding draw ops.
- Lazy singleton draw funcs: `hb_transforming_pen_funcs_lazy_loader_t`, `hb_transforming_pen_get_funcs()`.
- `VarComponent::get_path_at(...)`: core parser/executor for one component record.
- `VARC::get_path_at(...)`: recursion entry for one glyph; fallback to `glyf/cff2/cff1` when glyph not covered by VARC.
- Guard/config macros: `HB_NO_VAR_COMPOSITES`, `HB_NO_DRAW`, `HB_NO_CFF`.
- Safety/control knobs: `c.depth_left`, `c.edges_left`, `hb_decycler_node_t`, `HB_VAR_COMPOSITE_MAX_AXES`.

**Dependencies**
- Draw/path APIs: `hb-draw.hh`.
- Layout/variation data: `hb-ot-layout-common.hh`, `...gdef-table.hh`, `MultiItemVariationStore`.
- Outline backends: `glyf`, `cff2`, `cff1`.
- VARC table structures from `VARC.hh` (`coverage`, `glyphRecords`, `conditionList`, `axisIndicesList`, `varStore`).

**Integration role**
- Sits between VARC table bytes and glyph outline/extents consumers.
- Reuses a scalar cache for variation deltas; propagates parent cache when coordinate set is unchanged.
- Applies accumulated transforms down recursion and emits final leaf outlines through draw session callbacks.

**Risks**
- Binary parsing is manual; many bounds checks exist, but malformed flags/records still rely on strict correctness of control flow.
- Recursion/graph traversal can be complex; mitigated by depth/edge limits and decycler, but pathological fonts may still degrade performance.
- Axis override path can allocate/copy when coords exceed static assumptions; noted as explicitly “expensive”.
- Transform variation ordering depends on flag-driven component sequencing; any mismatch with spec would corrupt transform application.

**Study notes**
- Track lifecycle: `VARC::get_path_at` -> `VarCompositeGlyph::get_path_at` loop -> `VarComponent::get_path_at` parse/apply/recurse.
- Follow `PROCESS_TRANSFORM_COMPONENTS` macro expansion to understand packed transform field ordering.
- Observe two execution modes: draw mode (`draw_session`) and extents mode (`extents`) share recursion but differ leaf handling.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Var/VARC/VARC.hh`

**Purpose**
- Declares VARC table model, traversal API, parsing/sanitization contracts, and accelerator used by higher HarfBuzz layers.

**Important symbols/configuration**
- `hb_varc_scratch_t`: reusable working buffers (`axisIndices`, `axisValues`, `glyf_scratch`).
- `hb_varc_context_t`: traversal context (`font`, draw/extents target, decycler, depth/edge budgets, scratch).
- `VarComponent::flags_t`: bitfield for optional fields (axes, variations, transforms, condition, 24-bit gid, reserved bits).
- `VarCompositeGlyph::get_path_at(...)`: component iteration loop over record bytes.
- `VARC` table fields: `version`, `coverage`, `varStore`, `conditionList`, `axisIndicesList`, `glyphRecords`.
- `VARC::accelerator_t`: owns sanitized table blob + lock-free scratch reuse via `hb_atomic_t`.

**Dependencies**
- Core HB primitives: decycler, geometry, layout common, glyf/cff backends.
- `coord-setter.hh` for axis override mutation handling.
- Sanitization and offset wrappers (`Offset32To<>`, `hb_blob_ptr_t`, etc.).

**Integration role**
- Defines the public-ish entry points used by font shaping/rendering internals:
  - `get_path(...)` for outline emission.
  - `get_extents(...)` for bounds.
- `accelerator_t` bridges face-level table access and per-call traversal with scratch pooling.

**Risks**
- Scratch reuse is concurrency-sensitive; code uses atomic compare-exchange and fallback free, but behavior relies on correct memory-order semantics in HB atomics.
- `has_data()` uses `version.major != 0`; assumes sanitize/version checks happened before functional use.
- API returns `true` in some allocation-failure paths (`unlikely(!scratch) return true`), which may intentionally fail-open but can obscure hard failures.

**Study notes**
- Start from `accelerator_t::get_path/get_extents` to understand call-site contract and caching.
- Compare `sanitize()` required fields against parser usage in `.cc` to verify all consumed structures are covered.

---

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Var/VARC/coord-setter.hh`

**Purpose**
- Provides a small utility to mutate a coordinate array with minimal allocations when applying component axis overrides.

**Important symbols/configuration**
- `coord_setter_t`:
  - Constructor copies incoming coords to inline buffer when small; otherwise uses dynamic vector.
  - `operator[](idx)` auto-expands with zero-fill and returns mutable slot.
  - Hard cap guard: if `idx >= HB_VAR_COMPOSITE_MAX_AXES`, returns `Crap(int)` sentinel reference.
  - `get_coords()` returns either inline array view or dynamic array view.
- Inline capacity: `static_coords[sizeof(void*) * 8]` (pointer-size dependent).

**Dependencies**
- Only `hb.hh` base utilities/macros/types (`hb_array_t`, `hb_vector_t`, `ARRAY_LENGTH`, `unlikely`, `hb_memcpy`, `Crap`).

**Integration role**
- Used by `VarComponent::get_path_at` to apply axis overrides safely and cheaply before recursive component resolution.

**Risks**
- Returning `Crap(int)` on overflow hides invalid-axis writes rather than surfacing explicit error.
- Inline capacity tied to pointer size can vary across architectures, affecting allocation behavior/perf.
- Zero-extension semantics are implicit; correctness assumes unspecified intermediate axes should default to `0`.

**Study notes**
- Read alongside `.cc` usage (`coord_setter[axisIndices[i]] = roundf(axisValues[i])`) to understand why mutable sparse growth is needed.
- Verify `HB_VAR_COMPOSITE_MAX_AXES` definition elsewhere for practical bounds and perf implications.

