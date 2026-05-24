# Research: sources/virtualization-containers/qemu/hw/watchdog/cmsdk-apb-watchdog.c

Source group: `group-036353-68b7d6033285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/watchdog/Kconfig`
- **Purpose**: Declares build-time feature toggles for watchdog device models.
- **Key config symbols**:
  - `CMSDK_APB_WATCHDOG`, `ALLWINNER_WDT` both `select PTIMER`.
  - `WDT_IB6300ESB` depends on `PCI`, default enabled when `PCI_DEVICES`.
  - `WDT_IB700` depends on `ISA_BUS`, default enabled.
  - `WDT_DIAG288`, `WDT_IMX2`, `WDT_SBSA` are plain bool options.
- **Integration role**: Drives conditional compilation used by `hw/watchdog/meson.build`.
- **Risk/study notes**: Defaults vary by bus/platform, so “missing watchdog device” issues may be config, not code.

## `sources/virtualization-containers/qemu/hw/watchdog/allwinner-wdt.c`
- **Purpose**: SysBus watchdog emulation for Allwinner SoCs, with two variants (`sun4i`, `sun6i`).
- **Important symbols/behavior**:
  - Abstract base type `TYPE_AW_WDT`; concrete `TYPE_AW_WDT_SUN4I`, `TYPE_AW_WDT_SUN6I`.
  - Variant-specific class hooks: `read/write`, `can_reset_system`, `is_key_valid`, `get_intv_value`.
  - Timer reload mapping via `allwinner_wdt_count_map` (0.5s units, ptimer at 2Hz).
  - Reset action only on timer expiry when watchdog enabled and reset-enable bit set.
- **Dependencies**: QOM/sysbus, `ptimer`, `system/watchdog.h`, migration (`VMSTATE_PTIMER` + regs), tracing.
- **Integration role**: Converts guest MMIO writes (`CTRL`, `MODE`, `CFG`) into watchdog arm/kick/reset behavior.
- **Risks/study notes**:
  - Many registers are pass-through/unimplemented stubs; guest-visible behavior may be incomplete.
  - `regmap_size * 4` sizing relies on sparse regmap arrays; worth validating offset coverage per SoC.

## `sources/virtualization-containers/qemu/hw/watchdog/cmsdk-apb-watchdog.c`
- **Purpose**: Emulates ARM CMSDK APB watchdog plus Luminary/Stellaris variant.
- **Important symbols/behavior**:
  - Register layout via `REG32/FIELD`; lock/unlock via `WDOGLOCK` (`0x1ACCE551` unlock).
  - Two-stage timeout semantics: first expiry raises interrupt (`intstatus`), second raises reset status and stops timer.
  - `cmsdk_apb_watchdog_update()` centralizes IRQ line and `watchdog_perform_action()`.
  - Luminary mode gates/changes ITCR/ITOP/TEST behavior and CONTROL write semantics.
- **Dependencies**: sysbus IRQ/MMIO, input clock (`qdev_clock_in`), ptimer, migration, tracing, global watchdog action.
- **Integration role**: Board must wire `WDOGCLK`; model enforces clock presence at realize.
- **Risks/study notes**:
  - Locking prevents most writes; guest mis-sequencing looks like “device stuck”.
  - Some Luminary TEST behavior is explicitly unimplemented (`LOG_UNIMP`).

## `sources/virtualization-containers/qemu/hw/watchdog/meson.build`
- **Purpose**: Build wiring for watchdog sources.
- **Important config mapping**:
  - `CONFIG_*` toggles map directly to source files (`allwinner`, `cmsdk`, `i6300esb`, `ib700`, `diag288`, `aspeed`, `imx2`, `sbsa`).
  - `spapr_watchdog.c` is under `specific_ss` with `CONFIG_PSERIES`.
- **Integration role**: Final source inclusion layer after Kconfig resolution.
- **Risks/study notes**: If a model appears absent at runtime, check both Kconfig symbol and meson condition.

