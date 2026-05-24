# Research: sources/multimedia/sof/src/platform/amd/vangogh/lib/CMakeLists.txt

Source group: `group-025964-e5473b0ffd5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/vangogh/lib/CMakeLists.txt`
- Purpose: Registers Vangogh platform library sources into SOF build target `sof`.
- Important symbols/configuration: `add_local_sources(sof clk.c dai.c dma.c memory.c)` defines the platform lib compilation unit set.
- Dependencies: CMake helper macro infrastructure from SOF build system (`add_local_sources`).
- Integration role: Controls whether clock/DAI/DMA/memory platform code is linked for AMD Vangogh.
- Risks: Missing file entry here silently drops platform functionality at link/runtime; ordering is usually not critical but omission is.
- Study notes: This is the entry point to confirm platform-lib coverage during bring-up or bisecting platform regressions.

## `sources/multimedia/sof/src/platform/amd/vangogh/lib/clk.c`
- Purpose: Defines CPU clock table and sends ACP ACLK change requests to SMU via SMN register access path.
- Important symbols/configuration: `platform_cpu_freq[]` (single 600 MHz entry), `platform_clocks_info[NUM_CLOCKS]`, `acp_reg_read_via_smn()`, `acp_reg_write_via_smn()`, `acp_change_clock_notify()`, `platform_clock_init()`, `STATIC_ASSERT(NUM_CPU_FREQ == ARRAY_SIZE(...))`.
- Dependencies: SOF clock/notifier/core config (`struct clock_info`, `CONFIG_CORE_COUNT`, notifier IDs/masks), low-level MMIO APIs (`io_reg_read/write`), platform register constants (`PU_REGISTER_BASE`, `ACP_SRBM_*`, `MP1_SMN_C2PMSG_*`, `ACP_SMU_MSG_SET_ACLK`), ACP status union type `acp_srbm_cycle_sts_t`.
- Integration role: Populates `sof->clocks` and immediately notifies SMU to set 600 MHz ACLK during platform init.
- Risks: Busy-wait loops with finite polling and no explicit error propagation from `acp_change_clock_notify`; `size` args are unused; `acp_reg_read_via_smn()` returns `-1` through unsigned type path; potential boot stall/perf impact if SMU response is delayed.
- Study notes: Compare with other AMD SOF platforms for expected retry/error policy and whether runtime frequency scaling is intentionally disabled (`set_freq = NULL`).

## `sources/multimedia/sof/src/platform/amd/vangogh/lib/dai.c`
- Purpose: Declares static DAI instances/types for HS/SP (and optional BT) and initializes their locks.
- Important symbols/configuration: `hsdai[]`, `spdai[]`, optional `btdai[]` under `ACP_BT_ENABLE`; `dti[]` mapping SOF DAI type IDs to arrays; exported `lib_dai`; `dai_init()` assigns `sof->dai_info`.
- Dependencies: ACP DAI driver objects (`acp_hsdai_driver`, `acp_spdai_driver`, optional `acp_btdai_driver`), IPC stream direction constants, SOF DAI framework, spinlock API.
- Integration role: Provides platform-specific FIFO offsets/handshakes and driver bindings used by SOF DAI enumeration/open paths.
- Risks: Handshake IDs and FIFO offsets are hardcoded; BT feature gating changes type table shape at compile time; wrong mapping causes stream routing failures.
- Study notes: Validate handshake values against ACP DMA/interrupt routing docs and keep DAI/DMA capability IDs aligned.

## `sources/multimedia/sof/src/platform/amd/vangogh/lib/dma.c`
- Purpose: Defines platform DMA controller descriptors (host + DAI engines), initializes descriptor base MMIO registers, and exports DMA info.
- Important symbols/configuration: `dma[PLATFORM_NUM_DMACS]` with entries for `DMA_ID_DMA0`, `DMA_ID_DAI_HS`, `DMA_ID_DAI_SP`, optional BT; ops bindings (`acp_dma_ops`, `acp_dai_*_dma_ops`); `ACP_ADDR_MASK`; `acp_dma_init()`.
- Dependencies: DMA core types/constants, ACP DMA ops implementations (externs), scratch memory layout (`acp_scratch_mem_config_t`, `PU_SCRATCH_REG_BASE`, `SCRATCH_REG_OFFSET`), register constants (`ACP_DMA_DESC_BASE_ADDR`, `ACP_DMA_DESC_MAX_NUM_DSCR`), spinlock API.
- Integration role: Publishes `sof->dma_info` and programs hardware descriptor base used by ACP DMA engine.
- Risks: Descriptor base address derivation subtracts fixed mask (`ACP_ADDR_MASK`) and assumes address model; `ACP_DMA_DESC_MAX_NUM_DSCR` set to `0x1` may be platform-constrained but easy to misread; optional BT alters DMA count/IDs at build time.
- Study notes: Cross-check descriptor base translation against platform memory map and firmware linker placement to avoid DMA descriptor corruption.

## `sources/multimedia/sof/src/platform/amd/vangogh/lib/memory.c`
- Purpose: Statically defines SOF heap topology (system, system runtime, runtime, buffer) and exposes it to core.
- Important symbols/configuration: Block header arrays (`sys_rt_block*`, `mod_block*`, `buf_block`), block maps (`sys_rt_heap_map`, `rt_heap_map`, `buf_heap_map`) via `BLOCK_DEF`, global `memmap` (`struct mm`), `platform_init_memmap()`.
- Dependencies: Heap size/count/base macros (`HEAP_*`), SOF memory capability flags (`SOF_MEM_CAPS_*`), memory manager structures (`struct mm`, `struct block_map`, `struct block_hdr`), platform headers providing region constants.
- Integration role: Supplies allocator metadata through `sof->memory_map`; allocator behavior and fragmentation characteristics depend on these block classes.
- Risks: Static partitioning can underfit workload mixes; count/size macro mismatches can cause allocation pressure or wasted SRAM; buffer heap caps include cache/high-perf flags so coherence assumptions matter.
- Study notes: For tuning, inspect real allocation histograms versus `HEAP_RT_COUNT*` buckets and verify total/free accounting against linker memory regions.

