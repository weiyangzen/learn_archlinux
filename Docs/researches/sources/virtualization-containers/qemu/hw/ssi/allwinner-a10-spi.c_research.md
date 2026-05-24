# Research: sources/virtualization-containers/qemu/hw/ssi/allwinner-a10-spi.c

Source group: `group-036329-a66fa96cb0ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/ssi/Kconfig`
- **Purpose:** Declares build-time SPI/SSI device options and dependency fan-in to common `SSI`.
- **Key symbols/config:** `PL022`, `SIFIVE_SPI`, `XILINX_SPI`, `XILINX_SPIPS`, `STM32F2XX_SPI`, `BCM2835_SPI`, `PNV_SPI`, `ALLWINNER_A10_SPI` all `select SSI`; base `config SSI` is shared core gate.
- **Dependencies:** Kconfig-level only; ties board/SoC options to `hw/ssi/ssi.c`.
- **Integration role:** Ensures individual controller models cannot be enabled without SSI framework.
- **Risks:** Silent feature omission if SoC config is on but corresponding SPI symbol not selected elsewhere.
- **Study notes:** Start here to map which controllers are optional vs always compiled by SoC umbrella flags.

### `sources/virtualization-containers/qemu/hw/ssi/allwinner-a10-spi.c`
- **Purpose:** Emulates Allwinner A10 SPI controller MMIO block with TX/RX FIFOs, IRQ, CS lines, and SSI transfers.
- **Key symbols/config:** Register map (`SPI_*_REG`), control bits (`SPI_CTL_XCH`, `SPI_CTL_EN`, `SPI_CTL_DHB`), W1C interrupt status handling, FIFO size constants from header.
- **Dependencies:** `fifo8`, `ssi_transfer()`, `sysbus`, `vmstate`, tracepoints (`allwinner_a10_spi_*`).
- **Integration role:** SysBus SPI master exposing MMIO + IRQ + per-CS GPIO outputs; connected to downstream SSI peripherals.
- **Risks/limitations:** DMA/CCTL effectively not implemented; behavior for empty RX reads returns `0xdeadbeef`; possible status-bit bug (`SPI_INT_STA_TF` updated from RX-full condition).
- **Study notes:** Follow `allwinner_a10_spi_write()` on `CTL.XCH` for transfer path and `DHB` receive suppression semantics.

### `sources/virtualization-containers/qemu/hw/ssi/aspeed_smc.c`
- **Purpose:** Large shared model for ASPEED SMC/FMC/SPI flash controllers across AST2400/2500/2600/1030/2700 families.
- **Key symbols/config:** Generic registers (`R_CONF`, `R_CTRL*`, `R_SEG_ADDR*`, DMA regs), feature flags (`ASPEED_SMC_FEATURE_*`), per-SoC class init tables (segments, masks, reset values, DMA behavior).
- **Dependencies:** QEMU memory regions/subregions, SSI bus + flash peripherals, address spaces for DMA (`flash_as`, `dram_as`), migration state, extensive tracing.
- **Integration role:** Core flash window mapper + command/data path + optional DMA engine; instantiated by SoC-specific type names (`aspeed.fmc-ast2600`, etc.).
- **Risks/limitations:** Many `LOG_UNIMP` paths (partial register behavior); segment constraints/errors logged but some invalid configs still proceed; calibration/failure injection are model heuristics.
- **Study notes:** Understand via layers: (1) generic flash ops, (2) DMA controller flow, (3) per-SoC class tables defining address encoding and feature matrix.

### `sources/virtualization-containers/qemu/hw/ssi/bcm2835_spi.c`
- **Purpose:** BCM2835 SPI master with CS/FIFO register semantics and basic interrupt behavior.
- **Key symbols/config:** `BCM2835_SPI_CS_*` flags drive DONE/RXR/RXD/TXD logic; FIFO clear bits; MMIO registers `CS/FIFO/CLK/DLEN/LTOH/DC`.
- **Dependencies:** `fifo8`, `ssi_transfer()`, SysBus IRQ/MMIO, VMState.
- **Integration role:** Raspberry Pi style SPI host model for guest driver interaction.
- **Risks/limitations:** DMA and LoSSI modes explicitly unimplemented; FIFO side effects tied to `TA`; no timing model.
- **Study notes:** `bcm2835_spi_write(CS)` contains most state-machine behavior; transfer occurs opportunistically in FIFO read/write paths.

### `sources/virtualization-containers/qemu/hw/ssi/ibex_spi_host.c`
- **Purpose:** OpenTitan Ibex SPI Host peripheral model with registerfield-based decode, FIFOs, command-triggered transfer, dual IRQ lines.
- **Key symbols/config:** `REG32/FIELD` definitions, `INTR_*`, `ERROR_*`, `EVENT_*`, `CONTROL/STATUS/COMMAND` handling, delayed transfer via timer.
- **Dependencies:** `registerfields.h`, `fifo8`, `ssi_transfer()`, timer API, SysBus IRQs (`host_err`, `event`), VMState.
- **Integration role:** SoC SPI host model with configurable CS count (`num_cs` property).
- **Risks/limitations:** Multiple spec features marked unsupported (`CSAAT`, speed modes, RX/TX-only, watermark events, big-endian TX ordering); first TXDATA write after init intentionally dropped per modeled hardware quirk.
- **Study notes:** IRQ policy is nontrivial (`ibex_spi_host_irq` combines intr enables + error/event enables + status/test bits); trace hooks are useful for sequencing.