## `sources/virtualization-containers/qemu/hw/watchdog/sbsa_gwdt.c`
- **Purpose**: SBSA generic watchdog (rev1-style) with control and refresh frames.
- **Important symbols/behavior**:
  - Key regs: `WCS`, `WOR/WORU` (48-bit offset), `WCV/WCVU` compare value, `WRR` refresh.
  - Timeout flow: first expiry sets `WS0` + IRQ; second sets `WS1` + performs watchdog action.
  - `clock-frequency` property (`freq`, default `62_500_000`) controls timing math.
- **Dependencies**: sysbus MMIO+IRQ, `QEMU_CLOCK_VIRTUAL` timer, migration, global watchdog action.
- **Integration role**: ARM server-style watchdog device with explicit refresh frame semantics.
- **Risks/study notes**:
  - Correctness depends on board-provided frequency matching guest timer expectations.
  - Code resets internal state before watchdog action for non-debug/none/pause to reduce race windows.

## `sources/virtualization-containers/qemu/hw/watchdog/spapr_watchdog.c`
- **Purpose**: pSeries watchdog hypercall implementation (`H_WATCHDOG`) and per-watchdog device objects.
- **Important symbols/behavior**:
  - Bitfield protocol (`PSERIES_WDTF_*`) for start/stop/query/query_lpm.
  - Actions: poweroff, hard restart, dump-restart.
  - `LEAVE_OTHER` controls whether one watchdog timeout stops others.
  - Uses virtual clock ms timers per watchdog.
- **Dependencies**: sPAPR machine state, PPC CPU/hypercall plumbing, migration, tracing.
- **Integration role**: Firmware/guest-facing hypercall service rather than MMIO watchdog block.
- **Risks/study notes**:
  - `WDT_MIN_TIMEOUT` check rejects very small values (`<=1ms`).
  - Stop-all semantics use special watchdog number `~0ULL`.

## `sources/virtualization-containers/qemu/hw/watchdog/trace-events`
- **Purpose**: Tracepoint declarations for watchdog subsystem and device-specific models.
- **Coverage**:
  - Allwinner/CMSDK read-write/reset/timer events.
  - Aspeed, i.MX2, sPAPR, and global watchdog action events.
- **Integration role**: Generates trace stubs consumed through local `trace.h`.
- **Risks/study notes**: Useful first-line observability for “watchdog fired unexpectedly” and guest register access debugging.

## `sources/virtualization-containers/qemu/hw/watchdog/trace.h`
- **Purpose**: Single include wrapper to generated trace header (`trace/trace-hw_watchdog.h`).
- **Integration role**: Normalized include point for all files in this directory.
- **Study notes**: No logic; purely build/trace glue.

## `sources/virtualization-containers/qemu/hw/watchdog/watchdog.c`
- **Purpose**: Global watchdog action policy and QMP setter.
- **Important symbols/behavior**:
  - Global `watchdog_action` default is `WATCHDOG_ACTION_RESET`.
  - `watchdog_perform_action()` dispatches to reset/shutdown/poweroff/pause/debug/none/NMI.
  - Emits `WATCHDOG` QAPI events for all actions.
- **Dependencies**: runstate/system control, QAPI events, NMI monitor, tracing.
- **Integration role**: Common backend invoked by all watchdog device models on terminal expiry.
- **Risks/study notes**:
  - `WATCHDOG_ACTION_POWEROFF` calls `exit(0)` directly.
  - Pause path has special deadlock-avoidance handling.

## `sources/virtualization-containers/qemu/hw/watchdog/wdt_aspeed.c`
- **Purpose**: ASPEED watchdog family model with SoC-specific subclasses (2400/2500/2600/1030/2700).
- **Important symbols/behavior**:
  - Core regs: reload, restart magic (`0x4755`), control bits, reset width/masks.
  - Class hooks customize control sanitization, reload timing, pulse handling, MMIO size, defaults.
  - Expiry checks SCU reset-control bit (`SCU_RESET_SDRAM`) before applying watchdog action.
