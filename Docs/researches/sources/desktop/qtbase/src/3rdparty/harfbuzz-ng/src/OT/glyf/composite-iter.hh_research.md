# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/glyf/composite-iter.hh

Source group: `group-013991-bd3607725da3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `CompositeGlyph.hh`
**Purpose**
- Implements parsing, iteration-facing behavior, transform logic, and recompilation support for `glyf` composite component records (`CompositeGlyphRecord`) and composite glyph payload handling (`CompositeGlyph`).

**Important symbols/config**
- `composite_glyph_flag_t`: TrueType composite flags (`ARG_1_AND_2_ARE_WORDS`, `ARGS_ARE_XY_VALUES`, scale flags, `USE_MY_METRICS`, overlap/hints, optional `GID_IS_24BIT` behind `HB_NO_BEYOND_64K`).
- `get_size()`: Computes variable record byte size from flags.
- `get_transformation()`, `transform_points()`, `translate()`, `transform()`: Apply component matrix/offset order; honors scaled vs unscaled offset semantics.
- `compile_with_point()`: Re-encodes component XY args, with int8→int16 widening when overflow occurs.
- `CompositeGlyph::compile_bytes_with_deltas()`: Rebuilds composite body using delta-adjusted component offsets and copies tail instructions.

**Dependencies**
- `hb-open-type.hh` data types/macros (`HBUINT16`, `HBINT16`, `hb_bytes_t`, alloc helpers).
- `composite-iter.hh` for safe record iteration.
- `GlyphHeader` layout assumptions and phantom-point convention (`+4` points).

**Integration role**
- Core bridge between geometric point recomputation and on-disk composite glyph serialization during subsetting/instancing.
- Supports hint dropping and overlap-flag mutation used by higher-level subset flags.

**Risks**
- Heavy pointer arithmetic/reinterpret-casts; correctness depends on strict bounds checks.
- `compile_bytes_with_deltas()` allocates `source_len * 2` pessimistically; memory overhead for large composites.
- Behavior divergence under compile-time flags (`HB_NO_BEYOND_64K`, optimization branches) can hide edge bugs.

**Study notes**
- Verify `scaled_offsets()` transform/translate order against OpenType composite semantics.
- Track all places that assume last 4 points are phantoms; this is critical to safe indexing.

---

## `Glyph.hh`
**Purpose**
- Unified glyph abstraction (`Glyph`) over simple/composite/empty glyphs, with shared APIs for hint stripping, overlap flags, point extraction (recursive), metric/header recomputation, and delta-based recompilation.

**Important symbols/config**
- `glyph_type_t` (`EMPTY`, `SIMPLE`, `COMPOSITE`) from `numberOfContours`.
- `PHANTOM_*` enum defines fixed phantom point slots.
- `get_points(...)`: Recursive resolver with cycle/depth/edge limits (`HB_MAX_NESTING_LEVEL`, `HB_MAX_GRAPH_EDGE_COUNT`), composite expansion, transforms, anchor attachment, `USE_MY_METRICS`, and optional gvar deltas.
- `compile_bytes_with_deltas()`: Top-level rebuild path; handles `.notdef` special case and pinned/default behavior.
- `compile_header_bytes()` + `update_mtx()`: Recompute bounds and hmtx/vmtx/head/maxp-related state in subset plan.

**Dependencies**
- `GlyphHeader.hh`, `SimpleGlyph.hh`, `CompositeGlyph.hh`.
- `glyf_accelerator_t`, `hb_subset_plan_t`, metric tables (`hmtx`/`vmtx`), variation tables (`gvar`/`GVAR`).
- scratch/decycler/cache types from HarfBuzz core.

**Integration role**
- Main execution engine for glyph geometry/materialization, used by subset pipeline and rendering/extents logic.
- Encodes HarfBuzz’s rasterizer-compat behaviors (phantoms, horizontal shift by LSB delta).

**Risks**
- High-complexity recursion/state sharing (`all_points`, `scratch.comp_points`, `points_with_deltas`) is fragile.
- Multiple special cases (`.notdef`, `phantom_only`, `pinned_at_default`, var/no-var) increase regression surface.
- Subtle metric shifts and rounding/clamping can affect layout consistency.

**Study notes**
- Follow one composite glyph through `get_points()` with/without var coords to understand point lifetimes and phantom propagation.
- Audit assumptions around `points_with_deltas` only being populated at depth 0 for composites.

---

## `GlyphHeader.hh`
**Purpose**
- Defines raw `glyf` glyph header struct and non-var extents calculation helper.

**Important symbols/config**
- Fields: `numberOfContours`, `xMin/yMin/xMax/yMax` (`DEFINE_SIZE_STATIC(10)`).
- `get_extents_without_var_scaled()`: Uses hmtx LSB override behavior for `x_bearing`, computes extents from min/max and applies font scaling.

**Dependencies**
- `hb-open-type.hh`, `hb_font_t`, metric accelerator accessors.

**Integration role**
- Lightweight, shared primitive used by `Glyph`, `SimpleGlyph`, `CompositeGlyph`, and accelerator code.

**Risks**
- Extents rely on undocumented rasterizer behavior comment; compatibility-sensitive.
- Assumes caller validated glyph data elsewhere.

**Study notes**
- Compare this extents path with var-coord path in `glyf_accelerator_t::get_extents_at()` to understand fallback conditions.

---

## `SimpleGlyph.hh`
**Purpose**
- Implements simple-glyph parsing, trimming, hint handling, point decode/encode, and recompilation after point deltas.

**Important symbols/config**
- `simple_glyph_flag_t`: TrueType point flags plus overlap and optional cubic flag.
- `trim_padding()`: FontTools-inspired scan to drop trailing padding safely.
- `get_contour_points()`: Decodes flags/repeats and delta-encoded X/Y streams into absolute contour points.
- `compile_bytes_with_deltas()`: Re-encodes point deltas, optionally strips instructions (`no_hinting`).
- `drop_hints()`, `drop_hints_bytes()`, `set_overlaps_flag()` mutate/derive serialized simple glyph regions.

**Dependencies**
- `GlyphHeader` structure offsets.
- HarfBuzz vector/bytes helpers (`hb_vector_t`, `hb_bytes_t`, `StructAtOffset`, alloc/memcpy).

**Integration role**
- Concrete simple-glyph codec used by `Glyph` for geometry extraction and subsetting output generation.

**Risks**
- Parsing is pointer/offset sensitive; malformed data handling depends on many local bounds checks.
- `set_overlaps_flag()` casts via `StructAtOffset<HBUINT16>` to access a byte slot; worth scrutiny for alignment/intent clarity.
- Rounding during recompilation may alter exact original encoding choices.

**Study notes**
- Map decode (`read_flags`/`read_points`) to encode (`encode_coord`/`encode_flag`) for round-trip expectations and losses.

---

## `SubsetGlyph.hh`
**Purpose**
- Per-glyph subsetting container: tracks source glyph, split output byte regions, compilation ownership, and final serialization behavior.

**Important symbols/config**
- Fields: `source_glyph`, `dest_start`, `dest_end`, `allocated`.
- `serialize()`: Writes glyph bytes, applies per-component GID remap, optional 24→16 lowering, optional hint drop and overlap flag set, and loca-dependent padding.
- `compile_bytes_with_deltas()`: Delegates to `Glyph::compile_bytes_with_deltas()`.
- `length()/padding()/padded_size()`: size accounting for loca format constraints.

**Dependencies**
- `Glyph`, `CompositeGlyphRecord`, subset plan mapping (`new_gid_for_old_gid`), serializer APIs.

**Integration role**
- Unit of work consumed by `glyf::serialize` and loca builder; central to tying transformed glyph bytes to output table layout.

**Risks**
- 24→16 lowering happens after loca length planning; code comments acknowledge inability to shrink offsets post-write and uses filler instructions workaround.
- Ownership/lifetime of allocated byte buffers requires strict `free_compiled_bytes()` discipline.

**Study notes**
- The TODO in `serialize()` marks a known architectural debt: lowering should move earlier (`_populate_subset_glyphs`) to keep loca exact.

---

## `composite-iter.hh`
**Purpose**
- Safe iterator template over variable-sized composite component records.

**Important symbols/config**
- `composite_iter_tmpl<CompositeGlyphRecord>` with `set_current()` range checks and `current_size` tracking.
- Iteration stops when `has_more()` flag is absent or range checks fail.

**Dependencies**
- `hb_iter_with_fallback_t`, `hb_bytes_t`, `StructAtOffset`.

**Integration role**
- Shared traversal primitive used by composite parsing/mutation code (`CompositeGlyph`, `Glyph`, `SubsetGlyph`).

**Risks**
- Depends on `CompositeGlyphRecord::get_size()` accuracy; incorrect size logic can desynchronize iteration.

**Study notes**
- Good example of defensive parsing pattern in HarfBuzz: minimal state, repeated explicit bounds checks.

---

## `glyf-helpers.hh`
**Purpose**
- Helper utilities for writing `loca` and updating `head` during glyf subsetting.

**Important symbols/config**
- `_write_loca(...)`: Fills loca offsets from glyph padded sizes and new→old gid ordering.
- `_add_head_and_set_loca_version(...)`: Clones `head`, sets `indexToLocFormat`, optionally updates bounds/flag bit 1 (`allXMinIsLsb`) when instancing.
- `_add_loca_and_head(...)`: Allocates/serializes loca blob (short or long) then installs `loca` and updated `head` tables.

**Dependencies**
- `hb-subset-plan.hh`, `loca.hh`, `head` table type, blob/memory APIs.

**Integration role**
- Final table bookkeeping step ensuring glyph byte stream and offset/index metadata remain coherent.

**Risks**
- Offset accumulation correctness is critical; mistakes corrupt all glyph addressing.
- Uses raw allocation and manual type-casting to `HBUINT16/32` buffers.

**Study notes**
- Check interaction between padded/unpadded sizes and short/long loca switch logic in `glyf::subset()`.

---

## `glyf.hh`
**Purpose**
- Top-level `glyf` table implementation: validation, subsetting orchestration, serialization, glyph access, extents/path APIs, and accelerator for runtime glyph operations.

**Important symbols/config**
- `glyf::has_valid_glyf_format()` gates `head.indexToLocFormat`/`glyphDataFormat`.
- `subset()`: builds optional instancing font, populates `SubsetGlyph`s, chooses short/long loca, serializes glyphs, writes `loca`+`head`.
- `glyf_accelerator_t`: caches table pointers/metrics/var accelerators; provides `glyph_for_gid`, `get_extents(_at)`, `get_path(_at)`, var-aware advance/v-origin.
- Scratch management via atomic cached scratch object (`acquire_scratch`/`release_scratch`).

**Dependencies**
- `head`, `hmtx`, `vmtx`, `gvar`/`GVAR`, draw/paint APIs, and all glyf_impl headers.
- Compile-time feature guards: `HB_NO_VAR`, `HB_NO_VERTICAL`, `HB_NO_BEYOND_64K`.

**Integration role**
- Central glue between font table IO, glyph geometry logic, variation application, drawing, and subsetting output assembly.

**Risks**
- Large conditional feature matrix; behavior differs substantially by build flags.
- Subsetting flow has several coupled steps (trim, compile deltas, serialize, loca/head update) where partial failure can leak complexity.
- Some comments note known edge handling gaps (e.g., format typo “unkown”, workaround paths).

**Study notes**
- Read `_populate_subset_glyphs()` together with `SubsetGlyph::serialize()` to understand where byte mutations happen pre/post loca decisions.

---

## `loca.hh`
**Purpose**
- Declares the `loca` table container (glyph offset index table) with minimal sanitize stub.

**Important symbols/config**
- `HB_OT_TAG_loca`, `UnsizedArrayOf<HBUINT8> dataZ`, `DEFINE_SIZE_MIN(0)`.

**Dependencies**
- `hb-open-type.hh`; used by `glyf` and `glyf_accelerator_t`.

**Integration role**
- Raw storage backing for glyph start/end offsets interpreted as short/long by `glyf_accelerator_t` and rewritten in subsetting.

**Risks**
- Sanitization deferred; correctness depends on runtime checks in consumers.

**Study notes**
- Actual semantics live in readers/writers (`glyf_accelerator_t::glyph_for_gid`, `glyf-helpers::_write_loca`), not this struct.

---

## `path-builder.hh`
**Purpose**
- Converts decoded contour points into draw commands (`move_to`, `line_to`, `quadratic_to`, `cubic_to`, `close_path`) with TrueType contour rules, including off-curve interpolation and optional cubic support.

**Important symbols/config**
- `path_builder_t` consumer interface for accelerator’s generic `get_points` pipeline.
- `optional_point_t` tracks pending on/off-curve control points.
- `consume_point()` and `contour_end()` implement contour state machine, including midpoint insertion for consecutive off-curve points.
- `HB_NO_CUBIC_GLYF` toggles cubic handling from `FLAG_CUBIC`.

**Dependencies**
- `hb_draw_session_t`, `hb_font_t` scaling (`em_fscalef_x/y`), `SimpleGlyph` flags.

**Integration role**
- Rendering adapter used by `glyf_accelerator_t::get_path(_at)`.

**Risks**
- Complex state transitions for mixed quadratic/cubic off-curve sequences; subtle bugs can distort outlines.
- Behavior is designed to match external rasterizers (FreeType/CoreText style), so compatibility changes are high risk.

**Study notes**
- Useful to test with contours starting off-curve and with repeated off-curve points to validate midpoint/cubic branch behavior.

