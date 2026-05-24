# Research: sources/virtualization-containers/qemu/include/hw/ssi/allwinner-a10-spi.h

Source group: `group-036423-c431a88d50e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/ssi/allwinner-a10-spi.h`
- **Purpose:** Declares QEMU SysBus model state for Allwinner A10 SPI controller (`TYPE_AW_A10_SPI`), including MMIO register bank and FIFOs.
- **Important symbols/config:** `AW_A10_SPI_IOSIZE` (4 KiB register aperture), `AW_A10_SPI_REGS_NUM` (word-sized register array sizing), `AW_A10_SPI_FIFO_SIZE` (64), `AW_A10_SPI_CS_LINES_NR` (4 chip selects).
- **Dependencies:** `hw/ssi/ssi.h` (bus), `hw/core/sysbus.h` (device base), `qemu/fifo8.h` (byte FIFOs), `qom/object.h` (QOM typing).
- **Integration role:** Bridges guest MMIO + IRQ + CS GPIOs to an `SSIBus`; `regs[]`, `rx_fifo`, `tx_fifo` are the migration/runtime state core.
- **Risks:** `regs[]` sized from full 0x1000 map may include many unimplemented offsets; implementation must keep unknown-register behavior consistent.
- **Study notes:** Check corresponding `.c` for reset values, CS polarity behavior, and FIFO/IRQ threshold logic.

### `sources/virtualization-containers/qemu/include/hw/ssi/aspeed_smc.h`
- **Purpose:** Defines ASPEED SPI flash controller model and class polymorphism for multiple AST generations (`TYPE_ASPEED_SMC` and child `TYPE_ASPEED_SMC_FLASH`).
- **Important symbols/config:** `ASPEED_SMC_R_MAX`, `ASPEED_SMC_CS_MAX`; class fields describe per-SoC register layout, segment mapping, DMA behavior, address width, and feature flags.
- **Dependencies:** SSI bus, SysBus, QOM; also QEMU memory/address-space APIs (`MemoryRegion`, `AddressSpace`) via state members.
- **Integration role:** Central controller state (`AspeedSMCState`) owns MMIO windows, CS lines, SPI bus, flash mapping windows, and per-CS `AspeedSMCFlash` child devices.
- **Risks:** Heavy class-driven variation means wrong class parameters/functions can silently break decode, segment mapping, or DMA semantics.
- **Study notes:** Read concrete subclass initializers to map `features`, `segment_to_reg`, `dma_ctrl`, and register ops to specific AST24xx/25xx/26xx behavior.

### `sources/virtualization-containers/qemu/include/hw/ssi/bcm2835_spi.h`
- **Purpose:** Declares BCM2835 SPI master model state and register/bit constants.
- **Important symbols/config:** FIFO sizing (`FIFO_SIZE=64`, `FIFO_SIZE_3_4=48`), register offsets (`CS/FIFO/CLK/DLEN/LTOH/DC`), key CS bits (`TA`, `DONE`, `RXD/TXD`, IRQ/DMA bits), `RO_MASK`.
- **Dependencies:** SysBus, SSI, QOM, `Fifo8`.
- **Integration role:** MMIO writes drive `cs/clk/dlen/ltoh/dc` state and FIFO transfer to `SSIBus`; IRQ signaling derived from status bits/FIFO state.
- **Risks:** Real HW doc vs effective FIFO size mismatch is explicitly noted; model correctness depends on matching that nuance.
- **Study notes:** Verify `.c` handling of `CLEAR_RX/TX`, `TA` transaction lifecycle, and interrupt generation edges.

### `sources/virtualization-containers/qemu/include/hw/ssi/ibex_spi_host.h`
- **Purpose:** Defines OpenTitan Ibex SPI host controller model state and register indices.
- **Important symbols/config:** Word-indexed register constants (`... / 4`), TX/RX FIFO lengths (288/256 bytes), max reg index, interrupt trigger delay constant, bidirectional transfer marker.
- **Dependencies:** SysBus/SSI/QOM, `Fifo8`, QEMU timer (`QEMUTimer`) for deferred FIFO-trigger behavior.
- **Integration role:** Exposes MMIO register model plus per-CS config (`config_opts`), multiple IRQ lines (`event`, `host_err`), CS GPIO array, and bus transfer path.
- **Risks:** Timing-sensitive behavior (`fifo_trigger_handle`, ghost TXDATA writes via `init_status`) can diverge if reset/init sequencing is wrong.
- **Study notes:** Confirm how multi-register `CONFIGOPTS` indexing maps to `num_cs` and how RW1C fields are implemented.

