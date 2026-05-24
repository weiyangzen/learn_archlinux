# Research: sources/virtualization-containers/qemu/hw/timer/cmsdk-apb-dualtimer.c

Source group: `group-036331-d45ea50f6428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/timer/Kconfig`
- **Purpose:** Build-time feature switches for QEMU timer devices in `hw/timer`.
- **Important config:** Many devices are plain `bool`; several `select PTIMER` (`ARM_TIMER`, `ARM_MPTIMER`, `ALLWINNER_A10_PIT`, `CMSDK_*`, `SH_TIMER`) to ensure core ptimer support.
- **Notable split:** `HPET` selects `HPET_C` when `!HAVE_RUST`, otherwise `X_HPET_RUST`; this is the C/Rust implementation gate.
- **Dependencies:** `I8254` depends on `ISA_BUS`; `HPET` defaults `y if PC`.
- **Integration role:** Central wiring point between machine families and timer backends.
- **Risk/study note:** `select` can force-enable dependencies; useful for coverage, but can obscure why symbols are active in a given build.

## `sources/virtualization-containers/qemu/hw/timer/a9gtimer.c`
- **Purpose:** Emulates Cortex-A9 MPCore global timer with per-CPU comparator/control banks.
- **Important symbols:** `a9_gtimer_update()`, `a9_gtimer_get_update()`, `R_CONTROL_*` bit handling, `num-cpu` property, shared vs per-CPU MMIO regions.
- **Dependencies:** `QEMU_CLOCK_VIRTUAL`, `qemu/timer`, CPU context (`current_cpu`), qtest path, VM migration (`VMSTATE_*`).
- **Integration role:** SysBus device exposing one “current CPU” window plus explicit per-CPU windows, each with its own IRQ line.
- **Risk:** Counter writes while enabled are rejected (guest-visible strictness); CPU index mismatch hard-fails via `hw_error()`.
- **Study note:** Migration stores timer core state plus per-CPU banked fields; `control` is a conditional subsection.

## `sources/virtualization-containers/qemu/hw/timer/allwinner-a10-pit.c`
- **Purpose:** Allwinner A10 PIT + watchdog register block emulation.
- **Important symbols:** `a10_pit_set_freq()`, `a10_pit_timer_cb()`, `AW_A10_PIT_TIMER_*` register decode, `clk[0..3]-freq` properties.
- **Dependencies:** `ptimer` transactions, virtual clock (`qemu_clock_get_ns`), SysBus IRQ/MMIO, VMState.
- **Integration role:** Provides up to 6 timer channels with per-channel IRQ status/mask and SoC-facing counter/watchdog registers.
- **Risk:** Watchdog registers are mostly state holders (limited behavior); clock source validity depends on externally provided frequencies.
- **Study note:** Per-channel control writes atomically recalc freq, reload, and run/stop in one ptimer transaction.

## `sources/virtualization-containers/qemu/hw/timer/arm_mptimer.c`
- **Purpose:** Private per-CPU timer/watchdog block for ARM11MPCore/Cortex-A9 MPCore.
- **Important symbols:** `TimerBlock`, `timerblock_*()` helpers, `PTIMER_POLICY` (continuous/nowrap semantics), `num-cpu` property.
- **Dependencies:** `ptimer`, `current_cpu`, SysBus multi-MMIO layout, migration (`vmstate_timerblock`).
- **Integration role:** Exposes one “this CPU” region plus per-core fixed regions and per-core IRQ outputs.
- **Risk:** Many edge semantics depend on control/prescaler/zero-load combinations; behavior intentionally tuned to hardware corner cases.
- **Study note:** Uses explicit transaction boundaries around every multi-step timer state change.

## `sources/virtualization-containers/qemu/hw/timer/arm_timer.c`
- **Purpose:** Shared ARM PrimeCell timer core + device wrappers (`sp804`, `integrator_pit`).
- **Important symbols:** `arm_timer_state`, `arm_timer_recalibrate()`, control bits (`TIMER_CTRL_*`), dual-timer IRQ combiner in `sp804_set_irq()`.
- **Dependencies:** `ptimer`, SysBus, migration for timer internals and SP804 IRQ level latch.
- **Integration role:** Common timer model reused by SP804 dual timer and Integrator PIT 3-timer block.
- **Risk:** Code comments call out known approximation points (e.g., divisor-change expiry recalculation, readonly value writes ignored for Linux compatibility).
- **Study note:** Component `arm_timer_state` is separately vmstate-registered and then embedded by higher-level devices.

## `sources/virtualization-containers/qemu/hw/timer/armv7m_systick.c`
- **Purpose:** ARMv7-M SysTick core timer, including CSR/RVR/CVR/STCALIB behavior.
- **Important symbols:** `SYSTICK_*` bits, privileged access checks (`attrs.user`), `systick_set_period_from_clock()`, `qdev` clocks `cpuclk`/`refclk`.
- **Dependencies:** `ptimer`, qdev clock framework, IRQ pulse to NVIC, VMState with clocks.
- **Integration role:** Standard Cortex-M system timer that can run from CPU clock or reference clock.
- **Risk:** External ref clock optional; calibration register behavior is modeled “theoretical correct,” not integration-error variants.
- **Study note:** Realize fails if `cpuclk` is not connected; guest unprivileged accesses return bus fault (`MEMTX_ERROR`).

