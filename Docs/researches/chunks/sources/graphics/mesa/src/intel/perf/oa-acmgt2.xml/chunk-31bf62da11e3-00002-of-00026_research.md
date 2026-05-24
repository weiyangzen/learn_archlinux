### `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00002-of-00026`)

**Purpose**
- Defines ACMGT2 OA metric sets for Intel GPU performance telemetry, especially HDC/SF, rasterizer/pixel backend, and thread-dispatcher (TDL) diagnostics.
- This chunk is a mid-file slice: it starts inside an existing set and ends partway through `TDL8`.

**Important symbols/configuration**
- Repeated foundational counters in nearly every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`.
  - Equations use OA expression DSL (`READ`, `UMUL`, `UDIV`, `FDIV`) and accumulator channels (`A/B/C`).
- Set-level identifiers:
  - `name`, `symbol_name`, `underscore_name`, `chipset="ACMGT2"`, `hw_config_guid`, `mdapi_supported_apis`.
- Major set families visible:
  - `HDCAndSF2`, `HDCAndSF3`: HDC/L3 stall and geometry-related signals.
  - `RasterizerAndPixelBackend1/2/3`: rasterizer readiness + depth/color pipe readiness.
  - `TDL1`..`TDL8` (partial): thread-dispatch readiness, including PS vs Non-PS and per-port header readiness.
- Hardware gating:
  - `availability` predicates like `$GtSlice{N}XeCore{M}`, `$GtSlice{N}` conditionally expose counters by slice/core presence.
- Register programming blocks:
  - `register_config type="NOA"`: long sequences of mux/control writes (notably `0x00009884` selector + `0x00009888` payload patterns).
  - `register_config type="OA"`: OA counter control/mask registers (`0xD900`-`0xD97C`, etc.).

**Dependencies**
- Depends on Mesa Intel perf metric parser/generator that interprets:
  - OA equation DSL tokens.
  - Availability variables (`$GtSlice*`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`).
- Depends on Intel OA/NOA hardware register semantics for ACMGT2.
- MDAPI field mapping (`mdapi_group`, usage flags, supported APIs) ties this XML to external tooling expectations.

**Integration role**
- Acts as declarative source data used to generate runtime/queryable metric definitions for profiling tools.
- Bridges low-level register mux programming to higher-level counters grouped for GPU diagnostics (FrontEnd, Dataport, Rasterizer, DepthPipe, ColorPipe, ThreadDispatcher).

**Risks**
- High duplication and near-mirrored sets (e.g., TDL variants, RasterizerAndPixelBackend variants) increase drift/mismatch risk.
- Per-slice/per-core channel mapping (`B 0..7`, `C 0..7`) is easy to miswire; wrong index silently skews interpretation.
- Availability predicates must stay aligned with actual SKU topology; bad gating can expose invalid counters.
- Massive NOA register scripts are brittle; minor edit mistakes can break entire metric sets.

**Study notes**
- Treat each set as a template: compare only changed counters/channel indices and `OA` masks.
- Track `0x9884` context switches and subsequent `0x9888` writes as logical programming phases.
- Validate PS vs Non-PS TDL sets in pairs (`TDL1/2`, `TDL5/6`) to understand intended symmetry.
- Because chunk is partial, verify set boundaries and any referenced macros/variables in adjacent chunks before making edits.
