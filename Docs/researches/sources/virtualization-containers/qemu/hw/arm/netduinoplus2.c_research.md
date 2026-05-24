# Research: sources/virtualization-containers/qemu/hw/arm/netduinoplus2.c

Source group: `group-036215-7957eda78586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/arm/integratorcp.c`
- **Purpose**: Full board model for ARM Integrator/CP (`integratorcp`) plus local device models (core module regs, PIC, control regs).
- **Important symbols/config**: `IntegratorCMState`, `icp_pic_state`, `ICPCtrlRegsState`; machine init `integratorcp_init`; boot config `integrator_binfo`; migration via `vmstate_*`.
- **Dependencies**: ARM CPU QOM, sysbus/MMIO, PL011/PL050/PL181/PL110/PL041/PL031/PIT, SMC91C111 NIC, SD card plumbing, QEMU clock/reset APIs.
- **Integration role**: Central legacy ARM926 board wiring file; exposes machine type and internal helper devices not reused elsewhere.
- **Risks/gaps**: Many `LOG_UNIMP` paths (voltage control, CM IRQ/FIQ via core module); comments note missing EL3/system behaviors; `integrator_spd` is static mutable global; some timing/state nuances (e.g., ref counter offset handling) are approximate.
- **Study notes**: Trace from `integratorcp_init()` outward; then inspect control-flow for memory remap (`CM_CTRL`) and IRQ flow (PIC vs core-module soft IRQ paths).

### `sources/virtualization-containers/qemu/hw/arm/kzm.c`
- **Purpose**: Machine model for KZM-ARM11-01 baseboard using i.MX31 SoC.
- **Important symbols/config**: `IMX31KZM`, `kzm_init`, `kzm_binfo`; RAM upper bound check against `FSL_IMX31_SDRAM{0,1}`.
- **Dependencies**: `fsl-imx31` SoC model, optional `lan9118`, optional FPGA UART via `serial_mm_init`, ARM kernel loader.
- **Integration role**: Thin board wrapper around SoC with memory alias completion and peripheral add-ons.
- **Risks/gaps**: Large parts of board map intentionally ignored; alias setup uses single `ram_alias` object (works for current split, but worth validating for corner sizes); boot skipped under qtest.
- **Study notes**: Validate RAM fragmentation logic loop and alias offsets first; then IRQ line 52 sharing (LAN + touchscreen UART).

### `sources/virtualization-containers/qemu/hw/arm/max78000_soc.c`
- **Purpose**: SoC-level model for MAX78000, including CPU subsystem and selected peripherals.
- **Important symbols/config**: `max78000_soc_initfn`, `max78000_soc_realize`; arrays `max78000_icc_addr`, `max78000_uart_addr`, `max78000_uart_irq`; hardcoded `num-irq=120`.
- **Dependencies**: `ARMV7M`, GCR/ICC/UART/TRNG/AES device types, clock input (`sysclk`) must be board-wired, unimplemented-device stubs.
- **Integration role**: Core compositional node consumed by board model (`max78000fthr.c`); defines memory map skeleton.
- **Risks/gaps**: Very large unimplemented surface; IRQ count chosen from conflicting docs (“120 vs 104”); failure handling around repeated property-link operations is minimal.
- **Study notes**: Start by mapping realized vs unimplemented blocks; then inspect GCR links (`uart*`, `trng`, `aes`, `sram`) to understand reset/clock gating expectations.

### `sources/virtualization-containers/qemu/hw/arm/max78000fthr.c`
- **Purpose**: Board wrapper for MAX78000FTHR evaluation board.
- **Important symbols/config**: fixed `SYSCLK_FRQ=60MHz`; machine init `max78000_init`; `armv7m_load_kernel(..., 0x0, FLASH_SIZE)`.
- **Dependencies**: `TYPE_MAX78000_SOC`, QEMU clock framework, ARM M-profile boot helper.
- **Integration role**: Minimal glue layer that instantiates SoC and feeds required clock.
- **Risks/gaps**: Board description mentions unimplemented RISC-V; no board-level peripheral additions beyond SoC baseline.
- **Study notes**: Pair with `max78000_soc.c`; board is mostly clock + boot policy.

