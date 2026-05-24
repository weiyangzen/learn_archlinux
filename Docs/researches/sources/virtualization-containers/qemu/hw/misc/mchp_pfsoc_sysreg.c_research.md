# Research: sources/virtualization-containers/qemu/hw/misc/mchp_pfsoc_sysreg.c

Source group: `group-036277-17086e6bfbf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/misc/max78000_gcr.c`
- **Purpose**: Emulates MAX78000 Global Control Registers (GCR): reset control, clock/power regs, SRAM zeroization, and misc status/ECC regs.
- **Important symbols/config**: `max78000_gcr_read/write`, `max78000_gcr_reset_hold`; register offsets like `RST0`, `CLKCTRL`, `MEMZ`; reset bits (`SYSTEM_RESET`, `PERIPHERAL_RESET`, `SOFT_RESET`, `UARTx_RESET`, `TRNG_RESET`, `AES_RESET`); link properties for `sram`, `uart0/1/2`, `trng`, `aes`.
- **Dependencies**: QEMU reset/runstate APIs, `address_space_write()` for SRAM clearing, linked child devices (`max78000_uart`, `max78000_trng`, `max78000_aes`), migration via `vmstate_max78000_gcr`.
- **Integration role**: Central SoC control block that coordinates global/peripheral resets and models clock-ready behavior; sysbus MMIO size `0x400`.
- **Risks**: Many reset paths are TODO/incomplete; `MEMZ` writes zero RAM but does not persist `s->memz`; clock/power behavior mostly static (always-ready simplification) may hide firmware timing issues.
- **Study notes**: Good reference for how QEMU links one control IP to multiple peripherals and uses guest writes to trigger `device_cold_reset()` and system reset.

## `sources/virtualization-containers/qemu/hw/misc/max78000_icc.c`
- **Purpose**: Minimal MAX78000 instruction cache controller model.
- **Important symbols/config**: Registers `ICC_INFO`, `ICC_SZ`, `ICC_CTRL`, `ICC_INVALIDATE`; `ICC_CTRL` write keeps bit16 set and only tracks enable bit0.
- **Dependencies**: Basic sysbus MMIO and VM migration (`info/sz/ctrl`).
- **Integration role**: Provides boot-visible cache-control register interface expected by firmware.
- **Risks**: Invalidate is a no-op; no true cache semantics/timing; may pass software probing but not cache-coherency-sensitive code.
- **Study notes**: Pattern for “register-compatible but functionally shallow” device stubs.

## `sources/virtualization-containers/qemu/hw/misc/max78000_trng.c`
- **Purpose**: MAX78000 TRNG model generating random data on-demand.
- **Important symbols/config**: `CTRL`, `STATUS`, `DATA`; `RND_IE` interrupt enable; read of `DATA` uses `qemu_guest_getrandom_nofail`.
- **Dependencies**: IRQ line (`sysbus_init_irq`), guest RNG API, migration (`ctrl/status/data`).
- **Integration role**: Entropy source with immediate availability semantics and interrupt signaling.
- **Risks**: `STATUS` is hardcoded `1`; generation modeled as zero-latency; AES keygen TODO; behavior may differ from real hardware pacing/flags.
- **Study notes**: Demonstrates “always-ready producer” IRQ modeling.

## `sources/virtualization-containers/qemu/hw/misc/mchp_pfsoc_dmc.c`
- **Purpose**: Emulates Microchip PolarFire SoC DDR-related submodules (DDR SGMII PHY and DDR CFG) enough for firmware training/init flow.
- **Important symbols/config**: Key offsets like `SGMII_PHY_TRAINING_STATUS`, `CFG_STAT_DFI_INIT_COMPLETE`; static returns emulate training progress/completion.
- **Dependencies**: Sysbus MMIO; heavy use of `LOG_UNIMP` for unimplemented accesses.
- **Integration role**: Boot-enablement stub so HSS DDR init code sees expected state transitions.
- **Risks**: Mostly read stubs, writes ignored; static/trivial training model may break with stricter firmware revisions.
- **Study notes**: Comments point directly to HSS functions (`ddr_setup()`, etc.) used as behavioral contract.

