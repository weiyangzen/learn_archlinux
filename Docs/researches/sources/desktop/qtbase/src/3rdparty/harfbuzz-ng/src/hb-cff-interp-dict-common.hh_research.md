# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-interp-dict-common.hh

Source group: `group-013961-4d8e9ef7b512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-verify.cc`
- **Purpose:** Optional post-shape verification (`#ifndef HB_NO_BUFFER_VERIFY`) for cluster monotonicity and safety flags (`UNSAFE_TO_BREAK`, `UNSAFE_TO_CONCAT`).
- **Important symbols/config:** `buffer_verify_monotone`, `buffer_verify_unsafe_to_break`, `buffer_verify_unsafe_to_concat`, `hb_buffer_t::verify`, `HB_BUFFER_FLAG_VERIFY`, `HB_BUFFER_FLAG_PRODUCE_UNSAFE_TO_CONCAT`.
- **Dependencies:** `hb-buffer.hh` internals, `hb_shape_full`, `hb_buffer_diff`, `hb_buffer_serialize_unicode`, buffer messaging callback path.
- **Integration role:** Runs after shaping to validate that split/reconcat shaping invariants hold; on failure, logs and can replace current buffer with reconstructed/debug output.
- **Risks:** Mutates the caller buffer on failure (for inspection); checks are skipped for non-monotone cluster levels; correctness depends on glyph cluster mapping between `buffer` and `text_buffer`.
- **Study notes:** The `unsafe_to_break` fragment-shaping condition should be reviewed carefully; behavior around `fragment->successful`/failure handling is subtle and easy to regress.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer.cc`
- **Purpose:** Core implementation of HarfBuzz buffer lifecycle, memory model, content mutation, text ingestion, normalization, diffing, and message hooks.
- **Important symbols/config:** `hb_buffer_t::enlarge/make_room_for/sync/move_to/merge_clusters/delete_glyph`, `hb_buffer_add_utf<>`, `hb_buffer_append`, `hb_buffer_diff`, `hb_buffer_set_message_func`.
- **Dependencies:** `hb-buffer.hh`, `hb-utf.hh`, object/user-data framework, Unicode callbacks, shaping pipeline expectations.
- **Integration role:** Central state machine between Unicode input and glyph output; nearly all shapers and integrations rely on these semantics.
- **Risks:** High invariant density (`idx/out_len/have_output/out_info==info`); aliasing between `info/out_info/pos` is performance-critical but fragile; incorrect `max_ops/max_len` accounting can silently mark `successful=false`.
- **Study notes:** Understand the “in-place vs out-buffer” optimization first; then trace `add_utf` pre/post-context handling and cluster merge behavior.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer.h`
- **Purpose:** Public C API/ABI contract for buffer types, flags, cluster levels, serialization, diffing, and tracing.
- **Important symbols/config:** `hb_glyph_info_t`, `hb_glyph_position_t`, `hb_segment_properties_t`, `hb_buffer_flags_t`, `hb_buffer_cluster_level_t`, `HB_BUFFER_CLUSTER_LEVEL_IS_*`, `hb_buffer_diff_flags_t`.
- **Dependencies:** Public HarfBuzz headers (`hb-common.h`, `hb-unicode.h`, `hb-font.h`), Cairo-independent API layer.
- **Integration role:** Client-facing shaping API surface used by engines/toolkits embedding HarfBuzz.
- **Risks:** Flag semantics are nuanced (`UNSAFE_TO_CONCAT` requires explicit production flag); cluster-level choice materially changes downstream line-breaking/editing behavior.
- **Study notes:** Treat this as semantic reference; implementation details live in `hb-buffer.cc`/`hb-buffer.hh`.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer.hh`
- **Purpose:** Internal C++ representation and fast-path methods for `hb_buffer_t`.
- **Important symbols/config:** struct fields (`info/out_info/pos`, `idx/len/out_len`, context arrays, scratch flags), methods for glyph movement/replacement, cluster merges, unsafe flag setting, allocation-var bit management.
- **Dependencies:** `hb.hh`, `hb-unicode.hh`, `hb-set-digest.hh`; internal macros (`HB_INTERNAL`, `HB_MARK_AS_FLAG_T`).
- **Integration role:** Performance-critical substrate used by shaping code paths and verification logic.
- **Risks:** Many operations assume strict ordering/state invariants; misuse of `_set_glyph_flags` ranges or cluster-level predicates can corrupt break/concat metadata.
- **Study notes:** Map method groups by responsibility: memory/layout, traversal/output cursoring, cluster policy, debug/messaging.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cache.hh`
- **Purpose:** Small lock-free fixed-size cache template for int→int mappings with optional atomic storage.
- **Important symbols/config:** `hb_cache_t<key_bits,value_bits,cache_bits,thread_safe>`, `item_t` type selection, `MAX_VALUE`, `get/set/set_unchecked`.
- **Dependencies:** `hb.hh` atomics/types.
- **Integration role:** Utility cache for cheap repeated lookups in hot shaping/font paths.
- **Risks:** Direct-mapped collision overwrite behavior; sentinel `-1` encoding and bit packing assumptions must stay consistent with template parameters.
- **Study notes:** Read as a packed-tag cache: high key bits index, low key bits are stored tag, lower value bits store result.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cairo-utils.cc`
- **Purpose:** Cairo paint helpers for COLR/image glyph rendering (linear/radial/sweep gradients, image blobs).
- **Important symbols/config:** `_hb_cairo_paint_glyph_image`, `_hb_cairo_get_color_stops`, `_hb_cairo_paint_linear_gradient`, `_hb_cairo_paint_radial_gradient`, `_hb_cairo_paint_sweep_gradient`.
- **Dependencies:** `HAVE_CAIRO`, optional `CAIRO_HAS_PNG_FUNCTIONS`, `hb-paint.hh`, Cairo mesh/gradient APIs, blob/map utilities.
- **Integration role:** Backend utility layer called by `hb-cairo.cc` paint callbacks.
- **Risks:** PNG branch sets both `width` and `height` from `get_width` in this snippet (height extraction should be rechecked); endian conversion mutates writable blob data on big-endian path.
- **Study notes:** Sweep gradients are approximated via mesh patches; color interpolation is premultiplied-alpha per COLR guidance.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cairo-utils.hh`
- **Purpose:** Internal Cairo utility declarations and paint-composite mode mapping.
- **Important symbols/config:** `hb_cairo_context_t`, `_hb_paint_composite_mode_to_cairo`, paint helper prototypes.
- **Dependencies:** `hb-cairo.h`, Cairo operator enums, HarfBuzz paint enums.
- **Integration role:** Shared interface between cairo backend core (`hb-cairo.cc`) and helper implementation.
- **Risks:** Composite mode defaults to `CAIRO_OPERATOR_CLEAR` for unknown modes; future enum additions require mapping updates.
- **Study notes:** `hb_cairo_context_t` bundles `scaled_font`, `cr`, and palette color cache for callback plumbing.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cairo.cc`
- **Purpose:** Full HarfBuzz↔Cairo integration: user font face callbacks, glyph rendering, color glyph painting, and buffer→cairo glyph conversion.
- **Important symbols/config:** lazy loaders for draw/paint funcs, `hb_cairo_init_scaled_font`, `hb_cairo_text_to_glyphs`, `hb_cairo_render_glyph`, optional `hb_cairo_render_color_glyph`, `hb_cairo_glyphs_from_buffer`.
- **Dependencies:** `HAVE_CAIRO`, optional color-glyph Cairo APIs, `hb-machinery.hh`, `hb-utf.hh`, internal cairo-utils.
- **Integration role:** Enables Cairo to delegate shaping/rendering to HarfBuzz while preserving Cairo API conventions.
- **Risks:** User-data ownership/lifetime on Cairo objects is complex; cluster conversion relies on strict monotone/asserted cluster deltas; scale-factor semantics are easy to misuse if caller mixes constructors.
- **Study notes:** Distinguish two construction paths: from `hb_font_t` vs from `hb_face_t` + init callback/scale factor.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cairo.h`
- **Purpose:** Public API for HarfBuzz/Cairo bridge.
- **Important symbols/config:** font-face constructors/getters, `hb_cairo_font_init_func_t`, scale-factor APIs, `hb_cairo_glyphs_from_buffer`.
- **Dependencies:** `hb.h` and `<cairo.h>`.
- **Integration role:** Consumer-facing entry points for applications/toolkits using Cairo rendering with HarfBuzz shaping.
- **Risks:** Caller must follow allocation/free contract for glyph/cluster arrays exactly; incorrect scale-factor usage gives incorrect positions.
- **Study notes:** Read together with `hb_cairo_glyphs_from_buffer` docs; it intentionally mirrors Cairo’s `text_to_glyphs` patterns.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-interp-common.hh`
- **Purpose:** Common CFF interpreter primitives: opcode constants, numeric type, byte-string cursor, generic stacks, and base interpreter scaffolding.
- **Important symbols/config:** `op_code_t` constants (`OpCode_*`), `number_t`, `byte_str_ref_t`, `cff_stack_t`, `arg_stack_t`, `opset_t`, `interpreter_t`.
- **Dependencies:** `OT` namespace types, `hb_ubytes_t`, serialization/context helpers.
- **Integration role:** Foundation layer reused by CFF dict and charstring interpreters.
- **Risks:** Cursor/error state is encoded in `hb_ubytes_t::backwards_length` (non-obvious); stack limits/errors are soft-state and must be checked consistently.
- **Study notes:** This file defines the low-level VM conventions; higher layers add semantics.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-interp-cs-common.hh`
- **Purpose:** Shared CharString interpreter framework: subr calls, hint bookkeeping, path operator execution, and generic path callback hooks.
- **Important symbols/config:** `cs_interp_env_t`, `biased_subrs_t`, `call_stack_t` (`kMaxCallLimit=10`), `cs_opset_t`, `path_procs_t`, `cs_interpreter_t`.
- **Dependencies:** `hb-cff-interp-common.hh`, CFF subr arrays, numeric argument stack.
- **Integration role:** Core execution engine for CFF/CFF2 charstring programs used in drawing/subsetting.
- **Risks:** Recursion depth capped at 10; malformed charstrings can trip hintmask sizing/arg count paths; safety depends on `HB_CFF_MAX_OPS` loop cap.
- **Study notes:** `path_procs_null_t` enables parse-only passes; `path_procs_t` provides geometric expansion from compact op args.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-interp-dict-common.hh`
- **Purpose:** CFF dictionary interpreter helpers, including BCD-real parsing and top-dict offset extraction.
- **Important symbols/config:** `dict_val_t`, `dict_values_t`, `top_dict_values_t` (`charStringsOffset`, `FDArrayOffset`), `dict_opset_t`, `top_dict_opset_t`, `dict_interpreter_t`.
- **Dependencies:** common interpreter layer; CFF dict opcode set.
- **Integration role:** Parses CFF top/private dict streams into usable operator/value records.
- **Risks:** `parse_bcd` uses bounded temp buffer and sets parse error on malformed/overflowed representations; hint-op classification must match spec for correct downstream handling.
- **Study notes:** `OpCode_FontMatrix` is explicitly consumed/cleared in top-dict opset here.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-specializer.hh`
- **Purpose:** Post-processing optimizer for CFF CharString command streams (generalize → specialize → combine) with stack-limit awareness.
- **Important symbols/config:** `generalize_commands`, `specialize_commands`, `encode_commands`, `maxstack` default 48.
- **Dependencies:** CFF CS command representation (`cs_command_t`), encoder utilities (`str_encoder_t`/`str_buff_t`), opcode constants.
- **Integration role:** Byte-size reduction for emitted charstrings in subsetting/serialization flows.
- **Risks:** `is_zero` checks `to_int()==0` (fractional near-zero values may be treated as zero after truncation); combining heuristics may affect operator form choices if upstream assumes a specific canonical form.
- **Study notes:** Mirrors fontTools strategy; good candidate for round-trip tests against original outlines and stack-depth constraints.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff-width-optimizer.hh`
- **Purpose:** Chooses `defaultWidthX` and `nominalWidthX` to minimize encoded width byte cost.
- **Important symbols/config:** `width_delta_cost`, cumulative helpers (`cumsum_*`, `cummax_*`), `optimize_widths`.
- **Dependencies:** `hb_vector_t`, `hb_hashmap_t`, arithmetic helpers.
- **Integration role:** Compression/optimization stage for CFF output generation.
- **Risks:** Algorithm allocates arrays spanning `[min_w,max_w]`; sparse but wide ranges can increase memory/time disproportionately.
- **Study notes:** Implements the fontTools-style O(range + glyphs) approach with candidate back-solving for best default width.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-cff1-interp-cs.hh`
- **Purpose:** CFF1-specific CharString interpreter layer on top of common CS framework, including width detection and legacy opcode handling.
- **Important symbols/config:** `cff1_cs_interp_env_t`, `cff1_cs_opset_t`, `check_width`, `process_seac`, `arg_start/has_width/processed_width`.
- **Dependencies:** `hb-cff-interp-cs-common.hh`, `CFF1Subrs`, accessors for global/local subrs.
- **Integration role:** Adapts generic charstring VM behavior to CFF1 rules (width placement, `endchar`/`dotsection` behavior).
- **Risks:** Unsupported PostScript arithmetic ops are intentionally not handled; `process_seac` default is no-op unless specialized by caller opset.
- **Study notes:** Width extraction happens lazily based on first relevant operator and arg parity/count rules.

