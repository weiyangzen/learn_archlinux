# Research: sources/virtualization-containers/qemu/include/hw/misc/bcm2835_cprman_internals.h

Source group: `group-036399-d1ab94c439b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/misc/a9scu.h`
- Purpose: QOM/SysBus state for Cortex-A9 MPCore SCU emulation (`TYPE_A9_SCU`), exposing an MMIO block for private memory region behavior.
- Key symbols/deps/integration/risk: `A9SCUState` (`control`, `status`, `num_cpu`, `iomem`), depends on `sysbus.h` + `qom/object.h`; integrates with ARM SMP coherency model; risk is semantic mismatch of SCU control/status bits and CPU-count handling.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-a10-ccm.h`
- Purpose: Allwinner A10 clock control module device definition (`TYPE_AW_A10_CCM`) with 0x400-byte register space.
- Key symbols/deps/integration/risk: `AW_A10_CCM_IOSIZE`, `AW_A10_CCM_REGS_NUM`, `AwA10ClockCtlState.regs[]`; SysBus+QOM integration for SoC clock tree plumbing; risk is register-default/clock-gating fidelity.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-a10-dramc.h`
- Purpose: A10 DRAM controller MMIO model declaration (`TYPE_AW_A10_DRAMC`) with 0x1000 register map.
- Key symbols/deps/integration/risk: `AW_A10_DRAMC_*`, `AwA10DramControllerState.regs[]`, includes `register.h` hinting structured register handling; integrates with memory init/detection paths; risk is DRAM timing/config behavior being simplified.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-cpucfg.h`
- Purpose: Allwinner CPU configuration module state (`TYPE_AW_CPUCFG`).
- Key symbols/deps/integration/risk: `gen_ctrl`, `super_standby`, `entry_addr` fields plus `iomem`; integrates reset/standby/boot-entry control in board model; risk is power-state and secondary-core boot semantics.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-h3-ccu.h`
- Purpose: H3 Clock Control Unit device declaration (`TYPE_AW_H3_CCU`) with fixed register-array backing.
- Key symbols/deps/integration/risk: `AW_H3_CCU_IOSIZE`, `regs[AW_H3_CCU_REGS_NUM]`; SysBus/QOM clock-control peripheral in H3 SoC; risk mirrors A10 CCM (clock routing/divider fidelity).

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-h3-dramc.h`
- Purpose: H3 SDRAM controller model with multiple sub-block MMIO regions (`dramcom`, `dramctl`, `dramphy`) and RAM-size detection support.
- Key symbols/deps/integration/risk: per-block max address/array sizes, `ram_addr`, `ram_size`, row-mirror aliasing regions; integrates tightly with RAM autodetect and address mapping; risk is guest DRAM training/probing dependence on nuanced behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-h3-sysctrl.h`
- Purpose: H3 system-control register block declaration (`TYPE_AW_H3_SYSCTRL`).
- Key symbols/deps/integration/risk: small register window (`MAXADDR 0x30`, `REGS_NUM`), simple `regs[]`-backed MMIO; integrates miscellaneous SoC control/status; risk is missing reserved/side-effect semantics in tiny but sensitive register sets.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-r40-ccu.h`
- Purpose: R40 CCU declaration, same shape as H3/A10 (0x400 register space).
- Key symbols/deps/integration/risk: `TYPE_AW_R40_CCU`, `regs[]`; integrates R40 clock and reset-ish control exposure; risk is SoC-variant register differences despite similar structure.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-r40-dramc.h`
- Purpose: R40 SDRAM controller with DRAMCOM/DRAMCTL/DRAMPHY plus detection helpers (`dram_high`, `detect_cells`) and row/bank/col bit fields.
- Key symbols/deps/integration/risk: `set_row_bits/set_bank_bits/set_col_bits`, multi-region MMIO and register arrays; integration is RAM size/rank autodetection path; risk is high for boot compatibility if detection emulation diverges.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-sid.h`
- Purpose: Allwinner SID (security ID/efuse-like identity) device declaration.
- Key symbols/deps/integration/risk: `control`, `rdkey`, `QemuUUID identifier`; integrates with guest unique-ID reads and security checks; risk is deterministic-vs-random identity policy impacting reproducibility.

### `sources/virtualization-containers/qemu/include/hw/misc/allwinner-sramc.h`
- Purpose: Allwinner SRAM controller base+variant class model (`TYPE_AW_SRAMC`, `TYPE_AW_SRAMC_SUN8I_R40`).
- Key symbols/deps/integration/risk: instance regs (`sram_ctl1`, `sram_ver`, `sram_soft_entry_reg0`) and class field `sram_version_code`; integrates SoC-family specialization via class data; risk is variant-specific register behavior divergence.

### `sources/virtualization-containers/qemu/include/hw/misc/arm11scu.h`
- Purpose: ARM11 MPCore SCU device state (`TYPE_ARM11_SCU`), analogous to A9 SCU.
- Key symbols/deps/integration/risk: `control`, `num_cpu`, `iomem`; integrates old ARM SMP coherency modeling; risk is CPU-count/coherency control correctness across legacy boards.

### `sources/virtualization-containers/qemu/include/hw/misc/arm_integrator_debug.h`
- Purpose: Minimal type declaration for Integrator debug/LED/switch block (`TYPE_INTEGRATOR_DEBUG`).
- Key symbols/deps/integration/risk: header only exports type string; integration details are in implementation/board wiring; risk is discoverability (no struct/API here).

### `sources/virtualization-containers/qemu/include/hw/misc/arm_sysctl.h`
- Purpose: Shared constants for ARM RealView/Versatile sysctl GPIO line indices.
- Key symbols/deps/integration/risk: `ARM_SYSCTL_GPIO_MMC_WPROT`, `..._CARDIN`; integrates board GPIO routing; risk is index mismatch causing wrong SD-card presence/write-protect behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/armsse-cpu-pwrctrl.h`
- Purpose: Arm SSE CPU power-control register block model.
- Key symbols/deps/integration/risk: `ARMSSECPUPwrCtrl` with `cpupwrcfg` and MMIO region; integrates Corstone SSE power-management register visibility; risk is simplified power-state transitions vs hardware.

