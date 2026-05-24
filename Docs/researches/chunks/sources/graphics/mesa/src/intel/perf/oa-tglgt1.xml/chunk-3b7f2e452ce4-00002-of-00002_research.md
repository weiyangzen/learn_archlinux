### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-tglgt1.xml` (chunk `...00002-of-00002`)

- **Purpose**
  - Defines Tiger Lake GT1 OA metric sets for runtime GPU performance collection, focused on high-level busyness and multiple EU activity profiling presets (`GpuBusyness`, `EuActivity1` … `EuActivity8`), plus a validation-oriented `TestOa` set.

- **Important symbols / configuration**
  - Repeated core counters across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, shader thread dispatch counters (`VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads`, `CsThreads`), engine busy counters (`RenderBusy`, `ComputeBusy`, `RenderAndComputeBusy`).
  - Throughput counters in several EU activity sets: `GtiReadThroughput`, `GtiWriteThroughput`.
  - EU-pipeline-specialized counters vary by set (FPU/EM/Send activity, stage-specific variants, and in `EuActivity7` an aggregate/derived `EuAvgIpcRate` formula).
  - Each set binds a unique `hw_config_guid`, `symbol_name`, `underscore_name`, API support tags, and three register blocks: `NOA`, `OA`, `FLEX`.

- **Dependencies**
  - Formula engine primitives (`READ`, `UADD`, `FADD`, `UMUL`, `FDIV`, etc.) and global variables like `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$EuThreadsCount`.
  - Hardware counter domains `A`, `B`, `C`, plus `GPU_TIME` / `GPU_CLOCK`.
  - Driver/MDAPI consumers depend on metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `mdapi_hw_unit_type`).

- **Integration role**
  - Acts as declarative source for OA metric programming and post-processing math for TGLGT1 in Mesa Intel perf tooling.
  - `EuActivity1-8` appears to be a rotating family of mutually exclusive sampling presets: common baseline counters + different FLEX/NOA wiring to expose different EU pipeline/stage signals.
  - `TestOa` is an explicit hardware query sanity set (named test counters, expected-value descriptions).

- **Risks / pitfalls**
  - Very high copy/paste density across sets; small mapping mistakes (e.g., `C` index differences, FLEX values) could silently skew metrics.
  - Counter descriptions sometimes reuse generic wording (e.g., compute/render streamer text), which can obscure interpretation if mappings differ.
  - Derived metrics (especially `EuAvgIpcRate`) are sensitive to denominator behavior and assumptions about counter semantics.
  - API support tags differ by set/counter; misinterpreting unsupported combinations can cause missing/invalid data in specific backends.

- **Study notes**
  - Track invariants first: baseline counters and repeated OA block patterns.
  - Then diff per-set deltas: stage-specific counters and `FLEX` register values are the main distinguishing parts.
  - `TestOa` is useful as a reference for verifying collection path correctness before trusting complex EU activity formulas.

