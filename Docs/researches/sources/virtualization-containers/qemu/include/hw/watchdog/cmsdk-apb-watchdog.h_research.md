# Research: sources/virtualization-containers/qemu/include/hw/watchdog/cmsdk-apb-watchdog.h

Source group: `group-036431-97a9fa68548e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/watchdog/allwinner-wdt.h`
- **Purpose**: Declares a polymorphic QEMU SysBus watchdog model for Allwinner SoCs, with common state plus per-family behavior hooks (`sun4i` vs `sun6i`).
- **Important symbols/config**: `TYPE_AW_WDT*`, `AW_WDT_REGS_NUM=5`, `AwWdtState.regs[]`, class hooks (`read`, `write`, `can_reset_system`, `is_key_valid`, `get_intv_value`), and family `regmap`/`regmap_size`.
- **Dependencies**: QOM (`qom/object.h`), `SysBusDevice`, `ptimer`, `MemoryRegion`.
- **Integration role**: Base contract used by device-specific implementations to map register layout/semantics while reusing generic watchdog machinery.
- **Risks**: Comment notes watchdog IRQ path is not modeled (reset wired directly to `watchdog_perform_action()`), so behavior may diverge where software expects interrupt-first handling.
- **Study notes**: Follow `regmap` consumers and per-family class init code to understand which offsets are accepted and how key validation/reset gating differs by SoC.

### `sources/virtualization-containers/qemu/include/hw/watchdog/cmsdk-apb-watchdog.h`
- **Purpose**: Defines ARM CMSDK APB watchdog device state, including CMSDK and Luminary variant sharing one struct.
- **Important symbols/config**: `TYPE_CMSDK_APB_WATCHDOG`, `TYPE_LUMINARY_WATCHDOG`, state fields for control/status/lock/test registers, `wdogint` IRQ, `wdogclk` clock input, `id` table pointer.
- **Dependencies**: `SysBusDevice`, `ptimer`, QEMU clock framework (`Clock *`), QOM.
- **Integration role**: Exposes MMIO+IRQ+clock-facing device model expected by Cortex-M platform boards.
- **Risks**: Reset output modeled as direct watchdog action rather than board-routed GPIO reset path; secure/non-secure reset masking scenarios can be simplified away.
- **Study notes**: Inspect register access logic for lock behavior and `is_luminary` conditionals; verify clock-rate-to-timeout conversion through `wdogclk`.

### `sources/virtualization-containers/qemu/include/hw/watchdog/sbsa_gwdt.h`
- **Purpose**: Declares SBSA Generic Watchdog (GWDT) with split refresh/control frames and architectural register constants.
- **Important symbols/config**: Register offsets (`WRR`, `WCS`, `WOR/WORU`, `WCV/WCVU`, `W_IIDR`), control bits (`WCS_EN`, `WS0`, `WS1`), `SBSA_GWDT_ID`, frame sizes (`RMMIO/CMMIO` = `0x1000` each).
- **Dependencies**: `SysBusDevice`, `MemoryRegion`, `qemu_irq`, `QEMUTimer`, bit helpers.
- **Integration role**: Arm server/platform watchdog block for SBSA-compliant machines, with separate MMIO regions likely mapped by board code.
- **Risks**: 64-bit timer programming split across upper/lower registers (`woru/worl`, `wcvu/wcvl`) introduces ordering/atomicity edge cases; mask constants imply limited writable bits (`WOR_MASK`).
- **Study notes**: Trace how `freq` drives `QEMUTimer` scheduling and how interrupt/reset mode bits (`WS0/WS1`) are interpreted in implementation.

### `sources/virtualization-containers/qemu/include/hw/watchdog/wdt_aspeed.h`
- **Purpose**: Provides base + SoC-specific class interface for ASPEED watchdog controllers (AST2400/2500/2600/2700/1030).
- **Important symbols/config**: Type IDs per SoC, `ASPEED_WDT_REGS_MAX`, state with `regs[]`, `timer`, optional SCU link (`AspeedSCUState *scu`), `pclk_freq`; class hooks like `reset_pulse`, `wdt_reload`, `sanitize_ctrl`, plus default status/reload values.
- **Dependencies**: ASPEED SCU headers, `SysBusDevice`, QOM, `MemoryRegion`, `QEMUTimer`.
- **Integration role**: Family abstraction point allowing per-generation reset control/pulse semantics while keeping one common device model.
- **Risks**: Behavior depends heavily on class callbacks; incorrect SoC binding can silently produce wrong reset routing/control sanitization.
- **Study notes**: Review each SoC class init for `iosize`, `reset_ctrl_reg`, and `sanitize_ctrl` differences; cross-check SCU coupling for reset side effects.

### `sources/virtualization-containers/qemu/include/hw/watchdog/wdt_diag288.h`
- **Purpose**: Defines a minimal watchdog device tied to s390 `diag288` semantics with class-provided timer handler.
- **Important symbols/config**: `TYPE_WDT_DIAG288`, operation constants (`INIT`, `CHANGE`, `CANCEL`), state (`timer`, `enabled`), class callback `handle_timer(dev, func, timeout)`.
- **Dependencies**: QOM, generic `DeviceState` (`qdev`), `QEMUTimer`.
- **Integration role**: Interface adapter between architecture-specific DIAG 0x288 operations and QEMU watchdog timer behavior.
- **Risks**: Semantics are callback-defined; incorrect `func` handling or timeout interpretation in subclass/impl can break guest ABI expectations.
- **Study notes**: Locate call sites issuing DIAG288 ops to map lifecycle (`INIT/CHANGE/CANCEL`) and returned error handling.

### `sources/virtualization-containers/qemu/include/hw/watchdog/wdt_imx2.h`
- **Purpose**: Declares i.MX2 watchdog IP model with dual-timer design (main timeout + optional pretimeout interrupt).
- **Important symbols/config**: Register map (`WCR/WSR/WRSR/WICR/WMCR`), MMIO size `0x000a`, service sequence keys (`0x5555`, `0xAAAA`), lock masks (`WCR_LOCK_MASK`, `WICR_LOCK_MASK`), status bits, and lock-state booleans (`wcr_locked`, `wcr_wde_locked`, `wcr_wdt_locked`).
- **Dependencies**: `SysBusDevice`, `MemoryRegion`, `qemu_irq`, `ptimer`, bitops, QOM.
- **Integration role**: Embedded SoC watchdog with interrupt pretimeout support (`pretimeout_support`, `itimer`) for boards that wire IRQ behavior.
- **Risks**: Multiple lock domains and write-once-like flags can cause subtle state bugs; 16-bit registers at mixed offsets require careful access width/endianness handling.
- **Study notes**: Validate service-sequence enforcement and lock transition rules against reference manual behavior; inspect how `WICR_WTIS` and pretimeout timer are synchronized.

