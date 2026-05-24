# Research: sources/multimedia/sof/src/platform/mt8365/include/platform/mt8365-afe-common.h

Source group: `group-026058-57af9f653e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8365/include/platform/mt8365-afe-common.h`

- **Purpose**
  - Defines core MT8365 Audio Front End (AFE) logical IDs: memory interfaces (MEMIF), AFE IRQ lines, and DAI I/O endpoints.

- **Important symbols / configuration**
  - `MT8365_MEMIF_*`: Ordered DL/UL MEMIF IDs (`DL1`, `DL2`, `TDM_OUT`, `AWB`, `VUL`, `VUL2`, `VUL3`, `TDM_IN`).
  - Derived counts: `MT8365_MEMIF_DL_NUM`, `MT8365_MEMIF_UL_NUM`, `MT8365_MEMIF_NUM`.
  - `MT8365_AFE_IRQ_1..10`, `MT8365_AFE_IRQ_NUM`.
  - `MT8365_AFE_IO_*` and `MT8365_DAI_NUM`.

- **Dependencies**
  - No direct includes; pure enum definitions.
  - Implicitly depended on by platform driver tables/arrays that index by these enum values.

- **Integration role**
  - Serves as shared index contract between AFE components (MEMIF, IRQ handling, DAI routing).

- **Risks**
  - Enum order is ABI-like for internal indexing; reordering/inserting breaks table alignment.
  - Count macros rely on contiguous ranges and exact start/end markers.

- **Study notes**
  - Treat this as the “index namespace” file; cross-check every array sized by `*_NUM` against these enums.


## `sources/multimedia/sof/src/platform/mt8365/include/platform/mt8365-afe-regs.h`

- **Purpose**
  - Central register map and bitfield definitions for MT8365 AFE MMIO programming.

- **Important symbols / configuration**
  - Address map roots: `AFE_REG_BASE`, `AFE_REG_SIZE`, `AFE_SRAM_BASE`, `AFE_SRAM_SIZE`.
  - Large offset catalog for:
    - MEMIF buffers (`*_BASE/*_CUR/*_END`, including `*_MSB` high-address regs),
    - IRQ control/counters (`AFE_IRQ_MCU_*`, `AFE_IRQ_STATUS_BITS`),
    - routing matrix (`AFE_CONN*`, `AFE_CONN*_1`, `AFE_CONN_24BIT`),
    - digital interfaces (`AFE_I2S_CON*`, `AFE_TDM_*`, `PCM_INTF_CON*`),
    - converters/process blocks (ADDA, DMIC, ASRC/GASRC, gain, CM blocks),
    - HDMI/SPDIF in/out,
    - secure routing masks (`AFE_SECURE_MASK_*`).
  - Range sentinel: `MAX_REGISTER`.

- **Dependencies**
  - Requires `BIT()` / `GENMASK()` macro providers from common platform headers.
  - Consumed by register read/write helpers and AFE driver logic.

- **Integration role**
  - Hardware contract layer between MT8365 SOF code and silicon registers; all low-level AFE bring-up, clocking, routing, and stream control depend on this map.

- **Risks**
  - Any wrong offset/bit mask causes silent misrouting, bad clocks, or no audio.
  - Heavy macro surface increases copy/paste drift risk; comments already show duplicated label text in DMIC block notes.
  - No type safety: arbitrary OR-ing of incompatible fields is easy.
  - Security-sensitive paths (`AFE_SECURE_MASK_*`) are easy to misconfigure.

- **Study notes**
  - Learn by subsystem prefix (`AUDIO_TOP_*`, `AFE_I2S_*`, `AFE_TDM_*`, `AFE_DMIC*`, `AFE_GENERAL*ASRC*`, `AFE_CONN*`, `AFE_IRQ*`).
  - Track register families with repeated `CON0..CON13` patterns; they indicate replicated ASRC/GASRC engines.


## `sources/multimedia/sof/src/platform/mt8365/include/platform/platform.h`

- **Purpose**
  - MT8365 platform configuration constants and platform-specific hooks used through SOF core.

- **Important symbols / configuration**
  - Runtime/platform constants:
    - `PLATFORM_DEFAULT_CLOCK`, `LPSRAM_SIZE`,
    - `HOST_PAGE_SIZE`, `PLATFORM_PAGE_TABLE_SIZE`,
    - `PLATFORM_SCHEDULE_IRQ`, stream limits (`PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`),
    - DMA trace behavior (`DMA_TRACE_LOCAL_SIZE`, `DMA_FLUSH_TRACE_SIZE`, `DMA_TRACE_PERIOD`, `DMA_TRACE_RESCHEDULE_TIME`),
    - `PLATFORM_DEFAULT_DELAY`.
  - Shared SRAM debug/IPC regs: `SRAM_REG_FW_STATUS`, `SRAM_REG_OP_CPU2DSP`, `SRAM_REG_OP_DSP2CPU`.
  - `platform_panic(uint32_t p)`: writes panic code to mailbox SRAM and triggers host IRQ.
  - Declarations: `platform_wait_for_interrupt(int level)`, `_module_init_start/_module_init_end`.

- **Dependencies**
  - Includes `sof/lib/mailbox.h`, `stddef.h`, `stdint.h`.
  - Intended only via `sof/platform.h` (guarded by `__SOF_PLATFORM_H__`).

- **Integration role**
  - Defines platform-wide policy knobs and panic signaling behavior used by scheduler, tracing, memory, and error handling paths.

- **Risks**
  - Panic path depends on mailbox + host IRQ working; failures can hide crash reason.
  - Hardcoded limits (`MAX_CHANNELS`, `MAX_STREAMS`, page sizes) must match actual pipeline/resource assumptions.
  - Include guard enforcement means direct include misuse hard-fails builds.

- **Study notes**
  - This file is the platform “policy/config” layer, not register-level control.
  - Start debugging platform crashes by checking `platform_panic()` path and `SRAM_REG_FW_STATUS` usage.

