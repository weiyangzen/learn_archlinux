# Research: sources/virtualization-containers/qemu/hw/misc/grlib_ahb_apb_pnp.c

Source group: `group-036275-3eb4e293b3ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/misc/aspeed_sdmc.c`
- **Purpose:** ASPEED SDRAM controller model family (AST2400/2500/2600/2700) with SoC-specific lock/write behavior and RAM-size encoding.
- **Important symbols/config:** `R_PROT` / unlock keys, `R_CONF` / `R_MAIN_CONF`, per-SoC `*_compute_conf()`, `valid_ram_sizes[]`, `ram-size` property, VMState `regs[]`.
- **Dependencies:** QOM type hierarchy (`TYPE_ASPEED_SDMC` + subclasses), `SysBusDevice`, MMIO `MemoryRegionOps`, migration (`VMSTATE_UINT32_ARRAY`), tracing/logging.
- **Integration role:** Exposes SDMC register window to firmware (U-Boot/Linux) so RAM size/protection/status probing behaves per chip generation.
- **Risks:** Lock/protection policy is simplified; many status bits are forced “always good”; possible macro typo (`ASPEED_SDMC_SW_VERSION` uses undefined `x` but appears unused).
- **Study notes:** Compare each `*_sdmc_write()` for behavioral drift between generations, especially AST2600/2700 hardlock and unlocked-register lists.

## `sources/virtualization-containers/qemu/hw/misc/aspeed_sli.c`
- **Purpose:** Basic ASPEED SLI / SLI-IO register block passthrough emulation.
- **Important symbols/config:** `SLI_REGION_SIZE`, `aspeed_sli_ops` vs `aspeed_sliio_ops`, `TYPE_ASPEED_2700_SLI`, `TYPE_ASPEED_2700_SLIIO`.
- **Dependencies:** SysBus MMIO device, QOM inheritance, trace hooks.
- **Integration role:** Provides MMIO endpoints needed by AST2700 platform wiring; mostly register storage.
- **Risks:** No functional side effects beyond storing values; no reset defaults; limited fidelity.
- **Study notes:** Check `aspeed_sli.h` for register count/layout and whether firmware expects reset values.

## `sources/virtualization-containers/qemu/hw/misc/aspeed_xdma.c`
- **Purpose:** ASPEED XDMA controller with command-queue pointer handling and completion IRQ behavior.
- **Important symbols/config:** `cmdq_{endp,wrp,rdp}` offsets via class fields, magic `XDMA_BMC_CMDQ_RDP_MAGIC`, interrupt ctrl/status masks and completion bits.
- **Dependencies:** `qemu_irq`, SysBus MMIO, class-specialized register maps for AST2400/2500/2600.
- **Integration role:** Lets guest driver program command queue pointers and receive completion interrupts.
- **Risks:** Highly behavioral model (not true DMA engine); out-of-range writes silently ignored; no bounds/error logging for most invalid accesses.
- **Study notes:** Follow `aspeed_xdma_write()` branches; class init is where SoC register map differences are injected.

## `sources/virtualization-containers/qemu/hw/misc/auxbus.c`
- **Purpose:** VESA DisplayPort AUX bus framework with AUX transactions plus AUX-to-I2C bridging.
- **Important symbols/config:** `AUXBus`, `AUXSlave`, private `AUXTOI2CState`, `aux_request()` command switch (`READ/WRITE_AUX`, `READ/WRITE_I2C`, MOT modes).
- **Dependencies:** QEMU bus framework (`BusClass`), `AddressSpace` for AUX MMIO forwarding, I2C core APIs.
- **Integration role:** Shared infrastructure for DP AUX-capable devices and tunneled I2C-over-AUX operations.
- **Risks:** MOT transaction statefulness (`last_i2c_address`, `last_transaction`) can diverge if caller sequence is odd; limited command coverage.
- **Study notes:** Read with `hw/misc/auxbus.h`; this file is infrastructure, not a specific hardware endpoint.