## `sources/virtualization-containers/qemu/hw/timer/aspeed_timer.c`
- **Purpose:** ASPEED multi-generation timer controller (AST2400/2500/2600/1030/2700 variants).
- **Important symbols:** `AspeedTimerCtrlState`, per-timer 4-bit control fields, `calculate_*()` timing helpers, variant-specific `read/write` class hooks.
- **Dependencies:** QEMU virtual timers (`timer_init_ns`), SCU APB frequency link (`aspeed_scu_get_apb_freq`), SysBus IRQ/MMIO, VMState.
- **Integration role:** SoC timer backbone with model-specific register maps and control semantics.
- **Risk:** Complex enable/config ordering and SoC-specific control-clear/set paths (especially 2700) are easy regression points.
- **Study note:** Enforces minimum period (`TIMER_MIN_NS`) to reduce pathological high-frequency guest timer load.

## `sources/virtualization-containers/qemu/hw/timer/avr_timer16.c`
- **Purpose:** AVR 16-bit timer for ATmega-class MCUs (timers 1/3/4/5 style).
- **Important symbols:** byte-register map (`T16_*`), clock source/mode decode (`CLKSRC`, `MODE`), IRQ flags/masks (`imsk`, `ifr`), multiple IRQ outputs.
- **Dependencies:** QEMU virtual clock + one-shot QEMUTimer, SysBus MMIO, tracepoints, GPIO input for power reduction behavior.
- **Integration role:** MCU peripheral model with compare/capture/overflow interrupt signaling.
- **Risk:** Several hardware features are explicitly unimplemented (PWM modes, external clock capture paths, pin behavior), so firmware relying on them will diverge.
- **Study note:** Implements AVR 16-bit atomic read/write semantics via temporary high-byte latch (`rtmp`).

## `sources/virtualization-containers/qemu/hw/timer/bcm2835_systmr.c`
- **Purpose:** BCM2835 system timer model with free-running counter and compare channels.
- **Important symbols:** `CTRL_STATUS`, `COUNTER_LOW/HIGH`, `COMPARE[0..3]`, per-compare QEMU timers and IRQs.
- **Dependencies:** `qemu_clock_get_us(QEMU_CLOCK_VIRTUAL)`, SysBus IRQ/MMIO, VMState for control+compare regs.
- **Integration role:** Raspberry Pi-style SoC timer source for periodic/events and timestamp reads.
- **Risk:** Uses 32-bit compare arithmetic against lower 32 bits of microsecond counter; wrap behavior is intentional but subtle.
- **Study note:** Header comment says compare/IRQ unimplemented, but code includes compare scheduling and IRQ signaling; comment appears stale.

## `sources/virtualization-containers/qemu/hw/timer/cadence_ttc.c`
- **Purpose:** Cadence Triple Timer Counter (TTC) used by Xilinx Zynq.
- **Important symbols:** `CadenceTTCState` with 3 timers, `cadence_timer_sync()/run()`, match/interval/overflow interrupt bits.
- **Dependencies:** QEMU nanosecond timer backend, SysBus IRQ/MMIO, VMState with pre-save/post-load resync.
- **Integration role:** Multi-channel SoC timer/counter with prescaler, increment/decrement, match interrupts.
- **Risk:** Large-interval conversion path trades precision to avoid overflow; event-control functionality is register-level only.
- **Study note:** Core state tracks fractional progress via `reg_value` in 16.16-like scaled representation.

## `sources/virtualization-containers/qemu/hw/timer/cmsdk-apb-dualtimer.c`
- **Purpose:** ARM CMSDK APB dual timer (two timer modules + combined interrupt).
- **Important symbols:** `R_CONTROL_*` fields, per-module `load/value/control/intstatus`, integration-test registers (`TIMERITCR/TIMERITOP`), TIMCLK input clock.
- **Dependencies:** `ptimer` with explicit policy flags, qdev clock-in, SysBus IRQ/MMIO, VMState (v2).
- **Integration role:** Cortex-M design-kit peripheral with both per-timer IRQ lines and OR-combined output.
- **Risk:** Undefined prescale `0b11` is accepted with warning and mapped to `/256`; guest relying on undefined hardware behavior may differ.
- **Study note:** Control write path is carefully ordered: stop on disable, apply prescale/mode/size changes, then run if enabled.

## `sources/virtualization-containers/qemu/hw/timer/cmsdk-apb-timer.c`
- **Purpose:** Single CMSDK APB timer model.
- **Important symbols:** `CTRL/RELOAD/VALUE/INTSTATUS`, `R_CTRL_*` bits, `pclk` clock input, one IRQ output.
- **Dependencies:** `ptimer`, qdev clock, SysBus MMIO/IRQ, VMState.
- **Integration role:** Basic Cortex-M timer peripheral for simple periodic/one-shot countdown interrupts.
- **Risk:** EXTIN-related behaviors (`SELEXTEN/SELEXTCLK`) are not modeled beyond warning logs.
- **Study note:** Writes to `RELOAD` immediately reload current count; IRQ status is W1C.

