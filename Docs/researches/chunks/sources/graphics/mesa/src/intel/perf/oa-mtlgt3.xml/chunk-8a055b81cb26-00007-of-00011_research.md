## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk `00007/00011`)

### Purpose
This chunk defines multiple **MTLGT3 OA metric sets** (`Ext154` through partial `Ext176`) for Intel GPU performance telemetry.  
Each `<set>` packages:
- human/API metadata (`name`, `symbol_name`, `mdapi_supported_apis`, `hw_config_guid`)
- counter formulas (`equation`, `units`, `semantic_type`, `availability`)
- low-level programming payloads (`register_config type="NOA"` and `type="OA"`)

### Important symbols/configuration seen
- Common baseline counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- Equation DSL patterns:
  - `GPU_TIME 0 READ ... UDIV`, `GPU_CLOCK 0 READ`
  - `B/C <idx> READ` with `UADD`, `UMUL`, `FDIV`
- Availability gating:
  - `$GtSlice0`, `$GtSlice1`, `$GtSlice*XeCore*` controls per-slice/per-XeCore exposure.
- Register programming structure:
  - Heavy NOA mux programming via `0x00009884`/`0x00009888` sequences
  - OA control/mask registers at `0x0000D900+` (including `D940..D97C` masks in many RT/XVE sets)
- API-facing metadata:
  - `mdapi_supported_apis="VK OGL OCL IO"` across sets
  - unique `hw_config_guid` per set for selection/lookup

### Thematic groups in this chunk
- `Ext154`: HiZ/IZ subspan latency + IZ output readiness (slice0/1 split).
- `Ext155–156`: command parser busy/dispatch/flush (compute/render/copy engines).
- `Ext158–170`: ray tracing metrics, often split into slice0 variants then slice1 variants:
  - input ray count
  - closest-hit / miss / any-hit / callable / intersection thread dispatch
  - traversal output ray count
- `Ext171–172`: RT pipeline detail counters:
  - quad-test count, transform count, request collision, message stall
- `Ext173–176` (partial): XVE stall diagnostics by reason (ALU writeback, barrier, inst fetch, SBID, control, shared-function hold) per XeCore.

### Dependencies and integration role
- Depends on Intel OA/NOA hardware counter routing semantics and Mesa’s metric equation interpreter.
- Acts as a **declarative source** for runtime metric-set selection/programming in Intel perf tooling (and MDAPI-facing integrations).
- `hw_config_guid` + set name/symbol are key integration anchors for external profiler/UI mapping.

### Risks / quality concerns in this chunk
- Very high copy/paste density across near-duplicate sets (slice0 vs slice1) increases risk of:
  - wrong `availability` guard
  - wrong register lane/index pairing (`B/C` index mismatch)
  - stale GUID or symbol drift
- Semantic consistency risk:
  - some counters described as “Percentage of time” but stored as `uint64`/`events` (e.g., RT request collision), while others use `float`/`percent`; this may be intentional but is easy to misinterpret downstream.
- OA mask blocks (`D940..D97C`) vary by set; incorrect bitmask would silently corrupt readings.
- Chunk is truncated at `Ext176` NOA block end, so full set integrity cannot be verified from this slice alone.

### Study notes
- Treat each `Ext###` as a hardware-programming profile + formula bundle, not just formulas.
- For review/debug, diff adjacent slice-paired sets (`Ext159` vs `Ext160`, `Ext171` vs `Ext172`, etc.) to verify only expected lane/slice remapping changed.
- Build a quick cross-check matrix: `{counter symbol -> equation source index -> availability -> NOA mux pattern}` to catch silent mapping errors.
