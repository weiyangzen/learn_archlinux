# Research: sources/virtualization-containers/qemu/hw/fsi/aspeed_apb2opb.c

Source group: `group-036242-bb5c6ba7e33b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/fsi/Kconfig`
- **Purpose**: Declares build-time feature flags for the FSI subsystem and ASPEED APB2OPB bridge.
- **Important symbols/config**:
  - `CONFIG_FSI`: base FSI support.
  - `CONFIG_FSI_APB2OPB_ASPEED`: ASPEED-specific bridge, gated by `ASPEED_SOC`, auto-selects `FSI`.
- **Dependencies**: Kconfig dependency on `ASPEED_SOC`; logical dependency that APB2OPB requires core FSI objects.
- **Integration role**: Controls whether `hw/fsi` objects are compiled/linked via Meson conditionals.
- **Risks**: Mis-set config can silently exclude devices and traces from the system build.
- **Study notes**: Confirm where `ASPEED_SOC` is enabled in machine configs to understand runtime availability.

### `sources/virtualization-containers/qemu/hw/fsi/aspeed_apb2opb.c`
- **Purpose**: Models ASPEED APB-to-OPB bridge used to access an IBM FSI master from SoC MMIO.
- **Important symbols/config**:
  - Register map macros (`APB2OPB_*`) and reset table `aspeed_apb2opb_reset`.
  - `fsi_aspeed_apb2opb_write()` drives core behavior, especially `APB2OPB_TRIGGER` transaction execution.
  - `fsi_aspeed_apb2opb_rw()` performs size-specific AddressSpace loads/stores.
  - Two type registrations: `TYPE_ASPEED_APB2OPB` (device) and `TYPE_OP_BUS` (bus).
- **Dependencies**:
  - QOM/QDev/SysBus, MemoryRegion/AddressSpace APIs.
  - FSI master child device (`TYPE_FSI_MASTER`) and OP bus object.
  - Tracepoints/logging for visibility.
- **Integration role**:
  - Exposes 4-byte MMIO control window (`0x1000`) to guest.
  - Realizes FSI masters on internal OP buses and maps their regions at fixed OPB subaddresses.
  - Converts trigger register writes into OPB read/write transactions and sets TX-ACK status bits.
- **Risks**:
  - `assert()` enforces exactly one OPB select bit; malformed guest programming can abort in debug builds.
  - Endianness checks only log guest errors; behavior may diverge from strict hardware requirements.
  - IRQ status bits are set, but interrupt line signaling/clearing semantics look minimal in this file.
  - Reset uses `memcpy(..., ASPEED_APB2OPB_NR_REGS)`; correctness depends on macro being byte-sized elsewhere.
- **Study notes**:
  - Verify register width/mask endianness assumptions (`BE_GENMASK` vs little-endian data ops).
  - Trace `irq` usage in parent SoC wiring to confirm guest-observable interrupt behavior.

### `sources/virtualization-containers/qemu/hw/fsi/cfam.c`
- **Purpose**: Implements IBM CFAM (Common FRU Access Macro) node as an FSI slave container with config table and local bus.
- **Important symbols/config**:
  - Config constants (`ENGINE_CONFIG_*`, `CFAM_CONFIG_REG`).
  - `fsi_cfam_config_read()` returns static engine table entries (PEEK, FSI, scratchpad).
  - Break mechanism: writing `CFAM_CONFIG_CHIP_ID_BREAK` to chip-id/peek-status path triggers `bus_cold_reset` on local bus.
  - Composite memory map: full 2 MiB slave space with subregions for config, control, lbus.
- **Dependencies**:
  - `FSI_SLAVE` base type and `TYPE_FSI_LBUS`.
  - Scratchpad child (`TYPE_FSI_SCRATCHPAD`).
  - QBus + MemoryRegion composition.
- **Integration role**:
  - Serves as the main downstream endpoint behind FSI master’s `opb2fsi` mapping.
  - Provides concrete engine exposure (currently scratchpad only) on local bus.
- **Risks**:
  - Large parts of CFAM space are intentionally unimplemented (read returns 0, writes traced only).
  - Config table is partially hardcoded (P9-like IDs), limiting model fidelity for other chips.
- **Study notes**:
  - Map documented CFAM engine layout vs current offsets (`0x0`, `0x800`, `0xc00`) to identify emulation gaps.

### `sources/virtualization-containers/qemu/hw/fsi/fsi-master.c`
- **Purpose**: Implements IBM FSI master register block and embeds CFAM endpoint connectivity.
- **Important symbols/config**:
  - Register handlers for enable/set/clear patterns (`FSI_MENP*`, `FSI_MSENP*`, `FSI_MCENP*`).
  - Reset control via `FSI_MRESB0_RESET_GENERAL` and `FSI_MRESB0_RESET_ERROR`.
  - `s->iomem` and `s->opb2fsi` regions each sized `0x10000000`.
