# Research: sources/multimedia/sof/src/platform/imx8m/lib/CMakeLists.txt

Source group: `group-025978-8507f5841787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8m/lib/CMakeLists.txt`
- **Purpose**: Registers the i.MX8M platform support library sources for SOF build target `sof`.
- **Important symbols/config**:
  - `add_local_sources(sof ...)` includes `clk.c`, `dai.c`, `dma.c`, `memory.c`.
- **Dependencies**: Relies on SOF’s CMake macro layer (`add_local_sources`) and the target named `sof`.
- **Integration role**: This is the wiring point that ensures platform-specific init code is compiled into firmware.
- **Risks**:
  - Missing/extra source entries can silently drop or duplicate platform functionality.
- **Study notes**:
  - Any new low-level platform service file must be added here or it will never be linked.

### `sources/multimedia/sof/src/platform/imx8m/lib/clk.c`
- **Purpose**: Initializes per-core clock metadata for i.MX8M.
- **Important symbols/config**:
  - `platform_cpu_freq[]`: only one frequency `{800000000, 800000}` (Hz + kHz style pair via `freq_table`).
  - `STATIC_ASSERT(NUM_CPU_FREQ == ARRAY_SIZE(platform_cpu_freq), ...)` guards config/data mismatch.
  - `platform_clocks_info[NUM_CLOCKS]` shared storage.
  - `platform_clock_init(struct sof *sof)` populates each core’s `clock_info`.
  - Uses `CPU_DEFAULT_IDX`, `NOTIFIER_ID_CPU_FREQ`, `NOTIFIER_TARGET_CORE_MASK(i)`, `CONFIG_CORE_COUNT`.
  - `set_freq = NULL` indicates no runtime frequency-switch callback.
- **Dependencies**:
  - SOF core structures (`struct sof`, `clock_info`), notifier IDs/masks, shared-memory helper `platform_shared_get`.
  - Zephyr utility macro `ARRAY_SIZE`.
- **Integration role**:
  - Provides clock table and notification metadata used by common clock management paths.
- **Risks**:
  - Single fixed OPP means no DVFS scaling; higher-level code must tolerate static freq.
  - `NUM_CLOCKS`/`CONFIG_CORE_COUNT` assumptions must stay aligned with platform topology.
- **Study notes**:
  - Check where `NUM_CPU_FREQ`, `CPU_DEFAULT_IDX`, and notifier handling are defined to confirm expected runtime behavior.

### `sources/multimedia/sof/src/platform/imx8m/lib/dai.c`
- **Purpose**: Declares and exposes DAI instances (SAI + MICFIL) and initializes DAI locks.
- **Important symbols/config**:
  - `sai[]`: SAI instances with `.index` 1,2,3,5,6,7; each defines base, TX/RX FIFO offsets, depth `128`, watermark `64`, SDMA handshake IDs.
  - `micfil[]`: capture-only MICFIL DAI (`offset` set only for capture), handshake `24`, depth `32`.
  - `dti[]` (`struct dai_type_info`): maps `SOF_DAI_IMX_SAI` and `SOF_DAI_IMX_MICFIL` to arrays via `cache_to_uncache_init`.
  - `lib_dai`: exported DAI registry.
  - `dai_init()`: initializes spinlocks for SAI entries, assigns `sof->dai_info`.
- **Dependencies**:
  - Driver backends: `sai_driver`, `micfil_driver`.
  - IPC stream direction constants and platform register/base macros (`SAI_*_BASE`, `REG_SAI_*`, `MICFIL_BASE`, `REG_MICFIL_DATACH0`).
  - Zephyr spinlock API (`k_spinlock_init`).
- **Integration role**:
  - Central platform DAI topology consumed by IPC/topology/audio pipeline setup and DMA handshake routing.
- **Risks**:
  - Hard-coded handshake/channel IDs are board/SoC-specific; mismatch causes nonfunctional DMA audio paths.
  - `dai_init` initializes locks only for `sai[]`; if MICFIL lock usage exists elsewhere, verify it is initialized through another path.
  - Skipped SAI indices (e.g., 4) imply intentional hardware omission; topology must not reference absent DAIs.
- **Study notes**:
  - Cross-check these handshake IDs against SDMA script/event mapping and device tree/board config.

### `sources/multimedia/sof/src/platform/imx8m/lib/dma.c`
- **Purpose**: Declares platform DMA controllers and registers them with SOF.
- **Important symbols/config**:
  - `dma[PLATFORM_NUM_DMACS]`:
    - Host DMA (`DMA_ID_HOST`) with `dummy_dma_ops`, 16 channels, host mem directions.
    - SDMA3 (`DMA_ID_SDMA3`) with `sdma_ops`, 32 channels, base/IRQ metadata, device mask `SOF_DMA_DEV_SAI | SOF_DMA_DEV_MICFIL`.
  - `lib_dma` exposes uncached DMA array.
  - `dmac_init()` initializes per-DMA spinlocks and assigns `sof->dma_info`.
- **Dependencies**:
  - External ops tables `dummy_dma_ops`, `sdma_ops`.
  - Platform constants (`SDMA3_BASE`, `SDMA3_IRQ`, `SDMA3_IRQ_NAME`) and SOF DMA capability flags.
  - Zephyr spinlocks.
- **Integration role**:
  - Supplies DMA capabilities and endpoints used by DAI/host stream data movement.
- **Risks**:
  - MEM_TO_MEM explicitly not enabled; features expecting it will fail unless implemented elsewhere.
  - Incorrect IRQ/base config breaks runtime DMA servicing.
- **Study notes**:
  - Inspect `sdma_ops` implementation to understand channel allocation, ISR flow, and handshake binding.

### `sources/multimedia/sof/src/platform/imx8m/lib/memory.c`
- **Purpose**: Defines static heap/block allocator layout and publishes platform memory map.
- **Important symbols/config**:
  - Block header pools for:
    - `system_runtime`: 64/512/1024-byte classes.
    - `runtime` (modules): 16..4096-byte classes.
    - `buffer`: fixed `HEAP_BUFFER_BLOCK_SIZE`.
  - `block_map` arrays via `BLOCK_DEF(...)`.
  - `memmap` (`struct mm`) statically initializes:
    - `system`, `system_runtime`, `runtime`, `buffer` regions with base/size/free/caps.
    - `caps`: RAM + CACHE + DMA for all listed regions.
    - `total.free` as sum of all region sizes.
  - `platform_init_memmap()` sets `sof->memory_map` via `platform_shared_get`.
- **Dependencies**:
  - Heap sizing/base macros (`HEAP_*`) from platform config headers.
  - Memory manager structs/macros (`mm_heap`, `block_hdr`, `block_map`, `BLOCK_DEF`).
- **Integration role**:
  - Foundation for all platform allocations (system objects, module runtime data, audio buffers).
- **Risks**:
  - Compile-time heap constants must match linker/memory layout; mismatch can cause overlap/corruption.
  - Static block class distribution may fragment or starve certain allocation sizes under real workloads.
- **Study notes**:
  - Validate heap macros against linker script and platform memory map docs.
  - Profile allocator usage per pipeline topology to tune block counts (`HEAP_*_COUNT*`).

