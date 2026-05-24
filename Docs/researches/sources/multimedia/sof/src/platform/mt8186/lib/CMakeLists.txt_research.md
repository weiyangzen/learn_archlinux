# Research: sources/multimedia/sof/src/platform/mt8186/lib/CMakeLists.txt

Source group: `group-026034-150e608fdd4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8186/lib/CMakeLists.txt`
- **Purpose**: Registers MT8186 platform library sources into SOF build target `sof`.
- **Important symbols/config**: `add_local_sources(sof clk.c dma.c memory.c dai.c)` defines compilation unit membership for this platform layer.
- **Dependencies**: CMake macro `add_local_sources` from SOF build system.
- **Integration role**: Build-time glue; ensures clock, DMA, memory-map, and DAI init code are linked for MT8186.
- **Risks**: Missing/renamed source files here silently drop platform functionality at link/runtime.
- **Study notes**: This file is the quickest “surface map” of platform bring-up modules.

## `sources/multimedia/sof/src/platform/mt8186/lib/clk.c`
- **Purpose**: Implements MT8186 DSP clock/frequency control and initializes per-core clock descriptors.
- **Important symbols/config**:
  - `platform_cpu_freq[]`: frequency table (`26M`, `300M`, `400M`) with corresponding ticks (`26000`).
  - `platform_clocks_info[NUM_CLOCKS]`: shared clock metadata.
  - `clock_platform_set_dsp_freq()`: main frequency switch logic.
  - PLL/mux helpers: `clk_dsppll_enable/disable`, `set_mux_adsp_sel`, `set_mux_adsp_bus_src_sel`, `set_mux_adsp_bus_sel`.
  - `platform_clock_init()`: fills `sof->clocks` and sets max CPU freq.
- **Dependencies**:
  - MT8186 register definitions (`mt_reg_base.h`) and low-level IO (`io_reg_*`).
  - Timing (`wait_delay_us`), notifier framework, CPU/core helpers.
  - Compile-time consistency check: `STATIC_ASSERT(ARRAY_SIZE(platform_cpu_freq) == NUM_CPU_FREQ, ...)`.
- **Integration role**: Runtime DVFS/clock switching path for DSP cores; used by SOF clock framework via `set_freq` callback.
- **Risks**:
  - Recursive fallback path in `clock_platform_set_dsp_freq()` (calls itself for base 26M); safe here but fragile if future cases change.
  - Register write ordering and delays are hardware-critical; incorrect sequencing can lock clocks/PLL.
  - Unknown freq index falls back to 26M with error log; may mask caller bugs while degrading performance.
- **Study notes**: Trace logs (`clkdrv_tr`) are valuable for clock-transition debugging; verify mux source/bus settings match power/perf expectations.

## `sources/multimedia/sof/src/platform/mt8186/lib/dai.c`
- **Purpose**: Defines/initializes MT8186 AFE DAI endpoints and exposes platform DAI catalog to SOF core.
- **Important symbols/config**:
  - `afe_dai_handshake[]`: mapping of DAI IO IDs to IRQ and MEMIF (`AFE_HANDSHAKE(...)`).
  - `afe_dai[MT8186_DAI_NUM]`: shared DAI instances.
  - `dti[]` / `lib_dai`: DAI type registry (`SOF_DAI_MEDIATEK_AFE`).
  - `dai_init()`: initializes locks, index, driver pointer, and FIFO handshake metadata.
- **Dependencies**:
  - SOF DAI framework (`struct dai`, `dai_info`), RTOS spinlocks.
  - MediaTek AFE driver interface (`afe_dai_driver`, MT8186 AFE headers).
- **Integration role**: Platform-level binding between IPC/topology DAI usage and concrete MT8186 audio frontend interfaces.
- **Risks**:
  - `/* TODO, fifo[0] ... */` indicates incomplete direction-specific FIFO selection; potential playback/capture routing mismatch.
  - Handshake table size/order must stay consistent with `MT8186_DAI_NUM`; no explicit static assert here.
- **Study notes**: Verify handshake IDs against hardware routing docs and topology expectations when debugging underrun/IRQ issues.

## `sources/multimedia/sof/src/platform/mt8186/lib/dma.c`
- **Purpose**: Declares platform DMAC instances (host and AFE MEMIF) and attaches them to SOF runtime.
- **Important symbols/config**:
  - `dma[PLATFORM_NUM_DMACS]` with two entries:
    - `DMA_ID_HOST`: host<->local memory directions, `dummy_dma_ops`.
    - `DMA_ID_AFE_MEMIF`: device memif DMA with `memif_ops`, `AFE_BASE_ADDR`, `MT8186_MEMIF_NUM` channels.
  - `lib_dma`: published DMA registry (`dma_array`, `num_dmas`).
  - `dmac_init()`: initializes per-DMA locks and assigns `sof->dma_info`.
- **Dependencies**:
  - SOF DMA core types/ops.
  - MT8186 AFE register/common headers.
  - `cache_to_uncache_init()` for shared DMA array access semantics.
- **Integration role**: Core DMA discovery/dispatch for stream pipelines and host/device transfers.
- **Risks**:
  - Host DMA uses `dummy_dma_ops`; functionality depends on alternate path expectations.
  - Channel counts and base addresses are hardware constants; mismatch causes transfer setup/runtime faults.
- **Study notes**: Confirm which pipelines use MEMIF vs host DMA and whether dummy host ops are intentional for this platform configuration.

## `sources/multimedia/sof/src/platform/mt8186/lib/memory.c`
- **Purpose**: Defines static heap/block allocator layout for MT8186 and publishes the platform memory map.
- **Important symbols/config**:
  - Block headers/maps for:
    - `system_runtime` (`sys_rt_heap_map` with 64/512/1024-byte blocks),
    - `runtime/modules` (`rt_heap_map` with 16..4096-byte blocks),
    - `buffer` (`buf_heap_map` with `HEAP_BUFFER_BLOCK_SIZE`).
  - Global `memmap` (`struct mm`) initializes `system`, `system_runtime`, `runtime`, `buffer`, and `total.free`.
  - `platform_init_memmap()`: sets `sof->memory_map` via `platform_shared_get`.
- **Dependencies**:
  - Heap constants/macros (`HEAP_*`, `BLOCK_DEF`) from platform memory config.
  - SOF memory manager types (`mm`, `block_hdr`, `block_map`).
- **Integration role**: Foundational allocator topology for all runtime allocations (objects, modules, audio buffers).
- **Risks**:
  - Entire setup depends on correctness of compile-time `HEAP_*` sizes/bases; overlaps or undersizing can corrupt runtime.
  - Static `.data` initialization assumes memory regions are valid/accessible at boot.
- **Study notes**: This file is the primary entry for capacity tuning; adjust block distributions based on observed allocation pressure and fragmentation patterns.

