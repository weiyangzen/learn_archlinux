## CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-dg1.xml` (bytes `262144-524288`)

### Purpose
- This chunk defines multiple **DG1 OA metric sets** (`<set ...>`) for Intel performance telemetry, combining human-facing counters with low-level register programming.
- It primarily covers thematic sets for:
  - `Sampler_2` (sampler readiness),
  - `TDL_1` / `TDL_2` / `TDL_3` (thread dispatcher/load-style signals),
  - `GpuBusyness` (engine busy breakdown),
  - `EuActivity1`..`EuActivity8` (EU pipeline activity variants; chunk ends mid-`EuActivity8`).

### Important Symbols / Configuration
- Core set identity fields repeat per set: `name`, `chipset="DG1"`, `symbol_name`, `underscore_name`, `mdapi_supported_apis`, `hw_config_guid`.
- Counter schema fields are consistent: `name`, `symbol_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, MDAPI metadata.
- Shared baseline counters appear in most sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GpuBusy`,
  - shader thread counters (`Vs/Hs/Ds/Gs/Ps/CsThreads`),
  - EU utilization (`EuActive`, `EuStall`, `EuThreadOccupancy`) in many sets.
- Equation DSL patterns:
  - Register-bank reads: `A n READ`, `B n READ`, `C n READ`, plus `GPU_TIME`, `GPU_CLOCK`.
  - Ops include `UMUL`, `UDIV`, `FDIV`, `FADD`, `FSUB`, `UADD`.
  - Normalization generally uses `$GpuCoreClocks`, `$EuCoresTotalCount`, `$EuThreadsCount`, `$GpuTimestampFrequency`.
- Hardware programming blocks per set:
  - `<register_config type="NOA">` with long `0x00009888` streams (mux programming),
  - `<register_config type="OA">` OA report format/select/mask registers (`0xD9xx`, `0xDCxx`),
  - `<register_config type="FLEX">` flex EU counter routing (`0xE45x`..`0xE75x`).
- Availability gating is explicit for per-dualsubslice metrics, e.g. `availability="$DualSubsliceMask <bit> AND"`.

### Dependencies
- Depends on Intel OA/NOA/FLEX hardware counter infrastructure for DG1 and the Mesa intel perf loader that parses this XML into runtime metric sets.
- Depends on MDAPI-facing metadata conventions (`mdapi_group`, `mdapi_usage_flags`, `mdapi_supported_apis`, `hw_config_guid`) for external tooling compatibility.
- Depends on symbol variables provided externally (`$GpuMaxFrequency`, `$GpuCoreClocks`, `$DualSubsliceMask`, etc.).

### Integration Role
- Serves as a **data-driven metric catalog** used to program OA counters and expose computed performance KPIs to profiling/telemetry consumers.
- Different sets trade off scope:
  - sampler or thread-dispatch deep dives (`Sampler_2`, `TDL_*`),
  - global engine occupancy (`GpuBusyness`),
  - specialized EU pipe attribution (`EuActivity*` variants).

### Risks / Pitfalls
- High duplication across sets (same base counters + similar NOA/OA templates) increases copy/paste drift risk.
- Equations are sensitive to register-bank slot mapping; a small NOA/OA change can silently invalidate many computed counters.
- API-support strings vary by set (`VK/OGL/OCL/MEDIA/IO` permutations); mismatches can surface as tooling visibility inconsistencies.
- Per-subslice metrics rely on `DualSubsliceMask`; wrong masks can produce misleading zeros/nonzeros.
- Chunk boundaries are mid-file (starts in a truncated token and ends mid-element), so local validation of well-formed XML is not possible from this fragment alone.

### Study Notes
- Treat each `<set>` as a tuple: `{counter equations} + {NOA mux program} + {OA layout} + {FLEX routing}`.
- For reverse-mapping counter correctness, first map each equation’s `A/B/C index` to corresponding OA/FLEX/NOA programming in the same set.
- `EuActivity1..7` appear as a family sharing a common scaffold while swapping FLEX selects and semantic labels (FPU/EM/send emphasis per shader stage).
- `GpuBusyness` is useful as a compact cross-engine occupancy baseline before deep stage-specific analysis.
