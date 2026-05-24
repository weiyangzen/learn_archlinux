# Research: sources/virtualization-containers/qemu/hw/gpio/stm32l4x5_gpio.c

Source group: `group-036243-9429dcc009c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/Kconfig`
- **Purpose:** Declares build-time config symbols for GPIO devices under `hw/gpio`.
- **Important symbols:** `PL061`, `GPIO_KEY`, `GPIO_MPC8XXX`, `GPIO_PWR`, `SIFIVE_GPIO`, `STM32L4X5_GPIO`, `PCA9552`, `PCA9554`, `PCF8574`, `ZAURUS_SCOOP`.
- **Dependencies:** I2C-backed chips (`PCA9552`, `PCA9554`, `PCF8574`) require `I2C`; others are plain bool toggles.
- **Integration role:** Feeds Meson conditionals (`CONFIG_*`) so only selected models compile.
- **Risks/study notes:** Minimal logic here; correctness depends on symbol names matching Meson and machine `select`s.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/aspeed_gpio.c`
- **Purpose:** Full Aspeed GPIO controller model family (AST2400/2500/2600/1030/2700), including MMIO, interrupts, pin properties, migration state.
- **Important symbols/config:** Large register maps (`GPIO_*` and `REG32(...)`), per-set state (`GPIOSets`), `aspeed_gpio_update`, `aspeed_evaluate_irq`, index-mode writer, AST2700 control-register path, per-SoC `GPIOSetProperties`.
- **Dependencies:** QOM/sysbus, IRQ framework, `registerfields.h` field macros, VM migration (`vmstate_*`), trace hooks, Aspeed class data from headers.
- **Integration role:** SoC GPIO backbone; exposes parent IRQ and per-pin IRQ lines, plus QOM properties (`gpioXn`, `gpio-set[n]`) for board wiring/tests.
- **Risks:** Very stateful with multiple register views and `pending` accounting; edge/level IRQ semantics can regress easily. Reset ignores reset-tolerance (`TODO`), and source ownership model is partially stubbed (assumes ARM source).
- **Study notes:** Track three write front doors separately: normal register writes, index mode, and AST2700 control registers; all converge through `aspeed_gpio_update`.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/aspeed_sgpio.c`
- **Purpose:** AST2700 Serial GPIO (SGPIO) controller emulation with per-pin-pair control and interrupt status registers.
- **Important symbols/config:** `aspeed_sgpio_update`, `aspeed_evaluate_irq`, `aspeed_clear_irq`, `ctrl_regs[]`, `int_regs[]`, register windows `R_SGPIO_*`.
- **Dependencies:** Sysbus/MMIO, IRQ core, qdev GPIO properties, Aspeed SGPIO header field macros.
- **Integration role:** Provides SGPIO pin-pair control for AST2700 platforms and an aggregated IRQ line.
- **Risks:** No vmstate/reset hooks shown, so migration/reset behavior relies on defaults/zero-init; verify whether this is acceptable for target machines.
- **Study notes:** Pin naming (`sgpio%03d`) maps alternating input/output bits via `pin >> 1`; useful for debugging wiring mistakes.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/bcm2835_gpio.c`
- **Purpose:** Raspberry Pi BCM2835 GPIO block with function-select handling and SD-bus mux behavior.
- **Important symbols/config:** `GPFSEL*`, `GPSET*`, `GPCLR*`, `GPLEV*`; `gpfsel_set/get`; `gpset/gpclr`; `sd_fsel`-driven `sdbus_reparent_card`.
- **Dependencies:** Sysbus MMIO, GPIO IRQ outputs, SD bus objects (`sdbus-sdhci`, `sdbus-sdhost`), migration state.
- **Integration role:** Core GPIO + SD controller selection glue for older Raspberry Pi machine models.
- **Risks:** Many interrupt/pull/event registers are stubbed as unimplemented; software expecting full GPIO interrupt behavior will not be modeled.
- **Study notes:** GPIO outputs are emitted only when pin function is output (`fsel == 1`).

## FILE: `sources/virtualization-containers/qemu/hw/gpio/bcm2838_gpio.c`
- **Purpose:** BCM2838 GPIO model (Pi 4 generation), derived from BCM2835 with extra pull-up/pull-down control regs.
- **Important symbols/config:** Same base GPIO registers plus `GPIO_PUP_PDN_CNTRL_REG0..3`; reset constants for pull control; function enum values (`ALT0`, etc.).
- **Dependencies:** Same as BCM2835 (sysbus, IRQ, SD bus links, vmstate).
- **Integration role:** Newer Raspberry Pi GPIO implementation with additional register coverage and better guest-error logging.
- **Risks:** Event/edge interrupt registers remain unimplemented; reset includes duplicated `memset(s->fsel, ...)` (harmless but suspicious).
- **Study notes:** SD mux switch criterion changed to symbolic function codes (`GPIO_IN` vs `ALT0`), not magic numeric comments.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/gpio_key.c`
- **Purpose:** Simple “button press” helper device: input trigger causes output pulse for 100 ms virtual time.
- **Important symbols/config:** `GPIO_KEY_LATENCY`, timer callback `gpio_key_timer_expired`, input handler `gpio_key_set_irq`.
- **Dependencies:** Sysbus, qdev GPIO in/out, QEMU virtual clock/timer, vmstate timer serialization.
- **Integration role:** Board test utility for keypress-like events without full keyboard model.
- **Risks:** Input `level` value is ignored; any transition pulses key, which may differ from edge-specific expectations.
- **Study notes:** Pulse timing is virtual-clock based, so behavior is deterministic under replay/migration if timer state is preserved.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/gpio_pwr.c`
- **Purpose:** GPIO-triggered VM power control shim (`reset` and `shutdown` named inputs).
- **Important symbols/config:** Named GPIO inputs: `"reset"` and `"shutdown"`; requests `qemu_system_reset_request` / `qemu_system_shutdown_request`.
- **Dependencies:** Sysbus device framework and runstate APIs.
- **Integration role:** Lets firmware/secure-world code toggle system power events through GPIO wiring.
- **Risks:** No debouncing/edge filtering; sustained high can repeatedly request actions depending on caller behavior.
- **Study notes:** No MMIO state, minimal footprint; purely signal-to-runstate bridge.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/imx_gpio.c`
- **Purpose:** i.MX GPIO controller with direction, data, interrupt config (ICR/EDGE_SEL), and optional split IRQ outputs.
- **Important symbols/config:** Registers `DR/GDIR/PSR/ICR1/ICR2/IMR/ISR/EDGE_SEL`; core helpers `imx_gpio_set_int_line`, `imx_gpio_set_all_int_lines`, `imx_gpio_update_int`; properties `has-edge-sel`, `has-upper-pin-irq`.
- **Dependencies:** Sysbus MMIO, qdev GPIO in/out, trace events, vmstate.
- **Integration role:** Standard GPIO/IP block used by i.MX SoC models and peripheral wiring.
- **Risks:** Interrupt recomputation is broad (re-evaluates many pins on config writes); subtle edge/level transitions can regress if ordering changes.
- **Study notes:** Read of `DR` returns muxed output/input view (`dr & gdir | psr & ~gdir`), matching common hardware semantics.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/meson.build`
- **Purpose:** Build wiring: maps config symbols to source files for GPIO subsystem.
- **Important symbols/config:** `system_ss.add(when: 'CONFIG_*', if_true: files(...))`.
- **Dependencies:** Depends on Kconfig-generated `CONFIG_*` and SoC feature toggles (`CONFIG_RASPI`, `CONFIG_ASPEED_SOC`, etc.).
- **Integration role:** Controls compilation inclusion; links GPIO models into system emulation binary.
- **Risks/study notes:** `aspeed_gpio.c` and `aspeed_sgpio.c` both keyed on `CONFIG_ASPEED_SOC`; expected for AST2700 support.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/mpc8xxx.c`
- **Purpose:** GPIO controller for Freescale MPC8xxx-class SoCs (32 pins, big-endian MMIO).
- **Important symbols/config:** Registers `dir/odr/dat/ier/imr/icr`; data change propagation in `mpc8xxx_write_data`; interrupt output via `mpc8xxx_gpio_update`.
- **Dependencies:** Sysbus MMIO, GPIO in/out, vmstate.
- **Integration role:** Exposes both pin-level outputs and aggregate interrupt line to PPC board models.
- **Risks:** Interrupt condition in input handler uses `s->icr & irq` (line index), which looks suspicious vs bitmask usage elsewhere; worth validating against hardware behavior/spec.
- **Study notes:** Pin bit ordering uses `0x80000000 >> i`, so logical line index 0 maps MSB.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/npcm7xx_gpio.c`
- **Purpose:** Rich NPCM7xx GPIO model with lock/unlock, drive modes, pullups/pulldowns, event generation, and per-pin tri-state interactions.
- **Important symbols/config:** Large register enum; lock magic values; core algorithms `npcm7xx_gpio_update_pins` and `npcm7xx_gpio_update_events`; write-one set/clear helpers (`DOS/DOC/OES/OEC`).
- **Dependencies:** Sysbus MMIO, qdev GPIO in/out, resettable phase hooks, vmstate, trace.
- **Integration role:** Primary GPIO engine for NPCM7xx SoCs, including interrupt generation and electrical conflict detection.
- **Risks:** Complex mixed-driver logic with undefined states and lock behavior; easy to break event semantics or external-drive conflict handling.
- **Study notes:** External input can be tri-state-like (`level < 0` means undriven), important for board-level realism.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/nrf51_gpio.c`
- **Purpose:** nRF51 GPIO model with per-pin CNF config, quasi-electrical behavior (drive modes, pull), and `detect` output.
- **Important symbols/config:** `is_connected`, `pull_value`, `update_state`, mirrored direction between `DIR` and `CNF[n].DIR`.
- **Dependencies:** Sysbus MMIO, GPIO in/out plus named `detect`, vmstate, trace.
- **Integration role:** Supports Nordic SoC firmware expectations around pin config and detect logic.
- **Risks:** Floating/short-circuit and detect behavior is model-driven; correctness depends on nuanced CNF bit interpretation.
- **Study notes:** Writes to CNF update `DIR`; writes to DIR reflect back to CNF, so software can use either interface.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/omap_gpio.c`
- **Purpose:** OMAP1 GPIO block (16 pins) with edge-triggered interrupt control and line direction/output registers.
- **Important symbols/config:** `omap_gpio_s` register set; 16-bit register access; `omap_gpio_set` input edge detection; clock link requirement.
- **Dependencies:** Sysbus/MMIO, qdev GPIO in/out, OMAP helper macros, object property for `mpu_model`.
- **Integration role:** Legacy TI OMAP board support.
- **Risks:** Width-sensitive API (expects 16-bit accesses); incorrect access size logs guest errors. Device requires external clock link to realize.
- **Study notes:** `PIN_CONTROL` handling is marked dubious/not in some TRMs, so guest compatibility may vary.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/pca9552.c`
- **Purpose:** Shared I2C implementation for PCA9552 (LED controller semantics) and PCA9535 (GPIO expander semantics).
- **Important symbols/config:** Class extension `PCA955xClass` (`pin_count`, `max_reg`, `has_led_support`), register pointer/autoincrement protocol, `pca955x_update_pin_input`, QOM LED properties, external pin state handling.
- **Dependencies:** I2C slave API, qdev GPIO in/out, vmstate, tracing.
- **Integration role:** Board-level I2C GPIO/LED expander model with mode-specific behavior selected by concrete type.
- **Risks:** QOM property type is registered as `"bool"` but getters/setters use string states (`on/off/pwm*`), and LED bounds checks use `> pin_count` instead of `>=`; both are potential correctness bugs.
- **Study notes:** INPUT regs are read-only; writes to output/config-like regs trigger recomputation and trace diff display.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/pca9554.c`
- **Purpose:** I2C PCA9554 8-bit port expander model with input/output/polarity/config registers.
- **Important symbols/config:** `pca9554_update_pin_input`, pointered I2C byte protocol, QOM per-pin property helpers, ext-state driven input updates.
- **Dependencies:** I2C slave framework, GPIO in/out wiring, vmstate.
- **Integration role:** Lightweight I2C GPIO expander for boards needing PCA9554-compatible behavior.
- **Risks:** Like pca9552, pin properties are declared `"bool"` but implemented via string values (`"low"/"high"`), which is type-mismatched.
- **Study notes:** INPUT register read applies polarity inversion (`INPUT ^ POLARITY`), matching chip semantics.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/pcf8574.c`
- **Purpose:** I2C PCF8574 quasi-bidirectional 8-bit GPIO expander with interrupt request behavior.
- **Important symbols/config:** `lastrq/input/output`, `pcf8574_line_state`, `recv`/`send` transaction behavior, named IRQ `"nINT"`.
- **Dependencies:** I2C slave core, GPIO in/out, vmstate.
- **Integration role:** Models open-drain-like quasi-bidirectional lines and change-detect interrupt for I2C-attached GPIO expansion.
- **Risks:** IRQ polarity semantics are subtle (`nINT` active-low modeled via `0/1` outputs); integration must wire expecting active-low behavior.
- **Study notes:** External input updates can assert interrupt until host performs read and `lastrq` is synchronized.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/pl061.c`
- **Purpose:** Arm PL061 GPIO controller with Luminary Stellaris extensions and configurable pull behavior.
- **Important symbols/config:** Data alias window (`0x0..0x3ff`), interrupt registers (`isense/ibe/iev/im/istate`), luminary-only regs (`pur/pdr/den/lock/cr/...`), pullup/pulldown properties, reset phases.
- **Dependencies:** Sysbus MMIO/IRQ, qdev GPIO in/out, vmstate v4, resettable API, trace.
- **Integration role:** Common ARM GPIO IP used by multiple boards/MCUs; exposes variant behavior via subtype `pl061_luminary`.
- **Risks:** Floating-line handling intentionally preserves previous output state for unchanged reporting; misunderstanding this can look like stale state in tests.
- **Study notes:** Non-luminary variant enforces static pull config via properties; realize rejects overlapping pullup/pulldown bits.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/sifive_gpio.c`
- **Purpose:** SiFive GPIO model with per-pin interrupt outputs and multiple interrupt causes (rise/fall/high/low).
- **Important symbols/config:** Register set (`input_en`, `output_en`, `port`, `pue`, `rise_ie/ip`, etc.), `update_state`, `update_output_irq`, `ngpio` property.
- **Dependencies:** Sysbus MMIO, qdev GPIO in/out, vmstate, trace.
- **Integration role:** RISC-V SoC GPIO block; drives one IRQ line per pin based on pending masks.
- **Risks:** IOF (`iof_en/iof_sel`) is stored but not behaviorally implemented; firmware relying on IOF muxing won’t be fully modeled.
- **Study notes:** External `value < 0` means input disconnected, enabling pull/output fallback behavior.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/stm32l4x5_gpio.c`
- **Purpose:** STM32L4x5 GPIO peripheral model with mode/type/pull/output logic and realistic IDR recomputation.
- **Important symbols/config:** Core regs (`MODER/OTYPER/PUPDR/IDR/ODR/BSRR/BRR`), helpers for pull/output mode checks, `update_gpio_idr`, `disconnected-pins` and `clock-freq-hz` properties, clock input requirement.
- **Dependencies:** Sysbus MMIO, qdev GPIO in/out, clock framework, vmstate, trace.
- **Integration role:** MCU GPIO block used by STM32L4x5 SoC models with explicit handling of external drive versus output mode.
- **Risks:** Many features are logged `LOG_UNIMP` (AF, analog, speed, lock, ADC); guests using these modes get approximated behavior.
- **Study notes:** Actively disconnects externally-driven pins when illegal (push-pull output or open-drain-high contention), with guest-error logs.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/trace-events`
- **Purpose:** Declares tracepoints for GPIO models in this directory.
- **Important symbols/config:** Event families for `imx`, `npcm7xx`, `nrf51`, `pca955x`, `pl061`, `sifive`, `aspeed`, `stm32l4x5`.
- **Dependencies:** QEMU tracing backend generation (`trace/trace-hw_gpio.h`).
- **Integration role:** Runtime observability for register access, pin changes, and interrupt state transitions.
- **Risks/study notes:** Models without trace entries here (e.g., bcm2835/bcm2838) are harder to diagnose via trace-based workflows.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/trace.h`
- **Purpose:** Local trace include shim for gpio subsystem.
- **Important symbols/config:** Includes generated header `trace/trace-hw_gpio.h`.
- **Dependencies:** Build-time trace event codegen from `trace-events`.
- **Integration role:** Shared include used by source files that emit GPIO trace events.
- **Risks/study notes:** Minimal; breaks only if trace generation/naming drifts.

## FILE: `sources/virtualization-containers/qemu/hw/gpio/zaurus.c`
- **Purpose:** Emulates Sharp SCOOP ASIC GPIO/power/control block used by Zaurus-era platforms.
- **Important symbols/config:** 16 GPIO lines (`gpio_level`, `gpio_dir`), register map (`SCOOP_*`), `scoop_gpio_handler_update`, vmstate with post-load re-drive.
- **Dependencies:** Sysbus MMIO, qdev GPIO in/out, vmstate validation helpers.
- **Integration role:** Board-specific peripheral providing GPIO and ancillary control/status registers.
- **Risks:** Some registers are loosely modeled (`GPRR` comment, limited semantics); guest expectations beyond implemented subset may diverge.
- **Study notes:** Post-load callback replays output IRQ levels, so migration correctness depends on `gpio_level/dir` consistency.

