# Research: sources/virtualization-containers/qemu/hw/avr/meson.build

Source group: `group-036223-7d72b0f6faab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/avr/Kconfig`
- **Purpose:** Defines AVR machine-feature toggles for QEMU build configuration, especially Arduino board support.
- **Important symbols/config:** `AVR_ATMEGA_MCU` selects `AVR_TIMER16`, `AVR_USART`, `AVR_POWER`; `ARDUINO` defaults `y`, depends on `AVR`, selects `AVR_ATMEGA_MCU` and `UNIMP`.
- **Dependencies:** Ties board enablement to AVR target and pulls in required peripheral models plus unimplemented-device scaffolding.
- **Integration role:** Gates compilation paths used by `meson.build` (`CONFIG_AVR_ATMEGA_MCU`, `CONFIG_ARDUINO`) and therefore whether `atmega.c`/`arduino.c` are built.
- **Risks:** `default y` for `ARDUINO` may include board code whenever AVR is enabled, increasing maintenance surface; hidden `bool` entries can make config provenance less obvious.
- **Study notes:** Track symbol flow from Kconfig to generated `CONFIG_*` macros and then to Meson `when:` clauses.

## FILE: `sources/virtualization-containers/qemu/hw/avr/arduino.c`
- **Purpose:** Implements Arduino machine types as QEMU `MachineState` wrappers around an `AtmegaMcuState`.
- **Important symbols/config:** `ArduinoMachineState`, `ArduinoMachineClass`, abstract `TYPE_ARDUINO_MACHINE`; concrete machine types `arduino-duemilanove`, `arduino-uno`, `arduino-mega`, `arduino-mega-2560-v3` with aliases and `xtal_hz=16MHz`.
- **Dependencies:** Uses QOM (`object_initialize_child`), SysBus realization, `atmega.h` MCU type constants, and `avr_load_firmware()` from `boot.c`.
- **Integration role:** Board-level entrypoint that instantiates the right MCU variant, sets crystal frequency property, and optionally loads firmware from `machine->firmware`.
- **Risks:** Hard `exit(1)` on firmware load failure (abrupt process termination path); TODO notes unimplemented external RAM; fixed 1-CPU assumptions and no generic board I/O modeling beyond MCU.
- **Study notes:** The board differences are mostly class metadata (`mcu_type`, alias/desc), so MCU behavior is centralized in `atmega.c`.

## FILE: `sources/virtualization-containers/qemu/hw/avr/atmega.c`
- **Purpose:** Core ATmega MCU device model: memory map setup, peripheral instantiation, IRQ routing, and MCU family specialization.
- **Important symbols/config:**  
  - `AtmegaMcuClass` defines per-MCU parameters (`cpu_type`, flash/eeprom/sram/io sizes, GPIO/ADC counts, IRQ map, peripheral map).  
  - `dev168_328` and `dev1280_2560` describe peripheral base addresses, power-control link, timer interrupt registers, timer width flags.  
  - `irq168_328`/`irq1280_2560` map logical peripheral IRQ slots to AVR vector numbers.  
  - `atmega_realize()` builds CPU, SRAM/flash, unimplemented I/O region, power masks, USARTs, timers, and placeholder devices.
- **Dependencies:** QEMU memory system (`memory_region_*`), SysBus/QDev/QOM, `TYPE_UNIMPLEMENTED_DEVICE`, `AVR_USART`, `AVR_TIMER16`, `AVR_MASK`, target AVR CPU classes.
- **Integration role:** Hardware composition layer used by Arduino machines; provides fixed memory/peripheral topology and wiring expected by AVR firmware.
- **Risks:**  
  - Many blocks are placeholders (`create_unimplemented_device` for GPIO/timer8/TWI/ADC/SPI/EEPROM/watchdog), so software may boot but miss real behavior.  
  - IRQ mapping contains a historical offset workaround (`assert(cpu_irq >= 2); cpu_irq -= 2`) with FIXME, so interrupt semantics may be fragile.  
  - Assumes I/O size is only `0x100` or `0x200`; non-matching MCUs need code changes.  
  - Some model metadata may be suspicious (e.g., ATmega1280 vs 2560 GPIO count differences) and should be cross-validated.
