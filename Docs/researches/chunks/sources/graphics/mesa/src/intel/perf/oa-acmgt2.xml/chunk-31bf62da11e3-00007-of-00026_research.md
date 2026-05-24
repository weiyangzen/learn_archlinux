### Chunk Notes: `oa-acmgt2.xml` (DepthPipe27–50, start of FrontEnd1)

**Purpose**
- This chunk defines ACMGT2 OA metric sets for depth-pipeline behavior (`DepthPipe27` through `DepthPipe50`) and begins frontend engine-busy metrics (`FrontEnd1`).
- It maps low-level OA/NOA register programming to named counters consumed by Mesa/MDAPI perf tooling.

**Important symbols and configuration**
- Common baseline counters repeated per set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- DepthPipe families in this chunk:
  - `HIZ_DEPTH_TEST_FAIL_NP_ZPIPEx` (non-promoted fail).
  - `HIZ_DEPTH_TEST_FAIL_P_ZPIPEx` (promoted fail).
  - `HIZ_DEPTH_TEST_PASS_P_ZPIPEx` (promoted pass).
  - `HIZ/IZ_SUBSPAN_LATENCY_FIFOFULL_ZPIPEx` (percent-of-time latency structure full).
  - `IZ_OUTPUT_READY_ZPIPEx` (percent-of-time IZ has requests).
- Availability gating is explicit by slice variables (`$GtSlice2`…`$GtSlice5`) so each ZPIPE counter is only valid on relevant hardware slice topology.
- Counter equations use OA equation VM tokens (`B/C n READ`, `UMUL/UADD/FDIV`) and shared variables (`$GpuCoreClocks`, `$GpuTimestampFrequency`).

**Register programming patterns**
- Each set includes both:
  - `register_config type="NOA"`: large mux/flex programming sequences (notably address `0x00009888`, selector/control at `0x00009884`, trigger `0x00000D04`).
  - `register_config type="OA"`: OA control/select registers (`0xD900`-`0xD97C`, plus `0xDC40`, `0xDD40`, `0x2B2C`).
- OA value patterns change by metric family:
  - Earlier depth-test fail sets use `0xF080FEFE`/`0xF08000FE` and `0xD94x` base values like `0x...0A`.
  - Promoted fail/pass sets shift OA programming (e.g., `0xF0800000`, `0xD94x` values like `0x...1A`).
  - Latency/output sets (`DepthPipe49/50`) switch to simpler OA config (`0x00800000`) with heavy NOA mux complexity.

**Dependencies and integration role**
- Depends on Mesa Intel perf metric parser/runtime interpreting:
  - set metadata (`chipset="ACMGT2"`, `hw_config_guid`, `mdapi_*` fields),
  - equation DSL,
  - OA/NOA register blocks.
- Integrates with MDAPI grouping (`mdapi_group="DepthPipe"` / `FrontEnd`) and usage flags (`Frame Batch Draw`) for tool-side discoverability.
- `FrontEnd1` starts engine utilization telemetry (CCS/render/copy/video/vebox busy %), likely for high-level queue activity diagnosis alongside depth metrics.

**Risks / maintenance hazards**
- Very high copy-paste surface: easy to misalign ZPIPE index, slice availability, or register tuple variants.
- Subtle OA mode changes across adjacent sets make regression-prone edits likely.
- Counter units/semantics may appear inconsistent (`bytes` for some event-like depth counts) and require consumer-side convention awareness.
- Chunk ends mid-definition (`FrontEnd1` truncated), so full intent of that set is incomplete in this view.

**Study notes**
- Treat these sets as template families; diff neighboring sets to identify intentional deltas (ZPIPE index, slice gate, specific mux values).
- For validation, prioritize:
  - equation slot-to-ZPIPE mapping (`B/C` channel index),
  - `availability` correctness,
  - OA mode consistency within each metric family.
- If debugging incorrect counter behavior, inspect `0x9884/0x9888` sequence ordering first; these mux chains are the most error-sensitive part.