### `sources/virtualization-containers/qemu/include/hw/misc/armsse-cpuid.h`
- Purpose: SSE CPU identity register block model with configurable CPUID property.
- Key symbols/deps/integration/risk: property `cpuid`, `iomem`; integrates board/SSE composition for software identity probing; risk is wrong default CPUID impacting firmware paths.

### `sources/virtualization-containers/qemu/include/hw/misc/armsse-mhu.h`
- Purpose: SSE Message Handling Unit declaration with two outbound IRQs.
- Key symbols/deps/integration/risk: `cpu0irq`, `cpu1irq`, `cpu0intr`, `cpu1intr`, MMIO; integrates inter-CPU mailbox signaling; risk is interrupt level/clear semantics mismatch.

### `sources/virtualization-containers/qemu/include/hw/misc/armv7m_ras.h`
- Purpose: Minimal M-profile RAS register-bank model declaration.
- Key symbols/deps/integration/risk: only `iomem` in `ARMv7MRAS`; integrates minimal RAS exposure for software expecting block presence; risk is limited feature coverage (“minimal RAS”) vs guest expectations.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_hace.h`
- Purpose: ASPEED hash/crypto engine state+class hierarchy across AST variants.
- Key symbols/deps/integration/risk: variant types, SG limit (`ASPEED_HACE_MAX_SG`), DMA/DRAM address-space pointers, hash ctx, class masks (`src_mask`, `dest_mask`, `has_dma64`, ops); integrates crypto DMA offload and per-SoC register differences; risk centers on DMA bounds/64-bit addressing and interrupt quirks.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_lpc.h`
- Purpose: ASPEED LPC controller state with subdevice IRQ multiplexing.
- Key symbols/deps/integration/risk: subdevice enum (KCS/IBT), `subdevice_irqs[]`, pending bitmap, `hicr7`, `regs[]`; integrates host-BMC LPC channels; risk is IRQ aggregation correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_ltpi.h`
- Purpose: ASPEED LTPI controller declaration with split MMIO subregions (`ctrl/phy/top`).
- Key symbols/deps/integration/risk: size constants and per-subregion `*_regs[]`; integrates AST2700-era LTPI register exposure; risk is region mapping offsets and partial coverage.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_peci.h`
- Purpose: ASPEED PECI controller MMIO+IRQ state.
- Key symbols/deps/integration/risk: `ASPEED_PECI_NR_REGS`, `regs[]`, `irq`; integrates platform management interface to CPU package; risk is command timing/error behavior fidelity.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_pwm.h`
- Purpose: ASPEED PWM controller declaration.
- Key symbols/deps/integration/risk: `ASPEED_PWM_NR_REGS`, `regs[]`, IRQ line; integrates fan-control stack with other sensors/tach modules; risk is PWM waveform semantics often simplified.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_sbc.h`
- Purpose: ASPEED Secure Boot Controller with optional OTP coupling.
- Key symbols/deps/integration/risk: signing mode bit macros (`QSR_*`), `signing_settings`, `emmc_abr`, embedded `AspeedOTPState`, class `has_otp`; integrates secure-boot status/config reads by firmware; risk is security-policy emulation drift.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_scu.h`
- Purpose: Central ASPEED SCU header: state/class APIs, silicon revisions, strap/PLL bitfield macros, APB frequency helpers.
- Key symbols/deps/integration/risk: variant types, large `regs[]`, `silicon_rev`, `hw_strap*`, class hooks (`calc_hpll`, `get_apb`, ops), `ASPEED_SCU_PROT_KEY`, many strap macros; integrates clocking/straps/reset identity across multiple AST generations; risk is high due many SoC-specific formulas and magic values.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_sdmc.h`
- Purpose: ASPEED SDRAM controller family model with class polymorphism.
- Key symbols/deps/integration/risk: `ram_size`, `max_ram_size`, `unlocked`, class hooks (`compute_conf`, `write`, `valid_ram_sizes`, `is_bus64bit`); integrates DRAM sizing/config reporting; risk is guest memory-init dependence on exact register-derived config.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_sli.h`
- Purpose: ASPEED SLI controller MMIO state (incl. AST2700 variants).
- Key symbols/deps/integration/risk: `ASPEED_SLI_NR_REGS`, `regs[]`; integrates newer SoC control plane; risk is mostly register completeness.

### `sources/virtualization-containers/qemu/include/hw/misc/aspeed_xdma.h`
- Purpose: ASPEED XDMA controller with per-SoC class layout offsets/masks.
- Key symbols/deps/integration/risk: regs/IRQ plus class fields for cmdq and interrupt bits; integrates host/BMC transfer engine behavior; risk is queue-pointer and interrupt bit placement correctness across AST2400/2500/2600.

### `sources/virtualization-containers/qemu/include/hw/misc/auxbus.h`
- Purpose: Defines custom AUX bus, AUX slave model, AUX↔I2C commands/replies, and public bus APIs.
- Key symbols/deps/integration/risk: `AUXCommand`, `AUXReply`, `AUXBus`, `AUXSlave`, APIs (`aux_request`, `aux_map_slave`, etc.); integrates DisplayPort-like AUX transaction routing and I2C-over-AUX bridging; risk is transaction state (`last_*`) consistency and MMIO mapping correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/avr_power.h`
- Purpose: AVR power-reduction mask peripheral (`TYPE_AVR_MASK`) with 8 IRQ outputs.
- Key symbols/deps/integration/risk: single value `val`, `irq[8]`; integrates per-subsystem clock/power masking signals; risk is bit-to-device IRQ mapping.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_cprman.h`
- Purpose: High-level BCM2835 clock manager object graph (PLLs, channels, muxes, clocks, register bank).
- Key symbols/deps/integration/risk: rich enums (`CprmanPll*`, `CprmanClockMux*`), nested state structs with clock objects and register pointers; integrates core clock tree for Raspberry Pi SoCs; risk is combinational clock math and dynamic update propagation.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_cprman_internals.h`
- Purpose: Internal registerfield map, init tables, reset tables, and setup helpers for CPRMAN sub-objects.
- Key symbols/deps/integration/risk: `REG32/FIELD` map, `*_INIT_INFO`, `*_RESET_INFO`, password gate (`CPRMAN_PASSWORD`), mapping macros; integrates authoritative in-model register semantics; risk is table/index drift causing silent wrong clocks.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_mbox.h`
- Purpose: Raspberry Pi mailbox controller state with shared-address-space channel transport.
- Key symbols/deps/integration/risk: per-box structs (`reg`, `count`, `status`, `config`), `available[]`, IRQ gating, `mbox_as`; integrates ARM<->VC mailbox IPC and property channel dispatch; risk is channel availability and interrupt edge conditions.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_mbox_defs.h`
- Purpose: Shared mailbox constants: channels, queue size, private address-space layout.
- Key symbols/deps/integration/risk: `MBOX_CHAN_*`, `MBOX_AS_*`, `MBOX_CHAN_COUNT`; integrates mbox core with child devices using channel MMIO window; risk is ABI break if constants diverge from users.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_mphi.h`
- Purpose: BCM2835 MPHI state declaration and minimal register set.
- Key symbols/deps/integration/risk: `outdda/outddb/ctrl/intstat/swirq`, MMIO+IRQ; integrates MPHI peripheral presence for software probes; risk is likely limited feature depth.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_powermgt.h`
- Purpose: BCM2835 power-management block with watchdog/reset registers.
- Key symbols/deps/integration/risk: `rstc`, `rsts`, `wdog`; integrates reset reason/watchdog control path; risk is reboot/reset side-effects.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_property.h`
- Purpose: Property-channel backend device for Raspberry Pi firmware-style mailbox properties.
- Key symbols/deps/integration/risk: DMA memory/address-space, framebuffer and OTP pointers, MAC/board_rev/cmdline state, `pending`; integrates with mailbox/property protocol and board identity; risk is protocol completeness and buffer parsing correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_rng.h`
- Purpose: BCM2835 RNG peripheral state.
- Key symbols/deps/integration/risk: `rng_ctrl`, `rng_status`; integrates entropy source interface expected by firmware/kernel; risk is entropy behavior and status signaling realism.