### `sources/virtualization-containers/qemu/include/hw/ssi/imx_spi.h`
- **Purpose:** Declares i.MX eCSPI controller model with detailed register indices and bitfield helpers.
- **Important symbols/config:** `ECSPI_*` register slots, many bit masks/shifts for control/status/interrupt/DMA, `ECSPI_FIFO_SIZE` (64), `ECSPI_NUM_CS` (4), `EXTRACT()` helper.
- **Dependencies:** SysBus, SSI, QOM, `qemu/bitops.h`, `Fifo32`.
- **Integration role:** State holds MMIO regs, CS lines, IRQ, bus, RX/TX 32-bit FIFOs, and `burst_length` tracking for transfer framing.
- **Risks:** Dense bitfield semantics and burst-length/channel-select interactions are easy to mis-implement; IRQ/DMA flags are tightly coupled.
- **Study notes:** Inspect `.c` for how `XCH`, burst length, and status flags (`TE/TDR/RDR/TC`) advance through FIFO operations.

### `sources/virtualization-containers/qemu/include/hw/ssi/mss-spi.h`
- **Purpose:** Defines Microsemi SmartFusion2 SPI controller model state.
- **Important symbols/config:** `R_SPI_MAX` register count, single `cs_line`, `fifo_depth`, `frame_count`, `enabled`.
- **Dependencies:** SysBus, SSI, QOM, `Fifo32`.
- **Integration role:** Compact SPI master model: MMIO + IRQ + one CS + TX/RX FIFO pipeline over `SSIBus`.
- **Risks:** Runtime-configurable `fifo_depth` implies boundary checks are critical against static FIFO container behavior.
- **Study notes:** Validate how `enabled` gates transfers and how `frame_count` affects IRQ/status in implementation.

### `sources/virtualization-containers/qemu/include/hw/ssi/npcm7xx_fiu.h`
- **Purpose:** Declares NPCM7xx Flash Interface Unit model, including per-chipselect direct-access flash windows.
- **Important symbols/config:** `NPCM7XX_FIU_NR_REGS` with explicit vmstate-version warning; `NPCM7xxFIUFlash` child state; `cs_count`, `active_cs`, `flash_size`.
- **Dependencies:** SSI + SysBus (and QEMU memory types via members).
- **Integration role:** Combines register MMIO control plane with per-CS memory-mapped direct flash access regions and SPI command path.
- **Risks:** Migration compatibility risk is explicitly documented if register array sizing changes without vmstate bump.
- **Study notes:** Track how direct-access regions are mapped per CS and how `active_cs` arbitration is enforced.

### `sources/virtualization-containers/qemu/include/hw/ssi/npcm_pspi.h`
- **Purpose:** Defines lightweight NPCM peripheral SPI model state (`TYPE_NPCM_PSPI`).
- **Important symbols/config:** `NPCM_PSPI_NR_REGS` is only 3, `regs` are `uint16_t`, single IRQ and `SSIBus`.
- **Dependencies:** SSI + SysBus.
- **Integration role:** Minimal MMIO-to-SSI bridge for peripheral SPI block, likely simpler than FIU path.
- **Risks:** Header comment references FIU/chip-select direct mapping language that does not match this compact struct; potential documentation drift.
- **Study notes:** Verify register width handling (16-bit storage vs MMIO access width) in implementation.

### `sources/virtualization-containers/qemu/include/hw/ssi/pl022.h`
- **Purpose:** Declares Arm PrimeCell PL022 SSP model state and FIFO/register storage.
- **Important symbols/config:** QOM type `pl022`; explicit register fields (`cr0`, `cr1`, `sr`, `cpsr`, interrupt mask/status), fixed 8-entry 16-bit TX/RX FIFOs with head/len counters.
- **Dependencies:** SysBus/QOM; SSI bus pointer in state.
- **Integration role:** Classic AMBA-style MMIO SSP device, exporting one combined IRQ and one SSI bus master interface.
- **Risks:** Manual FIFO bookkeeping (head/len arrays) is more error-prone than helper FIFO APIs.
- **Study notes:** Cross-check TRM-mandated status/interrupt conditions against queue bookkeeping transitions.

### `sources/virtualization-containers/qemu/include/hw/ssi/pnv_spi.h`
- **Purpose:** Defines IBM PowerNV SPI controller model state with sequencer + shifter concepts.
- **Important symbols/config:** `PNV_SPI_REGS` (7), `PNV_SPI_REG_SIZE` (8 op bytes), many per-frame counters (`N1/N2 bits/bytes/rx/tx`), sequencer state flags, `status`.
- **Dependencies:** SSI, SysBus, `Fifo8`; type declaration via QOM macro.
- **Integration role:** Firmware-visible control plane over XSCOM register region (`xscom_spic_regs`) driving one SPI responder path and CS selection.
- **Risks:** Complex sequencer/shifter bookkeeping has high state-machine regression risk (ordering, loop counters, transfer lengths).
- **Study notes:** Read alongside `pnv_spi_regs.h` and implementation to map each field to opcode execution steps.

### `sources/virtualization-containers/qemu/include/hw/ssi/pnv_spi_regs.h`
- **Purpose:** Provides register indices, bit masks, FSM constants, and sequencer opcode definitions for PowerNV SPI model.
- **Important symbols/config:** PPC bitfield helper macros (`PPC_BITMASK`, `GETFIELD`, `SETFIELD`), status/error/register IDs, sequencer opcodes (`SEQ_OP_*`), FSM constants (`FSM_*`, `SEQ_STATE_*`).
- **Dependencies:** Standalone macro header (avoids including `target/ppc/cpu.h` by copying needed macros).
- **Integration role:** Shared decode/encode contract for SPI controller implementation and tests; centralizes protocol-level constants.
- **Risks:** `#define SPI_CLK_CFG_HARD_RST ...;` includes a trailing semicolon in macro body, which can cause subtle usage bugs.
- **Study notes:** Verify all field bit numbering assumptions against hardware docs; ensure opcode matching only uses upper nibble as intended.