### `sources/virtualization-containers/qemu/hw/arm/mcimx6ul-evk.c`
- **Purpose**: i.MX6UL EVK machine model.
- **Important symbols/config**: `mcimx6ul_evk_init`; RAM limit `FSL_IMX6UL_MMDC_SIZE`; PSCI via `QEMU_PSCI_CONDUIT_SMC`; FEC PHY properties set before realize.
- **Dependencies**: `fsl-imx6ul` SoC, SD bus/card creation (`usdhc[]`), ARM boot helper, qtest guard.
- **Integration role**: Board policy/parameterization layer around SoC.
- **Risks/gaps**: Partial board emulation; always creates SD card devices (possibly empty backend) which can affect guest probing behavior.
- **Study notes**: Verify PHY property meanings in SoC model and interaction with guest DT expectations.

### `sources/virtualization-containers/qemu/hw/arm/mcimx7d-sabre.c`
- **Purpose**: i.MX7D SABRE board machine model.
- **Important symbols/config**: `mcimx7d_sabre_init`; RAM limit `FSL_IMX7_MMDC_SIZE`; boot on CPU0; `fec2-phy-connected=false`.
- **Dependencies**: `fsl-imx7` SoC, USDHC/SD wiring, ARM boot helper, qtest guard.
- **Integration role**: Dual-core A7 board front-end with light policy overrides.
- **Risks/gaps**: Partial platform coverage; SD card auto-plug semantics may diverge from specific hardware setups.
- **Study notes**: Compare with `mcimx6ul-evk.c` for common pattern and SoC-specific deltas.

### `sources/virtualization-containers/qemu/hw/arm/meson.build`
- **Purpose**: Build graph registration for ARM hw sources under feature flags.
- **Important symbols/config**: `arm_ss`, `arm_common_ss`, many `CONFIG_*` conditionals; includes this work item’s files (`integratorcp.c`, `kzm.c`, `max78000_soc.c`, `max78000fthr.c`, `mcimx*`, `mps2*`, `mps3r.c`, `msf2-*`, `musca.c`, `musicpal.c`, `netduino*`).
- **Dependencies**: Meson feature config pipeline, target filters (e.g., `TARGET_AARCH64`).
- **Integration role**: Determines compilation/availability of machine types.
- **Risks/gaps**: Mis-set `CONFIG_*` silently drops machines; split between `arm_ss` and `arm_common_ss` matters for linkage scope.
- **Study notes**: Cross-check machine type exposure against Kconfig/meson options when debugging “machine not found”.

### `sources/virtualization-containers/qemu/hw/arm/microbit.c`
- **Purpose**: BBC micro:bit machine model on nRF51.
- **Important symbols/config**: `MicrobitMachineState`, `microbit_init`; nRF51 serial0 chardev hookup; TWI overlap hack at `NRF51_TWI_BASE`.
- **Dependencies**: `nrf51_soc`, `microbit_i2c` stub device, ARMv7-M kernel loader.
- **Integration role**: Board-specific composition with temporary I2C workaround.
- **Risks/gaps**: Explicit hack overlays SoC region; can mask future proper TWI controller behavior or conflict with more complete models.
- **Study notes**: Track TODO path: remove overlap once nRF51 TWI + onboard sensor models exist.