### `sources/virtualization-containers/qemu/hw/ssi/imx_spi.c`
- **Purpose:** i.MX eCSPI controller emulation with 32-bit FIFOs, burst logic, CS control, and interrupt status updates.
- **Key symbols/config:** Registers `ECSPI_*`, control bits (`EN`, `SMC`, `XCH`), burst length rounding to byte boundaries, master/channel mode handling.
- **Dependencies:** `fifo32`, `ssi_transfer()`, SysBus IRQ/MMIO + CS GPIOs, VMState.
- **Integration role:** General-purpose i.MX SPI master used by IMX platform models.
- **Risks/limitations:** Unaligned/non-32-bit accesses rejected by ops constraints; MSGDATA mostly ignored; some behaviors logged as UNIMP.
- **Study notes:** Core flow: TXDATA write -> maybe `imx_spi_flush_txfifo()` depending on mode; CONREG transitions drive CS assertions and soft reset path.

### `sources/virtualization-containers/qemu/hw/ssi/meson.build`
- **Purpose:** Build wiring for all SSI controller sources.
- **Key symbols/config:** `system_ss.add(when: 'CONFIG_*', if_true: files(...))`.
- **Dependencies:** Meson config symbols from Kconfig/target config.
- **Integration role:** Determines which SPI models compile into system emulators.
- **Risks:** Missing symbol wiring causes “code exists but never built” failures.
- **Study notes:** Cross-check with `Kconfig` to trace enablement path end-to-end.

### `sources/virtualization-containers/qemu/hw/ssi/mss-spi.c`
- **Purpose:** Microsemi SmartFusion MSS SPI block model with variable FIFO depth, frame counting, CS auto-control, and IRQ status logic.
- **Key symbols/config:** Registers `R_SPI_*`; status/control bits (`S_*`, `C_*`), frame-size masks, `C_SPS` behavior for CS pulse/hold.
- **Dependencies:** `fifo32`, `ssi_transfer()`, SysBus IRQ/MMIO, VMState.
- **Integration role:** SPI master for MSF2/NV SoC emulation.
- **Risks/limitations:** Many status/interrupt simplifications (MIS/RIS model coupling); frame and FIFO semantics may diverge from corner-case hardware timing.
- **Study notes:** `spi_flush_txfifo()` is the behavioral center (CS policy + frame_count + overflow bits).

### `sources/virtualization-containers/qemu/hw/ssi/npcm7xx_fiu.c`
- **Purpose:** NPCM7xx Flash Interface Unit model covering direct mapped flash access and UMA (user-mode access) command transactions.
- **Key symbols/config:** FIU register enum (`DRD_CFG`, `DWR_CFG`, `UMA_*`, `CFG`), lock bits (`CFG_LCK`, `CMMLCK`), UMA execute flow via `EXEC_DONE`.
- **Dependencies:** SSI bus, multiple MMIO regions (control + per-CS direct window), QOM properties (`cs-count`, `flash-size`), VMState, reset phases.
- **Integration role:** Provides flash controller behavior used by NPCM SoCs/boards; per-CS direct memory windows map to attached flash devices.
- **Risks/limitations:** PRT mode unimplemented; strict size/property checks in realize; CS handling has nuanced `SW_CS` semantics that are easy to misuse.
- **Study notes:** Compare direct read/write path vs UMA path; both emit explicit SPI command/address/data phases.

### `sources/virtualization-containers/qemu/hw/ssi/npcm_pspi.c`
- **Purpose:** Minimal NPCM Peripheral SPI module with 16-bit data path and simple busy/receive flags.
- **Key symbols/config:** `REG16` fields for `PSPI_DATA/CTL1/STAT`; interrupt enables `EIR/EIW`; mode bit `MOD` controls 16-bit transfer split.
- **Dependencies:** SSI bus, SysBus MMIO/IRQ, VMState, resettable enter phase.
- **Integration role:** Lightweight SPI peripheral block for NPCM platforms, separate from FIU.
- **Risks/limitations:** Very small feature set; BSY/RBF handling is simplified (stat cleared on data read).
- **Study notes:** `npcm_pspi_write_data()` and `npcm_pspi_update_irq()` fully define active behavior.

### `sources/virtualization-containers/qemu/hw/ssi/pl022.c`
- **Purpose:** Arm PL022 SSP/SPI controller model with 8-entry TX/RX FIFOs and basic interrupt/status behavior.
- **Key symbols/config:** `CR0/CR1/SR/IMSC/RIS/MIS` handling; ID registers at `0xfe0..`; `PL022_CR1_SSE/MS/LBM` and status/interrupt bitmasks.
- **Dependencies:** SSI framework (`ssi_transfer`), SysBus, VMState with post-load FIFO head validation.
- **Integration role:** Widely used Arm PrimeCell SPI master block.
- **Risks/limitations:** No line-speed emulation (explicitly documented); peripheral (slave) mode unimplemented; DMA unimplemented.
- **Study notes:** `pl022_xfer()` explains key design tradeoff: stalls TX to avoid RX overflow in no-timing model.