## `sources/virtualization-containers/qemu/hw/misc/mchp_pfsoc_ioscb.c`
- **Purpose**: Container model for many PolarFire IOSCB submodules with selective behavior.
- **Important symbols/config**: Large subregion map under `0x3000_0000`; functional pieces: PLL lock read (`PLL_CTRL` bit25), DDR IO calib complete, control service regs (`SERVICES_CR/SR`) and IRQ raise.
- **Dependencies**: Nested `MemoryRegion` container/subregions; IRQ API.
- **Integration role**: Provides address map presence plus minimal status/interrupt hooks required by firmware.
- **Risks**: Most submodules are dummy (`LOG_UNIMP`); service completion modeled as failure code path (`1`) by design; functional fidelity is limited.
- **Study notes**: Useful example of building a large SoC fabric via subregion composition.

## `sources/virtualization-containers/qemu/hw/misc/mchp_pfsoc_sysreg.c`
- **Purpose**: PolarFire SYSREG block with minimal reset/message behaviors.
- **Important symbols/config**: `MSS_RESET_CR` (guest reset when value `0xdead`), `ENVM_CR` (read bit6), `MESSAGE_INT` write lowers IRQ.
- **Dependencies**: Runstate reset request, sysbus IRQ/MMIO.
- **Integration role**: Bridges firmware reset and inter-CPU/message interrupt handling expectations.
- **Risks**: Narrow register coverage; most accesses unimplemented.
- **Study notes**: Minimal but high-impact control-path emulation.

## `sources/virtualization-containers/qemu/hw/misc/meson.build`
- **Purpose**: Build integration map for `hw/misc` device sources.
- **Important symbols/config**: Conditional compilation via `system_ss.add(when: 'CONFIG_*')`; includes all devices in this work item (`CONFIG_MAX78000_*`, `CONFIG_MCHP_PFSOC_*`, `CONFIG_NPCM*`, `CONFIG_MOS6522`, etc.).
- **Dependencies**: QEMU Meson feature/config symbols from Kconfig/configure.
- **Integration role**: Determines whether device models are linked into system emulators.
- **Risks**: Misconfigured `CONFIG_*` silently excludes devices; stub usage (`mos6522-stub.c`) depends on config path.
- **Study notes**: Start here when tracing “why device type not found at runtime”.

## `sources/virtualization-containers/qemu/hw/misc/mips_cmgcr.c`
- **Purpose**: MIPS Cluster Global Control Registers (GCR) model, including dynamic base relocation and VP control registers.
- **Important symbols/config**: `update_gcr_base`, `update_cpc_base`, `update_gic_base`; per-VP state (`vps[]`, `other`, `reset_base`); offsets for CLCB/COCB/GIC/CPC status.
- **Dependencies**: CPU iteration (`CPU_FOREACH`), CP0 updates (`CP0_CMGCRBase`), linked CPC/GIC memory regions, VMState (currently only `cpc_base` migrated).
- **Integration role**: Control-plane for MIPS multi-VP cluster, ties CPU exception base and optional GIC/CPC placement.
- **Risks**: Migration coverage is partial (many fields not serialized); uses `current_cpu`; unimplemented offsets log only.
- **Study notes**: Core file for understanding MIPS VP boot/reset topology in QEMU.

## `sources/virtualization-containers/qemu/hw/misc/mips_cpc.c`
- **Purpose**: MIPS Cluster Power Controller (CPC) managing VP run/halt state.
- **Important symbols/config**: `cpc_run_vp`, `cpc_stop_vp`, `vp_running` bitmask, properties `num-vp`, `vp-start-running`.
- **Dependencies**: Asynchronous CPU reset kick (`async_safe_run_on_cpu`), CPU halt interrupts, VMState for `vp_running`.
- **Integration role**: Runtime control of thread/VP bring-up and stop from CPC MMIO writes.
- **Risks**: Simplified model; no deeper power states; validate error message references possibly wrong field (`s->vp_running` in one format string).
- **Study notes**: Clean reference for CPU control via bitmask registers.