### `sources/virtualization-containers/qemu/include/hw/misc/bcm2835_thermal.h`
- Purpose: Dummy BCM2835 thermal sensor device.
- Key symbols/deps/integration/risk: only `ctl` + MMIO; integrates temperature register presence for software probing; risk is simplistic thermal behavior (likely fixed/dummy data).

### `sources/virtualization-containers/qemu/include/hw/misc/djmemc.h`
- Purpose: Macintosh `djMEMC` memory/interrupt controller state.
- Key symbols/deps/integration/risk: `DJMEMC_SIZE`, `regs[DJMEMC_NUM_REGS]`, bank constant `DJMEMC_MAXBANKS`; integrates Quadra/Centris board memory control path; risk is legacy register semantics completeness.

### `sources/virtualization-containers/qemu/include/hw/misc/empty_slot.h`
- Purpose: API for emulating known-but-empty bus slots.
- Key symbols/deps/integration/risk: `empty_slot_init(name, addr, size)`; integrates board address maps to model absent hardware cleanly; risk is mis-sized slots masking real overlaps.

### `sources/virtualization-containers/qemu/include/hw/misc/grlib_ahb_apb_pnp.h`
- Purpose: GRLIB AHB/APB PnP device declarations and entry-population APIs.
- Key symbols/deps/integration/risk: add-entry functions, vendor/device/type constants; integrates LEON/GRLIB auto-discovery tables; risk is wrong vendor/device IDs breaking firmware enumeration.