### `sources/virtualization-containers/qemu/include/hw/ssi/sifive_spi.h`
- **Purpose:** Declares SiFive SPI controller model state.
- **Important symbols/config:** `SIFIVE_SPI_REG_NUM` from 0x78-byte register map, dynamic `num_cs` and `cs_lines`, TX/RX `Fifo8`.
- **Dependencies:** SysBus, FIFO, SSI (via state pointer and macro usage).
- **Integration role:** Generic RISC-V SoC SPI master block exposing MMIO, IRQ, CS fanout, and bus transactions.
- **Risks:** Dynamic CS-line allocation and register-index bounds need strict checks.
- **Study notes:** Inspect reset defaults and FIFO watermark/interrupt behavior in source for platform accuracy.

### `sources/virtualization-containers/qemu/include/hw/ssi/ssi.h`
- **Purpose:** Core QEMU SSI framework API and base peripheral class definitions.
- **Important symbols/config:** `SSIPeripheral`/`SSIPeripheralClass`, CS mode enum (`NONE/LOW/HIGH`), callback hooks (`transfer`, `set_cs`, `transfer_raw`), bus/transfer helpers (`ssi_create_bus`, `ssi_transfer`, `ssi_get_cs`), VMState helper macro.
- **Dependencies:** QDev/QOM core.
- **Integration role:** Contract layer used by all master/peripheral models in this directory; defines standard CS semantics and data-path entrypoints.
- **Risks:** `transfer_raw` overrides standard CS handling entirely; misuse can bypass expected device select behavior.
- **Study notes:** For any controller model, confirm whether it relies on standard `transfer`+CS polarity or custom `transfer_raw`.

### `sources/virtualization-containers/qemu/include/hw/ssi/stm32f2xx_spi.h`
- **Purpose:** Declares STM32F2xx SPI model state with register offsets and minimal key bit constants.
- **Important symbols/config:** Offsets `CR1..I2SPR`, enable/master bits (`SPE`, `MSTR`), RX-not-empty status bit.
- **Dependencies:** SysBus, SSI, QOM.
- **Integration role:** MMIO-backed SPI master state with IRQ and SSI bus hook for STM32 machine models.
- **Risks:** Header exposes only a subset of bit definitions; implementation may have limited feature coverage vs full hardware.
- **Study notes:** Check which CR/SR bits are truly modeled and whether I2S-related registers are stubbed or functional.

### `sources/virtualization-containers/qemu/include/hw/ssi/xilinx_spips.h`
- **Purpose:** Defines Xilinx SPI/QSPI/GQSPI family model hierarchy and shared state.
- **Important symbols/config:** Register-space sizes (`XLNX_SPIPS_R_MAX`, `XLNX_ZYNQMP_SPIPS_R_MAX`), LQSPI cache size, DMA burst limit, flash command enum, class tunables (`reg_ops`, FIFO sizes).
- **Dependencies:** SSI, SysBus, stream DMA sink, QOM, FIFO8/FIFO32.
- **Integration role:** Base `XilinxSPIPS` supports common SPI logic; derived `XilinxQSPIPS` and `XlnxZynqMPQSPIPS` add linear QSPI cache, migration blocker, generic command FIFOs, and DMA path.
- **Risks:** Multi-variant inheritance plus multiple FIFO types/alignment bookkeeping increases migration and behavior consistency risk.
- **Study notes:** Follow class type initialization to see which `reg_ops`/sizes apply per SoC and how dual/quad/octal command modes are handled.

### `sources/virtualization-containers/qemu/include/hw/ssi/xlnx-versal-ospi.h`
- **Purpose:** Declares Versal OSPI (Octal SPI) controller model with indirect/direct access modes and DMA integration.
- **Important symbols/config:** `XILINX_VERSAL_OSPI_R_MAX`, `IndOp` tracking structs, dual MMIO regions (`iomem`, `iomem_dac`), properties reflected in state (`ind_write_disabled`, `dac_with_indac`, `dac_enable`), `RegisterInfo` array.
- **Dependencies:** SysBus register framework (`hw/core/register.h`), SSI, FIFO8, Xilinx CSU DMA model.
- **Integration role:** Supports register-driven indirect transfers plus direct linear flash access window, CS fanout, IRQ, and optional DMA-backed data path.
- **Risks:** Mode gating between direct/indirect access (`ospi-mux-sel`, dual-mode property) is policy-heavy and prone to edge-case conflicts.
- **Study notes:** Verify indirect op lifecycle (`done_bytes/completed`) and synchronization with SRAM FIFOs and DMA-in-progress flag.

