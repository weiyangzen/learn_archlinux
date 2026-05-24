## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk-374527bcb5db-00003-of-00007)

### Purpose
This chunk defines many **MTLGT2 OA metric sets** (`<set name="Ext77">` through at least `Ext123`) for Intel GPU performance collection. Each set packages counters plus register programming (`NOA`/`OA`) to expose a focused telemetry theme (Dataport, Sampler, Thread Dispatch, AMFS/Color Pipe, cache behavior, shader/threadgroup flow).

### Important symbols and configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` from `GPU_TIME`
  - `GpuCoreClocks` from `GPU_CLOCK`
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`
- Per-set identity/config:
  - `chipset="MTLGT2"`, `symbol_name`, `underscore_name`, `hw_config_guid`
  - `mdapi_supported_apis="VK OGL OCL IO"`
- Counter equations use OA lanes/register groups like `B n READ`, `C n READ`, with `UADD/FADD/UMUL/FDIV`.
- Availability gates are heavily used:
  - Per-core: `$GtSlice0XeCore0..3`
  - Slice/l3-node masks: e.g. `$SliceMask ... << AND`, `$GtSlice0`
- Register programming pattern:
  - `NOA` stream mostly through `0x00009884` selector + `0x00009888` payload
  - `OA` control/mux at `0x0000D9xx`/`0x0000DC40`/`0x0000DD40`/`0x00002B2C`
  - Distinct OA bitmasks per set determine exposed signals.

### Dependencies
- Depends on Mesa Intel OA metric parser/evaluator that understands:
  - XML schema (`set`, `counter`, `register_config`)
  - Equation VM ops (`READ`, `UMUL`, `FDIV`, etc.)
  - runtime vars (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, availability vars).
- Depends on hardware support for exact NOA/OA register addresses and MTLGT2 signal routing.
- MDAPI consumers rely on `symbol_name`, `mdapi_group`, `mdapi_usage_flags`, and `hw_config_guid`.

### Integration role
This is a data-driven hardware metric catalog consumed by Intel perf infrastructure in Mesa/MDAPI tooling. These sets are selected at runtime to program OA/NOA blocks and compute user-visible counters for profiling across graphics/compute workloads.

### Risks / gotchas
- High copy/paste surface: per-core variants (`Ext104`..`Ext107`, etc.) can drift or map wrong B/C lanes.
- Mixed numeric semantics (`uint64` vs `float`) and different arithmetic ops can cause subtle scaling/precision issues.
- Availability expressions are critical; wrong masks can expose invalid counters on unsupported units.
- Register payloads are opaque and brittle; a single wrong hex value can silently corrupt a metric set.
- Chunk is partial (starts/ends mid-config), so full-set validation is not possible from this slice alone.

### Study notes
- Logical families in this chunk:
  - Dataport readiness/bytes/messages/atomics/register requests/responses (`Ext77`, `79`, `80`, `83`, `85`, `87`, `91`, `93`, `94`, `97`)
  - Sampler behavior (output ready, latency stall, cache access/miss) (`Ext98`, `100`, `102`)
  - Thread dispatch health/queues/PS activity (`Ext101`, `113`, `116`)
  - Async GPGPU/Task thread exits and threadgroup counts (`Ext104`..`107`)
  - Pixel post-process / AMFS / color-pipe / render-cache interactions (`Ext118`, `120`, `122`, `123`)
- Useful review tactic: diff adjacent per-core sets and verify only intended core-selector and lane remaps change.
