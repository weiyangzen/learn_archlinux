# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/lib/CMakeLists.txt

Source group: `group-025939-63aa8d52bae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/lib/CMakeLists.txt`
- **Purpose:** Registers ACP 7.0 platform library sources into SOF build via `add_local_sources(sof ...)`.
- **Important symbols/config:** Source list is fixed to `clk.c`, `dai.c`, `dma.c`, `memory.c`.
- **Dependencies:** Relies on SOF CMake helpers (`add_local_sources`) and build-system inclusion of this directory.
- **Integration role:** This is the composition point for ACP 7.0 platform support at lib layer.
- **Risks:** Missing file in this list silently drops subsystem support from build.
- **Study notes:** Use this file first to locate the platform bring-up surface.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/lib/clk.c`
- **Purpose:** Implements ACP 7.0 clock/PLL control, SMN register access helpers, DFS divider programming, and SOF clock info init.
- **Important symbols/config:**
  - `platform_cpu_freq[] = {600000000}` with `STATIC_ASSERT(... == NUM_CPU_FREQ)`.
  - `platform_clocks_info[NUM_CLOCKS]` populated in `platform_clock_init()`.
  - Low-level SMN helpers: `acp_reg_read_via_smn()`, `acp_reg_write_via_smn()`.
  - PLL/DFS flow: `audio_pll_power_off/on()`, `audio_pll_mode_switch()`, `clk7_init_vco()`, `acp_change_clock_notify()`.
  - `PLL_MODE` enum exists, but switch handling currently only implements `PLL_MODE_32KHZ_LPPM`.
- **Dependencies:** Heavy dependence on ACP register definitions/bitfields from platform headers (`fw_scratch_mem.h`, ACP clock register types/macros), SOF notifier/clock structures, trace infra.
- **Integration role:** Hardware clock control backend for ACP 7.0; initializes per-core clock metadata used by SOF core.
- **Risks:**
  - `acp_change_clock_notify()` hardcodes `clock_type = acp_aclk_clock`; SCLK path is present but unreachable here.
  - `acp_reg_read_via_smn()` returns `-1` from `uint32_t` path on timeout; callers may not consistently detect error.
  - `size` args are unused in SMN read/write helpers.
  - `audio_pll_mode_switch()` has unused parameter `fcw_denom`; mode switch coverage is partial (`default` logs invalid mode).
  - Busy-wait loops/polling without explicit timeout error propagation may hide hardware faults.
- **Study notes:** Trace expected init sequence: `clk7_init_vco()` -> PLL stop/config/start -> DFS bypass exit -> DFS/bypass programming; then `platform_clock_init()` sets SOF-visible clock table.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/lib/dai.c`
- **Purpose:** Declares ACP 7.0 DAI instances and exports platform DAI type registry.
- **Important symbols/config:**
  - DAI arrays: `acp_dmic_dai`, `hsdai`, `swaudiodai`, optional `spdai`, `sp_virtual_dai`, `btdai`.
  - Registry: `dti[]` (`struct dai_type_info`) and `lib_dai`.
  - Init: `dai_init()` initializes per-DAI spinlocks, then sets `sof->dai_info = &lib_dai`.
  - Compile-time feature gates: `ACP_SP_ENABLE`, `ACP_BT_ENABLE`.
- **Dependencies:** DAI driver symbols (`acp_*_dai_driver`) and platform FIFO offset/channel macros from `acp_dai_dma.h`; IPC stream direction enums.
- **Integration role:** Maps logical SOF DAI types to ACP hardware endpoints/FIFOs and handshakes for runtime pipeline setup.
- **Risks:**
  - Correctness depends on many hardcoded FIFO offsets/handshake IDs; misalignment causes routing failures.
  - Feature flags alter exposed DAI topology; firmware/topology mismatches are possible if build flags differ.
  - Some DAIs reuse base/offset patterns across indices; verify expected hardware multiplexing semantics.
- **Study notes:** For debugging route issues, inspect `dti[]` ordering and per-direction FIFO handshake values first.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/lib/dma.c`
- **Purpose:** Defines ACP 7.0 DMA controller descriptors and initializes DMA subsystem binding in SOF.
- **Important symbols/config:**
  - Global `dma[PLATFORM_NUM_DMACS]` with per-engine IDs/caps/dirs/channels/IRQs and `ops`.
  - Export `lib_dma` and `acp_dma_init()`.
  - `acp_dma_init()` programs descriptor base via scratch memory (`ACP_DMA_DESC_BASE_ADDR`) and sets max descriptors (`ACP_DMA_DESC_MAX_NUM_DSCR = 0x1`), initializes DMA locks, binds `sof->dma_info`.
- **Dependencies:** External DMA ops implementations (`acp_dma_ops`, `acp_dmic_dma_ops`, `acp_dai_hs_dma_ops`, etc.), ACP scratch/register layout macros, IRQ defines.
- **Integration role:** Central DMA inventory that DAI/host paths use for channel allocation and transfer operations.
- **Risks:**
  - Descriptor base uses hardcoded subtraction (`- 0x9C700000`), strongly coupling to address map assumptions.
  - Optional SP/BT entries are compile-flag dependent; topology/runtime must match.
  - `DMA_DEV_SP` appears in HS DMA entry; validate intended device classification.
- **Study notes:** Cross-check each DMA `id/caps/devs` against corresponding DAI type usage to ensure pipeline-to-DMA matching.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/lib/memory.c`
- **Purpose:** Statically defines ACP 7.0 SOF heap layout and block allocators for system/runtime/module/buffer memory classes.
- **Important symbols/config:**
  - Block headers/maps for:
    - `system_runtime`: 64/512/1024-byte classes.
    - `runtime`: 16..2048-byte classes.
    - `buffer`: fixed `HEAP_BUFFER_BLOCK_SIZE`.
  - Global `memmap` (`struct mm`) configures regions, capacities, free counters, and capability flags.
  - `platform_init_memmap()` binds `sof->memory_map = &memmap`.
- **Dependencies:** Heap geometry macros (`HEAP_*`) and memory capability flags from platform/SOF headers.
- **Integration role:** Provides allocator topology used by SOF core and components on ACP 7.0.
- **Risks:**
  - Entirely macro-driven sizing; wrong `HEAP_*` constants can cause fragmentation or allocation pressure.
  - Buffer heap marked with cache/high-performance caps; consumers must respect coherency expectations.
- **Study notes:** Validate memory pressure issues by correlating allocation patterns with these fixed block-class counts and region sizes.