## `sources/virtualization-containers/qemu/hw/misc/mips_itu.c`
- **Purpose**: Rich MIPS ITU (inter-thread communication) emulation with FIFO/semaphore cells, blocking semantics, and dynamic region remap.
- **Important symbols/config**: Tag map `ITCAddressMap`, `itc_reconfigure`, ITC views (`BYPASS`, `CONTROL`, `EF_SYNC/TRY`, `PV_SYNC/TRY`, `PV_ICR0`), cell tags (`E/F/T/FIFO/FIFOPtr`), error signaling via `icr0`.
- **Dependencies**: CPU halt/wake (`CPU_INTERRUPT_WAKE`, `EXCP_HLT`), memory region transaction APIs, object properties (`num-fifo`, `num-semaphores`).
- **Integration role**: Provides synchronization/message primitives across MIPS VPs with architected blocking behavior.
- **Risks**: Blocking paths halt vCPU and exit loop (correct but subtle); invalid access sizes raise DBE; complexity makes migration/state bugs costly.
- **Study notes**: One of the more behaviorally complete misc devices; good for studying QEMU thread-blocking device semantics.

## `sources/virtualization-containers/qemu/hw/misc/mos6522-stub.c`
- **Purpose**: HMP stub when MOS6522 support is not built.
- **Important symbols/config**: `hmp_info_via()` prints unavailability message.
- **Dependencies**: Monitor/HMP only.
- **Integration role**: Keeps monitor command available with graceful message in no-device builds.
- **Risks**: None beyond feature absence.
- **Study notes**: Companion to `meson.build` stub wiring.

## `sources/virtualization-containers/qemu/hw/misc/mos6522.c`
- **Purpose**: Full MOS6522 VIA core emulation (registers, timers, IRQs, GPIO lines, monitor introspection).
- **Important symbols/config**: `mos6522_read/write`, timer helpers, IFR/IER interrupt logic, edge-detect on CA/CB lines, `qmp_x_query_via`/`hmp_info_via`, property `frequency`.
- **Dependencies**: QEMU virtual clock/timers, GPIO in/out, VMState for registers+timers, subclass hooks (`MOS6522DeviceClass` port/timer callbacks).
- **Integration role**: Reusable abstract VIA device used by board-specific implementations; models key 6522 timing/IRQ behavior.
- **Risks**: Some modes/handshake paths are unimplemented or partial; timer corner cases are intricate; incorrect frequency setup can skew behavior.
- **Study notes**: Strong example of abstract device class + overridable methods in QOM.

## `sources/virtualization-containers/qemu/hw/misc/mps2-fpgaio.c`
- **Purpose**: ARM MPS2 AN505 FPGAIO block (LEDs, clocks/counters, misc board controls).
- **Important symbols/config**: Registers `LED0`, `CLK1HZ`, `CLK100HZ`, `COUNTER`, `PRESCALE`, `PSCNTR`; `resync_counter()` implements prescaler/counter evolution.
- **Dependencies**: LED helper devices, virtual clock time math, VMState v3.
- **Integration role**: Board-level peripheral/control block for MPS2 platform models.
- **Risks**: Several controls are “read-as-written”/unimplemented; counter math is nontrivial and easy to regress.
- **Study notes**: Good timer-state modeling pattern without per-tick timers.

## `sources/virtualization-containers/qemu/hw/misc/mps2-scc.c`
- **Purpose**: ARM MPS2 SCC model with board-variant register presence and SYS_CFG transaction channel.
- **Important symbols/config**: `CFG0..CFG7` conditional availability (`have_cfg*()`), `CFGCTRL/CFGSTAT` START/WRITE flow, oscillator config array `oscclk`.
- **Dependencies**: LED devices, remap GPIO out, VMState with conditional subsection (`cfg7_needed`).
- **Integration role**: Exposes board config registers and clock-source config used by firmware/boot code.
- **Risks**: Behavior depends heavily on `id`/part number; typo-like assignment in `A_CFG7` path writes `cfg6`; many board-specific TODOs.
- **Study notes**: Useful for studying variant-specific register maps under one device type.

## `sources/virtualization-containers/qemu/hw/misc/msf2-sysreg.c`
- **Purpose**: SmartFusion2 system register block with PLL/divider-related defaults.
- **Important symbols/config**: `msf2_divbits()`, reset initialization of `MSSDDR_PLL_STATUS*` and `MSSDDR_FACC1_CR`; APB divisor properties (`apb0divisor`, `apb1divisor`).
- **Dependencies**: VMState of full register array, realize-time validation (`power-of-2` divisors <= 32).
- **Integration role**: Minimal SoC sysreg exposure so firmware sees plausible clock/config state.
- **Risks**: Remapping registers logged but unsupported; wide register write passthrough may over-accept unsupported behaviors.
- **Study notes**: Shows property-driven reset value derivation.

