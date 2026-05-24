# Research: sources/graphics/mesa/src/intel/perf/oa-ehl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-ehl.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-ehl.xml/chunk-b0fd86e3b0ed-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-ehl.xml/chunk-b0fd86e3b0ed-00002-of-00003_research.md` |
| 3 | 524288-574964 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-ehl.xml/chunk-b0fd86e3b0ed-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b0fd86e3b0ed-00001-of-00003`

### `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk 1/3)

**Purpose**
- Defines Intel EHL (Elkhart Lake) OA performance metric sets in XML for Mesa/Intel perf tooling.
- Encodes both human-facing counters (names, units, descriptions) and low-level counter programming (`register_config` blocks).

**Important symbols/configuration**
- Top-level schema: `<metrics version="1619078711">` with multiple `<set>` entries.
- Per-set identity fields: `name`, `chipset="EHL"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter schema repeatedly uses:
  - `equation` (RPN-like expression language: `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, etc.).
  - Hardware variables/macros like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`.
  - `availability` masks for slice/subslice-conditional counters.
- Register programming blocks per set:
  - `register_config type="NOA"`, `type="OA"`, `type="FLEX"` with many hardcoded register/value pairs.
- Metric sets visible in this chunk include:
  - `RenderBasic`, `ComputeBasic`, `ComputeExtended`, `ComputeL3Cache`,
  - `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`, `L3_1`,
  - start of `L3_2` (truncated in this chunk).

**Dependencies**
- Depends on Intel OA/NOA/FLEX counter infrastructure and Mesa Intel perf XML parser/codegen path.
- Depends on MDAPI-style metadata consumers (`mdapi_*` fields, `hw_config_guid` mapping).
- Depends on runtime hardware constants (EU counts, timestamp frequency, slice/subslice masks).

**Integration role**
- Acts as the chipset-specific source of truth for EHL metric availability, formulas, and counter mux programming.
- Bridges raw OA registers/counter slots (A/B/C banks) to user-visible metrics in profiling tools.

**Risks / correctness concerns**
- High fragility: incorrect register values or ordering can silently corrupt metric meaning.
- Formula hazards: divisions can become unstable/undefined with zero denominators if guard behavior is external.
- Availability-mask mistakes can expose invalid counters on unsupported slice/subslice topologies.
- Unit/semantic drift risk (some counters are derived differently across sets; similar names may not be identical).
- Large duplication across sets increases maintenance error risk during updates.

**Study notes**
- Treat this chunk as partial: file continues beyond `L3_2` start.
- To validate behavior, correlate each `symbol_name` with generated Mesa perf code and OA report field indices.
- Pay special attention to set-specific OA/FLEX configs; many counters share names but differ by mux configuration.
- For future analysis, compare repeated counters across sets to identify intentional vs accidental formula/register differences.

### Chunk 2: `chunk-b0fd86e3b0ed-00002-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk `b0fd86e3b0ed-00002-of-00003`)

- **Purpose**
  - Defines multiple EHL OA metric sets for Intel GPU performance collection, including L3 bank-stall sets (`L3_3`, `L3_4`, `L3_5`), sampler-focused sets (`Sampler_1`, `Sampler_2`), and thread-dispatch latency sets (`TDL_1`, `TDL_2`, partial `TDL_3`).
  - Encodes both user-facing counters (names, groups, units, usage tiers) and low-level hardware programming (`NOA`, `OA`, `FLEX` register sequences).

- **Important symbols/configuration**
  - Repeated baseline counters: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`), EU utilization/stall/pipeline counters.
  - L3 stall specializations: `L30Bank1Stalled`, `L30Bank4Stalled`, `L30Bank5Stalled` with slice-gated availability (`$SliceMask 1 AND`).
  - Sampler specializations:
    - `Sampler_1`: per-subslice **input available** (`Sampler00..07InputAvailable`, `B n READ`).
    - `Sampler_2`: per-subslice **output ready** (`Sampler00..07OutputReady`, `C n READ`) and `GTRequestQueueFull`.
  - TDL specializations:
    - `TDL_1`: PS-thread-ready percentages per subslice (`PSThread00..07ReadyForDispatch`).
    - `TDL_2`: non-PS-thread-ready percentages, often computed as complement (`GPU_CLOCK ... FSUB` with B/C channels), plus `GTRequestQueueFull`.
  - Metadata fields are consistent and important for downstream tooling: `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.

- **Dependencies and mechanics**
  - Counter equations use an RPN-like expression DSL (`READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `FSUB`) referencing OA report fields (`A/B/C` banks) and platform constants (`$GpuCoreClocks`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`).
  - Hardware programming dependency is explicit in `register_config` blocks:
    - `NOA`: large mux/programming sequences (address `0x00009888` heavily used).
    - `OA`: report format/select registers (`0x0000271x`/`0x0000277x`...).
    - `FLEX`: flex EU/perf config (`0x0000E4xx`/`0x0000E5xx`/`0x0000E6xx`...).

