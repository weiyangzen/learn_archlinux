# Research: sources/graphics/mesa/src/intel/perf/oa-dg1.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-dg1.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-dg1.xml/chunk-3cddec1a7990-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-dg1.xml/chunk-3cddec1a7990-00002-of-00003_research.md` |
| 3 | 524288-542282 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-dg1.xml/chunk-3cddec1a7990-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3cddec1a7990-00001-of-00003`

## `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (chunk `00001/00003`)

### Purpose
Defines DG1 GPU OA (observability architecture) metric sets for Intel/Mesa perf collection.  
This chunk includes multiple `<set>` blocks with counters, derived equations, and register programming sequences (`NOA`, `OA`, `FLEX`).

### Important symbols/configuration
- Top-level: `<metrics version="1619078711">`
- Per-set identity fields:
  - `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`
  - `mdapi_supported_apis` (e.g. `VK OGL OCL IO MEDIA`)
  - `hw_config_guid` (unique set ID)
- Counter schema fields used throughout:
  - `symbol_name`, `description`, `data_type`, `units`, `semantic_type`
  - `equation` (RPN-like DSL with `READ`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, etc.)
  - `max_equation`, `availability`, `low_watermark`/`high_watermark`
  - `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`
- Common derived variables referenced:
  - `$GpuCoreClocks`, `$GpuTime`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`
  - `$EuCoresTotalCount`, `$EuThreadsCount`, `$EuSubslicesTotalCount`
  - `$SliceMask`, `$DualSubsliceMask`

### What this chunk covers (partial inventory)
- Baseline/general sets:
  - `RenderBasic`, `ComputeBasic`
- Pipeline diagnostic sets:
  - `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`
- L3-focused sets:
  - `L3_1` .. `L3_6` (bank input/output availability variants)
- Sampler-focused set:
  - `Sampler_1` (per-dualsubslice sampler input availability)
- Ends mid-definition inside `Sampler_1` `NOA` register list (file is incomplete in this chunk).

### Dependencies
- Mesa Intel perf metric parser/runtime for this XML format.
- DG1 hardware OA/NOA/FLEX register interfaces (addresses/values are hardware-specific).
- MDAPI-compatible tooling/consumers expecting these symbols/groups/usage tiers.
- OA report field mapping (`A/B/C` slots, `GPU_TIME`, `GPU_CLOCK`) supplied by driver/perf infrastructure.

### Integration role
- Acts as declarative source-of-truth for DG1 metric programming and derived counter math.
- Enables tools to select a metric set, program registers, collect raw OA fields, and compute human-readable counters (busy %, bottlenecks, throughput, stalls, per-stage activity).

### Risks / maintenance concerns
- High copy-paste surface: many near-duplicate counters across sets can drift silently.
- Equation correctness risk: index changes (`A/B/C n`) or wrong masks can misreport metrics.
- Availability gating (`$SliceMask`, `$DualSubsliceMask`) is critical; missing/incorrect masks can expose invalid counters.
- Register blobs are large and opaque; hard to review and easy to regress.
- Potential runtime edge cases in derived math (e.g., divide-by-zero if time/clocks are zero) rely on upstream handling.
- Chunk is truncated; full-file validation requires remaining chunks.

### Study notes
- Start by learning equation DSL semantics and OA field spaces (`A`, `B`, `C`, `GPU_TIME`, `GPU_CLOCK`).
- Compare `RenderBasic` vs `ComputeBasic`: largely shared baseline with targeted GTI equation/index differences.
- `RenderPipeProfile` adds stage bottleneck/stall indicators with explicit thresholds (good for pipeline diagnosis).
- `HDCAndSF` and `RasterizerAndPixelBackend` specialize on data-port/raster/backend readiness signals.
- `L3_1..L3_6` split L3 observability by bank groups; treat as complementary slices of cache behavior.
- Verify `hw_config_guid` uniqueness and per-set register-config alignment when editing.

### Chunk 2: `chunk-3cddec1a7990-00002-of-00003`

## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (bytes `262144-524288`)

### Purpose
- This chunk defines multiple **DG1 OA metric sets** (`<set ...>`) for Intel performance telemetry, combining human-facing counters with low-level register programming.
- It primarily covers thematic sets for:
  - `Sampler_2` (sampler readiness),
  - `TDL_1` / `TDL_2` / `TDL_3` (thread dispatcher/load-style signals),
  - `GpuBusyness` (engine busy breakdown),
  - `EuActivity1`..`EuActivity8` (EU pipeline activity variants; chunk ends mid-`EuActivity8`).

### Important Symbols / Configuration
- Core set identity fields repeat per set: `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter schema fields are consistent: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, MDAPI metadata.
- Shared baseline counters appear in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`,
  - shader thread counters (`Vs/Hs/Ds/Gs/Ps/CsThreads`),
  - EU utilization (`EuActive`, `EuStall`, `EuThreadOccupancy`) in many sets.
- Equation DSL patterns:
  - Register-bank reads: `A n READ`, `B n READ`, `C n READ`, plus `GPU_TIME`, `GPU_CLOCK`.
  - Ops include `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, `UADD`.
  - Normalization generally uses `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuTimestampFrequency`.