## `sources/virtualization-containers/qemu/hw/misc/avr_power.c`
- **Purpose:** 8-bit AVR power-reduction mask register model producing 8 IRQ outputs.
- **Important symbols/config:** single-byte MMIO register, `s->val`, per-bit `qemu_set_irq`.
- **Dependencies:** SysBus MMIO + IRQ lines, trace points.
- **Integration role:** Feeds other AVR peripherals with enable/disable mask bits.
- **Risks:** Very strict access assumptions (`assert(size==1, offset==0)`), so unexpected access patterns abort in debug builds.
- **Study notes:** Straightforward latch-to-IRQs pattern; good starter file for tiny QEMU MMIO devices.

## `sources/virtualization-containers/qemu/hw/misc/axp2xx.c`
- **Purpose:** I2C PMU emulation for AXP209 and AXP221 using register array presets.
- **Important symbols/config:** `AXP2xxI2CState.regs/ptr/count`, model-specific `reset_enter` hooks, I2C callbacks `event/recv/send`.
- **Dependencies:** I2C slave framework, resettable class, migration.
- **Integration role:** Provides PMU register behavior expected by boot firmware/kernel power code.
- **Risks:** `NR_REGS` is `0xff` (255); TX path writes `regs[s->ptr++]` without bounds check, so pointer misuse can overrun.
- **Study notes:** Most behavior is reset defaults + raw register read/write; realism depends on those initial register values.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_cprman.c`
- **Purpose:** Broadcom CPRMAN clock-tree model (PLLs, PLL channels, muxes, DSI0HSCK mux) with dynamic clock propagation.
- **Important symbols/config:** component types (`TYPE_CPRMAN_PLL`, `_CHANNEL`, `_CLOCK_MUX`), register-backed update functions (`pll_update`, `pll_channel_update`, `clock_mux_update`), write password gate.
- **Dependencies:** QEMU clock framework (`Clock`, `clock_set_source`, `clock_update_hz`), child object composition, VMState.
- **Integration role:** Central clock provider for BCM2835 peripherals and board timing behavior.
- **Risks:** Large behavior surface; unsupported or approximate fields can skew derived peripheral rates.
- **Study notes:** Understand init tables in `bcm2835_cprman_internals.h`; this file is wiring/execution engine around those tables.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_mbox.c`
- **Purpose:** Raspberry Pi ARM<->VC mailbox transport with channelized shared-memory handoff and IRQ signaling.
- **Important symbols/config:** two mailbox FIFOs (`mbox[0]`,`mbox[1]`), status/config bits (`ARM_MS_*`, `ARM_MC_*`), `available[]` GPIO inputs for child-channel pending signals.
- **Dependencies:** SysBus MMIO + IRQ + GPIO input lines, physical memory access (`ldl_le_phys/stl_le_phys`), migration.
- **Integration role:** Core interprocessor communication path used by property mailbox and other VC services.
- **Risks:** Partial feature set; some config/error bits not fully modeled; recursive IRQ-update avoided via `mbox_irq_disabled` guard.
- **Study notes:** Pair with `bcm2835_property.c` to understand full property-request roundtrip.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_mphi.c`
- **Purpose:** Minimal BCM2835 MPHI emulation primarily to provide expected FIQ/IRQ behavior for USB driver paths.
- **Important symbols/config:** few registers (`outdda/outddb/ctrl/intstat/swirq`), IRQ raise/lower based on bit tests.
- **Dependencies:** SysBus MMIO + IRQ, VMState.
- **Integration role:** Compatibility shim for software expecting MPHI interrupt side effects.
- **Risks:** Intentionally incomplete; unknown-register accesses only log unimplemented.
- **Study notes:** This is a pragmatic stub, not full hardware emulation.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_powermgt.c`
- **Purpose:** BCM2835 power management block handling watchdog/reset control and guest-triggered reset/shutdown.
- **Important symbols/config:** password check (`0x5a000000`), `R_RSTC/R_RSTS/R_WDOG`, poweroff signature `V_RSTS_POWEROFF`.
- **Dependencies:** SysBus MMIO, runstate APIs (`qemu_system_reset_request`, `qemu_system_shutdown_request`), VMState.
- **Integration role:** Converts firmware/kernel PM writes into QEMU VM lifecycle actions.
- **Risks:** WDOG/RSTS mostly stored/logged, not deeply modeled.
- **Study notes:** Behavior is small but high-impact because it drives VM reset/poweroff semantics.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_property.c`
- **Purpose:** Implements Raspberry Pi mailbox property-tag protocol (firmware-like services: clocks, framebuffer, OTP, command line, etc.).
- **Important symbols/config:** `bcm2835_property_mbox_push()` tag dispatcher, DMA-side buffer parsing/writes, links to framebuffer (`fb`), OTP, DMA memory region.
- **Dependencies:** mailbox definitions, DMA/address-space helpers, framebuffer/OTP subdevices, IRQ.
- **Integration role:** Main firmware ABI endpoint for guest bootloaders/kernels on RPi machines.
- **Risks:** Many tags NYI/approximate; parser trusts guest-provided layout lengths; reentrancy explicitly enabled (`disable_reentrancy_guard = true`) due call graph.
- **Study notes:** Critical file for RPi boot compatibility; cross-check supported tags with firmware docs and guest expectations.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_rng.c`
- **Purpose:** BCM2835 RNG device returning host-generated random words.
- **Important symbols/config:** `get_random_bytes()` via `qemu_guest_getrandom_nofail`, simple `rng_ctrl`/`rng_status` handling.
- **Dependencies:** SysBus MMIO, guest-random API, VMState.
- **Integration role:** Provides entropy source to guest OS with minimal register behavior.
- **Risks:** No FIFO/interrupt timing semantics; fatal on randomness backend failure.
- **Study notes:** Simple correctness-over-fidelity design.

