## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk `10fe78dfb9d4-00012-of-00012`)

### Purpose
- Tail of the ARLGT2 OA metric definition file, mostly adding late-stage metric `set`s (`Ext582`…`Ext1010`, `MediaSet1`, `MediaSet2`, `TestOam`).
- Defines counter schemas and hardware programming blobs (`register_config`) for graphics, vector engine, media engines, and test validation paths.

### Important symbols/configuration
- Repeated baseline counters in almost every set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Metric set metadata drives runtime selection: `chipset="ARLGT2"`, `oa_format` (`256B_GENERIC_NOA16` vs `128B_MPEC8_NOA16`), and unique `hw_config_guid`.
- Counter equations use a stack/RPN-style DSL (`READ`, `UMUL`, `UDIV`, `FDIV`) over OA slots (`A/B/C` indices) and shared variables (`$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`).
- Availability gating appears in places (`$GtSlice*`, `$GtSlice*XeCore*`) to bind counters to specific slices/Xe cores.
- Register programming types used:
- `OA`: OA mux/select programming.
- `NOA`: additional observability routing (heavy in some sets like `Ext604`, `TestOam`).
- `FLEX`: extra programmable counter routing for specialized sets (`Ext1000+`).

### Integration role
- Supplies the declarative source consumed by Intel/Mesa perf metric tooling to generate runtime metric catalogs for ARLGT2.
- `mdapi_*` fields (`group`, `usage_flags`, `supported_apis`) map counters to API-visible metric groups and expected usage tiers.
- Media-specific sets (`MediaSet1/2`) switch to media OA format and program media register space (`0x00393xxx`) for VDBOX/VEBOX/GSC visibility.

### Dependencies
- Depends on upstream/shared symbol definitions not in this chunk (`$GpuMaxFrequency`, `$GpuTimestampFrequency`, availability macros).
- Depends on hardware-specific OA/NOA/FLEX register semantics and stable counter-slot mapping.
- Depends on MDAPI/Mesa parser compatibility with equation DSL and metadata fields.

### Risks and correctness hotspots
- High copy/paste density across `Ext1000+` sets increases risk of slot miswiring (same `A n READ` reused across different semantic names).
- Alias naming mismatch is intentional but easy to misread (e.g., `FS` descriptions mapped to `*_PS` symbols).
- Mixed data semantics need care: percent metrics derive from cycle counters normalized by `$GpuCoreClocks`; wrong denominator silently skews results.
- One suspicious entry in this chunk: `XVE_ACTIVE_CYCLES_HS` has `data_type="uint64"`/`units="events"` but `max_equation="100"` (likely inconsistent with neighboring cycle counters).
- `TestOam` includes synthetic/test counters and mixed VISA/MPEC paths; accidental exposure in production workflows could confuse analysis.
- Media and render sets use different OA formats/register spaces; wrong set selection would produce invalid readings.

### Study notes
- Read this region as families:
- `Ext582/583`: depth-stencil fail per ZPIPE slice variants.
- `Ext604`: per-XeCore threadgroup dispatch queue activity with extensive NOA programming.
- `Ext1000–1007`: VectorEngine breakdowns by pipeline, shader stage, RT subtype, stall/active/send, and datatype utilization.
- `Ext1010`: raster/sampler/output-merger pixel flow counters.
- `MediaSet1/2`: media request/busy counters.
- `TestOam`: validation harness set.
- For auditing, validate triplets per metric family: raw event counter, utilization/percent form, and matching FLEX/OA programming in the same set.

