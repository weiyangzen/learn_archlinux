### [sources/graphics/mesa/src/intel/perf/oa-rkl.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-rkl.xml) (chunk-26da1be664c0-00002-of-00002)

**Purpose**
- This chunk defines Rocket Lake (`chipset="RKL"`) OA metric sets and their hardware programming blocks for Intel GPU performance queries.
- It includes the end of one prior set, full `EuActivity1` through `EuActivity8`, and a `TestOa` validation-oriented set.

**Important symbols/configuration**
- Core counters repeated across sets: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`, per-stage thread dispatch (`VsThreads`/`HsThreads`/`DsThreads`/`GsThreads`/`PsThreads`/`CsThreads`), engine busy, and GTI throughput.
- Equation DSL uses tokens like `A/B/C ... READ`, `FADD/FDIV/UMUL/UADD`, plus derived vars like `$GpuTimestampFrequency`, `$GpuCoreClocks`, `$EuCoresTotalCount`, `$GpuMaxFrequency`.
- Set identity/config keys: `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Hardware programming is split into `register_config` blocks: `NOA`, `OA`, `FLEX`, with many fixed register writes (e.g., `0xD900+`, `0xDC00+`, `0xE45x/0xE55x/...`).

**Dependencies**
- Depends on Mesa Intel perf/OA infrastructure that parses this XML, programs the listed registers, samples OA reports, and evaluates equations.
- Depends on MDAPI-compatible metadata fields (`mdapi_*`) and runtime platform constants (`$...` variables).

**Integration role**
- Provides pre-baked, GUID-addressable metric sets for tooling layers (Mesa perf queries, OA/MDAPI consumers).
- `EuActivity1..8` are variant sets that keep a shared base and rotate a small set of EU-pipeline focus counters via different `FLEX` configurations.
- `TestOa` appears intended for bring-up/regression checks with deterministic/simple counters (`TestCounter0..9`).

**Risks**
- High copy/paste surface: wrong register value, counter index, or `mdapi_supported_apis` mismatch can silently skew metrics.
- Similar metric names with different equations across sets increase interpretation risk.
- `TestOa` should not be confused with production telemetry; semantics are explicitly synthetic/test-like.

**Study notes**
- Compare `EuActivity1..8` as a matrix: constant base counters vs changed EU pipeline counters and `FLEX` writes.
- Trace one derived metric end-to-end (e.g., `GpuBusy`) to validate equation normalization against `$GpuCoreClocks`.
- Treat `hw_config_guid` as the stable external contract key for selecting a set.
