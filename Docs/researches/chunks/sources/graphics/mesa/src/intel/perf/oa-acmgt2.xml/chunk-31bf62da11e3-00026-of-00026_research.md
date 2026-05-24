## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00026-of-00026`)

**Purpose**
- Final part of ACMGT2 OA metric definitions for Intel Vector Engine.
- Defines multiple metric `set`s (tail of previous set, then `VectorEngine39`, `VectorEngine40`, `VectorEngine41`) and closes `</metrics>`.
- Encodes how raw OA counters (`A n READ`, `GPU_TIME`, `GPU_CLOCK`) are turned into user-facing performance counters.

**Important symbols/configuration**
- Common baseline counters in each set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- `VectorEngine39`: ALU/XMX execution slot counters and utilization splits (`FP16/FP32/FP64/INT16/INT32/MATH/XMX_*`, ALU0/ALU1).
- `VectorEngine40`: SEND-pipe instruction execution counters and per-shader-stage utilization (`ASYNC_CS`, `CS`, `DS`, `GS`, `HS`, `MS`, `PS/FS`, `TS`, `VS`).
- `VectorEngine41`: GS/MS/TS-focused stall + ALU0/ALU1 execution/utilization counters.
- Formula pattern:
  - Raw events: `equation="A <idx> READ"`.
  - Utilization percentages: `A <idx> READ $EuCoresTotalCount UDIV 100 UMUL $GpuCoreClocks FDIV`.
- Hardware binding:
  - `chipset="ACMGT2"`, per-set `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.
  - Per-set `register_config` blocks for `OA` and `FLEX` (FLEX values differ by set; OA block mostly repeated).

**Dependencies**
- Depends on runtime symbol table variables like `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$GpuCoreClocks`, `$GpuTime`.
- Depends on OA/FLEX register programming matching each `hw_config_guid`.
- Consumed by Intel/Mesa OA metric infrastructure and MDAPI-style grouping/usage metadata (`mdapi_group`, `mdapi_usage_flags`).

**Integration role**
- Provides preset metric groups for profiling tools to switch between different Vector Engine views:
  - stall-focused,
  - ALU/XMX-type mix,
  - SEND-pipeline stage attribution,
  - GS/MS/TS specialization.
- Enables higher-level tooling to expose both absolute event counts and normalized percentages.

**Risks / caveats**
- Division-based metrics can be unstable if denominators are near zero (`GpuTime`, `GpuCoreClocks`, core counts).
- Naming aliasing (`FS` counter names mapped to `*_PS` symbols) can confuse downstream mapping if consumers assume strict stage-name parity.
- Tight coupling between `A` index meaning and FLEX programming; any mismatch silently corrupts interpretation.
- Repeated OA configs across sets increase copy/paste drift risk when updating.

**Study notes**
- Treat each `set` as a distinct mux/programming profile; compare only metrics captured under the same `hw_config_guid`.
- When debugging odd utilization, verify denominator symbols and whether the capture had non-zero GPU active time/clocks.
- For cross-set analysis, first map which execution domains each set targets (ALU/XMX vs SEND vs GS/MS/TS).
