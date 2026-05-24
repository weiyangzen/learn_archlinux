# Research: sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/chip_offset_byte.h

Source group: `group-025948-cef12d04cd46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/chip_offset_byte.h`

- **Purpose**: Defines Rembrandt ACP register offsets/constants used for MMIO access across DMA, interrupt, TDM/I2S/BT/HS, WOV/PDM, audio buffer, and MP message registers.
- **Important symbols/config**
  - Base-address macros: `PU_REGISTER_BASE`, `PU_SCRATCH_REG_BASE`.
  - Blocked register maps by functional domain:
    - DMA: `ACP_DMA_*`
    - Misc/interrupt: `ACP_DSP0_INTR_*`, `ACP_DSP_SW_INTR_*`, `ACP_SW_INTR_TRIG`, `DSP_INTERRUPT_ROUTING_CTRL_*`
    - External interrupt: `ACP_EXTERNAL_INTR_*`
    - Serial audio: `ACP_I2STDM_*`, `ACP_BTTDM_*`, `ACP_HSTDM_*`
    - Wake-on-voice/PDM: `ACP_WOV_*`, `ACP_PDM_*`
    - P1 audio ring/FIFO/DMA registers for I2S/BT/HS: `ACP_P1_*`
  - MP mailbox-like message registers: `MP1_SMN_C2PMSG_*`, `MP0_C2PMSG_*`.
- **Dependencies**: Pure macro header; consumed by low-level register read/write code and bitfield overlay types (`chip_registers.h`).
- **Integration role**: Address source-of-truth for MMIO offsets; higher-level platform code computes absolute address as `PU_*_BASE + offset`.
- **Risks**
  - Raw literals with no compile-time range checks; wrong offset silently targets wrong hardware register.
  - SoC-specific mapping; accidental reuse on non-Rembrandt targets is hazardous.
- **Study notes**
  - Treat this as the address layer, while `chip_registers.h` is the bit layout layer.
  - Grouping comments effectively encode hardware IP block boundaries.

---

### FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/chip_registers.h`

- **Purpose**: Declares C unions/bitfields for Rembrandt ACP register layout, enabling symbolic access to register bits instead of manual masks/shifts.
- **Important symbols/config**
  - Control/status unions for DMA and interrupt fabric: `acp_dma_cntl_0_t`, `acp_dma_ch_sts_t`, `acp_dsp0_intr_cntl_t`, `acp_dsp0_intr_stat_t`, `acp_dsp_sw_intr_*`, routing controls.
  - Ring/FIFO/DMA position/size unions for I2S/BT/HS paths (`acp_i2s_*`, `acp_bt_*`, `acp_hs_*`).
  - Serial TDM interface control/format unions (`acp_i2stdm_*`, `acp_bttdm_*`, `acp_hstdm_*`).
  - WOV/PDM configuration unions (`acp_wov_*`), plus clock mux/generator (`acp_clkmux_sel_t`, `acp_i2stdm_mstrclkgen_t`).
- **Dependencies**: Standard integer types expected from including translation units; paired with offsets in `chip_offset_byte.h`.
- **Integration role**: Used in platform drivers/ISRs to decode status bits and compose register writes in typed form.
- **Risks**
  - C bitfield layout is compiler/ABI sensitive; code assumes expected 32-bit ordering/packing.
  - Naming inconsistencies/typos can cause integration mistakes (e.g. `...hight_t`, `linkpositiontcntr`, `dmasize` variants).
  - No explicit endianness guards in this header.
- **Study notes**
  - Many fields are repeated patterns across I2S/BT/HS; useful for abstraction opportunities.
  - Compare each union’s width assumptions against hardware spec before refactors.

---

### FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/fw_scratch_mem.h`

- **Purpose**: Defines Rembrandt firmware scratch-memory layout shared with host/driver, including mailbox regions, ATU PTE tables, DMA descriptors, and stream metadata.
- **Important symbols/config**
  - Global constants: `MAX_NUM_DMA_DESC_DSCR` (64), `SCRATCH_REG_OFFSET`, `ACP_SRAM`.
  - Descriptor/PTE structures:
    - `acp_atu_grp_pte_t`
    - `acp_cfg_dma_trns_cnt_t` (19-bit transfer count + IOC bit)
    - `acp_cfg_dma_descriptor_t`
    - `acp_cfg_dma_misc_t`
  - Master layout struct: `acp_scratch_mem_config_t` with mailbox buffers, host/dsp flags, 8 ATU groups × 16 PTEs, DMA descriptor array, per-stream `phy_offset`/`syst_buff_size`, aligned FIFO buffers, flexible `reserve[]`.
- **Dependencies**: Includes `<sof/lib/mailbox.h>` for mailbox size macros; requires fixed struct ABI compatibility with peer components.
- **Integration role**: Cross-boundary contract for firmware-host communication and DMA setup state.
- **Risks**
  - `packed` + bitfields + shared-memory ABI means any layout change can break host-driver interoperability.
  - Flexible tail `reserve[]` requires careful allocation/sizing by users.
  - Comments indicate FIFO buffers are compatibility padding on Rembrandt, implying legacy constraints.
- **Study notes**
  - This file is effectively an ABI definition; treat as versioned interface.
  - Verify mailbox size macro changes against total scratch footprint and offsets.

---

### FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/platform.h`

- **Purpose**: Platform-level Rembrandt configuration header for SOF, exposing constants, includes, and panic signaling behavior.
- **Important symbols/config**
  - Include contract guarded by `__SOF_PLATFORM_H__` (must be included through `sof/platform.h`).
  - Core constants: `PLATFORM_DEFAULT_CLOCK`, IRQ bindings (`PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`), `HOST_PAGE_SIZE`, stream/channel limits, DMA trace tunables.
  - Panic path: `platform_panic(uint32_t p)` writes panic code to scratch/mailbox then triggers host interrupt via `ACP_SW_INTR_TRIG`.
- **Dependencies**
  - Includes RTOS/SOF headers (`interrupt.h`, `clk.h`, `mailbox.h`) and platform-specific `fw_scratch_mem.h`, `chip_registers.h`.
  - `platform_panic` relies on MMIO helpers (`io_reg_read/io_reg_write`) and constants from register-offset headers.
- **Integration role**: Bridges generic SOF core to Rembrandt platform specifics; panic routine is key firmware-to-host fault notification path.
- **Risks**
  - `platform_panic` assumes scratch and register base mappings are valid at fault time.
  - Header uses constants (`PU_SCRATCH_REG_BASE`, `PU_REGISTER_BASE`, `SCRATCH_REG_OFFSET`, `ACP_SW_INTR_TRIG`) from other platform headers; include-order/config issues can break builds.
  - Writes from panic context may race with other mailbox/scratch users.
- **Study notes**
  - Panic flow is: store code in shared scratch + mailbox mirror + assert software interrupt bit.
  - Good candidate for end-to-end tracing with host-side interrupt/status handling code.

