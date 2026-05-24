# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff2-to-cff1.cc

Source group: `group-013976-7c40d39cb13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-sanitize.hh`
- **Purpose:** Core memory-safety validator for mmap-backed font blobs; enforces “safe-to-use” contracts before table methods run.
- **Important symbols/config:** `hb_sanitize_context_t`, `sanitize_blob<T>()`, `reference_table<T>()`, `check_range/check_point/check_struct`, recursion and op-budget guards; tunables: `HB_SANITIZE_MAX_EDITS`, `HB_SANITIZE_MAX_OPS_*`, `HB_SANITIZE_MAX_SUBTABLES`.
- **Dependencies/integration:** Uses `hb_blob_t`, face table loading, dispatch framework; called on table load paths to return immutable sanitized blobs or empty blob fallback.
- **Risks:** Budget/limit tuning can cause false rejects on complex/broken fonts; `lazy_some_gpos` and per-table strategy implies behavior depends on downstream method assumptions.
- **Study notes:** Key design tradeoff is O(1)/lazy validation vs up-front full validation; understand `set_object/reset_object` scoping and RAII helper `hb_sanitize_with_object_t`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-script-list.h`
- **Purpose:** Canonical `hb_script_t` enum mapping script constants to ISO 15924 tags.
- **Important symbols/config:** Large `typedef enum hb_script_t`; sentinel values `HB_SCRIPT_INVALID`, `_HB_SCRIPT_MAX_VALUE*` for safe tag storage.
- **Dependencies/integration:** Intended inclusion inside `hb-common.h`; extracted for easier downstream sync (notably FreeType).
- **Risks:** ABI/API stability pressure; adding/removing/reordering enum members must preserve compatibility expectations.
- **Study notes:** “Since” comments show HarfBuzz release timeline and Unicode version alignment.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-serialize.hh`
- **Purpose:** Generic serializer/packer for building OpenType/CFF structures with deferred offset resolution and dedup/repacking.
- **Important symbols/config:** `hb_serialize_context_t`, `object_t`, `link_t`, `push/pop_pack`, `add_link`, `resolve_links`, `start_zerocopy`, error flags (`HB_SERIALIZE_ERROR_*`), virtual links for ordering constraints.
- **Dependencies/integration:** Uses `hb_vector_t`, `hb_hashmap_t`, pool allocator, subset serialization bridge types; central in subsetting/output-table construction.
- **Risks:** Offset overflow, out-of-room, stale-object invalidation, subtle ordering bugs from virtual links/repack logic.
- **Study notes:** Understand dual-ended buffer (`head`/`tail`) model and how dedup + repack cooperates with link fixups.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-set-digest.hh`
- **Purpose:** Tiny approximate membership/intersection filter for fast glyph-coverage rejection.
- **Important symbols/config:** `hb_set_digest_t`, three bit masks with shifts `{4,0,6}`, `add`, `add_range`, `may_have`, `may_intersect`.
- **Dependencies/integration:** Used around lookup/subtable coverage checks to skip expensive shaping work.
- **Risks:** False positives by design; efficacy degrades on highly dispersed coverage.
- **Study notes:** It is not a full Bloom filter implementation but a specialized fixed-cost heuristic.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-set.cc`
- **Purpose:** C API implementation wrapper for set operations/lifecycle.
- **Important symbols/config:** Constructors/destructors, refcount/user-data APIs, full operation surface (`add/del/range/union/intersect/...`), iteration helpers (`next`, `next_range`, `next_many`).
- **Dependencies/integration:** Delegates behavior to C++ `hb_set_t` in `hb-set.hh`; exposed through public HarfBuzz ABI.
- **Risks:** Empty singleton and immutability behavior must remain consistent; API wrappers should mirror backend semantics exactly.
- **Study notes:** Good entry point for public API behavior; actual algorithmic behavior is in `hb-set.hh` backing structures.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-set.h`
- **Purpose:** Public header for `hb_set_t` API.
- **Important symbols/config:** `HB_SET_VALUE_INVALID`, opaque `hb_set_t`, full exported function declarations.
- **Dependencies/integration:** Depends on `hb-common.h`; included via `hb.h`.
- **Risks:** ABI contract surface; signature/semantic changes are high impact.
- **Study notes:** Documents iteration protocol using `HB_SET_VALUE_INVALID` sentinels.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-set.hh`
- **Purpose:** C++ implementation scaffolding for sparse/invertible set behavior used by `hb_set_t`.
- **Important symbols/config:** Template `hb_sparseset_t<impl_t>`, concrete `hb_set_t : hb_sparseset_t<hb_bit_set_invertible_t>`, iterator/sink/predicate interfaces.
- **Dependencies/integration:** Built atop `hb_bit_set_invertible_t`; wired to C API in `hb-set.cc`.
- **Risks:** Template-heavy forwarding can hide backend error propagation issues.
- **Study notes:** Most methods are thin pass-throughs; focus on backend `hb_bit_set_invertible_t` for complexity/perf details.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shape-plan.cc`
- **Purpose:** Builds, caches, and executes shaping plans keyed by face + segment props + features + coords + shaper.
- **Important symbols/config:** `hb_shape_plan_key_t::init/equal`, `hb_shape_plan_create*`, cache insertion via atomic `cmpexch`, `_hb_shape_plan_execute_internal`.
- **Dependencies/integration:** Depends on face/font/buffer/shaper layers and OT shape plan internals.
- **Risks:** Feature normalization block appears to write `features[0]` in loop (likely subtle bug/quirk); cache race handled with retry but requires careful lifetime discipline (`face_unsafe` is non-owning).
- **Study notes:** Key matching intentionally treats global feature ranges specially; shaper selection macro-expands over `hb-shaper-list.hh`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shape-plan.h`
- **Purpose:** Public API declarations for shaping-plan creation, caching, execution, and metadata.
- **Important symbols/config:** `hb_shape_plan_t` opaque type and `create/create2/create_cached*`, `execute`, `get_shaper`.
- **Dependencies/integration:** Public-facing bridge over `hb-shape-plan.cc`.
- **Risks:** API consumers may misuse cached plans across incompatible face/props contexts.
- **Study notes:** `create2`/`create_cached2` add variable-font coordinates to plan keying.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shape-plan.hh`
- **Purpose:** Internal shape-plan/key struct definitions.
- **Important symbols/config:** `hb_shape_plan_key_t` fields (`props`, `user_features`, OT key, shaper fn/name), `hb_shape_plan_t` with `face_unsafe` and optional OT plan.
- **Dependencies/integration:** Consumed by shaping and shaper dispatch internals.
- **Risks:** Non-owning face pointer requires external immutability/lifetime guarantees.
- **Study notes:** `key.fini()` frees copied feature arrays; copy-vs-borrow mode in `init()` is important.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shape.cc`
- **Purpose:** Top-level shaping entrypoints, shaper list exposure, and experimental justify API.
- **Important symbols/config:** `hb_shape_full`, `hb_shape`, `hb_shape_list_shapers`, optional `hb_shape_justify`.
- **Dependencies/integration:** Uses buffer lifecycle (`enter/leave`), cached shape plans, verification mode (`HB_BUFFER_FLAG_VERIFY`), var-axis APIs for justify.
- **Risks:** `hb_shape_justify` mutates font variation state and reshapes repeatedly; failure paths must preserve buffer/font consistency.
- **Study notes:** Default shaping path is thin: build plan -> execute -> optional verify.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shape.h`
- **Purpose:** Public declarations for shaping APIs.
- **Important symbols/config:** `hb_shape`, `hb_shape_full`, experimental `hb_shape_justify`, `hb_shape_list_shapers`.
- **Dependencies/integration:** Public ABI entry to shaping pipeline.
- **Risks:** Experimental API stability for justify.
- **Study notes:** `hb_shape` is convenience wrapper over `hb_shape_full(..., nullptr shaper_list)`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shaper-impl.hh`
- **Purpose:** Internal include aggregator for shaper implementations.
- **Important symbols/config:** No logic; just pulls `hb-shaper`, face/font/plan/buffer internals together.
- **Dependencies/integration:** Shared precompiled context for backend shaper modules.
- **Risks:** None substantial; mostly build/include hygiene.
- **Study notes:** Acts as a stable include point for shaper modules.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shaper-list.hh`
- **Purpose:** Ordered macro list of enabled shapers.
- **Important symbols/config:** `HB_SHAPER_IMPLEMENT(...)` entries gated by compile flags; order ends with `fallback`.
- **Dependencies/integration:** Included multiple times with different macro definitions to generate declarations, enums, dispatch tables.
- **Risks:** Ordering directly affects shaper preference; conditional compilation can change behavior across builds.
- **Study notes:** `ot` is main default shaper; `fallback` intentionally last.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shaper.cc`
- **Purpose:** Builds runtime shaper table and optional environment-based reordering.
- **Important symbols/config:** `_hb_all_shapers`, lazy loader `static_shapers`, env var `HB_SHAPER_LIST`, `_hb_shapers_get()`.
- **Dependencies/integration:** Feeds shaper ordering to shape-plan selection and `hb_shape_list_shapers`.
- **Risks:** Env parsing is permissive; unknown names ignored, duplicates can reorder unexpectedly.
- **Study notes:** No env var means compile-time default order from `hb-shaper-list.hh`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-shaper.hh`
- **Purpose:** Internal shaper interface, declarations, order enum, and per-object lazy shaper-data framework.
- **Important symbols/config:** `hb_shape_func_t`, `hb_shaper_entry_t`, `HB_SHAPER_DATA_*` macros, `hb_shaper_object_dataset_t`.
- **Dependencies/integration:** Connects shaper backends with per-face/font lazy data caches.
- **Risks:** Macro metaprogramming complexity; order enum and generated types must stay aligned.
- **Study notes:** This is the metaprogramming core behind “multiple shaper backends, one API”.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-static.cc`
- **Purpose:** Central static definitions/null objects and selected `hb_face_t` loader methods.
- **Important symbols/config:** Null/crap pools, `DEFINE_NULL_NAMESPACE_BYTES(...)`, `hb_face_t::load_num_glyphs/load_upem`, `load_num_glyphs_from_loca/maxp`.
- **Dependencies/integration:** Ties many table modules for static initialization and fallback null objects.
- **Risks:** Glyph count heuristics differ by table availability; `HB_NO_BEYOND_64K` changes behavior.
- **Study notes:** `max(loca,maxp)` strategy improves robustness against malformed single source.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-string-array.hh`
- **Purpose:** Macro template for building compact static string pools with offset index arrays.
- **Important symbols/config:** Requires `HB_STRING_ARRAY_NAME`/`HB_STRING_ARRAY_LIST`; emits pool union, offset table, and accessor returning `hb_bytes_t`.
- **Dependencies/integration:** Used by generated/static message/string tables.
- **Risks:** Heavy macro magic, `__LINE__`-based naming, include-order sensitivity.
- **Study notes:** Avoids individual string symbol overhead in shared objects.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-style.cc`
- **Purpose:** Resolves style values (italic/opsz/slant/width/weight) from font variations and fallback tables.
- **Important symbols/config:** `hb_style_get_value`, conversions `_hb_angle_to_ratio/_hb_ratio_to_angle`.
- **Dependencies/integration:** Uses var-axis APIs (`fvar/avar`), `STAT`, `OS/2`, `head`, `post`, and font runtime fields (`ptem`, `slant`).
- **Risks:** Multiple fallback layers can produce surprising values across fonts; slant composition with runtime `font->slant` can be non-intuitive.
- **Study notes:** Resolution order is axis override -> optical ptem special-case -> STAT -> table polyfills/defaults.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-style.h`
- **Purpose:** Public style tag enum and API declaration.
- **Important symbols/config:** `hb_style_tag_t` tags (`ital`, `opsz`, `slnt`, `Slnt`, `wdth`, `wght`), `hb_style_get_value`.
- **Dependencies/integration:** Public API on top of `hb-style.cc`.
- **Risks:** Semantic expectations (angle vs ratio) must be clear to callers.
- **Study notes:** `HB_STYLE_TAG_SLANT_RATIO` is a HarfBuzz-specific convenience mapping.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-accelerator.hh`
- **Purpose:** Shared cached data for subsetting runs (unicode/gid maps, table cache, CFF accelerators).
- **Important symbols/config:** `hb_subset_accelerator_t`, `create/destroy`, `sanitized_table_cache` + mutex, `unicode_to_gid`, `gid_to_unicodes`, lazy CFF accelerators.
- **Dependencies/integration:** Attached via user-data key on face/plan contexts to avoid recomputation across subset operations.
- **Risks:** Cache coherence and thread safety rely on correct lock/use patterns; in-error checks aggregate multiple containers.
- **Study notes:** Precomputes reverse mapping (`gid_to_unicodes`) eagerly from `unicode_to_gid`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff-common.cc`
- **Purpose:** Shared CFF subsetting logic for FDSelect planning and serialization.
- **Important symbols/config:** `hb_plan_subset_cff_fdselect`, `hb_serialize_cff_fdselect`, format decision (3/4, optionally 0 disabled).
- **Dependencies/integration:** Used by CFF1/CFF2 subset pipelines with serializer context.
- **Risks:** Format compatibility constraints (`format 4` source requirement) and fdmap correctness are critical.
- **Study notes:** Explicitly mirrors fonttools behavior choice (format-0 disabled) for compatibility.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff-common.hh`
- **Purpose:** Large shared toolkit for CFF subsetting: encoding helpers, parsed charstring models, flattening, closure/remap, and serialization adapters.
- **Important symbols/config:** `str_encoder_t`, dict op serializers, `subr_flattener_t`, `parsed_cs_str_t`, `subr_subsetter_t`, `subr_remap_t`, `cff_subset_accelerator_t`.
- **Dependencies/integration:** Central engine used by CFF1/CFF2 subset implementations and accelerator reuse.
- **Risks:** Complex state machines (hint dropping, recursive subr parsing, remap biases) are bug-prone; memory ownership of parsed blobs must remain valid.
- **Study notes:** Two major modes: desubroutinize (flatten) vs keep subrs with closure/remap; accelerator path reuses parsed data for speed.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff1.cc`
- **Purpose:** CFF1 subsetting planner + serializer implementation.
- **Important symbols/config:** `cff1_subset_plan`, SID remapping (`remap_sid_t`), charset/encoding planning, `cff1_subr_subsetter_t`, top/private/font dict serializers.
- **Dependencies/integration:** Uses common CFF subset utilities, CFF1 table types, HarfBuzz subset plan/context, serializer.
- **Risks:** Many interdependent remaps (gid, sid, fd, subr); correctness depends on preserving notdef, CID/non-CID branching, and offset/link consistency.
- **Study notes:** Supports hint dropping and optional desubroutinization; includes IFTB-oriented charstring ordering/offset-size handling.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff2-to-cff1.cc`
- **Purpose:** Build-system placeholder translation unit; real conversion logic lives elsewhere.
- **Important symbols/config:** Just includes `hb-subset-cff2-to-cff1.hh` under `HB_NO_SUBSET_CFF` guard.
- **Dependencies/integration:** Ensures symbol organization/compilation unit presence.
- **Risks:** None functionally; easy to misread as missing implementation.
- **Study notes:** Comments explicitly state implementation is in `hb-subset-cff2.cc`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-subset-cff2-to-cff1.hh`
- **Purpose:** Interface/types for converting instantiated CFF2 output into CFF1 during subsetting.
- **Important symbols/config:** `cff1_subset_plan_from_cff2_t`, `CFF1_DEFAULT_FONT_NAME`, `cff1_from_cff2_top_dict_op_serializer_t`, `serialize_cff2_to_cff1(...)`.
- **Dependencies/integration:** Bridges CFF2 subset plan/data with CFF1 serializers and common CFF subset utilities.
- **Risks:** Conversion requires strict structural additions (ROS, FDArray/FDSelect, endchar, charset); divergence from comments/implementation can regress OTS/rendering.
- **Study notes:** Header documents current feature coverage and planned enhancements; useful roadmap for ongoing converter work.

