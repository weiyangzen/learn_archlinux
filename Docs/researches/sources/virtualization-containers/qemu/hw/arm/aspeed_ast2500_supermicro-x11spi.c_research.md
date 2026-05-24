# Research: sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_supermicro-x11spi.c

Source group: `group-036212-61d92e28037e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/arm/Kconfig`
- Purpose: ARM machine/SoC feature matrix for QEMU build-time configuration.
- Important symbols/configuration: `ARM_VIRT` is the broadest feature hub (`select` ACPI/GIC/SMMUv3/etc.; `imply` PCI/test/TPM/NVDIMM/IOMMUFD). Many board symbols (`ALLWINNER_H3`, `ASPEED_SOC`, `FSL_IMX*`, `NPCM*`, `ARMSSE`, etc.) aggregate peripheral dependencies.
- Dependencies: heavy gating on `TCG`, `ARM`/`AARCH64`, and optional accelerators (`KVM`, `HVF`).
- Integration role: controls which `hw/arm/*.c` implementations are compiled and which child device models are guaranteed present.
- Risks/limitations: `select` can force-enable deep dependency chains; `imply` may leave optional features absent at runtime; config drift can break board assumptions silently.
- Study notes: trace `config <BOARD>` -> `select/imply` tree before debugging missing devices.

## FILE: `sources/virtualization-containers/qemu/hw/arm/allwinner-a10.c`
- Purpose: SoC-level emulation for Allwinner A10 (`TYPE_AW_A10`).
- Important symbols/configuration: fixed MMIO bases (`AW_A10_*_BASE`), `allwinner_a10_bootrom_setup()` (reads 32 KiB from block offset 8 KiB into SRAM A), `aw_a10_realize()` device graph/wiring.
- Dependencies: ARM Cortex-A8 CPU, A10 PIC/PIT/CCM/DRAMC, EMAC, AHCI, I2C, SPI, MMC, RTC/WDT, EHCI/OHCI, serial-mm.
- Integration role: foundation SoC used by A10-class board models; exports `sd-bus` alias and IRQ fanout to CPU via interrupt controller.
- Risks/limitations: uses `serial_hd()`/global legacy plumbing and exits hard on boot ROM read failure; some blocks are stubbed (`create_unimplemented_device`).
- Study notes: inspect IRQ numbers (eg timer, EMAC, SATA, USB) and MMIO overlap calls (`sysbus_mmio_map_overlap`) when guest drivers misbehave.

## FILE: `sources/virtualization-containers/qemu/hw/arm/allwinner-h3.c`
- Purpose: SoC emulation for Allwinner H3 (`TYPE_AW_H3`) with quad Cortex-A7 and GICv2.
- Important symbols/configuration: `allwinner_h3_memmap[]`, SPI/PPI IRQ enums, large `unimplemented[]` table, boot ROM loader, timer/GIC/CPU timer wiring.
- Dependencies: `TYPE_ARM_GIC`, `TYPE_AW_A10_PIT`, CCU/SYSCTRL/CPUCFG/SID/DRAMC/RTC, SUN8I EMAC, SUN5I MMC, SUN6I I2C/WDT, EHCI/OHCI, serial-mm.
- Integration role: reusable SoC object for H3 boards; exposes aliases like `clk0-freq`, `clk1-freq`, `identifier`, `ram-addr`, `ram-size`, and `sd-bus`.
- Risks/limitations: many peripherals intentionally unimplemented; uses `serial_hd(0..3)` legacy chardev mapping; unimplemented table can drift from implemented map over time.
- Study notes: follow CPU timer output -> GIC PPI mapping (`GTIMER_*` to `AW_H3_GIC_PPI_*`) first when timer interrupts look wrong.

## FILE: `sources/virtualization-containers/qemu/hw/arm/allwinner-r40.c`
- Purpose: SoC emulation for Allwinner R40/A40i/T3 (`TYPE_AW_R40`).
- Important symbols/configuration: `allwinner_r40_memmap[]`, rich SPI/PPI IRQ enums, `boot_file_head` and `allwinner_r40_bootrom_setup()` (validates `BOOT0_MAGIC`, patches `boot_media` based on MMC unit).
- Dependencies: quad Cortex-A7 + GICv2, PIT/WDT/CCU/SRAMC/DRAMC, 4x MMC, AHCI, 2x EHCI+OHCI pairs, TWI0, EMAC+GMAC, 8 UARTs.
- Integration role: R40 SoC object used by board code for realistic boot source behavior and broad peripheral map.
- Risks/limitations: many regions are stubs in `r40_unimplemented[]`; strict boot0 magic check can fail boot path; repeated unimplemented entries indicate maintenance risk.
- Study notes: boot issues often hinge on `boot_media` mutation logic and chosen MMC unit.

