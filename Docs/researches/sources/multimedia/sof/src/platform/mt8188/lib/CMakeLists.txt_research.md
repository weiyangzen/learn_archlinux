# Research: sources/multimedia/sof/src/platform/mt8188/lib/CMakeLists.txt

Source group: `group-026041-2e823b0a9ed6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8188/lib/CMakeLists.txt`
- **Purpose**: Registers MT8188 platform library sources into the `sof` target.
- **Important symbols/config**:
  - `add_local_sources(sof ...)` adds `clk.c`, `dma.c`, `memory.c`, `dai.c`.
- **Dependencies**: Relies on SOF build macros/CMake infrastructure (`add_local_sources` defined elsewhere).
- **Integration role**: Build-time aggregation point for MT8188 platform support modules.
- **Risks**:
  - Missing/extra file entries here can silently omit platform init code from firmware image.
- **Study notes**:
  - This file is the authoritative source list for this platform `lib` directory; useful for tracing platform bring-up order at link time.

### `sources/multimedia/sof/src/platform/mt8188/lib/clk.c`
- **Purpose**: Implements MT8188 DSP clock/PLL frequency switching and clock metadata initialization.
- **Important symbols/config**:
  - `platform_cpu_freq[]`: frequency table (`26MHz`, `400MHz`, `800MHz`) with identical voltage hints (`26000`).
  - `STATIC_ASSERT(ARRAY_SIZE(platform_cpu_freq) == NUM_CPU_FREQ, ...)`: compile-time consistency guard.
  - `platform_clocks_info[NUM_CLOCKS]`: per-core clock descriptors in shared memory.
  - `clk_dsppll_enable()/clk_dsppll_disable()`: direct PLL register sequencing with required microsecond delays.
  - `set_mux_adsp_sel()/set_mux_adsp_bus_sel()`: clock mux switching via `MTK_CLK_CFG_17*` and update triggers.
  - `clock_platform_set_dsp_freq()`: frequency index dispatcher, includes recursive fallback to `ADSP_CLK_26M` before PLL transitions.
  - `platform_clock_init()`: populates `sof->clocks` and sets current core to `CLK_MAX_CPU_HZ`.
- **Dependencies**:
  - Register definitions: `mt_reg_base.h` and MTK clock/PLL macros.
  - SOF clock framework: `rtos/clk.h`, `clock_set_freq`, `CLK_CPU`.
  - Timing/IO primitives: `wait_delay_us`, `io_reg_write/read/update_bits`.
  - Notifier/core APIs: `NOTIFIER_ID_CPU_FREQ`, `NOTIFIER_TARGET_CORE_MASK`, `cpu_get_id`.
- **Integration role**:
  - Platform-specific implementation behind generic SOF clock scaling hooks; used during boot and runtime freq changes.
- **Risks**:
  - No explicit `default` handling in `clock_platform_set_dsp_freq()` switch (invalid `freq_idx` could be ignored silently).
  - Recursive call path depends on valid base case; current cases are safe but future edits could break transition logic.
  - Hardcoded delays and mux order are hardware-sensitive; wrong sequencing can cause unstable clocks.
- **Study notes**:
  - Transition strategy is conservative: always switch to 26MHz before enabling/reprogramming PLL.
  - `NUM_CLOCKS` vs `CONFIG_CORE_COUNT` relationship should be verified in platform headers to avoid array misuse assumptions.

### `sources/multimedia/sof/src/platform/mt8188/lib/dai.c`
- **Purpose**: Declares and initializes MT8188 AFE DAI instances and exports DAI type registry.
- **Important symbols/config**:
  - `afe_dai_handshake[]`: maps each logical DAI to IRQ and MEMIF via `AFE_HANDSHAKE(...)`.
  - `afe_dai[MT8188_DAI_NUM]`: shared DAI objects.
  - `dti[]`: one DAI type entry (`SOF_DAI_MEDIATEK_AFE`).
  - `lib_dai`: top-level DAI registry assigned to `sof->dai_info`.
  - `dai_init()`: initializes per-DAI lock/index/driver/handshake.
