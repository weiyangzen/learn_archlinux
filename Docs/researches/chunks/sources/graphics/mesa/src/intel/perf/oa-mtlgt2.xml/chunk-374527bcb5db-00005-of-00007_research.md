### Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt2.xml` (chunk-374527bcb5db-00005-of-00007)

- **Purpose (from this chunk):** Defines many MTLGT2 OA metric sets (`<set name="Ext177"...` through `Ext502` partial), each bundling counters plus required `NOA`/`OA` register programming for Intel GPU performance collection.
- **Core structure:** Every set repeats baseline counters:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks ... $GpuTime UDIV`)
  Then adds domain-specific counters.
- **Important symbols/counter families seen:**
  - **XVE/dispatch/stall:** `XVE_STALL_*`, `XVE_INST_ISSUED_ALL_*`, `XVE_MULTIPLE_PIPE_ACTIVE_*`, `GPGPU_DISPATCH_*`, `XVE_DATAPORT_FENCE_MESSAGE_COUNT_*`.
  - **RT pipeline:** `RT_INPUT_AVAILABLE_*`, `RT_TRAVERSAL_STEP_RAY_COUNT_*`, `RT_INTERNAL_NODE_RAY_COUNT_*`, `RT_INSTANCE_NODE_RAY_COUNT_*`, `RT_QUAD_LEAF_RAY_COUNT_*`, `RT_PROCEDURAL_NODE_RAY_COUNT_*`, `RT_BVH_CACHE_MISS_*`, RT load/store cache read/write message counts.
  - **Memory/cache:** `SLM_ACCESS_COUNT_BANK{0,1}_*`, `SLM_BANK_CONFLICT_COUNT_*`, `L3_MISS_L3BANK*`, `GPU_MEMORY_L3_{READ,WRITE}_SQIDI*`, `AMFS_L3_WRITE_SLICE0`, `ICACHE_{HIT,MISS}_BANK{0,1,2}_*`.
  - **Raster/pixel:** `PIXEL_POST_PROCESS_INPUT_AVAILABLE_*`, `PIXEL_2x2_LIT_POST_RASTERIZER_{EARLY,LATE}_DEPTH_SLICE0`.
- **Equation/config patterns:**
  - RPN-style formulas with `READ/UADD/USUB/UMUL/FDIV`.
  - Per-XECORE gating via `availability` macros like `$GtSlice0XeCoreN`; slice gating via `$SliceMask ...`.
  - Each set has unique `hw_config_guid`; `mdapi_supported_apis="VK OGL OCL IO"` and `mdapi_usage_flags` tags for tooling categorization.
  - Large `register_config type="NOA"` blocks program mux/select paths (`0x9884/0x9888` heavily used); `register_config type="OA"` sets report formats/masks (`0xD900+` range).
- **Dependencies/integration role:**
  - This XML is declarative input for Mesa Intel perf metric generation/runtime OA programming.
  - Tight coupling to Intel OA hardware layout and MDAPI-style counter metadata (group/unit/usage fields).
- **Risks in this area:**
  - High copy/paste risk across mirrored XECORE sets (wrong `READ` index or `availability` target can silently skew metrics).
  - `NOA` register sequences are opaque and fragile; single hex error can invalidate a whole metric set.
  - Cross-set consistency risk: same counter concept appears split across multiple `Ext*` sets and banks/slices.
  - Chunk is **partial**: starts mid-set and ends mid-`Ext502` counter (`description="Number of Instruction Cache Misses" dat...`), so full validation requires adjacent chunks.
- **Study notes:**
  - Treat each `Ext*` as a hardware mux profile: decode counters together with its `NOA` block, not in isolation.
  - Build a quick map `Ext# -> subsystem` (RT, SLM, L3, ICACHE, pixel) to navigate this file efficiently.
  - For verification, prioritize checking equation index symmetry across XECORE0..3 and matching OA bitmask width vs counter count.
