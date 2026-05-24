# Research: sources/virtualization-containers/qemu/hw/arm/aspeed_coprocessor_common.c

Source group: `group-036213-fe17e103ea94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600.c`
- **Purpose:** Core AST2600 SoC model (`ast2600-a3`) for QEMU ASPEED boards; defines device map, IRQ routing, child device graph, and SoC realize flow.
- **Important symbols/config:** `aspeed_soc_ast2600_memmap[]`, `aspeed_soc_ast2600_irqmap[]`, `AST2600_MAX_IRQ`, `ASPEED_A7MPCORE_ADDR`, `aspeed_soc_ast2600_realize()`, `aspeed_soc_ast2600_pcie_realize()`, `aspeed_soc_ast2600_boot_from_emmc()`.
- **Dependencies:** QOM/device framework, `TYPE_A15MPCORE_PRIV`, ASPEED peripheral models (SCU/SDMC/FMC/SPI/I2C/I3C/LPC/HACE/etc.), common helpers from `aspeed_soc_common.c`.
- **Integration role:** Base SoC backend used by multiple AST2600 machine files; board classes provide straps, flash models, RAM, I2C topology, MAC masks.
- **Risks/limits:** Many blocks are unimplemented stubs (`iomem`, `video`, `dpmcu`, `emmc-boot-controller`); PCIe model intentionally supports RC_H only (logical index 0); IRQ fanout for multi-source blocks is manual and easy to regress.
- **Study notes:** Good reference for ASPEED “realize order” (CPU/GIC first, then MMIO, then interconnect IRQs, then RAM aliases/boot window).

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_bletchley.c`
- **Purpose:** Board machine definition for Facebook Bletchley BMC on AST2600.
- **Important symbols/config:** `BLETCHLEY_BMC_HW_STRAP1/2`, `BLETCHLEY_BMC_RAM_SIZE`, `bletchley_bmc_i2c_init()`, machine type `"bletchley-bmc"`.
- **Dependencies:** `TYPE_ASPEED_MACHINE`, AST2600 SoC, I2C helpers, `tmp421`, `pca9552`, `at24c`, `ds1338`.
- **Integration role:** Supplies board-specific straps, flash config (`w25q01jvq`, 2 CS), enabled MACs (`ASPEED_MAC2_ON`), and a concrete I2C device population.
- **Risks/limits:** Multiple “missing model” comments mean behavioral gaps vs hardware DTS; uses substitute devices for compatibility.
- **Study notes:** Minimal board glue pattern: class init + focused I2C hookup function.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_catalina.c`
- **Purpose:** Facebook Catalina BMC board model with extensive I2C hierarchy and FRU EEPROM content emulation.
- **Important symbols/config:** Many static FRU blobs (`*_eeprom` + lengths), `catalina_bmc_i2c_init()`, straps `CATALINA_BMC_HW_STRAP1/2`, machine type `"catalina-bmc"`.
- **Dependencies:** PCA9546/9548 mux model, PCA9552/9554 GPIO expanders, TMP sensors, AT24C EEPROM ROM init, AST2600 machine framework.
- **Integration role:** Encodes board inventory/FRU identity and bus topology expected by firmware/management stack; enables eMMC boot path via `aspeed_machine_ast2600_class_emmc_init`.
- **Risks/limits:** Very topology-dense, easy to break address/channel mapping; many real devices still missing and represented by placeholders.
- **Study notes:** FRU blobs are firmware-facing contract data; treat edits as ABI changes for board software.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_evb.c`
- **Purpose:** Reference AST2600 EVB board model.
- **Important symbols/config:** `AST2600_EVB_HW_STRAP1/2`, `ast2600_evb_i2c_init()`, machine `"ast2600-evb"`, `sdhci_wp_inverted = true`.
- **Dependencies:** ASPEED machine class, SMBus EEPROM helper, TMP105 sensor.
- **Integration role:** Baseline board config (flash models, all 4 MACs on, 1 GiB RAM, optional eMMC setup).
- **Risks/limits:** Simple peripheral population; not representative of vendor production boards.
- **Study notes:** Useful default when validating AST2600 SoC behavior independent of complex board mux trees.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_fby35.c`
- **Purpose:** Facebook FBY35 board model with custom FRU data and board-reset GPIO state programming.
- **Important symbols/config:** FRU blobs (`fby35_*_fruid`), `fby35_i2c_init()`, `fby35_reset()`, machine `"fby35-bmc"` inheriting from `"ast2600-evb"`.
- **Dependencies:** AT24C EEPROM, TMP sensors, reset subsystem, ASPEED GPIO object properties.
- **Integration role:** Adds platform identity and runtime strap-like GPIO conditions (board ID, slot presence/power) after reset.
- **Risks/limits:** GPIO property names are stringly-typed; wrong pin names silently break platform behavior. Multi-master AST1030 link noted as TODO.
- **Study notes:** Reset hook is key: board behavior here is not only static class properties.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_fuji.c`
- **Purpose:** Facebook Fuji board model with deep cascaded I2C mux topology.
- **Important symbols/config:** `get_pca9548_channels()`, `fuji_bmc_i2c_init()`, large `i2c[144]` alias space, straps all zero, machine `"fuji-bmc"`.
- **Dependencies:** PCA9548 mux model, TMP sensors, AT24C EEPROMs, ASPEED I2C buses.
- **Integration role:** Reconstructs DTS-like logical I2C alias graph across cascaded muxes for firmware probing expectations.
- **Risks/limits:** Alias indexing is nontrivial (explicit skipped range note); high risk of off-by-one/channel mismatch.
- **Study notes:** Good example of modeling bus alias numbering, not just physical controller IDs.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_gb200nvl.c`
- **Purpose:** Nvidia GB200NVL BMC board definition on AST2600.
- **Important symbols/config:** `GB200NVL_BMC_HW_STRAP1/2`, FRU blob `gb200nvl_bmc_fruid`, `gb200nvl_bmc_i2c_init()`, dual SPI config (`spi_model` + `spi2_model`).
- **Dependencies:** ASPEED board helpers (`aspeed_create_pca9554`), AT24C EEPROM, AST2600 machine framework.
- **Integration role:** Encodes NVIDIA-specific flash and I2C bring-up details; sets FPGA-ready GPIO expander pin high.
- **Risks/limits:** Bus array excludes indexes 11/12/13 but comment “Bus 11” near bus 10 code can confuse maintenance.
- **Study notes:** Demonstrates mixed direct I2C device creation and helper-based expander creation.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2600_rainier.c`
- **Purpose:** IBM Rainier BMC machine with emulated FRUs and broad I2C peripheral map.
- **Important symbols/config:** `RAINIER_BMC_HW_STRAP1` includes `BOOT_SRC_EMMC`, FRU blobs `rainier_bb_fruid`/`rainier_bmc_fruid`, `rainier_bmc_i2c_init()`, machine `"rainier-bmc"`.
- **Dependencies:** PCA9546 mux, PCA9552 helpers, TMP sensors, AT24C EEPROM.
- **Integration role:** Board-level personality for IBM firmware expectations, including eMMC boot straps and management-bus population.
- **Risks/limits:** Several TODO/missing devices (`si7021`, `ucd90320`) and substituted sensors; potential firmware feature gaps.
- **Study notes:** Shows explicit use of SCU strap bit to force eMMC boot source from board side.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast27x0-fc.c`
- **Purpose:** Full-core AST2700 machine (`ast2700fc`) composing CA35 host SoC + SSP/TSP coprocessors.
- **Important symbols/config:** `Ast2700FCState`, `ast2700fc_ca35_init()`, `ast2700fc_ssp_init()`, `ast2700fc_tsp_init()`, `mc->default_cpus = 6`.
- **Dependencies:** AST2700 SoC model, coprocessor models, clocks, boot helpers (`aspeed_install_boot_rom`, `aspeed_load_vbootrom`, `arm_load_kernel`), flash block backends.
- **Integration role:** Top-level board orchestration for multi-core-domain AST2700 validation and firmware bring-up.
- **Risks/limits:** Tight coupling via linked `uart/sram/scu`; wrong link wiring causes subtle cross-core failures. Hardcoded UART assignments for SSP/TSP.
- **Study notes:** Useful reference for multi-subsystem board construction with separate memory regions and explicit clock injection.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast27x0-ssp.c`
- **Purpose:** AST27x0 SSP coprocessor device model (ARMv7-M domain).
- **Important symbols/config:** SSP mem/irq maps, `ast2700_ssp_intcmap`, `aspeed_soc_ast27x0ssp_realize()`, 512 MiB SDRAM aliasing, NVIC/INTC routing.
- **Dependencies:** `TYPE_ASPEED_COPROCESSOR`, ARMv7M core, ASPEED INTC/INTCIO models, shared `sram/scu/uart` links from parent SoC.
- **Integration role:** Secondary execution environment connected to host resources, with IRQ re-routing from PSP GIC path to local NVIC path.
- **Risks/limits:** Many blocks unimplemented (`timerctrl`, `ipc0/1`, `scuio`); IRQ map logic assumes `ptr` exists for grouped IRQs (assert-based).
- **Study notes:** Key pattern: alias parent UART MMIO into coprocessor memory and remap interrupt sink.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast27x0-tsp.c`
- **Purpose:** AST27x0 TSP coprocessor model; structurally parallel to SSP.
- **Important symbols/config:** `aspeed_soc_ast27x0tsp_memmap/irqmap`, `ast2700_tsp_intcmap`, `aspeed_soc_ast27x0tsp_realize()`.
- **Dependencies:** Same family as SSP (ARMv7M + ASPEED INTC components + common coprocessor base).
- **Integration role:** Provides second M4 coprocessor domain with own interrupt fan-in and aliases into host SCU/SRAM/UART context.
- **Risks/limits:** Duplication with SSP model can drift; bugfixes likely need mirrored updates.
- **Study notes:** Compare with SSP file to audit copy/paste deltas intentionally limited to type names/map tables.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast27x0.c`
- **Purpose:** Core AST2700 SoC family implementation (`ast2700-a1`, `ast2700-a2`) with GICv3, multi-INTC hierarchy, LTPI/IO-expander support.
- **Important symbols/config:** `aspeed_soc_ast2700_memmap`, `aspeed_soc_ast2700a1_irqmap`, grouped GICINT maps (192–201), `aspeed_soc_ast2700_realize()`, custom DRAM capacity emulation ops.
- **Dependencies:** GICv3, ASPEED INTC/INTCIO/IOEXP devices, PCIe PHY/RC models, common ASPEED helpers, networking/storage controllers.
- **Integration role:** Main SoC backbone for AST2700 boards; also parent context for AST1700 IO expander interrupt chaining.
- **Risks/limits:** Interrupt topology is complex and highly table-driven; mapping mistakes are hard to diagnose. Some large MMIO areas are unimplemented placeholders.
- **Study notes:** This is the central reference for AST2700 IRQ aggregation semantics and IO-die/CPU-die strap split (`hw-strap1` vs `hw-strap2` aliasing).

## `sources/virtualization-containers/qemu/hw/arm/aspeed_ast27x0_evb.c`
- **Purpose:** AST2700 EVB machine definitions for A1 and A2 silicon.
- **Important symbols/config:** `AST2700_EVB_HW_STRAP1/2`, `ast2700_evb_i2c_init()`, types `"ast2700a1-evb"` and `"ast2700a2-evb"` (A2 alias `"ast2700-evb"`).
- **Dependencies:** AST2700 SoC class, TMP105 sensor model.
- **Integration role:** Board-level defaults: flash models, MAC mask, default UART12 console, vbootrom enabled, RAM size differs by revision (1 GiB A1 / 2 GiB A2).
- **Risks/limits:** Very minimal peripheral population; good for sanity tests but not full platform emulation.
- **Study notes:** Shows dual-silicon machine pattern with shared logic and revision-specific class init.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_coprocessor_common.c`
- **Purpose:** Abstract common base for ASPEED coprocessor devices.
- **Important symbols/config:** `TYPE_ASPEED_COPROCESSOR`, properties: `memory`, `sram`, `scu`, `uart`, `uart-dev`; `aspeed_coprocessor_realize()` validates `memory` link.
- **Dependencies:** QOM property system, ASPEED SCU and serial device types.
- **Integration role:** Contract layer used by SSP/TSP models to receive host-linked resources.
- **Risks/limits:** Only `memory` is strictly validated; missing `sram/scu/uart` may fail later in subclass realize paths.
- **Study notes:** Keep this in sync when adding required shared resources across coprocessor variants.

