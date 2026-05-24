# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name-language-static.hh

Source group: `group-013970-aa8bad1533c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout.h`
- **Purpose:** Public C API for OpenType layout access (BASE/GDEF/GSUB/GPOS/JSTF): script/language tag mapping, feature/lookup enumeration, glyph class queries, baseline/extents APIs.
- **Important symbols/config:** `HB_OT_TAG_*`, `HB_OT_MAX_TAGS_PER_{SCRIPT,LANGUAGE}`, sentinel indexes (`HB_OT_LAYOUT_NO_*`), `hb_ot_layout_glyph_class_t`, `hb_ot_layout_baseline_tag_t`.
- **Dependencies:** `hb.h`, `hb-ot-name.h`; relies on `hb_face_t`, `hb_font_t`, `hb_set_t`, `hb_map_t`.
- **Integration role:** Main external contract consumed by shaping engines and clients to inspect layout tables and select features/lookups before/around shaping.
- **Risks/study notes:** Many `IN/OUT` count+buffer APIs require careful bounds handling; older/newer paired APIs (`...2`) mix raw OT tags vs `hb_script_t`/`hb_language_t`; sentinel misuse can silently skip features.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout.hh`
- **Purpose:** Internal OT layout helpers and shaping-state machinery used during GSUB/GPOS execution.
- **Important symbols/config:** glyph property flags (`HB_OT_LAYOUT_GLYPH_PROPS_*`), packed buffer vars (`unicode_props`, `glyph_props`, `lig_props`, `syllable`), joiner/default-ignorable handling, ligature ID/component encoding helpers.
- **Dependencies:** `hb-font.hh`, `hb-buffer.hh`, `hb-open-type.hh`, `hb-ot-shape.hh`, `hb-set-digest.hh`.
- **Integration role:** Bridges Unicode classification and per-glyph shaping state into lookup application code; provides lifecycle hooks (`substitute_start`, `position_start/finish`).
- **Risks/study notes:** Dense bit-packing and macro aliases are performance-oriented but fragile; regressions likely if var allocation/deallocation order changes; default-ignorable/VS/CGJ behavior is subtle and script-sensitive.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-map.cc`
- **Purpose:** Implements `hb_ot_map_builder_t` compilation from requested features into executable GSUB/GPOS lookup plans.
- **Important symbols/config:** feature dedup/merge logic, mask-bit allocation (`HB_OT_MAP_MAX_BITS`, global bit), stage/pause wiring, variation-aware lookup collection.
- **Dependencies:** `hb-ot-map.hh`, `hb-ot-shape.hh`, `hb-ot-layout.hh`.
- **Integration role:** Central “planning” step that turns script/language/feature requests into ordered, merged lookup lists and per-feature masks used at runtime shaping.
- **Risks/study notes:** Mask-bit exhaustion disables features silently; merging global vs non-global flags can change semantics; required-feature staging and dedup must stay stable to avoid shaping diffs.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-map.hh`
- **Purpose:** Declares map data structures (`hb_ot_map_t`) and builder (`hb_ot_map_builder_t`) used by OT shape plans.
- **Important symbols/config:** `feature_map_t`, `lookup_map_t`, `stage_map_t`, feature flags (`F_GLOBAL`, `F_HAS_FALLBACK`, `F_MANUAL_ZW*`, `F_RANDOM`, `F_PER_SYLLABLE`), `table_tags` = GSUB/GPOS.
- **Dependencies:** `hb-buffer.hh`; consumed by shaping plan code.
- **Integration role:** Data model for feature-mask lookup application and stage boundaries, including pause callbacks for buffer-digest refresh points.
- **Risks/study notes:** Compact bitfields and sorted-vector search require invariant-preserving build order/sort; incorrect stage or flag assignment can impact joiner treatment and lookup scope.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-math-table.hh`
- **Purpose:** Internal parser/serializer/subsetter for OpenType `MATH` table structures (constants, italics correction, accent attachment, kerns, variants, assemblies).
- **Important symbols/config:** `OT::MATH`, `MathConstants`, `MathGlyphInfo`, `MathVariants`, `MathKern`; `sanitize`, `subset`, `copy`, `closure_glyphs`.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-layout-common.hh`, `hb-ot-math.h`.
- **Integration role:** Backend for public math APIs; provides scaled value extraction and subset-safe reconstruction of complex offset arrays/coverages.
- **Risks/study notes:** Offset-heavy variable-length structures are corruption-prone without strict sanitize checks; many API paths assume coverage hit and depend on Null-object fallbacks for safety.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-math.cc`
- **Purpose:** Public C API implementations for reading math layout data from `MATH`.
- **Important symbols/config:** `hb_ot_math_*` functions; Cambria workaround in `hb_ot_math_get_constant` swaps two constants for known bad table signature.
- **Dependencies:** `hb-ot-math-table.hh`; compiled out with `HB_NO_MATH`.
- **Integration role:** Thin API layer exposing constants, glyph kern/variant/assembly data to external math layout engines.
- **Risks/study notes:** Behavior includes font-specific heuristic (`is_bad_cambria`), so cross-font consistency relies on table quality; callers must handle empty/zero results gracefully.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-math.h`
- **Purpose:** Public declarations for OpenType math APIs and data types.
- **Important symbols/config:** `HB_OT_TAG_MATH`, `HB_OT_TAG_MATH_SCRIPT`, enums `hb_ot_math_constant_t`, `hb_ot_math_kern_t`, structs for kern entries, variants, glyph parts.
- **Dependencies:** `hb.h`; included via `hb-ot.h` gate.
- **Integration role:** Stable ABI contract for clients implementing math typesetting logic outside HarfBuzz core shaping.
- **Risks/study notes:** Large enum mapping must stay aligned with `MathConstants` indexing in implementation; direction semantics for variant/assembly APIs are horizontal-vs-vertical only.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-maxp-table.hh`
- **Purpose:** Internal representation of `maxp` table with sanitize/subset logic.
- **Important symbols/config:** `maxp`, optional `maxpV1Tail`, `get_num_glyphs`, `set_num_glyphs`, hint-dropping and instancing field updates.
- **Dependencies:** `hb-open-type.hh`.
- **Integration role:** Supplies glyph-count and max-profile metadata; subsetter adjusts values for output glyph set and optional no-hinting mode.
- **Risks/study notes:** Version-dependent layout (0.5 vs 1.0) requires careful sanitize branching; wrong `numGlyphs` or tail update can break downstream table consistency.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-meta-table.hh`
- **Purpose:** Internal parser/accelerator for `meta` table entries.
- **Important symbols/config:** `DataMap` records (`tag`, `dataZ`, `dataLength`), `meta::accelerator_t` with `reference_entry` and `get_entries`.
- **Dependencies:** `hb-open-type.hh`.
- **Integration role:** Fast tag lookup and blob slicing for metadata consumers via public API layer.
- **Risks/study notes:** Offsets are trusted only after sanitize; returned sub-blobs can be arbitrary payload bytes (caller interprets format).

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-meta.cc`
- **Purpose:** Public `meta` API entry points.
- **Important symbols/config:** `hb_ot_meta_get_entry_tags`, `hb_ot_meta_reference_entry`.
- **Dependencies:** `hb-ot-meta-table.hh`; guarded by `HB_NO_META`.
- **Integration role:** Connects face table accelerator to external metadata enumeration/access.
- **Risks/study notes:** API returns raw blob entry data; no schema validation at this layer.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-meta.h`
- **Purpose:** Public declarations for OpenType metadata access.
- **Important symbols/config:** `hb_ot_meta_tag_t` (currently `dlng`, `slng`), tag enumeration and blob reference API.
- **Dependencies:** `hb.h`; included through `hb-ot.h`.
- **Integration role:** Defines ABI for metadata tags and retrieval.
- **Risks/study notes:** Enum intentionally partial (other known tags commented out); clients should not assume exhaustive tag vocabulary.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-metrics.cc`
- **Purpose:** Implements OpenType metrics retrieval, variation deltas, and synthesized fallbacks.
- **Important symbols/config:** `_hb_ot_metrics_get_position_common`, `hb_ot_metrics_get_position`, `_with_fallback`, `hb_ot_metrics_get_{x,y_}variation`; uses OS/2/hhea/vhea/post/MVAR.
- **Dependencies:** `hb-ot-var-mvar-table.hh`, `hb-ot-os2-table.hh`, `hb-ot-post-table.hh`, `hb-ot-hhea-table.hh`, `hb-ot-face.hh`.
- **Integration role:** Shared metrics backend for font functions and public APIs, including fallback heuristics when tables/fields are missing.
- **Risks/study notes:** Many conditional compile paths (`HB_NO_VAR`, `HB_NO_VERTICAL`, `HB_NO_METRICS`) alter behavior; fallback formulas are heuristic and may diverge from typographic intent.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-metrics.h`
- **Purpose:** Public metrics API and metric-tag enum definition.
- **Important symbols/config:** `hb_ot_metrics_tag_t` tags aligned with MVAR value tags; position and variation query APIs.
- **Dependencies:** `hb.h`, `hb-ot-name.h`.
- **Integration role:** Client-facing way to query ascenders, caret geometry, x-height/cap-height, script sizes, underline/strike metrics.
- **Risks/study notes:** Tags are 4-byte constants; incorrect axis (x/y) interpretation by callers can mis-scale results.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-metrics.hh`
- **Purpose:** Internal declaration for shared metrics logic.
- **Important symbols/config:** `_hb_ot_metrics_get_position_common`.
- **Dependencies:** `hb.hh`.
- **Integration role:** Avoids duplication between public metrics API and internal font backends/slim builds.
- **Risks/study notes:** Minimal file; correctness depends entirely on `hb-ot-metrics.cc` implementation.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name-language-static.hh`
- **Purpose:** Static language-code mapping tables for MS and Mac `name` table language IDs.
- **Important symbols/config:** `_hb_ms_language_map`, `_hb_mac_language_map`, lookup helpers `_hb_ot_name_language_for_*`.
- **Dependencies:** `hb-ot-name-language.hh`; `hb_language_from_string`; optional `HB_NO_OT_NAME_LANGUAGE`.
- **Integration role:** Converts platform language IDs to HarfBuzz `hb_language_t` during name-table processing.
- **Risks/study notes:** Some entries are approximate/legacy (`???` comments), so mapping fidelity varies; static table maintenance risk when platform IDs evolve.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name-language.hh`
- **Purpose:** Internal declarations for language-ID conversion helpers used by name-table code.
- **Important symbols/config:** `_hb_ot_name_language_for_ms_code`, `_hb_ot_name_language_for_mac_code`.
- **Dependencies:** `hb.hh`.
- **Integration role:** Small abstraction boundary between name parser and large static mapping file.
- **Risks/study notes:** No fallback strategy here beyond returning `HB_LANGUAGE_INVALID` from implementations.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name-table.hh`
- **Purpose:** Thin include wrapper to OT name table implementation.
- **Important symbols/config:** Includes `OT/name/name.hh`.
- **Dependencies:** underlying OT name module.
- **Integration role:** Keeps local include conventions consistent across HarfBuzz source files.
- **Risks/study notes:** No logic; changes in upstream `OT/name/name.hh` propagate directly.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name.cc`
- **Purpose:** Public API implementation for listing and fetching `name` table strings in UTF-8/16/32.
- **Important symbols/config:** `hb_ot_name_list_names`, templated `hb_ot_name_get_utf`, fallback language to `"en"` when invalid.
- **Dependencies:** `hb-ot-name-table.hh`, `hb-utf.hh`; guarded by `HB_NO_NAME`.
- **Integration role:** Converts raw name records (UTF-16BE or ASCII) to requested encoding and exposes stable API.
- **Risks/study notes:** Width-based decoding assumes only known encodings from accelerator; callers must manage buffer size (`text_size`) correctly.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-name.h`
- **Purpose:** Public declarations for OpenType name APIs and predefined name IDs.
- **Important symbols/config:** `hb_ot_name_id_predefined_t`, `hb_ot_name_entry_t`, UTF8/16/32 retrieval functions.
- **Dependencies:** `hb.h`.
- **Integration role:** Defines external ABI for enumerating name records and retrieving localized strings.
- **Risks/study notes:** `hb_ot_name_id_t` is open-ended beyond predefined values; callers should not assume only enum IDs exist.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-os2-table.hh`
- **Purpose:** Internal model for `OS/2` table, including versioned tails, metrics/style flags, subset/instancing updates.
- **Important symbols/config:** `OS2::selection_flag_t`, width class mapping, `use_typo_metrics`, unicode-range pruning (`_update_unicode_ranges`), optional MVAR application.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-os2-unicode-ranges.hh`, `hb-ot-var-mvar-table.hh`, `hb-set.hh`.
- **Integration role:** Supplies typography metrics and style metadata; subsetter mutates fields for axis pinning, unicode pruning, and variation instancing.
- **Risks/study notes:** Complex version-dependent structure and mutation paths; width-class interpolation and unicode range pruning are policy-heavy and can change consumer behavior.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-os2-unicode-ranges.hh`
- **Purpose:** Generated mapping from Unicode codepoint ranges to OS/2 `ulUnicodeRange` bits.
- **Important symbols/config:** `OS2Range` array `_hb_os2_unicode_ranges`, helper `_hb_ot_os2_get_unicode_range_bit`.
- **Dependencies:** `hb.hh`.
- **Integration role:** Used by OS/2 subsetting/pruning to compute supported-range bitfields.
- **Risks/study notes:** Generated data must match spec revisions; binary search correctness depends on sorted, non-overlapping ranges.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-post-macroman.hh`
- **Purpose:** Static standard PostScript glyph-name string table (format 1 names) via `HB_STR(...)` list.
- **Important symbols/config:** Included through `hb-string-array.hh` macros to build compile-time string array.
- **Dependencies:** macro context from including file (`HB_STRING_ARRAY_*`).
- **Integration role:** Canonical source for `post` format 1 name resolution and fallback comparisons in format 2 subset logic.
- **Risks/study notes:** Header intentionally unusual (no normal guards path in active code); edits can break generated array indexing contract.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-post-table-v2subset.hh`
- **Purpose:** Implements `post` format 2 subsetting/serialization for glyph names.
- **Important symbols/config:** `postV2Tail::serialize`, `postV2Tail::subset`; remaps old/new glyph IDs and deduplicates custom names.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-post-table.hh`.
- **Integration role:** Ensures subset fonts preserve valid `post` glyph naming with compact index/name pool reconstruction.
- **Risks/study notes:** Name-index remap logic is subtle (standard names vs custom names, retain-gid holes); overflow/assign checks are critical for malformed fonts.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-post-table.hh`
- **Purpose:** Internal `post` table representation, sanitizer, subsetter, and accelerator for glyph-name lookup/reverse lookup.
- **Important symbols/config:** table tag `post`, versions 1/2/3 handling, `post::accelerator_t` methods `get_glyph_name` / `get_glyph_from_name`, lazy sorted gid cache.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-var-mvar-table.hh`, generated string-array from `hb-ot-post-macroman.hh`.
- **Integration role:** Feeds glyph-name APIs and subsetting pipeline; also applies MVAR and `slnt` axis adjustments during subset.
- **Risks/study notes:** Version-specific behavior is strict; format 2 parsing uses pool offsets and derived index arrays, so table-length checks and sanitize gates are key to safety.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape-fallback.cc`
- **Purpose:** Fallback shaping routines when OT positioning/substitution data is unavailable/inadequate: mark positioning, kern fallback, space-width adjustment.
- **Important symbols/config:** `recategorize_combining_class`, `_hb_ot_shape_fallback_mark_position*`, `_hb_ot_shape_fallback_kern`, `_hb_ot_shape_fallback_spaces`.
- **Dependencies:** `hb-ot-shape-fallback.hh`, `hb-kern.hh`; conditional behavior with `HB_NO_OT_SHAPE_FALLBACK` and deprecated-kern guards.
- **Integration role:** Safety net in shaping pipeline to provide usable output for scripts/marks/spaces without full OT support.
- **Risks/study notes:** Heuristic placement (especially script-specific combining classes) can differ from font-intended GPOS; fallback kern path is legacy-gated; many direction/cluster edge cases.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape-fallback.hh`
- **Purpose:** Internal declarations for fallback shaping helpers.
- **Important symbols/config:** prototypes for mark recategorization/positioning, kern fallback, and space fallback.
- **Dependencies:** `hb.hh`, `hb-ot-shape.hh`.
- **Integration role:** Interface used by shaping stages to invoke fallback behavior.
- **Risks/study notes:** Header is straightforward; correctness/risk lives in `hb-ot-shape-fallback.cc` call ordering and buffer-state assumptions.

