# Research: sources/virtualization-containers/qemu/hw/rtc/xlnx-zynqmp-rtc.c

Source group: `group-036314-da3f785d6303`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/rtc/Kconfig`
- **Purpose:** Declares build-time RTC feature toggles used by QEMU’s Kconfig flow.
- **Important symbols/config:** `DS1338`, `M41T80`, `M48T59`, `PL031`, `MC146818RTC`, `SUN4V_RTC`, `GOLDFISH_RTC`, `LS7A_RTC`, `RS5C372_RTC`.
- **Dependencies:** I2C-backed RTCs (`DS1338`, `M41T80`, `RS5C372_RTC`) depend on `I2C`; `MC146818RTC` depends on `ISA_BUS`.
- **Integration role:** Feeds Meson conditionals (`CONFIG_*`) that include per-device source files.
- **Risks:** Silent feature omission if bus dependency not enabled; default-`y if I2C_DEVICES` can pull in more devices than expected.

### `sources/virtualization-containers/qemu/hw/rtc/allwinner-rtc.c`
- **Purpose:** SysBus emulation for Allwinner RTC variants (`sun4i`, `sun6i`, `sun7i`) with variant-specific register maps.
- **Important symbols/config:** `AwRtcState/AwRtcClass`, `allwinner_rtc_sun4i_regmap`, `allwinner_rtc_sun6i_regmap`, `base-year` property, LOSC flags `REG_LOSC_YMD/HMS`.
- **Dependencies:** QOM type hierarchy, `MemoryRegionOps`, `qemu_get_timedate()`, VM migration (`VMSTATE_UINT32_ARRAY(regs)`), trace hooks.
- **Integration role:** Abstract base type `TYPE_AW_RTC` + concrete subtype registration; board code selects subtype by compatible SoC.
- **Risks:** Many registers log `LOG_UNIMP`; sun4i-specific handlers are stubs; invalid register detection relies on sparse regmap entries; write path ignores `size` beyond access constraints.
- **Study notes:** Confirm companion header (`hw/rtc/allwinner-rtc.h`) for register array sizing and subtype names.

### `sources/virtualization-containers/qemu/hw/rtc/aspeed_rtc.c`
- **Purpose:** ASPEED RTC model with counter registers + control/lock semantics.
- **Important symbols/config:** `COUNTER1/COUNTER2`, `CONTROL`, bits `RTC_UNLOCKED` and `RTC_ENABLED`, `offset` time model.
- **Dependencies:** SysBus IRQ/MMIO wiring, `qemu_get_timedate()`/`qemu_timedate_diff()`, VMState with `reg[]` and `offset`.
- **Integration role:** Used by ASPEED SoC machines; provides guest-visible date/time registers and migration-stable offset.
- **Risks:** Alarm registers are unimplemented (`LOG_UNIMP`), IRQ line is initialized but not actively used for alarm delivery; correctness depends on lock bit behavior in guest driver.
- **Study notes:** Compare guest AST RTC driver expectations for alarm/interrupt support.

### `sources/virtualization-containers/qemu/hw/rtc/ds1338.c`
- **Purpose:** I2C DS1338 RTC + NVRAM emulation with rolling register pointer and time snapshot semantics.
- **Important symbols/config:** `NVRAM_SIZE=64`, `offset`, `wday_offset`, `ptr`, `addr_byte`, hour-mode flags (`HOURS_12/HOURS_PM`), control flag handling (`CTRL_OSF`).
- **Dependencies:** I2C slave callbacks (`event/send/recv`), BCD helpers, VMState v2 including compatibility field `wday_offset`.
- **Integration role:** Generic I2C peripheral for machine I2C buses, with time registers in first 7 bytes and control/NVRAM in remaining bytes.
- **Risks:** `CH` bit is explicitly TODO (clock-stop not implemented); behavior relies on START/START_RECV sequencing; wraparound-triggered recapture can surprise naive bulk reads.
- **Study notes:** Good reference implementation for simple I2C RTC state machine in QEMU.

### `sources/virtualization-containers/qemu/hw/rtc/exynos4210_rtc.c`
- **Purpose:** Samsung Exynos4210 RTC with alarm + tick interrupt generators and 1Hz time progression.
- **Important symbols/config:** register offsets (`RTCCON`, `TICCNT`, `RTCALM`, BCD regs), `RTC_ENABLE`, `TICK_TIMER_ENABLE`, `ptimer`/`ptimer_1Hz`, `current_tm`.
- **Dependencies:** SysBus MMIO/IRQ, dual ptimers, BCD conversion helpers, VMState storing timers + `current_tm` fields.
- **Integration role:** Exynos SoC peripheral backing guest RTC/alarm/tick IRQ behavior.
- **Risks:** Alarm match logic sets interrupt if **any** enabled field matches (not an all-fields conjunction), which may diverge from hardware expectations; no strict input validation for all BCD writes.
- **Study notes:** Timer transaction blocks are important for coherent frequency/enable changes.

### `sources/virtualization-containers/qemu/hw/rtc/goldfish_rtc.c`
- **Purpose:** Android Goldfish virtual RTC with 64-bit time counter, alarm scheduling, and IRQ masking.
- **Important symbols/config:** split regs `RTC_TIME_LOW/HIGH`, `RTC_ALARM_LOW/HIGH`, `tick_offset`, `alarm_next`, `irq_pending`, `big-endian` property.
- **Dependencies:** SysBus device, QEMU timer on `rtc_clock`, migration with backward compatibility (`tick_offset_vmstate`, `post_load` fixup), `deposit64`.
- **Integration role:** Platform RTC for Goldfish/Android virtual hardware; provides guest-settable current time via offset adjustments.
- **Risks:** Alarm activation occurs on low-part write path (high-part write alone does not arm); correctness depends on guest write ordering.
- **Study notes:** Good example of endian-selectable `MemoryRegionOps` array and migration-version conversion.

### `sources/virtualization-containers/qemu/hw/rtc/ls7a_rtc.c`
- **Purpose:** LoongArch LS7A RTC implementing TOY clock + tick-based RTC with three match timers each.
- **Important symbols/config:** `SYS_TOY*`/`SYS_RTC*` registers, control bits via `FIELD()` macros (`RTCEN`, `TOYEN`, `EO`), offsets `offset_toy/offset_rtc`, timer arrays.
- **Dependencies:** SysBus IRQ/MMIO, QEMU timers (`timer_new_ms`), `rtc_clock`, registerfields API helpers, migration pre-save/post-load timer rearming.
- **Integration role:** Provides combined calendar and counter RTC behavior for LS7A chipset emulation.
- **Risks:** Mixed units (ticks/ns/ms paths) need careful review; limited error reporting on invalid register accesses; several struct fields unused in this file (`data`, `tidx`, trims).
- **Study notes:** Enable/disable transitions are handled by stop/start helpers, central to race-free behavior after migration/reset.

### `sources/virtualization-containers/qemu/hw/rtc/m41t80.c`
- **Purpose:** Minimal I2C emulation of M41T80 serial RTC (mostly read path for time registers).
- **Important symbols/config:** single state field `addr`; register window 0..19 with time at 1..7 and hundredths at 0.
- **Dependencies:** I2C callbacks, BCD conversion, host time sources (`qemu_get_timedate`, `g_get_real_time`).
- **Integration role:** Lightweight RTC device for boards expecting M41T80 presence.
- **Risks:** No migration state, no writable time-setting logic, many registers unimplemented (`LOG_UNIMP`), possible guest feature gaps.
- **Study notes:** Useful contrast against fuller RTC models (DS1338/RS5C372).

### `sources/virtualization-containers/qemu/hw/rtc/m48t59-internal.h`
- **Purpose:** Shared internal definitions for M48T02/08/59 family core + bus frontends.
- **Important symbols/config:** `M48txxInfo` model metadata; `M48t59State` (timers, offsets, buffer, lock); common APIs (`m48t59_read/write/reset_common/realize_common`).
- **Dependencies:** Consumed by both sysbus and ISA wrappers.
- **Integration role:** Keeps model-independent RTC/NVRAM logic centralized.
- **Risks:** Shared mutable fields (`lock`, `addr`, timers) require strict lifecycle coordination across wrappers.
- **Study notes:** Start here before reading `m48t59-isa.c` and `m48t59.c` interactions.

### `sources/virtualization-containers/qemu/hw/rtc/m48t59-isa.c`
- **Purpose:** ISA bus adapter for M48T59 NVRAM/RTC core.
- **Important symbols/config:** abstract `TYPE_M48TXX_ISA`, concrete `isa-m48t59`; properties `base-year`, `iobase`, `irq`.
- **Dependencies:** ISA IRQ allocation/IO port registration, shared core functions from `m48t59.c`, Nvram interface (`TYPE_NVRAM`).
- **Integration role:** Exposes common M48T59 behavior to ISA-based machines.
- **Risks:** Only model 59 is exposed here; invalid IRQ rejected at realize; `iobase=0` disables IO port registration.
- **Study notes:** Wrapper is thin; core logic lives in common implementation.

### `sources/virtualization-containers/qemu/hw/rtc/m48t59.c`
- **Purpose:** Core emulation for M48T02/08/59 RTC+NVRAM plus sysbus frontend and Nvram interface implementation.
- **Important symbols/config:** direct NVRAM access, TOD registers at high offsets (`0x1FF*`/`0x07F*`), alarm/watchdog timers, lock zones, model-size table for sysbus types.
- **Dependencies:** QEMU timers (`rtc_clock` + `QEMU_CLOCK_VIRTUAL`), watchdog framework, BCD helpers, migration (`vmstate_m48t59`), trace events.
- **Integration role:** Shared engine behind both sysbus and ISA variants; registers device/interface types dynamically from model table.
- **Risks:** Time arithmetic mixes sources and units in callbacks; many hardware-specific edge cases (stop bit, lock bits, alarm repeat modes) concentrated here and easy to regress.
- **Study notes:** Focus on `m48t59_read/write()` switch tables and timer callbacks (`alarm_cb`, `watchdog_cb`) for behavioral understanding.

### `sources/virtualization-containers/qemu/hw/rtc/mc146818rtc.c`
- **Purpose:** Full MC146818/CMOS RTC emulation for ISA PCs, including periodic/update/alarm IRQs, CMOS storage, ACPI AML exposure.
- **Important symbols/config:** CMOS regs (`RTC_REG_A/B/C/D`), timing constants, lost-tick policies (`SLEW`/`DISCARD`), `base_year`, IRQ coalescing/reinjection, suspend notifier.
- **Dependencies:** ISA device model, timers (`periodic_timer`, `update_timer`, optional `coalesced_timer`), KVM IRQ delivery helpers, replay integration, ACPI AML interface, QAPI RTC change events.
- **Integration role:** Canonical PC RTC backend; also exports helper APIs (`mc146818rtc_set_cmos_data/get`) and machine alias property (`rtc-time`).
- **Risks:** Complex state machine with many race-sensitive paths (SET mode, UIP, timer rescheduling, migration/replay branches); policy-dependent interrupt behavior can affect guest timekeeping.
- **Study notes:** Read in layers: time representation (`base_rtc/offset/last_update`), interrupt generation, then migration hooks.

### `sources/virtualization-containers/qemu/hw/rtc/meson.build`
- **Purpose:** Build-system wiring from `CONFIG_*` symbols to RTC source inclusion.
- **Important symbols/config:** conditional adds for each RTC implementation (`CONFIG_DS1338`, `CONFIG_M48T59`, `CONFIG_MC146818RTC`, etc.).
- **Dependencies:** Consumes Kconfig-generated config symbols; special conjunction for ISA wrapper (`['CONFIG_ISA_BUS', 'CONFIG_M48T59']`).
- **Integration role:** Final gate deciding which RTC objects enter `system_ss`.
- **Risks:** Misaligned Kconfig/Meson symbol names would silently drop devices from build.

### `sources/virtualization-containers/qemu/hw/rtc/pl031.c`
- **Purpose:** ARM PrimeCell PL031 RTC emulation with alarm interrupt and ARM ID registers.
- **Important symbols/config:** regs `RTC_DR/MR/LR/IMSC/RIS/MIS/ICR`, `tick_offset`, timer callback `pl031_interrupt`, ID bytes at `0xfe0..0xfff`.
- **Dependencies:** SysBus IRQ/MMIO, `rtc_clock`, QAPI RTC change event on LR write, migration compatibility subsection for corrected `tick_offset`.
- **Integration role:** Standard ARM board RTC peripheral with simple second-based count and match alarm.
- **Risks:** Counter is 32-bit and wraps naturally; migration compatibility path can still cause backward-time artifacts when source lacked new subsection.
- **Study notes:** `pre_save/pre_load/post_load` comments document historical migration pitfalls clearly.

### `sources/virtualization-containers/qemu/hw/rtc/rs5c372.c`
- **Purpose:** I2C emulation of Ricoh RS5C372/R222x RTC (newer, based on DS1338 model).
- **Important symbols/config:** `NVRAM_SIZE=0x10`, pointer/address format split (`ptr` high nibble + `tx_format` low nibble), 12h/24h control via `CTRL2_24` in `nvram[0xf]`, default address `0x32`.
- **Dependencies:** I2C callbacks, BCD/time helpers, resettable interface (`hold` phase), migration state with `tx_format`.
- **Integration role:** Compact RTC option for I2C buses with distinct command/address framing.
- **Risks:** `tx_format` is stored but not acted on in transfer logic; start-recv forces pointer to `0xf`, so guest protocol assumptions matter.
- **Study notes:** Compare with DS1338 to see reused patterns vs protocol-specific differences.

### `sources/virtualization-containers/qemu/hw/rtc/sun4v-rtc.c`
- **Purpose:** Minimal sun4v TOD clock device exposing realtime seconds split across two 32-bit reads.
- **Important symbols/config:** read returns `get_clock_realtime()/NANOSECONDS_PER_SECOND`; big-endian MMIO; helper `sun4v_rtc_init(hwaddr)`.
- **Dependencies:** SysBus device model, direct realtime clock access, trace hooks.
- **Integration role:** Simple SPARC sun4v platform RTC source.
- **Risks:** Writes are ignored (trace only); no migration state; host realtime coupling may differ from virtualized-clock expectations.
- **Study notes:** Extremely small model, easy anchor for understanding basic SysBus RTC plumbing.

### `sources/virtualization-containers/qemu/hw/rtc/trace-events`
- **Purpose:** Declares tracepoints for RTC device operations and notable events.
- **Important symbols/config:** read/write traces for allwinner/pl031/aspeed/ds1338/m48t59/mc146818/goldfish/rs5c372/sun4v; alarm/irq traces where available.
- **Dependencies:** Auto-generated trace headers (`trace/trace-hw_rtc.h`) consumed by each source file.
- **Integration role:** Runtime observability for MMIO/I2C accesses and timer-driven behavior.
- **Risks:** Coverage is uneven across devices (some models have sparse traces), so debugging complex paths may still require extra instrumentation.

### `sources/virtualization-containers/qemu/hw/rtc/trace.h`
- **Purpose:** Local include shim for generated RTC trace declarations.
- **Important symbols/config:** `#include "trace/trace-hw_rtc.h"`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Keeps per-file includes simple and consistent.
- **Risks:** Build breaks if trace generation is misconfigured, but file itself is trivial.

### `sources/virtualization-containers/qemu/hw/rtc/xlnx-zynqmp-rtc.c`
- **Purpose:** Xilinx ZynqMP RTC model using QEMU register-framework (`RegisterAccessInfo`) and dual interrupt lines.
- **Important symbols/config:** register block descriptors (`rtc_regs_info`), IRQ mask/status update helpers, `tick_offset`, reset defaults, VMState with pre/post migration offset adjustment.
- **Dependencies:** SysBus MMIO/IRQs, generic register API (`register_init_block32`), `rtc_clock`, trace event for host-time seed.
- **Integration role:** SoC RTC peripheral with structured register handling and interrupt mask/control semantics.
- **Risks:** Several registers are marked `unimp`/stub-like (`SET_TIME_WRITE`, calibration path, alarm behavior), so guest-visible functionality may be partial.
- **Study notes:** Good example of using QEMU’s register abstraction instead of ad-hoc switch-based MMIO handlers.