### `sources/virtualization-containers/qemu/include/hw/misc/imx25_ccm.h`
- Purpose: i.MX25 CCM specialization over `IMXCCMState`, with explicit register indices and CCTL bit macros.
- Key symbols/deps/integration/risk: `IMX25_CCM_*_REG`, `EXTRACT/INSERT` macros for divisors/selectors, `reg[]`; integrates clock frequency reporting/gating for i.MX25 boards; risk from macro misuse and off-by-index register access.

### `sources/virtualization-containers/qemu/include/hw/misc/imx31_ccm.h`
- Purpose: i.MX31 CCM specialization with register map and PDR/CCMR bitfields.
- Key symbols/deps/integration/risk: many `*_REG` indices, `EXTRACT/INSERT` for PODF fields, `reg[]`; integrates i.MX31 clock tree and power-mode flags; risk is divider interpretation consistency.

### `sources/virtualization-containers/qemu/include/hw/misc/imx6_ccm.h`
- Purpose: i.MX6 CCM+ANALOG register indexing and key bit extraction macros.
- Key symbols/deps/integration/risk: large enums for CCM/analog/PMU, bitfield shifts/lengths, separate MMIO regions (`ioccm`, `ioanalog`), arrays `ccm[]`/`analog[]`; integrates broad clock/power register surface; risk is high due huge sparse register space and many shared indices.

### `sources/virtualization-containers/qemu/include/hw/misc/imx6_src.h`
- Purpose: i.MX6 System Reset Controller state with core-reset/enable bit definitions.
- Key symbols/deps/integration/risk: `SRC_*` register indices, `EXTRACT` macros for reset bits, `regs[]`; integrates CPU bring-up and reset cause paths; risk is multicore reset sequencing.

### `sources/virtualization-containers/qemu/include/hw/misc/imx6ul_ccm.h`
- Purpose: i.MX6UL CCM/ANALOG specialization, similar to i.MX6 with UL-specific register details and larger analog array.
- Key symbols/deps/integration/risk: duplicated index set plus UL-specific shift/length macros; integrates UL clock tree and PMU blocks; risk from subtle differences vs non-UL mapping.

### `sources/virtualization-containers/qemu/include/hw/misc/imx7_ccm.h`
- Purpose: i.MX7 split model declarations for CCM and ANALOG/PMU blocks.
- Key symbols/deps/integration/risk: enums for analog register indices including `DIGPROG`, separate `IMX7CCMState` and `IMX7AnalogState` with multi-region container; integrates i.MX7 clocking and analog PLL surfaces; risk is synchronization between CCM and analog blocks.

### `sources/virtualization-containers/qemu/include/hw/misc/imx7_gpr.h`
- Purpose: i.MX7 GPR (general-purpose registers) minimal MMIO device declaration.
- Key symbols/deps/integration/risk: only `MemoryRegion mmio`; integrates register block presence in SoC map; risk is behavior depth likely limited.

### `sources/virtualization-containers/qemu/include/hw/misc/imx7_snvs.h`
- Purpose: i.MX7 SNVS block with low-power control and secure RTC-related definitions/state.
- Key symbols/deps/integration/risk: `SNVS_LPCR` bits, LP secure RTC register offsets, `tick_offset`, `lpcr`; integrates secure timekeeping and low-power entry flags; risk is timebase persistence accuracy.

### `sources/virtualization-containers/qemu/include/hw/misc/imx7_src.h`
- Purpose: i.MX7 reset controller state and register indices.
- Key symbols/deps/integration/risk: `SRC_*` indices and core reset/enable bitfield definitions; integrates A7/M4 and phy reset control exposure; risk is multi-domain reset interaction complexity.

### `sources/virtualization-containers/qemu/include/hw/misc/imx8mp_analog.h`
- Purpose: i.MX8MP analog PLL register block declaration with detailed register index enum.
- Key symbols/deps/integration/risk: many `ANALOG_*` indices, `analog[]`, variant property `arm_pll_fdiv_ctl0_reset`; integrates 8MP PLL/control visibility; risk is reset-value correctness across silicon variants.

### `sources/virtualization-containers/qemu/include/hw/misc/imx8mp_ccm.h`
- Purpose: i.MX8MP CCM block declaration with large register array.
- Key symbols/deps/integration/risk: `CCM_MAX` computed from offset, `ccm[]`; integrates clock-control register exposure for 8MP; risk is sparse map handling and unimplemented side effects.

### `sources/virtualization-containers/qemu/include/hw/misc/imx_ccm.h`
- Purpose: Base class for i.MX CCM devices, shared PLL macros and clock-frequency API.
- Key symbols/deps/integration/risk: `IMXCCMClass.get_clock_frequency`, `imx_ccm_calc_pll`, `IMXClk` enum, PLL field macros; integrates polymorphic clock queries across i.MX generations; risk includes macro typo pitfalls (notably `MFI(v)` has trailing semicolon).