## `sources/virtualization-containers/qemu/hw/timer/digic-timer.c`
- **Purpose:** Canon DIGIC timer block model (minimal).
- **Important symbols:** `DIGIC_TIMER_CONTROL/RELVALUE/VALUE`, `DIGIC_TIMER_CONTROL_EN/RST`, `relvalue` as ptimer limit.
- **Dependencies:** `ptimer` legacy policy, SysBus MMIO, VMState.
- **Integration role:** Lightweight SoC timer used by DIGIC machine models.
- **Risk:** Frequency setup is undocumented and hardcoded to 1 MHz; behavior may deviate for SoCs using different clocks.
- **Study note:** Tick callback is intentionally empty; no explicit IRQ generation in this model.

## `sources/virtualization-containers/qemu/hw/timer/exynos4210_mct.c`
- **Purpose:** Samsung Exynos4210 Multi-Core Timer (global FRC+comparators and two local timer blocks).
- **Important symbols:** extensive register map (`G_*`, `L*_*`), global comparator logic, local tick/int/FRC sub-engines, frequency derivation via `MCT_CFG`.
- **Dependencies:** multiple `ptimer` instances, SysBus multiple IRQ lines, VMState for nested structs and timers.
- **Integration role:** High-complexity SoC timing/interrupt source coordinating global and per-core timer functions.
- **Risk:** Step-based counting (`*_COUNTER_STEP`) and many state transitions make edge cases/migration correctness fragile.
- **Study note:** Uses helper tx wrappers to enforce ptimer transaction boundaries across global/local subcomponents.

## `sources/virtualization-containers/qemu/hw/timer/exynos4210_pwm.c`
- **Purpose:** Exynos4210 PWM/timer block with 5 timer channels.
- **Important symbols:** `TCFG0/TCFG1/TCON/TCNTB/TCMPB/TCNTO/TINT_CSTAT`, per-channel ptimer, prescaler/divider macros.
- **Dependencies:** `ptimer` legacy policy, SysBus IRQ/MMIO, VMState.
- **Integration role:** SoC timer/PWM interrupt generator; each channel has dedicated IRQ.
- **Risk:** Model focuses on timer/IRQ behavior; PWM waveform/output inversion semantics are largely register-level.
- **Study note:** Timer4 has special control-bit layout (`TCON_TIMER4_AUTO_RELOAD`) handled separately.

## `sources/virtualization-containers/qemu/hw/timer/grlib_gptimer.c`
- **Purpose:** GRLIB GPTimer unit with configurable number of timers (up to 8).
- **Important symbols:** unit-level scaler/reload/config, per-timer counter/reload/config, flags (`ENABLE/RESTART/LOAD/INT_*`).
- **Dependencies:** `ptimer`, SysBus IRQ/MMIO, qdev properties (`frequency`, `irq-line`, `nr-timers`), big-endian MMIO ops.
- **Integration role:** LEON/GRLIB platform timer subsystem with one IRQ per timer.
- **Risk:** CHAIN/debug-halt bits are declared unsupported; behavior for those guest modes is not implemented.
- **Study note:** Emulates underflow semantics by programming ptimer with `counter + 1`.

## `sources/virtualization-containers/qemu/hw/timer/hpet.c`
- **Purpose:** PC HPET emulation with multiple comparators, legacy routing, migration-aware counter state.
- **Important symbols:** `HPETState`/`HPETTimer`, `hpet_offset` timebase, `HPET_CFG_*`, `HPET_TN_*`, comparator expansion (`cmp64`), legacy PIT/RTC gating.
- **Dependencies:** SysBus MMIO+IRQs, `qemu/timer`, seqlock + mutex, optional FSB/MSI path, RTC/PIT integration hooks.
- **Integration role:** High-precision platform timer for PC machine types; can replace PIT/RTC legacy interrupts.
- **Risk:** Subtle timing/routing semantics (periodic vs one-shot, 32-bit wrap behavior, level-triggered ISR handling) are regression-prone.
- **Study note:** Uses lockless read path for main counter via seqlock; migration validates source/destination timer count match.

## `sources/virtualization-containers/qemu/hw/timer/i8254.c`
- **Purpose:** Intel 8253/8254 PIT emulation (classic PC interval timer).
- **Important symbols:** `PITChannelState`, RW latch state machine, mode handling (`pit_get_count`, `pit_get_next_transition_time`), gate control, IRQ suppression input for HPET legacy mode.
- **Dependencies:** `qemu/timer`, PIT common core (`i8254_internal.h`), SysBus/QOM GPIO, migration post-load reschedule.
- **Integration role:** Legacy timer source, including channel 0 IRQ generation and gate/command-register semantics.
- **Risk:** Some modes are approximated (`mode 3` odd count comment); precise legacy guest expectations can expose edge differences.
- **Study note:** Supports read-back command latching for count/status and dynamic IRQ timer rescheduling based on next transition.

