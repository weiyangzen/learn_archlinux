## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-bdw.xml` (chunk-8b61c12e590b-00002-of-00004)

### Purpose
This chunk defines multiple **Broadwell (BDW) OA metric sets** and their hardware programming blocks. It focuses on:
- EU/pipeline activity and shader-thread counters.
- L3/GTI/Data Port throughput and stall diagnostics.
- Specialized coalescing metrics for Data Port reads/writes.
- Per-set register programming (`NOA`, `OA`, `FLEX`) required to collect each metric set.

### Important Symbols and Configuration
- `<set ...>` blocks include key identifiers:
  - `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="BDW"`, `mdapi_supported_apis`.
- Repeated core counters appear in many sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `EuActive`, `EuStall`, shader thread counts (`VsThreads`, `PsThreads`, etc.).
- Metric equation DSL patterns:
  - `A/B/C <idx> READ`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`, arithmetic ops (`UADD`, `USUB`, `UDIV`, `FDIV`, `UMUL`, `UMIN`), and references like `$GpuCoreClocks`, `$ShaderMemoryAccesses`.
- Availability gates:
  - `$SubsliceMask`, `$SliceMask`, and `true $QueryMode &&` constrain when counters are valid.
- Register programming:
  - Dense `NOA` address/value sequences (mostly `0x00009888` stream + control writes).
  - `OA` mux/register masks (`0x000027xx` region).
  - `FLEX` PMON config (`0x0000E45x` etc.).

### Dependencies
- Depends on the OA metric evaluation engine understanding the equation DSL and variable substitution (`$...` symbols).
- Depends on hardware topology/runtime state for mask-gated counters (`SliceMask`, `SubsliceMask`).
- Depends on consumers that map `mdapi_*` metadata to API/tool visibility and grouping.

### Integration Role
- This is a declarative metrics source for Intel BDW performance tooling in Mesa’s Intel perf stack.
- It bridges low-level counter mux programming and high-level named metrics exposed to profiling consumers (grouped by EU/L3/GTI/Data Port domains).
- Coalescing sets (`DataPortReadsCoalescing`, `DataPortWritesCoalescing`) add derived efficiency ratios used for memory access quality analysis.

### Risks / Quality Concerns
- Several ratios divide by event counters (for example cache-line denominators) without explicit zero guards in equations; runtime handling must prevent divide-by-zero artifacts.
- Some counter naming/descriptions look copy-paste inconsistent (for example labels saying “Writes 64B” while symbol implies `96B`/`128B` variants), which can confuse downstream interpretation.
- Heavy duplication across sets increases maintenance drift risk when one set is updated and peers are not.
- Hard-coded register sequences are architecture-specific and fragile; small errors silently skew metric validity.
- This chunk ends mid-set (`L3_4`), so full validation requires adjacent chunks.

### Study Notes
- Track metric families by set:
  - Coalescing sets: focus on `EuBytes*PerCacheLine` and `EuData*PerCacheLine`.
  - `HDCAndSF`: combines Data Port/L3 pressure with SF pipeline readiness.
  - `L3_1`/`L3_2`/`L3_3`: slice/bank-specific L3 stall/active views.
- Build a quick symbol map of base signals (`A/B/C`) vs derived counters (`$Name`) to verify dependency chains and denominator safety.
- Compare NOA/OA/FLEX blocks between similar sets to identify intentional mux differences vs accidental drift.
