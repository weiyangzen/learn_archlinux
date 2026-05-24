### `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk 1/3)

**Purpose**
- Defines Intel EHL (Elkhart Lake) OA performance metric sets in XML for Mesa/Intel perf tooling.
- Encodes both human-facing counters (names, units, descriptions) and low-level counter programming (`register_config` blocks).

**Important symbols/configuration**
- Top-level schema: `<metrics version="1619078711">` with multiple `<set>` entries.
- Per-set identity fields: `name`, `chipset="EHL"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter schema repeatedly uses:
  - `equation` (RPN-like expression language: `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, etc.).
  - Hardware variables/macros like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SubsliceMask`, `$SliceMask`.
  - `availability` masks for slice/subslice-conditional counters.
- Register programming blocks per set:
  - `register_config type="NOA"`, `type="OA"`, `type="FLEX"` with many hardcoded register/value pairs.
- Metric sets visible in this chunk include:
  - `RenderBasic`, `ComputeBasic`, `ComputeExtended`, `ComputeL3Cache`,
  - `RenderPipeProfile`, `HDCAndSF`, `RasterizerAndPixelBackend`, `L3_1`,
  - start of `L3_2` (truncated in this chunk).

**Dependencies**
- Depends on Intel OA/NOA/FLEX counter infrastructure and Mesa Intel perf XML parser/codegen path.
- Depends on MDAPI-style metadata consumers (`mdapi_*` fields, `hw_config_guid` mapping).
- Depends on runtime hardware constants (EU counts, timestamp frequency, slice/subslice masks).

**Integration role**
- Acts as the chipset-specific source of truth for EHL metric availability, formulas, and counter mux programming.
- Bridges raw OA registers/counter slots (A/B/C banks) to user-visible metrics in profiling tools.

**Risks / correctness concerns**
- High fragility: incorrect register values or ordering can silently corrupt metric meaning.
- Formula hazards: divisions can become unstable/undefined with zero denominators if guard behavior is external.
- Availability-mask mistakes can expose invalid counters on unsupported slice/subslice topologies.
- Unit/semantic drift risk (some counters are derived differently across sets; similar names may not be identical).
- Large duplication across sets increases maintenance error risk during updates.

**Study notes**
- Treat this chunk as partial: file continues beyond `L3_2` start.
- To validate behavior, correlate each `symbol_name` with generated Mesa perf code and OA report field indices.
- Pay special attention to set-specific OA/FLEX configs; many counters share names but differ by mux configuration.
- For future analysis, compare repeated counters across sets to identify intentional vs accidental formula/register differences.
