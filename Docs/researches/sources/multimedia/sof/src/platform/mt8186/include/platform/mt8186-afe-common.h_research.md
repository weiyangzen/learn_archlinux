# Research: sources/multimedia/sof/src/platform/mt8186/include/platform/mt8186-afe-common.h

Source group: `group-026030-722ad76ae78a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8186/include/platform/mt8186-afe-common.h`

- **Purpose**: Defines compact platform IDs/counts for MT8186 AFE objects used as indices in driver tables: MEMIFs (DL/UL), IRQ lines, and AFE I/O/DAI endpoints.
- **Important symbols/config**
  - `MT8186_MEMIF_*`: index ranges for downlink/uplink MEMIFs and derived counts (`*_NUM`).
  - `MT8186_IRQ_0 ... MT8186_IRQ_26`, `MT8186_IRQ_NUM`: logical IRQ identifiers for MT8186 audio IRQ handling.
  - `MT8186_AFE_IO_*`, `MT8186_DAI_NUM`: small set of DAI/I/O endpoint IDs (`I2S1`, `I2S3`, `UL_SRC1`, `I2S0`).
- **Dependencies**: Pure enum header; no includes. Downstream code depends on enum ordering and contiguous range arithmetic.
- **Integration role**: Acts as the canonical index contract between platform AFE implementation and any arrays/switches for MEMIF/IRQ/DAI configuration.
- **Risks**
  - Off-by-one/range bugs if enum order is edited.
  - Header exposes only a small MEMIF subset (`DL1/2`, `UL1/2`) while register header defines many more channels; potential feature mismatch if code assumes broader MEMIF coverage.
- **Study notes**: Treat enum values as ABI-like internal contracts; verify all table sizes use `*_NUM` macros rather than hardcoded counts.

## `sources/multimedia/sof/src/platform/mt8186/include/platform/mt8186-afe-regs.h`

- **Purpose**: Full MT8186 AFE MMIO register map plus bitfield definitions for key control/status registers.
- **Important symbols/config**
  - Address constants: `AFE_BASE_ADDR`, `AFE_SRAM_BASE`, `AFE_SRAM_SIZE`.
  - Large register offset catalog (`AFE_*`, `ETDM_*`, `FPGA_CFG*`, `AUDIO_TOP_*`) covering memif buffers, interconnect matrix, ADC/DAC/ASRC, IRQ, monitors.
  - Bitfield macros follow `*_SFT`, `*_MASK`, `*_MASK_SFT` pattern for safe read-modify-write.
  - IRQ-wide helpers: `AFE_IRQ_STATUS_BITS`, `AFE_IRQ_CNT_MASK`.
- **Dependencies**: Consumed by low-level platform code performing MMIO accesses; requires shared bit-manipulation conventions in the AFE driver.
- **Integration role**: Hardware contract layer for all MT8186 audio datapath setup: enabling AFE/memifs, formatting channels/HD mode, routing through `AFE_CONN*`, and scheduling via IRQ counters/modes.
- **Risks**
  - Copy/paste drift in repetitive macros (wrong shift/mask pair can silently misprogram hardware).
  - Name/value mismatch risk where SoC revisions differ.
  - Very broad surface area; unused or partially supported registers may create false confidence during bring-up.
- **Study notes**
  - Read in clusters: (1) base map, (2) per-memif `CON0/BASE/CUR/END`, (3) IRQ `CONx/CLR/EN/CNT`, (4) routing `CONN*`, (5) digital blocks (ASRC/ADDA/ETDM).
  - Validate any new usage against SoC TRM and existing mt8186 driver call-sites before changing macros.

## `sources/multimedia/sof/src/platform/mt8186/include/platform/platform.h`

- **Purpose**: MT8186 platform-level SOF constants and panic/interrupt interface glue under `__SOF_PLATFORM_H__`.
- **Important symbols/config**
  - System sizing/limits: `HOST_PAGE_SIZE=4096`, `PLATFORM_PAGE_TABLE_SIZE=256`, `LPSRAM_SIZE=16384`, `PLATFORM_MAX_CHANNELS=4`, `PLATFORM_MAX_STREAMS=5`.
  - IRQ bindings: `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`.
  - Trace behavior: `DMA_TRACE_LOCAL_SIZE`, `DMA_FLUSH_TRACE_SIZE`, `DMA_TRACE_PERIOD`, `DMA_TRACE_RESCHEDULE_TIME`.
  - `platform_panic(uint32_t)`: writes panic code to mailbox SRAM (`SRAM_REG_FW_STATUS`) then signals host IRQ.
- **Dependencies**
  - Includes `sof/lib/mailbox.h`, stdint/stddef.
  - Relies on platform IRQ symbols (`MTK_DSP_IRQ_*`) and `trigger_irq_to_host_req()` defined elsewhere.
  - Extern linker symbols `_module_init_start/_end`.
- **Integration role**: Central platform policy header used by common SOF subsystems (scheduler, IPC, tracing, panic path) to adapt generic code to MT8186.
- **Risks**
  - Constants are cross-cutting; incorrect values impact memory layout, IPC responsiveness, or trace reliability.
  - `platform_panic()` assumes mailbox region/host IRQ path is alive; if not, crash diagnostics can be lost.
- **Study notes**: When auditing runtime behavior, start from this file’s limits/IRQ selections, then trace into mt8186 interrupt controller and mailbox implementation to confirm end-to-end consistency.

