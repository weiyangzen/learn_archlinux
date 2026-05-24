## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (chunk-10fe78dfb9d4-00005-of-00012)

### Purpose
This chunk defines a large run of Intel ARLGT2 OA metric `set` blocks (roughly `Ext77` through `Ext103`, with the chunk ending mid-`Ext103`).  
Each `set` packages:
- metric/counter definitions (names, equations, units, availability)
- hardware programming sequences (`register_config` for `NOA` and `OA`)
- metadata (`hw_config_guid`, `oa_format`, API tags)

### Important symbols/configuration
- Repeated baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ...`)
  - `GpuCoreClocks` (`GPU_CLOCK ...`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks ... $GpuTime UDIV`)
- Per-XeCore counters use operand banks like `B n READ` and `C n READ`, with arithmetic ops (`UADD`, `UMUL`, `FDIV`, `FADD`).
- Availability gating is explicit per core/slice:
  - `$GtSlice0XeCore0..3`
  - `$GtSlice1XeCore0..3`
- `OA` format is consistently `256B_GENERIC_NOA16`; APIs listed as `VK OGL OCL IO`.
- Register programming pattern is consistent:
  - `NOA` writes centered on `0x00009884/0x00009888` (+ setup at `0x00000D04`)
  - `OA` writes centered on `0x0000D9xx` / `0x0000DC40` / `0x0000DD40` / `0x00002B2C`
  - set-specific OA mux masks in `0xD940..0xD97C` where present.

### Metric families seen in this chunk
- Dataport readiness (`DATAPORT_OUTPUT_READY_*`)
- Dataport byte read/write (`DATAPORT_BYTE_READ_*`, `DATAPORT_BYTE_WRITE_*`)
- Dataport texture cache access/hit
- XVE dataport message classes: read/write/atomic
- XVE dataport register request/response counts
- Sampler signals: output ready, memory latency stall, input available, texture cache access/miss
- Thread dispatch stall/input-available

### Dependencies
- Depends on Mesa Intel perf metric XML pipeline (parser/codegen/runtime loader for OA sets).
- Depends on Intel OA/NOA hardware register semantics and ARLGT2 counter routing.
- Depends on MDAPI naming/metadata conventions (`mdapi_group`, `mdapi_usage_flags`, units/types).

### Integration role
This chunk is part of the hardware metric catalog used by Intel perf tooling/runtime to:
1. program OA/NOA multiplexers for a selected metric set,
2. collect OA reports,
3. derive user-facing counters via equation DSL.

### Risks / review points
- High copy-paste sensitivity: many mirrored slice/core sets differ only by bank/index mapping.
- Potential type consistency issues: similar “response count” counters sometimes use `uint64` vs `float`.
- Equation/index mapping errors are easy to introduce (e.g., swapped `B`/`C` lanes across slice0 vs slice1).
- Chunk is partial (starts/ends mid-structure), so completeness/closure of `Ext103` cannot be validated here.

### Study notes
- Best way to audit is by pairwise diff of mirrored sets (`slice0` vs `slice1`, read vs write vs atomic variants).
- Validate that OA mux masks (`D940+`) align with the number/order of equations consuming `B`/`C` lanes.
- Track each `hw_config_guid` as a stable identifier for external tooling compatibility.
