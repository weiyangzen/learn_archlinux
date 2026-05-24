# Research: sources/multimedia/sof/src/platform/mt8365/lib/CMakeLists.txt

Source group: `group-026062-34e14d30dec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/mt8365/lib/CMakeLists.txt`
- **Purpose**: Registers MT8365 platform library sources into SOF build (`add_local_sources(sof ...)`).
- **Important symbols/config**: Source list is fixed to `clk.c`, `dma.c`, `memory.c`, `dai.c`; SPDX BSD-3-Clause.
- **Dependencies**: Relies on SOF build macro `add_local_sources` and parent CMake graph.
- **Integration role**: Build-time aggregation point for platform bring-up primitives (clock, DMA, memory map, DAI).
- **Risks**: Missing/extra file entries can silently exclude platform init logic at link time.
- **Study notes**: Treat this as the authoritative module membership list for MT8365 `lib` layer.

### FILE: `sources/multimedia/sof/src/platform/mt8365/lib/clk.c`
- **Purpose**: Implements MT8365 DSP clock/frequency control, including DSP PLL power sequencing and mux switching.
- **Important symbols/config**:
  - `platform_cpu_freq[]`, `cpu_freq_enc[]`: frequency table + PLL encoding mapping.
  - `STATIC_ASSERT(ARRAY_SIZE(platform_cpu_freq) == NUM_CPU_FREQ, ...)`: compile-time table consistency.
  - State: `dsppll_enable`, `adsp_clock`.
  - Key routines: `clk_dsppll_enable()`, `clk_dsppll_disable()`, `set_mux_sel()`, `clock_platform_set_dsp_freq()`, `platform_clock_init()`.
  - Per-core clock descriptors initialized with `notification_id = NOTIFIER_ID_CPU_FREQ`.
- **Dependencies**:
  - SOF/RTOS clock APIs (`clock_set_freq`, `struct clock_info`), notifier infra, CPU ID helper.
  - MMIO register access (`io_reg_*`) and platform register macros (`DSPPLL_CON*`, `CLK_CFG_*`, mux constants).
  - `wait_delay_us()` for hardware timing.
- **Integration role**: Binds platform-specific DVFS behavior into generic SOF clock framework via `set_freq` callback in `sof->clocks`.
- **Risks**:
  - `dsp_clk_value_convert()` consumes `freq_idx` (enum-style) rather than Hz; correctness depends on index contract.
  - Global mutable state is not explicitly locked; concurrent frequency changes could race.
  - Hard-coded delays/register sequences are silicon-sensitive.
- **Study notes**:
  - Track end-to-end mapping: `freq_idx -> cpu_freq_enc -> mux selection -> PLL register write`.
  - Verify default boot path: `platform_clock_init()` sets `CLK_MAX_CPU_HZ` after initializing table/state.

### FILE: `sources/multimedia/sof/src/platform/mt8365/lib/dai.c`
- **Purpose**: Declares and initializes MT8365 AFE DAI instances and handshake routing metadata.
- **Important symbols/config**:
  - `afe_dai_handshake[]`: maps DAI IO, IRQ, and MEMIF via `AFE_HANDSHAKE(...)`.
  - `afe_dai[]` (`SHARED_DATA`) and DAI type registry `dti[]`, exported as `lib_dai`.
  - `dai_init()` sets lock, index (`AFE_HS_GET_DAI`), driver (`afe_dai_driver`), and FIFO handshake.
- **Dependencies**:
  - SOF DAI core structs (`struct dai`, `struct dai_info`), spinlocks.
  - AFE driver and MT8365 audio common headers (`afe-dai.h`, `mt8365-afe-common.h`).
  - IPC audio headers for interface type compatibility.
- **Integration role**: Supplies platform DAI catalog to SOF core through `sof->dai_info`.
- **Risks**:
  - Handshake table covers subset of possible MEMIF/IRQ mappings (comment documents broader Linux-side mapping).
  - TODO indicates `fifo[0]` routing is currently generic; playback/capture specialization may be incomplete.
- **Study notes**:
  - Compare handshake entries with kernel AFE mapping to detect unsupported pipelines.
  - Confirm `MT8365_DAI_NUM` remains consistent with `afe_dai_handshake[]` length assumptions.

### FILE: `sources/multimedia/sof/src/platform/mt8365/lib/dma.c`
- **Purpose**: Defines platform DMA controllers and initializes DMA subsystem registration.
- **Important symbols/config**:
  - `dma[]` contains two DMACs:
    - `DMA_ID_HOST` with `dummy_dma_ops`, 16 channels, host memory directions.
    - `DMA_ID_AFE_MEMIF` with `memif_ops`, `AFE_REG_BASE`, `MT8365_MEMIF_NUM`.
  - `lib_dma` exposes uncached DMA array and count.
  - `dmac_init()` initializes per-DMA spinlocks and sets `sof->dma_info`.
- **Dependencies**:
  - SOF DMA core, MT8365 AFE MEMIF driver (`afe-memif.h`), spinlock/interrupt infra.
  - External ops symbol `dummy_dma_ops`.
- **Integration role**: Platform DMA inventory bridge between SOF runtime and host/audio transport backends.
- **Risks**:
  - Host DMA uses dummy ops, so unsupported paths may fail at runtime if accidentally selected.
  - Correctness depends on MEMIF channel count/register base matching silicon definitions.
- **Study notes**:
  - Follow which pipelines bind to `DMA_DEV_HOST` vs `DMA_DEV_AFE_MEMIF`.
  - Check cacheability assumptions around `cache_to_uncache_init()` for DMA-visible descriptors.

### FILE: `sources/multimedia/sof/src/platform/mt8365/lib/memory.c`
- **Purpose**: Statically defines MT8365 heap topology (system, system-runtime, runtime, buffer) and publishes it to SOF.
- **Important symbols/config**:
  - Block header pools: `sys_rt_block*`, `mod_block*`, `buf_block`.
  - Block maps: `sys_rt_heap_map[]`, `rt_heap_map[]`, `buf_heap_map[]` via `BLOCK_DEF(...)`.
  - Global `memmap` (`struct mm`) with base/size/caps/free counters for each region and total.
  - `platform_init_memmap()` sets `sof->memory_map` via `platform_shared_get`.
- **Dependencies**:
  - SOF memory manager (`mm_heap.h`, `memory.h`) and platform heap macros (`HEAP_*`).
  - IPC topology header likely for shared memory/layout compatibility.
- **Integration role**: Core allocator configuration source for all runtime/module/buffer allocations on MT8365.
- **Risks**:
  - Heap sizing/count macros must match workload; underprovisioning leads to allocation failures/fragmentation.
  - Static `.data` initialization implies limited runtime adaptability.
- **Study notes**:
  - Validate each region’s `caps` against intended users (DMA/cache requirements).
  - For tuning, start with block-size distribution in `rt_heap_map[]` and buffer heap count.