## `sources/virtualization-containers/qemu/hw/misc/bcm2835_thermal.c`
- **Purpose:** Dummy thermal sensor returning fixed 25°C-equivalent ADC value.
- **Important symbols/config:** `CTL` and `STAT` register fields via `registerfields.h`, conversion constants `THERMAL_OFFSET_C`/`THERMAL_COEFF`.
- **Dependencies:** SysBus MMIO, VMState, register field macros.
- **Integration role:** Satisfies guest thermal driver probing without dynamic thermal model.
- **Risks:** Static temperature; no interrupt/status evolution besides fixed valid bit.
- **Study notes:** Good example of tiny registerfield-based device model.

## `sources/virtualization-containers/qemu/hw/misc/debugexit.c`
- **Purpose:** ISA debug-exit port device used by tests/guests to terminate QEMU with exit code.
- **Important symbols/config:** write handler computes shutdown code `(val << 1) | 1`, props `iobase`/`iosize`.
- **Dependencies:** ISA device framework, runstate shutdown API.
- **Integration role:** Test harness integration (guest signals pass/fail via I/O write).
- **Risks:** Any guest write triggers shutdown; should only be enabled intentionally.
- **Study notes:** Standard QEMU testing utility device.

## `sources/virtualization-containers/qemu/hw/misc/djmemc.c`
- **Purpose:** Register-bag model of Macintosh Quadra/Centris `djMEMC` memory/interrupt controller.
- **Important symbols/config:** bank/interleave/config/refresh register offsets, big-endian 32-bit MMIO.
- **Dependencies:** SysBus MMIO, resettable class, VMState, trace/log.
- **Integration role:** Supplies expected config register interface for machine models using djMEMC.
- **Risks:** No functional memory-controller side effects beyond storing registers.
- **Study notes:** Emphasis is compatibility with software register accesses, not hardware behavior.

## `sources/virtualization-containers/qemu/hw/misc/eccmemctl.c`
- **Purpose:** Sun4m ECC memory controller model (MCC/EMC/SMC variants), including optional diagnostic MMIO for MCC.
- **Important symbols/config:** `version` property selects masks/behavior, register sets `MER/MDR/MFSR/...`, IRQ cleared on `MFSR` write.
- **Dependencies:** SysBus MMIO + IRQ, big-endian register accesses, migration.
- **Integration role:** Platform controller support for SPARC sun4m machine emulation.
- **Risks:** Likely bug: `ECC_ECR1` read/write both map to `regs[ECC_ECR0]` in handlers.
- **Study notes:** Compare with sun4m docs for mask correctness; variant behavior pivots on `version`.

