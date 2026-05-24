# Research: sources/virtualization-containers/qemu/include/hw/timer/cmsdk-apb-dualtimer.h

Source group: `group-036424-ffdef8102c1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/timer/a9gtimer.h`
- **Purpose:** Declares ARM Cortex-A9 MPCore global timer device state, including shared counter plus per-CPU comparator/IRQ banking.
- **Important symbols/config:** `TYPE_A9_GTIMER`, `A9_GTIMER_MAX_CPUS`, register offsets `R_COUNTER_*`, `R_CONTROL`, `R_INTERRUPT_STATUS`, `R_COMPARATOR_*`, `R_AUTO_INCREMENT`; split masks `R_CONTROL_BANKED` vs `R_CONTROL_NEEDS_SYNC`.
- **Dependencies:** `SysBusDevice`, `MemoryRegion`, `QEMUTimer`, `qemu_irq`, QOM macros.
- **Integration role:** Provides MMIO + per-CPU subregions/PPIs for ARM private peripheral/global timer behavior in multicore A9 boards.
- **Risks:** Banked vs shared control handling is easy to get wrong; prescaler and counter sync (`ref_counter`, `cpu_ref_time`) can cause drift/irq timing bugs.
- **Study notes:** Track how `A9GTimerUpdate` is used by read/write paths and timer reprogramming logic in the `.c` implementation.

### `sources/virtualization-containers/qemu/include/hw/timer/allwinner-a10-pit.h`
- **Purpose:** Declares Allwinner A10 PIT/watchdog block with 6 timers and interrupt/status bookkeeping.
- **Important symbols/config:** `AW_A10_PIT_TIMER_NR=6`, IRQ bit constants, timer control bits (`EN`, `RELOAD`, `MODE`), register map base/offset constants, default clock selector.
- **Dependencies:** `ptimer`, `SysBusDevice`, QOM.
- **Integration role:** Exposes one timer controller MMIO with per-timer state arrays (`control`, `interval`, `count`) and per-channel IRQ lines.
- **Risks:** Multiple clocks (`clk_freq[4]`) and per-channel contexts increase mismatch risk between selected source and effective timer period.
- **Study notes:** Verify mapping from MMIO offset to timer index and watchdog-vs-timer IRQ status interactions.

### `sources/virtualization-containers/qemu/include/hw/timer/arm_mptimer.h`
- **Purpose:** Declares ARM MPCore private timer/watchdog blocks (per CPU).
- **Important symbols/config:** `ARM_MPTIMER_MAX_CPUS`, `TimerBlock` (`control/status/ptimer/irq/iomem`), `TYPE_ARM_MPTIMER`.
- **Dependencies:** `SysBusDevice`, `MemoryRegion`, `qemu_irq`, ptimer (via forward struct).
- **Integration role:** Device-level wrapper containing one timer block per CPU with a top-level MMIO region.
- **Risks:** Per-core private register banking and interrupt routing correctness are critical for SMP guest timer behavior.
- **Study notes:** Compare with A9 global timer: this one models private blocks, not shared global counter/comparator.

### `sources/virtualization-containers/qemu/include/hw/timer/armv7m_systick.h`
- **Purpose:** Declares ARMv7-M SysTick model with selectable CPU/external clock source.
- **Important symbols/config:** `TYPE_SYSTICK`, fields `control`, `reload`, `tick`, `ptimer`, `refclk`, `cpuclk`; interface comment defines MMIO region and IRQ semantics.
- **Dependencies:** `SysBusDevice`, `ptimer`, `Clock`, QOM.
- **Integration role:** Core MCU system timer feeding NVIC interrupt line.
- **Risks:** `CLKSOURCE` switching and `reload` edge cases can desynchronize internal tick accounting.
- **Study notes:** Check how `tick` caches timing state across enable/disable and clock changes.

