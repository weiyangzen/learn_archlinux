# Research: sources/virtualization-containers/qemu/hw/arm/olimex-stm32-h405.c

Source group: `group-036216-30c9680c23ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/arm/npcm7xx.c`
- **Purpose:** Implements the NPCM7xx SoC device model (CPU complex + peripheral topology + memory map + boot glue) for QEMU.
- **Important symbols/config:** MMIO/ROM/SRAM base macros (`NPCM7XX_*_BA`), IRQ enum `NPCM7xxInterrupt`, per-device address tables (`npcm7xx_*_addr`), FIU/GPIO reset descriptor tables, boot fixup constants (`NPCM7XX_PLLCON1_FIXUP_VAL`, `NPCM7XX_CLKSEL_FIXUP_VAL`), `npcm7xx_binfo`.
- **Dependencies:** QOM/sysbus framework, ARM boot loader helpers, NPCM subdevices (`TYPE_NPCM7XX_*`, `TYPE_NPCM_GMAC`, `TYPE_NPCM_PSPI`, etc.), serial core, NIC config helpers, OTP/fuse writer.
- **Integration role:** Consumed by board files via `TYPE_NPCM730`/`TYPE_NPCM750`; boards link DRAM (`dram-mr`), set straps, then call `npcm7xx_load_kernel`.
- **Risks/limitations:** Heavy reliance on hardcoded MMIO/IRQ ordering; many `create_unimplemented_device()` regions; boot stubs and watchdog/GPIO wiring must stay aligned with kernel expectations.
- **Study notes:** Read `npcm7xx_realize()` top-to-bottom; it is the authoritative integration contract for clocks, IRQ indices, and peripheral instantiation order.

### `sources/virtualization-containers/qemu/hw/arm/npcm7xx_boards.c`
- **Purpose:** Defines machine types using NPCM7xx SoCs (EVB + Quanta/Kudo/Mori BMC variants).
- **Important symbols/config:** Strap presets (`NPCM7XX_POWER_ON_STRAPS_DEFAULT` and board overrides), default boot ROM name, per-board init flows (`*_init`), fan split mapping helpers, I2C population helpers.
- **Dependencies:** NPCM7xx SoC object, FIU SPI flash devices, SDHCI/SD card path, I2C mux/eeprom/temp-sensor devices.
- **Integration role:** Board layer binds real-world SKU wiring (flash model, I2C devices, fan topology, RAM defaults) on top of generic SoC.
- **Risks/limitations:** Several boards have partial I2C modeling (`TODO` comments); boot ROM required unless kernel provided; some behavior depends on legacy drive indices (`IF_MTD`, `IF_SD`).
- **Study notes:** Compare `npcm750_evb_init`, `quanta_gsj_init`, `kudo_bmc_init` to see board-delta pattern (same SoC lifecycle, different peripheral attachments).

### `sources/virtualization-containers/qemu/hw/arm/npcm8xx.c`
- **Purpose:** Implements NPCM8xx SoC model (A35-based, larger peripheral set) including boot/IRQ/memory integration.
- **Important symbols/config:** `NPCM8XX_*` MMIO/IRQ macros, larger IRQ space (`NPCM8XX_NUM_IRQ`), GIC distributor/CPU-if base, arrays for 7 UARTs/27 SMBus/3 FIUs/4 GMAC/dual USB host, `npcm8xx_binfo`.
- **Dependencies:** ARM GIC device, CPU cluster object, reused NPCM7xx peripheral models (timer/gpio/smbus/fiu/pwm/mft/rng/adc/mc), ARM boot loader.
- **Integration role:** SoC core used by NPCM8xx board file; exposes `dram-mr`, power-on straps alias, kernel loader hook.
- **Risks/limitations:** Large unimplemented MMIO surface; correctness depends on strict IRQ registration order comments; mixed security choices (`has-security-extensions` true on GIC while CPUs set `has_el3=false`) can surprise firmware/kernel assumptions.
- **Study notes:** Focus on differences from `npcm7xx.c`: CPU/GIC wiring, expanded SMBus/USB/GMAC/FIU topology, and AArch64 boot assumptions.

