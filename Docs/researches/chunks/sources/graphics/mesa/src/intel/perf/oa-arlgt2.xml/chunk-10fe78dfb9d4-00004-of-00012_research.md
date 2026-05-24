### CHUNK Notes: `chunk-10fe78dfb9d4-00004-of-00012` ([oa-arlgt2.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml))

- **Purpose:** This chunk defines many ARLGT2 OA metric sets (`Ext31` through at least `Ext76`) for Intel GPU performance collection, each combining counter formulas plus low-level `NOA`/`OA` register programming.
- **Core repeated symbols:** Almost every set includes `GpuTime`, `GpuCoreClocks`, and `AvgGpuCoreFrequency`, then adds a focused micro-metric family.
- **Metric families seen:**  
  - XVE Load/Store Cache traffic: read, write, fence, atomic, register request/response counts.  
  - XVE SLM traffic: read, write, fence, atomic counts.  
  - Dataport pressure: `DATAPORT_INPUT_AVAILABLE_XECORE*` as `% of GPU core clocks`.
- **Counter math pattern:** Equations mostly sum OA accumulator lanes (`B n READ` / `C n READ` + `UADD`) with per-XeCore `availability` gates like `$GtSlice0XeCore0` … `$GtSlice1XeCore3`.
- **Configuration pattern:** Each set has `chipset="ARLGT2"`, `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`, and a unique `hw_config_guid`.
- **Register programming pattern:**  
  - `register_config type="NOA"` uses dense sequences to mux/select signals.  
  - `register_config type="OA"` sets OA control/mask registers (`0xD900+`, `0xD940+`) that determine which counters are captured.
- **Dependencies:** This XML depends on Mesa Intel perf/OA infrastructure that parses set metadata, programs OA/NOA registers, evaluates equations, and exposes results to MDAPI-style tooling.
- **Integration role:** These sets are selectable hardware configs used by runtime profiling paths (graphics/compute APIs listed in metadata), enabling targeted diagnosis per XeCore slice/subslice.
- **Risks:** High copy/paste density and near-duplicate sets make mapping errors likely (wrong `B/C` lanes, wrong `availability`, or mismatched register masks); subtle mistakes would silently skew metrics.
- **Chunk boundary note:** The chunk starts/ends mid-stream (begins inside prior register list and truncates `Ext76` NOA block), so full validation requires adjacent chunks for complete set closure and consistency checks.
- **Study notes:** Best review strategy is diff-by-family (`Ext31/32`, `35/36`, `43/44/...`) and verify three alignments per set: metric name ↔ equation lanes ↔ slice/core availability, then confirm OA mask block matches intended number/type of counters.