## `sources/virtualization-containers/qemu/hw/misc/npcm7xx_mft.c`
- **Purpose**: NPCM7xx MFT (fan tach capture/timer) module emulation.
- **Important symbols/config**: Mixed-width regs (8/16-bit enforced by `accepts` callback), capture pipeline (`npcm7xx_mft_compute_cnt`, `npcm7xx_mft_capture`), clocks `clock-in/clock1/clock2`, GPIO input `duty`, per-fan `max_rpm[*]`.
- **Dependencies**: PWM module constants (`NPCM7XX_PWM_MAX_DUTY`), qdev-clock framework, IRQ line, VMState with clocks/regs/duty/rpm.
- **Integration role**: Converts PWM duty + max RPM model into captured CNT values and interrupt flags for BMC firmware fan monitoring logic.
- **Risks**: Undefined mode behavior ignored unless MODE5; modeled RPM math simplifies physical behavior; frequent capture recomputation on many writes.
- **Study notes**: Strong example of cross-device integration via GPIO + clocks rather than direct calls.

## `sources/virtualization-containers/qemu/hw/misc/npcm7xx_pwm.c`
- **Purpose**: NPCM7xx PWM controller model for 4 channels with derived duty/frequency outputs.
- **Important symbols/config**: Channel regs `CNRx/CMRx/PCR/PPR/CSR`; running/inverted state per channel; properties exposed as read-only object props `freq[*]`, `duty[*]`; GPIO out `duty-gpio-out`.
- **Dependencies**: Input clock from qdev-clock, IRQ lines per PWM channel, VMState for module + per-channel state.
- **Integration role**: Produces fan-control-like duty signals consumed by other devices (notably MFT).
- **Risks**: Interrupt/status regs (`PIER/PIIR/PWDR`) mostly unimplemented; errors logged but clamped behavior may mask guest bugs.
- **Study notes**: Good pattern for computed-output peripherals with internal state machines.

## `sources/virtualization-containers/qemu/hw/misc/npcm7xx_rng.c`
- **Purpose**: NPCM7xx RNG model with enable/mode gating and data-valid semantics.
- **Important symbols/config**: `RNGCS` (`RNGE`, `DVALID`, `CLKP` field), `RNGD`, `RNGMODE` requiring `NORMAL` (`0x02`) for operation.
- **Dependencies**: `qemu_guest_getrandom`, VMState for 3 register bytes.
- **Integration role**: Low-footprint entropy source for NPCM firmware.
- **Risks**: Only 1-byte data path; no timing/interrupt model; unsupported accesses mostly just log.
- **Study notes**: Clear read-side lazy-fill pattern for DVALID generation.

## `sources/virtualization-containers/qemu/hw/misc/npcm_clk.c`
- **Purpose**: Complex NPCM7xx/8xx clock control block with PLLs, muxes, dividers, watchdog-reset inputs, and exported clocks.
- **Important symbols/config**: Large register enums and cold-reset tables (7xx/8xx); clock converter child types (`PLL`, `SEL`, `DIVIDER`); init metadata tables (`pll_init_info_list`, `sel_init_info_list`, `divider_init_info_list`); reset counters (`SECCNT`, `CNTR25M`).
- **Dependencies**: qdev-clock framework, watchdog action API, child device realization, VMState with post-load recalculation.
- **Integration role**: Central clock tree source for many NPCM peripherals; dynamically recomputes derived clocks on register writes.
- **Risks**: High complexity; PLL lock/loss behavior simplified; broad update calls can hide per-register sequencing nuances; correctness depends on metadata tables.
- **Study notes**: Key file for understanding how QEMU models full SoC clock topology as composable child objects.