### `sources/virtualization-containers/qemu/include/hw/misc/imx_rngc.h`
- Purpose: Freescale i.MX RNGC model declaration with async BH-driven operations.
- Key symbols/deps/integration/risk: op flags, `auto_seed`, `self_test_bh`, `seed_bh`, IRQ; integrates entropy + self-test/seeding behavior with interrupt signaling; risk is async timing/order handling.

### `sources/virtualization-containers/qemu/include/hw/misc/iommu-testdev.h`
- Purpose: Defines PCI IOMMU test device ABI (register layout, DMA attrs, result/error codes).
- Key symbols/deps/integration/risk: BAR0 enum, attribute set/get macros, status constants (`ITD_DMA_ERR_*`), vendor/device IDs; integrates test framework validating IOMMU and `MemTxAttrs`; risk is contract drift between tests and device implementation.

### `sources/virtualization-containers/qemu/include/hw/misc/iosb.h`
- Purpose: IOSB device state with 7 registers.
- Key symbols/deps/integration/risk: `IOSB_REGS`, `regs[]`, `mem_regs`; integrates platform-specific system/bus control block; risk is missing includes in header context (uses `SysBusDevice`/`MemoryRegion` but only visible via transitive includes elsewhere).

### `sources/virtualization-containers/qemu/include/hw/misc/iotkit-secctl.h`
- Purpose: Full IoTKit security controller state, GPIO topology, PPC/MSC/MPC status/controls.
- Key symbols/deps/integration/risk: many count constants, `IoTKitSecCtlPPC`, secure/nonsecure config regs and IRQ wires; integrates central TrustZone policy control for IoTKit/SSE systems; risk is wiring complexity and bit-offset correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/iotkit-sysctl.h`
- Purpose: IoTKit system-control element model with many control/sense registers and SSE-version properties.
- Key symbols/deps/integration/risk: fields like `cpuwait`, `fclk_div`, `pwrctrl`, PDCM sense regs; integrates reset/clock/power control surface; risk is SSE-version conditional behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/iotkit-sysinfo.h`
- Purpose: IoTKit system information block with configurable identification properties.
- Key symbols/deps/integration/risk: properties `sys_version`, `sys_config`, `sse_version`, `iidr`; integrates read-only discovery registers for firmware; risk is property defaults mismatching target image expectations.

### `sources/virtualization-containers/qemu/include/hw/misc/ivshmem-flat.h`
- Purpose: SysBus “flat” ivshmem device with MMIO regs, shared memory region, peer/vector event notifiers, and char backend link to server.
- Key symbols/deps/integration/risk: `IvshmemPeer`, `VectorInfo`, registers (`INTMASK`, `DOORBELL`), `shmem_fd/size`; integrates inter-VM signaling and shared-memory transport; risk is protocol framing/peer lifecycle and notifier cleanup.

### `sources/virtualization-containers/qemu/include/hw/misc/ivshmem.h`
- Purpose: Minimal shared constant header for legacy ivshmem PCI protocol version.
- Key symbols/deps/integration/risk: `IVSHMEM_PROTOCOL_VERSION 0`; integrates compatibility checks across endpoints; risk is version mismatch handling.

### `sources/virtualization-containers/qemu/include/hw/misc/lasi.h`
- Purpose: HP-PARISC LASI chipset state and extensive register/IRQ map constants.
- Key symbols/deps/integration/risk: IRQ bit masks, peripheral offsets (`UART`, `SCSI`, etc.), state regs (`irr/imr/ipr/icr/iar`); integrates interrupt routing and multi-device chipset behavior; risk is IRQ-mask semantics and board offset mapping.

### `sources/virtualization-containers/qemu/include/hw/misc/led.h`
- Purpose: Generic LED device API/type with color enum, intensity/state APIs, and convenience constructor.
- Key symbols/deps/integration/risk: `LEDColor`, `LEDState`, `led_set_intensity/state`, `led_create_simple`; integrates UI/status indicators across boards via GPIO; risk is polarity/intensity semantics confusion.

### `sources/virtualization-containers/qemu/include/hw/misc/mac_via.h`
- Purpose: Mac Quadra-specific VIA specializations (`MOS6522` subclasses) for RTC, ADB, timers, and NuBus interrupt interfacing.
- Key symbols/deps/integration/risk: large state incl. PRAM block backend, ADB buffers, external timers, IRQ bit aliases; integrates classic Mac peripheral glue logic; risk is high due many legacy timing/IRQ interactions.

### `sources/virtualization-containers/qemu/include/hw/misc/max78000_aes.h`
- Purpose: MAX78000 AES engine declaration with control/status/interrupt bits, FIFO/key regions, internal AES key schedule.
- Key symbols/deps/integration/risk: register offsets/macros (`CTRL`, `STATUS`, `DONE`), buffers `data/result`, `AES_KEY internal_key`, IRQ; integrates crypto peripheral in MAX78000 SoC; risk is block mode/endianness and FIFO sequencing fidelity.

