# Research: sources/virtualization-containers/qemu/hw/timer/stm32f2xx_timer.c

Source group: `group-036332-18656263ff99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/timer/i8254_common.c`
- **Purpose:** Common logic for 8253/8254 PIT shared by pure emulation and KVM-backed model paths.
- **Key symbols/config:** `pit_get_out()`, `pit_get_next_transition_time()`, `pit_reset_common()`, class dispatch hooks (`set_channel_gate`, `get_channel_info`, `pre_save`, `post_load`), `iobase` property.
- **Dependencies:** ISA device plumbing (`isa_register_ioport`), QEMU virtual clock, migration (`vmstate_pit_channel`, `vmstate_pit_common`), PIT state structs from `i8254_internal.h`.
- **Integration role:** Abstract ISA PIT base type (`TYPE_PIT_COMMON`) registered once; concrete PIT device implementations provide class callbacks.
- **Risks:** Timer rounding compensation (`if (next_time <= current_time) next_time = current_time + 1`) can hide drift; mode math depends on valid `count` and mode semantics.
- **Study notes:** This is the PIT timing core; board-level wiring and IRQ semantics are outside this file.

## `sources/virtualization-containers/qemu/hw/timer/ibex_timer.c`
- **Purpose:** lowRISC/OpenTitan-style RV timer MMIO device with compare interrupt behavior.
- **Key symbols/config:** register map via `REG32/FIELD`; `ibex_timer_update_irqs()` drives both `m_timer_irq` and platform IRQ; property `timebase-freq` (default `10000`).
- **Dependencies:** RISC-V RTC-style count conversion (`cpu_riscv_read_rtc`), QEMU virtual clock/timers, sysbus MMIO/IRQ, migration post-load recompute.
- **Integration role:** Exposes timer compare + interrupt state registers for Ibex systems; built under `CONFIG_IBEX` (`specific_ss`).
- **Risks:** Several features explicitly unimplemented (`ALERT_TEST`, prescale/step changes, direct timer value writes); behavior may diverge from full RTL.
- **Study notes:** Good reference for “mtimecmp-like” timer implemented as standalone device rather than CPU CSR.

## `sources/virtualization-containers/qemu/hw/timer/imx_epit.c`
- **Purpose:** i.MX EPIT periodic timer model using two helper ptimers (reload + compare).
- **Key symbols/config:** CR/SR/LR/CMP/CNT handling; `imx_epit_update_compare_timer()` encapsulates compare scheduling; hard vs soft reset semantics in `imx_epit_reset()`.
- **Dependencies:** i.MX clock controller (`imx_ccm_get_clock_frequency`), ptimer transaction API, sysbus MMIO/IRQ, VMState with both ptimers.
- **Integration role:** System timer peripheral for i.MX boards; interrupt line asserted from SR/CR bits.
- **Risks:** Correctness depends on strict ptimer transaction ordering (explicit comments); mis-ordering can yield stale counter reads.
- **Study notes:** One of the clearer examples of modeling complex timer semantics with multiple ptimers.

## `sources/virtualization-containers/qemu/hw/timer/imx_gpt.c`
- **Purpose:** i.MX GPT (general-purpose timer) with compare channels, rollover, prescaler, and SoC-specific clock source maps.
- **Key symbols/config:** `imx_gpt_compute_next_timeout()` is central; clock tables (`imx25_gpt_clocks`, `imx6_*`, `imx8*`); soft/hard reset split.
- **Dependencies:** i.MX CCM clock framework, ptimer, trace events (`imx_gpt_*`), VMState including runtime scheduling state (`next_timeout`, `next_int`).
- **Integration role:** Base GPT class behavior shared across multiple i.MX generations via type inheritance and per-variant `instance_init`.
- **Risks:** Recursive timeout recomputation path when host lags (`limit < 0`) is subtle; easy place for edge bugs.
- **Study notes:** Multi-SoC variation is mostly clock-source mapping, not register layout changes.

## `sources/virtualization-containers/qemu/hw/timer/meson.build`
- **Purpose:** Build wiring for `hw/timer` sources by target config.
- **Key symbols/config:** `system_ss.add(...)` and `specific_ss.add(...)` entries; key gates include `CONFIG_I8254`, `CONFIG_IMX`, `CONFIG_IBEX`, etc.
- **Dependencies:** Meson feature symbols from QEMU configuration system.
- **Integration role:** Determines which timer models enter a given build/target binary.
- **Risks:** Mis-gating here silently drops devices from builds; `specific_ss` vs `system_ss` choice matters for target scoping.
- **Study notes:** Useful index of timer models and their config flags.

