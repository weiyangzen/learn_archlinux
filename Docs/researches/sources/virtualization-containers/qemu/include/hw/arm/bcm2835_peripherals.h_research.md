# Research: sources/virtualization-containers/qemu/include/hw/arm/bcm2835_peripherals.h

Source group: `group-036373-98f5e9aa05e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/arm/allwinner-a10.h`
- **Purpose:** QOM SoC container for Allwinner A10 emulation plus Boot ROM preload helper.
- **Key symbols/config:** `TYPE_AW_A10`, `AwA10State`, `AW_A10_SDRAM_BASE`, `AW_A10_NUM_USB`, `allwinner_a10_bootrom_setup()`.
- **Dependencies/integration:** Aggregates ARM CPU + PIT/PIC/CCM/DRAMC/EMAC/AHCI/SD/I2C/SPI/RTC/WDT and EHCI/OHCI instances; consumes `BlockBackend` for boot image staging.
- **Risks/study notes:** Boot ROM helper uses fixed copy window (32KiB from 8KiB offset) into SRAM; board code must map SRAM and boot medium consistently.

## `sources/virtualization-containers/qemu/include/hw/arm/allwinner-h3.h`
- **Purpose:** Header for quad-core Allwinner H3 SoC model and bootrom setup.
- **Key symbols/config:** `AW_H3_DEV_*` memmap index enum, `AW_H3_NUM_CPUS=4`, `TYPE_AW_H3`, `AwH3State`, `allwinner_h3_bootrom_setup()`.
- **Dependencies/integration:** Composes GIC, CCU/DRAM/SYSCTRL/SID, PIT, SD, I2Cs, EMAC, RTC/WDT, SRAM banks; relies on `memmap` table indexed by enum.
- **Risks/study notes:** Memmap/index drift is high-impact; bootrom copy semantics differ from A10 (no offset stated), so per-SoC boot source assumptions matter.

## `sources/virtualization-containers/qemu/include/hw/arm/allwinner-r40.h`
- **Purpose:** Allwinner R40/A40i/T3 SoC object and bootrom helper with selectable MMC unit.
- **Key symbols/config:** `AW_R40_DEV_*` enum, `AW_R40_NUM_CPUS/MMCS/USB/UARTS`, `TYPE_AW_R40`, `AwR40State`, `allwinner_r40_bootrom_setup(..., int unit)`.
- **Dependencies/integration:** Mixes legacy EMAC + sun8i GMAC, GIC, AHCI, multi-MMC, multi-USB, SRAMC/CCU/DRAMC; keeps `ram_addr` and `ram_size`.
- **Risks/study notes:** Boot helper returns `bool` (failure path exists); unit selection creates board-level correctness risk if wrong controller index passed.

## `sources/virtualization-containers/qemu/include/hw/arm/arm-security.h`
- **Purpose:** Lightweight security-space abstraction for non-CPU ARM code.
- **Key symbols/config:** `ARMSecuritySpace` (`Secure/NonSecure/Root/Realm`), `arm_space_is_secure()`, `arm_secure_to_space()`.
- **Dependencies/integration:** No heavy deps; intended shared helper across TrustZone/RME-aware components.
- **Risks/study notes:** Enumeration order is semantically tied to GPI low bits; do not reorder.

## `sources/virtualization-containers/qemu/include/hw/arm/armsse-version.h`
- **Purpose:** Internal version IDs and validator for ARM SSE variants.
- **Key symbols/config:** `ARMSSE_IOTKIT=0`, `ARMSSE_SSE200=200`, `ARMSSE_SSE300=300`, `armsse_version_valid()`.
- **Dependencies/integration:** Consumed by SSE subdevices’ `sse-version` property plumbing.
- **Risks/study notes:** Only explicit constants accepted; extending variants requires updating validator.