### `sources/virtualization-containers/qemu/include/hw/misc/max78000_gcr.h`
- Purpose: MAX78000 global control/reset/clock/memory controller with links to other devices and SRAM address space.
- Key symbols/deps/integration/risk: extensive reset bit macros (`RST0/RST1`), memory-zero bits, device pointers (`uart*`, `trng`, `aes`); integrates top-level peripheral reset/clock gating and SRAM control; risk is cross-device reset side effects.

### `sources/virtualization-containers/qemu/include/hw/misc/max78000_icc.h`
- Purpose: MAX78000 instruction-cache control block declaration.
- Key symbols/deps/integration/risk: register offsets (`ICC_INFO/SZ/CTRL/INVALIDATE`) and state fields; integrates cache-control register visibility; risk is mostly behavioral depth (cache effects likely abstracted).

### `sources/virtualization-containers/qemu/include/hw/misc/max78000_trng.h`
- Purpose: MAX78000 TRNG MMIO/IRQ state.
- Key symbols/deps/integration/risk: `CTRL/STATUS/DATA`, interrupt-enable bit `RND_IE`; integrates random data source with IRQ signaling; risk is entropy/timing simplification.

### `sources/virtualization-containers/qemu/include/hw/misc/mchp_pfsoc_dmc.h`
- Purpose: PolarFire SoC DDR module declarations for SGMII PHY and DDR CFG blocks.
- Key symbols/deps/integration/risk: separate types and MMIO size constants (`0x1000`, `0x40000`); integrates address-map placeholders for DDR-related subsystems; risk is likely stub-like behavior if registers are minimally modeled.

### `sources/virtualization-containers/qemu/include/hw/misc/mchp_pfsoc_ioscb.h`
- Purpose: PolarFire IOSCB composite device with many subregions and IRQ.
- Key symbols/deps/integration/risk: container + lane/control/pll/calib/mailbox regions; integrates large SoC interconnect/config block; risk is mapping accuracy across many windows.

### `sources/virtualization-containers/qemu/include/hw/misc/mchp_pfsoc_sysreg.h`
- Purpose: PolarFire SYSREG module declaration.
- Key symbols/deps/integration/risk: fixed register space (`0x2000`) with IRQ; integrates system register presence and interrupt output; risk depends on implementation completeness.

### `sources/virtualization-containers/qemu/include/hw/misc/mips_cmgcr.h`
- Purpose: MIPS Coherent Manager GCR model declarations/constants for GCR/GIC/CPC integration and VP-local registers.
- Key symbols/deps/integration/risk: base/offset masks, `MIPSGCRState` with `cpc_mr`, `gic_mr`, per-VP state array; integrates cluster control and base-address programming; risk is mask/shift correctness impacting CPU cluster behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/mips_cpc.h`
- Purpose: MIPS Cluster Power Controller declaration with VP run/stop state tracking.
- Key symbols/deps/integration/risk: CPC offsets, `vp_start_running`, `vp_running`; integrates multi-VP power/run control with GCR and CPUs; risk is race/state consistency in multicore startup tests.

### `sources/virtualization-containers/qemu/include/hw/misc/mips_itu.h`
- Purpose: MIPS Inter-Thread Communication Unit with FIFO/semaphore cell model and tag/config regions.
- Key symbols/deps/integration/risk: `ITCStorageCell` tags/data/blocked_threads, `ITCAddressMap`, exported `mips_itu_get_tag_region`; integrates thread communication primitives; risk is concurrency semantics and blocking bitmap handling.

### `sources/virtualization-containers/qemu/include/hw/misc/mos6522.h`
- Purpose: Core MOS6522 VIA emulation API/state/class hooks used by multiple legacy machines.
- Key symbols/deps/integration/risk: register/bit constants, timers, IRQ behavior, class callbacks for port/timer quirks, `mos6522_read/write`; integrates as reusable peripheral base (`mac_via`, others); risk is timer/interrupt edge-case fidelity.

### `sources/virtualization-containers/qemu/include/hw/misc/mps2-fpgaio.h`
- Purpose: ARM MPS2 FPGAIO block with LED outputs, counters, prescale, optional switches/debug ctrl.
- Key symbols/deps/integration/risk: LED array, timing sync fields (`pscntr_sync_ticks`, offsets), config flags; integrates board front-panel I/O and timer-derived status; risk is virtual-time synchronization correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/mps2-scc.h`
- Purpose: ARM MPS2 SCC register model with SYS_CFG channel and remap GPIO.
- Key symbols/deps/integration/risk: CFG registers, oscillator arrays/reset values, `remap` IRQ output; integrates configuration/clock settings and memory remap signaling; risk is SYS_CFG transaction handling and reset defaults.

### `sources/virtualization-containers/qemu/include/hw/misc/msf2-sysreg.h`
- Purpose: SmartFusion2 SYSREG declaration with register index enum and APB divider fields.
- Key symbols/deps/integration/risk: `MSF2_SYSREG_MMIO_SIZE`, `regs[]`, `apb0div/apb1div`; integrates SoC-level reset/memory/pll status registers; risk is partial implementation of large mixed-purpose block.

