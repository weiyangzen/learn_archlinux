## CHUNK Notes: [oa-mtlgt2.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml) (`chunk-374527bcb5db-00002-of-00007`)

### Purpose
This chunk defines many MTLGT2 OA metric `set`s (`Ext8` through partial `Ext74`) for Intel GPU performance telemetry. Each set bundles:
- reusable timing counters (`GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`)
- domain-specific counters (L3, Sampler, Dataport, Load/Store Cache, XVE/SLM message traffic)
- hardware programming blocks (`register_config` for `NOA` and `OA`) to mux/select raw signals.

### Important symbols/configuration
- Repeated base counters use equation DSL tokens like `READ`, `UADD`, `FDIV`, `UMUL`.
- Availability gating relies on platform macros:
  - `$SliceMask ...` for L3-bank metrics
  - `$GtSlice0XeCore{0..3}` for per-XE-core metrics.
- `mdapi_*` metadata is consistent and important for external tooling:
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - usage flags mainly `Frame Batch Draw`
  - unit types vary (`gpu`, `dualsubslice`, `subslice_bank`).
- Distinct thematic sets in this chunk:
  - L3/ICACHE/Z/COLOR activity, hit/access, queue pressure, stall/busy (`Ext8`, `10-14`)
  - Load Store Cache occupancy, access/read/write/hit/partial-write (`Ext17`, `21`, `23`, `28`)
  - XVE->LSC message classes: read/write/fence/atomic/register req/resp (`Ext31`, `35`, `39`, `43`, `45`, `51`)
  - XVE SLM message classes: read/write/fence/atomic (`Ext53`, `57`, `61`, `65`, `66`)
  - Dataport input-available split by XE core pairs (`Ext73`, partial `Ext74`).

### Dependencies and integration role
- Depends on Mesa Intel perf/OA runtime that interprets this XML equation language and programs OA/NOA registers.
- `NOA` sequences repeatedly program mux/select registers (`0x00009884`/`0x00009888`, plus setup `0x00000D04`).
- `OA` sequences configure report/control registers (`0x0000D900+`, with some sets adding `0xD940..0xD97C` mask patterns).
- `hw_config_guid` per set is likely the identifier used by upper layers (MDAPI/perf query selection).

### Risks
- High copy/paste risk across near-duplicate XE-core sets: wrong lane mapping (`B/C` slot indices) can silently misattribute counters.
- `NOA`/`OA` register blocks must stay aligned with each set’s equations; mismatch would produce plausible but incorrect metrics.
- Chunk is partial (starts/ends mid-XML), so local validation of set boundaries and completeness is required in adjacent chunks.

### Study notes
- Treat this file as a declarative metric-spec + hardware mux program.
- For understanding, map each set as:
  1. semantic intent (counter names/descriptions),
  2. raw signal indices (`B n`, `C n`),
  3. availability domain (slice/core/bank),
  4. corresponding `NOA/OA` register recipe.