## `sources/virtualization-containers/qemu/hw/timer/mips_gictimer.c`
- **Purpose:** MIPS GIC shared counter + per-VP compare timers using fixed 100 MHz period (`10 ns`).
- **Key symbols/config:** `TIMER_PERIOD`, `mips_gictimer_get_sh_count()`, `mips_gictimer_store_sh_count()`, per-VP callback path.
- **Dependencies:** QEMU virtual clock and `QEMUTimer`; callback provided by caller (`MIPSGICTimerCB`).
- **Integration role:** Library-style helper (not a qdev type in this file) used by MIPS interrupt-controller logic.
- **Risks:** Arithmetic relies on 32-bit wraparound semantics for compare/wait; count-stop transitions must preserve continuity.
- **Study notes:** Straightforward “software counter + scheduled compare” pattern without MMIO decode.

## `sources/virtualization-containers/qemu/hw/timer/mss-timer.c`
- **Purpose:** SmartFusion2/MSS dual timer block model with two similar channels in one MMIO region.
- **Key symbols/config:** register indices (`R_TIM_*`), control bits (`ENBL`, `ONESHOT`, `INTR`), `timer_update()` + `timer_update_irq()`.
- **Dependencies:** ptimer per channel, sysbus MMIO + IRQs, migration of each timer’s regs+ptimer state.
- **Integration role:** Provides SoC timer IRQ behavior and load/background-load programming.
- **Risks:** 64-bit mode explicitly unsupported; one-shot/periodic behavior is minimal but hardware-compatible only for implemented subset.
- **Study notes:** Good compact example of two-channel replicated register banking.

## `sources/virtualization-containers/qemu/hw/timer/npcm7xx_timer.c`
- **Purpose:** NPCM7xx timer controller with 5 general timers + watchdog in one IP block.
- **Key symbols/config:** TCSR/TICR/TDR/TISR/WTCR register handling; reusable `NPCM7xxBaseTimer` (`expires_ns`, `remaining_ns`); watchdog two-stage interrupt/reset flow.
- **Dependencies:** qdev clock input (`clock`), QEMUTimer API, GPIO reset output, trace hooks, resettable phased reset, VMState for nested structs.
- **Integration role:** Central BMC timing/watchdog peripheral; emits timer IRQs plus watchdog reset signal.
- **Risks:** Many bitfield interactions (prescaler, CRST/CEN conflicts, WTIF/WTRF write-1-clear semantics); easy to regress with partial changes.
- **Study notes:** Rich reference for modeling pause/resume timers with preserved remaining time across CEN toggles and migration.

## `sources/virtualization-containers/qemu/hw/timer/nrf51_timer.c`
- **Purpose:** Nordic nRF51 timer peripheral supporting timer mode and counter mode, compare events, shorts, and interrupt gating.
- **Key symbols/config:** `update_counter()`, `rearm_timer()`, `timer_expire()`, bitmode widths `[16,8,24,32]`, fixed source `16 MHz >> prescaler`.
- **Dependencies:** QEMU virtual timer, sysbus MMIO/IRQ, nRF register constants from headers, trace events.
- **Integration role:** Emulates event/task-driven Nordic peripheral semantics used by firmware SDKs.
- **Risks:** Uses `timer_expire()` internally to resync state on some register writes; behavior is subtle and timing-sensitive.
- **Study notes:** Strong example of task/event hardware model rather than simple countdown register model.

## `sources/virtualization-containers/qemu/hw/timer/pxa2xx_timer.c`
- **Purpose:** PXA25x/27x OS timer block with base 4 match channels and optional extended TM4 channels.
- **Key symbols/config:** register map (`OSMR*`, `OSCR*`, `OSSR`, `OIER`, `OMCR*`), optional feature flag `tm4`, default freq `3.6864 MHz`.
- **Dependencies:** QEMU timers (not ptimer), sysbus IRQs, watchdog action on match3 (`watchdog_perform_action()`), VMState with conditional TM4 array.
- **Integration role:** Core timer/interrupt source for PXA machine models; optional secondary IRQ for TM4 channels.
- **Risks:** Complex channel coupling for TM4 clock-source sharing/snapshot behavior; many legacy/partial semantics marked `XXX`.
- **Study notes:** Older style model with hand-rolled time conversion and many register aliases.

