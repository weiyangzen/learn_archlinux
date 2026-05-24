## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk-31bf62da11e3-00006-of-00026)

### Purpose
This chunk defines ACMGT2 OA metric sets for Intel GPU depth-pipeline and dataport analysis. It includes:
- Tail of a dataport texture-cache-hit-per-XeCore block.
- Large sequence of `DepthPipe*` sets (`DepthPipe1` through partial `DepthPipe26`) with per-pipe depth/HiZ counters and register programming.

### Important Symbols / Configuration
- Common per-set counters:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`, capped by `$GpuMaxFrequency`)
- Depth counters vary by set family:
  - `EARLY_DEPTH_STENCIL_TEST_FAIL_{NP|P}_ZPIPE*` (DepthPipe1–8 in this chunk)
  - `HIZ_DEPTH_TEST_AMBIG_{NP|P}_ZPIPE*` (DepthPipe9–24 shown)
  - `HIZ_DEPTH_TEST_FAIL_NP_ZPIPE*` (DepthPipe25+ starts here)
- Counter equations use the OA DSL (`READ`, `UMUL`, `UADD`, `USUB`) over raw lanes `B`, `C` (and earlier `A`/others in surrounding file likely).
- Availability gates like `$GtSlice2`, `$GtSlice3`, `$GtSlice4`, `$GtSlice5` map counters to slice topologies.
- Each set has unique `hw_config_guid`, shared `chipset="ACMGT2"`, and `mdapi_supported_apis="VK OGL OCL IO"`.

### Dependencies
- Hardware register programming is central:
  - NOA mux/control writes heavily use `0x00009884` / `0x00009888` and `0x00000D04`.
  - OA control/filter registers use `0x0000D900+` range (`D904`, `D914`, `D940`...).
- Depends on metric-variable macros (`$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*`) defined elsewhere in the XML/metric framework.
- Depends on MDAPI metadata fields (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`) for external tooling categorization.

### Integration Role
- These set definitions provide the exact OA/NOA programming + formulas needed for runtime collection/derivation of depth and cache metrics on ACMGT2.
- The repeated per-pipe sets indicate explicit per-ZPipe observability rather than a single aggregated metric path.

### Risks
- High duplication across sets increases risk of copy/paste drift (wrong `ZPIPE` index, wrong slice availability, mismatched OA masks).
- Formula/units consistency risk: many depth counters report `units="bytes"` from weighted bit-lane composition; consumers may misread as literal byte traffic.
- Register-programming fragility: a single wrong literal in long NOA sequences can silently corrupt metric meaning.
- This is a partial chunk ending mid-`DepthPipe26` OA block, so full validation requires adjacent chunks.

### Study Notes
- Read this file by grouping sets into families (Early Fail, HiZ Ambig NP, HiZ Ambig P, HiZ Fail NP/P) and diffing one representative per family.
- Track three axes together: set name (`DepthPipeN`), `ZPIPE` suffix in counter symbols, and `$GtSlice*` availability.
- For auditing, build a table of `(set, counter symbol, availability, key OA mask regs)` to catch drift quickly.
