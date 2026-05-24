## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00005-of-00026`)

### Purpose
This chunk defines a large run of Intel ACMGT2 OA metric sets (`Dataport22` through at least `Dataport41`) focused on Dataport traffic behavior per XeCore/dualsubslice, plus shared GPU timing baselines.

### Important symbols and configuration
- Repeated baseline counters in each set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`, capped by `$GpuMaxFrequency`)
- Set metadata pattern:
  - `chipset="ACMGT2"`
  - unique `hw_config_guid` per set
  - `mdapi_supported_apis="VK OGL OCL IO"`
- Dataport metric families visible in this chunk:
  - `DATAPORT_BYTE_READ_XECORE*` (bytes via summed B counters * 64)
  - `DATAPORT_BYTE_WRITE_XECORE*` (bytes via counter * 32)
  - `XVE_DATAPORT_REGISTER_REQUEST_COUNT_XECORE*`
  - `XVE_DATAPORT_REGISTER_RESPONSE_COUNT_XECORE*`
  - `DATAPORT_TEXTURE_CACHE_ACCESS_XECORE*`
  - start of `DATAPORT_TEXTURE_CACHE_HIT_XECORE*` at chunk end
- Per-counter gating uses availability macros like `$GtSlice{2..5}XeCore{0..3}` to map each metric to a specific slice/core instance.
- Each set includes large `register_config` blocks:
  - `type="NOA"`: long address/value programming sequences (notably `0x00009884`, `0x00009888`, `0x00000D04`)
  - `type="OA"`: OA mux/format control (e.g., `0x0000D900+`, `0x0000D940+` masks), with patterns differing by set group (`0xF0800000` vs `0x00800000`).

### Dependencies
- Depends on Intel OA metric expression engine tokens (`READ`, `UADD`, `FADD`, `UMUL`, `UDIV`, `FDIV`) and variable substitution (`$...`).
- Depends on platform topology symbols (`$GtSlice*XeCore*`) and frequency symbols (`$GpuTimestampFrequency`, `$GpuMaxFrequency`) defined outside this chunk.
- Depends on Mesa Intel perf/MDAPI ingestion of XML metadata (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`).

### Integration role
- Provides hardware-programmable metric presets (set-level register recipes + equations) for profiling Dataport behavior on ACMGT2.
- Enables tools to select a set by GUID/name, program OA/NOA registers, then decode OA reports into human-readable counters.

### Risks
- High copy/paste fragility: many near-identical sets with small hex/value differences.
- Type/op consistency risk: some response counters are `float` with `FADD/FDIV`, while similar counters elsewhere use integer math/types; accidental mismatch would skew reported values.
- Register programming is opaque and hardware-stepping sensitive; incorrect ordering/value can silently invalidate metrics.
- Chunk is partial (starts/ends mid-file), so cross-set invariants cannot be fully confirmed here.

### Study notes
- Treat this as a templated matrix: metric family × XeCore lane × slice group.
- For review, diff adjacent sets (`Dataport29` vs `30`, `32` vs `33`, etc.) to isolate intentional deltas (equations, OA masks, NOA payloads).
- Validate counter math paths by family:
  - byte read/write scaling factors (`64`, `32`)
  - request/response aggregation (+ optional divide by 2)
  - cache access/hit raw event counts.