## `sources/virtualization-containers/qemu/include/hw/arm/armsse.h`
- **Purpose:** Main SoC-like container for ARM IoTKit/SSE-200/SSE-300 subsystem emulation.
- **Key symbols/config:** `TYPE_ARM_SSE`, subtype names (`TYPE_IOTKIT`, `TYPE_SSE200`, `TYPE_SSE300`), sizing macros (`NUM_PPCS`, `MAX_SRAM_BANKS`, `SSE_MAX_CPUS`, `NUM_SSE_IRQS`), `ARMSSE` struct.
- **Dependencies/integration:** Integrates `ARMv7MState`, security controllers (PPC/MPC), timers/watchdogs, MHU, CPUID/power control, IRQ split/or-gates, clock inputs, multi-view memory regions.
- **Risks/study notes:** Very wiring-heavy; IRQ/memory alias topology is easy to break. Property combinations (CPU feature flags, MPU regions, SRAM width, IRQ counts) should be regression-tested.

## `sources/virtualization-containers/qemu/include/hw/arm/armv7m.h`
- **Purpose:** Reusable ARMv7-M container object that wraps CPU, NVIC, SysTick, bitbanding, and memory overlays.
- **Key symbols/config:** `TYPE_ARMV7M`, `ARMv7MState`, `TYPE_BITBAND`, `BitBandState`, properties (`cpu-type`, `num-irq`, `memory`, `idau`, MPU, `vfp/dsp`, bitband toggle).
- **Dependencies/integration:** Central dependency for many Cortex-M SoCs; depends on NVIC, IDAU, clocks.
- **Risks/study notes:** Security-extension MPU region constraints and reset-vector (`init-svtor/init-nsvtor`) handling are common boot/debug failure points.

## `sources/virtualization-containers/qemu/include/hw/arm/aspeed.h`
- **Purpose:** Aspeed machine-level (board) class/state declarations above SoC layer.
- **Key symbols/config:** `AspeedMachineState/Class`, MAC mask bits, `ASPEED_RAM_SIZE()` host-width guard, helper APIs for CPU defaults, PCA955x creation, serial hookup.
- **Dependencies/integration:** Couples machine config to `AspeedSoCState`; class fields define flash models, straps, CS counts, UART defaults, optional vbootrom/eMMC behaviors.
- **Risks/study notes:** Machine-class defaults must match selected SoC capabilities (CPU count/types, UART indexing, SPI topology).

## `sources/virtualization-containers/qemu/include/hw/arm/aspeed_ast1700.h`
- **Purpose:** AST1700 IO-expander SoC block model declaration.
- **Key symbols/config:** `TYPE_ASPEED_AST1700`, `AST1700_SGPIO_NUM`, `AST1700_WDT_NUM`, `AspeedAST1700SoCState`.
- **Dependencies/integration:** Includes LTPI, UART, SRAM/SPI, ADC/SCU/GPIO/SGPIO, I2C/PWM/WDT plus unimplemented I3C.
- **Risks/study notes:** `board_idx` and `silicon_rev` suggest per-instance variability; unimplemented I3C may limit guest feature probing.

## `sources/virtualization-containers/qemu/include/hw/arm/aspeed_coprocessor.h`
- **Purpose:** Base and 27x0-specific Aspeed coprocessor model declarations.
- **Key symbols/config:** `TYPE_ASPEED_COPROCESSOR`, class `valid_cpu_types/memmap/irqmap`, derived SSP/TSP types, alias memory regions.
- **Dependencies/integration:** Reuses `AspeedSoC` building blocks + `ARMv7M` in derived state; supports SCU/timer/UART exposure via alias windows.
- **Risks/study notes:** Class contract expects one CPU type entry (NULL-terminated array); mem/irq maps are critical ABI for firmware.

## `sources/virtualization-containers/qemu/include/hw/arm/aspeed_soc.h`
- **Purpose:** Core Aspeed SoC family declarations (2400/2600/27x0/10x0) and common helper APIs.
- **Key symbols/config:** Large `AspeedSoCState`, family type macros, class capability fields (`*_num`, `silicon_rev`, `boot_from_emmc`), huge `ASPEED_DEV_*` memmap index enum.
- **Dependencies/integration:** Central integration hub for timers, clocks, storage, USB, net, PCIe, LTPI, IO expanders, unimplemented placeholders; provides boot ROM and mapping helpers.
- **Risks/study notes:** Device index enum and `memmap/irqmap` coupling is fragile; helper APIs (`aspeed_soc_dram_init`, boot ROM install/load) are key for machine bring-up correctness.