## `sources/virtualization-containers/qemu/hw/misc/edu.c`
- **Purpose:** Educational PCI device demonstrating MMIO, IRQ/MSI, DMA, timers, and worker thread synchronization.
- **Important symbols/config:** factorial engine (`fact`, `status`, worker thread), DMA registers (`src/dst/cnt/cmd`), IRQ bits (`FACT_IRQ`, `DMA_IRQ`), `dma_mask` property.
- **Dependencies:** PCI core, MSI, PCI DMA APIs, QEMU timer/thread/atomic primitives.
- **Integration role:** Teaching/testing device for driver development and QEMU internals.
- **Risks:** Factorial arithmetic overflows naturally; DMA “range check” only logs; thread/timer interactions rely on proper status polling.
- **Study notes:** Rich reference for concurrency patterns in device models (`qatomic`, condition vars, async IRQ).

## `sources/virtualization-containers/qemu/hw/misc/empty_slot.c`
- **Purpose:** Emulates unmapped-but-known “empty slot” regions by providing inert MMIO sink/source.
- **Important symbols/config:** `empty_slot_init(name, addr, slot_size)`, configurable `size`/`name`, overlap mapping priority.
- **Dependencies:** SysBus MMIO, tracing.
- **Integration role:** Prevents hard-unmapped behavior for absent optional devices in legacy machine maps.
- **Risks:** Reads return zero (may hide software bugs); only traces accesses.
- **Study notes:** Utility/helper device, often instantiated by board code not user directly.

## `sources/virtualization-containers/qemu/hw/misc/exynos4210_clk.c`
- **Purpose:** Minimal Exynos4210 clock-controller register model with a small subset of PLL-related registers.
- **Important symbols/config:** table-driven register descriptors (`offset/reset_value`), fixed MMIO span `0x15104`.
- **Dependencies:** SysBus MMIO, VMState, logging.
- **Integration role:** Lets guest read/write expected CCM registers during boot/clock setup.
- **Risks:** Sparse functional modeling (no derived clock outputs); logs “Clock init” as `LOG_GUEST_ERROR`, which is noisy/misclassified.
- **Study notes:** Mostly register retention model.

## `sources/virtualization-containers/qemu/hw/misc/exynos4210_pmu.c`
- **Purpose:** Exynos4210 PMU register-space emulation (large table), mainly as persistent register store with poweroff hook.
- **Important symbols/config:** huge reset table, `PS_HOLD_CONTROL` bit 8 triggers shutdown when cleared, `INFORMx` support.
- **Dependencies:** SysBus MMIO, VMState, runstate shutdown API.
- **Integration role:** Supports boot flows (secondary CPU hold pen via INFORM regs) and guest poweroff semantics.
- **Risks:** Behavior mostly memory-like; many PMU side effects not modeled.
- **Study notes:** Strong compatibility-by-reset-values approach.

## `sources/virtualization-containers/qemu/hw/misc/exynos4210_rng.c`
- **Purpose:** Exynos pseudo-RNG polling-mode model producing host random values once seeded/started.
- **Important symbols/config:** seed registers (`SEED_IN[0..4]`), status bits (`SEED_SETTING_DONE`, `PRNG_DONE`), control bits (`PRNG`, `START_INIT`), output `PRNG[0..4]`.
- **Dependencies:** SysBus MMIO, guest-random API, VMState.
- **Integration role:** Exposes PRNG register workflow expected by Exynos software.
- **Risks:** Ignores actual seed value (always true randomness), which may diverge from deterministic hardware expectations.
- **Study notes:** Good example of preserving programming model while simplifying crypto internals.

## `sources/virtualization-containers/qemu/hw/misc/grlib_ahb_apb_pnp.c`
- **Purpose:** GRLIB AHB/APB Plug-and-Play ROM-style descriptor devices with helper APIs to populate entries.
- **Important symbols/config:** `grlib_ahb_pnp_add_entry()`, `grlib_apb_pnp_add_entry()`, bitfield packing for vendor/device/version/irq/address/mask/type.
- **Dependencies:** SysBus MMIO, big-endian subword extraction, trace/log.
- **Integration role:** Provides discoverable bus topology metadata for LEON/GRLIB software.
- **Risks:** Writes unimplemented; descriptor overflow guarded only by `assert()` (debug-time).
- **Study notes:** Board code must call add-entry helpers correctly for accurate device discovery.