- **Dependencies**: SysBus, SCU link property, virtual timers, migration, tracing, global watchdog action.
- **Integration role**: BMC watchdog tied to ASPEED SoC reset domain behavior.
- **Risks/study notes**:
  - Multiple registers are TODO/unimplemented.
  - Realize hard-asserts `scu` link; board wiring must provide it.
  - `pclk` frequency is fixed placeholder (`24MHz`) with FIXME note.

## `sources/virtualization-containers/qemu/hw/watchdog/wdt_diag288.c`
- **Purpose**: s390x DIAG288 watchdog backend with init/change/cancel operations.
- **Important symbols/behavior**:
  - `wdt_diag288_handle_timer()` dispatches `INIT`, `CHANGE`, `CANCEL`.
  - Expiry path conditionally self-resets internal state before invoking global watchdog action.
- **Dependencies**: virtual timer, global reset/watchdog frameworks, migration.
- **Integration role**: Implements architecture-specific watchdog control path (not generic MMIO).
- **Risks/study notes**:
  - Invalid function/state returns `-1`; caller-side error mapping should be verified in arch code.
  - Uses seconds granularity (`timeout * NANOSECONDS_PER_SECOND`).

## `sources/virtualization-containers/qemu/hw/watchdog/wdt_i6300esb.c`
- **Purpose**: Intel 6300ESB PCI watchdog model with two-stage timeout behavior.
- **Important symbols/behavior**:
  - PCI config regs (`ESB_CONFIG_REG`, `ESB_LOCK_REG`) and MMIO regs (`TIMER1/2`, reload/unlock flow).
  - Unlock sequence (`0x80` then `0x86`) gates sensitive register writes.
  - Stage1 can signal IRQ/SMI (currently informational prints), stage2 triggers global watchdog action.
  - Supports free-run mode, lock/enable behavior, reboot-flag compatibility quirk.
- **Dependencies**: PCI device framework, MMIO BAR, virtual timer, migration, global watchdog action.
- **Integration role**: Legacy x86 server watchdog used via PCI config + BAR access.
- **Risks/study notes**:
  - Stage1 interrupt delivery is not fully implemented (“would send ... if I knew how”).
  - Timing conversion depends on clock-scale assumptions and magic `30ns` tick comment.
  - Migration versioning contains historical workaround (`version_id = 10000`).

## `sources/virtualization-containers/qemu/hw/watchdog/wdt_ib700.c`
- **Purpose**: ISA iBASE700 watchdog via fixed I/O ports.
- **Important symbols/behavior**:
  - Enable writes at port `0x443`, disable at `0x441`.
  - Lower nibble maps to timeout via `time_map` (30s down to 0s).
  - Expiry invokes global watchdog action then stops timer.
- **Dependencies**: ISA port-IO framework, virtual timer, migration.
- **Integration role**: Simple legacy ISA watchdog with minimal register model.
- **Risks/study notes**:
  - No readback/state registers; guest visibility is limited.
  - 0-second mapping exists (`time_map[15]=0`), so invalid/config edge writes may fire immediately.

## `sources/virtualization-containers/qemu/hw/watchdog/wdt_imx2.c`
- **Purpose**: i.MX2 watchdog model with optional pretimeout interrupt support.
- **Important symbols/behavior**:
  - Two ptimers: main timeout (`timer`) and optional pretimeout IRQ (`itimer`).
  - Refresh sequence requires `WSR` write pair (`SEQ1` then `SEQ2`) to reload without restart path.
  - `WCR` write can force immediate watchdog action on critical bit patterns.
  - Locking semantics for `WCR/WICR` fields are modeled.
- **Dependencies**: SysBus MMIO+IRQ, ptimer, migration, trace, global watchdog action.
- **Integration role**: Embedded SoC watchdog with configurable pretimeout path.
- **Risks/study notes**:
  - Lock/bit-preservation code is subtle and easy to regress.
  - Potential code-quality concern: `WCR` write path references `s->wicr` in places where `s->wcr` seems expected; worth targeted audit.
  - Reset initializes several lock flags; verify all lock fields are consistently reset and migrated.

