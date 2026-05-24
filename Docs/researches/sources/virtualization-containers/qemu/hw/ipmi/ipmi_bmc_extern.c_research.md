# Research: sources/virtualization-containers/qemu/hw/ipmi/ipmi_bmc_extern.c

Source group: `group-036267-ff5726541f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ipmi/Kconfig`
- **Purpose:** Feature gating for QEMU IPMI stack (core, BMC backends, transports).
- **Important symbols/config:** `IPMI` base bool; `IPMI_LOCAL` (sim BMC) and `IPMI_EXTERN` (external BMC) default `y` if `IPMI`; interface devices `ISA_IPMI_KCS/BT`, `PCI_IPMI_KCS/BT`, `IPMI_SSIF`.
- **Dependencies:** ISA variants depend on `ISA_BUS`; PCI variants on `PCI`; SSIF on `I2C`; all select/require `IPMI`.
- **Integration role:** Controls which source files are compiled and which devices are creatable at runtime.
- **Risks:** Misconfigured build can silently exclude required interface/backend combinations (e.g., transport device enabled but no desired BMC backend).
- **Study notes:** Read together with `meson.build` to map symbol -> compiled unit.

## `sources/virtualization-containers/qemu/hw/ipmi/ipmi.c`
- **Purpose:** Core IPMI framework glue: interface class defaults, abstract BMC type, BMC link property helper, UUID allocator.
- **Important symbols/config:** `ipmi_next_uuid()`, `ipmi_do_hw_op()` default chassis/NMI operations, `TYPE_IPMI_INTERFACE`, `TYPE_IPMI_BMC`, `slave_addr` property.
- **Dependencies:** QOM/object model, qdev properties, runstate/power APIs, NMI monitor.
- **Integration role:** Base class used by all concrete interface devices (KCS/BT/SSIF) and all BMC implementations (sim/external).
- **Risks:** `ipmi_current_uuid` is process-local monotonic state with no wrap handling; unsupported hw ops return `IPMI_CC_COMMAND_NOT_SUPPORTED`, which upper layers must tolerate.
- **Study notes:** This file defines behavioral defaults; concrete transports/backends mostly override via class methods.

## `sources/virtualization-containers/qemu/hw/ipmi/ipmi_bmc_extern.c`
- **Purpose:** External BMC bridge over chardev using OpenIPMI “VM” framing protocol.
- **Important symbols/config:** protocol markers (`VM_MSG_CHAR`, `VM_CMD_CHAR`, `VM_ESCAPE_CHAR`), `IPMIBmcExtern`, command set (`VM_CMD_*`), capability flags, timeout timer logic.
- **Dependencies:** chardev frontend, QEMU virtual timers, migration VMState, IPMI interface callbacks (`handle_rsp`, `set_atn`, `set_irq_enable`, `do_hw_op`).
- **Integration role:** Converts guest IPMI requests to framed byte stream for external simulator; handles inbound hardware ops and responses.
- **Risks:** Uses `abort()` on unexpected queued-command condition; trust boundary is the chardev peer (malformed/hostile input can drive resets/power ops/NMI); single in-flight response model can stall/fail under protocol mismatch.
- **Study notes:** Key paths are `ipmi_bmc_extern_handle_command()`, `receive()`, `chr_event()`, and timeout recovery (`extern_timeout` + post-migrate behavior).

## `sources/virtualization-containers/qemu/hw/ipmi/ipmi_bmc_sim.c`
- **Purpose:** In-process IPMI BMC simulator implementing major netfns: chassis, app, sensor/event, storage (SEL/SDR/FRU), transport (LAN config), watchdog.
- **Important symbols/config:** `IPMIBmcSim` state, netfn registration tables, watchdog state machine, SEL/SDR stores, FRU blob loading, LAN config fields, sensor macros/helpers.
- **Dependencies:** QEMU timers/clocks, loader/image helpers, network/IP parsing, VM migration state, IPMI core/BMC class.
- **Integration role:** Default “local” backend for KCS/BT/SSIF transports; handles command dispatch and generates events/ATN/interrupt behavior.
- **Risks:** Large protocol surface with many edge paths; fixed-size buffers (`MAX_SEL_SIZE`, `MAX_SDR_SIZE`, `MAX_SENSORS`) can cause truncation/overflow flags; some logic appears fragile (e.g., bit-mask handling and time-offset arithmetic) and warrants targeted tests.
- **Study notes:** Start with dispatcher (`ipmi_sim_handle_command`) and command tables, then watchdog timeout flow, then persistence (`vmstate_ipmi_sim` only saves selected sensor/LAN/watchdog fields).

## `sources/virtualization-containers/qemu/hw/ipmi/ipmi_bt.c`
- **Purpose:** Implements IPMI BT system-interface protocol engine and register model.
- **Important symbols/config:** BT control/mask register bit macros, `IPMI_CMD_GET_BT_INTF_CAP` local handling, in/out message buffers, IRQ and ATN behavior, VMState `vmstate_IPMIBT`.
- **Dependencies:** IPMI interface class callbacks, memory-mapped/ioport region ops, migration infrastructure.
- **Integration role:** Transport backend shared by ISA and PCI BT devices; marshals host register accesses to BMC command/response calls.
- **Risks:** State-machine correctness relies on strict host sequencing; malformed lengths/overruns are mostly “ignore/reset” style, which can hide guest issues; only one outstanding request supported.
- **Study notes:** Critical handshake: write path sets H2B attention -> `handle_if_event` -> BMC -> `handle_rsp` -> B2H attention/IRQ.

