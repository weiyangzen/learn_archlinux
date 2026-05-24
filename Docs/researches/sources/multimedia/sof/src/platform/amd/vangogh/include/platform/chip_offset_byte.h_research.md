# Research: sources/multimedia/sof/src/platform/amd/vangogh/include/platform/chip_offset_byte.h

Source group: `group-025961-d173128f619a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/chip_offset_byte.h`

- Purpose: Defines Vangogh ACP register offsets and base-address helpers for MMIO access.
- Important symbols/configuration:
  - `PU_REGISTER_BASE`, `PU_SCRATCH_REG_BASE`: platform base calculations used before adding per-register offsets.
  - Large register map grouped by hardware blocks: `ACP_DMA_*`, `ACP_MISC`/interrupt routing, `ACP_AUDIO_BUFFERS` (I2S/BT/HS ring/fifo/position), `ACP_*TDM`, `ACP_WOV_*`, and a few `MP1_SMN_C2PMSG_*` mailbox-like offsets.
- Dependencies:
  - Consumed by low-level IO code (`io_reg_read/io_reg_write`) and bitfield unions in `chip_registers.h`.
  - Coupled to scratch-memory layout via `SCRATCH_REG_OFFSET` in `fw_scratch_mem.h`.
- Integration role: Single source of truth for register addresses across ACP DMA, audio paths, interrupts, and WOV on this SoC.
- Risks:
  - Hardcoded numeric constants; any silicon/stepping mismatch causes silent misprogramming.
  - No compile-time validation against register spec versions.
  - Mixed naming/alignment style can hide copy/paste mistakes.
- Study notes:
  - Verify base+offset arithmetic against SoC memory map docs.
  - Cross-check that each offset has a matching typed union in `chip_registers.h` where bit access is needed.

## FILE: `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/chip_registers.h`

- Purpose: Provides typed 32-bit union/bitfield views for many ACP registers to avoid manual bitmasking.
- Important symbols/configuration:
  - Control/status unions for DMA and interrupts (`acp_dma_cntl_0_t`, `acp_dsp0_intr_*`, `acp_sw_intr_trig_t`, routing control).
  - Per-stream register views for I2S/BT/HS RX/TX ring/fifo/size/position/watermark.
  - TDM interfaces (`acp_i2stdm_*`, `acp_bttdm_*`, `acp_hstdm_*`) and WOV/PDM control unions.
- Dependencies:
  - Requires register offsets from `chip_offset_byte.h` for actual MMIO address selection.
  - Used by platform/driver code that reads/writes MMIO and then manipulates `.bits`.
- Integration role: Encodes hardware field semantics in C types; central for readable register programming.
- Risks:
  - C bitfield layout is implementation-defined; portability depends on compiler/ABI assumptions.
  - `unsigned int` assumed 32-bit.
  - Naming typos can propagate API confusion (for example `...hight_t`, `...linkpositiontcntr...`).
  - No explicit `volatile` in types; correctness depends on MMIO accessor functions.
- Study notes:
  - Confirm toolchain guarantees for bitfield ordering on target.
  - Prefer validating generated register values against masks in hardware docs during bring-up.

## FILE: `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/fw_scratch_mem.h`

- Purpose: Defines ACP firmware-host shared scratch-memory layout, DMA descriptor formats, and related constants.
- Important symbols/configuration:
  - `MAX_NUM_DMA_DESC_DSCR` (64), `SCRATCH_REG_OFFSET` (`0x1250000`).
  - Core shared struct `acp_scratch_mem_config_t` includes mailbox buffers, host/dsp message flags, 8 ATU PTE groups, DMA descriptor pool, per-stream physical offsets/sizes, and aligned FIFO compatibility buffers.
  - Descriptor types: `acp_cfg_dma_descriptor_t` with transfer count/IOC in `acp_cfg_dma_trns_cnt_t`.
- Dependencies:
  - Mailbox sizing macros from `<sof/lib/mailbox.h>`.
  - Register side uses scratch base definitions in platform register headers.
  - Strong binary coupling to host driver struct expectations.
- Integration role: ABI contract for DSP↔host control/data metadata exchange and DMA setup bookkeeping.
- Risks:
  - Packed/aligned shared struct is layout-critical; any field/order/size drift breaks host interoperability.
  - Flexible tail `reserve[]` requires careful allocator/size handling.
  - Comments indicate FIFO buffers are compatibility placeholders, which can mislead memory accounting.
- Study notes:
  - Compute and document offsets of key members for regression checks.
  - Keep host and firmware definitions synchronized via shared header/versioning strategy.

## FILE: `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/platform.h`

- Purpose: Vangogh platform configuration header for SOF runtime constants and platform panic signaling.
- Important symbols/configuration:
  - IRQ and scheduling constants (`PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`).
  - Resource/config constants (`HOST_PAGE_SIZE` = 65536, `PLATFORM_MAX_CHANNELS` = 4, `PLATFORM_MAX_STREAMS` = 5).
  - DMA trace behavior (`DMA_TRACE_LOCAL_SIZE`, flush/period/reschedule values, channel id).
  - `platform_panic(uint32_t p)`: writes status mailbox and triggers DSP→host software interrupt.
- Dependencies:
  - Includes RTOS headers, mailbox API, scratch-memory and register-union headers.
  - Guarded by `__SOF_PLATFORM_H__`, so intended inclusion path is via top-level SOF platform header.
- Integration role: Entry-point platform contract used broadly by firmware core for interrupts, tracing, panic path, and platform-specific hooks.
- Risks:
  - Panic path does MMIO read-modify-write on `ACP_SW_INTR_TRIG`; correctness depends on register semantics and potential concurrent writers.
  - Fixed page size/stream limits may become stale if platform capabilities change.
  - Strict include-guard policy can cause integration friction if included directly.
- Study notes:
  - Audit all call sites of `platform_panic` and interrupt setup to ensure host expectations match triggered bits.
  - Validate trace timing constants against real-time load and mailbox throughput.