### `sources/virtualization-containers/qemu/include/hw/misc/npcm7xx_mft.h`
- Purpose: NPCM7xx Multi Functional Tachometer declaration with clock inputs and fan measurement state.
- Key symbols/deps/integration/risk: register count/version note, fan input constants, `max_rpm[]`, `duty[]`, dual counter clocks; integrates with PWM for fan-control simulation; risk is derived RPM/duty modeling accuracy.

### `sources/virtualization-containers/qemu/include/hw/misc/npcm7xx_pwm.h`
- Purpose: NPCM7xx PWM module and per-channel state definitions with duty/frequency outputs.
- Key symbols/deps/integration/risk: `NPCM7XX_PWM_PER_MODULE`, `NPCM7XX_PWM_MAX_DUTY`, channel struct (`cnr/cmr/pdr`), module regs (`ppr/csr/pcr/pier/piir`); integrates fan and actuator control path; risk is waveform/timer interrupt semantics.

### `sources/virtualization-containers/qemu/include/hw/misc/npcm7xx_rng.h`
- Purpose: NPCM7xx RNG minimal state.
- Key symbols/deps/integration/risk: `rngcs`, `rngd`, `rngmode`; integrates entropy source register presence; risk is simplistic behavior vs hardware randomness/state transitions.

### `sources/virtualization-containers/qemu/include/hw/misc/npcm_clk.h`
- Purpose: NPCM clock-control framework with PLL/SEL/divider subdevices and class-based variant reset/register tables.
- Key symbols/deps/integration/risk: many enums (PLLs/SELs/dividers), sub-structs with clock objects and divisor logic callbacks, `regs[]`, `ref_ns`; integrates full SoC clock tree and watchdog-reset input naming; risk is complex converter graph correctness and vmstate/reg-count compatibility.

### `sources/virtualization-containers/qemu/include/hw/misc/npcm_gcr.h`
- Purpose: NPCM global control registers family model with strap bit definitions and variant class data.
- Key symbols/deps/integration/risk: power-on strap macros, max register sizes (7xx/8xx), reset override fields (`reset_pwron`, etc.); integrates boot straps and system-global identity/config; risk is strap default mismatches affecting boot flow.

### `sources/virtualization-containers/qemu/include/hw/misc/nrf51_rng.h`
- Purpose: nRF51 RNG model declaration with task/event register map and timer-driven value generation.
- Key symbols/deps/integration/risk: register offsets/tasks/events, configurable filtered/unfiltered periods, GPIO task/event lines; integrates Nordic task/event fabric and NVIC IRQs; risk is deterministic timing simplification vs stochastic hardware.

### `sources/virtualization-containers/qemu/include/hw/misc/pvpanic.h`
- Purpose: Common pvpanic state/API used by ISA/PCI/MMIO variants.
- Key symbols/deps/integration/risk: event mask (`PVPANIC_EVENTS`), device type names, `pvpanic_setup_io`; integrates guest panic/crash/shutdown signaling to host; risk is event filtering/size mismatch across bus variants.

### `sources/virtualization-containers/qemu/include/hw/misc/riscv_cmgcr.h`
- Purpose: RISC-V coherent-manager GCR declaration (MIPS-derived concept adapted for cluster/hart organization).
- Key symbols/deps/integration/risk: base constants, cluster/hart/core counts, CPC mapping, per-VP reset bases; integrates cluster control with RISC-V CPU topology; risk is topology-field consistency and base addressing.

### `sources/virtualization-containers/qemu/include/hw/misc/riscv_cpc.h`
- Purpose: RISC-V CPC model declaration with VP/core-oriented control offsets and CPU array linkage.
- Key symbols/deps/integration/risk: register offsets (`CPC_VP_*`, `CPC_STAT_CONF`), run masks, `CPUState **cpus`; integrates power/run-state control for clustered RISC-V; risk is mask width/topology limits (`CPC_MAX_VPS 64`).

### `sources/virtualization-containers/qemu/include/hw/misc/sifive_e_aon.h`
- Purpose: SiFive E Always-On block including watchdog/RTC/PMU register windows.
- Key symbols/deps/integration/risk: watchdog keys, LFCLK default frequency, timer/IRQ fields and config registers; integrates machine reset/watchdog behavior and low-frequency time base; risk is watchdog unlock/feed semantics.

### `sources/virtualization-containers/qemu/include/hw/misc/sifive_e_prci.h`
- Purpose: SiFive E PRCI register model and helper creation API.
- Key symbols/deps/integration/risk: oscillator/pll register bits (`RDY/EN/LOCK/BYPASS`), state registers, `sifive_e_prci_create`; integrates early boot clock selection; risk is PLL lock/readiness emulation detail.

### `sources/virtualization-containers/qemu/include/hw/misc/sifive_test.h`
- Purpose: SiFive test finisher device (pass/fail/reset writes).
- Key symbols/deps/integration/risk: finisher magic values (`0x3333/0x5555/0x7777`), create API; integrates test harness termination for bare-metal workloads; risk is guest ABI expectations around write size/value.