## `sources/virtualization-containers/qemu/hw/ipmi/ipmi_kcs.c`
- **Purpose:** Implements IPMI KCS system-interface protocol state machine and registers.
- **Important symbols/config:** status bits (`OBF/IBF/SMS_ATN/CD`), KCS states (`IDLE/READ/WRITE/ERROR`), command bytes (`WRITE_START/WRITE_END/READ/ABORT`), VMState `vmstate_IPMIKCS`.
- **Dependencies:** IPMI interface callbacks, ioport `MemoryRegionOps`, migration, guest-error logging.
- **Integration role:** Core KCS transport used by ISA and PCI KCS wrapper devices.
- **Risks:** Stateful byte protocol is timing/order sensitive; invalid command/data transitions go to error state and may be hard for guest firmware to recover if driver is buggy.
- **Study notes:** Follow `ipmi_kcs_handle_event()` for full command lifecycle; response path enters READ state and clocks bytes out via host READ command.

## `sources/virtualization-containers/qemu/hw/ipmi/isa_ipmi_bt.c`
- **Purpose:** ISA device wrapper for BT transport.
- **Important symbols/config:** `TYPE_ISA_IPMI_BT`, properties `ioport` (default `0xe4`) and `irq` (default `5`), ACPI AML integration.
- **Dependencies:** ISA bus/IRQ APIs, `ipmi_bt.c` class init, IPMI core link helper, migration (`vmstate_ISAIPMIBTDevice`).
- **Integration role:** Binds BT core engine to ISA I/O ports + optional ISA IRQ; publishes firmware info (`irq_source`, slave address, UUID).
- **Risks:** Requires `bmc` link at realize; legacy VMState version notes indicate historical migration incompatibility concerns.
- **Study notes:** Realize path is straightforward: validate BMC link, init interface, optionally wire IRQ, register ioport region.

## `sources/virtualization-containers/qemu/hw/ipmi/isa_ipmi_kcs.c`
- **Purpose:** ISA device wrapper for KCS transport.
- **Important symbols/config:** `TYPE_ISA_IPMI_KCS`, properties `ioport` (default `0xca2`) and `irq` (default `5`), special VMState compatibility handling.
- **Dependencies:** ISA APIs, `ipmi_kcs.c` class init, ACPI AML hook, migration version glue.
- **Integration role:** Exposes KCS transport on ISA bus with firmware metadata and optional IRQ line.
- **Risks:** Migration compatibility complexity (`version 1` naming clash workaround) is a maintenance hotspot.
- **Study notes:** Compare with ISA BT wrapper; logic is nearly parallel except KCS VMState compatibility path.

## `sources/virtualization-containers/qemu/hw/ipmi/meson.build`
- **Purpose:** Build-time source-set composition for IPMI subsystem.
- **Important symbols/config:** `ipmi_ss` source set; conditional adds for core, backends, ISA/PCI wrappers, SSIF.
- **Dependencies:** Mirrors `Kconfig` symbols (`CONFIG_IPMI*`, `CONFIG_ISA_*`, `CONFIG_PCI_*`, `CONFIG_IPMI_SSIF`).
- **Integration role:** Ensures only configured IPMI components are compiled into `system_ss`.
- **Risks:** Config/build symbol drift can produce missing types at runtime.
- **Study notes:** Use this file to verify which objects exist under a given config matrix.

## `sources/virtualization-containers/qemu/hw/ipmi/pci_ipmi_bt.c`
- **Purpose:** PCI device wrapper for BT transport.
- **Important symbols/config:** `TYPE_PCI_IPMI_BT`, QEMU vendor/device IDs, class `PCI_CLASS_SERIAL_IPMI`, prog-if `0x02` (BT), BAR0 I/O registration.
- **Dependencies:** PCI device APIs, `ipmi_bt` core, migration (`vmstate_PCIIPMIBTDevice`), IPMI core link helper.
- **Integration role:** Presents BT interface as PCI IPMI controller with INTx signaling.
- **Risks:** Requires BMC link before realize; INTx-only behavior may not match environments expecting MSI/MSI-X.
- **Study notes:** Wrapper is thin; protocol logic remains in `ipmi_bt.c`.

## `sources/virtualization-containers/qemu/hw/ipmi/pci_ipmi_kcs.c`
- **Purpose:** PCI device wrapper for KCS transport.
- **Important symbols/config:** `TYPE_PCI_IPMI_KCS`, same vendor/device/class scheme, prog-if `0x01` (KCS), BAR0 I/O.
- **Dependencies:** PCI APIs, `ipmi_kcs` core, migration (`vmstate_PCIIPMIKCSDevice`), IPMI core.
- **Integration role:** Exposes KCS system interface as PCI IPMI device with INTx.
- **Risks:** Same BMC-link precondition and interrupt-model limitations as PCI BT variant.
- **Study notes:** Structurally mirrors PCI BT; useful for side-by-side diff when debugging bus-specific issues.

## `sources/virtualization-containers/qemu/hw/ipmi/smbus_ipmi.c`
- **Purpose:** SSIF (SMBus/IPMI over I2C) interface implementation.
- **Important symbols/config:** SSIF command codes (single/multipart request/response/retry), chunk limits (`255` total, `32` per block), `SMBusIPMIDevice` buffers/state, local handling of `GET_SYS_INTF_CAP`.
- **Dependencies:** SMBus slave framework, IPMI interface callbacks, migration VMState, ACPI AML integration.
- **Integration role:** Adapts SMBus transactions into BMC command calls; re-chunks BMC responses into SSIF framing.
- **Risks:** Multipart assembly/retry logic is subtle; malformed lengths reset/fail request; no interrupt channel (poll/read-driven behavior only).
- **Study notes:** Primary flow is `ipmi_write_data()` (assemble/send) plus `ipmi_load_readbuf()`/`receive_byte()` (response chunking).