### `sources/virtualization-containers/qemu/hw/arm/npcm8xx_boards.c`
- **Purpose:** Defines NPCM8xx board machine(s), currently `npcm845-evb`.
- **Important symbols/config:** `NPCM845_EVB_POWER_ON_STRAPS`, default boot ROM, board init (`npcm845_evb_init`), fan splitter setup for 3 PWM modules.
- **Dependencies:** NPCM8xx SoC object, SPI flash, I2C temp sensor, ARM machine class/QOM.
- **Integration role:** Minimal board composition layer: create SoC, attach DRAM/flash, small I2C/fan topology, then kernel load.
- **Risks/limitations:** Very sparse board peripheral population; boot ROM load path uses RAM region directly (`load_image_mr(..., machine->ram)`) rather than SoC iROM mapping, so boot expectations must match.
- **Study notes:** Good reference for “small board wrapper” pattern around a complex SoC model.

### `sources/virtualization-containers/qemu/hw/arm/nrf51_soc.c`
- **Purpose:** Models Nordic nRF51 SoC integration (Cortex-M0 + SRAM/flash-backed NVM + basic peripherals).
- **Important symbols/config:** NRF51822 default memory sizes, fixed HCLK (`16MHz`), `BASE_TO_IRQ` mapping, required `memory` link property, optional `sram-size`/`flash-size` properties.
- **Dependencies:** `TYPE_ARMV7M`, NRF51 UART/RNG/NVM/GPIO/TIMER device models, QEMU clock framework.
- **Integration role:** Acts as SoC container expected by nRF51 board code; provides GPIO passthrough and on-chip memory/peripheral map.
- **Risks/limitations:** Clock block is stubbed (logs unimplemented); comment notes systick mismatch vs real hardware; many peripherals remain unimplemented placeholders.
- **Study notes:** `nrf51_soc_realize()` is concise and clear for how Cortex-M SoC wrappers wire fixed clocks and memory overlays.

### `sources/virtualization-containers/qemu/hw/arm/olimex-stm32-h405.c`
- **Purpose:** Board definition for Olimex STM32-H405 using `stm32f405_soc`.
- **Important symbols/config:** Fixed SYSCLK (`168MHz`), machine type `olimex-stm32-h405`, Cortex-M4 CPU validation.
- **Dependencies:** STM32F405 SoC model, QEMU clock API, ARMv7-M kernel loader.
- **Integration role:** Thin board wrapper: create fixed-frequency clock, realize SoC, load kernel into flash region.
- **Risks/limitations:** No firmware/flash media workflow beyond kernel load; RAM size is implicitly inside SoC (`default_ram_size = 0`).
- **Study notes:** Useful “minimal machine” example for Cortex-M boards.

### `sources/virtualization-containers/qemu/hw/arm/omap1.c`
- **Purpose:** Large, monolithic emulation of OMAP1-class SoC internals and OMAP310 integration.
- **Important symbols/config:** Numerous subsystem structs and MMIO ops (MPU timers, watchdog, 32k timer, ULPD PM, pinmux, clock/reset blocks, MPUIO, uWire, RTC, McBSP, LPG/PWL/PWT, DMA wiring), reset orchestration via `omap1_mpu_reset`, full bring-up in `omap310_mpu_init`.
- **Dependencies:** OMAP clock tree helpers (`omap_clk_*`), OMAP DMA, UART/LCDC/MMC/I2C/GPIO/intc models, generic QEMU timers/IRQs/memory regions.
- **Integration role:** Core SoC implementation used by higher-level machine files (for example SX1); exports initialized peripheral graph and CPU.
- **Risks/limitations:** Many `XXX`/`TODO`/`LOG_UNIMP` paths and behavioral approximations; correctness is sensitive to legacy register semantics and timing hacks; code size/age increases maintenance risk.
- **Study notes:** Treat as subsystem library in one file; trace from `omap310_mpu_init()` into helper `*_init()` functions, then inspect paired `*_read/write/reset` blocks.

