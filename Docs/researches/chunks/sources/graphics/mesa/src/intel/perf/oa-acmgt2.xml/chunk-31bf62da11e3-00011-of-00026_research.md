## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00011-of-00026`)

- **Purpose**
  - Defines ACMGT2 OA/NOA metric sets for Intel GPU L1 cache telemetry, specifically `L1Cache62` through at least `L1Cache85` in this chunk.
  - Encodes both metric formulas and low-level register programming needed to collect counters.

- **Important symbols/configuration**
  - Repeated base counters in each set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
  - Per-set L1 metrics shift by family:
    - `XVE_SLM_WRITE_MESSAGE_COUNT_*` (e.g., sets 62–64).
    - `XVE_SLM_ATOMIC_MESSAGE_COUNT_*` + `XVE_SLM_FENCE_MESSAGE_COUNT_*` (sets 65–80).
    - `XVE_LOAD_STORE_CACHE_REGISTER_REQUEST_COUNT_*` (sets 81–84).
    - `XVE_LOAD_STORE_CACHE_REGISTER_RESPONSE_COUNT_*` begins at set 85.
  - Availability gating uses topology macros like `$GtSlice{2..5}XeCore{0..3}`.
  - Equations use the OA DSL (`READ`, `UADD`, `UMUL`, `UDIV`) over banks `B`/`C` and globals like `$GpuTimestampFrequency`.
  - Each set has unique `hw_config_guid` and metadata (`mdapi_supported_apis="VK OGL OCL IO"`).
  - `register_config type="NOA"` is dominated by writes to selector/data pair `0x00009884` / `0x00009888`.
  - `register_config type="OA"` programs OA mux/control registers (`0xD900+`, `0xD940+` masks). Some families use `0xF0800000`, later request/response sets show `0x00800000`.

- **Dependencies**
  - Depends on Mesa Intel perf infrastructure that parses this XML and materializes query objects.
  - Depends on Intel OA/i915 hardware semantics for NOA/OA register programming.
  - MDAPI tooling depends on stable `symbol_name`, `mdapi_group`, usage flags, and GUIDs.

- **Integration role**
  - Acts as declarative source-of-truth for per-topology ACMGT2 performance queries.
  - Enables tooling/drivers to pick the right set for active XeCore slice layout and expose consistent L1 cache metrics across APIs.

- **Risks / correctness concerns**
  - Extremely high copy-paste surface across near-duplicate sets; easy to introduce wrong XeCore mapping or stale availability macro.
  - Subtle NOA/OA hex differences can silently corrupt metric meaning.
  - Inconsistent OA masks between metric families may be intentional but are high-risk without validation.
  - Chunk is truncated mid-`L1Cache85` NOA block, so full register programming for that set is not visible here.

- **Study notes**
  - Treat sets as templated families: compare one representative per family, then diff only XeCore/slice-specific deltas.
  - Validate mapping chain: `set name` ↔ `symbol_name` ↔ `availability` ↔ counter bank indices.
  - Track common NOA tail sequences (`0x00032492...`, `0x52030002`) as likely boilerplate mux finalize steps.
  - For deeper verification, inspect generator/consumer code to confirm how GUIDs and availability expressions are selected at runtime.