## `sources/virtualization-containers/qemu/hw/arm/aspeed_soc_common.c`
- **Purpose:** Shared utility and base class for ASPEED SoCs.
- **Important symbols/config:** UART helpers (`aspeed_soc_uart_realize`, `aspeed_soc_uart_set_chr`), DRAM container setup (`aspeed_soc_dram_init`), MMIO map helpers, flash/boot ROM helpers, vbootrom loader.
- **Dependencies:** `TYPE_UNIMPLEMENTED_DEVICE`, block backend APIs, BIOS file lookup (`qemu_find_file`), ROM loader APIs.
- **Integration role:** Reused by AST2400/2500/2600/2700 SoC and board code; centralizes repetitive init behavior.
- **Risks/limits:** Boot ROM/vbootrom path depends on external image availability and drive configuration; failures are surfaced at realize/boot.
- **Study notes:** The helper set defines many ASPEED conventions (SPI boot aliasing, RAM-empty region behavior, UART regshift/baud defaults).

## `sources/virtualization-containers/qemu/hw/arm/b-l475e-iot01a.c`
- **Purpose:** STM32L4 Discovery kit machine model with optional DM163 RGB shield hookup.
- **Important symbols/config:** `NUM_DM163_INPUTS`, `dm163_input[]` pin map, `Bl475eMachineState`, `bl475e_init()`.
- **Dependencies:** `stm32l4x5_soc`, `split-irq`, `dm163` display model, ARMv7M kernel loader.
- **Integration role:** Maps MCU GPIO outputs both to SoC and DM163 via splitters to mirror board wiring.
- **Risks/limits:** DM163 path is conditional on type availability; pin-map errors directly break display behavior.
- **Study notes:** Good example of “wire-level” modeling using `TYPE_SPLIT_IRQ` for one-to-many signal fanout.