### `sources/virtualization-containers/qemu/hw/arm/omap_sx1.c`
- **Purpose:** Machine definitions for Siemens SX1 (OMAP310) variants v1/v2.
- **Important symbols/config:** Fixed SDRAM (`32MiB`), flash geometries (16/8/32MiB), board boot info (`board_id=0x265`), version-dependent flash mapping.
- **Dependencies:** OMAP310 SoC init (`omap310_mpu_init`), CFI pflash, SD autoplug path, ARM loader.
- **Integration role:** Board layer that maps external chip selects/flash and enforces historical memory layout around OMAP core.
- **Risks/limitations:** Strict RAM-size check; requires kernel or flash image; static CS register emulation is simplistic (read-only constants).
- **Study notes:** Good companion to `omap1.c` for seeing how legacy phone boards consume the OMAP core.

### `sources/virtualization-containers/qemu/hw/arm/orangepi.c`
- **Purpose:** Machine model for Orange Pi PC based on Allwinner H3.
- **Important symbols/config:** Fixed RAM (`1GiB`) and no-BIOS policy, SID default UUID handling, EMAC PHY address, timer input clocks, SD auto-attachment, bootrom fallback when kernel absent.
- **Dependencies:** `TYPE_AW_H3` SoC, SD card/block backend plumbing, Allwinner bootrom helper, ARM boot loader.
- **Integration role:** Board-level validation + SoC property setup + boot path selection.
- **Risks/limitations:** Hard fail on non-1GiB configs; relies on default SID when unset; limited firmware path (explicitly forbids `-bios`).
- **Study notes:** Clear example of SoC-property driven board initialization before `qdev_realize`.

### `sources/virtualization-containers/qemu/hw/arm/raspi.c`
- **Purpose:** Common Raspberry Pi machine infrastructure for Pi 0/1/2/3 families.
- **Important symbols/config:** Revision-code bitfield decoding (`REV_CODE` fields), board-rev to SoC/cores/RAM mapping, SMP boot stubs (`write_smpboot`, `write_smpboot64`), firmware-vs-kernel boot logic, base machine init (`raspi_base_machine_init`).
- **Dependencies:** BCM283x SoC models, ARM boot helpers, DT/firmware loader path, SD bus/card path.
- **Integration role:** Centralizes shared RPi logic; concrete machine types set `board_rev` and architecture interface only.
- **Risks/limitations:** Assumes “new style” board revision codes; boot flow is sensitive to low-memory stub addresses; includes a memory-overlap workaround pending better CPU address space support.
- **Study notes:** Start from `raspi_machine_class_common_init()` and `raspi_base_machine_init()` to understand all derived machine behavior.

### `sources/virtualization-containers/qemu/hw/arm/raspi4b.c`
- **Purpose:** Raspberry Pi 4B machine specialization on top of raspi base framework.
- **Important symbols/config:** DTB post-processing (`raspi4_modify_dtb`), dynamic extra `/memory@...` node creation for RAM above `UPPER_RAM_BASE`, board-rev defaults differing by host word size.
- **Dependencies:** BCM2838 SoC, libfdt helpers, raspi base machine classes/functions.
- **Integration role:** Overrides base boot data (`modify_dtb`, `board_id`) and then reuses common Raspi bring-up.
- **Risks/limitations:** Disables several devices by DT node nop until emulation exists; host-32bit vs host-64bit default board rev changes default RAM profile/testing surface.
- **Study notes:** Key file for understanding why raspi4 dtb visible hardware differs from upstream Linux DT expectations in QEMU.

