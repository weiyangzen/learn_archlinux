# Research: sources/virtualization-containers/qemu/include/hw/rtc/mc146818rtc_regs.h

Source group: `group-036413-a7951269a065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/rtc/allwinner-rtc.h`
- Purpose: Declares the QOM/SysBus interface for Allwinner RTC emulation, with one abstract base type plus SoC-family variants (`sun4i`, `sun6i`, `sun7i`).
- Important symbols/configuration: `AW_RTC_REGS_MAXADDR` (0x200), `AW_RTC_REGS_NUM`, type names (`TYPE_AW_RTC*`), `AwRtcState.base_year`, class hooks `read`/`write`, and class-provided `regmap` + `regmap_size`.
- Dependencies: `qom/object.h`, `hw/core/sysbus.h`, `MemoryRegion`, `SysBusDevice`.
- Integration role: Serves as a polymorphic contract so generic RTC code can operate while per-family code supplies register map semantics and register access behavior.
- Risks: `base_year` mismatch with guest driver expectations can shift wall-clock interpretation; fixed `regs` array sizing assumes register space bounds remain valid for all supported variants; correctness depends on class callback coverage.
- Study notes: Track where each family class populates `regmap` and callbacks; verify migration/reset paths preserve `base_year` and register state coherently.

## `sources/virtualization-containers/qemu/include/hw/rtc/aspeed_rtc.h`
- Purpose: Defines state for ASPEED RTC device model.
- Important symbols/configuration: `TYPE_ASPEED_RTC`, `reg[0x18]`, `offset` (`int64_t`), `iomem`, single `irq`.
- Dependencies: `hw/core/sysbus.h`, `qom/object.h`, IRQ + memory-mapped device infrastructure.
- Integration role: SysBus RTC peripheral for ASPEED BMC machine models, exposing MMIO registers and interrupt signaling.
- Risks: `offset` handling is central to guest-visible time continuity; register array size is hard-coded and must match implementation decode logic.
- Study notes: Inspect corresponding `.c` for epoch/reference clock choice and how alarm/periodic IRQ behavior maps into `reg[]`.

## `sources/virtualization-containers/qemu/include/hw/rtc/goldfish_rtc.h`
- Purpose: Declares Google Goldfish virtual RTC device state used by Android-oriented virtual platforms.
- Important symbols/configuration: `TYPE_GOLDFISH_RTC`, `tick_offset`, `tick_offset_vmstate`, `alarm_next`, `alarm_running`, `irq_pending`, `irq_enabled`, `time_high`, `big_endian`, plus `QEMUTimer *timer`.
- Dependencies: SysBus/QOM core, QEMU timer framework, IRQ delivery.
- Integration role: Implements guest clock/alarm register behavior and endianness-sensitive MMIO interface for Goldfish-compatible guests.
- Risks: Multiple alarm/IRQ state flags increase risk of stale pending interrupts; migration correctness depends on `tick_offset_vmstate`; endianness toggling can cause subtle register layout bugs.
- Study notes: Verify migration/load logic and alarm re-arming paths; confirm `time_high` synchronization with split time register access.

## `sources/virtualization-containers/qemu/include/hw/rtc/m48t59.h`
- Purpose: Provides an `Nvram` interface class abstraction (not a concrete device struct here) for M48T59/M48T08-style NVRAM/RTC integration points.
- Important symbols/configuration: `TYPE_NVRAM`, `NvramClass` virtual methods `read`, `write`, `toggle_lock`, class/interface checker macros.
- Dependencies: `exec/hwaddr.h`, `qom/object.h`, QOM interface machinery (`InterfaceClass`).
- Integration role: Defines a pluggable NVRAM contract so concrete devices expose uniform access/lock control semantics.
- Risks: No default behavior in interface means implementers must correctly enforce locking and bounds; callers must respect interface casting/checks.
- Study notes: Locate concrete implementers to understand actual RTC/NVRAM map and lock semantics; trace where `toggle_lock` is invoked (firmware writes, protection mode switches).

