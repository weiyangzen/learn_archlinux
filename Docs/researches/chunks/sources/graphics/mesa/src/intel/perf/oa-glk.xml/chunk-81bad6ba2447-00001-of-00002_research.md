## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-glk.xml` (bytes 0–262144, part 1/2)

**Purpose**
- Declarative OA/NOA metric-set definitions for Intel `GLK` (Gemini Lake) GPU perf collection in Mesa Intel perf.
- Encodes counters, derived formulas, API visibility, and hardware register programming per metric set.

**Important symbols/configuration**
- File root: `<metrics version="1619078710" merge_md5="">`.
- Repeated per-set identifiers: `name`, `chipset="GLK"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Seen metric sets in this chunk:
  - `RenderBasic`, `ComputeBasic`, `RenderPipeProfile`
  - `MemoryReads`, `MemoryWrites`
  - `ComputeExtended`, `ComputeL3Cache`
  - `HDCAndSF` (truncated in this chunk)
- Counter schema fields: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, optional `max_equation`, `availability`, `low_watermark`/`high_watermark`.
- Equation DSL is stack-based (`READ`, `UADD`, `USUB`, `UMUL`, `UDIV`, `FDIV`, `FADD`, `FMAX`, `UMIN`) with symbolic vars like `$GpuCoreClocks`, `$GpuTime`, `$EuCoresTotalCount`, `$SliceMask`, `$SubsliceMask`.
- Register programming blocks per set:
  - `register_config type="NOA"`: large mux/select programming sequences at `0x00009888` (+ setup regs like `0x00009840`).
  - `register_config type="OA"`: OA counter select/mask programming (`0x00002710`..`0x000027AC` ranges vary by set).
  - `register_config type="FLEX"`: flex EU/perf wiring (`0x0000E458`..`0x0000E65C`).

**Dependencies**
- Consumed by Intel perf tooling/runtime that can parse XML metric sets and evaluate equation DSL.
- Depends on GLK hardware semantics for counter slots A/B/C and specific register layouts.
- MDAPI-facing metadata (`mdapi_*`) suggests integration with Intel Metrics Discovery / external profiling consumers.

**Integration role**
- Acts as hardware-profile data, not executable logic: Mesa perf code loads these definitions to expose standardized counters for Vulkan/OpenGL/OpenCL and internal modes (`IO`, `BB`).
- Enables multiple analysis modes: basic utilization, pipeline bottlenecks, memory read/write distribution, L3-focused diagnostics, HDC/SF-specific signals.

**Risks / sharp edges**
- Strongly hardware-coupled: wrong register values or slot mappings silently produce invalid metrics.
- Derived ratios can divide by near-zero/zero counters (`FDIV` paths), requiring consumer-side guard behavior.
- Availability masks (`$SliceMask`, `$SubsliceMask`) must match active topology; otherwise counters may appear but be meaningless.
- Metadata inconsistency risk across sets (same counter names with slightly different `mdapi_supported_apis` and formulas).
- This chunk ends mid-`HDCAndSF` NOA block, so full validation requires chunk 2.

**Study notes**
- Treat each `<set>` as a self-contained profile: counters + register mux config must be read together.
- Reuse patterns to understand intent:
  - Baseline timing/utilization counters recur almost unchanged.
  - Specialized sets mainly swap B/C slot usage and OA mux tables.
- For auditing, map each `equation` token stream to referenced counter slots and confirm matching NOA/OA programming in the same set.
- Next step for full comprehension: inspect chunk 2 for completion of `HDCAndSF` and any additional sets/closing structure.