### `sources/virtualization-containers/qemu/include/hw/misc/sifive_u_otp.h`
- Purpose: SiFive U OTP/fuse controller declaration with full register set and fuse arrays.
- Key symbols/deps/integration/risk: OTP register offsets/enable bits, fuse size constants, `fuse` and `fuse_wo` arrays, serial/blk config; integrates one-time programmable identity/config storage; risk is write-once enforcement and persistence behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/sifive_u_prci.h`
- Purpose: SiFive U PRCI register model with PLL/clock mux/reset fields and DT clock indices.
- Key symbols/deps/integration/risk: register offsets, bit masks (`PLL*`, `CORECLKSEL`), clock index constants (`PRCI_CLK_*`); integrates FU540-class clock/reset software interface; risk is manual-vs-bootloader bit-position discrepancies (noted in comments).

### `sources/virtualization-containers/qemu/include/hw/misc/stm32_rcc.h`
- Purpose: STM32 RCC model declaration focused on reset/enable registers with per-bit IRQ fanout.
- Key symbols/deps/integration/risk: many RCC offsets, `STM32_RCC_NIRQS`, arrays `enable_irq[]` and `reset_irq[]`; integrates clock/reset signaling to peripherals; risk is IRQ indexing and register bit-to-peripheral mapping.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32f2xx_syscfg.h`
- Purpose: STM32F2 SYSCFG register block state.
- Key symbols/deps/integration/risk: SYSCFG register offsets and individual state fields; integrates memory remap/exti mapping config surface; risk is limited dynamic coupling unless wired to EXTI/GPIO model.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32f4xx_exti.h`
- Purpose: STM32F4 EXTI controller declaration with standard IMR/EMR/RTSR/FTSR/SWIER/PR state and 16 IRQ outputs.
- Key symbols/deps/integration/risk: register fields and line-count constants; integrates GPIO/event lines into NVIC interrupts; risk is edge-detect and pending-clear semantics.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32f4xx_syscfg.h`
- Purpose: STM32F4 SYSCFG with EXTI routing outputs.
- Key symbols/deps/integration/risk: `syscfg_exticr[]`, `gpio_out[16]`, IRQ; integrates GPIO port selection for EXTI lines; risk is routing matrix correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32l4x5_exti.h`
- Purpose: STM32L4x5 EXTI with 40 lines and dual register banks.
- Key symbols/deps/integration/risk: `EXTI_NUM_LINES 40`, register arrays `[2]`, `irq_levels[]` for edge detection, `irq[40]`; integrates larger L4 interrupt/event controller; risk is banked-line mapping and level tracking.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32l4x5_rcc.h`
- Purpose: Full STM32L4x5 RCC clock-tree model declarations (sources, PLLs, muxes, per-bus gates, IRQ).
- Key symbols/deps/integration/risk: large `RccClockMux`/`RccPll` enums, `RccClockMuxState`, `RccPllState`, full RCC register state, clock source objects/frequencies; integrates most peripheral clocking behavior in L4 SoCs; risk is high complexity of dynamic clock graph and enable dependencies.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32l4x5_rcc_internals.h`
- Purpose: Internal RCC L4 registerfield map, RO masks, and initialization tables for PLLs/muxes.
- Key symbols/deps/integration/risk: `REG32/FIELD` definitions, `*_READ_ONLY_MASK`, `PLL_INIT_INFO`, `CLOCK_MUX_INIT_INFO`, setup helpers; integrates low-level control semantics and defaults backing the public RCC model; risk is table/map mismatch causing subtle clock bugs.

### `sources/virtualization-containers/qemu/include/hw/misc/stm32l4x5_syscfg.h`
- Purpose: STM32L4x5 SYSCFG state with richer register set and GPIO routing outputs plus clock input.
- Key symbols/deps/integration/risk: `exticr[]`, `gpio_out[GPIO_NUM_PINS]`, `Clock *clk`; integrates EXTI routing and system-configuration side registers; risk is coordination with GPIO/EXTI clock-gating behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/tz-mpc.h`
- Purpose: TrustZone MPC model with config registers plus upstream IOMMU region mediating access to downstream memory.
- Key symbols/deps/integration/risk: control/status fields, block LUT (`blk_lut`), block size/max, multiple address spaces (`downstream_as`, `blocked_io_as`); integrates memory-region security partitioning in TZ systems; risk is block-index translation and response mode (`abort` vs `RAZ/WI`) correctness.

### `sources/virtualization-containers/qemu/include/hw/misc/tz-msc.h`
- Purpose: TrustZone MSC model for bus-master transaction security filtering (signal-configured, no register bank).
- Key symbols/deps/integration/risk: input-tracked state (`cfg_nonsec`, `cfg_sec_resp`, `irq_clear`), upstream/downstream regions, `IDAUInterface *idau`; integrates DMA/master-side security policy enforcement; risk is IDAU interaction and interrupt-clear behavior.

### `sources/virtualization-containers/qemu/include/hw/misc/tz-ppc.h`
- Purpose: TrustZone PPC model with up to 16 ports, each exposing an upstream region and downstream mapping with per-port security/access policy.
- Key symbols/deps/integration/risk: `TZPPCPort`, `cfg_nonsec[]`, `cfg_ap[]`, `nonsec_mask`, IRQ control signals; integrates peripheral address-space protection in TZ-capable SoCs; risk is per-port policy wiring and dummy/unused port mapping discipline.