## `sources/virtualization-containers/qemu/include/hw/rtc/mc146818rtc.h`
- Purpose: Declares the classic MC146818/PC CMOS RTC ISA device state and public helper APIs.
- Important symbols/configuration: `TYPE_MC146818_RTC`, `cmos_data[128]`, `cmos_index`, `RTC_ISA_IRQ` (8), `base_year`, `offset`, periodic/update/coalesced timers, `LostTickPolicy`, reinjection/coalescing counters, notifier hooks, and linked-list membership.
- Dependencies: ISA bus (`hw/isa/isa.h`), QAPI machine types (`LostTickPolicy`), timer and notifier infrastructure, QOM.
- Integration role: Core RTC/CMOS component for PC-compatible machines; provides CMOS byte access helpers and init entry point.
- Risks: Timer/IRQ coalescing and reinjection logic is complex and timing-sensitive; suspend/reset notifier interactions can regress clock continuity; guest-visible CMOS correctness relies on disciplined register updates.
- Study notes: Cross-read with `mc146818rtc_regs.h` and implementation for register A/B/C state machine behavior, especially periodic IRQ and update-ended semantics.

## `sources/virtualization-containers/qemu/include/hw/rtc/mc146818rtc_regs.h`
- Purpose: Defines MC146818 register indices/bit masks and inline conversion helpers for periodic timer timing.
- Important symbols/configuration: RTC register constants (`RTC_SECONDS`...`RTC_REG_D`), century byte mappings, `REG_A_UIP`, `REG_B_*`, `REG_C_*`, `RTC_CLOCK_RATE` (32768), `periodic_period_to_clock()`, `periodic_clock_to_ns()`.
- Dependencies: `qemu/timer.h`, `qemu/host-utils.h` (`muldiv64`).
- Integration role: Shared low-level register/timing contract used by RTC implementation and possibly board/firmware-facing CMOS logic.
- Risks: Misinterpreting `period_code <= 2` remap logic changes periodic interrupt frequency; wrong binary/BCD or 12/24h handling around these masks can break guest time.
- Study notes: Validate helper outputs against MC146818 datasheet frequency table and confirm call sites guard invalid period codes correctly.

## `sources/virtualization-containers/qemu/include/hw/rtc/pl031.h`
- Purpose: Declares ARM PrimeCell PL031 RTC device state.
- Important symbols/configuration: `TYPE_PL031`, registers/state fields `mr`, `lr`, `cr`, `im`, `is`, migration-related `tick_offset_vmstate`, `tick_offset_migrated`, live `tick_offset`, timer + IRQ.
- Dependencies: SysBus, QEMU timer subsystem, QOM.
- Integration role: Memory-mapped ARM RTC peripheral for AMBA-based machine models, including migration-safe tick offset handling.
- Risks: Migration continuity is explicitly sensitive (`tick_offset_vmstate` vs host absolute clock); register semantics (`IM/IS` interrupt behavior) can cause guest IRQ anomalies if mismodeled.
- Study notes: Inspect VMState description and load-time compatibility logic around `tick_offset_migrated`; verify alarm/match behavior around `mr` and `lr`.

## `sources/virtualization-containers/qemu/include/hw/rtc/sun4v-rtc.h`
- Purpose: Minimal public init API for sun4v TOD clock device.
- Important symbols/configuration: `sun4v_rtc_init(hwaddr addr)`.
- Dependencies: `exec/hwaddr.h`.
- Integration role: Board/platform code calls this to instantiate/map sun4v RTC at a physical address.
- Risks: Header exposes no state/type info, so integration correctness depends entirely on implementation-side assumptions (address map, lifecycle).
- Study notes: Follow call sites in SPARC/sun4v machine code to confirm mapping, reset ordering, and guest firmware expectations.

## `sources/virtualization-containers/qemu/include/hw/rtc/xlnx-zynqmp-rtc.h`
- Purpose: Defines Xilinx ZynqMP RTC model interface, register map macros, bitfields, and device state.
- Important symbols/configuration: `TYPE_XLNX_ZYNQMP_RTC`, full `REG32`/`FIELD` map (time set/read, calibration, alarm, interrupt status/mask/en/dis, address-error controls, `CONTROL`, `SAFETY_CHK`), `XLNX_ZYNQMP_RTC_R_MAX`, dual IRQ lines (`irq_rtc_int`, `irq_addr_error_int`), `tick_offset`, `regs[]`, `regs_info[]`.
- Dependencies: `hw/core/register.h` register-framework macros, SysBus/QOM.
- Integration role: Rich MMIO RTC peripheral with structured register metadata (`RegisterInfo`) for decode/validation and separate functional/error interrupt channels.
- Risks: Large register surface with many enable/mask/dis registers is prone to inconsistent bit semantics; `SLVERR_ENABLE` and address-error IRQ path can be mishandled if invalid-access plumbing is incomplete; calibration fields require precise modeling to avoid drift discrepancies.
- Study notes: Compare `regs_info` initialization and read/write callbacks in implementation against this map; verify interrupt mask/enable precedence and side effects for status-clear paths.