### `sources/virtualization-containers/qemu/hw/arm/mps2-tz.c`
- **Purpose**: TrustZone-aware MPS2/MPS3 FPGA-image machines (`mps2-an505`, `mps2-an521`, `mps3-an524`, `mps3-an547`).
- **Important symbols/config**: class/state `MPS2TZMachineClass/State`; declarative `RAMInfo`, `PPCInfo`, per-image tables; `remap` property (AN524); IDAU hook `mps2_tz_idau_check`.
- **Dependencies**: ARMSSE (`IoTKit/SSE200/SSE300`), TZPPC/TZMPC/TZMSC, SplitIRQ/OrIRQ, CMSDK UART/timers, PL022, I2C, PL031, LAN9118, many unimplemented stubs.
- **Integration role**: Major secure-platform orchestration file mapping security controllers, RAM topology, IRQ fanout, and per-image peripheral layout.
- **Risks/gaps**: High complexity and many model gaps; remap logic only for AN524; substantial address-map correctness burden in static tables.
- **Study notes**: Read in layers: (1) RAM/remap helpers, (2) `make_*` device constructors, (3) `ppcs[]` tables, (4) per-machine class init constants.

### `sources/virtualization-containers/qemu/hw/arm/mps2.c`
- **Purpose**: Non-TrustZone MPS2 FPGA-image machines (`an385/an386/an500/an511`).
- **Important symbols/config**: `MPS2MachineClass/State`; variant-specific RAM topology and IRQ counts; fixed clocks (`SYSCLK`, `REFCLK`).
- **Dependencies**: `ARMV7M`, CMSDK UART/timers/watchdog, PL022, I2C, LAN9118, SCC/FPGAIO, many unimplemented ranges.
- **Integration role**: Baseline Cortex-M prototyping board family model.
- **Risks/gaps**: Heavy use of placeholder regions; assumptions around RAM mirrors and boot-control simplifications; strict fixed RAM-size requirement.
- **Study notes**: Compare variant switches in `mps2_common_init()` to class init fields for fastest mental model of an385/an386/an500/an511 differences.

### `sources/virtualization-containers/qemu/hw/arm/mps3r.c`
- **Purpose**: MPS3 Cortex-R FPGA-image machine (`mps3-an536`).
- **Important symbols/config**: `MPS3RMachineClass/State`; `an536_raminfo`; per-CPU memory containers; GICv3 creation and timer/PPI routing; custom secondary boot hooks.
- **Dependencies**: ARM CPU objects (R52), GICv3, CMSDK UART/watchdog/dualtimer, I2C/SPI/RTC/SCC/FPGAIO, LAN9118.
- **Integration role**: R-profile counterpart to MPS2/MPS2-TZ models with explicit multi-CPU and interrupt architecture setup.
- **Risks/gaps**: SMP behavior intentionally constrained (secondary often powered off for direct kernel boot); multiple devices unimplemented; atomic-op caveat from hardware reflected only partially.
- **Study notes**: Focus on `create_gic()` and CPU-private memory aliasing, then boot policy (`mps3r_write_secondary_boot`).

### `sources/virtualization-containers/qemu/hw/arm/msf2-soc.c`
- **Purpose**: SmartFusion2 SoC model (Cortex-M3 + selected peripherals).
- **Important symbols/config**: `MSF2State` init/realize; clock inputs `m3clk` (required) and internal `refclk`; eNVM alias at address 0; configurable `eNVM-size`, `eSRAM-size`, `apb0div`, `apb1div`.
- **Dependencies**: ARMV7M, MSS timer/sysreg/spi/emac device models, serial-mm UARTs, NIC config, unimplemented stubs.
- **Integration role**: Reusable SoC component consumed by board models (`msf2-som.c`).
- **Risks/gaps**: SYSTICK divisor fixed approximation (/32); many peripherals stubbed; UART MMIO only created when corresponding chardev exists.
- **Study notes**: Check clock propagation (`m3clk -> refclk`) and APB divisor usage to validate guest timer behavior.