## `sources/virtualization-containers/qemu/hw/arm/bananapi_m2u.c`
- **Purpose:** Bananapi M2U board emulation on Allwinner R40.
- **Important symbols/config:** `mmc_attach_drive()`, `bpim2u_init()`, bootrom loading from mmc0/mmc2, AXP221 PMU on I2C0.
- **Dependencies:** `allwinner-r40` SoC model, SD card device, ARM boot loader path, I2C peripheral creation.
- **Integration role:** Board glue for storage boot behavior and peripheral defaults; sets PSCI conduit and RAM mapping.
- **Risks/limits:** Exits on several setup errors (not recoverable); boot path depends on SD drive availability/order.
- **Study notes:** Distinguishes board logic (which MMCs are boot-capable) from SoC generic MMC availability.

## `sources/virtualization-containers/qemu/hw/arm/bcm2835_peripherals.c`
- **Purpose:** Peripheral complex for BCM2835/BCM283x family (Raspberry Pi baseline).
- **Important symbols/config:** `BCM2835_VC_PERI_BASE`, grouped IRQ gates (`ORGATED_DMA_IRQ_COUNT`, `ORGATED_I2C_IRQ_COUNT`), `bcm_soc_peripherals_common_realize()`, `create_unimp()`.
- **Dependencies:** Broad set of BCM devices (IC, timers, UARTs, mailbox, FB, OTP, SDHCI/SDHOST, DMA, USB, SPI, I2C, GPIO, clock manager).
- **Integration role:** Builds shared peripheral address spaces (ARM view + GPU bus view), IRQ wiring, and mailbox/property channels.
- **Risks/limits:** Large integration surface; IRQ grouping details must match DTS/driver expectations; many blocks deliberately unimplemented.
- **Study notes:** Core file for understanding Raspberry Pi peripheral memory aliasing and GPU/ARM interaction model.

