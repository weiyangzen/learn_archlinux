### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00009-of-00026)

**Purpose**
- This chunk defines a large block of Intel OA metric `<set>` entries for chipset `ACMGT2`, focused on `L1Cache*` telemetry.
- It encodes both human-facing metric metadata and low-level OA/NOA register programming required to collect those metrics.

**Important symbols/configuration**
- Repeated baseline counters in each set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`, bounded by `$GpuMaxFrequency`)
- Metric families visible in this chunk:
  - `LOAD_STORE_CACHE_ACCESS_XECORE*` (`L1Cache13`–`L1Cache16`)
  - `LOAD_STORE_CACHE_PARTIAL_WRITE_COUNT_XECORE*` (`L1Cache17`–`L1Cache20`)
  - `LOAD_STORE_CACHE_HIT_XECORE*` (`L1Cache21`–`L1Cache28`)
  - `SLM_BANK_CONFLICT_COUNT_XECORE*` (`L1Cache29+`)
- Per-core availability gating uses symbols like:
  - `$GtSlice2XeCore0` … `$GtSlice5XeCore3`
- Hardware config identity per set:
  - `hw_config_guid` is unique per set.
- Register programming patterns:
  - Large `register_config type="NOA"` blocks using `0x00009884/0x00009888` mux programming plus `0x00000D04`.
  - `register_config type="OA"` blocks program OA control registers (`0xD900+`, sometimes `0xD940..0xD97C` mask tables).

**Dependencies**
- Depends on Mesa Intel perf metric XML schema and expression VM operators (`READ`, `UADD`, `UMUL`, `UDIV`).
- Depends on predefined variables/macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*XeCore*`).
- Depends on OA/NOA hardware register semantics specific to `ACMGT2`.
- Metadata fields (`mdapi_*`) indicate downstream use by Metrics Discovery / tooling layers.

**Integration role**
- Serves as declarative source data used by Intel perf metric generation/loading in Mesa.
- Bridges high-level metric names/groups (`mdapi_group="L1Cache"`, usage flags) with exact register mux recipes needed for sampling on ACM GT2 parts.

**Risks / gotchas**
- Extremely repetitive register sequences create high copy/paste risk (wrong XeCore lane, wrong mux value, or wrong availability gate).
- Minor OA config deltas across sets (`0x00800000` vs `0xF0800000`, extra `0xD940..0xD97C`) imply mode differences; misalignment would silently skew measurements.
- Metric equations for SLM conflicts are dense weighted sums; operand ordering/weights are error-prone.
- Chunk is partial (starts mid-context, ends mid-`L1Cache36` equation), so full validation needs neighboring chunks.

**Study notes**
- Read this as a template matrix: metric family × slice/core partition, with largely shared boilerplate plus targeted NOA mux values.
- For auditing, compare sets in pairs (e.g., XeCore0/1 vs XeCore2/3) and verify only intended fields change:
  - `availability`
  - counter symbol/name suffixes
  - NOA mux addresses/values
  - OA mask blocks where present.
