# Research: sources/multimedia/sof/src/platform/mt8186/afe-platform.c

Source group: `group-026028-7f3211d90597`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/mt8186/CMakeLists.txt`
- **Purpose:** Registers MT8186 platform sources and include paths into the SOF build.
- **Important symbols/configuration:** `add_subdirectory(lib)`, `add_local_sources(sof platform.c afe-platform.c)`, `target_include_directories(sof_options INTERFACE .../include/arch .../include/platform)`.
- **Dependencies:** Relies on SOF CMake helpers (`add_local_sources`) and an existing `sof_options` target.
- **Integration role:** This is the platform build hook that makes MT8186 core init (`platform.c`) and AFE plumbing (`afe-platform.c`) part of the firmware.
- **Risks:** Misconfigured include directories or missing `lib/` subdir would fail build or select wrong platform headers.
- **Study notes:** Minimal file, but it defines the compilation boundary for MT8186 platform support.

## FILE: `sources/multimedia/sof/src/platform/mt8186/afe-platform.c`
- **Purpose:** Declares MT8186 AFE (Audio Front-End) platform data used by generic AFE driver code: memif register maps, sample-rate encoding, and address translation hooks.
- **Important symbols/configuration:**  
  - `memif_data[MT8186_MEMIF_NUM]` with explicit entries for `DL1`, `DL2`, `UL1`, `UL2` and per-memif register offsets/bitfields.  
  - `mt8186_afe_rates[]` + `mt8186_afe_fs_timing()` map Hz rates to hardware enum values.  
  - `mt8186_afe2adsp_addr()` / `mt8186_adsp2afe_addr()` currently pass-through with TODO remap comments.  
  - Exported `struct mtk_base_afe_platform mtk_afe_platform` ties everything together (`base_addr`, memif counts, callbacks).
- **Dependencies:** `sof/drivers/afe-drv.h` (platform structs), `mt8186-afe-regs.h` and `mt8186-afe-common.h` (register/ID macros), `errno.h`.
- **Integration role:** Supplies SoC-specific constants/callbacks so shared AFE code can configure DMA memifs, format/rate fields, and address handling.
- **Risks:**  
  - `mt8186_afe_fs_timing()` returns `-EINVAL` from an `unsigned int` function (wraparound sentinel risk if callers don’t validate).  
  - Address remap callbacks are TODO no-ops; could break if AFE/ADSP spaces diverge.  
  - Many fields set to `-1` imply “unsupported”; generic code must correctly gate access.
- **Study notes:** Rate table includes both 48k and 44.1k families up to 384k/352.8k, indicating broad clock mode support in register encoding.

## FILE: `sources/multimedia/sof/src/platform/mt8186/mt8186.x.in`
- **Purpose:** Preprocessed Xtensa linker script defining MT8186 firmware memory map, vector placement, loadable segments, heaps/stacks, and metadata sections.
- **Important symbols/configuration:**  
  - `IMAGE_LOC` switches between `sof_sram` and `sof_dram` via `CONFIG_MEDIATEK_DRAM_IMAGE`.  
  - `MEMORY` regions for reset/interrupt vectors, runtime image, heaps (`system`, `runtime`, `buffer`), stack, and note/metadata regions.  
  - `PHDRS` maps regions to `PT_LOAD` or `PT_NOTE`.  
  - `ENTRY(_ResetVector)`; section placement for `.fw_ready`, `.fw_metadata`, `.static_uuid_entries`, `.static_log_entries`.  
  - Exports many linker symbols (`_text_start`, `_bss_start`, heap boundaries, stack markers) used by runtime code.
- **Dependencies:** Macros/constants from `sof/lib/memory.h` and `xtensa/config/core-isa.h`; build-time config defines (heap sizes/bases, SRAM/DRAM bounds, mailbox-related sections indirectly).
- **Integration role:** Central contract between binary layout and runtime initialization (boot vectors, allocators, IPC metadata, tracing/log tables, exception/debug support).
- **Risks:**  
  - Any mismatch between linker memory constants and hardware/MPU setup can cause boot faults or silent corruption.  
  - Heap/stack boundaries are fixed-size arithmetic; config drift can create overlaps.  
  - Alignment-sensitive sections (`_EXT_MAN_ALIGN_`, heap alignments) are easy to break when editing.
- **Study notes:** Script explicitly preserves init/fini/ctor/dtor and Xtensa profiling sections; `.bss` bounds are serialized into a table in `.rodata` for runtime zeroing logic.

## FILE: `sources/multimedia/sof/src/platform/mt8186/platform.c`
- **Purpose:** MT8186 platform bring-up logic plus firmware-ready/extended-manifest metadata exposed to host.
- **Important symbols/configuration:**  
  - `ready` (`struct sof_ipc_fw_ready`) in `.fw_ready` with ABI/version/hash fields.  
  - `xsram_window` (`struct ext_man_windows`) in `.fw_metadata` defines 6 IPC mailbox regions (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`).  
  - `timer_shared` uses `OSTIMER0` and `MTK_DSP_IRQ_OSTIMER32`.  
  - `__xt_mpu_init_table[]` overrides MPU regions (SRAM/DRAM cached + non-cacheable window).  
  - `platform_init()` init order: interrupts/clocks → EDF/LL schedulers → timer domain/start → system agent → DMA → DMA LL domain → IPC → DAI → optional trace DMA.
- **Dependencies:** Core SOF subsystems (`ipc`, schedulers, DMA, DAI, mailbox, clock/cpu/timer, trace) and Xtensa MPU HAL.
- **Integration role:** This is the platform entry layer that connects generic SOF core to MT8186 hardware and host-visible boot metadata.
- **Risks:**  
  - MPU entries are hardcoded; incorrect ranges/attributes can cause subtle cache coherency or access faults.  
  - `platform_boot_complete()` ignores `boot_message` parameter.  
  - Failure path returns `-ENODEV` only for DMA init; other init assumptions rely on called subsystems handling their own errors robustly.
- **Study notes:** The metadata/windows definition and linker `.fw_metadata` section are tightly coupled; changes here must remain consistent with linker script and host parser expectations.