## `sources/virtualization-containers/qemu/include/hw/arm/bcm2835_peripherals.h`
- **Purpose:** Base and BCM2835-specific peripheral container used by Raspberry Pi SoCs.
- **Key symbols/config:** `TYPE_BCM_SOC_PERIPHERALS_BASE`, `TYPE_BCM2835_PERIPHERALS`, `BCMSocPeripheralBaseState`, `create_unimp()`, `bcm_soc_peripherals_common_realize()`.
- **Dependencies/integration:** Aggregates timer/mailbox/interrupt controller/UART/AUX/FB/DMA/SD/GPIO/I2C/SPI/USB etc; exposes top-level IRQ/FIQ lines and peripheral memory regions/aliases.
- **Risks/study notes:** Many unimplemented subregions intentionally stubbed; incorrect alias/offset handling can break firmware mailbox and DMA behavior.

## `sources/virtualization-containers/qemu/include/hw/arm/bcm2836.h`
- **Purpose:** BCM283x SoC base + concrete state wrappers for Pi 1/2/3 era models.
- **Key symbols/config:** `BCM283X_NCPUS=4`, `TYPE_BCM283X_BASE/TYPE_BCM283X`, per-class `cpu_type/core_count/peri_base/ctrl_base`.
- **Dependencies/integration:** Combines ARM cores + `BCM2836ControlState` with BCM2835 peripheral block.
- **Risks/study notes:** `enabled_cpus` and class `core_count` interactions are boot-critical for SMP; board type selection drives CPU/peripheral address ABI.

## `sources/virtualization-containers/qemu/include/hw/arm/bcm2838.h`
- **Purpose:** BCM2838 SoC declaration (Pi 4 generation) with GIC integration.
- **Key symbols/config:** `BCM2838_PERI_LOW_BASE`, `BCM2838_GIC_BASE`, `TYPE_BCM2838`, `BCM2838State` adds `GICState`.
- **Dependencies/integration:** Reuses BCM283X base + BCM2838-specific peripheral container.
- **Risks/study notes:** Shift from legacy interrupt model to GIC increases DT/IRQ mapping sensitivity.

## `sources/virtualization-containers/qemu/include/hw/arm/bcm2838_peripherals.h`
- **Purpose:** BCM2838-specific peripheral extensions and interrupt constants.
- **Key symbols/config:** GIC SPI IDs, legacy GPU DMA interrupt IDs, `BCM2838PeripheralState` (extra emmc2/gpio/orgates/aliases), class `peri_low_size`.
- **Dependencies/integration:** Extends BCM base peripheral model for dual address windows and additional routing.
- **Risks/study notes:** Dual interrupt namespace (GIC SPI vs legacy GPU IRQ) is easy to miswire; MPHl alias constants matter for compatibility.

## `sources/virtualization-containers/qemu/include/hw/arm/boot.h`
- **Purpose:** Generic ARM boot-loader interface used by many machines.
- **Key symbols/config:** `arm_boot_info` (kernel/initrd/dtb/PSCI/security/secondary-boot hooks), `arm_load_kernel()`, `arm_load_dtb()`, fixup framework (`FixupType`, `ARMInsnFixup`), `armv7m_load_kernel()`.
- **Dependencies/integration:** Bridges machine code, CPU objects, firmware blobs, DT generation/modification, reset hooks.
- **Risks/study notes:** Hook ordering and address choices (`loader_start`, SMP bootreg, dtb limits) are frequent boot failures; endianness and secure/non-secure setup are subtle.

## `sources/virtualization-containers/qemu/include/hw/arm/bsa.h`
- **Purpose:** Shared constants for Arm Base System Architecture platforms.
- **Key symbols/config:** Architectural timer/PMU/GIC INTIDs and `INTID_TO_PPI(irq)`.
- **Dependencies/integration:** Used by BSA/virt-like machines when defining interrupt topology.
- **Risks/study notes:** INTID values are architectural contracts; changing them breaks guest expectations.

