# Research: sources/virtualization-containers/qemu/hw/ssi/xlnx-versal-ospi.c

Source group: `group-036330-5ba05b6473ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ssi/xilinx_spi.c`

- **Purpose**
  - Emulates the older Xilinx XPS SPI controller (`TYPE_XILINX_SPI = "xlnx.xps-spi"`), with MMIO regs, TX/RX FIFOs, IRQ generation, and chip-select signaling over QEMU SSI bus.

- **Important symbols/configuration**
  - Register map constants (`R_SPICR`, `R_SPISR`, `R_SPIDTR`, `R_SPIDRR`, `R_SPISSR`, interrupt regs).
  - FIFO status/IRQ bits (`SR_TX_EMPTY`, `IRQ_DRR_NOT_EMPTY`, etc.).
  - `XilinxSPI` state: `regs[]`, `tx_fifo`, `rx_fifo`, `irq`, `cs_lines`, `model_endianness`.
  - Property requirements:
    - `endianness` is mandatory (`big`/`little`) at realize time.
    - `num-ss-bits` controls number of CS outputs.

- **Dependencies**
  - QEMU SysBus device model, IRQ APIs, SSI bus (`ssi_transfer`), FIFO8 utility, VM migration (`VMSTATE_FIFO8`, regs array).

- **Integration role**
  - Connected as a memory-mapped SPI master peripheral in machine models.
  - Exposes one SPI bus plus N chip-select IRQ lines; pushes transactions from DTR to SSI targets and fills DRR.
  - Supports migration via `vmstate_xilinx_spi`.

- **Risks / quirks**
  - Contains explicit `FIXME` around SPICR reset effects on IRQ/SR consistency.
  - FIFO push paths rely on FIFO capacity discipline by guest/software behavior.
  - IRQ status behavior uses bit toggling on `IPISR` writes (hardware-specific but easy to misuse).
  - Read from empty RX FIFO returns `0xdeadbeef` (debug-friendly, may hide guest logic bugs).

- **Study notes**
  - Control flow to trace first: `spi_write(R_SPIDTR)` -> `spi_flush_txfifo()` -> RX/IRQ updates.
  - CS polarity is active-low through `qemu_set_irq(..., !selected)`.
  - `R_SPICR_MTI` gates master transfers (master enabled when bit is clear).

---

## `sources/virtualization-containers/qemu/hw/ssi/xilinx_spips.c`

- **Purpose**
  - Emulates multiple generations in one file:
    - `xilinx_spips` (Zynq SPI/PS SPI),
    - `xilinx_qspips` (adds linear QSPI read window),
    - `xlnx_zynqmp_qspips` (adds Generic QSPI engine + DMA stream behavior).

- **Important symbols/configuration**
  - Large register map for classic SPI path and GQSPI path.
  - Core state-machine variables:
    - `snoop_state` (`SNOOP_CHECKING`, `SNOOP_ADDR`, `SNOOP_STRIPING`, etc.),
    - `link_state`/`link_state_next` for single/dual/quad lane behavior,
    - `rx_discard`, `cmd_dummies`.
  - Key engines:
    - `xilinx_spips_flush_txfifo()` for classic/QSPI command snooping and data striping.
    - `xlnx_zynqmp_qspips_flush_fifo_g()` for ZynqMP Generic FIFO command execution.
  - LQSPI linear cache (`lqspi_load_cache`, 1KB cache entries, recursive `lqspi_read` refill).
  - Properties:
    - Base: `num-busses`, `num-ss-bits`, `num-txrx-bytes`.
    - ZynqMP: `dma-burst-size`.

- **Dependencies**
  - SysBus, SSI framework, FIFO8/FIFO32, ptimer headers (timing-related infra), DMA stream sink APIs (`stream_push`, `stream_can_push`), migration/vmstate.
  - Type hierarchy via QOM: SPIPS -> QSPIPS -> ZynqMP QSPIPS.

