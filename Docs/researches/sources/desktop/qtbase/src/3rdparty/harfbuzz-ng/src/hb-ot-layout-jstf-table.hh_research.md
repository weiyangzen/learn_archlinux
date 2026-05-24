# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-jstf-table.hh

Source group: `group-013969-3f413204d2ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-gsubgpos.hh`
- **Purpose:** Core shared implementation layer for OpenType GSUB/GPOS internals: context/chaining rule models, lookup recursion, matching/skipping iterators, apply/closure/collect/subset/sanitize paths, and lookup acceleration/caching.
- **Important symbols/configuration:** `hb_ot_apply_context_t`, `hb_closure_context_t`, `hb_collect_glyphs_context_t`, `matcher_t`, `skipping_iterator_t`, `LookupRecord`, `Rule/RuleSet`, `ChainRule/ChainRuleSet`, `Context*Format{1,2,3,4,5}`, `ChainContext*Format{1,2,3,4,5}`, `Extension/ExtensionFormat1`, `hb_ot_layout_lookup_accelerator_t`, `GSUBGPOS`/`GSUBGPOSVersion1_2`. Heavy feature flags: `HB_NO_OT_LAYOUT_LOOKUP_CACHE`, `HB_NO_BEYOND_64K`, `HB_OPTIMIZE_SIZE`, `HB_MAX_NESTING_LEVEL`, `HB_MAX_LOOKUP_VISIT_COUNT`.
- **Dependencies:** Relies on HarfBuzz core containers/iterators (`hb_set_t`, `hb_map_t`, `hb_hashmap_t`, `hb_vector_t`), OT table primitives (`Coverage`, `ClassDef`, `ScriptList`, `FeatureList`, `LookupList`, `FeatureVariations`, `GDEF`), and buffer/glyph property helpers.
- **Integration role:** This is the reusable engine invoked by GSUB/GPOS lookup classes and by higher-level shaping/subsetting code; it centralizes dispatch contracts (`apply`, `closure`, `closure_lookups`, `collect_glyphs`, `would_apply`, `subset`, `sanitize`) across multiple subtable formats.
- **Risks:** Complex recursion and mutable buffer-position adjustment (`apply_lookup`) are correctness-sensitive; lookup-visit limits can truncate behavior for pathological fonts; class/coverage caches and optional external caches add memory/lifetime complexity; many code paths differ by compile-time flags.
- **Study notes:** Track the flow in this order: `hb_ot_apply_context_t` setup -> `matcher_t/skipping_iterator_t` behavior -> `match_input/backtrack/lookahead` -> `context_apply_lookup`/`chain_context_apply_lookup` -> `apply_lookup` recursion effect on `match_positions`; then review accelerator creation (`hb_accelerate_subtables_context_t`) and `GSUBGPOS` table-version dispatch.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-jstf-table.hh`
- **Purpose:** Data-model and sanitizer definitions for OpenType JSTF (Justification) table structures.
- **Important symbols/configuration:** `JstfModList`, `JstfMax`, `JstfPriority`, `JstfLangSys`, `ExtenderGlyphs`, `JstfScript`, `JSTF`; `JSTF::tableTag = HB_OT_TAG_JSTF`; most fields are `Offset16To<>` and record arrays with `sanitize()` only.
- **Dependencies:** Includes `hb-open-type.hh` and `hb-ot-layout-gpos-table.hh`; uses generic OT containers (`IndexArray`, `List16OfOffset16To`, `RecordArrayOf`, `SortedArray16Of`).
- **Integration role:** Primarily declarative/validation layer; the `.cc` file includes this header “just so we compile it,” indicating limited runtime shaping integration in this code path.
- **Risks:** Minimal runtime logic, but malformed offset graphs are a potential attack surface handled through sanitize chaining.
- **Study notes:** Focus on table topology (script -> langsys -> priority -> enable/disable GSUB/GPOS + max tables) and offset ownership conventions; there is no shaping/apply implementation here.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout.cc`
- **Purpose:** Public OpenType layout API surface and orchestration glue for kerning, GDEF queries, GSUB/GPOS script-language-feature discovery, lookup collection, substitution/position application, variation feature lookup, BASE baseline/extents helpers, and some “rarely used” lookup utilities.
- **Important symbols/configuration:** `get_gsubgpos_table`, `hb_ot_layout_*` public functions, `GSUBProxy`/`GPOSProxy`, `apply_forward`, `apply_backward`, `apply_string`, `hb_ot_map_t::apply/substitute/position`, GDEF blocklist (`OT::GDEF::is_blocklisted`), many feature guards (`HB_NO_OT_LAYOUT`, `HB_NO_OT_KERN`, `HB_NO_BASE`, `HB_NO_LAYOUT_*`).
- **Dependencies:** Uses OT table accelerators from face (`face->table.GSUB/GPOS/GDEF/BASE/kern`), shape plan map (`hb_ot_map_t`), buffer messaging/digest, and types defined in GSUB/GPOS/GDEF headers.
- **Integration role:** Acts as the bridge between HarfBuzz API consumers and the template-heavy internals in `hb-ot-layout-gsubgpos.hh`; drives stage-based lookup execution with lookup masks/flags and optional cache entry/leave.
- **Risks:** Behavior varies significantly by compile flags and table availability; legacy fallback/script-selection heuristics (`DFLT`, `dflt`, `latn`) can affect feature resolution; hardcoded GDEF blocklist is brittle but intentional for known-bad fonts.
- **Study notes:** Best reading path is API query helpers first (script/language/feature), then `hb_ot_map_t::apply` pipeline and `apply_*` loops, then GSUB closure/would-substitute helpers, then optional BASE/baseline and rare-utility dispatch blocks.

