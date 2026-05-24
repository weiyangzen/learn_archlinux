# Research: sources/virtualization-containers/qemu/hw/pci/pcie_sriov.c

Source group: `group-036299-87582a238b67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/pci/pcie_aer.c`
- **Purpose**: Implements PCIe AER (Advanced Error Reporting) capability emulation: capability init/reset, error injection, logging, propagation up PCIe hierarchy, root-port interrupt signaling, and migration state.
- **Important symbols/config**:
  - Capability lifecycle: `pcie_aer_init()`, `pcie_aer_exit()`, `pcie_aer_root_init()`, `pcie_aer_root_reset()`.
  - Injection/flow: `pcie_aer_inject_error()` + helpers `pcie_aer_inject_cor_error()` / `pcie_aer_inject_uncor_error()`.
  - Upstream propagation: `pcie_aer_msg()`, `pcie_aer_msg_alldev()`, `pcie_aer_msg_vbridge()`, `pcie_aer_msg_root_port()`.
  - Logging: `PCIEAERLog` queue helpers, `pcie_aer_update_log()`, `pcie_aer_clear_error()`.
  - IRQ delivery: `pcie_aer_root_notify()` chooses MSI-X/MSI/INTx.
  - Migration: `vmstate_pcie_aer_err`, `vmstate_pcie_aer_log`.
- **Dependencies**: PCIe register definitions (`pcie_regs.h`), PCI config helpers, bridge traversal (`pci_bridge_get_device()`), MSI/MSI-X backends, VMState migration framework.
- **Integration role**: Core error-path infrastructure for PCIe devices/ports in QEMU; other device models can inject standardized AER events and rely on emulated host/root behavior.
- **Risks/edge cases**:
  - Many spec-sensitive bit transitions; incorrect mask/severity handling can cause guest-visible AER regressions.
  - Queue overflow triggers synthetic `HL_OVERFLOW`; recursion path assumes overflow injection always succeeds (`assert(!ret)`).
  - Uses `abort()` on unexpected status/severity in several places, which is strict but crash-prone for malformed/internal misuse.
- **Study notes**:
  - Trace the spec mapping in comments (6.2.x / 7.10.x) against helper boundaries.
  - Pay attention to MHRE behavior (multiple header recording) and W1C/W1CS emulation logic in `pcie_aer_write_config()`.

## `sources/virtualization-containers/qemu/hw/pci/pcie_doe.c`
- **Purpose**: Emulates PCIe DOE (Data Object Exchange) extended capability with mailbox transport, discovery protocol, protocol dispatch, and optional DOE interrupt signaling.
- **Important symbols/config**:
  - Setup/teardown: `pcie_doe_init()`, `pcie_doe_fini()`.
  - Mailbox/data helpers: `pcie_doe_get_write_mbox_ptr()`, `pcie_doe_set_rsp()`, `pcie_doe_get_obj_len()`, `pcie_doe_reset_mbox()`.
  - Protocol handling: `pcie_doe_discovery()` and `pcie_doe_prepare_rsp()`.
  - Config access emulation: `pcie_doe_read_config()`, `pcie_doe_write_config()`.
- **Dependencies**: PCIe capability plumbing, range helpers (`range_covers_byte`), MSI/MSI-X capability/presence checks.
- **Integration role**: Provides reusable DOE engine (`DOECap`, `DOEProtocol[]`) for devices that need standards-based management/security data-object exchange.
- **Risks/edge cases**:
  - Request is silently dropped if transferred DW count mismatches header length (spec-compliant but easy to misdiagnose).
  - Read mailbox underflow sets error; mailbox accesses require DWORD size.
  - Interrupt delivery depends on both capability support and runtime enable bits (`cap.intr` + `ctrl.intr`).
- **Study notes**:
  - `protocol_num` includes discovery as implicit index 0.
  - GO/ABORT semantics are modeled in config writes; status readiness/error transitions are central for guest drivers.

