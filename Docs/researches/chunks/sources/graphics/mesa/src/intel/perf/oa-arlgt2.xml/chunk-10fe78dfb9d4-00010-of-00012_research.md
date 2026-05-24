### Chunk `chunk-10fe78dfb9d4-00010-of-00012` (`sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml`)

**Purpose**
This chunk defines many ARLGT2 OA metric `set`s (`Ext223` through `Ext511`, partial) for Intel Mesa perf queries. Each set packages counters plus low-level `NOA`/`OA` register programming so the driver can collect a specific metric family.

**Important symbols/configuration**
- Repeated baseline counters in almost every set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`, capped by `$GpuMaxFrequency`)
- Per-set identity/config:
  - `chipset="ARLGT2"`, unique `symbol_name`/`underscore_name` (`Ext###`), `hw_config_guid`.
  - `oa_format="256B_GENERIC_NOA16"`, `mdapi_supported_apis="VK OGL OCL IO"`.
- Counter families present in this chunk:
  - Ray tracing BVH cache misses per XE core.
  - Load/store cache bank access counts.
  - Pixel 2x2 lit post-rasterizer (early/late depth, slice0/slice1).
  - SLM bank conflict counts.
  - L3 miss per bank (`L3bank0..7`) with `$SliceMask` availability gating.
  - AMFS L3 writes and XVE dataport fence message counts.
  - GPU memory L3 read SQIDI counters.
  - Async GPGPU threadgroup counts.
  - ICache hit/miss counters for bank0..bank3 across XE cores.
  - SLM byte read counters (bank0/bank1 variants).
- Register programming structure:
  - Large `register_config type="NOA"` sequences centered on `0x00009884/0x00009888`.
  - `register_config type="OA"` block per set, usually common base registers; some sets add extra OA mux/mask registers (`0xD940+`, `0xD90C/0xD908`, etc.).

**Dependencies**
- Depends on Mesa OA equation interpreter tokens (`READ`, `UADD`, `UMUL`, `UDIV`, shifts/bit ops).
- Depends on runtime variables/macros like `$GtSlice*`, `$GtSlice*XeCore*`, `$SliceMask`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`.
- Depends on ARLGT2 hardware register interface and MDAPI grouping metadata.

**Integration role**
These sets are declarative inputs consumed by Intel perf infrastructure to expose selectable metric sets to profiling tools/APIs. They map high-level counter names to exact hardware mux/select/register setups and derived equations.

**Risks**
- High fragility: tiny register-value mistakes can silently produce wrong metrics.
- Many near-duplicate sets (bank/slice/core variants) increase copy/paste drift risk.
- Availability gating must match hardware topology; wrong predicates can expose invalid counters.
- Counter equations that bit-pack values (weighted sums) are hard to audit and easy to misread.

**Study notes**
- Treat sets in pairs/groups (e.g., slice0 vs slice1, bank0..bank3) and diff only selector deltas.
- Verify invariants first: baseline GPU counters/equations and OA base registers.
- For audit/debug, trace one full family end-to-end (counter equation -> NOA writes -> OA masks) before checking sibling sets.
- Chunk starts/ends mid-file (begins after prior set, ends inside `Ext511`), so complete validation needs adjacent chunks.