- **Dependencies**:
  - Depends on `TYPE_FSI_CFAM` child realization and `TYPE_FSI_BUS`.
  - Expects attachment to `TYPE_OP_BUS` (declared as bus_type).
- **Integration role**:
  - Acts as OPB-facing peripheral instantiated by ASPEED bridge.
  - Hosts FSI bus and maps CFAM at base of `opb2fsi` region for downstream accesses.
- **Risks**:
  - Comment `/* FIXME: this seems dubious */` on reset-error path indicates known semantic uncertainty.
  - Default register behavior is mostly pass-through; many hardware side effects are likely unmodeled.
- **Study notes**:
  - Check expected guest driver sequence around `MRESP0/MRESB0` to validate reset/error behavior.

### `sources/virtualization-containers/qemu/hw/fsi/fsi.c`
- **Purpose**: Defines generic FSI bus type and base FSI slave device with control-register MMIO.
- **Important symbols/config**:
  - `TYPE_FSI_BUS`, `TYPE_FSI_SLAVE`.
  - `fsi_slave_read/write()` with bounds checks against `FSI_SLAVE_CONTROL_NR_REGS`.
  - `fsi_slave_reset()` zeroes generic control regs.
- **Dependencies**:
  - Core QOM device/bus APIs, tracing, logging.
- **Integration role**:
  - Foundation layer inherited by CFAM (`TYPE_FSI_CFAM` parent is `TYPE_FSI_SLAVE`).
  - Provides default slave control-region behavior inserted into CFAM memory map.
- **Risks**:
  - Minimal generic behavior may not capture real FSI slave protocol semantics beyond register storage.
- **Study notes**:
  - Locate `hw/fsi/fsi.h` for register index definitions and expected control-register meanings.

### `sources/virtualization-containers/qemu/hw/fsi/lbus.c`
- **Purpose**: Implements FSI local bus (`TYPE_FSI_LBUS`) and scratchpad engine device.
- **Important symbols/config**:
  - Bus/device types: `TYPE_FSI_LBUS`, `TYPE_FSI_LBUS_DEVICE` (abstract), `TYPE_FSI_SCRATCHPAD`.
  - Scratchpad MMIO ops with bounds checking (`FSI_SCRATCHPAD_NR_REGS`), big-endian.
- **Dependencies**:
  - QBus/QDev object model; memory region APIs.
  - Used by CFAM as child bus for engines.
- **Integration role**:
  - Provides pluggable engine bus beneath CFAM.
  - Scratchpad is currently the concrete engine realized onto that bus.
- **Risks**:
  - Local bus container is passive (no arbitration/protocol logic), so timing/contention effects are absent.
- **Study notes**:
  - Track future engines expected on this bus to assess extensibility assumptions.

### `sources/virtualization-containers/qemu/hw/fsi/meson.build`
- **Purpose**: Build wiring for FSI-related source files.
- **Important symbols/config**:
  - `CONFIG_FSI` gates `lbus.c`, `fsi.c`, `cfam.c`, `fsi-master.c`.
  - `CONFIG_FSI_APB2OPB_ASPEED` gates `aspeed_apb2opb.c`.
- **Dependencies**: Mirrors Kconfig toggles; relies on Meson’s `system_ss.add`.
- **Integration role**: Ensures layered compilation: base FSI first, ASPEED bridge optional.
- **Risks**: Config mismatch between Kconfig and Meson conditions can produce link-time/type-registration surprises.
- **Study notes**: Validate no missing source entries for headers/types referenced by these units.

### `sources/virtualization-containers/qemu/hw/fsi/trace-events`
- **Purpose**: Declares tracepoints for FSI/CFAM/scratchpad/APB2OPB read-write paths.
- **Important symbols/config**:
  - Events for normal ops and unimplemented paths (`fsi_cfam_unimplemented_*`).
  - Per-register-access tracing for all major blocks.
- **Dependencies**: Consumed by QEMU trace codegen; included via local `trace.h`.
- **Integration role**: Primary observability mechanism for guest MMIO flows and emulation gaps.
- **Risks**: High-frequency MMIO tracing can be verbose/perf-heavy when enabled.
- **Study notes**: Enable these events during driver bring-up to reconstruct register protocol sequences.

### `sources/virtualization-containers/qemu/hw/fsi/trace.h`
- **Purpose**: Local trace include shim for this subsystem.
- **Important symbols/config**:
  - Includes generated header `trace/trace-hw_fsi.h`.
- **Dependencies**: Requires trace-events code generation in QEMU build.
- **Integration role**: Central include used by FSI source files to call `trace_*` helpers.
- **Risks**: Build failures if trace generation path/name changes.
- **Study notes**: Standard QEMU pattern; no subsystem-specific logic here.

