### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk `...00007-of-00007`)

**Purpose**
- This tail chunk defines additional OA metric sets for `MTLGT2` (`Ext1006`, `Ext1007`, start of `Ext1010`) and closes `</metrics>`.
- It maps raw OA/FLEX register streams into named counters (time, clocks, shader-pipe activity, sampler/output events) for MDAPI-exposed performance analysis.

**Important symbols/configuration**
- Common baseline counters across sets:
  - `GpuTime`: `GPU_TIME ... $GpuTimestampFrequency` conversion to ns.
  - `GpuCoreClocks`: `GPU_CLOCK 0 READ`.
  - `AvgGpuCoreFrequency`: derived from `GpuCoreClocks / GpuTime`, bounded by `$GpuMaxFrequency`.
- `Ext1006` focus:
  - SEND-pipe execution counts by stage (`VS/TS/FS/MS/HS/GS/DS/CS/ASYNC CS/ALL`) via `A <idx> READ`.
  - Matching utilization counters normalize by `$EuCoresTotalCount` and `$GpuCoreClocks`.
  - OA + FLEX register programming present; FLEX addresses include `0xE458..0xE758`, `0xE45C`.
- `Ext1007` focus:
  - Geometry/task/mesh-centric activity and stalls (`XVE_ACTIVE_GS`, `XVE_STALL_GS`, cycle variants).
  - ALU0/ALU1 execution and utilization split for GS/MS/TS.
  - Distinct FLEX programming (`0xE458=0x00045044`, etc.).
- `Ext1010` (partial in chunk):
  - Pixel/sampler/raster/output-merger throughput counters: `SAMPLER_2X2_READ`, `PIXEL_WRITE`, `PIXEL_BLEND`, `RASTERIZER_SAMPLE_OUTPUT`, `POSTPS_DEPTH_STENCIL_ALPHA_TEST_FAIL`.
  - Uses `A <idx> READ 4 UMUL` pattern to convert 2x2 block counters to texel/pixel totals.

**Dependencies**
- Relies on the OA equation interpreter tokens (`READ`, `UMUL`, `UDIV`, `FDIV`) and runtime variables (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`).
- Depends on correct hardware mux programming via `<register_config type="OA">` and `<register_config type="FLEX">`.
- Metadata coupling to MDAPI: `mdapi_supported_apis`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.

**Integration role**
- Provides low-level metric-set definitions consumed by Intel/Mesa perf query infrastructure to expose MTLGT2 telemetry to tools/APIs (VK/OGL/OCL/IO pathways indicated at set level).
- Set-level GUIDs (`hw_config_guid`) act as stable identifiers for tooling/config selection.

**Risks**
- Counter correctness is highly sensitive to FLEX/OA register values; wrong mux mapping silently mislabels events.
- Utilization formulas can be misinterpreted if denominator semantics (`GpuCoreClocks * EuCores`) are not aligned with actual active-domain clocks.
- Stage labeling consistency risk: counter name uses `FS` while symbol uses `..._PS` in `Ext1006`, which can confuse consumers.
- This is a partial-view chunk: `Ext1010` likely continues earlier/later, so full set semantics are not fully visible here.

**Study notes**
- Group counters by equation source index (`A 7`, `A 8`, etc.) to trace which raw accumulator each metric derives from.
- Verify each `Ext` set as a separate mux profile: same top-level GPU counters, different FLEX programming and thematic event families.
- Cross-check MDAPI group/usage flags with intended dashboard tiers (`Tier1` vs `Tier3`) when building analysis views.
