# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/lib/CMakeLists.txt

Source group: `group-025931-5721cb7e0a75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/lib/CMakeLists.txt`
- **Purpose:** Registers ACP 6.3 platform library sources into SOF build.
- **Important symbols/config:** `add_local_sources(sof clk.c dai.c dma.c memory.c)`.
- **Dependencies:** CMake build system and target `sof`.
- **Integration role:** Defines the platform-lib compilation unit set; removing/adding files here changes what ACP 6.3 platform services are linked.
- **Risks:** No conditional guards here; optional features are handled inside C files via `#ifdef`, so all four files must compile in the chosen config.
- **Study notes:** Track feature toggles in source-level `#ifdef` blocks, not in this CMake file.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/lib/clk.c`
- **Purpose:** ACP 6.3 low-level clock/PLL control and SOF clock framework initialization.
- **Important symbols/config:**
  - `platform_cpu_freq[]` (single 600 MHz entry) + `STATIC_ASSERT(... == NUM_CPU_FREQ)`.
  - `platform_clocks_info[NUM_CLOCKS]`.
  - SMN access helpers: `acp_reg_read_via_smn()`, `acp_reg_write_via_smn()`.
  - PLL/DFS flow: `audio_pll_power_off/on`, `audio_pll_mode_switch`, `clk_dfs_bypassexit`, `clk5_init_vco`.
  - Init hook: `platform_clock_init(struct sof *sof)`.
- **Dependencies:** ACP register definitions (`platform/chip_registers.h`), scratch/register base macros, SOF notifier/clock infra, IO register access functions.
- **Integration role:** Runs early platform clock bring-up (`clk5_init_vco`) and exposes clock metadata to core SOF (`sof->clocks`).
- **Risks/observations:**
  - Busy-wait polling is pervasive; some loops have no explicit timeout (`do...while` on status bits), risking hangs on bad hardware state.
  - `acp_reg_read_via_smn()` returns `int` but internally uses `uint32_t`; `return -1` can become ambiguous to callers.
  - Several params/paths look underused or fixed: `size` args unused in SMN helpers, `fcw_denom` unused, `clock_type` forced to `acp_aclk_clock` in `acp_change_clock_notify()`.
  - Duplicate includes and some suspicious statements (`val = val * 0;`, `if (reg_value) reg_value = 0;`) suggest hardware side-effect reads or leftover debug patterns.
- **Study notes:** Cross-check this with ACP clock register spec and `chip_registers.h` bitfield typedefs to validate divider encoding math and polling semantics.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/lib/dai.c`
- **Purpose:** Declares ACP 6.3 DAI device instances and publishes DAI type registry for SOF.
- **Important symbols/config:**
  - DAI arrays: `acp_dmic_dai`, `hsdai`, `swaudiodai`, optional `spdai`, `sp_virtual_dai`, `btdai`.
  - Type table: `dti[]` mapping `SOF_DAI_AMD_*` -> arrays.
  - Exported registry: `lib_dai`.
  - Init entry: `dai_init(struct sof *sof)` initializes per-DAI spinlocks and assigns `sof->dai_info`.
- **Dependencies:** `acp_dai_dma.h` for base/offset/handshake constants and driver objects (`acp_*_dai_driver`), SOF DAI core structs.
- **Integration role:** This is the platform’s static DAI topology seed used by runtime DAI lookup/open paths.
- **Risks/observations:**
  - Correctness is highly constant-driven (FIFO offsets/handshakes); mismatched constants would silently break routing.
  - Feature-gated DAIs (`ACP_SP_ENABLE`, `ACP_BT_ENABLE`) change registry shape at compile time; topology/config must match firmware build flags.
  - `acp_dmic_dai` initializer repeats `.base` assignment (same value), harmless but error-prone style.
- **Study notes:** Verify each DAI index/handshake constant against IPC/topology expectations and ACP hardware docs.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/lib/dma.c`
- **Purpose:** Declares platform DMA controllers/channels and performs ACP DMA descriptor base initialization.
- **Important symbols/config:**
  - Global DMA table: `SHARED_DATA struct dma dma[PLATFORM_NUM_DMACS]`.
  - DMA ops bindings: `acp_dma_ops`, `acp_dmic_dma_ops`, `acp_dai_hs_dma_ops`, `acp_dai_sw_audio_dma_ops`, optional BT/SP ops.
  - Exported registry: `lib_dma`.
  - Init entry: `acp_dma_init(struct sof *sof)`.
  - Hardware setup: writes `ACP_DMA_DESC_BASE_ADDR` and `ACP_DMA_DESC_MAX_NUM_DSCR`.
- **Dependencies:** ACP DMA register macros, scratch memory layout (`acp_scratch_mem_config_t`), SOF DMA core types.
- **Integration role:** Central platform DMA inventory consumed by SOF DMA subsystem; init wires descriptor memory location in hardware and registers DMA list in `sof`.
- **Risks/observations:**
  - Descriptor base uses hard-coded subtraction (`- 0x9C700000`), a platform-specific physical mapping assumption.
  - Mixed IRQ levels (`LEVEL4` for DMIC vs `LEVEL5` others) require correct interrupt steering setup.
  - Conditional SP section references `acp_dai_sp_virtual_dma_ops` without a visible local `extern` declaration in this file (may rely on headers/config; worth confirming).
- **Study notes:** Validate descriptor address translation and DMA ID/capability mapping against ACP memory map and DMA driver implementations.

## FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/lib/memory.c`
- **Purpose:** Defines static heap/block allocator layout for ACP 6.3 SOF runtime.
- **Important symbols/config:**
  - Block pools/maps: `sys_rt_heap_map`, `rt_heap_map`, `buf_heap_map`.
  - Master map: `static SHARED_DATA struct mm memmap` with `system`, `system_runtime`, `runtime`, `buffer`, `total`.
  - Init hook: `platform_init_memmap(struct sof *sof)` assigns `sof->memory_map`.
- **Dependencies:** Heap sizing/count macros (`HEAP_*`) from platform config, SOF memory manager types (`mm`, `block_map`, `block_hdr`).
- **Integration role:** Supplies platform-specific allocator topology used by SOF memory allocation APIs across system/runtime/buffer use cases.
- **Risks/observations:**
  - Entire layout is compile-time fixed; bad `HEAP_*` sizing/count macros can cause fragmentation or exhaustion with little runtime adaptability.
  - Buffer heap alone includes cache/HP caps; capability mismatches can route allocations to incorrect regions.
- **Study notes:** Review where `HEAP_*` macros are defined for ACP 6.3 and compare with expected module footprint/topology buffer demands.

