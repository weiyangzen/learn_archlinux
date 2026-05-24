## CHUNK Notes: `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (chunk 3/3)

### Purpose
This tail chunk defines DG1 OA metric-set content and hardware programming blocks used for Intel GPU performance collection. It includes:
- End of a prior metric set (with counters like `GtiWriteThroughput`, `DsSendActive`)
- A full `Metric set` named `TestOa`
- Closing `</metrics>` for the file

### Important symbols and configuration
- Metric metadata fields: `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter equations use a stack-style expression language (`READ`, `UMUL`, `UDIV`, `FADD`, `FDIV`) over OA report fields (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`) and variables (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$EuCoresTotalCount`, `$GpuMaxFrequency`).
- `TestOa` includes baseline timing/frequency counters:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`
- `TestOa` also includes validation-style counters:
  - `TestCounter0..9` (`Counter0..9`), including notes like “should be equal to 1” in specific modes.
- Hardware programming is split across register domains:
  - `register_config type="NOA"` (many writes to `0x00009888` sequence, plus control regs like `0x00009884`)
  - `register_config type="OA"` (mux/filter/mask-style register pairs in `0x0000D9xx`/`0x0000DCxx`)
  - `register_config type="FLEX"` (e.g., `0x0000E65C`)

### Dependencies
- Depends on Intel OA/NOA/FLEX register interface and DG1-specific register maps.
- Depends on metric-evaluator logic that can interpret equation DSL tokens and symbolic vars.
- Tied to MDAPI taxonomy (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`) for external tooling/API exposure.

### Integration role
- Acts as a declarative source-of-truth for DG1 metric sets consumed by Mesa Intel perf infrastructure.
- Bridges low-level register programming to user-visible counters grouped for profiling workflows (overview/frame/batch/draw and API-specific usage).

### Risks and edge cases
- High fragility to hardware stepping/spec changes: raw register constants must stay aligned with DG1 behavior.
- Equation correctness risk: denominator vars (`$GpuTime`, `$GpuCoreClocks`) and type mixes (`uint64` vs `float`) can produce invalid/unstable results if runtime guards are weak.
- `TestCounter8/9` semantics are mode-dependent (“equal to 1” in specific query modes), so misuse outside intended mode can look like false failures.
- API support flags differ by counter (e.g., `Counter9` explicitly lists APIs), so compatibility mismatches are possible if selection logic is lax.

### Study notes
- Treat `TestOa` as a bring-up/validation set, not just end-user telemetry.
- For understanding equations, map `A/B/C` indices to OA report layout in adjacent generator/runtime code.
- To verify intent, correlate `NOA`/`OA` register sequences with any DG1 perf programming docs or existing metric-set tests in the same tree.
