# Research: sources/multimedia/sof/src/platform/mt8188/afe-platform.c

Source group: `group-026035-962865bc4f5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8188/CMakeLists.txt`

- **Purpose**: Registers MT8188 platform sources into the SOF build and exposes MT8188-specific include paths.
- **Important symbols/configuration**:
  - `add_subdirectory(lib)`: pulls in platform-local library code.
  - `add_local_sources(sof platform.c afe-platform.c)`: compiles core platform init and AFE mapping into target `sof`.
  - `target_include_directories(sof_options INTERFACE ...)`: exports `include/arch` and `include/platform` headers to dependents.
- **Dependencies**: Relies on top-level CMake helpers (`add_local_sources`, `sof_options`, `PROJECT_SOURCE_DIR`) and existing `lib/` subtree.
- **Integration role**: Entry point wiring for MT8188 platform in build graph; without it, platform runtime and AFE glue would not be linked.
- **Risks**:
  - Missing/incorrect include path propagation can cause subtle cross-platform header resolution issues.
  - Source list drift (forgetting to add new platform files) silently omits required runtime features.
- **Study notes**: Compare with other MediaTek platform CMake files to confirm expected source/include parity and optional components.

## `sources/multimedia/sof/src/platform/mt8188/afe-platform.c`

- **Purpose**: Defines MT8188 AFE platform descriptor: memif register layout and sample-rate-to-hardware-timing mapping used by generic AFE driver logic.
- **Important symbols/configuration**:
  - `memif_data[MT8188_MEMIF_NUM]`: static per-memif HW map for `DL2`, `DL3`, `UL4`, `UL5` (base/cur/end regs, fs field, enable bit, HD bit, channel field, MSB registers).
  - `mt8188_afe_rates[]`: explicit mapping of common 8k-family and 44.1k-family rates to register values.
  - `mt8188_afe_fs_timing(rate)`: lookup helper; returns mapped value or `-EINVAL`.
  - `mtk_afe_platform`: exported platform struct with base address, memif table, dai count, and callbacks (`afe_fs`, `irq_fs`).
- **Dependencies**:
  - SOF AFE core (`sof/drivers/afe-drv.h`) expects `struct mtk_base_afe_platform` contract.
  - MT8188 register/enum headers (`mt8188-afe-reg.h`, `mt8188-afe-common.h`) provide constants and memif IDs.
- **Integration role**: Hardware adaptation layer between MT8188 register map and shared MediaTek AFE framework.
- **Risks**:
  - `mt8188_afe_fs_timing()` returns `unsigned int` but uses `-EINVAL`; error signaling relies on callers handling wrapped unsigned values carefully.
  - Hardcoded register shifts/masks are fragile against SoC revision changes.
  - `memif_32bit_supported = 0` may constrain format support; changing this requires end-to-end verification.
- **Study notes**:
  - Validate that all runtime-used memifs are represented (only subset shown).
  - Trace callers of `.afe_fs/.irq_fs` to confirm error handling path for unsupported sample rates.

## `sources/multimedia/sof/src/platform/mt8188/mt8188.x.in`

- **Purpose**: Xtensa linker script template (CPP-processed) defining MT8188 firmware memory map, section placement, ELF program headers, heaps, stack, and firmware metadata regions.
- **Important symbols/configuration**:
  - `IMAGE_LOC` selects `sof_sram` vs `sof_dram` via `CONFIG_MEDIATEK_DRAM_IMAGE`.
  - `MEMORY` defines vector regions, image RAM, heap partitions (`system`, `runtime`, `buffer`), stack, UUID/log/metadata note segments.
  - `PHDRS` maps loadable and note segments for firmware image layout.
  - `ENTRY(_ResetVector)` and vector section placement (`.ResetVector.*`, interrupt vectors) establish boot/exception layout.
  - Functional sections: `.fw_ready`, `.rodata`, `.text`, `.data`, `.bss`, heaps (`NOLOAD`), `.fw_metadata`, static UUID/log tables.
  - Exported boundary symbols (`_bss_start/end`, `_system_heap_start/end`, `_sof_stack_*`, etc.) support runtime allocators/init code.
- **Dependencies**:
  - Macro values from `sof/lib/memory.h` and `xtensa/config/core-isa.h`.
  - Section names used by C attributes (`__section(".fw_ready")`, `__section(".fw_metadata")`, reset/vector sections).
- **Integration role**: Central contract tying compiled objects, boot ROM expectations, runtime memory manager, IPC metadata, and debugging data into one consistent image layout.
- **Risks**:
  - Any mismatch between C section attributes and linker section definitions can break boot or metadata discovery.
  - Heap/stack sizing and alignment errors can cause runtime corruption.
  - Switching `IMAGE_LOC` to DRAM changes performance/cache behavior and may expose MPU/cache attribute assumptions.
- **Study notes**:
  - Cross-check symbol consumers in allocator/startup code.
  - Inspect generated linker script/map file for final addresses and overlap validation.

## `sources/multimedia/sof/src/platform/mt8188/platform.c`

- **Purpose**: MT8188 platform bootstrap/runtime initialization: firmware-ready IPC metadata, MPU setup, timers/schedulers, DMA, IPC, DAI, and idle wait hook.
- **Important symbols/configuration**:
  - `ready` (`.fw_ready`): `sof_ipc_fw_ready` structure sent to host after boot with version/ABI/hash.
  - `xsram_window` (`.fw_metadata`): extended manifest window table (`NUM_MTK_WINDOWS = 6`) describing mailbox/debug/trace/stream/exception shared regions.
  - `timer_shared`: default OSTIMER source (`OSTIMER0`, IRQ `MTK_DSP_IRQ_OSTIMER32`).
  - `__xt_mpu_init_table` + `__xt_mpu_init_table_size` in reset section: static MPU regions for infra/sram/dram cached + non-cacheable windows.
  - `platform_boot_complete()`: writes `ready` into DSP mailbox and notifies host IRQ.
  - `platform_init()`: initializes interrupts/clocks, EDF + LL schedulers, timer domains, system agent tick, DMAC, DMA domain scheduler, IPC, DAI, optional trace DMA, heap trace.
  - Power/idle hooks: `platform_context_save()` resets CPU clock; `platform_wait_for_interrupt()` delegates to arch layer.
- **Dependencies**:
  - Broad SOF core subsystems (IPC, scheduler, DMA, DAI, mailbox, clocks, trace, ext manifest).
  - Xtensa HAL (`xthal_MPU_entry`, interrupt wait).
  - MT8188 platform timer/IRQ definitions.
- **Integration role**: Main platform bring-up bridge between generic SOF firmware lifecycle and MT8188 hardware/platform policies.
- **Risks**:
  - Boot readiness depends on mailbox layout matching linker/manifest constants.
  - MPU entries are hardcoded and explicitly noted as core-specific; reuse on other cores risks invalid access/cache policy.
  - `dmac_init`/`dai_init` failures short-circuit init; upstream boot flow must handle partial init cleanly.
- **Study notes**:
  - Verify manifest window offsets/sizes against mailbox header definitions.
  - Follow init ordering constraints (clock/timer before schedulers, DMA before DMA-domain LL scheduler, IPC before host transactions).

