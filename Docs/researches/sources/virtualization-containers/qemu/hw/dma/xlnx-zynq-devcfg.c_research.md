# Research: sources/virtualization-containers/qemu/hw/dma/xlnx-zynq-devcfg.c

Source group: `group-036241-6afcaf39161c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/dma/xlnx-zynq-devcfg.c`

- **Purpose**
  - QEMU model of Zynq Devcfg (device configuration) block: register file, unlock/lock behavior, IRQ signaling, and a simple DMA command FIFO execution path.
- **Important symbols/config**
  - Register map via `REG32(...)`/`FIELD(...)`; key regs: `CTRL`, `LOCK`, `INT_STS`, `INT_MASK`, `DMA_*`, `UNLOCK`, `MCTRL`.
  - `R_UNLOCK_MAGIC` gates device accessibility (`memory_region_set_enabled`).
  - `lock_ctrl_map[]` enforces one-way lock semantics for specific `CTRL` bits.
  - DMA chunk size cap: `BTT_MAX = 0x400`; queued command starts on `DMA_DST_LEN` write.
  - IRQ level is `~INT_MASK & INT_STS` (`xlnx_zynq_devcfg_update_ixr`).
- **Dependencies**
  - QEMU register framework (`register_init_block32`, pre/post hooks), SysBus IRQ/MMIO, `dma_memory_read/write`, VM migration (`VMSTATE_*`).
- **Integration role**
  - Exposes a SysBus MMIO peripheral used by guest firmware/software for PCAP/Devcfg-style control and DMA-triggered data movement (including internal loopback mode via `MCTRL.INT_PCAP_LPBK`).
- **Risks / notable quirks**
  - No visible bound check before `dma_cmd_fifo_num++` (FIFO overflow risk depends on struct limits/caller behavior).
  - `R_INT_STS_RSVD` macro contains `0xF < 7` (looks like likely typo vs shift).
  - DMA completion condition requires both `src_len` and `dest_len` to hit zero; in non-loopback path `dest_len` is not decremented, so behavior relies on how guest programs lengths.
  - Bad unlock disables entire MMIO region, which is strict and may surprise software flows.
- **Study notes**
  - Read alongside header `xlnx-zynq-devcfg.h` for FIFO depth/type definitions.
  - Verify expected hardware semantics for non-loopback `DMA_DST_LEN` usage and reserved-bit mask correctness.

## `sources/virtualization-containers/qemu/hw/dma/xlnx_csu_dma.c`

- **Purpose**
  - Emulates Xilinx CSU Stream DMA channel behavior (SRC or DST flavor), including stream handshake, memory transfers, IRQ/mask registers, and timeout timer.
- **Important symbols/config**
  - Core regs: `ADDR/ADDR_MSB`, `SIZE`, `STATUS`, `CTRL`, `INT_*`, `CTRL2`.
  - Channel mode via property `is-dst`; width via `dma-width`; memory backend via `dma` link; SRC requires `stream-connected-dma`.
  - `SIZE` write is transfer start trigger; `R_SIZE_LAST_WORD` tracked separately for SRC EOP.
  - Timeout path: `CTRL.TIMEOUT_VAL`, `CTRL2.TIMEOUT_PRE`, `CTRL2.TIMEOUT_EN`, `XLNX_CSU_DMA_TIMER_FREQ`.
  - IRQ condition: `INT_STATUS & ~INT_MASK`.
- **Dependencies**
  - QEMU register framework, StreamSink interface (`push`/`can_push`), `address_space_rw`, `ptimer`, SysBus, VMState migration.
- **Integration role**
  - Acts as bridge between memory and AXI-stream-like endpoints; supports both producer (SRC push) and consumer (DST sink) roles in SoC pipelines.
- **Risks / notable quirks**
  - Read/write helpers return requested `len` even after memory transaction error; error is signaled via interrupt/log, not return-length semantics.
  - Fixed-burst mode intentionally reuses the same address (hardware-like), easy to misread as bug.
  - `size_pre_write` only logs invalid restart attempts; does not hard-fail register write.
- **Study notes**
  - Track SRC vs DST register profile differences in `DMACH_REGINFO`.
  - Confirm expected guest-driver assumptions for W1C/WTC fields and `DONE_CNT` decrement-on-clear behavior.

## `sources/virtualization-containers/qemu/hw/dma/xlnx_dpdma.c`

- **Purpose**
  - Emulates Xilinx DisplayPort DMA (DPDMA): MMIO control plane plus descriptor-driven payload fetch into host-provided channel buffers.
- **Important symbols/config**
  - Large register map with per-channel windows (`DPDMA_*_CH(n)`), global trigger/retrigger bits (`DPDMA_GBL_TRG_CH`, `DPDMA_GBL_RTRG_CH`).
  - Descriptor model `DPDMADescriptor` with control flags (preamble, CRC enable, done-update, interrupt enable, contiguous/fragmented mode, last/last-of-frame).
  - Main engine: `xlnx_dpdma_start_operation()`:
    - channel gating (triggered/enabled/not paused),
    - descriptor fetch + LE conversion,
    - validity/CRC/done checks,
    - payload DMA read,
    - optional descriptor done-bit writeback,
    - completion IRQ flagging.
  - External integration API: `xlnx_dpdma_set_host_data_location`, `xlnx_dpdma_trigger_vsync_irq`.
- **Dependencies**
  - SysBus MMIO/IRQ, global `address_space_memory` DMA ops, VMState migration, endian helpers (`le32_to_cpu`/`cpu_to_le32`).
- **Integration role**
  - Serves display/video pipeline consumers by pulling frame/line data from guest memory into host buffers per channel based on descriptor chains.
- **Risks / notable quirks**
  - Fragmented transfer loop uses `while ((transfer_len < 0) && (frag < 5))`; with positive sizes this path likely never executes (strong bug candidate).
  - In contiguous mode, if descriptor line size is zero, loop can stall (`transfer_len` never decreases).
  - Start descriptor address composition uses `start_addre << 16` vs next descriptor `<< 32`; asymmetry should be verified against spec.
  - Many RO/WO behaviors are implemented minimally; some hardware side effects may be absent.
- **Study notes**
  - Validate descriptor bitfield interpretation against hardware docs for fragmented mode and address extension layout.
  - Confirm how/when `xlnx_dpdma_start_operation()` is invoked by the display pipeline, since MMIO writes alone do not execute transfers.

