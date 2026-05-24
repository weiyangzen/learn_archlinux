# Research: sources/graphics/mesa/src/intel/perf/oa-glk.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-glk.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-glk.xml/chunk-81bad6ba2447-00001-of-00002_research.md` |
| 2 | 262144-450658 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-glk.xml/chunk-81bad6ba2447-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-81bad6ba2447-00001-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-glk.xml` (bytes 0–262144, part 1/2)

**Purpose**
- Declarative OA/NOA metric-set definitions for Intel `GLK` (Gemini Lake) GPU perf collection in Mesa Intel perf.
- Encodes counters, derived formulas, API visibility, and hardware register programming per metric set.

**Important symbols/configuration**
- File root: `<metrics version="1619078710" merge_md5="">`.
- Repeated per-set identifiers: `name`, `chipset="GLK"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Seen metric sets in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (truncated in this chunk)
- Counter schema fields: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, `low_watermark`/`high_watermark`.
- Equation DSL is stack-based (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMAX`, `UMIN`) with symbolic vars like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SliceMask`, `$SubsliceMask`.
- Register programming blocks per set:
  - `register_config type="NOA"`: large mux/select programming sequences at `0x00009888` (+ setup regs like `0x00009840`).
  - `register_config type="OA"`: OA counter select/mask programming (`0x00002710`..`0x000027AC` ranges vary by set).
  - `register_config type="FLEX"`: flex EU/perf wiring (`0x0000E458`..`0x0000E65C`).

**Dependencies**
- Consumed by Intel perf tooling/runtime that can parse XML metric sets and evaluate equation DSL.
- Depends on GLK hardware semantics for counter slots A/B/C and specific register layouts.
- MDAPI-facing metadata (`mdapi_*`) suggests integration with Intel Metrics Discovery / external profiling consumers.

**Integration role**
- Acts as hardware-profile data, not executable logic: Mesa perf code loads these definitions to expose standardized counters for Vulkan/OpenGL/OpenCL and internal modes (`IO`, `BB`).
- Enables multiple analysis modes: basic utilization, pipeline bottlenecks, memory read/write distribution, L3-focused diagnostics, HDC/SF-specific signals.

**Risks / sharp edges**
- Strongly hardware-coupled: wrong register values or slot mappings silently produce invalid metrics.
- Derived ratios can divide by near-zero/zero counters (`FDIV` paths), requiring consumer-side guard behavior.
- Availability masks (`$SliceMask`, `$SubsliceMask`) must match active topology; otherwise counters may appear but be meaningless.
- Metadata inconsistency risk across sets (same counter names with slightly different `mdapi_supported_apis` and formulas).
- This chunk ends mid-`HDCAndSF` NOA block, so full validation requires chunk 2.

**Study notes**
- Treat each `<set>` as a self-contained profile: counters + register mux config must be read together.
- Reuse patterns to understand intent:
  - Baseline timing/utilization counters recur almost unchanged.
  - Specialized sets mainly swap B/C slot usage and OA mux tables.
- For auditing, map each `equation` token stream to referenced counter slots and confirm matching NOA/OA programming in the same set.
- Next step for full comprehension: inspect chunk 2 for completion of `HDCAndSF` and any additional sets/closing structure.

### Chunk 2: `chunk-81bad6ba2447-00002-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-glk.xml` (chunk `...00002-of-00002`)

### Purpose
This chunk defines multiple **GLK (Gemini Lake) OA metric sets** used for Intel GPU performance collection.  
It maps human-facing counters to low-level OA/NOA/FLEX register programming and counter equations for MDAPI-style consumers.

### Key symbols and configuration
- Repeated per-set metadata:
  - `set name`, `symbol_name`, `underscore_name`
  - `chipset="GLK"`
  - `mdapi_supported_apis` (varies by set)
  - `hw_config_guid` (unique ID per metric set config)
- Common baseline counters appear in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`
  - Shader thread counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`)
  - EU utilization/stall/FPU/send metrics
  - Rasterizer/output/sampler and L3/SLM metrics
- Equation DSL is stack-based (`READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, etc.) over domains like `A`, `B`, `C`, `PERFCNT`, `GPU_TIME`, `GPU_CLOCK`.
- Availability gating uses topology/runtime vars:
  - `$SliceMask`, `$SubsliceMask`, `$QueryMode`
- Hardware programming blocks:
  - `register_config type="NOA"` (heavy use of `0x00009888` mux writes)
  - `register_config type="OA"` (OA counter routing/selectors)
  - `register_config type="FLEX"` (flex EU/perf select lines)

### Metric sets visible in this chunk
- `L3_1`: L3 bank active/stall + GT request queue pressure.
- `RasterizerAndPixelBackend`: Rasterizer/post-EarlyZ/PS-output readiness signals.
- `Sampler`: Subslice sampler input/output readiness plus common pipeline counters.
- `TDL_1`, `TDL_2`: Thread-dispatch focused readiness metrics (PS/non-PS and per-port header readiness).
- `ComputeExtra` (`Compute Metrics Extra set`): adjusted FPU1 activity including extended math; distinct FLEX config from most sets.
- `TestOa` (`MDAPI testing set`): synthetic test counters (`Counter0..8`) for validation.
- `PMA_Stall`: stencil-cache/PMA stall percentage (`StcPMAStall`) with slice availability check.

### Dependencies and integration role
- Depends on Intel OA hardware semantics (counter slots A/B/C, mux programming, slice/subslice topology).
- Consumed by Mesa Intel perf infrastructure/MDAPI mapping path to expose stable metric names and equations to tooling.
- `hw_config_guid` likely serves as compatibility key between producer/consumer metric definitions.

### Risks and caveats
- **Register fragility**: wrong NOA/OA mux values can silently produce invalid counters.
- **Topology assumptions**: metrics gated by `$SliceMask`/`$SubsliceMask` may be absent or misleading on different fused configs.
- **Comparability risk**: same counter names recur across sets, but OA routing differs by set; cross-set comparisons are unsafe unless normalized.
- **Equation sensitivity**: many percentage metrics divide by `$GpuCoreClocks`; very small sampling windows can amplify noise.
- **Chunk boundary limitation**: this starts/ends mid-file context; global file-level invariants are not fully visible here.

### Study notes
- Treat each `<set>` as a self-contained profiling recipe: semantic counters + exact register program.
- Start analysis from `hw_config_guid`, then inspect:
  1. set-specific counters beyond the common baseline,
  2. `availability` predicates,
  3. OA/NOA programming deltas versus neighboring sets.
- `TestOa` is a useful anchor for validating parser/equation correctness before trusting complex production sets.
