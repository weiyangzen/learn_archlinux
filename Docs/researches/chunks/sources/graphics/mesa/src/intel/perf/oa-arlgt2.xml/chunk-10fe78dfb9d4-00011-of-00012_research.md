## CHUNK `chunk-10fe78dfb9d4-00011-of-00012` — `oa-arlgt2.xml` (partial)

### Purpose
This chunk defines many ARLGT2 OA metric `set`s (`Ext512` onward, ending mid-`Ext581`) for Intel Mesa performance queries.  
Each set packages:
- counter metadata and equations
- NOA register programming
- OA register mux/config state

### Important symbols and configuration
- Common set metadata repeats: `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, unique `hw_config_guid`.
- Baseline counters in nearly every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`)
- Counter families in this chunk:
  - `SLM_BYTE_READ_*` / `SLM_BYTE_WRITE_*` per bank and XeCore
  - `LOAD_STORE_CACHE_BYTE_READ_*` / `...WRITE_*` (excluding SLM)
  - `XVE_INST_EXECUTED_*` (predication, nondivergent, barrier, bitconv) for slice0 and slice1 XeCores
  - `EARLY_DEPTH_STENCIL_TEST_FAIL_NP_ZPIPE0` (`Ext580`)
- Availability gating is explicit via symbols like `$GtSlice0XeCore0`, `$GtSlice1XeCore3`, `$GtSlice0`.
- Equation DSL uses weighted bitfield accumulation (`READ`, `UMUL`, `UADD`) over `B`/`C` lanes.
- NOA programming pattern is consistent:
  - setup via `0x00000D04`, selector writes to `0x00009884`, payload stream through `0x00009888`
  - teardown/commit style tail includes `... 0x76010002`
- OA config mostly stable (`D900/D904/D910/D914/D920/DC40/DD40/2B2C`), with notable per-set overrides:
  - `Ext580` uses distinct OA masks (`D904=0xF0800000`, `D914=0x10800000`) and extra `D940..D964` entries.

### Dependencies and integration role
- Depends on Mesa Intel perf metric infrastructure that parses this XML into runtime query configurations.
- Depends on MDAPI naming/schema fields (`mdapi_group`, `mdapi_usage_flags`, units/types).
- Hardware-coupled to ARLGT2 register layouts and mux semantics; these sets are integration points between user-facing counters and low-level OA/NOA programming.

### Risks
- High copy/paste density across XeCore/bank variants increases risk of lane/mask misalignment.
- Small mask/value differences (`AAAA` vs `FFFF`, `FFF0`, etc.) are easy to regress and hard to review manually.
- Partial chunk boundaries (starts/ends mid-content) limit validation of cross-set consistency.
- Specialized OA overrides (e.g., `Ext580`) are outliers and likely fragile if generalized tooling assumes uniform OA layout.

### Study notes
- Structure is highly templated: same logical metric repeated across XeCore indices and slices with lane remapping.
- `Ext572` and `Ext573` look like paired slice0/slice1 VectorEngine instruction metrics with mirrored availability and channel mapping.
- `Ext580` is a different class (depth/stencil pipeline) and is useful as a reference for non-templated OA register programming.
- Chunk ends inside `Ext581`, so full definition and follow-on sets must be checked in the next chunk.
