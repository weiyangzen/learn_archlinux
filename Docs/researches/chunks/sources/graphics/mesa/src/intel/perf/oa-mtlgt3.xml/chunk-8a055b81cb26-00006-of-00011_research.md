### CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00006-of-00011)

**Purpose**
- This chunk defines many MTLGT3 OA metric sets (`Ext121` through `Ext153`, plus tail of prior set), each bundling:
  - Public counter metadata (`name`, `description`, `units`, `equation`, `availability`, MDAPI tags).
  - Hardware programming blocks (`register_config type="NOA"` and `type="OA"`).
- It is a declarative mapping from low-level OA/NOA mux programming to high-level GPU performance metrics consumed by Mesa/MDAPI tooling.

**Important symbols and configuration**
- Common baseline counters repeated in every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Equation DSL patterns used heavily:
  - `READ`, `UADD`, `UMUL`, `UDIV`, `FDIV`, `USUB`.
  - Counter lanes `B n` / `C n` compose final metrics.
- Availability gating is central:
  - `$GtSlice0`, `$GtSlice1`, `$GtSlice1XeCore*`, and `$SliceMask ... AND`.
- Register programming pattern:
  - NOA writes mostly through `0x00009884` (selector/control) and `0x00009888` (payload stream), seeded by `0x00000D04`.
  - OA programming uses `0x0000D900+` range (`D904`, `D914`, `D940+`) to set report format/mux masks.
- Metric families in this chunk:
  - `Ext121`: pixel post-process input availability per XeCore.
  - `Ext122`: AMFS shading requests + color-pipe cache-latency/output-ready.
  - `Ext123`: AMFS L3 access/atomic + clipper + pixel backend L3 node readiness/stalls.
  - `Ext124`/`Ext125`: vertex-fetch/clipper/VS/PS readiness per slice.
  - `Ext126`/`Ext127`: stripsfan/clipper/rasterizer activity per slice.
  - `Ext128`/`Ext129`: URB read/write/cross-slice reads.
  - `Ext130`-`Ext133`: early depth/stencil fail (promoted vs non-promoted) per ZPIPE.
  - `Ext134`-`Ext141`: HiZ depth-test ambiguous (NP/P) per ZPIPE.
  - `Ext142`-`Ext149`: HiZ depth-test fail (NP/P) per ZPIPE.
  - `Ext150`-`Ext153`: HiZ depth-test pass (P) per ZPIPE (last set truncated in this chunk).

**Dependencies and integration role**
- Depends on Mesa Intel perf equation evaluator and OA report decoder understanding this XML schema and equation DSL.
- Depends on platform symbols (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, slice masks) resolved at runtime.
- Integrates as one segment of the MTLGT3 metric database used by Vulkan/OpenGL/OpenCL/IO perf consumers (`mdapi_supported_apis`).

**Risks / correctness concerns**
- High risk of silent metric corruption if any NOA/OA hex value or lane index is wrong.
- Repeated per-slice/per-zpipe sets are copy-variant heavy; prone to off-by-one lane or wrong availability mask.
- Units/semantics are not always intuitive (`bytes` used for bitfield-style weighted sums), so downstream interpretation can be wrong.
- Partial chunk ends mid-`Ext153`; full validation needs adjacent chunks.

**Study notes**
- Read these sets as templated variants: same conceptual metric replicated across slice/ZPIPE with changed lane wiring.
- When reviewing, diff paired sets (`Slice0` vs `Slice1`, `ZPIPE0..3`) to spot accidental lane/mask drift.
- For debugging runtime values, verify both layers:
  - OA report field selection (`D94x/D95x...` masks).
  - NOA mux routing stream (`0x9888` sequence).
