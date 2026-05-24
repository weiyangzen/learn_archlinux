# Research: sources/multimedia/sof/src/platform/amd/renoir/lib/CMakeLists.txt

Source group: `group-025957-574b779fabf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/renoir/lib/CMakeLists.txt`
- **Purpose**: Registers Renoir platform library sources into the `sof` build target.
- **Important symbols/config**: `add_local_sources(sof ...)` adds `clk.c`, `dai.c`, `dma.c`, `memory.c`.
- **Dependencies**: CMake helper `add_local_sources` from SOF build system.
- **Integration role**: Defines the compilation unit boundary for Renoir platform support in this directory.
- **Risks**: Missing/extra files here silently alter platform feature availability at link time.
- **Study notes**: Use this file first to map what code is considered “platform lib” for Renoir.

### `sources/multimedia/sof/src/platform/amd/renoir/lib/clk.c`
- **Purpose**: Initializes platform clock metadata and provides ACP↔SMU clock-change messaging via SMN register access.
- **Important symbols/config**:
  - `platform_cpu_freq[]`: single entry `200000000` Hz (`NUM_CPU_FREQ` checked by `STATIC_ASSERT`).
  - `platform_clocks_info[NUM_CLOCKS]` in shared memory.
  - `acp_reg_read_via_smn()` / `acp_reg_write_via_smn()`: indirect register access through SRBM/MP1 aperture.
  - `acp_change_clock_notify()`: sends `ACP_SMU_MSG_SET_ACLK` after writing argument registers.
  - `platform_clock_init()`: fills per-core `clock_info` (`default_freq_idx`, notifier fields, `set_freq = NULL`).
- **Dependencies**:
  - SOF clock/notifier/shared-memory infrastructure.
  - Platform register macros/types from `platform/chip_registers.h`.
  - Low-level MMIO helpers `io_reg_read/io_reg_write`.
- **Integration role**: Supplies clock table and notification wiring to `sof->clocks`; provides mechanism to notify SMU of ACP clock changes.
- **Risks**:
  - Poll loops are busy-wait with large counters and no timeout error propagation in writer path.
  - `acp_reg_read_via_smn()` returns `-1` via `uint32_t` (wraps to `0xFFFFFFFF`), caller expectations must match.
  - `size` arguments are unused in SMN helpers.
  - `set_freq = NULL` implies clock framework may be metadata-only unless another path triggers `acp_change_clock_notify()`.
- **Study notes**: Trace call sites of `acp_change_clock_notify()` and clock framework hooks to confirm actual runtime frequency-switch path.

### `sources/multimedia/sof/src/platform/amd/renoir/lib/dai.c`
- **Purpose**: Declares Renoir DAI instances/types (DMIC, SP, optional BT) and initializes their locks.
- **Important symbols/config**:
  - DAI arrays: `acp_dmic_dai[]`, `spdai[]`, optional `btdai[]` under `ACP_BT_ENABLE`.
  - `dti[]` maps SOF DAI type IDs (`SOF_DAI_AMD_DMIC`, `SOF_DAI_AMD_SP`, optional `SOF_DAI_AMD_BT`) to arrays.
  - `lib_dai` exported as platform DAI registry.
  - `dai_init()` initializes `k_spinlock` per DAI and sets `sof->dai_info`.
  - FIFO config includes offsets/depth/handshake IDs per stream direction.
- **Dependencies**:
  - Driver symbols: `acp_dmic_dai_driver`, `acp_spdai_driver`, optional `acp_btdai_driver`.
  - IPC stream direction constants and SOF DAI core types.
- **Integration role**: Platform binding layer between generic SOF DAI framework and ACP-specific interface instances.
- **Risks**:
  - `spdai` defines two indices (`0`, `1`) with identical FIFO/handshake config; validity depends on hardware multiplexing assumptions.
  - Build-time feature flag `ACP_BT_ENABLE` changes ABI surface (available DAI types/devices).
- **Study notes**: Verify how handshake IDs map to DMA channels/interrupt routing in ACP driver code.

### `sources/multimedia/sof/src/platform/amd/renoir/lib/dma.c`
- **Purpose**: Declares platform DMA controllers/capabilities and performs DMA descriptor base programming at init.
- **Important symbols/config**:
  - `dma[]` shared array of `struct dma` with entries for host DMA, DMIC DMA, SP DMA, optional BT DMA.
  - Per-entry config: `.id`, `.dir`, `.devs`, `.caps`, `.base`, `.channels`, `.irq`, `.ops`.
  - `lib_dma`: exposes uncached DMA array via `cache_to_uncache_init`.
  - `acp_dma_init()`: computes descriptor base from scratch-memory struct, subtracts `ACP_ADDR_MASK`, writes ACP descriptor registers, initializes locks, sets `sof->dma_info`.
- **Dependencies**:
  - External ops tables: `acp_dma_ops`, `acp_dmic_dma_ops`, `acp_dai_sp_dma_ops`, optional `acp_dai_bt_dma_ops`.
  - ACP register/scratch-memory definitions.
  - SOF DMA core and spinlock API.
- **Integration role**: Central DMA topology for Renoir; bridges ACP hardware DMA blocks to SOF DMA abstraction.
- **Risks**:
  - Descriptor base arithmetic (`- ACP_ADDR_MASK`) is hardware-address-model dependent; fragile if address map changes.
  - `ACP_DMA_DESC_MAX_NUM_DSCR` hardcoded to `0x1`; may constrain descriptor usage if hardware/software expectations differ.
  - Shared IRQ usage (`IRQ_NUM_EXT_LEVEL5`) across multiple DMA entries could increase interrupt handling complexity.
- **Study notes**: Cross-check descriptor memory layout in `fw_scratch_mem.h` and DMA driver ops to confirm descriptor count assumptions.

### `sources/multimedia/sof/src/platform/amd/renoir/lib/memory.c`
- **Purpose**: Defines static heap/block allocator maps for Renoir and publishes them to the SOF core.
- **Important symbols/config**:
  - Block pools for system runtime (`sys_rt_block*`), runtime/modules (`mod_block*`), and buffers (`buf_block`).
  - Block maps: `sys_rt_heap_map`, `rt_heap_map`, `buf_heap_map` with `BLOCK_DEF(...)`.
  - Global `memmap` (`struct mm`) defines regions: `system`, `system_runtime`, `runtime`, `buffer`, plus `total.free`.
  - Capabilities flags include RAM/DMA, and buffer heap also has CACHE + HP.
  - `platform_init_memmap()` sets `sof->memory_map` via `platform_shared_get`.
- **Dependencies**:
  - Heap sizing/count/base macros (`HEAP_*`) from platform config.
  - SOF memory manager types/macros (`struct mm`, `BLOCK_DEF`, capability flags).
- **Integration role**: Platform-specific memory topology consumed by SOF allocators and component/runtime memory requests.
- **Risks**:
  - All sizing is compile-time; misconfigured `HEAP_*` macros can cause fragmentation or insufficient pool coverage.
  - Buffer heap caps include cache/high-performance, so cache-coherency expectations must match DMA users.
- **Study notes**: Next step is correlating `HEAP_*` macro definitions with expected workload (pipelines/components) to assess headroom and fragmentation behavior.

