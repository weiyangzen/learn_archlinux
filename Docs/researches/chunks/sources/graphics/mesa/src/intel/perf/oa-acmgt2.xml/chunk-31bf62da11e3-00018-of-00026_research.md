### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00018-of-00026`)

**Purpose**
- Defines many ACMGT2 OA metric sets for ray tracing (`RayTracing24` through at least `RayTracing49` in this chunk), mapping hardware counters to human/MDAPI-exposed metrics.
- Encodes both metric formulas and the low-level `NOA`/`OA` register programming required to collect them.

**Important symbols/config**
- Common baseline counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency` using `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `GPU_TIME`, `GPU_CLOCK`.
- Ray-tracing counter families shown:
  - `RT_INSTANCE_NODE_RAY_COUNT_XECORE*`
  - `RT_INTERNAL_NODE_RAY_COUNT_XECORE*`
  - `RT_TRAVERSAL_STEP_RAY_COUNT_XECORE*`
  - `RT_QUAD_LEAF_RAY_COUNT_XECORE*`
  - `RT_PROCEDURAL_NODE_RAY_COUNT_XECORE*`
  - `RT_TRAVERSAL_OUTPUT_RAY_COUNT_XECORE*` (multi-xecore in one set for `RayTracing49`)
- Availability gating is per core/slice macro (examples: `$GtSlice4XeCore0`, `$GtSlice5XeCore3`), with `mdapi_hw_unit_type="dualsubslice"`.
- Each set has unique `hw_config_guid`, same `chipset="ACMGT2"`, and broad `mdapi_supported_apis="VK OGL OCL IO"`.

**Dependencies**
- Depends on OA expression engine semantics (`READ`, `UADD`, `UMUL`, `UDIV`) and macro resolution (`$...` tokens).
- Depends on Intel OA/NOA register interface (notably repeated writes to `0x9884/0x9888`, plus OA mux/control registers like `0xD900..0xD97C`).
- Depends on MDAPI metadata consumers (`mdapi_group`, `mdapi_usage_flags`) for tooling/UI grouping.

**Integration role**
- This is data-driven metric definition input for Intel perf query generation in Mesa: runtime can select a set by GUID/name and program registers to sample RT pipeline behavior per XeCore availability.
- The repeated per-xecore sets indicate hardware-topology-specific variants rather than one generic RT metric definition.

**Risks / maintenance concerns**
- High copy/paste density across adjacent sets risks silent drift (wrong `availability`, wrong XECORE suffix, or stale register values).
- Register blobs are opaque and hard to validate by inspection; small hex edits can completely change measured signals.
- Metadata consistency risk: symbol/name/underscore/guid must stay aligned; mismatch can break lookup or external profiling tools.
- Chunk is partial and ends mid-`RayTracing49` OA config, so full-set completeness cannot be verified from this slice alone.

**Study notes**
- Compare same metric family across consecutive sets to infer what changes are topology-driven (`availability`, specific NOA values) vs invariant (`GpuTime` formulas, OA register templates).
- `RayTracing49` is structurally different: aggregates traversal-output counters for multiple xecores in one set; worth contrasting with one-xecore-per-set pattern in `RayTracing24`–`48`.
- Practical review strategy: validate `(counter equation lanes) <-> (NOA mux programming)` pairing and confirm each XECORE macro matches the intended slice/core mapping.