## `sources/virtualization-containers/qemu/hw/misc/i2c-echo.c`
- **Purpose:** Example async I2C slave: captures up to 3 bytes, then initiates asynchronous echo transaction as bus master.
- **Important symbols/config:** state machine (`IDLE/START_SEND/ACK`), bottom-half callback, `i2c_*_async` APIs, 3-byte buffer.
- **Dependencies:** I2C core + async bus-master support, BH scheduling.
- **Integration role:** Demonstration/reference device for asynchronous I2C behavior patterns.
- **Risks:** Tiny fixed buffer (3 bytes); limited protocol semantics.
- **Study notes:** Useful for learning cross-role device behavior (slave receiving then master transmitting).

## `sources/virtualization-containers/qemu/hw/misc/imx25_ccm.c`
- **Purpose:** Partial i.MX25 clock control module model focused on deriving clock frequencies needed by peripherals.
- **Important symbols/config:** computed clocks (`MPLL`, `MCU`, `AHB`, `IPG`), reset register defaults, `IMXCCMClass.get_clock_frequency`.
- **Dependencies:** base `IMX_CCM` framework, PLL helper `imx_ccm_calc_pll`, SysBus MMIO, VMState.
- **Integration role:** Provides runtime clock rates consumed by other i.MX25 device models.
- **Risks:** Many registers writable without access restrictions; functionality intentionally partial.
- **Study notes:** Clock formulas are the key; register naming helper aids trace/debug.

## `sources/virtualization-containers/qemu/hw/misc/imx31_ccm.c`
- **Purpose:** Partial i.MX31 CCM model for core bus clock derivation and register compatibility.
- **Important symbols/config:** PLL reference selection logic (`CCMR` bits), `MPLL` and derived `IPG` frequency path, masked writes for selected registers.
- **Dependencies:** `IMX_CCM` base class, PLL helper, SysBus MMIO, VMState.
- **Integration role:** Supplies clock frequencies for i.MX31 peripherals (not full CCM behavior).
- **Risks:** Unsupported register accesses logged as guest error; many SoC clock details omitted.
- **Study notes:** Compare with i.MX25 model to see shared abstraction and differing formulas.

## `sources/virtualization-containers/qemu/hw/misc/imx6_ccm.c`
- **Purpose:** i.MX6 CCM + CCM_ANALOG model with register storage and enough PLL/PFD-derived clock math for peripheral timing.
- **Important symbols/config:** two register banks (`ccm[]`, `analog[]`), `_SET/_CLR/_TOG` alias semantics, derived clocks (`periph`, `AHB`, `IPG`, `PER`), reset defaults.
- **Dependencies:** `IMX_CCM` base, trace hooks, container `MemoryRegion` with CCM at `0x0` and analog at `0x4000`.
- **Integration role:** Central timing source for i.MX6 SoC device models.
- **Risks:** Broadly permissive writes; not all hardware constraints/lock behavior modeled.
- **Study notes:** Key complexity is in analog PLL/PFD calculations and selection mux fields.

## `sources/virtualization-containers/qemu/hw/misc/imx6_src.c`
- **Purpose:** i.MX6 System Reset Controller handling SRC registers plus CPU bring-up/reset/off operations.
- **Important symbols/config:** `SRC_SCR` control bits (`COREn_ENABLE`, `COREn_RST`), boot address GPRs (`SRC_GPR3..8`), deferred reset-bit clear via `async_run_on_cpu`.
- **Dependencies:** ARM power-control helpers (`arm_set_cpu_on/off`, `arm_reset_cpu`), SysBus MMIO, VMState, BQL/CPU async callbacks.
- **Integration role:** Critical SMP control path for secondary-core startup and software reset in i.MX6 machines.
- **Risks:** Assumes direct branch to GPR-provided start address (skips real ROM flow); only partial non-CPU block reset behavior (IPU reset bits are faked).
- **Study notes:** This file is high-value for understanding QEMU’s multi-core lifecycle wiring on ARM boards.