- Hardware programming blocks per set:
  - `<register_config type="NOA">` with long `0x00009888` streams (mux programming),
  - `<register_config type="OA">` OA report format/select/mask registers (`0xD9xx`, `0xDCxx`),
  - `<register_config type="FLEX">` flex EU counter routing (`0xE45x`..`0xE75x`).
- Availability gating is explicit for per-dualsubslice metrics, e.g. `availability="$DualSubsliceMask <bit> AND"`.

### Dependencies
- Depends on Intel OA/NOA/FLEX hardware counter infrastructure for DG1 and the Mesa intel perf loader that parses this XML into runtime metric sets.
- Depends on MDAPI-facing metadata conventions (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `hw_config_guid`) for external tooling compatibility.
- Depends on symbol variables provided externally (`$GpuMaxFrequency`, `$GpuCoreClocks`, `$DualSubsliceMask`, etc.).

### Integration Role
- Serves as a **data-driven metric catalog** used to program OA counters and expose computed performance KPIs to profiling/telemetry consumers.
- Different sets trade off scope:
  - sampler or thread-dispatch deep dives (`Sampler_2`, `TDL_*`),
  - global engine occupancy (`GpuBusyness`),
  - specialized EU pipe attribution (`EuActivity*` variants).

### Risks / Pitfalls
- High duplication across sets (same base counters + similar NOA/OA templates) increases copy/paste drift risk.
- Equations are sensitive to register-bank slot mapping; a small NOA/OA change can silently invalidate many computed counters.
- API-support strings vary by set (`VK/OGL/OCL/MEDIA/IO` permutations); mismatches can surface as tooling visibility inconsistencies.
- Per-subslice metrics rely on `DualSubsliceMask`; wrong masks can produce misleading zeros/nonzeros.
- Chunk boundaries are mid-file (starts in a truncated token and ends mid-element), so local validation of well-formed XML is not possible from this fragment alone.

### Study Notes
- Treat each `<set>` as a tuple: `{counter equations} + {NOA mux program} + {OA layout} + {FLEX routing}`.
- For reverse-mapping counter correctness, first map each equation’s `A/B/C index` to corresponding OA/FLEX/NOA programming in the same set.
- `EuActivity1..7` appear as a family sharing a common scaffold while swapping FLEX selects and semantic labels (FPU/EM/send emphasis per shader stage).
- `GpuBusyness` is useful as a compact cross-engine occupancy baseline before deep stage-specific analysis.

### Chunk 3: `chunk-3cddec1a7990-00003-of-00003`

## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (chunk 3/3)

### Purpose
This tail chunk defines DG1 OA metric-set content and hardware programming blocks used for Intel GPU performance collection. It includes:
- End of a prior metric set (with counters like `GtiWriteThroughput`, `DsSendActive`)
- A full `Metric set` named `TestOa`
- Closing `</metrics>` for the file

### Important symbols and configuration
- Metric metadata fields: `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter equations use a stack-style expression language (`READ`, `UMUL`, `UDIV`, `FADD`, `FDIV`) over OA report fields (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`) and variables (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$GpuMaxFrequency`).
- `TestOa` includes baseline timing/frequency counters:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- `TestOa` also includes validation-style counters:
  - `TestCounter0..9` (`Counter0..9`), including notes like “should be equal to 1” in specific modes.
- Hardware programming is split across register domains:
  - `register_config type="NOA"` (many writes to `0x00009888` sequence, plus control regs like `0x00009884`)
  - `register_config type="OA"` (mux/filter/mask-style register pairs in `0x0000D9xx`/`0x0000DCxx`)
  - `register_config type="FLEX"` (e.g., `0x0000E65C`)

### Dependencies
- Depends on Intel OA/NOA/FLEX register interface and DG1-specific register maps.
- Depends on metric-evaluator logic that can interpret equation DSL tokens and symbolic vars.
- Tied to MDAPI taxonomy (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`) for external tooling/API exposure.

### Integration role
- Acts as a declarative source-of-truth for DG1 metric sets consumed by Mesa Intel perf infrastructure.
- Bridges low-level register programming to user-visible counters grouped for profiling workflows (overview/frame/batch/draw and API-specific usage).

### Risks and edge cases
- High fragility to hardware stepping/spec changes: raw register constants must stay aligned with DG1 behavior.
- Equation correctness risk: denominator vars (`$GpuTime`, `$GpuCoreClocks`) and type mixes (`uint64` vs `float`) can produce invalid/unstable results if runtime guards are weak.
- `TestCounter8/9` semantics are mode-dependent (“equal to 1” in specific query modes), so misuse outside intended mode can look like false failures.
- API support flags differ by counter (e.g., `Counter9` explicitly lists APIs), so compatibility mismatches are possible if selection logic is lax.

### Study notes
- Treat `TestOa` as a bring-up/validation set, not just end-user telemetry.
- For understanding equations, map `A/B/C` indices to OA report layout in adjacent generator/runtime code.
- To verify intent, correlate `NOA`/`OA` register sequences with any DG1 perf programming docs or existing metric-set tests in the same tree.