## FILE: `sources/virtualization-containers/qemu/hw/arm/armsse.c`
- Purpose: Generic Arm SSE subsystem model (IoTKit/SSE-200/SSE-300) with security, PPC/MPC, clocks, and CPU containers.
- Important symbols/configuration: `ARMSSEInfo`/`ARMSSEDeviceInfo` variant tables, per-variant property arrays, `armsse_realize()`, `armsse_idau_check()`, IRQ-common masks, alias-region construction.
- Dependencies: `TYPE_ARMV7M`, `IOTKIT_SECCTL/SYSCTL/SYSINFO`, `TZ_PPC`, `TZ_MPC`, `SPLIT_IRQ`, `OR_IRQ`, CMSDK timers/watchdogs, optional MHU/CPUID/CPU_PWRCTRL/SSE_COUNTER.
- Integration role: central secure-subsystem composition layer used by ARMSSE-based boards (eg MPS2/MUSCA families).
- Risks/limitations: very dense IRQ/security wiring; requires both `MAINCLK` and `S32KCLK`; mis-set SRAM width or property mismatch fails realize early.
- Study notes: debug with a path mindset: variant table -> child creation -> realize/map -> GPIO/IRQ forwarding -> IDAU result.

## FILE: `sources/virtualization-containers/qemu/hw/arm/armv7m.c`
- Purpose: M-profile system wrapper (`TYPE_ARMV7M`) bundling CPU + NVIC + systick + PPB mapping + optional bitband/secure alias behavior.
- Important symbols/configuration: `bitband_*` ops, `v7m_sysreg_ns_ops`, `v7m_systick_ops`, PPB default RAZ/WI handlers, `armv7m_realize()`, `armv7m_load_kernel()`.
- Dependencies: ARM CPU object properties (`init-svtor`, MPU, DSP/FPU, security), NVIC, SYSTICK, IDAU interface, loader/ELF helpers.
- Integration role: shared core for Cortex-M SoCs/boards (including Aspeed AST10x0 and ARMSSE compositions).
- Risks/limitations: secure/non-secure MPU region counts must match in current QEMU model; `cpuclk` is mandatory; boards must call `armv7m_load_kernel()` to register reset hook.
- Study notes: when system-register access is odd, inspect PPB overlap priorities and NS alias wrappers first.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed.c`
- Purpose: Common Aspeed machine framework (`TYPE_ASPEED_MACHINE`) and boot orchestration.
- Important symbols/configuration: `aspeed_machine_init()`, SMP mailbox boot stub for secondary CPUs, flash/eMMC boot ROM install flow, machine properties (`execute-in-place`, `bmc-console`, `fmc-model`, `spi-model`, `boot-emmc` for AST2600).
- Dependencies: `AspeedSoC` subclasses, flash helpers, SDHCI/eMMC, NIC config, ARM boot loader path, serial backends.
- Integration role: base class reused by all Aspeed board machine files; centralizes peripheral attachment and boot policy.
- Risks/limitations: behavior differs significantly with `defaults_enabled()`, `mmio_exec`, and `kernel_filename`; relies on legacy `drive_get`/`serial_hd` patterns.
- Study notes: for boot issues, trace in order: straps -> storage setup -> boot source decision -> boot ROM install -> `arm_load_kernel()`.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast10x0.c`
- Purpose: AST1030/AST1060 SoC device implementation (`TYPE_ASPEED10X0_SOC`) built around Cortex-M4 (`ARMV7M`).
- Important symbols/configuration: `aspeed_soc_ast1030_memmap[]`, `aspeed_soc_ast1030_irqmap[]`, shared `aspeed_soc_ast10x0_realize()`, AST1030-only LPC/PECI hookup.
- Dependencies: SCU/I2C/I3C/timer/ADC/FMC/SPI/SBC/HACE/WDT/GPIO/UART, plus unimplemented stubs for PWM/eSPI/UDC/SGPIOM/JTAG.
- Integration role: concrete SoC backend used by AST10x0 EVB machine types.
- Risks/limitations: requires external `sysclk`; many functions are placeholders; AST1060 intentionally reuses AST1030 models, so model fidelity is limited to common subset.
- Study notes: IRQ fanout is per-bus for I2C/I3C and direct to ARMv7M GPIO lines, useful for per-controller interrupt debugging.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast10x0_evb.c`
- Purpose: Board machine definitions for `ast1030-evb` and `ast1060-evb`.
- Important symbols/configuration: fixed `SYSCLK_FRQ` (200 MHz), `aspeed_minibmc_machine_init()`, AST1030 internal flash size constant for kernel load.
- Dependencies: Aspeed machine base + AST10x0 SoCs + optional I2C peripherals (`smbus_eeprom`, `tmp105` on AST1030 EVB).
- Integration role: thin board layer selecting SoC type, flash models, chip-select counts, and optional bus devices.
- Risks/limitations: default RAM size is zero (firmware/SoC SRAM-centric boot); board realism depends on explicit peripheral population.
- Study notes: kernel is loaded via `armv7m_load_kernel()` to address 0 with 1 MiB size bound.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast1700.c`
- Purpose: AST1700 IO-expander SoC block (`TYPE_ASPEED_AST1700`) modeled as a sysbus sub-SoC.
- Important symbols/configuration: local LTPI-sized container region, `aspeed_ast1700_io_memmap[]`, properties `board-idx`, `silicon-rev`, and required `dram` link.
- Dependencies: serial-mm, AST2700-family SPI/ADC/SCU/GPIO/I2C/PWM/LTPI/SGPIO/WDT child blocks; I3C currently `TYPE_UNIMPLEMENTED_DEVICE`.
- Integration role: composes a peripheral island likely embedded into larger Aspeed systems.
- Risks/limitations: minimal interrupt wiring in this unit; I3C not implemented; depends on upstream-provided DRAM memory region link.
- Study notes: verify two SPI windows (controller + mapped flash window) when checking execute-in-place flows.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2400.c`
- Purpose: Shared SoC implementation for AST2400/AST2500 A-profile parts.
- Important symbols/configuration: per-generation `memmap[]` and `irqmap[]`, shared `aspeed_ast2400_soc_realize()`, SPI boot alias from FMC CE0, class-time knobs for CPU type/peripheral counts.
- Dependencies: ARM CPU (`arm926` or `arm1176`), Aspeed VIC, SCU/SDMC/I2C/FMC/SPI/EHCI/WDT/NIC/LPC/HACE/XDMA/SDHCI/UART/RTC/timers.
- Integration role: core silicon model used by many BMC board machine files (Palmetto, Romulus, YosemiteV2, etc.).
- Risks/limitations: extensive legacy global integration (`serial_hd`, board-configured drives); many subdevices configured via implicit defaults; user-creatable disabled.
- Study notes: boot-map debugging should start with `spi_boot_container` and FMC CE0 alias wiring.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2400_palmetto.c`
- Purpose: Machine definition for `palmetto-bmc`.
- Important symbols/configuration: `PALMETTO_BMC_HW_STRAP1` mirrors documented hardware strap; default RAM 256 MiB; flash models and CS count set.
- Dependencies: AST2400 SoC + I2C devices (`ds1338`, EEPROM, `tmp423`).
- Integration role: board-specific personality on top of common Aspeed framework.
- Risks/limitations: substitutes `ds1338` for expected `ds3231` (alarms missing).
- Study notes: useful reference for minimal OpenPOWER BMC sensor/RTC wiring.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2400_quanta-q71l.c`
- Purpose: Machine definition for `quanta-q71l-bmc`.
- Important symbols/configuration: custom strap macro for 128 MiB config and SPI pass-through mode; flash models set to N25Q/MX25.
- Dependencies: AST2400 SoC + selected I2C devices (`tmp105`, `pca9546`, `pca9548`).
- Integration role: board override focused on strap and I2C topology.
- Risks/limitations: many TODO peripheral notes (FRU/mux branches) indicate incomplete platform coverage.
- Study notes: good example where only a subset of downstream I2C topology is emulated.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2400_supermicrox11.c`
- Purpose: Machine definition for `supermicrox11-bmc`.
- Important symbols/configuration: strap macro marked TODO (not verified actual hardware), both MACs enabled, 256 MiB RAM.
- Dependencies: AST2400 SoC + I2C (`ds1338`, EEPROM, `tmp423`).
- Integration role: board profile with dual-NIC enablement on shared AST2400 model.
- Risks/limitations: strap uncertainty may cause behavior mismatches versus physical boards.
- Study notes: compare with Palmetto file to separate common I2C pattern from board-specific strap/NIC choices.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_evb.c`
- Purpose: Machine definition for `ast2500-evb`.
- Important symbols/configuration: `AST2500_EVB_HW_STRAP1` derived from defaults and DDR4/debug/mac bits; 512 MiB RAM.
- Dependencies: AST2500 SoC + I2C EEPROM and TMP105-compatible sensor.
- Integration role: canonical AST2500 evaluation board setup.
- Risks/limitations: narrow peripheral population; assumes sensor compatibility substitution.
- Study notes: clean baseline for AST2500 bring-up comparisons.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_g220a.c`
- Purpose: Machine definition for `g220a-bmc` (Bytedance).
- Important symbols/configuration: custom strap macro, 1 GiB RAM, two flash CS, both MACs enabled, static EEPROM FRU-like payload.
- Dependencies: AST2500 SoC + multiple `emc1413` sensors + SMBus EEPROM init.
- Integration role: board profile emphasizing thermal sensors and custom EEPROM content.
- Risks/limitations: hardcoded EEPROM bytes are opaque and brittle if board revisions differ.
- Study notes: useful for testing sensor bus fanout across non-contiguous I2C bus IDs.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_romulus.c`
- Purpose: Machine definition for `romulus-bmc`.
- Important symbols/configuration: OpenPOWER strap macro (`ROMULUS_BMC_HW_STRAP1`), 512 MiB RAM, two flash CS.
- Dependencies: AST2500 SoC + basic RTC compatibility device (`ds1338` at bus 11).
- Integration role: minimal board-specific extension focusing on boot strap and RTC presence.
- Risks/limitations: RTC is compatibility substitute (not exact hardware).
- Study notes: good minimal OpenPOWER AST2500 board template.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_supermicro-x11spi.c`
- Purpose: Machine definition for `supermicro-x11spi-bmc`.
- Important symbols/configuration: strap macro marked TODO actual value; both MACs enabled; 512 MiB RAM.
- Dependencies: AST2500 SoC + I2C (`ds1338`, EEPROM, `tmp423`).
- Integration role: Supermicro SPI-variant board specialization atop common AST2500 model.
- Risks/limitations: unverified strap could affect boot/timing behavior.
- Study notes: near-clone of other Supermicro/OpenPOWER I2C setup with different SoC generation/strap.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_tiogapass.c`
- Purpose: Machine definition for `tiogapass-bmc`.
- Important symbols/configuration: strap with RGMII and watchdog bit masked; large immutable FRU blob (`tiogapass_bmc_fruid`); 1 GiB RAM.
- Dependencies: AST2500 SoC + AT24C EEPROM (rw + ROM variant) + TMP421 sensors.
- Integration role: Facebook board profile with realistic FRU ROM content.
- Risks/limitations: static FRU payload is fixed and may not represent all revisions; board-specific addressing assumptions are embedded.
- Study notes: strong reference for modeling platform FRU EEPROM + writable EEPROM pairing.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_witherspoon.c`
- Purpose: Machine definition for `witherspoon-bmc`.
- Important symbols/configuration: strap for OpenPOWER Witherspoon; PCA9552-driven LED wiring table (`pca1_leds`) with polarity and color metadata.
- Dependencies: AST2500 SoC + PCA9552, TMP423/TMP105, DPS310, MAX31785, ds1338, EEPROM.
- Integration role: one of the richest board-level compositions in this set (sensors + LED signaling).
- Risks/limitations: some expected devices remain TODO; RTC is compatibility substitute.
- Study notes: best file in this group to study GPIO-to-LED integration patterns via I2C expanders.

## FILE: `sources/virtualization-containers/qemu/hw/arm/aspeed_ast2500_yosemitev2.c`
- Purpose: Machine definition for `yosemitev2-bmc`.
- Important symbols/configuration: strap similar to Tiogapass class; fixed FRU ROM payload (`yosemitev2_bmc_fruid`); 512 MiB RAM.
- Dependencies: AST2500 SoC + AT24C EEPROM (rw + ROM) + TMP421 sensors.
- Integration role: Facebook YosemiteV2 board specialization with board-identity EEPROM data.
- Risks/limitations: FRU blob is static; sensor/device coverage remains selective.
- Study notes: compare FRU layout/content against Tiogapass to understand board identity differentiation in OpenBMC-style flows.

