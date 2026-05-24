# Research: sources/graphics/mesa/src/intel/perf/oa-bmg.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-bmg.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bmg.xml/chunk-7b532e24149a-00001-of-00002_research.md` |
| 2 | 262144-348030 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-bmg.xml/chunk-7b532e24149a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b532e24149a-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-bmg.xml` (CHUNK `chunk-7b532e24149a-00001-of-00002`)

### Purpose
Defines Intel BMG OA performance metric sets in Mesa: named counter groups, counter math equations, and required OA/FLEX register programming. This is declarative perf metadata consumed by Intel perf tooling/driver paths, not runtime shader code.

### Important symbols and configuration
- Top-level: `<metrics version="1725304531" ...>`.
- Multiple `<set>` blocks for BMG, each with:
  - `chipset="BMG"`, `oa_format="576B_PEC64LL"`, `mdapi_supported_apis="VK OGL OCL IO"`.
  - Stable identifiers: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`.
- Sets visible in this chunk:
  - `RenderBasic`
  - `ComputeBasic`
  - `DepthProfile`
  - `DeviceCacheProfile`
  - `MemoryProfile`
  - `RenderPipeProfile`
  - `RTProfile` (truncated in this chunk)
- Counter schema pattern:
  - `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, MDAPI metadata.
- Equation DSL uses hardware sources/operators like:
  - `GPU_TIME`, `GPU_CLOCK`, `PEC <idx> READ`
  - derived vars like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SliceTotalCount`, `$XeCoreTotalCount`
  - ops `UMUL`, `UDIV`, `FDIV`.
- Register programming:
  - Large `register_config type="OA"` blocks map mux/counter selects via addresses like `0x13000`, `0x133xx`, `0x135xx`, `0x137xx`.
  - Some sets include `register_config type="FLEX"` for extra muxing.

### Dependencies
- Depends on Intel OA infrastructure understanding:
  - PEC counter slots and OA report layout (`576B_PEC64LL`).
  - Runtime availability of derived variables (`$GpuTimestampFrequency`, engine/core/slice counts).
- Depends on MDAPI naming/grouping conventions for external profiler interoperability.

### Integration role
- Acts as chipset-specific metric source-of-truth for BMG in Mesa Intel perf.
- Enables tooling to:
  - program registers per metric set,
  - parse OA reports,
  - compute normalized metrics (percent, bandwidth, occupancy, utilization),
  - expose per-domain views (render, compute, depth, cache, memory, RT).

### Risks / gotchas
- Counter meaning is set-specific: same `symbol_name` can map to different `PEC` indices across sets.
- Derived percentages rely on correct denominator variables and non-zero measurement windows.
- Register tables are dense and error-prone; small address/value mistakes can silently corrupt metrics.
- Cross-set comparisons can be misleading unless sampling setup and equations are aligned.
- Chunk is partial: `RTProfile` is cut at `RT_REQUEST_COLLISION` description, so full RT set cannot be validated from this slice alone.

### Study notes
- Read per-set `register_config` together with counter equations; they are tightly coupled.
- Build a quick map: `{set -> PEC index -> counter symbol}` to avoid index confusion.
- For analysis workflows, prioritize normalized counters (`*_RATE`, `% busy/active/stall`) plus raw volume counters (bytes/events) to separate load vs efficiency.
- In follow-up chunk, confirm remaining RT counters and any additional sets or shared constants.

### Chunk 2: `chunk-7b532e24149a-00002-of-00002`

### `sources/graphics/mesa/src/intel/perf/oa-bmg.xml` (chunk `7b532e24149a-00002-of-00002`)

**Purpose**
- Defines BMG (Battlemage) OA metric sets and raw counter mappings for Intel GPU profiling.
- This chunk covers the tail of one RT-heavy set, then full `VectorEngineProfile`, then `VectorEngineStalls`, ending `</metrics>`.

**Important Symbols / Configuration**
- Metric-set identity fields: `name`, `chipset="BMG"`, `symbol_name`, `underscore_name`, `oa_format="576B_PEC64LL"`, `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter schema is consistent: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, grouping/usage metadata.
- Equation language uses OA primitives and derived vars:
  - Raw reads: `PEC <n> READ`, `GPU_TIME`, `GPU_CLOCK`.
  - Normalization: `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$VectorEngineThreadsCount`, `$VectorEngineTotalCount`.
- `VectorEngineProfile` emphasizes utilization/instruction mix/memory/front-end activity (e.g., `XVE_INST_EXECUTED_*`, `L3_*`, parser busy, memory bytes/rates, TLB misses).
- `VectorEngineStalls` emphasizes stall reason breakdown (e.g., `XVE_STALL_*`, dispatch queue active/stall/resource stall, shared-function hold).
- `register_config` blocks:
  - `type="OA"` programs many mux/select registers (`0x13000+`, plus repeated banks at `0x133xx/0x135xx/0x137xx`).
  - `type="FLEX"` programs flex counters (small register lists per set).

**Dependencies**
- Depends on Intel OA hardware counter infrastructure and register programming model.
- Depends on Mesa Intel perf metric parsing/codegen path that interprets XML equations and emits runtime query definitions.
- MDAPI metadata fields imply downstream consumption by profiling tools/API layers.

**Integration Role**
- Acts as declarative source-of-truth for BMG metric availability, semantics, and hardware programming per metric set.
- Enables selecting specialized passes: broad vector-engine profiling vs stall-focused diagnosis vs RT-focused counters in preceding set tail.

**Risks / Caveats**
- Chunk starts mid-token/mid-set (`cription=...`), so earlier context for that set is missing.
- Stall percentages are not mutually exclusive (“Multiple stall reasons can qualify during the same cycle”): sums can exceed 100%, easy to misread.
- Same logical metric names recur across sets (e.g., `XVE_ACTIVE`, `GPU_BUSY`) but are set-local and can map to different `PEC` indexes/register configs.
- Throughput equations rely on correct time normalization; tooling must handle edge cases like tiny/zero measurement windows.

**Study Notes**
- Compare `VectorEngineProfile` vs `VectorEngineStalls` by `PEC` allocation and OA mux programming to understand pass-specific tradeoffs.
- Track per-counter `mdapi_group` and `mdapi_usage_flags` to see intended UI/analysis surfacing.
- For interpretation, separate:
  - Activity/utilization metrics (`*_ACTIVE`, `GPU_BUSY`),
  - Work-volume metrics (`*_COUNT`, `*_READ/WRITE`),
  - Pipeline pressure/stall metrics (`XVE_STALL_*`, queue stall counters).