## `sources/virtualization-containers/qemu/hw/timer/renesas_cmt.c`
- **Purpose:** Renesas RX 16-bit compare-match timer (2 channels).
- **Key symbols/config:** `CMSTR/CMCR/CMCNT/CMCOR` field macros; clock divide from `CKS`; `update_events()` schedules channel timers.
- **Dependencies:** sysbus MMIO+IRQ, QEMU timers, input frequency property `input-freq`, migration with tick+timer arrays.
- **Integration role:** Peripheral timer delivering compare-match IRQ pulses.
- **Risks:** In `cmt_read()` CMCR extraction appears to reference `cmstr` instead of `cmcr[ch]` (worth verifying in wider tree); offset remapping for ch0 is non-obvious.
- **Study notes:** Compact but has tricky address normalization (`ch0` starts at +2 in HW view).

## `sources/virtualization-containers/qemu/hw/timer/renesas_tmr.c`
- **Purpose:** Renesas RX 8-bit dual timer with optional cascading mode to form 16-bit behavior.
- **Key symbols/config:** TCR/TCSR/TCORA/TCORB/TCNT/TCCR; event enum (`cmia`, `cmib`, `ovi`, `none`); `update_events()` and `issue_event()`.
- **Dependencies:** QEMU timers, sysbus IRQ triplets per channel (`cmia/c mib/ovi`), input frequency property, VMState.
- **Integration role:** Emulates RX timer/capture/compare interrupt behavior for Renesas boards/MCUs.
- **Risks:** CSS mode handling has unsupported external/invalid modes; 8-bit vs 16-bit access constraints can cause guest-visible errors.
- **Study notes:** Good example of mixed-width register access rules and cascade math.

## `sources/virtualization-containers/qemu/hw/timer/sh_timer.c`
- **Purpose:** SuperH TMU0/1/2 timer subsystem model (standalone initializer `tmu012_init`, not qdev class).
- **Key symbols/config:** per-channel `SHTimerState`, `sh_timer_write()` divisor/flag validation, TMU register mux in `tmu012_read/write`.
- **Dependencies:** ptimer, memory aliases (`P4ADDR`, `A7ADDR`), SH headers, trace hooks.
- **Integration role:** Provides mapped timer MMIO blocks in SH machines with optional third channel/capture/extclk features.
- **Risks:** Save/restore explicitly missing (`/* ??? Save/restore. */`), so migration correctness is incomplete.
- **Study notes:** Legacy non-qdev pattern; useful for understanding older QEMU device composition.

## `sources/virtualization-containers/qemu/hw/timer/sifive_pwm.c`
- **Purpose:** SiFive PWM block model with compare channels and interrupt generation.
- **Key symbols/config:** `CONFIG/COUNT/PWMS/PWMCMPx`; `tick_offset` representation swap depending on enable bits; per-channel timers schedule CMP IP bits.
- **Dependencies:** sysbus MMIO + 4 IRQs, QEMU timers, trace events, migration state.
- **Integration role:** Firmware-visible PWM/timer interrupt source in SiFive SoCs.
- **Risks:** Many features logged as unsupported (`CMPxCENTER`, `CMPxGANG`, direct `CMPxIP` semantics); could diverge from HW for advanced use cases.
- **Study notes:** Subtle enable/disable logic converts between “time zero tick” and “frozen counter” representations.

## `sources/virtualization-containers/qemu/hw/timer/slavio_timer.c`
- **Purpose:** SPARC sun4m SLAVIO system timer + per-CPU timers, including user/system mode switching.
- **Key symbols/config:** 500ns base period, 31-bit visible semantics, `slavio_timer_is_user()`, `slavio_timer_mem_writel()` mode/state machine.
- **Dependencies:** ptimer per timer, sysbus MMIO regions per context, per-CPU IRQs, trace events, migration for full timer array.
- **Integration role:** Critical timing/interrupt source for sun4m multiprocessor emulation.
- **Risks:** Complex mode transitions (`TIMER_MODE`) and mixed counter/limit semantics; easier to break SMP/user-timer behavior.
- **Study notes:** Thorough model of architecture-specific timer semantics, including per-CPU mode bits.

## `sources/virtualization-containers/qemu/hw/timer/sse-counter.c`
- **Purpose:** Arm SSE subsystem shared 64-bit counter (internally scaled/fixed-point conceptually), consumed by other devices.
- **Key symbols/config:** control/status frames, `CNTCR`, `CNTSCR0` scaling, notifier list for consumers, `qdev` clock input.
- **Dependencies:** clock framework (`clock_ns_to_ticks`, `clock_ticks_to_ns`), notifier infra, sysbus MMIO dual-region exposure, migration (clock state).
- **Integration role:** Authoritative timestamp provider for SSE timer devices; supports dynamic clock-change callbacks.
- **Risks:** Writes to scaling while enabled produce “unknown” behavior by spec; model intentionally avoids recalculation in that case.
- **Study notes:** Clean producer/consumer timing architecture with notifier-driven recalculation.