## `sources/virtualization-containers/qemu/include/hw/arm/digic.h`
- **Purpose:** Minimal Canon DIGIC SoC aggregate declaration.
- **Key symbols/config:** `TYPE_DIGIC`, `DigicState`, `DIGIC4_NB_TIMERS=3`.
- **Dependencies/integration:** Combines one ARM CPU with DIGIC timer array and UART.
- **Risks/study notes:** Sparse model; likely partial hardware coverage.

## `sources/virtualization-containers/qemu/include/hw/arm/exynos4210.h`
- **Purpose:** Samsung Exynos4210 SoC declaration + platform constants and helper APIs.
- **Key symbols/config:** Dram/IRAM/IROM addresses, SMP boot addresses, combiner/IRQ sizing macros, `Exynos4210State`, helper fns (`exynos4210_write_secondary`, `exynos4210_get_irq`, UART create).
- **Dependencies/integration:** Integrates dual CPU A9 MPCore, external/internal GIC+combiner, DMA IRQ orgates, splitters, I2C buses, boot memory regions.
- **Risks/study notes:** Splitter-count macro explicitly validated at runtime; mismatch between combiner mapping tables and macro can trigger asserts.

## `sources/virtualization-containers/qemu/include/hw/arm/fdt.h`
- **Purpose:** ARM DT interrupt encoding helper macros.
- **Key symbols/config:** GIC interrupt type and trigger flag constants, PPI CPU mask positioning macros.
- **Dependencies/integration:** Used while generating DT `interrupts` properties.
- **Risks/study notes:** Header warns GICv5 differs for interrupt type encoding; wrong macro set yields invalid DT bindings.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx25.h`
- **Purpose:** i.MX25 SoC aggregate state and full memory/IRQ map constants.
- **Key symbols/config:** `FslIMX25State`, peripheral count macros, exhaustive `*_ADDR/*_SIZE/*_IRQ` constants.
- **Dependencies/integration:** Integrates ARM926-era peripherals (AVIC, CCM, UART/GPT/EPIT/FEC/I2C/GPIO/SDHC/USB/WDT, ROM/IRAM regions).
- **Risks/study notes:** Very large constant map; map/IRQ drift vs implementation causes hard-to-debug guest hangs.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx31.h`
- **Purpose:** i.MX31 SoC declaration with address/IRQ definitions.
- **Key symbols/config:** `FslIMX31State`, count macros, `FSL_IMX31_*` MMIO/IRQ constants.
- **Dependencies/integration:** Similar to i.MX25 but smaller peripheral set; AVIC + CCM + GPT/EPIT + GPIO/I2C/UART + WDT.
- **Risks/study notes:** Includes secure ROM/alias memory regions; security/boot alias handling should be verified.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx6.h`
- **Purpose:** i.MX6 multicore SoC model contract plus extensive address/IRQ map.
- **Key symbols/config:** `FslIMX6State`, numerous `FSL_IMX6_*_ADDR/SIZE/IRQ`, peripheral count macros.
- **Dependencies/integration:** Combines A9 MPCore, CCM/SRC/SNVS, USB PHY+controllers, SDHC, SPI, GPIO/I2C/UART, FEC, PCIe host, OCRAM/ROM/CAAM.
- **Risks/study notes:** Massive map breadth; easy mismatch between declared constants and realized devices; PCIe MSI via OR gate is a routing hotspot.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx6ul.h`
- **Purpose:** i.MX6UL SoC definitions with enum-based config, memory map, and IRQ map.
- **Key symbols/config:** `FslIMX6ULState`, `FslIMX6ULConfiguration`, `FslIMX6ULMemoryMap`, `FslIMX6ULIRQs`.
- **Dependencies/integration:** Single-core A7 MPCore wrapper + broad peripheral set (ETH/USB/SDHC/SPI/I2C/UART/GPIO/GPT/EPIT/WDT/LCDIF).
- **Risks/study notes:** Mixed explicit/implicit sizes in map; ensure enum constants match actual device instantiation counts.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx7.h`
- **Purpose:** i.MX7 SoC state/config + large enum memory map/IRQ definitions.
- **Key symbols/config:** `FslIMX7State`, configuration enum, memory map enum, `FslIMX7IRQs` and `FSL_IMX7_ENET_IRQ(i,n)` macro.
- **Dependencies/integration:** Dual A7, GPCv2, CCM/analog/SNVS/SRC/GPR, PCIe, USB, ENET, SDHC, UART/I2C/SPI/GPIO/GPT/WDT.
- **Risks/study notes:** Comments flag documented-vs-observed UART2 address discrepancy; model correctness depends on Linux DT reality, not some manuals.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx8mm.h`
- **Purpose:** i.MX8M Mini SoC declaration with memory-region and IRQ enums.
- **Key symbols/config:** `FslImx8mmState`, `FSL_IMX8MM_RAM_*`, configuration enum, `FslImx8mmMemoryRegions`, `FslImx8mmIrqs`.
- **Dependencies/integration:** Quad A53 + GICv3 + modern peripherals (DWC3 USB, PCIe+PHY, CCM/analog, SNVS, ENET, SDHC, SPI/I2C/UART/GPIO/GPT/WDT).
- **Risks/study notes:** Header includes likely typo-like IRQ symbol reuse (`FSL_IMX6_ENET1_MAC_1588_IRQ`), worth cross-checking in implementation.

## `sources/virtualization-containers/qemu/include/hw/arm/fsl-imx8mp.h`
- **Purpose:** i.MX8M Plus SoC declaration with expanded region and IRQ sets.
- **Key symbols/config:** `FslImx8mpState`, RAM max 8GiB, large `FslImx8mpMemoryRegions`, `FslImx8mpIrqs`.
- **Dependencies/integration:** Similar 8M family core with extra I2C and many multimedia/NPU/audio region identifiers.
- **Risks/study notes:** Enum includes many currently non-core blocks; coverage may be partial despite address constants being present.

## `sources/virtualization-containers/qemu/include/hw/arm/linux-boot-if.h`
- **Purpose:** Interface class for devices that need Linux-direct-boot-specific reset/config behavior.
- **Key symbols/config:** `TYPE_ARM_LINUX_BOOT_IF`, `ARMLinuxBootIfClass::arm_linux_init(obj, secure_boot)`.
- **Dependencies/integration:** Invoked post-machine-construction pre-first-reset for firmware-less boot shaping.
- **Risks/study notes:** Device state diverges from hardware reset intentionally; must avoid affecting non-direct-boot flows.

## `sources/virtualization-containers/qemu/include/hw/arm/machines-qom.h`
- **Purpose:** Macros and interface arrays for ARM/AArch64 machine type registration.
- **Key symbols/config:** `TYPE_TARGET_ARM_MACHINE`, `TYPE_TARGET_AARCH64_MACHINE`, interface arrays, `DEFINE_MACHINE_ARM/AARCH64`.
- **Dependencies/integration:** Governs binary visibility (`qemu-system-arm` vs `qemu-system-aarch64`) of machine types.
- **Risks/study notes:** Wrong macro choice changes machine availability surface unexpectedly.

## `sources/virtualization-containers/qemu/include/hw/arm/max78000_soc.h`
- **Purpose:** MAX78000 Cortex-M SoC model declaration.
- **Key symbols/config:** `TYPE_MAX78000_SOC`, flash/SRAM base+size constants, `MAX78000_NUM_ICC`, `MAX78000_NUM_UART`, `MAX78000State`.
- **Dependencies/integration:** Built atop `ARMv7MState`; includes GCR, ICC, UART, TRNG, AES and a system clock.
- **Risks/study notes:** Comment notes second ICC for RISC path; only one cache path likely meaningful for ARM core emulation.

## `sources/virtualization-containers/qemu/include/hw/arm/msf2-soc.h`
- **Purpose:** SmartFusion2 SoC aggregate declaration.
- **Key symbols/config:** `TYPE_MSF2_SOC`, SPI/UART/timer counts, part and memory size properties, clock dividers.
- **Dependencies/integration:** `ARMv7MState` + sysreg/timer/SPI/EMAC + NVM/SRAM alias regions.
- **Risks/study notes:** `part_name/envm_size/esram_size` suggest configurable SKU behavior; validate memory sizing paths.

## `sources/virtualization-containers/qemu/include/hw/arm/npcm7xx.h`
- **Purpose:** NPCM7xx machine+SoC declarations and boot helper.
- **Key symbols/config:** DRAM layout, SMP boot “magic” addresses, `NPCM7xxMachine` fan splitters, `NPCM7xxState`, class fields (`disabled_modules`, `num_cpus`), `npcm7xx_load_kernel()`.
- **Dependencies/integration:** A9 MPCore-based BMC SoC with timer/ADC/PWM/MFT/OTP/MC/RNG/GPIO/SMBus/USB/FIU/EMC/GMAC/SDHCI/PSPI.
- **Risks/study notes:** Boot code relies on hardcoded ROM/SCRPAD addresses; class-level module disable mask can create derivative-specific feature gaps.

## `sources/virtualization-containers/qemu/include/hw/arm/npcm8xx.h`
- **Purpose:** NPCM8xx family equivalent with larger CPU/peripheral scale and GIC.
- **Key symbols/config:** `NPCM8XX_MAX_NUM_CPUS=4`, boot address constants, `NPCM8xxMachine/State/Class`, `npcm8xx_load_kernel()`.
- **Dependencies/integration:** Uses `CPUClusterState` + `GICState`; expands SMBus/FIU/GMAC/USB counts and includes PCS.
- **Risks/study notes:** Similar boot “magic address” dependency as 7xx; more buses/devices increase IRQ/mapping complexity.

## `sources/virtualization-containers/qemu/include/hw/arm/nrf51.h`
- **Purpose:** Common nRF51 addressing/constants for peripheral models.
- **Key symbols/config:** Flash/SRAM/FICR/UICR/MMIO bases, peripheral bases, page size, trigger/event constants.
- **Dependencies/integration:** Shared by nRF51 device models and SoC container.
- **Risks/study notes:** Pure constants file; correctness depends on alignment with nRF51 variant datasheets.

## `sources/virtualization-containers/qemu/include/hw/arm/nrf51_soc.h`
- **Purpose:** nRF51 SoC aggregate model declaration.
- **Key symbols/config:** `TYPE_NRF51_SOC`, `NRF51State`, `NRF51_NUM_TIMERS=3`, configurable `sram_size/flash_size`.
- **Dependencies/integration:** `ARMv7MState` + UART/RNG/NVM/GPIO/timers; builds memory container and board memory overlay.
- **Risks/study notes:** Dynamic SRAM/flash sizes imply multiple SKUs; verify alias/container mapping for each size.

## `sources/virtualization-containers/qemu/include/hw/arm/omap.h`
- **Purpose:** Large legacy OMAP1 framework header exposing SoC constants, IRQ numbers, DMA/clock APIs, and state structures.
- **Key symbols/config:** Extensive `OMAP_INT_*`, DMA request enums, `omap_mpu_state_s`, helper APIs for clock/intc/i2c/gpio/mmc/lcd/dma/uart.
- **Dependencies/integration:** Cross-module integration contract for old OMAP emulation subsystem.
- **Risks/study notes:** Highly stateful legacy API with many raw pointers/function hooks; refactors are high-risk without broad runtime coverage.

## `sources/virtualization-containers/qemu/include/hw/arm/raspberrypi-fw-defs.h`
- **Purpose:** Raspberry Pi mailbox firmware property/tag IDs and related helper structs.
- **Key symbols/config:** `rpi_firmware_property_tag` enum (very broad tag set), clock ID enum, tag header/request structs.
- **Dependencies/integration:** Used by mailbox/property-channel emulation and firmware-facing guest protocols.
- **Risks/study notes:** Protocol IDs are ABI; incomplete or wrong tag handling breaks guest firmware/kernel initialization paths.

## `sources/virtualization-containers/qemu/include/hw/arm/raspi_platform.h`
- **Purpose:** Raspberry Pi platform/machine-level constants, board helpers, and common machine state.
- **Key symbols/config:** `MACH_TYPE_BCM2708`, `RaspiBaseMachineState/Class`, offset/interrupt constant tables, firmware default clock rates, common init helpers.
- **Dependencies/integration:** Connects board revision selection to SoC type, RAM size, ARM boot info setup.
- **Risks/study notes:** Huge constant table must align with peripheral model offsets; board revision mapping correctness is fundamental.

## `sources/virtualization-containers/qemu/include/hw/arm/smmu-common.h`
- **Purpose:** Shared ARM SMMU framework types and APIs (translation config, PTW, IOTLB, PCI stream mapping).
- **Key symbols/config:** `SMMUState`, `SMMUTransCfg`, `SMMUTLBEntry`, `SMMUPTWEventInfo`, stage enums, IOTLB invalidate APIs, SID helpers.
- **Dependencies/integration:** Base used by concrete SMMU versions; ties into PCI/IOMMU memory regions and address spaces.
- **Risks/study notes:** Translation correctness/security-critical; ASID/VMID/tg/level keying and invalidation APIs are major correctness surfaces.

## `sources/virtualization-containers/qemu/include/hw/arm/smmuv3-common.h`
- **Purpose:** SMMUv3 register field definitions, STE/CD layouts, accessor/setter macros, command enum.
- **Key symbols/config:** `STE/CD` structs/macros, `REG32/FIELD` register maps (`IDR*`, `CR*`, queues), `SMMUCommandType`.
- **Dependencies/integration:** Consumed by SMMUv3 implementation for decode/encode of hardware tables and MMIO behavior.
- **Risks/study notes:** Bitfield macro accuracy is critical; subtle shifts/masks errors cause silent translation bugs.

## `sources/virtualization-containers/qemu/include/hw/arm/smmuv3.h`
- **Purpose:** Concrete SMMUv3 device state/class declaration on top of common SMMU base.
- **Key symbols/config:** `SMMUv3State` registers/queues/IRQs, `SMMUQueue`, runtime options (`ats`, `ril`, `oas`, `ssidsize`), `smmuv3_ats_enabled()`.
- **Dependencies/integration:** Extends `SMMUState`; integrates with QAPI option enums and optional accelerator backend.
- **Risks/study notes:** Migration blocker + accel path suggests feature compatibility constraints; queue synchronization and mutex correctness are key.

## `sources/virtualization-containers/qemu/include/hw/arm/soc_dma.h`
- **Purpose:** Generic on-chip DMA framework interfaces for SoC-specific DMA engines.
- **Key symbols/config:** `soc_dma_s`, `soc_dma_ch_s`, transfer/io callback typedefs, access/port enums, setup/update/request APIs.
- **Dependencies/integration:** Utility layer used by SoC DMA models (not ARM-only conceptually, but in ARM tree).
- **Risks/study notes:** Caller must invoke `soc_dma_ch_update()` after mutating channel fields; missing update leads to stale transfer mapping.

## `sources/virtualization-containers/qemu/include/hw/arm/stm32f100_soc.h`
- **Purpose:** STM32F100 SoC container declaration.
- **Key symbols/config:** USART/SPI counts, flash/SRAM constants, `STM32F100State` with `ARMv7MState`, clock handles.
- **Dependencies/integration:** Integrates STM32F2xx USART/SPI models for a Cortex-M3 style board.
- **Risks/study notes:** Small SRAM footprint and flash aliasing are common firmware mapping sensitivities.

## `sources/virtualization-containers/qemu/include/hw/arm/stm32f205_soc.h`
- **Purpose:** STM32F205 SoC declaration with timers/ADC and IRQ OR-gate aggregation.
- **Key symbols/config:** Peripheral count macros, flash/SRAM constants, `STM32F205State`, `OrIRQState adc_irqs`.
- **Dependencies/integration:** `ARMv7MState` + syscfg/usart/timer/adc/spi + clocks/memory.
- **Risks/study notes:** ADC combined IRQ behavior must match STM32 expectations or drivers may mis-handle interrupts.

## `sources/virtualization-containers/qemu/include/hw/arm/stm32f405_soc.h`
- **Purpose:** STM32F405 SoC declaration with RCC/SYSCFG/EXTI integration.
- **Key symbols/config:** Adds `CCM` memory region constants, larger peripheral counts, `STM32F405State`.
- **Dependencies/integration:** Combines `ARMv7M` with RCC/EXTI paths and multiple USART/TIMER/ADC/SPI devices.
- **Risks/study notes:** EXTI + OR-gated ADC IRQ routing can be error-prone; includes both SRAM and CCM RAM windows.

## `sources/virtualization-containers/qemu/include/hw/arm/stm32l4x5_soc.h`
- **Purpose:** STM32L4x5 family SoC declarations with class-based flash-size variants.
- **Key symbols/config:** base and subtype type names (`xc/xe/xg`), `Stm32l4x5SocState/Class`, `NUM_EXTI_OR_GATES`, USART/UART counts.
- **Dependencies/integration:** Uses ARMv7M + L4-specific RCC/SYSCFG/EXTI/GPIO/USART models and dual SRAM + flash aliasing.
- **Risks/study notes:** Variant-specific `flash_size` in class is central; wrong subtype maps break firmware layout assumptions.

## `sources/virtualization-containers/qemu/include/hw/arm/virt.h`
- **Purpose:** Core declarations for the `virt` ARM/AArch64 virtual machine.
- **Key symbols/config:** memmap index enums, machine state/class flags, IOMMU/GIC/MSI option enums, helper APIs (`virt_acpi_setup`, cache helpers), redistributor capacity helpers.
- **Dependencies/integration:** Central orchestrator of ARM generic platform: boot, GIC, PCIe, ACPI/DT, SMMU/virtio-iommu, CXL, secure memory, firmware devices.
- **Risks/study notes:** Many versioned compatibility flags (`no_*`) encode migration ABI; property interactions (highmem, GIC version, ITS, ACPI, iommu) are complex and regression-prone.

## `sources/virtualization-containers/qemu/include/hw/arm/xlnx-versal-version.h`
- **Purpose:** Minimal enum for Versal generation selection.
- **Key symbols/config:** `VersalVersion` with `VERSAL` and `VERSAL2`.
- **Dependencies/integration:** Used by Versal class to select type/capabilities.
- **Risks/study notes:** Simple but ABI-relevant for machine/type branching.

## `sources/virtualization-containers/qemu/include/hw/arm/xlnx-versal.h`
- **Purpose:** Base Versal/Versal2 SoC model API and state.
- **Key symbols/config:** `TYPE_XLNX_VERSAL_BASE`, concrete type strings, `Versal`/`VersalClass`, helper APIs for FDT memory nodes, boot CPU, SD/eFuse/bbram/OSPI hookups, reserved IRQ/MMIO helpers.
- **Dependencies/integration:** SysBus SoC wrapper with configurable DDR/canbus/FDT; class carries version.
- **Risks/study notes:** `versal_set_fdt()` requires unrealized device (assert); version-dependent helper behavior should be validated across both generations.

## `sources/virtualization-containers/qemu/include/hw/arm/xlnx-zynqmp.h`
- **Purpose:** Xilinx ZynqMP SoC full aggregate declaration.
- **Key symbols/config:** extensive count/size constants, `XlnxZynqMPState` with APU/RPU clusters, dual GICs, OCM banks, rich peripheral set, boot CPU selection fields, `secure`/`virt` booleans.
- **Dependencies/integration:** Integrates GEM/UART/CAN/AHCI/SDHCI/SPI/QSPI/DP/DMA/IPI/RTC/TTC/USB/eFuse/bbram and IRQ routing helpers (`OrIRQ`, `SplitIRQ`).
- **Risks/study notes:** GIC aliasing scheme (under-decoded 64K windows) is subtle; boot CPU string-to-pointer selection and secure/virt mode combinations are key bring-up risk points.

