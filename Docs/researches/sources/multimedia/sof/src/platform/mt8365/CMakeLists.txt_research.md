# Research: sources/multimedia/sof/src/platform/mt8365/CMakeLists.txt

Source group: `group-026056-adac1809c0c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8365/CMakeLists.txt`
- **Purpose**: Wires the MT8365 platform into the SOF build.
- **Important symbols/configuration**:
  - `add_subdirectory(lib)`: pulls platform-specific library subtree.
  - `add_local_sources(sof platform.c afe-platform.c)`: registers core platform sources.
  - `target_include_directories(sof_options INTERFACE ...)`: exports `include/arch` and `include/platform` headers to dependent targets.
- **Dependencies**: CMake helpers/macros from the parent SOF build system (`add_local_sources`, `sof_options`).
- **Integration role**: Entry point for compiling and exposing MT8365 platform code and headers.
- **Risks**: If include dirs drift from actual header layout, cross-platform or downstream compile failures occur.
- **Study notes**: Check sibling `lib/` CMake to see which low-level drivers are pulled for this platform.

---

### `sources/multimedia/sof/src/platform/mt8365/afe-platform.c`
- **Purpose**: Defines MT8365 AFE platform description used by generic AFE driver logic.
- **Important symbols/configuration**:
  - `memif_data[]`: per-MEMIF register map and feature bits (base/cur/end, fs fields, mono, enable, HD mode, MSB).
  - `mt8365_afe_rates[]`: sample-rate to register-value mapping.
  - `mt8365_afe_fs_timing()`: lookup helper for rate encoding.
  - `mt8365_afe2adsp_addr()` / `mt8365_adsp2afe_addr()`: address conversion stubs (currently identity).
  - `mtk_afe_platform`: exported platform descriptor consumed by AFE core.
- **Dependencies**:
  - SOF AFE base types: `sof/drivers/afe-drv.h`.
  - MT8365 register/enum headers: `mt8365-afe-regs.h`, `mt8365-afe-common.h`.
- **Integration role**: Hardware adaptation layer binding generic MediaTek AFE operations to MT8365 register layout.
- **Risks**:
  - `mt8365_afe_fs_timing()` returns `unsigned int` but uses `return -EINVAL;` on miss; can propagate as large unsigned value unless callers validate.
  - `MT8365_MEMIF_TDM_OUT` entry sets `.id = MT8365_MEMIF_DL2` (not `...TDM_OUT`), which looks inconsistent and may misidentify the memif.
  - Address remap functions are TODO; non-identity mapping platforms would break DMA/address programming.
- **Study notes**: Validate call sites for `irq_fs`/`afe_fs` error handling and compare MEMIF table against MT8365 hardware spec or Linux ASoC driver for ID/register consistency.

---

### `sources/multimedia/sof/src/platform/mt8365/mt8365.x.in`
- **Purpose**: Xtensa linker script template defining MT8365 firmware memory map, sections, heaps, stack, vectors, and ELF program headers.
- **Important symbols/configuration**:
  - `MEMORY` regions: vector segments, `sof_sram`, dedicated heap regions, stack, metadata/note regions.
  - `PHDRS`: loadable segments (`PT_LOAD`) and metadata notes (`PT_NOTE`).
  - `ENTRY(_ResetVector)`: firmware entry point.
  - Section placement for `.fw_ready`, `.fw_metadata`, `.text/.data/.bss`, and heap NOLOAD blocks.
  - Exported boundaries: `_system_heap_start/end`, `_runtime_heap_start/end`, `_buffer_heap_start/end`, stack sentries, etc.
- **Dependencies**:
  - Preprocessed constants from `<sof/lib/memory.h>` and Xtensa core ISA headers.
  - Build pipeline that runs CPP over `.x.in`.
- **Integration role**: Central contract between firmware image layout, boot/runtime initialization, host metadata parsing, and allocator setup.
- **Risks**:
  - Region size/alignment mismatches can cause overlap or hard-to-debug boot/runtime corruption.
  - Metadata section alignment (`_EXT_MAN_ALIGN_`) and copy sections must stay consistent with host/ext-manifest readers.
  - Heap/stack sizing errors can silently reduce headroom and trigger runtime instability.
- **Study notes**: Cross-check generated linker script/map file to confirm actual placement and verify no overlaps for target build configs.

---

### `sources/multimedia/sof/src/platform/mt8365/platform.c`
- **Purpose**: Implements MT8365 platform boot metadata, MPU setup, and runtime initialization flow.
- **Important symbols/configuration**:
  - `ready` (`.fw_ready`): IPC FW-ready structure/version payload sent to host.
  - `xsram_window` (`.fw_metadata`): ext-manifest window descriptors for upbox/downbox/debug/trace/stream/exception.
  - `timer_shared`: binds system timer (`OSTIMER0`, `SYSTICK_TIMER_IRQ`).
  - `__xt_mpu_init_table`: MPU regions/cache attributes placed in reset vector section.
  - `platform_boot_complete()`: writes FW-ready to mailbox and triggers host IRQ.
  - `platform_init()`: initializes mailbox regs, interrupts/clocks/schedulers, timer, DMA, IPC, DAI, trace DMA.
- **Dependencies**:
  - IPC/mailbox/ext-manifest headers, scheduler/RTOS APIs, DMA/DAI subsystems, Xtensa HAL/MPU definitions.
- **Integration role**: Platform bring-up glue connecting architecture startup, SOF core scheduling, device IO (DMA/DAI), and host IPC handshake.
- **Risks**:
  - `dmac_init()` failure returns `-ENODEV`; platform init abort path correctness depends on caller recovery handling.
  - MPU table comments indicate sample-derived mapping; if memory map changes and table is stale, access/cache behavior can break.
  - `NUM_MTK_WINDOWS` and window entries must remain synchronized with mailbox layout constants.
- **Study notes**: Trace boot sequence order dependencies (`platform_interrupt_init` -> clocks -> schedulers -> DMA/IPC/DAI) and verify mailbox offsets/sizes against platform memory definitions.