## `sources/virtualization-containers/qemu/hw/timer/sse-timer.c`
- **Purpose:** Arm SSE system timer consuming `SSECounter`, supporting normal compare mode and auto-increment mode.
- **Key symbols/config:** `CNTP_CVAL`, `CNTP_TVAL`, `CNTP_CTL`, auto-inc (`CNTP_AIVAL_*`), `sse_recalc_timer()` and `sse_autoinc()`.
- **Dependencies:** link property to `SSECounter`, QEMU timer, sysbus IRQ/MMIO, migration; callback notifier from counter clock/rate changes.
- **Integration role:** Interrupt-producing timer peripheral layered atop shared counter abstraction.
- **Risks:** Mode interaction (`ENABLE` vs auto-inc `EN/CLR`) is subtle; behavior of ISTATUS in auto-inc mode is inferred from docs ambiguity.
- **Study notes:** Pair with `sse-counter.c`; together they model counter/timer decoupling similar to ARM generic timer concepts.

## `sources/virtualization-containers/qemu/hw/timer/stellaris-gptm.c`
- **Purpose:** Stellaris GPTM model with basic 32-bit countdown and RTC modes.
- **Key symbols/config:** `CFG/TAMR/TBMR/CTL/IMR/RIS/...`; `gptm_reload()`; shared IRQ plus trigger GPIO.
- **Dependencies:** QEMUTimer array, qdev clock input, VMState includes clock and timers.
- **Integration role:** Timer peripheral for Stellaris-class MCU boards.
- **Risks:** Significant unimplemented functionality (PWM mode, many 16-bit modes, TAR/TBR read support); guest compatibility may be limited.
- **Study notes:** Deferred-config design expects guest to disable before reconfig, matching hardware expectations.

## `sources/virtualization-containers/qemu/hw/timer/stm32f2xx_timer.c`
- **Purpose:** STM32F2 timer peripheral skeleton with basic counter/ARR interrupt flow and partial PWM logging.
- **Key symbols/config:** `tim_*` register state, `stm32f2xx_timer_set_alarm()`, `TIM_DIER_UIE` and `TIM_CR1_CEN` gating.
- **Dependencies:** QEMUTimer, sysbus MMIO/IRQ, VMState for register snapshot.
- **Integration role:** Provides minimal timer behavior for STM32F2 machine/peripheral use.
- **Risks:** Simplified model (single periodic alarm path, limited channel compare behavior); may not cover complex STM timer modes.
- **Study notes:** Good candidate for future fidelity work if guest firmware depends on advanced timer features.

## `sources/virtualization-containers/qemu/hw/timer/trace-events`
- **Purpose:** Tracepoint declarations for timer models in this directory.
- **Key symbols/config:** Event names grouped by source file (`imx_gpt_*`, `npcm7xx_*`, `sse_*`, etc.); format strings define runtime trace payload.
- **Dependencies:** QEMU tracing framework (`docs/devel/tracing.rst`), generated trace headers.
- **Integration role:** Unified observability surface for timing/IRQ/debug flow across timer devices.
- **Risks:** Missing tracepoints in a model reduce diagnosability; format changes can break tooling expectations.
- **Study notes:** Use as quick map of “important runtime transitions” per timer model.

## `sources/virtualization-containers/qemu/hw/timer/trace.h`
- **Purpose:** Local include wrapper for generated timer trace header.
- **Key symbols/config:** `#include "trace/trace-hw_timer.h"`.
- **Dependencies:** Build-time trace code generation.
- **Integration role:** Single include point used by timer source files.
- **Risks:** Minimal; mostly build integration glue.
- **Study notes:** Confirms trace events are centrally generated per subsystem.

## `sources/virtualization-containers/qemu/hw/timer/xilinx_timer.c`
- **Purpose:** Xilinx XPS timer/counter model with one or two timer channels and selectable endianness.
- **Key symbols/config:** `TCSR/TLR/TCR` registers, `timer_enable()`, `ARHT` auto-reload, `one-timer-only` and `endianness` properties.
- **Dependencies:** ptimer, sysbus MMIO/IRQ, QEMU endianness property helpers.
- **Integration role:** Implements Xilinx timer IP used in embedded SoCs; both channels share one IRQ line.
- **Risks:** Limited behavior coverage (many TCSR mode bits not deeply modeled); config errors if `endianness` not set (realize fails).
- **Study notes:** Clear minimal model for count-up/down + interrupt/autoreload behavior with shared interrupt aggregation.