### `sources/virtualization-containers/qemu/hw/ssi/pnv_spi.c`
- **Purpose:** PowerNV SPI engine with sequencer micro-ops, XSCOM register interface, and custom N1/N2 frame logic.
- **Key symbols/config:** Opcode groups (`SHIFT_N1/N2`, `BRANCH_*`, `STOP`), status FSM fields, TDR/RDR semantics, sequence op register parsing, `transfer_len` property.
- **Dependencies:** SSI bus, PowerNV XSCOM infra (`pnv_xscom_region_init`), libfdt for DT node creation, `fifo8`, VMState.
- **Integration role:** Host firmware/boot SPI path for POWER10-style systems via XSCOM-mapped controller.
- **Risks/limitations:** Complex sequencer state machine; several unsupported/partially modeled operations; relies on many register-field assumptions and branch loop behavior notes from engineering guidance.
- **Study notes:** Start with `operation_sequencer()` then drill into `operation_shiftn1/2()` and `spi_response()`; tracepoints are critical for debugging control flow.

### `sources/virtualization-containers/qemu/hw/ssi/sifive_spi.c`
- **Purpose:** SiFive SPI controller model with configurable chip-select count, TX/RX FIFOs, watermark interrupts, and CS mode logic.
- **Key symbols/config:** Registers `R_*`, IRQ bits `IE/IP_{TXWM,RXWM}`, `FMT_DIR` (TX-only mode effect), `num-cs` property.
- **Dependencies:** SSI bus, `fifo8`, SysBus MMIO/IRQ + CS lines.
- **Integration role:** SPI host for SiFive SoCs.
- **Risks/limitations:** Direct-map flash interface (`FCTRL/FFMT`) unimplemented; reserved-register access policy differs read vs write (`allow_reserved` flag).
- **Study notes:** Observe CS behavior in `sifive_spi_update_cs()` and watermark-triggered IRQs in `sifive_spi_update_irq()`.

### `sources/virtualization-containers/qemu/hw/ssi/ssi.c`
- **Purpose:** Core SSI framework: bus type, peripheral base type, CS handling, transfer fanout, and helper constructors.
- **Key symbols/config:** `SSIBus`, `SSIPeripheral`, `ssi_get_cs`, `ssi_bus_check_address` (unique CS index), `ssi_transfer_raw_default`, `ssi_transfer`.
- **Dependencies:** QOM/qdev bus infrastructure, VMState (`vmstate_ssi_peripheral`).
- **Integration role:** Foundation all `hw/ssi/*` controllers and peripherals rely on for wiring and transfer dispatch.
- **Risks/limitations:** `ssi_transfer()` ORs responses from all children; correctness depends on proper CS gating in each peripheral.
- **Study notes:** Understand CS polarity model (`SSI_CS_LOW/HIGH/NONE`) to debug multi-device buses.

### `sources/virtualization-containers/qemu/hw/ssi/stm32f2xx_spi.c`
- **Purpose:** STM32F2xx SPI register model with immediate transfer behavior and minimal status tracking.
- **Key symbols/config:** Registers `CR1/CR2/SR/DR/...`; transfer sets `RXNE`; reset values match documented defaults.
- **Dependencies:** SSI bus, SysBus MMIO/IRQ, VMState.
- **Integration role:** SPI block for STM32 platform emulation.
- **Risks/limitations:** IRQ/DMA, CRC, and I2S largely unimplemented; read of `DR` triggers transfer (simplification).
- **Study notes:** Small model; good baseline for “register shell + SPI pass-through” pattern.

### `sources/virtualization-containers/qemu/hw/ssi/trace-events`
- **Purpose:** Declares tracepoints used by SSI controller models in this directory.
- **Key symbols/config:** Event namespaces for `aspeed_smc`, `npcm7xx_fiu`, `npcm_pspi`, `ibex_spi_host`, `pnv_spi`, `allwinner_a10_spi`.
- **Dependencies:** QEMU trace backend generation (`trace/trace-hw_ssi.h`).
- **Integration role:** Runtime observability of transfers, state changes, DMA, sequencing, CS activity.
- **Risks:** Coverage uneven across models (some have rich traces, others none), affecting debug depth.
- **Study notes:** Map each event to callsites in corresponding `.c` to build execution timelines.

### `sources/virtualization-containers/qemu/hw/ssi/trace.h`
- **Purpose:** Local trace include shim.
- **Key symbols/config:** `#include "trace/trace-hw_ssi.h"`.
- **Dependencies:** Auto-generated trace header.
- **Integration role:** Standard include point used by SSI source files to emit trace events.
- **Risks:** Build breaks if trace generation configuration is inconsistent.
- **Study notes:** No logic; purely glue for generated instrumentation APIs.