### `sources/virtualization-containers/qemu/include/hw/timer/aspeed_timer.h`
- **Purpose:** Declares ASPEED timer controller family (AST2400/2500/2600/1030/2700) with 8 timers.
- **Important symbols/config:** `TYPE_ASPEED_TIMER` and per-SoC type strings, `ASPEED_TIMER_NR_TIMERS`, `AspeedTimer` (`reload`, dual `match[]`, `level` edge-tracking), controller regs `ctrl/ctrl2/ctrl3/irq_sts`.
- **Dependencies:** `qemu/timer.h`, `AspeedSCUState` link, `SysBusDevice`, QOM.
- **Integration role:** SoC timer peripheral with class ops (`read`/`write`) allowing model variation by generation.
- **Risks:** Edge-triggered behavior (`level` transitions) is subtle; class-specific register differences can break migration/compatibility if inconsistent.
- **Study notes:** Inspect subclass implementations to see which regs are valid per AST generation.

### `sources/virtualization-containers/qemu/include/hw/timer/avr_timer16.h`
- **Purpose:** Declares AVR 16-bit timer peripheral model (capture/compare/overflow interrupts and AVR-specific register semantics).
- **Important symbols/config:** `TYPE_AVR_TIMER16`, `NextInterrupt` enum, explicit 8-bit register fields (`cra/crb/.../ocr*`), `rtmp` temporary register emulation note.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, `MemoryRegion`, QOM.
- **Integration role:** Emulates classic AVR 16-bit timer register behavior including separate mask/flag memory regions.
- **Risks:** AVR split-byte register access and `rtmp` behavior are error-prone; wrong ordering breaks firmware expectations.
- **Study notes:** Validate how `next_interrupt`, prescaler/frequency fields, and multi-source IRQ lines are computed.

### `sources/virtualization-containers/qemu/include/hw/timer/bcm2835_systmr.h`
- **Purpose:** Declares BCM2835 system timer with 4 compare channels.
- **Important symbols/config:** `TYPE_BCM2835_SYSTIMER`, `BCM2835_SYSTIMER_COUNT=4`, `ctrl_status`, `compare[]`, per-channel `QEMUTimer` + `irq`.
- **Dependencies:** `SysBusDevice`, `qemu/timer.h`, IRQ headers, QOM.
- **Integration role:** Provides Raspberry Pi-style free-running timer compare interrupts.
- **Risks:** Shared status register bits vs per-compare timer expiries can race if update/ack ordering is wrong.
- **Study notes:** Check how compare match clears and scheduling are tied to global counter source.