- **Integration role**
  - This chunk is the platform metric-definition payload that binds symbolic counters to exact OA/NOA/FLEX configurations for EHL.
  - It provides alternative metric sets for targeted analysis modes (L3 bank contention, sampler pipeline state, PS vs non-PS dispatch pressure) while reusing a common baseline counter suite.

- **Risks / correctness concerns**
  - Very high copy/paste density across sets; easy to introduce channel-index drift (A/B/C slot mismatches) without obvious syntax errors.
  - Per-thread averages (`... READ A 1 READ UDIV`, etc.) risk divide-by-zero semantics if no threads are dispatched; behavior depends on consumer handling.
  - Availability masks (`$SubsliceMask`, `$SliceMask`) must match actual topology; wrong masks silently produce invalid interpretation.
  - Register sequences are long and order-sensitive; single-value mistakes can invalidate whole sets.
  - Chunk is partial (starts/ends mid-file), so final validation requires cross-check with preceding/following chunks for full set closure and consistency.

- **Study notes**
  - Compare `Sampler_1` vs `Sampler_2` to understand transition from sampler-input saturation signals to sampler-output readiness signals.
  - Compare `TDL_1` and `TDL_2` as complementary PS-ready vs non-PS-ready perspectives on thread dispatcher pressure.
  - L3 bank sets differ mainly in bank-targeted NOA programming and a single bank-specific stall counter; good candidates for diff-based auditing.

### Chunk 3: `chunk-b0fd86e3b0ed-00003-of-00003`

### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk-b0fd86e3b0ed-00003-of-00003)

**Purpose**
- Defines EHL (Elkhart Lake) OA metric sets and hardware programming blocks used by Intel Mesa perf infrastructure.
- This chunk contains:
  - Tail of one large metric set (includes many pipeline/thread-dispatch counters plus NOA/OA/FLEX register configs).
  - Full `"Gpu Rings Busyness"` set (engine/ring utilization).
  - Full `"TestOa"` set (validation/test counters and synthetic config).

**Important symbols/configuration**
- Counter schema is consistent: `name`, `symbol_name`, `underscore_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, plus MDAPI metadata.
- Equation DSL examples:
  - Raw reads: `A 32 READ`, `B 0 READ`, `C 7 READ`
  - Derived rates/percent: `... 100 UMUL $GpuCoreClocks FDIV`
  - Time conversion: `GPU_TIME 0 READ 1000000000 UMUL $GpuTimestampFrequency UDIV`
- Thread dispatcher counters use per-subslice gating via `availability="$SubsliceMask ... AND"` and per-port symbols (`ThreadHeaderXXReadyPortY`).
- Register programming blocks:
  - `register_config type="NOA"`: long mux/program sequences via repeated writes to `0x00009888`, with selector/control via `0x00009884`.
  - `register_config type="OA"`: OA control registers (`0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`, and in some sets `0x2770+`).
  - `register_config type="FLEX"`: optional flex EU/perf routing registers (`0xE458`, `0xE558`, etc., and `0xE65C` in `TestOa`).
- Distinct set identities:
  - `symbol_name="GpuBusyness"` with `hw_config_guid="85254749-e937-4205-9b40-5df8847c9ee8"`.
  - `symbol_name="TestOa"` with `hw_config_guid="4cbcfaf7-3c0c-42b8-a324-b1e58329c732"`.

**Dependencies**
- Consumed by Mesa Intel perf metric generation/runtime (XML-driven OA metric registration and query programming).
- Depends on OA report field layout/banks (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`) and platform constants (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$SubsliceMask`, `$EuSubslicesTotalCount`).
- MDAPI-facing metadata (`mdapi_*`) suggests interoperability with Intel Metrics Discovery / tooling layers.

**Integration role**
- `"Gpu Rings Busyness"` provides system-level engine occupancy (Render/Vdbox0/Vdbox1/Vebox/Blitter/AnyRing), useful for cross-engine bottleneck analysis.
- `"TestOa"` is a diagnostics/validation set to verify counter plumbing and equation correctness, not a workload-analytic production set.
- The preceding set tail shows deeper 3D/L3/EU/thread-dispatch observability integrated into the same OA configuration framework.

**Risks**
- Very high fragility: incorrect NOA/OA register ordering or values can silently corrupt metrics.
- Equation/field-index mismatch risk (`A/B/C` slot assumptions must match programmed mux and report format).
- Availability masking errors can expose invalid subslice counters on fused/disabled hardware.
- Duplicate/overlapping OA control values across sets can cause hard-to-debug misreads if set switching is mishandled.

**Study notes**
- Treat each metric set as an atomic tuple: counters + equations + NOA/OA/FLEX programming + `hw_config_guid`.
- For debugging, first validate base counters (`GpuTime`, `GpuCoreClocks`) before trusting derived percentages/frequencies.
- In this chunk, ring busy metrics are a compact reference for interpreting `C` bank fields; `TestOa` is the best entry point for verifying raw counter mapping end-to-end.
