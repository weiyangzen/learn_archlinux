# Research: sources/multimedia/sof/src/platform/mt8195/lib/CMakeLists.txt

Source group: `group-026048-cd9659567518`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8195/lib/CMakeLists.txt`
- **Purpose**: Registers MT8195 platform library sources into the `sof` target.
- **Important symbols/config**: `add_local_sources(sof ...)` with `clk.c`, `dma.c`, `memory.c`, `dai.c`.
- **Dependencies**: SOF build system macro `add_local_sources`.
- **Integration role**: Build-time composition point that ensures platform init code (clock, DMA, memory, DAI) is compiled for MT8195.
- **Risks**: Missing/extra file entries can silently alter platform capability at link time.
- **Study notes**: Useful as the canonical list of MT8195 “lib” platform modules to inspect first.

## `sources/multimedia/sof/src/platform/mt8195/lib/clk.c`
- **Purpose**: Implements MT8195 DSP clock/frequency management, including ADSP PLL bring-up/teardown and mux switching.
- **Important symbols/config**:
  - `platform_cpu_freq[]` and `cpu_freq_enc[]`: frequency table + encoded PLL values; enforced by `STATIC_ASSERT(... == NUM_CPU_FREQ)`.
  - State vars: `dsppll_enable`, `adsp_clock`.
  - Control functions: `clk_dsppll_enable()`, `clk_dsppll_disable()`, `set_mux_sel()`, `clock_platform_set_cpu_freq()`.
  - Init hook: `platform_clock_init()` wiring per-core `struct clock_info` (`set_freq`, notifier fields, default/current indexes).
- **Dependencies**:
  - SOF/RTOS clock and notifier framework (`rtos/clk.h`, notifier IDs/masks).
  - Register access helpers (`io_reg_*`) and MT8195 clock register macros/constants (`DSPPLL_CON*`, `CLK_CFG_*`, mux IDs).
  - Delay timing via `wait_delay_us()`.
- **Integration role**:
  - Provides platform `set_freq` callback used by SOF clock/resource management.
  - Bridges logical frequency index requests to hardware mux/PLL programming.
- **Risks**:
  - Global mutable state (`dsppll_enable`, `adsp_clock`) has no explicit locking; concurrent frequency requests could race.
  - Fallback/default in `dsp_clk_value_convert()` maps unknown values to 26M, potentially masking bad inputs.
  - Hard-coded delays and register sequences are hardware-sensitive; regressions can be subtle.
- **Study notes**:
  - Verify `freq_idx` domain assumptions from callers (array bounds are not checked here).
  - Cross-check notifier usage and core mask behavior with multi-core DVFS policy.

## `sources/multimedia/sof/src/platform/mt8195/lib/dai.c`
- **Purpose**: Initializes MT8195 AFE DAI descriptors and exposes DAI type metadata to SOF.
- **Important symbols/config**:
  - `afe_dai_handshake[]`: static mapping `(DAI IO, IRQ, MEMIF)` via `AFE_HANDSHAKE(...)`.
  - `afe_dai[]`: shared DAI objects.
  - `dti[]` / `lib_dai`: declares one DAI type `SOF_DAI_MEDIATEK_AFE`.
  - `dai_init()`: initializes per-DAI lock/index/driver and handshake in `plat_data.fifo[0]`.
- **Dependencies**:
  - SOF DAI core (`sof/lib/dai.h`) and MediaTek AFE driver (`sof/drivers/afe-dai.h`).
  - Platform AFE constants (`mt8195-afe-common.h`), IPC DAI/stream headers.
- **Integration role**:
  - Populates `sof->dai_info` so pipeline/topology code can resolve and operate MT8195 DAIs.
- **Risks**:
  - Handshake table order must match expected logical DAI IDs; mismatch can route streams to wrong IRQ/MEMIF.
  - TODO indicates `fifo[0]` assignment is provisional for playback/capture targeting.
- **Study notes**:
  - Validate handshake definitions against platform topology and IRQ routing documentation.

## `sources/multimedia/sof/src/platform/mt8195/lib/dma.c`
- **Purpose**: Declares and initializes platform DMA controllers (host DMA + AFE MEMIF DMA abstraction).
- **Important symbols/config**:
  - `dma[]` with two controllers:
    - `DMA_ID_HOST` using `dummy_dma_ops`, 16 channels, host directions.
    - `DMA_ID_AFE_MEMIF` using `memif_ops`, base `AFE_BASE_ADDR`, `MT8195_MEMIF_NUM` channels.
  - `lib_dma`: wraps DMA array via `cache_to_uncache_init(...)`.
  - `dmac_init()`: early spinlock init and assignment to `sof->dma_info`.
- **Dependencies**:
  - SOF DMA core (`sof/lib/dma.h`) and AFE MEMIF driver ops (`sof/drivers/afe-memif.h`).
  - Platform register/common headers (`mt8195-afe-regs.h`, `mt8195-afe-common.h`).
- **Integration role**:
  - Central DMA capability registration consumed by stream/buffer movement paths.
- **Risks**:
  - Host DMA uses `dummy_dma_ops`; if unexpected host-DMA paths are exercised, behavior may be stubbed/non-functional.
  - Correct cacheability assumptions depend on `cache_to_uncache_init` and shared-memory expectations.
- **Study notes**:
  - Confirm runtime paths that select host DMA vs MEMIF DMA to assess whether dummy ops are intentional for this platform.

## `sources/multimedia/sof/src/platform/mt8195/lib/memory.c`
- **Purpose**: Defines static heap/block allocator layout for MT8195 SOF memory regions and publishes it to core state.
- **Important symbols/config**:
  - Block header pools and block maps for:
    - `system_runtime` (`sys_rt_heap_map`),
    - `runtime/modules` (`rt_heap_map` with 16..4096 byte classes),
    - `buffer` (`buf_heap_map`).
  - `memmap` (`struct mm`) statically initializes region bases/sizes/caps/free counters using platform `HEAP_*` macros.
  - `platform_init_memmap()`: sets `sof->memory_map` from shared copy.
- **Dependencies**:
  - SOF memory manager APIs (`sof/lib/mm_heap.h`, `sof/lib/memory.h`).
  - Platform heap constants/macros (`HEAP_*`, `BLOCK_DEF`, memory caps).
- **Integration role**:
  - Provides allocator topology used by runtime object allocation, module memory, and audio buffers.
- **Risks**:
  - Mis-sized counts or heap boundaries can cause fragmentation, exhaustion, or overlap issues at runtime.
  - Static free counters assume clean startup; corruption elsewhere can desynchronize accounting.
- **Study notes**:
  - Cross-reference `HEAP_*` definitions in platform memory header/linker layout to validate non-overlap and capacity balance across system/runtime/buffer workloads.

