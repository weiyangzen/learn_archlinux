## `sources/graphics/mesa/src/panfrost/perf/G31.xml`
- **Purpose:** Defines Panfrost hardware performance counter metadata for GPU model `G31` (`<metrics id="TDVx">`), grouped into Job Manager, Tiler, Memory System, Shader Core.
- **Important symbols/config:** `<event offset=... counter=...>` is the core mapping; `advanced="yes"` marks less user-facing counters; `per_cpu="no"` indicates global (not per-core-CPU) categories.
- **Dependencies:** Relies on Panfrost perf XML ingestion and the kernel/firmware-exposed counter block layout matching these offsets and counter names.
- **Integration role:** Acts as the schema that turns raw counter registers into named metrics (titles, units, descriptions) for profiling/UI tools.
- **Risks:** Wrong offset/name mapping silently corrupts analysis; same offset numbers reused across categories require correct category scoping; declaration order is not strictly numeric near shader write beats (`63,62,61`), so consumers must not assume sorted XML.
- **Study notes:** Baseline schema for later files; good reference for “classic” counter set (legacy texture counters like `TEX_DFCH_*`, split load/store write-beat reasons).

## `sources/graphics/mesa/src/panfrost/perf/G51.xml`
- **Purpose:** Same structural role as G31 for model `G51` (`id="TSIx"`), with equivalent four-category taxonomy.
- **Important symbols/config:** Counter families mirror G31 (`JS*`, `IDVS_*`, `L2_EXT_*`, `FRAG_*`, `EXEC_*`, `TEX_DFCH_*`, `LS_MEM_*`).
- **Dependencies:** Same parser/driver dependency model as other Panfrost perf XMLs; assumes hardware counter semantics match strings/units.
- **Integration role:** Model-specific metric dictionary for tools/runtime selecting a profile by GPU ID.
- **Risks:** Extremely similar to G31, so copy/paste drift is easy to miss during maintenance; advanced/non-advanced split can hide useful diagnostics if tooling filters advanced counters.
- **Study notes:** Use as “clean baseline” variant of G31 (same counter set, more consistently ordered final write-beat declarations).

## `sources/graphics/mesa/src/panfrost/perf/G52.xml`
- **Purpose:** Perf counter schema for `G52` (`id="TGOx"`).
- **Important symbols/config:** Adds/uses occupancy-style shader counters such as `WARP_REG_SIZE_64` and `FULL_QUAD_WARPS` in addition to G51-like counters.
- **Dependencies:** Same Panfrost perf ingestion path plus strict dependency on G52-specific counter layout.
- **Integration role:** Enables finer warp-pressure diagnostics (register-heavy and full-quad behavior) compared with G31/G51-style files.
- **Risks:** Offset-to-meaning differs from sibling files (notably shader write-beat mapping at offsets 61–63), so cross-GPU dashboards must not reuse one model’s label map.
- **Study notes:** First file here showing explicit “register pressure / warp fullness” instrumentation; useful pivot when comparing generation behavior.

## `sources/graphics/mesa/src/panfrost/perf/G57.xml`
- **Purpose:** Perf schema for `G57` (`id="TNAx"`), with a substantially revised Shader Core counter vocabulary.
- **Important symbols/config:** Shader counters shift to pipeline-specific instruction buckets (`EXEC_INSTR_FMA/CVT/SFU/MSG`), texture-bus flit counters (`TEX_MSGI_NUM_FLITS`, `TEX_MSGO_NUM_FLITS`), and revised fragment counters (`FRAG_PRIMITIVES_OUT`, `FRAG_PARTIAL_QUADS_RAST`).
- **Dependencies:** Requires tooling that supports both old and new counter-name families; still depends on correct per-model hardware offset mapping.
- **Integration role:** Provides deeper stage-level attribution (ALU pipe mix, texture pipe stalls, bus message flow) than earlier G3x/G5x schemas.
- **Risks:** Semantic discontinuity with older files makes naïve trend comparisons invalid; same offset numbers across models now point to different concepts.
- **Study notes:** Treat as a “new-generation schema branch”; build translation tables before doing historical comparisons against G31/G51/G52.

## `sources/graphics/mesa/src/panfrost/perf/G68.xml`
- **Purpose:** Perf schema for `G68` (`id="TOTx"`), close to G57 with targeted differences.
- **Important symbols/config:** Retains G57-style pipeline counters; notable addition/change is `SHADER_CORE_ACTIVE` at offset 53 (replacing model-specific alternatives like multiplier-focused counters in other files).
- **Dependencies:** Same as G57; requires model-aware decoding logic.
- **Integration role:** Supports broad shader utilization (`SHADER_CORE_ACTIVE`) plus detailed pipeline/texture-bus diagnostics.
- **Risks:** Offset 53 meaning changes across files; consumers hardcoding “offset 53 = same metric” will misreport.
- **Study notes:** Good example of incremental schema evolution inside one counter-family style (mostly G57-compatible, but with key substitutions).

## `sources/graphics/mesa/src/panfrost/perf/G71.xml`
- **Purpose:** Perf schema for `G71` (`id="TMIx"`), with another texture metric model.
- **Important symbols/config:** Texture metrics move to thread-width request/stall style (`TEX_INSTR*`, `TEX_COORD_*`, `TEX_STARVE_*`) instead of `TEX_DFCH/TFCH` or `TEX_MSG*` forms.
- **Dependencies:** Tooling must branch by model for texture interpretation; shader and memory blocks still follow shared naming conventions.
- **Integration role:** Better for analyzing texture instruction mix and texel pipeline stall reasons rather than bus-level texture flits.
- **Risks:** Same category names hide major semantic differences; write counters also differ (`BEATS_WR_LSC`, `BEATS_WR_TIB`, `BEATS_WR_OTHER`) from other G5x/G7x variants.
- **Study notes:** Distinct “texture-centric” schema style; do not aggregate with G57/G68 texture counters without normalization.

## `sources/graphics/mesa/src/panfrost/perf/G72.xml`
- **Purpose:** Perf schema for `G72` (`id="THEx"`), structurally near-identical to G71.
- **Important symbols/config:** Keeps G71 texture request/stall family (`TEX_INSTR*`, `TEX_COORD_STALL`, `TEX_STARVE_*`) and the same four category layout.
- **Dependencies:** Same decoding path and model-gated mapping requirements as G71.
- **Integration role:** Likely companion profile for a close hardware variant, allowing reuse of most analysis logic with a different metrics ID/model target.
- **Risks:** High duplication increases maintenance drift risk (small accidental edits can desync equivalent models).
- **Study notes:** For code review, compare G71/G72 diffs first; if unchanged, treat as same schema class for tooling tests.

## `sources/graphics/mesa/src/panfrost/perf/G76.xml`
- **Purpose:** Perf schema for `G76` (`id="TNOx"`), combining G52-like warp counters with older texture-counter style.
- **Important symbols/config:** Includes `WARP_REG_SIZE_64` and `FULL_QUAD_WARPS`; texture block uses `TEX_MSGI_NUM_QUADS`, `TEX_DFCH_*`, `TEX_TFCH_*` (not G71-style `TEX_INSTR*`).
- **Dependencies:** Requires model-specific decode tables; especially important for texture counters because naming families vary strongly across G7x files.
- **Integration role:** Bridges analysis dimensions: warp occupancy + classic texture pipeline counters + shared memory/job/tiler blocks.
- **Risks:** Easy to misclassify as G71/G72-like because of model number proximity; counter family mismatch will break comparative analytics.
- **Study notes:** Useful “hybrid” reference when building a compatibility matrix; validate per-model counter-family detection before any cross-device report generation.
