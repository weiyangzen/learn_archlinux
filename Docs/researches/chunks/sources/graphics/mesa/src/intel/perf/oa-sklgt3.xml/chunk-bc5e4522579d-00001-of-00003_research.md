## `sources/graphics/mesa/src/intel/perf/oa-sklgt3.xml` (chunk `chunk-bc5e4522579d-00001-of-00003`)

### Purpose
Defines Intel SKLGT3 OA performance metric sets in XML: counter metadata, derivation equations, and hardware register programming blocks (`NOA`, `OA`, `FLEX`) for multiple profiling presets.

### Important symbols/configuration
- Root: `<metrics version="1619078710">`.
- Repeated `<set>` blocks keyed by:
  - `name`, `chipset="SKLGT3"`, `symbol_name`, `underscore_name`
  - `mdapi_supported_apis` (VK/OGL/OCL/IO/BB variants)
  - `hw_config_guid` (stable ID for selecting set/config)
- Sets visible in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (starts but is truncated in this chunk)
- Counter structure:
  - Descriptive metadata (`description`, `units`, `semantic_type`, `mdapi_group`, usage tiers)
  - Equation DSL (stack/RPN-like), using raw signals (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`, `PERFCNT`) and derived vars (`$GpuCoreClocks`, `$EuCoresTotalCount`, masks, etc.)
  - Optional guardrails: `availability`, `low_watermark`, `high_watermark`, `max_equation`.
- Hardware programming:
  - Large `register_config type="NOA"` sequences for muxing signals.
  - `OA` configs set report format/counter routing.
  - `FLEX` configs define flexible EU/perf signal mappings.

### Dependencies
- Depends on Intel OA hardware counter architecture for Skylake GT3 (register addresses/encodings must match hardware spec).
- Depends on Mesa/Intel perf XML parser + metric compiler path that interprets:
  - equation DSL
  - API gating (`mdapi_supported_apis`)
  - availability predicates and GUID-based set selection.

### Integration role
- Acts as the declarative source of truth for SKLGT3 profiling presets used by driver-side OA query infrastructure and tooling layers (including MDAPI-style groupings/usages).
- Enables same raw OA stream to be interpreted into domain-focused sets (render basics, pipe bottlenecks, memory read/write distribution, L3-focused compute views).

### Risks
- High brittleness: register tables are opaque and hardware-specific; any accidental edit can silently corrupt metrics.
- Equation safety: divisions (`UDIV`/`FDIV`) rely on nonzero denominators; runtime handling must avoid divide-by-zero artifacts.
- API/support drift risk: repeated counters across sets have slightly different `mdapi_supported_apis`; mismatches can cause confusing availability.
- Availability-mask correctness (`$SliceMask`, `$SubsliceMask`) is critical for partial/fused SKUs; wrong masks yield bogus per-slice counters.
- Chunk is partial: `HDCAndSF` register config is cut mid-block, so completeness/consistency cannot yet be validated.

### Study notes
- This file is pattern-heavy: same baseline counters recur, then each set adds targeted diagnostics.
- Useful mental model:
  - `A*` mostly EU/3D pipeline events,
  - `B*` often stage/bank/detail channels,
  - `C*` often aggregate/GTI/L3 side channels (exact mapping set-dependent).
- In next chunks, confirm:
  - remainder of `HDCAndSF`,
  - any additional sets,
  - whether there are global constraints/macros outside set bodies.