## `sources/virtualization-containers/qemu/hw/pci/pcie_host.c`
- **Purpose**: Utility implementation for PCIe host bridge ECAM/MMCONFIG mapping and config-space MMIO handlers.
- **Important symbols/config**:
  - ECAM data path: `pcie_mmcfg_data_read()` / `pcie_mmcfg_data_write()`.
  - Mapping lifecycle: `pcie_host_mmcfg_init()`, `pcie_host_mmcfg_map()`, `pcie_host_mmcfg_unmap()`, `pcie_host_mmcfg_update()`.
  - Type registration: abstract `TYPE_PCIE_HOST_BRIDGE`.
- **Dependencies**: `PCIHostState`/`PCIBus`, config read/write common helpers, memory region API.
- **Integration role**: Shared base logic for machine-specific PCIe root complex models that expose ECAM to guest firmware/OS.
- **Risks/edge cases**:
  - Size constraints enforced by assertions (power-of-two, min/max); invalid machine wiring crashes in debug/assert builds.
  - Nonexistent devices return all-ones (`~0x0`) on reads, matching typical PCI behavior.
- **Study notes**:
  - Address decode macros (`PCIE_MMCFG_*`) define bus/devfn/offset extraction and are key when debugging guest ECAM accesses.

## `sources/virtualization-containers/qemu/hw/pci/pcie_port.c`
- **Purpose**: Common PCIe port/slot support: register defaults, chassis-slot bookkeeping, device properties, and hotplug-handler class wiring.
- **Important symbols/config**:
  - Register normalization: `pcie_port_init_reg()`.
  - Global chassis map: `pcie_chassis_create()`, `pcie_chassis_add_slot()`, `pcie_chassis_del_slot()`.
  - Discovery helpers: `pcie_find_port_by_pn()`, `pcie_find_port_first()`, `pcie_count_ds_ports()`.
  - Properties: `port`, `aer_log_max`, slot `chassis`, `slot`, `hotplug`, `x-do-not-expose-native-hotplug-cap`.
- **Dependencies**: QOM type system, QLIST container macros, hotplug callback functions from PCIe capability layer.
- **Integration role**: Base abstractions for concrete root/downstream/upstream ports and slot-capable bridges.
- **Risks/edge cases**:
  - Chassis registry is global static process state; lifecycle/cleanup expectations matter in long-running tests.
  - Slot uniqueness enforced only within chassis (`-EBUSY`), not globally.
- **Study notes**:
  - `PCIESlot` class installs hotplug callbacks (`pre_plug/plug/unplug/...`) and determines bus hotpluggability via slot property.

## `sources/virtualization-containers/qemu/hw/pci/pcie_sriov.c`
- **Purpose**: SR-IOV PF/VF emulation support: capability setup, VF lifecycle (auto-created and user-created), config write consumption, reset, and helper queries.
- **Important symbols/config**:
  - PF init core: `pcie_sriov_pf_init_common()`, `pcie_sriov_pf_init()`, `pcie_sriov_pf_init_from_user_created_vfs()`.
  - VF enable/disable: `register_vfs()`, `unregister_vfs()`, `consume_config()`.
  - Device registry for user-created VFs: global `pfs` hash with `pcie_sriov_register_device()` / `pcie_sriov_unregister_device()`.
  - Reset/post-load: `pcie_sriov_pf_reset()`, `pcie_sriov_pf_post_load()`.
  - BAR/page-size helpers: `pcie_sriov_pf_init_vf_bar()`, `pcie_sriov_pf_add_sup_pgsize()`.
- **Dependencies**: PCIe capability helpers, QOM realize/unrealize path, GLib hash/array containers, trace events (`sriov_*`).
- **Integration role**: Central SR-IOV infrastructure consumed by PCIe device models exposing PF/VF virtualization to guests.
- **Risks/edge cases**:
  - Strict topology consistency checks for user-created VF sets (bus, VID/DID, BARs, stride).
  - VF address overflow guarded during init.
  - State transitions depend on control register + writable masks; incorrect guest writes can be ignored per modeled policy.
- **Study notes**:
  - During SR-IOV mode, VF config IDs are set to `0xffff` per emulation strategy and restored on PF exit for user-created VFs.
  - ARI capability may be auto-added when initializing from user-created VFs.