- **Study notes:** Best entrypoint for behavior tracing is `atmega_realize()`; verify peripheral coverage by comparing datasheet register maps against `dev*` arrays and placeholder devices.

## FILE: `sources/virtualization-containers/qemu/hw/avr/atmega.h`
- **Purpose:** Public header for ATmega MCU QEMU device types and runtime state layout.
- **Important symbols/config:** Type names (`TYPE_ATMEGA*`), max peripheral counts (`POWER_MAX`, `USART_MAX`, `TIMER_MAX`, `GPIO_MAX`), `AtmegaMcuState` fields (CPU, memory regions, power/usart/timer subdevices, crystal frequency).
- **Dependencies:** Pulls in peripheral device headers (`avr_usart.h`, `avr_timer16.h`, `avr_power.h`) and AVR CPU/QOM types.
- **Integration role:** Contract shared by `arduino.c` (embeds `AtmegaMcuState`) and `atmega.c` (realize logic against this struct).
- **Risks:** Fixed-size arrays constrain scalability to larger/different AVR families unless constants and logic are updated together.
- **Study notes:** Treat this as ABI within `hw/avr`: field ordering and embedded child objects are important for QOM lifecycle and migration behavior.

## FILE: `sources/virtualization-containers/qemu/hw/avr/boot.c`
- **Purpose:** Firmware loader helper for AVR machines, supporting ELF and raw binary images with CPU-type compatibility checks.
- **Important symbols/config:** `avr_elf_e_flags_to_cpu_type()` maps ELF `e_flags` machine bits to QEMU AVR CPU type names; `avr_load_firmware()` resolves BIOS path, attempts ELF load (`load_elf_as`), enforces entrypoint `0x0000`, validates ELF CPU vs machine CPU, then falls back to raw image loading.
- **Dependencies:** QEMU file discovery (`qemu_find_file`), loader APIs (`load_elf_as`, `load_image_mr`), ELF AVR constants (`bfd_mach_*`), QOM type inspection (`object_get_typename`), error/warn reporting.
- **Integration role:** Called by Arduino machine init to load user-provided firmware into MCU flash memory region safely.
- **Risks:**  
  - CPU mismatch hard-fails load; correct but can surprise users with generic firmware bundles.  
  - If ELF CPU flag is unknown, loader warns and accepts image, potentially masking subtle incompatibility.  
  - Entrypoint requirement to be zero is strict and may reject otherwise valid non-bootloader layouts.
- **Study notes:** This file is key for “why firmware won’t boot” diagnostics; inspect error paths first when board startup fails.

## FILE: `sources/virtualization-containers/qemu/hw/avr/boot.h`
- **Purpose:** Declares AVR firmware loading API and documents expected inputs/behavior.
- **Important symbols/config:** `bool avr_load_firmware(AVRCPU *cpu, MachineState *ms, MemoryRegion *mr, const char *firmware);`
- **Dependencies:** Board and AVR CPU headers.
- **Integration role:** Stable interface between machine models (`arduino.c`) and loader implementation (`boot.c`).
- **Risks:** Header comment says “machine/user `-bios`” flow, so non-`-bios` loading scenarios are out of scope here; callers must pass correct memory region.
- **Study notes:** The semantic contract is in comments: return `false` on any load/validation error, so callers should handle without abrupt termination where possible.

## FILE: `sources/virtualization-containers/qemu/hw/avr/meson.build`
- **Purpose:** Build-system wiring for AVR hardware source set.
- **Important symbols/config:** Always includes `boot.c`; conditionally includes `atmega.c` on `CONFIG_AVR_ATMEGA_MCU`; conditionally includes `arduino.c` on `CONFIG_ARDUINO`; exports as `hw_arch['avr']`.
- **Dependencies:** Consumes Kconfig-derived config symbols.
- **Integration role:** Connects configuration to compilation units, ensuring board code is only built when corresponding features are enabled.
- **Risks:** Misaligned Kconfig/Meson symbol names would silently drop functionality; current file relies on consistent `CONFIG_*` generation.
- **Study notes:** For “why object/type missing” build issues, check this file alongside `hw/avr/Kconfig` first.

