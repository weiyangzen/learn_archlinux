# Research: sources/virtualization-containers/qemu/include/hw/rx/rx62n.h

Source group: `group-036414-d577640865ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/rx/rx62n.h`

### Purpose
Defines the QEMU device model interface/state container for Renesas RX62N-family MCUs (including variant type names), based on RX62N/RX621 hardware layout. This is a header-level contract for the MCU object used by implementation code elsewhere.

### Important symbols and configuration
- QOM type names:
  - `TYPE_RX62N_MCU` (`"rx62n-mcu"`)
  - `TYPE_R5F562N7_MCU`, `TYPE_R5F562N8_MCU` (specific RX62N part variants)
- Instance typing:
  - `RX62NState` forward declaration
  - `DECLARE_INSTANCE_CHECKER(...)` for safe runtime type checks
- Memory/layout constants:
  - `EXT_CS_BASE = 0x01000000`
  - `VECTOR_TABLE_BASE = 0xffffff80`
  - `RX62N_CFLASH_BASE = 0xfff80000`
- Peripheral counts:
  - `RX62N_NR_TMR = 2`
  - `RX62N_NR_CMT = 2`
  - `RX62N_NR_SCI = 6`
- `struct RX62NState` aggregates:
  - Core/peripherals: `RXCPU`, `RXICUState`, timer arrays (`RTMRState`, `RCMTState`), serial array (`RSCIState`)
  - Memory regions: `iram`, `iomem1/2/3`, `d_flash`, `c_flash`, plus `MemoryRegion *sysmem`
  - Boot/config fields: `bool kernel`, clocks `xtal_freq_hz` and `pclk_freq_hz`

### Dependencies
Directly depends on:
- RX CPU target definition: `target/rx/cpu.h`
- Interrupt controller: `hw/intc/rx_icu.h`
- Timer devices: `hw/timer/renesas_tmr.h`, `hw/timer/renesas_cmt.h`
- Serial interface: `hw/char/renesas_sci.h`
- QOM base object system: `qom/object.h`

### Integration role
Acts as the shared structural definition between device realization/reset/memory-map code and users of the RX62N MCU object. It centralizes:
- Peripheral composition
- Address-map anchor constants
- Clock configuration storage
- Variant type identifiers for machine/device creation

### Risks / gotchas
- Hard-coded address constants/peripheral counts must stay aligned with implementation and datasheet revisions.
- Multiple `iomem*` regions are easy to mis-map if implementation order differs from header assumptions.
- `kernel` and clock fields imply behavior toggles; mismatched initialization could create subtle boot/timing issues.
- Variant type macros exist, but this header alone does not express per-variant deltas; those must be tracked in source implementation.

### Study notes
- Next file to inspect for behavior: corresponding source under `hw/rx/` (realize/reset/map logic).
- Verify how `xtal_freq_hz` derives `pclk_freq_hz` and whether dynamic clock changes are modeled.
- Confirm vector table and flash mapping use these exact constants at reset/boot path.