## `sources/virtualization-containers/qemu/hw/pci/shpc.c`
- **Purpose**: Emulates Standard Hot Plug Controller (SHPC) for PCI bridges: slot state machine, command interpreter, MMIO register block, capability bridge, interrupts, and migration state.
- **Important symbols/config**:
  - Core control flow: `shpc_command()`, `shpc_slot_command()`, `shpc_interrupt_update()`, `shpc_reset()`.
  - Hotplug callbacks: `shpc_device_plug_cb()`, `shpc_device_unplug_cb()`, `shpc_device_unplug_request_cb()`.
  - MMIO/config glue: `shpc_read()/shpc_write()`, `shpc_mmio_ops`, `shpc_cap_write_config()`.
  - Lifecycle: `shpc_init()`, `shpc_cleanup()`, `shpc_free()`.
  - Migration hooks: `shpc_save()`, `shpc_load()`, `shpc_vmstate_info`.
- **Dependencies**: PCI core, hotplug handler API, MSI, tracing (`trace_shpc_slot_command`), memory regions.
- **Integration role**: Legacy/standard PCI hotplug control plane for bridges that expose SHPC instead of (or alongside) native PCIe hotplug semantics.
- **Risks/edge cases**:
  - Multiple TODOs indicate partial modeling (power-only/disabled nuances, SERR/wakeup behavior, 66MHz handling).
  - Command semantics are stateful; invalid transitions set status bits but can be tricky for guest interoperability.
  - Duplicate `wmask` assignment for `SHPC_CMD_TRGT` appears harmless but suggests cleanup opportunity.
- **Study notes**:
  - Slot indexing translation macros (`IDX/LOGICAL/PCI/PHYSICAL`) are essential for mapping guest-visible slot numbers to bus devfns.
  - Interrupt generation combines per-slot event latches and global command-detected bits with masking rules.

## `sources/virtualization-containers/qemu/hw/pci/slotid_cap.c`
- **Purpose**: Adds/cleans up conventional PCI Slot Identification capability for bridges.
- **Important symbols/config**:
  - `slotid_cap_init()` validates chassis and slot count, adds `PCI_CAP_ID_SLOTID`, sets ESR/FIC and chassis number.
  - `slotid_cap_cleanup()` clears `QEMU_PCI_CAP_SLOTID` presence flag.
- **Dependencies**: PCI capability add API, slot-ID register constants, QAPI error reporting.
- **Integration role**: Provides chassis/slot identity metadata expected by some guest software for bridge-slot topology.
- **Risks/edge cases**:
  - Requires nonzero unique chassis ID; failure is explicit.
  - Cleanup currently does not revert config-space bytes (noted TODO).
- **Study notes**:
  - Chassis number is treated as non-volatile in comments; reset behavior intentionally avoids clearing it.

## `sources/virtualization-containers/qemu/hw/pci/trace-events`
- **Purpose**: Declares tracing events/messages for PCI/PCIe subsystems in this directory.
- **Important symbols/config**:
  - Includes SR-IOV events from `pcie_sriov.c` and SHPC slot-command event from `shpc.c`.
  - Also defines generic PCI config/ROM/mapping/IRQ route traces used by neighboring modules.
- **Dependencies**: QEMU tracing infrastructure (`docs/devel/tracing.rst` syntax).
- **Integration role**: Observability layer for runtime debugging/perf analysis without changing functional behavior.
- **Risks/edge cases**:
  - Format strings and argument signatures must stay aligned with trace callsites.
- **Study notes**:
  - SR-IOV and SHPC traces are the fastest entry point when validating enable/disable and hotplug command behavior.

## `sources/virtualization-containers/qemu/hw/pci/trace.h`
- **Purpose**: Local trace include shim.
- **Important symbols/config**: Single include of generated header `trace/trace-hw_pci.h`.
- **Dependencies**: Build-generated trace headers.
- **Integration role**: Standard include point for C files in `hw/pci` to access trace probes.
- **Risks/edge cases**:
  - Build/tracing config issues surface here as missing generated header errors.
- **Study notes**:
  - No logic; significance is compile-time wiring for `trace-events` declarations.

