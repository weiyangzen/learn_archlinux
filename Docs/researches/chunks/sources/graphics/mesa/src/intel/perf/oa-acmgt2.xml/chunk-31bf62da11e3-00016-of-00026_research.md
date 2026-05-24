### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (partial)

**Purpose**
- Defines ACMGT2 OA metric sets for Intel GPU performance profiling.
- This chunk is mostly metric-set declarations plus the per-set hardware programming (`register_config` with `NOA`/`OA` registers).

**Important symbols/configuration**
- Set families in this chunk:
  - `L3Cache19`–`L3Cache22` (color/Z/dataport/L3 atomic bank-hit style counters)
  - `Memory1`–`Memory14` (bytes, BW, transaction size/type, queue fullness/active, L3↔memory traffic, per-SQIDI slices)
  - `Rasterizer1`–`Rasterizer2` (rasterizer sample output, input/output readiness, transaction output)
  - `RayTracing1`–`RayTracing2` (per-XeCore RT message/read/write/traversal/stall metrics; chunk ends mid-`RayTracing2`)
- Common metadata pattern per set:
  - `chipset="ACMGT2"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter expression DSL heavily used:
  - Ops like `READ`, `UADD`, `UMUL`, `FDIV`, `FADD`.
  - Derived counters from base channels (`A/B/C` banks), e.g. throughput and percent metrics.
- Availability gating:
  - Slice/subslice/XeCore predicates (`$SliceMask`, `$GtSlice*`, `$GtSlice2XeCore*`) avoid invalid counters on absent units.
- Register programming shape:
  - Frequent writes to `0x00009884`/`0x00009888` (NOA mux programming sequences).
  - OA controls around `0x0000D900+` and masks at `0x0000D940+` for selected sets.

**Dependencies**
- Depends on Mesa Intel perf metric parser/runtime that understands this XML schema and equation DSL.
- Depends on ACMGT2 hardware register semantics (NOA mux + OA counter block).
- MDAPI-facing fields (`mdapi_group`, usage flags, hw unit types) tie this to external profiling tooling conventions.

**Integration role**
- Provides the hardware-to-metric mapping used by OA query selection at runtime.
- Enables per-domain observability (cache/memory/rasterizer/RT) via pre-authored mux configs + counter formulas.
- Acts as data/config input, not executable logic; correctness is enforced by parser + hardware behavior.

**Risks / review points**
- High copy/paste density across sets and SQIDI/XeCore variants increases miswire risk (wrong channel letter/index, wrong availability guard).
- Derived BW/percent counters divide by `$GpuTime`/`$GpuCoreClocks`; zero/near-zero sample windows must be handled safely by consumers.
- OA/NOA register blocks are opaque and hardware-specific; small typos can silently produce invalid metrics.
- Chunk is truncated mid-`RayTracing2` OA config, so full set validity cannot be confirmed from this excerpt alone.

**Study notes**
- Good strategy: treat each set as `{semantic intent} + {equation channels} + {NOA mux program}` and verify all three align.
- Compare sibling sets (`Memory7`..`Memory10`, `Memory11`..`Memory14`, `RayTracing1` vs `RayTracing2`) to spot intended per-unit permutations.
- For future auditing, build a checker that validates:
  - availability predicate consistency with counter naming,
  - repeated equation templates across SQIDI/XeCore variants,
  - presence/completeness of OA mask registers per set.
