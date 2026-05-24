### `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk `00004/00007`)

**Purpose**
- Defines many `MTLGT2` OA metric sets (`Ext124` through at least `Ext176`) for Intel GPU performance sampling.
- Each `<set>` packages counters plus the exact `NOA`/`OA` register programming needed to collect them.
- This chunk is heavily focused on geometry/fixed-function, HiZ/Z-pipe, command parser, RT pipeline, and Xe-core stall diagnostics.

**Important symbols and configuration**
- Repeated baseline counters in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Counter equations use a stack/RPN-like DSL (`READ`, `UADD`, `UMUL`, `FDIV`, `USUB`) over banks `B`/`C` and GPU globals (for example `$GpuTimestampFrequency`).
- Availability gating is explicit: `$GtSlice0`, `$GtSlice0XeCore0..3` to bind counters to slice/Xe-core presence.
- Metadata ties sets to external tooling: `mdapi_supported_apis`, `mdapi_group`, `mdapi_usage_flags`, `hw_config_guid`.
- Register programming pattern is consistent:
  - `NOA` stream via `0x00009884` selector + `0x00009888` payload.
  - `OA` control/mux registers around `0x0000D900..0x0000D97C`, plus `0xDC40`, `0xDD40`, `0x2B2C`.

**Notable metric families in this chunk**
- `Ext124/126/128`: front-end and geometry pipeline activity (vertex fetch, clipper, stripsfan, rasterizer, URB read/write/cross-slice).
- `Ext130..151`: HiZ/depth/stencil outcomes split by promoted/non-promoted and `ZPIPE0/1`, including ambiguity/pass/fail and latency/fullness indicators.
- `Ext155/156`: command parser engine busy and dispatch/flush counts (compute/render/copy activity visibility).
- `Ext158..171`: ray tracing counters per Xe-core (input rays, closest-hit/miss/any-hit/intersection/callable dispatches, traversal output, quad tests, transform accesses, message stalls/collisions).
- `Ext173..176`: XVE stall breakdown by cause (`ALUWR`, `BARRIER`, `INSTFETCH`, `SBID`, `CONTROL`, etc.) per Xe-core.

**Dependencies and integration role**
- Depends on Mesa Intel perf query infrastructure that parses this XML and emits runtime OA query descriptors.
- Depends on MTLGT2 hardware register semantics; these values are hardware-generation specific.
- Consumed by drivers/tools exposing MDAPI-compatible metric sets for Vulkan/OpenGL/OpenCL/IO profiling.
- Likely cross-references globals/macros (`$GpuMaxFrequency`, `$GtSlice0XeCore*`) defined elsewhere in the same XML.

**Risks**
- High copy/paste surface across near-identical per-core/per-pipe sets; easy to introduce off-by-one bank/register mistakes.
- Unit semantics vary (`events`, `percent`, `bytes`) while equations are bitfield/weighted sums; misinterpretation risk is high.
- Register config fragility: wrong `NOA` sequence or OA mux mask can silently produce invalid metrics.
- Chunk ends mid-definition (`Ext176` truncated), so this view is incomplete for final validation.

**Study notes**
- Read sets as templates: same logical metric replicated across Xe-core indices by changing `availability` and select fields.
- For verification, compare sibling sets (`Ext159/161/163/165/167/169`) to confirm only intended opcode/select deltas change.
- When debugging a metric, inspect both equation and its paired `NOA`/`OA` config; either side can be the source of bad data.
