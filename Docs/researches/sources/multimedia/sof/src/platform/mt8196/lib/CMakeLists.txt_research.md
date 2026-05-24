# Research: sources/multimedia/sof/src/platform/mt8196/lib/CMakeLists.txt

Source group: `group-026055-755b12800e8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8196/lib/CMakeLists.txt`
- **Purpose:** Registers MT8196 platform library sources into the `sof` target.
- **Important symbols/config:** `add_local_sources(sof ...)` includes `clk.c`, `dma.c`, `memory.c`, `dai.c`.
- **Dependencies:** SOF build system macros (`add_local_sources`) and target naming conventions.
- **Integration role:** Build-time aggregation point for platform bring-up primitives (clock, DMA, memory map, DAI).
- **Risks:** File omission/order mistakes here can silently exclude platform init logic from the image.
- **Study notes:** Use this as the entry point to identify platform-specific runtime init components.

### `sources/multimedia/sof/src/platform/mt8196/lib/clk.c`
- **Purpose:** Defines MT8196 CPU clock metadata and initializes per-core clock descriptors in `sof->clocks`.
- **Important symbols/config:**  
  `platform_cpu_freq[]` (26 MHz, 800 MHz), `NUM_CPU_FREQ` static assert, `platform_clocks_info`, `platform_clock_init()`, `CPU_DEFAULT_IDX`, `NOTIFIER_ID_CPU_FREQ`.
- **Dependencies:** SOF core structs/APIs (`struct sof`, `platform_shared_get`, notifier masks), RTOS clock/wait headers, trace/UUID infra.
- **Integration role:** Supplies clock/frequency model to SOF core while explicitly disabling firmware-side frequency switching (`set_freq = NULL`), relying on host clock control.
- **Risks:**  
  Host/firmware assumptions are tightly coupled; wrong `CPU_DEFAULT_IDX` or `NUM_CPU_FREQ` mismatch can break runtime expectations. No dynamic DVFS from SOF may limit power/perf tuning flexibility.
- **Study notes:** Comment documents key policy: active at 800 MHz, low power WFI at 26 MHz, host-controlled switching.

### `sources/multimedia/sof/src/platform/mt8196/lib/dai.c`
- **Purpose:** Declares and initializes MT8196 AFE DAI instances and exposes them through SOF DAI registry.
- **Important symbols/config:**  
  `afe_dai_handshake[]` via `AFE_HANDSHAKE(...)`, `afe_dai[]`, `dti[]`, `lib_dai`, `dai_init()`, `afe_dai_driver`.
- **Dependencies:** IPC DAI/stream types, SOF DAI framework, AFE platform headers (`mt8196-afe-common.h`), spinlocks.
- **Integration role:** Binds logical DAI IDs to IRQ/MEMIF handshakes and publishes them through `sof->dai_info` for pipeline/device setup.
- **Risks:**  
  Handshake table correctness is critical; mismatch can route streams/IRQs incorrectly. Existing TODO (`fifo[0]` playback/capture target) signals incomplete direction-specific FIFO assignment.
- **Study notes:** Current design uses one handshake per DAI entry and initializes locking early for refcount safety.

### `sources/multimedia/sof/src/platform/mt8196/lib/dma.c`
- **Purpose:** Defines platform DMA controller descriptors and registers them with SOF.
- **Important symbols/config:**  
  `dma[]` with two controllers: `DMA_ID_HOST` (dummy ops, 16 channels) and `DMA_ID_AFE_MEMIF` (`memif_ops`, `MT8196_MEMIF_NUM`, `AFE_BASE_ADDR`), `lib_dma`, `dmac_init()`.
- **Dependencies:** SOF DMA framework, AFE memif driver (`memif_ops`), RTOS spinlock/interrupt headers, MT8196 AFE register/common headers.
- **Integration role:** Provides DMA inventory (`sof->dma_info`) used by host transfers and AFE memif audio data movement.
- **Risks:**  
  `dummy_dma_ops` on host DMA implies placeholder/non-functional path unless intentionally handled elsewhere. Channel counts and base address must match hardware spec.
- **Study notes:** `cache_to_uncache_init()` indicates explicit cacheability handling for DMA descriptor visibility.

### `sources/multimedia/sof/src/platform/mt8196/lib/memory.c`
- **Purpose:** Statically defines MT8196 SOF heap/block allocator layout and exports platform memory map.
- **Important symbols/config:**  
  Block arrays (`sys_rt_block*`, `mod_block*`, `buf_block`), maps (`sys_rt_heap_map`, `rt_heap_map`, `buf_heap_map`), `memmap` (`system`, `system_runtime`, `runtime`, `buffer`, `total`), `platform_init_memmap()`.
- **Dependencies:** SOF memory manager types/macros (`struct mm`, `struct block_map`, `BLOCK_DEF`), heap size/base macros from platform config.
- **Integration role:** Central allocator topology for runtime components and buffers; assigned to `sof->memory_map` via shared-memory accessor.
- **Risks:**  
  Entire layout depends on compile-time heap macros being consistent and non-overlapping; wrong counts/sizes can cause fragmentation or allocation failures. No runtime validation shown here.
- **Study notes:** All regions are tagged with RAM/CACHE/DMA capabilities, indicating broad reuse across control/data paths.