### `sources/virtualization-containers/qemu/hw/arm/msf2-som.c`
- **Purpose**: Emcraft SmartFusion2 SOM starter kit board (`emcraft-sf2`).
- **Important symbols/config**: DDR map at `0xA0000000` (64MiB), SoC part `M2S010`, fixed `m3clk=142MHz`, SPI flash on `spi0`.
- **Dependencies**: `TYPE_MSF2_SOC`, SPI flash device `s25sl12801`, optional MTD backend, ARMv7-M boot helper.
- **Integration role**: Concrete board configuration/profile on top of generic MSF2 SoC.
- **Risks/gaps**: Board model is minimal; flash behavior depends on attached image and SPI controller details.
- **Study notes**: Follow SPI attachment path (`spi0` child bus + CS GPIO wiring) for storage boot/debug issues.

### `sources/virtualization-containers/qemu/hw/arm/musca.c`
- **Purpose**: Musca-A and Musca-B1 board models (SSE-200 dual Cortex-M33 secure systems).
- **Important symbols/config**: `MuscaMachineClass/State`; `MPCInfo` tables (`a_mpc_info`, `b1_mpc_info`); PPC-based device maps differ strongly by variant.
- **Dependencies**: SSE200, TZPPC/TZMPC, SplitIRQ, PL011, PL031, many unimplemented devices.
- **Integration role**: Security-focused board composition similar in style to `mps2-tz.c` but for Musca layouts.
- **Risks/gaps**: Large unimplemented surface (crypto island, many peripherals); flash modeled as ROM only; boot mode for eFlash path called out as unsupported.
- **Study notes**: Start with variant PPC tables to understand address/security exposure; then inspect `make_mpc()` for backend memory semantics.

### `sources/virtualization-containers/qemu/hw/arm/musicpal.c`
- **Purpose**: Rich legacy board model for Marvell MV88W8618 / MusicPal, including several custom device models in one file.
- **Important symbols/config**: custom types `musicpal_lcd`, `mv88w8618_pic`, `mv88w8618_pit`, `mv88w8618_flashcfg`, `musicpal_gpio`, `musicpal_key`, `musicpal_misc`; machine init `musicpal_init`.
- **Dependencies**: ARM926 CPU boot, serial-mm, pflash CFI, mv88w8618 eth/audio, I2C bitbang + WM8750 codec, input/console frameworks, ptimer/migration.
- **Integration role**: Self-contained board ecosystem with custom peripherals and migration state handling.
- **Risks/gaps**: Multiple hardware hacks/approximations (WLAN magic registers, timer simplifications, fixed RAM size); monolithic file increases maintenance risk.
- **Study notes**: Read per-device blocks independently before machine wiring; IRQ topology (PIC + OR gates + GPIO-triggered inputs) is the key integration path.

### `sources/virtualization-containers/qemu/hw/arm/netduino2.c`
- **Purpose**: Minimal Netduino 2 machine wrapper using STM32F205 SoC.
- **Important symbols/config**: fixed `SYSCLK_FRQ=120MHz`; instantiate `TYPE_STM32F205_SOC`; boot via `armv7m_load_kernel`.
- **Dependencies**: STM32F205 SoC model, QEMU clock/qdev plumbing.
- **Integration role**: Thin board entrypoint exposing machine type and default clocking.
- **Risks/gaps**: No extra board peripherals modeled beyond SoC defaults.
- **Study notes**: Mostly useful as pattern for simple SoC-wrapper machines.

### `sources/virtualization-containers/qemu/hw/arm/netduinoplus2.c`
- **Purpose**: Minimal Netduino Plus 2 machine wrapper using STM32F405 SoC.
- **Important symbols/config**: fixed `SYSCLK_FRQ=168MHz`; `TYPE_STM32F405_SOC`; `armv7m_load_kernel`.
- **Dependencies**: STM32F405 SoC model and clock framework.
- **Integration role**: Simple board variant differing primarily in SoC type and clock.
- **Risks/gaps**: Same as netduino2: sparse board-level modeling.
- **Study notes**: Compare directly with `netduino2.c`; structure is nearly identical except SoC/CPU class and frequency.