## `sources/virtualization-containers/qemu/hw/misc/npcm_gcr.c`
- **Purpose**: NPCM7xx/8xx Global Control Registers with SoC variant-specific maps, reset defaults, and DRAM-size-derived boot fields.
- **Important symbols/config**: Variant register enums/tables; `npcm_gcr_realize()` validates linked `dram-mr` size and sets reset fields (`INTCR3` GMMAP bits, 8xx `SCRPAD_B`); supports 4-byte and selective 8-byte accesses.
- **Dependencies**: Property link to DRAM `MemoryRegion`, VMState of full register array, class inheritance (`TYPE_NPCM_GCR` abstract + 7xx/8xx subclasses).
- **Integration role**: Boot-critical strap/status block used by firmware for DRAM and module state discovery.
- **Risks**: Behavior relies on bootloader assumptions noted in comments; write semantics vary per register (RO, W1C, W1S); access filtering for 8-byte ops is strict and easy to misuse.
- **Study notes**: Important for compatibility debugging between QEMU and vendor U-Boot boot blocks.

## `sources/virtualization-containers/qemu/hw/misc/nrf51_rng.c`
- **Purpose**: nRF51 RNG with task/event model, interrupt enable, and optional filter timing.
- **Important symbols/config**: Task regs `START/STOP`, event `VALRDY`, shortcuts (`VALRDY->STOP`), `INTENSET/CLR`, `CONFIG.DECEN`; timer-driven byte generation.
- **Dependencies**: QEMU microsecond timer, guest random API, task/event GPIO endpoints (`tep_start/tep_stop`, `eep_valrdy`), VMState for control bits.
- **Integration role**: Emulates Nordic peripheral style (tasks/events + IRQ), enabling firmware driver behavior.
- **Risks**: VMState excludes current `value`; periodic timing is modeled, not entropy hardware detail.
- **Study notes**: Good reference for Nordic task/event peripheral architecture in QEMU.

## `sources/virtualization-containers/qemu/hw/misc/omap_clk.c`
- **Purpose**: Legacy OMAP1 clock tree model using static `struct clk` graph with parent/child propagation and user notifications.
- **Important symbols/config**: Huge static clock definitions with SoC flags (`CLOCK_IN_OMAP*`, `ALWAYS_ENABLED`), functions `omap_clk_update`, `omap_clk_rate_update`, `omap_clk_reparent`, `omap_clk_setrate`.
- **Dependencies**: OMAP MPU state helpers (`cpu_is_omap*`), IRQ callbacks to clock users.
- **Integration role**: Foundational clock framework for OMAP1 subsystem device timing/enabling.
- **Risks**: Supports only some OMAP variants (`omap_clk_init` currently handles 310/1510 path); many hardcoded assumptions and legacy style.
- **Study notes**: Distinct from modern qdev-clock approach; useful historical comparison.

## `sources/virtualization-containers/qemu/hw/misc/pc-testdev.c`
- **Purpose**: ISA test device for x86/KVM unit tests (I/O, MMIO, IRQ lines, flush page behavior).
- **Important symbols/config**: Regions at fixed ISA I/O and phys addresses (`0xe0`, `0xe4`, `0xe8`, `0x2000`, `0xff000000`); `ioport_data` partial-width handling; `flush` write triggers host page mprotect cycle.
- **Dependencies**: ISA bus APIs, CPU physical memory map/unmap, optional POSIX `mprotect`.
- **Integration role**: Validation harness for emulator/hypervisor behavior rather than production hardware emulation.
- **Risks**: Test-oriented semantics (not realistic device); `test_iomem_write` writes twice (memcpy then byte assignment) by design/quirk.
- **Study notes**: Useful when diagnosing KVM unit-test expectations around interrupts and memory behavior.

## `sources/virtualization-containers/qemu/hw/misc/pci-testdev.c`
- **Purpose**: PCI test device for eventfd and I/O path validation (MMIO + PIO modes, datamatch/wildcard/no-eventfd cases).
- **Important symbols/config**: `PCITestDevHdr` protocol, `IOTest` array across type/test combinations, eventfd registration via `memory_region_add_eventfd`, optional extra BAR2 (`membar`, `membar-backed` properties).
- **Dependencies**: PCI core, event notifier API, KVM ioeventfd plumbing.
- **Integration role**: Exerciser for PCI I/O/eventfd infrastructure and regression testing.
- **Risks**: Test-only behavior; relies on strict offsets/protocol; wildcard semantics differ by MMIO/PIO size.
- **Study notes**: Good source for minimal ioeventfd wiring patterns in QEMU PCI devices.