## `sources/virtualization-containers/qemu/hw/arm/bcm2836.c`
- **Purpose:** SoC wrappers for BCM2835/2836/2837 CPU clusters plus peripheral/control integration.
- **Important symbols/config:** `bcm283x_base_init()`, `bcm283x_common_realize()`, `bcm2835_realize()`, `bcm2836_realize()`, class variants for CPU type/peripheral base/clusterid.
- **Dependencies:** BCM2835 peripherals device, BCM2836 control block, ARM timer/IRQ GPIO interfaces.
- **Integration role:** Bridges CPUs to interrupt/timer/control plumbing and selects SoC flavor.
- **Risks/limits:** Multi-core boot state driven by `enabled-cpus`; affinity/reset-cbar misconfig can break SMP boot.
- **Study notes:** Clean inheritance pattern: one abstract base + per-generation class parameterization.

## `sources/virtualization-containers/qemu/hw/arm/bcm2838.c`
- **Purpose:** BCM2838 (Raspberry Pi 4 class) SoC model with GICv2 and BCM2838 peripherals.
- **Important symbols/config:** GIC constants (`GIC_NUM_IRQS`, PPI mappings), `bcm2838_realize()`, explicit wiring of UART/SD/DMA/USB/mailbox IRQs to GIC.
- **Dependencies:** BCM2838 peripheral model, BCM2836 control block, ARM GIC device, CPU timer/PMU outputs.
- **Integration role:** Upgrades IRQ architecture from legacy controller path to GIC-centric routing while reusing BCM283x base patterns.
- **Risks/limits:** IRQ wiring is explicit and dense; grouped DMA/MMC OR-gate assumptions must stay aligned with peripheral model.
- **Study notes:** Useful migration example from board-local interrupt controller to architectural GIC.

## `sources/virtualization-containers/qemu/hw/arm/bcm2838_peripherals.c`
- **Purpose:** BCM2838-specific peripheral extensions on top of common BCM peripheral base.
- **Important symbols/config:** low VC peripheral region (`BCM2838_VC_PERI_LOW_BASE`), `emmc2`, IRQ OR-gates for EMMC and DMA groups, remapped MPHI alias.
- **Dependencies:** Common BCM peripheral realize path, SDHCI, GPIO2838, OR_IRQ.
- **Integration role:** Adds Pi4-era peripherals/addressing and IRQ grouping not present in BCM2835 baseline.
- **Risks/limits:** Multiple shared-IRQ groups (EMMC/EMMC2, DMA 7/8, DMA 9/10) are sensitive to wiring/order mistakes.
- **Study notes:** Complements `bcm2838.c`: this file handles peripheral-side grouping; SoC file handles final GIC-side routing.