### `sources/virtualization-containers/qemu/include/hw/timer/cadence_ttc.h`
- **Purpose:** Declares Cadence Triple Timer Counter (TTC) model with 3 timer channels.
- **Important symbols/config:** `TYPE_CADENCE_TTC`, per-channel regs (`reg_clock`, `reg_count`, `reg_interval`, `reg_match[3]`, interrupt/event regs), `freq`, `cpu_time_valid`.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`.
- **Integration role:** Zynq-style multi-channel timer block under one MMIO region.
- **Risks:** Complex mode interactions (interval/match/event) and cached CPU time fields can cause incorrect next-expiry computation.
- **Study notes:** Trace write paths for clock control and interrupt enable/status side effects.

### `sources/virtualization-containers/qemu/include/hw/timer/cmsdk-apb-dualtimer.h`
- **Purpose:** Declares ARM CMSDK APB dual-timer (two modules plus combined interrupt behavior).
- **Important symbols/config:** `TYPE_CMSDK_APB_DUALTIMER`, two `CMSDKAPBDualTimerModule`s, saved `load/value/control/intstatus`, combined IRQ `timerintc` plus per-module IRQs.
- **Dependencies:** `SysBusDevice`, `ptimer`, `Clock`, QOM.
- **Integration role:** MCU subsystem timer pair sharing a clock and exposing both combined and individual interrupt lines.
- **Risks:** 16-bit vs 32-bit counting semantics called out in comment must be emulated carefully beyond raw ptimer state.
- **Study notes:** Review ITCR/ITOP behavior (`timeritcr`, `timeritop`) for integration-test mode handling.

### `sources/virtualization-containers/qemu/include/hw/timer/cmsdk-apb-timer.h`
- **Purpose:** Declares single ARM CMSDK APB timer block.
- **Important symbols/config:** `TYPE_CMSDK_APB_TIMER`, state regs `ctrl/value/reload/intstatus`, single `timerint` IRQ, `pclk` clock input.
- **Dependencies:** `SysBusDevice`, `ptimer`, `Clock`, QOM.
- **Integration role:** Basic APB timer peripheral in Cortex-M design-kit based SoCs.
- **Risks:** Clock-rate changes and reload/value synchronization can produce guest-visible drift if not updated atomically.
- **Study notes:** Check whether `value` is shadowed from ptimer count or maintained separately across reads/writes.

### `sources/virtualization-containers/qemu/include/hw/timer/digic-timer.h`
- **Purpose:** Declares Canon DIGIC timer block with control/reload/value semantics.
- **Important symbols/config:** `TYPE_DIGIC_TIMER`, control bits `RST` and `EN`, registers `RELVALUE`, `VALUE`, fields `control` and `relvalue`.
- **Dependencies:** `SysBusDevice`, `ptimer`, QOM.
- **Integration role:** Single-timer MMIO peripheral likely used by DIGIC machine models.
- **Risks:** Reset bit semantics and relation between `relvalue` and live counter can be easy to mis-handle.
- **Study notes:** Confirm whether writes to `VALUE` are allowed or read-only in implementation.

### `sources/virtualization-containers/qemu/include/hw/timer/grlib_gptimer.h`
- **Purpose:** Minimal header exposing only QOM type string for GRLIB GPTimer.
- **Important symbols/config:** `TYPE_GRLIB_GPTIMER`.
- **Dependencies:** None included here; implementation details are elsewhere.
- **Integration role:** Acts as a public type identifier for object creation/casting.
- **Risks:** Header gives no state/API; consumers must rely on implementation-private interfaces.
- **Study notes:** Locate corresponding `.c` and any internal headers to understand register model and IRQ behavior.

### `sources/virtualization-containers/qemu/include/hw/timer/hpet.h`
- **Purpose:** Defines HPET constants, firmware table structs, and discovery helper for emulated HPET.
- **Important symbols/config:** Base/size (`HPET_BASE`, `HPET_LEN`), timer limits (`HPET_MIN_TIMERS..MAX`), register offsets/bitmasks, routing masks, `hpet_fw_config` extern, `hpet_find()`.
- **Dependencies:** QOM object lookup (`object_resolve_path_type`).
- **Integration role:** Shared definitions used by HPET device model and firmware/ACPI plumbing.
- **Risks:** Many bitmasks; partial write-mask mistakes (`*_WRITE_MASK`) can break guest OS HPET driver assumptions.
- **Study notes:** Pair with implementation to see which optional capabilities (`FSB`, periodic) are actually supported.

### `sources/virtualization-containers/qemu/include/hw/timer/i8254.h`
- **Purpose:** Public ISA PIT (8253/8254) interface and helper constructors.
- **Important symbols/config:** `PIT_FREQ`, `PITChannelInfo`, types `TYPE_I8254`/`TYPE_KVM_I8254`, inline init helpers `i8254_pit_init()` and `kvm_pit_init()`, gate/info APIs.
- **Dependencies:** ISA bus/device APIs, qdev properties, error handling, QOM.
- **Integration role:** Board code convenience layer for instantiating PIT and wiring IRQ.
- **Risks:** `error_fatal` realize path is non-recoverable; wrong IRQ routing (`isa_irq` vs `alt_irq`) can silently miswire timer interrupts.
- **Study notes:** Use this with `i8254_internal.h` for full behavior details.

### `sources/virtualization-containers/qemu/include/hw/timer/i8254_internal.h`
- **Purpose:** Internal state/class contracts for PIT common implementation.
- **Important symbols/config:** `PITChannelState` (latches, mode/rw, gate, transition timing, irq timer), `PITCommonState` (3 channels + ioports), `PITCommonClass` hooks, timing helpers.
- **Dependencies:** ISA device infra, public PIT header, `QEMUTimer`.
- **Integration role:** Shared backend for ISA PIT variants (including KVM-backed split).
- **Risks:** Accurate transition-time math is central; latch/read-write state machine bugs create hard-to-debug clock regressions.
- **Study notes:** Focus on `pit_get_out()`/`pit_get_next_transition_time()` when auditing correctness.

### `sources/virtualization-containers/qemu/include/hw/timer/ibex_timer.h`
- **Purpose:** Declares lowRISC Ibex timer device with local timer regs and machine-timer interrupt support.
- **Important symbols/config:** `TYPE_IBEX_TIMER`, `mtimecmp`, internal `mtimer`, exposed compare/intr regs (`timer_compare_*`, `timer_intr_*`), `m_timer_irq`.
- **Dependencies:** `SysBusDevice`; uses `QEMUTimer`, `MemoryRegion`, `qemu_irq` types in struct.
- **Integration role:** Provides timer/MMIO and interrupt outputs for Ibex-based SoCs.
- **Risks:** Dual interrupt lines (`irq` and `m_timer_irq`) suggest distinct routing paths; misinterpretation can break privilege-level timer behavior.
- **Study notes:** Confirm whether local timer regs mirror RISC-V CLINT-like semantics or separate vendor timer behavior.

### `sources/virtualization-containers/qemu/include/hw/timer/imx_epit.h`
- **Purpose:** Declares i.MX EPIT (enhanced periodic interrupt timer) model.
- **Important symbols/config:** Control/status bit macros (`CR_*`, `SR_OCIF`), `EPIT_TIMER_MAX`, two ptimers (`timer_reload`, `timer_cmp`), registers `cr/sr/lr/cmp`, `ccm` clock linkage.
- **Dependencies:** `SysBusDevice`, `ptimer`, i.MX CCM clock framework, QOM.
- **Integration role:** i.MX SoC periodic timer peripheral with prescaler/clock-source options.
- **Risks:** Handling of reload vs compare ptimers and mode bits (`RLD`, `IOVW`, `SWR`) can diverge from silicon behavior.
- **Study notes:** Check how CCM clock source selection maps to effective timer frequency in implementation.

### `sources/virtualization-containers/qemu/include/hw/timer/imx_gpt.h`
- **Purpose:** Declares i.MX GPT general-purpose timer across multiple SoC variants.
- **Important symbols/config:** Extensive CR/SR/IR bitfields, type names per SoC (`imx25`..`imx8mm`), counter/compare/capture registers, `next_timeout/next_int`, clock table pointer `clocks`.
- **Dependencies:** `SysBusDevice`, `ptimer`, i.MX CCM types, QOM instance checker macros.
- **Integration role:** Variant-capable timer core used by several i.MX machine models.
- **Risks:** Large mode surface (freerun/restart, captures, output compare modes) increases unimplemented-bit and behavioral-gap risk.
- **Study notes:** Compare variant-specific clock mappings and which CR bits are honored vs documented as no-op.

### `sources/virtualization-containers/qemu/include/hw/timer/mips_gictimer.h`
- **Purpose:** Declares MIPS GIC timer helper/state API (not a SysBus device header).
- **Important symbols/config:** `MIPSGICTimerState`, per-VP state with `comparelo`, callback type `MIPSGICTimerCB`, APIs for shared count, per-VP compare, start/stop/init.
- **Dependencies:** Uses `QEMUTimer` and callback integration with external GIC code.
- **Integration role:** Library-style timer component for MIPS GIC virtualization across virtual processors.
- **Risks:** Per-VP array sizing/indexing (`num_vps`) and callback timing correctness are key SMP hazards.
- **Study notes:** Follow lifecycle around `mips_gictimer_init()` ownership and where frequency source is defined.

### `sources/virtualization-containers/qemu/include/hw/timer/mss-timer.h`
- **Purpose:** Declares Microsemi SmartFusion2 timer block with two 32-bit timers and optional 64-bit concatenation mode.
- **Important symbols/config:** `NUM_TIMERS=2`, note about 32-bit vs 64-bit mode behavior, per-timer `regs[R_TIM1_MAX]`, `freq_hz`.
- **Dependencies:** `SysBusDevice`, `ptimer`, QOM.
- **Integration role:** MMIO timer peripheral for SmartFusion2 SoC emulation.
- **Risks:** Mode-dependent write-ignore behavior is explicitly required; partial support (“only two 32-bit timers currently”) may limit guest compatibility.
- **Study notes:** Check implementation for how unsupported 64-bit register writes are handled/reporting.

### `sources/virtualization-containers/qemu/include/hw/timer/npcm7xx_timer.h`
- **Purpose:** Declares Nuvoton NPCM7xx timer controller with 5 regular timers plus watchdog.
- **Important symbols/config:** `NPCM7XX_TIMERS_PER_CTRL=5`, VMState-sensitive `NPCM7XX_TIMER_NR_REGS`, base watchdog time shift, shared `NPCM7xxBaseTimer` abstraction, dedicated reset GPIO constant.
- **Dependencies:** `SysBusDevice`, `MemoryRegion`, `QEMUTimer`, `Clock`, IRQ framework.
- **Integration role:** SoC timer module exposing timer IRQs and watchdog reset signal for BMC platform models.
- **Risks:** VM migration compatibility tied to register count; pause/resume bookkeeping (`expires_ns`/`remaining_ns`) must be exact to avoid temporal jumps.
- **Study notes:** Inspect how watchdog reset GPIO is pulsed and whether interrupt vs reset mode is configurable per `wtcr`.

### `sources/virtualization-containers/qemu/include/hw/timer/nrf51_timer.h`
- **Purpose:** Declares nRF51 timer peripheral with task/event register model.
- **Important symbols/config:** Task offsets (`START/STOP/COUNT/CLEAR/CAPTURE`), compare event offsets, masks for `SHORTS/INTEN/MODE/BITMODE/PRESCALER`, 4 compare registers.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM.
- **Integration role:** Nordic-style event-driven timer supporting task-triggered actions and compare interrupts.
- **Risks:** Task/event side effects and `SHORTS` auto-actions are subtle; mismatch breaks firmware using PPI-like patterns.
- **Study notes:** Verify counter-width handling (`8/16/24/32`) and prescaler timing against spec.

### `sources/virtualization-containers/qemu/include/hw/timer/renesas_cmt.h`
- **Purpose:** Declares Renesas compare-match timer (CMT) with 2 channels.
- **Important symbols/config:** `CMT_CH=2`, per-channel regs `cmcr/cmcnt/cmcor`, `cmstr` start register, per-channel `tick`, IRQ array `cmi[]`.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM.
- **Integration role:** Simple dual-channel compare-match peripheral for Renesas MCU/SoC targets.
- **Risks:** Channel synchronization and correct compare-match flag/interrupt timing are likely failure points.
- **Study notes:** Check how `tick[]` maps to prescaler/divider fields in `cmcr`.

### `sources/virtualization-containers/qemu/include/hw/timer/renesas_tmr.h`
- **Purpose:** Declares Renesas 8-bit timer module with two channels and three IRQ events each.
- **Important symbols/config:** Event enum (`cmia/cmib/ovi`), `TMR_CH=2`, channel regs (`tcnt/tcora/tcorb/tcr/tccr/tcor/tcsr`), `div_round`, `next` event, separate IRQ arrays.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM.
- **Integration role:** Event-rich small timer peripheral for Renesas platforms.
- **Risks:** Next-event scheduling across overflow and compare events can produce off-by-one interrupt ordering bugs.
- **Study notes:** Inspect how divisor rounding (`div_round`) is updated when clock settings change.

### `sources/virtualization-containers/qemu/include/hw/timer/sifive_pwm.h`
- **Purpose:** Declares SiFive PWM block (4 channels) that also generates interrupts.
- **Important symbols/config:** `SIFIVE_PWM_CHANS=4`, `pwmcfg`, `pwmcmp[]`, `tick_offset` semantics comment, per-channel `QEMUTimer`, `freq_hz`.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM.
- **Integration role:** Timer/PWM peripheral for RISC-V SoCs, with channel compare-based IRQ outputs.
- **Risks:** Dual meaning of `tick_offset` depending on enable state is easy to mishandle on enable/disable transitions.
- **Study notes:** Verify if waveform output is modeled or only timing/interrupt side is emulated.

### `sources/virtualization-containers/qemu/include/hw/timer/sse-counter.h`
- **Purpose:** Declares Arm SSE system counter device and consumer-facing API.
- **Important symbols/config:** `TYPE_SSE_COUNTER`, two MMIO frames (`control_mr`, `status_mr`), registers `cntcr/cntscr0`, frequency-change tuple (`ns_then`, `ticks_then`), consumer APIs and notifier registration.
- **Dependencies:** `SysBusDevice`, `Clock`, `NotifierList`, QOM.
- **Integration role:** Shared timestamp source for other SSE devices (notably `sse-timer`).
- **Risks:** Clock-rate changes require robust invalidation/notification; stale consumer schedules can cause missed/early interrupts.
- **Study notes:** Study `sse_counter_tick_to_time()` behavior when disabled (`UINT64_MAX`) and how consumers recover.

### `sources/virtualization-containers/qemu/include/hw/timer/sse-timer.h`
- **Purpose:** Declares Arm SSE system timer that consumes `SSECounter`.
- **Important symbols/config:** `TYPE_SSE_TIMER`, link field `SSECounter *counter`, `counter_notifier`, registers `cntfrq`, `cntp_ctl`, `cntp_cval`, `cntp_aival*`.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM, `sse-counter.h`.
- **Integration role:** Programmable timer endpoint driven by shared SSE timestamp counter, raising one IRQ.
- **Risks:** Must reschedule on counter reconfiguration via notifier; incorrect linkage/property setup will break timer operation entirely.
- **Study notes:** Confirm exact behavior of absolute compare (`cntp_cval`) vs auto-increment value (`cntp_aival`).

### `sources/virtualization-containers/qemu/include/hw/timer/stellaris-gptm.h`
- **Purpose:** Declares Luminary/Stellaris GPTM with dual sub-timers, IRQ and ADC trigger output.
- **Important symbols/config:** `TYPE_STELLARIS_GPTM`, major regs (`config/mode/control/state/mask/load/match/prescale`), `rtc`, per-half timers (`timer[2]`, `tick[2]`), `trigger` GPIO.
- **Dependencies:** `SysBusDevice`, IRQ, `Clock`, `QEMUTimer`, QOM.
- **Integration role:** Multifunction timer block for Stellaris/Tiva-class MCU models.
- **Risks:** Split/concatenated mode behavior and alternate trigger output are common compatibility pitfalls.
- **Study notes:** Inspect how `opaque[2]` is used for sub-timer callbacks and mode-dependent scheduling.

### `sources/virtualization-containers/qemu/include/hw/timer/stm32f2xx_timer.h`
- **Purpose:** Declares STM32F2xx timer model with broad register set and one IRQ.
- **Important symbols/config:** Register offsets (`TIM_CR1`..`TIM_OR`), selected bit masks (`TIM_CR1_CEN`, `TIM_DIER_UIE`, etc.), runtime fields `tick_offset`, `hit_time`, `freq_hz`.
- **Dependencies:** `SysBusDevice`, `QEMUTimer`, QOM.
- **Integration role:** General STM32 timer peripheral for guest firmware that uses update/compare functionality.
- **Risks:** Large register surface with partial-bit support risk; compare/PWM-related bits may be present but only partially implemented.
- **Study notes:** Cross-check which channel/compare features are functional versus placeholders in the source.

### `sources/virtualization-containers/qemu/include/hw/timer/tmu012.h`
- **Purpose:** Declares init API for SuperH TMU012 timer block.
- **Important symbols/config:** Feature flags `TMU012_FEAT_TOCR`, `TMU012_FEAT_3CHAN`, `TMU012_FEAT_EXTCLK`; `tmu012_init()` args include base address, frequency, and per-channel IRQs.
- **Dependencies:** `hwaddr`, `MemoryRegion`, `qemu_irq` (via declaration usage).
- **Integration role:** Board-level constructor-style interface, not a QOM object declaration header.
- **Risks:** Feature-flag combinations affect channel count/clocking; wrong init parameters directly misconfigure guest-visible timer topology.
- **Study notes:** Locate implementation to understand ownership/lifetime of created MMIO regions and whether reset/state migration is supported.

