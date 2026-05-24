# Research: sources/multimedia/sof/src/platform/mt8196/CMakeLists.txt

Source group: `group-026049-fb8b2d027f8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8196/CMakeLists.txt`
- **Purpose:** Registers MT8196 platform sources and include paths into the SOF build.
- **Important symbols/config:** `add_subdirectory(lib)`, `add_local_sources(sof platform.c afe-platform.c)`, and `target_include_directories(sof_options INTERFACE ...)` for `include/arch` and `include/platform`.
- **Dependencies:** Relies on SOF CMake helpers (`add_local_sources`) and preexisting `sof`/`sof_options` targets.
- **Integration role:** Build glue that ensures MT8196 platform code and headers are compiled and visible to dependent targets.
- **Risks:** Misconfigured include paths or missing `lib` subdir will fail build-time integration early.
- **Study notes:** Trace where `sof_options` is consumed to confirm these interface include dirs propagate as intended.

### `sources/multimedia/sof/src/platform/mt8196/afe-platform.c`
- **Purpose:** Declares MT8196 AFE platform data (memif register maps + sample-rate encoding) for the generic AFE driver layer.
- **Important symbols/config:**  
  - `memif_data[MT8196_MEMIF_NUM]` with per-MEMIF register offsets/bitfields (`DL1`, `DL_24CH`, `UL0/1/2`).  
  - `mt8196_afe_rates[]` mapping PCM rates to hardware FS register values.  
  - `mt8196_afe_fs_timing()` and `mt8196_afe_fs()` callbacks.  
  - Exported `mtk_afe_platform` with base address, memif counts, DAI count, and fs callbacks.
- **Dependencies:** `afe-drv` interfaces plus MT8196 register/constant headers (`mt8196-afe-reg.h`, `mt8196-afe-common.h`).
- **Integration role:** Provides SoC-specific tables/callbacks consumed by common MediaTek AFE code to program DMA/memif and rate fields.
- **Risks:**  
  - `mt8196_afe_fs_timing()` returns `-EINVAL` via `unsigned int` (wraparound risk if caller does not validate).  
  - Multiple fields use `-1` sentinel registers/shifts; callers must correctly skip unsupported capabilities.  
  - `mt8196_afe_fs()` ignores `aud_blk`, so per-block FS quirks are currently unsupported.
- **Study notes:** Compare with other MTK SoC `afe-platform.c` implementations to validate sentinel handling and rate coverage behavior.

### `sources/multimedia/sof/src/platform/mt8196/mt8196.x.in`
- **Purpose:** Preprocessed Xtensa linker script defining MT8196 firmware memory layout, program headers, sections, heaps, stack, and metadata placement.
- **Important symbols/config:**  
  - `IMAGE_LOC` switches between `sof_sram` and `sof_dram` via `CONFIG_MEDIATEK_DRAM_IMAGE`.  
  - `MEMORY` regions for vectors, SRAM/DRAM, heaps, stack, UUID/log/manifest note segments.  
  - `PHDRS` mapping text/data/heaps/metadata into PT_LOAD/PT_NOTE segments.  
  - `ENTRY(_ResetVector)`, cache attribute symbols, and section placements for `.fw_ready`, `.fw_metadata`, `.ResetVector.text`, runtime heaps, and debug info.
- **Dependencies:** Preprocessor macros from `sof/lib/memory.h` and `xtensa/config/core-isa.h`; toolchain expects Xtensa section naming conventions.
- **Integration role:** Contracts binary layout with boot/runtime code (vector handlers, mailbox metadata, heap allocators, stack, ext manifest consumers).
- **Risks:**  
  - No explicit overlap/assert checks in script; bad macro values can silently create invalid layouts.  
  - Alignment-sensitive sections (`_EXT_MAN_ALIGN_`, heap alignments, vector boundaries) can break boot if changed inconsistently.  
  - `IMAGE_LOC` choice impacts runtime placement/performance and must match MPU/cache policy.
- **Study notes:** Validate produced map file for region bounds and confirm `.fw_ready`/`.fw_metadata` offsets match host loader expectations.

### `sources/multimedia/sof/src/platform/mt8196/platform.c`
- **Purpose:** Implements MT8196 platform boot metadata, MPU init table, and early runtime initialization sequence.
- **Important symbols/config:**  
  - `ready` (`.fw_ready`) publishes FW-ready IPC/version info.  
  - `xsram_window` (`.fw_metadata`) defines 6 mailbox windows (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`).  
  - `timer_shared` sets OSTIMER IRQ binding.  
  - `__xt_mpu_init_table` and `__xt_mpu_init_table_size` define MPU regions/cacheability.
- **Dependencies:** IPC, scheduler, timer/clock/interrupt, DMA/DAI, mailbox, tracing, manifest/ABI headers; Xtensa HAL for MPU and wait-for-interrupt.
- **Integration role:** Main platform bring-up path: interrupt/clock setup, scheduler domains, DMA + DMA-domain scheduler, IPC init, DAI init, and host-ready signaling.
- **Risks:**  
  - Hardcoded MPU regions are core/memory-map specific; mismatch can cause faults or cache-coherency issues.  
  - `platform_init()` has limited unwind on partial failures (early-boot acceptable but complicates fault recovery).  
  - `platform_context_save()` is a stub, so suspend/resume state handling is effectively unimplemented here.  
  - `platform_dma_domain` uses one DMA array entry (`[0], 1`), assuming topology constraints.
- **Study notes:** Cross-check mailbox offsets/sizes against memory definitions and verify scheduler domain clocks match timer/DMA clock assumptions.

