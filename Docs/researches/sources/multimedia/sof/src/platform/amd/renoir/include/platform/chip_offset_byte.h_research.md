# Research: sources/multimedia/sof/src/platform/amd/renoir/include/platform/chip_offset_byte.h

Source group: `group-025954-053a5b9dae01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/renoir/include/platform/chip_offset_byte.h`

- **Purpose**
  - Central register offset map for AMD Renoir ACP/Audio blocks, used to compute MMIO addresses as `PU_REGISTER_BASE + <offset>`.
- **Important symbols / configuration**
  - `PU_REGISTER_BASE` defines base translation (`0x22040000 - 0x01240000`).
  - Offsets grouped by hardware block: `ACP_DMA_*`, `ACP_MISC` (`ACP_DSP0_INTR_*`, `ACP_SW_INTR_TRIG`), audio buffers (`ACP_I2S_*`, `ACP_BT_*`), TDM (`ACP_I2STDM_*`, `ACP_BTTDM_*`), WOV/PDM (`ACP_WOV_*`), and SMN mailbox-like constants (`MP1_SMN_C2PMSG_*`).
- **Dependencies**
  - Pure macro header; no includes. Consumed by low-level IO/register code and platform panic/IPC paths.
- **Integration role**
  - Defines the canonical hardware-address contract used by platform runtime, DMA setup, interrupt handling, and audio stream ring/FIFO programming.
- **Risks**
  - Any offset error causes silent MMIO misprogramming.
  - Naming consistency is critical; similar names across I2S/BT/WOV can cause copy/paste misuse.
  - `PU_REGISTER_BASE` arithmetic assumes fixed SoC mapping for this platform generation.
- **Study notes**
  - Read alongside `chip_registers.h` (bitfields) to map register address + field semantics.
  - Verify callsites always add `PU_REGISTER_BASE` exactly once (double-base bugs are common in such layouts).

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/platform/chip_registers.h`

- **Purpose**
  - Bitfield unions (`typedef union ...`) describing ACP register layouts for Renoir, enabling field-level read/modify/write operations.
- **Important symbols / configuration**
  - DMA control/status: `acp_dma_cntl_0_t`, `acp_dma_ch_sts_t`.
  - Interrupt control/status: `acp_dsp0_intr_cntl_t`, `acp_dsp0_intr_stat_t`, `acp_dsp_sw_intr_*`, `dsp_interrupt_routing_ctrl_t`.
  - Ring/FIFO/DMA size/address types for I2S and BT RX/TX paths.
  - TDM controls: `acp_i2stdm_*`, `acp_bttdm_*`, frame format structs (`*_rxfrmt_t`, `*_txfrmt_t`).
  - WOV/PDM controls: `acp_wov_*` types.
- **Dependencies**
  - No direct includes; expects fixed-width 32-bit assumptions and compiler-compatible bitfield packing behavior.
- **Integration role**
  - Typed overlay for values read from/written to offsets in `chip_offset_byte.h`; used in drivers/platform code to avoid manual bit masks.
- **Risks**
  - C bitfield layout can be compiler/ABI sensitive; portability depends on toolchain assumptions.
  - Several naming typos/inconsistencies exist (e.g., `..._hight_t`, `...linkpositiontcntr`, `acp_bt_tx_dmasize_t`) which can confuse usage and searchability.
  - Reserved bits are present; incorrect writes may disturb undocumented hardware behavior.
- **Study notes**
  - Cross-check each union against hardware spec and offset macro pairings.
  - Prefer `u32all` writeback patterns that preserve reserved bits when required by spec.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/platform/fw_scratch_mem.h`

- **Purpose**
  - Defines shared ACP scratch-memory layout used for host-DSP mailbox buffers, ATU page tables, DMA descriptors, and stream metadata.
- **Important symbols / configuration**
  - `MAX_NUM_DMA_DESC_DSCR` = 64 descriptors.
  - `SCRATCH_REG_OFFSET` = `0x1250000`.
  - Core structs:
    - `acp_atu_grp_pte_t` (ATU PTE low/high parts).
    - `acp_cfg_dma_trns_cnt_t` (`trns_cnt` + IOC bit).
    - `acp_cfg_dma_descriptor_t` (src/dst/count).
    - `acp_scratch_mem_config_t` (full shared memory ABI).
  - Mailbox buffer sizes sourced from `sof/lib/mailbox.h` macros.
- **Dependencies**
  - Includes `<sof/lib/mailbox.h>` for mailbox region sizing; relies on fixed-width integer types.
- **Integration role**
  - Acts as ABI contract between firmware and host/ACP control logic. `platform_panic()` writes panic state into this structure.
- **Risks**
  - `packed` shared struct means layout changes are ABI-breaking.
  - Flexible tail member `reserve[]` requires careful allocation sizing outside this header.
  - Typo in comment (`syst_buff_size` comment says “memeory”) is harmless but signals need for careful review.
- **Study notes**
  - Treat this as versioned memory-map schema; any field reorder/resize must be coordinated with host-side parser.
  - Validate alignment assumptions when accessed through MMIO-mapped scratch region.

---

### `sources/multimedia/sof/src/platform/amd/renoir/include/platform/platform.h`

- **Purpose**
  - Renoir platform-level configuration/constants plus platform panic signaling helper.
- **Important symbols / configuration**
  - Interrupt/channel constants: `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`, `DMA_TRACE_CHANNEL`.
  - Runtime limits/tuning: `HOST_PAGE_SIZE` (65536), `PLATFORM_MAX_CHANNELS` (8), `PLATFORM_MAX_STREAMS` (5), DMA trace timing/buffer constants.
  - `platform_panic(uint32_t p)`:
    - Writes panic code into scratch memory (`acp_dsp_msg_write`) and mailbox SW register.
    - Triggers DSP-to-host software interrupt via `ACP_SW_INTR_TRIG`.
- **Dependencies**
  - Pulls RTOS and SOF headers (`interrupt.h`, `clk.h`, `mailbox.h`) and Renoir-specific scratch/register definitions.
  - Gated by `__SOF_PLATFORM_H__` include discipline.
- **Integration role**
  - Provides platform-wide constants used across scheduling, IPC, tracing, and failure-path handling.
  - Panic path bridges firmware state to host-observable interrupt + mailbox/scratch state.
- **Risks**
  - Panic path assumes valid `PU_REGISTER_BASE + SCRATCH_REG_OFFSET` mapping during fault conditions.
  - `platform_panic()` does read-modify-write on interrupt trigger register; concurrent writers could race if not serialized.
  - Include guard style is unusual (`#ifdef __SOF_PLATFORM_H__` wrapper) and strict; improper include order breaks build.
- **Study notes**
  - Follow panic propagation end-to-end: scratch write -> mailbox write -> SW interrupt -> host handler.
  - Check where `INTERRUPT_ENABLE` and `io_reg_read/write` are defined to confirm side effects and memory ordering.

