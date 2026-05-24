## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (bytes 1835008–2097152)

### Purpose
This chunk defines many `MTLGT3` OA metric sets (`Ext177`…`Ext203`) for Intel GPU performance telemetry.  
It maps human-readable counters to low-level OA/NOA mux programming and counter equations.

### Important symbols/configuration
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME` scaled by `$GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`GpuCoreClocks / GpuTime`)
- Set metadata fields:
  - `chipset="MTLGT3"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - unique `hw_config_guid` per set
- Counter gating and topology:
  - `availability` guards like `$GtSlice0XeCore*`, `$GtSlice1XeCore*`, `$GtSlice0/$GtSlice1`
- Equations use OA DSL ops (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`), with `B`/`C` lane selections.
- Two register blocks per set:
  - `register_config type="NOA"`: mux/select programming via `0x00009884/0x00009888` and related control writes.
  - `register_config type="OA"`: OA report format/select masks (`0xD900+` range).

### Metric families visible in this chunk
- `Ext177–180`: XVE stall reason percentages per XeCore/thread (ALUWR, BARRIER, INSTFETCH, SBID, CONTROL, etc.).
- `Ext181–184`: XVE instruction issue + PIPESTALL + render cache alloc (`L3NODE0/1`) variants.
- `Ext185–189`: Ray Tracing load/store cache read/write message counts by XeCore.
- `Ext190–191`: Pixel post-process input availability (`CPIPE0..3`) split by slice.
- `Ext192–193`: RT input availability + RT traversal step ray counts by XeCore.
- `Ext195–196`: XVE multiple-pipe-active % + GPGPU dispatch clocks.
- `Ext198–201`: SLM access counters by bank (`BANK0/1`) and slice/XeCore split.
- `Ext202–203`: GPU memory L3 write invalidation counters (`SQIDI0/1`).

### Dependencies / integration role
- Depends on Mesa Intel perf OA infrastructure that parses this XML and emits query configs.
- Hardware-coupled to Meteor Lake GT3 OA/NOA register semantics.
- Integrates with MDAPI-facing metric exposure (names/usages/APIs) for tools/profilers.

### Risks / review points
- High copy-edit risk: many near-identical sets with subtle lane/register differences.
- Lane mapping consistency should be validated (some XeCore mappings are non-sequential and may be intentional).
- OA mask blocks (`0xD940+`) vary by set; wrong masks can silently misdecode reports.
- Availability predicates must match actual topology; otherwise counters may appear on unsupported cores.
- Chunk is partial and ends mid-`Ext203`, so full-set correctness cannot be confirmed here.

### Study notes
- Strong mirror pattern between Slice0 and Slice1 sets: core-index nibble shifts in NOA writes (`0x00x...` vs `0x00Ax/0x00Cx/0x00Ex...` style families).
- To understand one set quickly, trace:
  1. `counter equation` lane usage (`B/C slot`)
  2. corresponding NOA mux writes in `0x9888`
  3. OA `0xD94x` masks defining report packing/unpacking.
