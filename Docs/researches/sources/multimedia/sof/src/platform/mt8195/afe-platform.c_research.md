# Research: sources/multimedia/sof/src/platform/mt8195/afe-platform.c

Source group: `group-026042-498ff400c48d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8195/CMakeLists.txt`

- **Purpose**: Wires the MT8195 platform into the SOF build by pulling in platform library code and registering core platform source files.
- **Important symbols/config**:
  - `add_subdirectory(lib)` includes platform-specific helper/driver code.
  - `add_local_sources(sof platform.c afe-platform.c)` adds MT8195 platform init and AFE mapping into target `sof`.
  - `target_include_directories(sof_options INTERFACE .../include/platform)` exports MT8195 platform headers to consumers.
- **Dependencies**: CMake functions/macros from the SOF build system (`add_local_sources`, `sof_options` target).
- **Integration role**: Entry point for MT8195 platform compilation; if this file is wrong, platform code may compile but not link into firmware.
- **Risks**: Implicit dependency on `lib/` and include path layout; renaming/moving files without updating this file breaks platform integration.
- **Study notes**: Good first file to trace platform composition; follow into `lib/` and the included headers for memory map/register definitions.

---

## `sources/multimedia/sof/src/platform/mt8195/afe-platform.c`

- **Purpose**: Defines MT8195 AFE (Audio Front-End) hardware description used by generic MediaTek AFE driver logic.
- **Important symbols/config**:
  - `memif_data[]`: per-MEMIF register map/bitfields (DL2, DL3, UL4, UL5), including base/current/end pointers, FS fields, enable bits, channel config, MSB address fields.
  - `mt8195_afe_rates[]`: sample-rate to register-value encoding (8k..384k and 7.35k..352.8k families).
  - `mt8195_afe_fs_timing()` / `mt8195_afe_fs()`: converts rate to HW FS code.
  - `mt8195_afe2adsp_addr()` / `mt8195_adsp2afe_addr()`: address conversion stubs (currently identity).
  - Global `mtk_afe_platform`: main platform descriptor consumed by AFE core.
- **Dependencies**:
  - SOF/common utilities (`ARRAY_SIZE`, `EINVAL`), MediaTek AFE abstractions (`afe-drv.h`, `mtk_base_*` structs), MT8195 register/enum headers.
- **Integration role**: Provides the SoC-specific data plane that lets shared AFE code program MT8195 registers correctly.
- **Risks**:
  - `mt8195_afe_fs_timing()` returns `unsigned int` but uses `return -EINVAL;`; failure becomes wrapped large unsigned value unless caller explicitly guards it.
  - Address remap TODOs are unresolved; any non-identity bus mapping would break DMA/address programming.
  - `memif_32bit_supported = 0` may constrain format support if higher layers assume wider samples.
- **Study notes**: Cross-check each `*_shift`/`*_maskbit` with MT8195 register docs; verify error-path handling for unsupported sample rates.

---

## `sources/multimedia/sof/src/platform/mt8195/mt8195.x.in`

- **Purpose**: GNU ld linker script template (preprocessed with CPP) defining MT8195 Xtensa memory layout, loadable segments, section placement, heaps, stack, and firmware metadata notes.
- **Important symbols/config**:
  - Includes `sof/lib/memory.h` and `xtensa/config/core-isa.h` for address/size constants.
  - `MEMORY` blocks define vectors, SRAM regions, dedicated heaps (`system`, `runtime`, `buffer`), stack, UUID/log/metadata note segments.
  - `PHDRS` maps sections to PT_LOAD/PT_NOTE program headers.
  - `ENTRY(_ResetVector)`, cache attribute constants, `_memmap_*` symbols.
  - `SECTIONS` places reset/interrupt vectors, `.text/.rodata/.data/.bss`, NOLOAD heaps/stacks, FW-ready and metadata sections.
- **Dependencies**:
  - Xtensa toolchain/linker behavior, SOF memory macro definitions, external manifest metadata structures expecting `.fw_metadata` and related note sections.
- **Integration role**: Controls final firmware binary memory organization; directly affects boot, interrupt vectors, heap boundaries, IPC metadata visibility, and runtime stability.
- **Risks**:
  - Any mismatch between macro-defined region sizes and actual section growth can cause overlap or link/runtime failure.
  - Alignment-sensitive regions (`EXT_MAN_ALIGN`, heap alignments, vector placements) are easy to break with seemingly small changes.
  - NOLOAD/COPY semantics must match bootloader/runtime expectations.
- **Study notes**: Validate produced map file after changes; especially watch `_bss`, heap starts/ends, and metadata note sections consumed by host tooling.

---

## `sources/multimedia/sof/src/platform/mt8195/platform.c`

- **Purpose**: MT8195 platform runtime bootstrap: FW-ready metadata export, MPU setup, timer/clock/scheduler bring-up, DMA/DAI/IPC init, and idle wait hook.
- **Important symbols/config**:
  - `ready` (`.fw_ready`): IPC firmware-ready payload with version/build identifiers.
  - `xsram_window` (`.fw_metadata`): extended manifest window layout (UPBOX, DOWNBOX, DEBUG, TRACE, STREAM, EXCEPTION).
  - `timer_shared`: platform timer descriptor (`OSTIMER0`, IRQ macro).
  - `__xt_mpu_init_table[]`: explicit Xtensa MPU regions and permissions/cache policy.
  - `platform_boot_complete()`: writes FW-ready to mailbox, notifies host IRQ, sets CPU to default frequency.
  - `platform_init()`: interrupt/clock/scheduler setup, timer domains, system agent init, max CPU freq, DMA domain, IPC, DAI, optional DMA trace.
- **Dependencies**:
  - SOF core subsystems: mailbox, clocks, IPC, schedulers, DMA/DAI, trace, heap diagnostics, Xtensa HAL/MPU.
- **Integration role**: Main MT8195 platform glue from early boot to operational scheduling and host communication.
- **Risks**:
  - Initialization ordering is critical (timer domains/schedulers/IPC/DMA); regressions here can deadlock boot.
  - Frequency policy toggles max/default CPU Hz during boot completion; performance/power behavior depends on these transitions.
  - `platform_context_save()` is a stub (`return 0`), so low-power/context-resume paths may be incomplete.
  - IRQ identifier macro spelling (`LX_ADSP_TIMTER_IRQ0_B`) should be confirmed against platform headers.
- **Study notes**: Trace call graph from firmware entry to `platform_init()` and `platform_boot_complete()`; verify mailbox offsets/sizes align with linker metadata and host IPC expectations.

