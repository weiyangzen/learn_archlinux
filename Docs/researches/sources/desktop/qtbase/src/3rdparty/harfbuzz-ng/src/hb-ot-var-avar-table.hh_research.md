# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-avar-table.hh

Source group: `group-013973-3548676661d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-stat-table.hh`

- **Purpose:** OpenType `STAT` table model and logic for reading, sanitizing, and subsetting style-attribute axis/value records.
- **Important symbols/configuration:** `HB_OT_TAG_STAT`; flag bits `OLDER_SIBLING_FONT_ATTRIBUTE` and `ELIDABLE_AXIS_VALUE_NAME`; `StatAxisRecord`; `AxisValueFormat1..4`; `AxisValue` tagged union with format dispatch; `STAT::collect_name_ids`, `STAT::subset`, `STAT::sanitize`.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-layout-common.hh`, HarfBuzz serializer/sanitizer contexts, `hb_hashmap_t<hb_tag_t, Triple>` for axis ranges, subset plan maps.
- **Integration role:** Connects variable-axis metadata to name retention and table pruning during subsetting; keeps only axis values compatible with user-selected axis ranges.
- **Risks/edge cases:** `axisIndex` validity mostly relies on font validity/sanitization assumptions; `sanitize` enforces `version.major == 1 && version.minor > 0` (older minor versions may be rejected); Format 4 records are dropped if any contributing axis value is out of range.
- **Study notes:** Subsetting is conservative and serializer-snapshot based; name retention pipeline uses map/filter/sink to preserve only needed `name` IDs plus `elidedFallbackNameID`.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-tag-table.hh`

- **Purpose:** Generated mapping database and special-case logic for BCP47 language subtags to OpenType language tags, plus reverse disambiguation helpers.
- **Important symbols/configuration:** Generated arrays `ot_languages2`, `ot_languages3`, `ot_languages3_blocked`, `ot_languages3_multi_values`, `ot_languages3_multi`; inline helpers `hb_ot_tags_from_complex_language` and `hb_ot_ambiguous_tag_to_language`; guarded by `HB_NO_LANGUAGE_LONG`.
- **Dependencies:** Consumed by `hb-ot-tag.cc`; uses `LangTag`/`LangTagRange` structs and helper match functions declared there.
- **Integration role:** Data backbone for `hb_ot_tags_from_script_and_language()` and `hb_ot_tag_to_language()` behavior, including Chinese region/script variants and private legacy mappings.
- **Risks/edge cases:** Very large generated table is maintenance-sensitive; correctness depends on generator input freshness and sortedness; many explicit exceptions create high regression surface.
- **Study notes:** Lookup model has tiers: direct 2-letter/3-letter mapping, blocked collisions, multi-value ranges, and hardcoded complex-subtag overrides.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-tag.cc`

- **Purpose:** Runtime conversion APIs between HarfBuzz script/language types and OpenType script/language tags.
- **Important symbols/configuration:** Script mapping functions (`hb_ot_old_tag_from_script`, `hb_ot_new_tag_from_script`, reverse variants); `hb_ot_tags_from_script_and_language`; language lookup helpers (`subtag_matches`, `lang_matches`, `bfind_tag`); private-use overrides parser (`-hbsc`, `-hbot`); reverse functions `hb_ot_tag_to_language` and `hb_ot_tags_to_script_and_language`.
- **Dependencies:** `hb.hh`; generated `hb-ot-tag-table.hh`; HarfBuzz language/script APIs and sorted-array helpers.
- **Integration role:** Central bridge used by shaping selection logic (script/language system tags for GSUB/GPOS) and public API behavior.
- **Risks/edge cases:** Reverse tag-to-language path uses large linear scans; behavior varies under compile-time flags (`HB_NO_LANGUAGE_LONG`, `HB_NO_LANGUAGE_PRIVATE_SUBTAG`); many special-case language branches (especially Chinese) are fragile to edits.
- **Study notes:** Includes “poor man’s cache” atomics for repeated lookups; fallback encoding preserves unknown tags via `x-hbot-<hex>` so round-tripping stays possible.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-var-avar-table.hh`

- **Purpose:** OpenType `avar` table support for axis remapping (v1) and optional avar2 delta-based remapping (v2).
- **Important symbols/configuration:** `HB_OT_TAG_avar`; `AxisValueMap` (from/to coord mapping, instantiate/renormalize); `SegmentMaps::map_float` interpolation and robustness logic; `avarV2Tail` (`DeltaSetIndexMap`, `ItemVariationStore`); `avar::map_coords_16_16`, `map_coords_2_14`, `subset`, `sanitize`.
- **Dependencies:** `hb-open-type.hh`, `hb-ot-var-common.hh`; variable-font math/types (`Triple`, `TripleDistances`, `renormalizeValue`), var-store APIs.
- **Integration role:** Applies axis nonlinearity during variation coordinate normalization and emits subsetted `avar` data aligned to retained/pinned axes.
- **Risks/edge cases:** Mapping code intentionally diverges from strict spec for compatibility (CoreText/font quirks); subsetting currently outputs version 1 and comments note avar2 subsetting is not supported, implying potential avar2 information loss; complex interpolation path has high behavioral sensitivity.
- **Study notes:** v2 path converts between 16.16 and 2.14 coordinate domains and clamps to normalized bounds; required anchor mappings `(-1,-1)`, `(0,0)`, `(1,1)` are reinserted during subset reserialization.