- **Dependencies**:
  - SOF DAI core (`sof/lib/dai.h`, IPC DAI/stream headers).
  - MediaTek AFE driver interface (`sof/drivers/afe-dai.h`, `mt8188-afe-common.h`).
  - RTOS spinlock and shared memory support.
- **Integration role**:
  - Bridge between SOF generic DAI management and MT8188 AFE backend endpoints used by audio pipelines.
- **Risks**:
  - Handshake table size/order must match `MT8188_DAI_NUM`; mismatch risks incorrect routing.
  - Inline TODO indicates FIFO target selection is incomplete (`fifo[0]` used generically for playback/capture).
- **Study notes**:
  - Good early lock init for safe reference counting.
  - DAI index is derived from handshake (`AFE_HS_GET_DAI`), so handshake encoding is a key abstraction to inspect next.

### `sources/multimedia/sof/src/platform/mt8188/lib/dma.c`
- **Purpose**: Defines MT8188 DMA controller instances (host + AFE MEMIF) and registers them with SOF.
- **Important symbols/config**:
  - `dma[PLATFORM_NUM_DMACS]`:
    - `DMA_ID_HOST`: host<->local memory directions, 16 channels, `dummy_dma_ops`.
    - `DMA_ID_AFE_MEMIF`: device memory directions, base `AFE_BASE_ADDR`, channels `MT8188_MEMIF_NUM`, `memif_ops`.
  - `lib_dma`: exported DMA registry using `cache_to_uncache_init(...)`.
  - `dmac_init()`: initializes locks and sets `sof->dma_info`.
- **Dependencies**:
  - DMA core (`sof/lib/dma.h`), memif driver (`sof/drivers/afe-memif.h`).
  - Platform register/common headers (`mt8188-afe-reg.h`, `mt8188-afe-common.h`).
  - External ops symbols: `dummy_dma_ops`, `memif_ops`.
- **Integration role**:
  - Provides platform DMA inventory consumed by buffer movement and audio stream plumbing.
- **Risks**:
  - `dummy_dma_ops` on host DMA suggests placeholder/no-op behavior; needs confirmation that host DMA path is intentionally stubbed.
  - Channel counts and direction masks are hardcoded; drift from hardware description causes runtime transfer failures.
- **Study notes**:
  - `cache_to_uncache_init` implies runtime expects DMA descriptors in uncached/shared-visible memory; cache coherency assumptions are central here.

### `sources/multimedia/sof/src/platform/mt8188/lib/memory.c`
- **Purpose**: Declares static heap block pools/maps and initializes the platform memory map (`mm`) for SOF.
- **Important symbols/config**:
  - Block header arrays for:
    - system runtime (`sys_rt_block64/512/1024`)
    - module runtime (`mod_block16...4096`)
    - buffer heap (`buf_block`)
  - Block maps via `BLOCK_DEF(...)`: `sys_rt_heap_map`, `rt_heap_map`, `buf_heap_map`.
  - `memmap` (`struct mm`):
    - regions: `.system[0]`, `.system_runtime[0]`, `.runtime[0]`, `.buffer[0]`
    - each with base/size/free/capabilities (`RAM|CACHE|DMA`)
    - `.total.free` computed from all heap sizes.
  - `platform_init_memmap()`: assigns shared `memmap` to `sof->memory_map`.
- **Dependencies**:
  - SOF memory manager APIs/types (`mm_heap.h`, `memory.h`), topology/common headers.
  - Platform heap macros (`HEAP_*`) defined elsewhere.
- **Integration role**:
  - Core platform allocator configuration for system objects, module runtime allocations, and audio buffers.
- **Risks**:
  - Static sizing (`HEAP_*_COUNT*`, `HEAP_*_SIZE`) is compile-time fixed; mis-sizing leads to fragmentation or allocation failure under load.
  - Capability flags are uniformly permissive; if hardware has stricter memory domains, this may mask placement issues.
- **Study notes**:
  - Design separates small-block runtime heaps from buffer heap, which usually reduces contention/fragmentation between control objects and stream buffers.
  - Verify alignment and region boundaries in linker/platform memory layout files to ensure these bases/sizes are physically valid.

