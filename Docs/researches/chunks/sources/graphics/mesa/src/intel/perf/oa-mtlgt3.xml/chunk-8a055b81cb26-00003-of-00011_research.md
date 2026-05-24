### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00003-of-00011)

**Purpose**
- This chunk defines many MTLGT3 OA metric `set`s (`Ext17` through `Ext58`, partial) for Intel GPU performance collection.
- Each set bundles:
  - high-level timing counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)
  - workload-specific counters (L3/LSC/XVE/SLM behavior)
  - low-level `register_config` blocks (`NOA` + `OA`) that program hardware mux/counter routing.

**Important symbols / configuration**
- Repeated metadata fields: `chipset="MTLGT3"`, `mdapi_supported_apis="VK OGL OCL IO"`, per-set `hw_config_guid`.
- Counter equation DSL patterns:
  - `READ`, `UADD` for event-count aggregation across lanes.
  - `UMUL/FDIV` normalization to percentages or rates.
  - Core timing derived from `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$GpuTime`.
- Availability gating is central:
  - `$GtSlice0XeCore{0..3}` and `$GtSlice1XeCore{0..3}`
  - earlier L3-bank availability uses `$SliceMask` bit logic.
- Metric families visible in this chunk:
  - LSC input/output readiness (%), accesses, L3 reads/writes, partial writes, hits.
  - XVE message classes: read/write/fence/atomic/register request/register response.
  - SLM read/write message counts.
- `NOA` programming heavily targets `0x9884/0x9888` sequences; `OA` programming uses `0xD900+` control/mask registers.

**Dependencies**
- Depends on Mesa Intel perf metric infrastructure that parses this XML and emits runtime metric sets.
- Depends on MDAPI-compatible schema fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`, GUIDs).
- Depends on platform symbols/macros (`$GtSlice*`, `$Gpu*`) provided by surrounding metric system/context.

**Integration role**
- Acts as declarative hardware/perf wiring for Meteor Lake GT3 in Mesa’s Intel perf pipeline.
- Provides a large catalog of selectable OA sets for profiling tools and driver query interfaces.
- Pairing pattern indicates mirrored instrumentation for slice0 vs slice1 to cover all XE cores.

**Risks / correctness concerns**
- High copy-paste risk: many near-identical sets with index remapping (`B/C` lane swaps per XE core).
- Misaligned `availability` vs equation lane mapping would silently attribute counters to wrong core/slice.
- `register_config` mistakes (wrong value order/address) can invalidate entire set behavior.
- GUID uniqueness and set-name consistency are critical for tooling interoperability.
- Normalization counters dividing by clocks/time require upstream safeguards for zero/invalid samples.

**Study notes**
- Strong mirrored-pair structure: e.g., `Ext17/18`, `23/24`, `31/32`, `35/36`, `39/40`, `53/54`, `57/58` map slice0 to slice1 variants.
- Some sets are intentionally partial/core-subset focused (e.g., `Ext43/44`, `Ext45/46` cover specific XECore ranges).
- Chunk ends mid-`Ext58` `NOA` table, so full closure/validation of that set is outside this partial view.
