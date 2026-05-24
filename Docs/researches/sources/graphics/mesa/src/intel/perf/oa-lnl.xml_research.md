# Research: sources/graphics/mesa/src/intel/perf/oa-lnl.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/perf/oa-lnl.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-lnl.xml/chunk-c4b52f273aed-00001-of-00002_research.md` |
| 2 | 262144-335004 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/perf/oa-lnl.xml/chunk-c4b52f273aed-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c4b52f273aed-00001-of-00002`

## `sources/graphics/mesa/src/intel/perf/oa-lnl.xml` (chunk `00001/00002`)

### Purpose
- Hardware metrics definition for Intel `LNL` OA performance queries.
- Declares multiple metric sets (`RenderBasic`, `ComputeBasic`, `DepthProfile`, `DeviceCacheProfile`, `MemoryProfile`, `RenderPipeProfile`, partial `RTProfile`) with counters, equations, and register programming blocks.
- Bridges raw OA/PEC counter streams into named, typed, API-facing metrics (including MDAPI metadata).

### Important symbols and configuration
- Root metadata: `metrics version="1725302004"`, per-set `hw_config_guid`, `oa_format="576B_PEC64LL"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter schema fields used consistently: `symbol_name`, `data_type`, `units`, `semantic_type`, `equation`, `mdapi_group`, `mdapi_usage_flags`.
- Equation DSL primitives seen: `READ`, `PEC <idx>`, `GPU_TIME`, `GPU_CLOCK`, `UMUL`, `UDIV`, `FDIV`; runtime vars like `$GpuTime`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$SliceTotalCount`, `$XeCoreTotalCount`, `$VectorEngineTotalCount`.
- Register programming blocks:
  - `register_config type="OA"`: large address/value maps (notably `0x13000+` mux/select and repeated `0x133xx/0x135xx/0x137xx` banks).
  - `register_config type="FLEX"` present in some sets (e.g., `RenderBasic`, `ComputeBasic`).

### Dependencies
- Depends on LNL OA hardware register layout and PEC event index meanings.
- Depends on metric-evaluation runtime that understands this equation language and system variables.
- MDAPI-related fields indicate coupling to Intel metrics/telemetry consumers expecting those groups/flags/units.

### Integration role
- Acts as declarative source for perf query set generation in Mesa Intel perf stack.
- Provides domain-focused presets:
  - `RenderBasic`/`ComputeBasic`: broad overview counters.
  - `DepthProfile`, `DeviceCacheProfile`, `MemoryProfile`, `RenderPipeProfile`: subsystem-deep diagnostics.
  - `RTProfile` (partial in this chunk): ray-tracing pipeline observability.

### Risks
- High maintenance risk: raw numeric PEC IDs and register values are brittle across hardware revisions/steppings.
- Consistency risk: same metric names across sets but with different PEC mappings can cause misreads if wrong set is selected.
- Derived-metric correctness risk: throughput/percent equations rely on timing and normalization variables being valid/non-zero.
- Chunk is truncated mid-`RTProfile` OA register list, so full set completeness/closure cannot be verified from this half alone.

### Study notes
- Compare same symbol across sets to understand workload-specific remapping (e.g., cache/memory counters differ by profile).
- Treat OA register tables as generated data; verify generation source/tooling in adjacent Mesa perf files before manual edits.
- In chunk 2, confirm:
  - remaining `RTProfile` counters/registers,
  - any additional sets,
  - file termination and XML integrity.

### Chunk 2: `chunk-c4b52f273aed-00002-of-00002`

### `sources/graphics/mesa/src/intel/perf/oa-lnl.xml` (CHUNK `chunk-c4b52f273aed-00002-of-00002`)

**Purpose**
- Defines Intel LNL OA metric sets near file end, especially `VectorEngineProfile` and `VectorEngineStalls`.
- Encodes both metric metadata (`counter` entries) and low-level programming (`register_config` for `OA`/`FLEX`) needed to collect those counters.

**Important symbols/configuration**
- Set-level identifiers:
  - `chipset="LNL"`, `oa_format="576B_PEC64LL"`, `mdapi_supported_apis="VK OGL OCL IO"`.
  - Stable IDs via `hw_config_guid` per set.
- Core counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GPU_BUSY`.
- `VectorEngineProfile` focus:
  - Instruction/cache activity (`ICACHE_HIT/MISS`, many `XVE_INST_EXECUTED_*` variants).
  - Pipe utilization (`XVE_MULTIPLE_PIPE_ACTIVE`, `XVE_PIPE_ALU0_AND_ALU1_ACTIVE`, etc.).
  - Memory/cache/front-end signals (`L3_*`, command parser busy/dispatch, memory byte read/write/rate, `TLB_MISS`).
- `VectorEngineStalls` focus:
  - Stall taxonomy (`XVE_STALL_*`: `ALUWR`, `BARRIER`, `CONTROL`, `INSTFETCH`, `PIPESTALL`, `SBID`, `SENDWR`, etc.).
  - Queue pressure and resource stall counters for thread dispatch queues.
- Equation language:
  - Stack/RPN-like ops (`READ`, `UMUL`, `UDIV`, `FDIV`) over `PEC <idx>` streams and variables like `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$GpuCoreClocks`, `$GpuTime`.
- Register programming:
  - Dense `OA` mux setup at `0x13000..0x130FC` plus replicated blocks `0x133xx/0x135xx/0x137xx`.
  - `FLEX` register writes (`0xE458`, `0xE558`, `0xE658`, `0xE758`, etc.), sometimes all zeroed depending on set.

**Dependencies**
- Depends on platform constants/variables resolved outside this chunk (`$GpuTimestampFrequency`, `$VectorEngineThreadsCount`, `$VectorEngineTotalCount`, etc.).
- Depends on OA counter infrastructure understanding `PEC` indices and applying this register mux config correctly.
- Depends on MDAPI consumers honoring declared groups/usage flags/unit semantics.

**Integration role**
- This XML is declarative input for Intel/Mesa perf metric generation and runtime OA query setup on Lunar Lake.
- Each set couples human-facing metric names/descriptions to exact hardware selector programming and normalization formulas.

**Risks**
- `PEC` index or register-address mismatches silently corrupt derived metrics.
- Percent metrics normalize by topology variables; wrong device enumeration (`EuCores`, `XeCore`, engine counts) skews all rates.
- Unit interpretation risk (e.g., `gbps` equations rely on `$GpuTime` scaling conventions defined elsewhere).
- Chunk begins mid-line, so one preceding register entry/context is truncated in this view.

**Study notes**
- Read these sets as: `counter equation -> required PEC slot -> OA register map selecting that slot`.
- Compare `VectorEngineProfile` vs `VectorEngineStalls` to separate throughput/utilization diagnosis from stall root-cause diagnosis.
- The repeated `0x133/0x135/0x137` patterns suggest multi-slice/engine programming symmetry; verify with full-file earlier sets for mapping conventions.
