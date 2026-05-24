## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk `00002-of-00012`)

### Purpose
This chunk defines a large block of **ARLGT2 OA metric sets** for Intel GPU performance telemetry. It maps symbolic counters to OA/NOA/FLEX register programming and expression equations, mainly for thread-dispatch, memory/dataport, L3, load-store cache, and SLM profiling.

### Important symbols/configuration
- Metric sets in this chunk include:
  - `TDL4`, `TestOa`, `ComputeOverview`
  - `DataportWrites`, `DataportReads`
  - `L1ProfileSlmBankConflicts`
  - `LoadStoreCacheProfile_XeCore0`, `LoadStoreCacheProfile_XeCore3`
  - `SLMProfile_XeCore0`, `SLMProfile_XeCore3`
  - `Ext1`, `Ext3`, `Ext4`, `Ext5`, partial `Ext6`
- Common set metadata:
  - `chipset="ARLGT2"`
  - `oa_format="256B_GENERIC_NOA16"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - Unique `hw_config_guid` per set
- Common baseline counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - Raw reads from OA slots (`A n READ`, `B n READ`, `C n READ`)
  - Arithmetic ops (`UADD`, `UMUL`, `UDIV`, `FDIV`, `FMUL`, `UGT`)
  - Variables/macros (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$SliceTotalCount`, `$GtSlice*XeCore*`)
- Availability gating:
  - Per-core/slice conditions (e.g., `$GtSlice1XeCore3`)
  - Slice-mask bit tests (escaped XML shifts/ands like `&lt;&lt; AND`)
- Register programming blocks:
  - Extensive `register_config type="NOA"` sequences for mux/programming
  - `register_config type="OA"` selector/mask setup
  - Some sets also use `register_config type="FLEX"`

### Dependencies
- Depends on Mesa Intel perf metric ingestion for:
  - XML parsing
  - equation evaluation
  - register programming upload for OA streams/queries
- Depends on ARLGT2 hardware counter layout and correct NOA/OA register semantics.
- MDAPI-facing fields (`mdapi_group`, `mdapi_usage_flags`, hw unit type) suggest downstream tooling/UI grouping dependencies.

### Integration role
- Provides **hardware-specific metric recipes** used by Intel perf query paths.
- Supports both:
  - general overview sets (`ComputeOverview`)
  - focused diagnostic sets (`Dataport*`, `L1Profile*`, `SLMProfile`, `Ext*`)
  - validation/test instrumentation (`TestOa`)
- Enables per-XeCore/per-slice visibility by duplicating sets with different availability/register mappings.

### Risks / caveats
- High copy-paste volume across XeCore variants increases drift risk (formula/register mismatch between `_XeCore0` and `_XeCore3` versions).
- Availability masks and slice/core selectors are easy to misconfigure; wrong gating can silently report invalid counters.
- Unit interpretation needs care:
  - several “BW” counters divide bytes by `GpuTime`; scaling conventions (ns->GB/s) are implicit in ecosystem, not obvious in formula text alone.
- NOA/OA programming is brittle; small register sequence changes can invalidate entire set behavior.
- Chunk is partial and starts/ends mid-structure, so full cross-set consistency can’t be confirmed here.

### Study notes
- Treat each set as: **metadata + equations + register programming**; all three must align.
- `TestOa` is useful as a sanity/reference set for expected fixed values in specific query modes.
- For future review, compare duplicated families (`LoadStoreCacheProfile_*`, `SLMProfile_*`) with a diff tool to catch unintended divergence.
- Next chunk likely continues `Ext6` NOA sequence (truncated here), so this section is not a complete set definition.
