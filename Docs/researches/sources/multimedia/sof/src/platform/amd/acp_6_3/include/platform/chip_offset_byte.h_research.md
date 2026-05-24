# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/chip_offset_byte.h

Source group: `group-025928-f704b648b67f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/chip_offset_byte.h`

- **Purpose:** Defines ACP 6.3 MMIO register offsets/base mappings for DMA, interrupt/misc, audio buffers, TDM/I2S/BT/HS blocks, WoV (PDM), P1 buffers, and CLK5/MP1 control registers.
- **Important symbols/configuration:** `PU_REGISTER_BASE`, `PU_SCRATCH_REG_BASE`, block-wise register constants like `ACP_DMA_*`, `ACP_DSP*_INTR_*`, `ACP_AUDIO_*`, `ACP_*TDM_*`, `ACP_WOV_*`, `ACP_P1_*`, `CLK5_*`.
- **Dependencies:** Pure macro header; consumed by low-level register access code (`io_reg_read/io_reg_write`) and typed register unions in `chip_registers.h`.
- **Integration role:** Hardware address contract for all ACP 6.3 platform code. Other files compose absolute addresses as `PU_REGISTER_BASE + <offset>`.
- **Risks:** Hard-coded addresses are SoC/stepping-sensitive; any mismatch breaks hardware control. Expression-style base definitions can obscure final values in reviews. Large surface area increases typo/duplication risk.
- **Study notes:** Cross-check each offset against the ACP 6.3 programming guide and validate one-to-one coverage against unions in `chip_registers.h` and call sites in platform drivers.

### `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/chip_registers.h`

- **Purpose:** Defines C unions/bitfields for ACP 6.3 register layouts to support readable read-modify-write operations.
- **Important symbols/configuration:**  
  `acp_dma_*`, `acp_dsp*_intr_*`, `acp_sw_intr_trig_t`, ring/fifo descriptors for I2S/BT/HS paths, TDM format/control unions, WoV PDM control unions, and extensive `clk5_*` PLL/DFS/FSM unions.
- **Dependencies:** Requires fixed-width integer types (`uint32_t`, `int32_t`) and pairs with numeric offsets from `chip_offset_byte.h`.
- **Integration role:** Type-safe-ish register field manipulation layer used by platform/runtime code (e.g., panic/IPC interrupt trigger path uses `acp_sw_intr_trig_t`).
- **Risks:** C bitfield layout is compiler/ABI dependent; portability assumptions are implicit. A few naming inconsistencies/typos (`...hight_t`, `...linkpositiontcntr...`, mixed naming styles) can cause maintenance bugs or lookup misses.
- **Study notes:** Verify bit positions against hardware spec, especially for clock/PLL control where sequencing is fragile; audit all union names against actual register users to catch dead/mismatched types.

### `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/fw_scratch_mem.h`

- **Purpose:** Defines shared scratch-memory ABI between firmware and host driver: mailboxes, flags, ATU PTE tables, DMA descriptors, stream metadata.
- **Important symbols/configuration:**  
  `MAX_NUM_DMA_DESC_DSCR` (64), `SCRATCH_REG_OFFSET`, `ACP_SRAM`; `acp_cfg_dma_descriptor_t`; main layout `acp_scratch_mem_config_t` with mailbox regions, host/dsp write flags, 8 PTE groups × 16 entries, DMA descriptor table, `phy_offset[8]`, `syst_buff_size[8]`.
- **Dependencies:** Uses mailbox size macros from `<sof/lib/mailbox.h>` and fixed-width integer types from upstream includes.
- **Integration role:** Central memory contract for IPC/data exchange; platform code maps this structure at scratch base + offset.
- **Risks:** ABI is tightly packed/aligned and must match host-side struct exactly; any field reorder/size change is breaking. `reserve[]` is open-ended and relies on external bounds discipline.
- **Study notes:** Confirm total struct footprint against available scratch SRAM and verify host driver defines identical packing/alignment and descriptor semantics (`trns_cnt`, `ioc`).

### `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/platform.h`

- **Purpose:** ACP 6.3 platform configuration header for SOF: interrupts, stream limits, trace behavior, and panic signaling path.
- **Important symbols/configuration:**  
  `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`, `HOST_PAGE_SIZE` (64 KiB), `PLATFORM_MAX_CHANNELS` (8), `PLATFORM_MAX_STREAMS` (5), DMA trace timing/sizing constants, `platform_panic(uint32_t p)`.
- **Dependencies:** Includes RTOS clock/interrupt, mailbox APIs, scratch/register headers; relies on low-level MMIO helpers (`io_reg_read/write`) and interrupt bit definitions.
- **Integration role:** Glue layer between generic SOF core and ACP 6.3 specifics; panic path writes status to scratch/mailbox then raises DSP→host software interrupt.
- **Risks:** Hidden include-order coupling for some macros/types; panic path correctness depends on scratch mapping and interrupt register semantics. Magic tuning constants (trace period/size) may become stale across workloads.
- **Study notes:** Trace end-to-end panic signaling (scratch write, mailbox write, SW interrupt) in host driver handling path; validate that IRQ level definitions align with routing control registers from `chip_registers.h`.