- **Integration role**
  - Provides SPI/QSPI host controller behavior used by Xilinx SoC machine models.
  - Exposes:
    - MMIO control block,
    - optional linear mapped read window (`lqspi`),
    - per-CS IRQ lines across buses,
    - interrupt output to CPU,
    - optional DMA streaming endpoint (`stream-connected-dma` link).

- **Risks / quirks**
  - Very stateful behavior across multiple modes; regressions likely when changing shared helpers.
  - Some features intentionally unimplemented/partial (poll timeout paths, warnings via `LOG_UNIMP`).
  - Command snooping/dummy-cycle logic is subtle and protocol-dependent; easy to desync with real hardware.
  - Alignment/padding logic for GQSPI TX/RX FIFOs can produce non-obvious data layout effects.
  - Auto-CS behavior depends on FIFO emptiness and mode bits; ordering of `update_cs` / flush calls matters.

- **Study notes**
  - Best reading order: reset/init -> register R/W -> `*_check_flush()` -> flush engines.
  - Track differences between classic interrupt block (`R_INTR_*`) and GQSPI interrupt block (`R_GQSPI_*`).
  - Understand bus/CS mapping rules in `xlnx_zynqmp_qspips_update_cs_lines()` before debugging chip-select issues.

---

## `sources/virtualization-containers/qemu/hw/ssi/xlnx-versal-ospi.c`

- **Purpose**
  - Emulates Versal OSPI controller with modern register-framework style modeling, including:
    - DAC (direct AHB access),
    - INDAC (indirect SRAM-backed transfers),
    - STIG command execution,
    - optional DMA-assisted indirect reads,
    - write-protection and CS decode behavior.

- **Important symbols/configuration**
  - Register definitions use `REG32`/`FIELD` macros plus `RegisterAccessInfo` table (`ospi_regs_info`) with `pre_write`, `post_write`, `post_read`, RO/W1C/reset metadata.
  - Transfer engines:
    - `ospi_do_dac_read/write()`,
    - `ospi_do_ind_read()` / `ospi_do_indirect_write()`,
    - `ospi_stig_cmd_exec()`.
  - Indirect op queue model (`IndOp rd_ind_op[2], wr_ind_op[2]`) with “up to two queued ops”.
  - IRQ flow: `set_irq()` updates status respecting mask semantics; `ospi_update_irq_line()` drives output.
  - Device properties:
    - `dac-with-indac`,
    - `indac-write-disabled`.
  - External links/signals:
    - `dma-src` link to `TYPE_XLNX_CSU_DMA`,
    - input GPIO `ospi-mux-sel` controlling DAC availability.

- **Dependencies**
  - QEMU register framework (`register_init_block32`, register callbacks),
  - SysBus/IRQ/SSI/FIFO8,
  - Migration vmstate for FIFOs, op queues, regs, STIG membank state,
  - Xilinx CSU DMA class callbacks for DMA read path.

- **Integration role**
  - SysBus peripheral with two MMIO regions:
    - register block,
    - large DAC linear window (`0x20000000`).
  - Talks to external flash model via SSI bus and drives 4 CS lines.
  - Supports SoC routing where external mux (`ospi-mux-sel`) may gate DAC access.

- **Risks / quirks**
  - Complex interaction between DAC/INDAC/DMA modes; `is_inside_indac_range()` + `dac_with_indac` flags are critical for correctness.
  - Reentrancy guard intentionally disabled on DAC MMIO region for DMA recursion; raises reentrancy sensitivity.
  - Write-protect logic depends on block-size/flash-size field interpretation; misconfiguration can silently redirect protection range.
  - Some behavior is modeled functionally (not cycle-accurate), especially timing/PHY-related fields.

- **Study notes**
  - Start from `ospi_regs_info` hooks to see which register writes trigger real behavior.
  - For data path debugging, trace: command/address FIFO build -> `ospi_flush_txfifo()` -> RX/TX SRAM movement.
  - For interrupt issues, inspect both status-bit setters and mask handling (`set_irq` + W1C fields in register metadata).

