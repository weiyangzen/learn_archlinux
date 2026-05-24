# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/fw_scratch_mem.h

Source group: `group-025936-65db9c3f0fe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### 1) `sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/fw_scratch_mem.h`

- **Purpose**: Defines ACP 7.0 firmware scratch-memory layout shared with host/driver, including mailbox regions, ATU page tables, DMA descriptor table, and stream buffer metadata.
- **Important symbols/configuration**:
  - `MAX_NUM_DMA_DESC_DSCR` = 64 DMA descriptors.
  - `SCRATCH_REG_OFFSET` (`0x1250000`) and `ACP_SRAM` (`0x03800000`) base-related constants.
  - `acp_atu_grp_pte_t`: 64-bit PTE split into `low_part`/`high_part`.
  - `acp_cfg_dma_trns_cnt_t`: 19-bit transfer count + IOC bit.
  - `acp_scratch_mem_config_t`: core ABI struct with mailbox buffers (`MAILBOX_*_SIZE`), host/dsp msg/ack flags, 8 ATU groups x 16 entries, DMA descriptor array, `phy_offset[8]`, `syst_buff_size[8]`, FIFO placeholders, trailing `reserve[]`.
- **Dependencies**:
  - `#include <sof/lib/mailbox.h>` for mailbox size macros.
  - Assumes fixed-width integer types are available in including translation units.
- **Integration role**:
  - Acts as a shared memory contract between firmware and host-side ACP driver.
  - Used by panic/IPC and DMA-path code that reads/writes flags, descriptors, and stream offsets.
- **Risks / caveats**:
  - Heavy use of `packed` + bitfields can be compiler/ABI-sensitive.
  - FIFO buffers are noted as “not part of scratch memory” but still present for structural alignment; this can confuse memory accounting.
  - `reserve[]` flexible tail means effective runtime size depends on allocator/mapping expectations.
- **Study notes**:
  - Verify exact scratch base mapping and whether host uses identical struct packing rules.
  - Trace where descriptor entries and `phy_offset/syst_buff_size` are produced/consumed to confirm ownership.

---

### 2) `sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/platform.h`

- **Purpose**: Platform definition header for ACP 7.0 SOF build: IRQ IDs, clock defaults, tracing constants, stream/channel limits, and platform panic behavior.
- **Important symbols/configuration**:
  - Include gating via `#ifdef __SOF_PLATFORM_H__` (intended to enforce inclusion through top-level `sof/platform.h`).
  - IRQ/macros: `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`.
  - Runtime limits: `PLATFORM_MAX_CHANNELS` (8), `PLATFORM_MAX_STREAMS` (5), `HOST_PAGE_SIZE` (65536).
  - DMA trace tuning: `DMA_TRACE_LOCAL_SIZE`, `DMA_TRACE_PERIOD`, `DMA_TRACE_RESCHEDULE_TIME`, `DMA_TRACE_CHANNEL`.
  - `platform_panic(uint32_t p)`: writes panic code to scratch + mailbox SW reg, then triggers host interrupt (`ACP_SW_INTR_TRIG`).
- **Dependencies**:
  - Includes RTOS and SOF headers: `interrupt.h`, `clk.h`, `mailbox.h`, plus local `fw_scratch_mem.h` and `platform_misc.h`.
  - Uses MMIO helpers (`io_reg_read/io_reg_write`), register bases/constants expected from broader platform headers.
- **Integration role**:
  - Central platform constants consumed by scheduler/IPC/trace paths.
  - `platform_panic()` is a cross-cutting failure path integrating scratch memory, mailbox register, and software interrupt signaling.
- **Risks / caveats**:
  - Hard-coded timing/trace constants may need retuning per workload.
  - Panic path assumes scratch/register base addresses are valid at failure time.
  - Direct-include guard design can break consumers that include this header standalone.
- **Study notes**:
  - Check call sites of `platform_panic()` and host-side decoding of `acp_dsp_msg_write`.
  - Confirm IRQ numbering matches ACP 7.0 interrupt controller setup in runtime init code.

---

### 3) `sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/platform_misc.h`

- **Purpose**: Low-level ACP 7.0 register map + bitfield unions and DMA/device data structures used by clock, interrupt, SoundWire, and DMA control code.
- **Important symbols/configuration**:
  - Register offsets for software interrupts (`ACP_SW_INTR_TRIG`, `ACP_DSP*_INTR_*`), SRBM, MP1 SMN messages, and extensive `CLK7_*` PLL/DFS/bypass control/status registers.
  - Bitfield unions for those registers (e.g., `acp_sw_intr_trig_t`, `acp_dsp_sw_intr_stat_t`, `clk7_clk_pll_req_u_t`, `clk7_clk_fsm_status_t`).
  - DMA model:
    - `ACP_DMA_CHAN_COUNT` = 12.
    - Channel state enum `acp_dma_state`.
    - Pointer/channel/device context structs (`acp_dma_ptr_data`, `acp_dma_chan_data`, `acp_dma_dev_data`).
- **Dependencies**:
  - Uses types/macros not declared here: `uint32_t`, `int32_t`, `atomic_t`, `ATOMIC_DEFINE`, `struct device`, `struct dma_config`.
  - Requires including environment to provide those declarations before/with this header.
- **Integration role**:
  - Provides hardware register contracts for MMIO programming.
  - Provides in-memory driver/runtime bookkeeping for ACP DMA channel lifecycle and callbacks.
- **Risks / caveats**:
  - No visible include guard in this file; repeated inclusion can cause redefinition failures.
  - Bitfield layout is implementation-defined; correctness depends on compiler/target conventions.
  - Many unions expose `u32all/i32all/f32all`; mixed-type access can be error-prone if misused.
  - Typo/consistency issues in bit names (e.g., `AUTOLAUCH`) may propagate confusion in code search.
- **Study notes**:
  - Identify the `.c` files that actually write/read each `CLK7_*` union to understand PLL/DFS sequencing.
  - Validate inclusion order in users of this header to avoid missing-type or redefinition problems.

