## `sources/graphics/mesa/src/intel/perf/oa-kblgt2.xml` (chunk `chunk-3d2607aef87c-00003-of-00003`)

- **Purpose**
  - This tail chunk defines a metrics **set** for Intel KBL GT2 OA performance collection, focused on GPU/EU utilization, shader-stage thread dispatch counts, and EU pipeline activity, then finishes with required OA/FLEX register programming for the set.

- **Important symbols and configuration**
  - **High-level utilization counters**: `GpuBusy`, `EuActive`, `EuStall`, `EuThreadOccupancy`.
  - **Per-stage dispatch counters**: `VsThreads`, `HsThreads`, `DsThreads`, `GsThreads`, `PsThreads` (FS/PS naming), `CsThreads`.
  - **Pipeline activity counters**: `Fpu0Active`/`Fpu1Active` plus stage-specific variants (`VsFpu*`, `PsFpu*`, `CsFpu*`).
  - **Equation DSL patterns**:
    - Raw reads: `A <index> READ`.
    - Normalization/scaling via `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, arithmetic ops (`UDIV`, `FDIV`, `UMUL`, `FMUL`), often capped with `max_equation="100"` for percent metrics.
  - **Metadata fields used by tooling**:
    - `mdapi_group`, `mdapi_usage_flags` (Tier1/2/3 + Overview/System/Frame/Batch/Draw), `mdapi_hw_unit_type="gpu"`, `mdapi_supported_apis=""`.
  - **Hardware programming blocks**:
    - `<register_config type="OA">` with OA register writes (e.g., `0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`).
    - `<register_config type="FLEX">` with FLEX EU/pipe selector programming (`0xE458`...`0xE65C`).

- **Dependencies**
  - Depends on Mesa Intel perf metric infrastructure that parses XML, emits query definitions, evaluates equation expressions, and applies OA/FLEX register configs.
  - Depends on kernel/driver OA report delivery matching the `A <index>` layout expected by these equations.
  - MDAPI-compatible consumers rely on `mdapi_*` metadata for grouping/presentation.

- **Integration role**
  - Acts as declarative source data for generated runtime metrics exposed through Intel/Mesa perf query paths and external profiling tools.
  - This chunk appears to close one metric set (`</set>`) and the document (`</metrics>`), so it is the terminal configuration segment for that source file.

- **Risks / caveats**
  - Percent metrics rely on denominator symbols (`$GpuCoreClocks`, `$EuCoresTotalCount`); invalid/zero runtime values can skew results if not guarded by evaluator/runtime.
  - Stage naming mismatch (`FS Threads Dispatched` uses symbol `PsThreads`) can confuse consumers unless naming conventions are understood.
  - `mdapi_supported_apis` is empty throughout this snippet, so API applicability must come from external context, not this field alone.
  - Register values are hardware-specific; reuse outside matching platform/stepping risks incorrect counters.

- **Study notes**
  - For full understanding, correlate `A` indices (`A 0`, `A 1`, … `A 17`) with OA report field mapping defined elsewhere in the same file/gen pipeline.
  - Compare this set’s register config with other KBL GT variants/sets to see what signal multiplexing changed.
  - Track how Tier flags are used in UI/tool filtering (Tier1 overview vs Tier3 deep-stage diagnostics).
