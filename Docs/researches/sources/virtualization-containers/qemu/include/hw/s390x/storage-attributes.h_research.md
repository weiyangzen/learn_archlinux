# Research: sources/virtualization-containers/qemu/include/hw/s390x/storage-attributes.h

Source group: `group-036415-fb3cddc4cd0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/3270-ccw.h`
- **Purpose:** Declares the emulated CCW-attached 3270 device type/class interface for s390x.
- **Important symbols/config:** `TYPE_EMULATED_CCW_3270`, CU/CHPID type IDs (`0x3270`, `0x1a`), local terminal CCW opcodes (`TC_WRITE`, `TC_RDBUF`, etc.).
- **Dependencies:** `sysbus.h`, `css.h`, `ccw-device.h`, QOM object system.
- **Integration role:** Class vfuncs (`init`, `read_payload_3270`, `write_payload_3270`) let concrete implementations plug 3270 payload handling into generic CCW flow.
- **Risks:** Command constants are protocol-critical; wrong opcode handling breaks guest console semantics.
- **Study notes:** Pair with ccw execution paths (`SubchDev`/`s390_ccw_cmd_request`) to see when these callbacks fire.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/adapter.h`
- **Purpose:** Defines minimal adapter interrupt/address metadata container.
- **Important symbols/config:** `AdapterInfo` fields: indicator/summary addresses + offsets + `adapter_id`.
- **Dependencies:** Uses fixed-width integer types only.
- **Integration role:** Embedded into higher-level route structs (e.g., FLIC adapter routes, PCI device routing).
- **Risks:** Address/offset mismatch can misroute adapter interrupts.
- **Study notes:** Track users of `map_indicator()`/`release_indicator()` in CSS/FLIC code.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ap-bridge.h`
- **Purpose:** Public interface for AP (Adjunct Processor) bridge/bus and AP config-change event reporting via CHSC SEI NT0.
- **Important symbols/config:** `TYPE_AP_BRIDGE`, `TYPE_AP_BUS`, `ChscSeiNt0Res`, event/status constants (`NT0_RES_*`, `EVENT_INFORMATION_*`), `s390_init_ap()`.
- **Dependencies:** QEMU packed struct ABI for guest-visible response format.
- **Integration role:** Exposes queue state via `ap_chsc_sei_nt0_get_event()`/`_have_event()` for management instruction paths.
- **Risks:** `#define PENDING_EVENT_INFO_BITMASK 0x80;` includes a trailing semicolon, which is error-prone in macro expressions.
- **Study notes:** Validate layout/endianness expectations against CHSC handlers.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ap-device.h`
- **Purpose:** Base QOM device type for AP matrix devices.
- **Important symbols/config:** `TYPE_AP_DEVICE`, `APDevice` wrapping `DeviceState`, instance checker macro.
- **Dependencies:** QDev/QOM.
- **Integration role:** Common parent type for AP device implementations on the AP bus.
- **Risks:** Very thin interface; behavioral contract lives in implementations, so subclass assumptions must be verified there.
- **Study notes:** Follow subclasses that register to `TYPE_AP_BUS`.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/cpu-topology.h`
- **Purpose:** Defines s390 CPU topology model structures and helper API (non-user-mode only).
- **Important symbols/config:** `S390TopologyId`, `S390TopologyEntry`, global `s390_topology`, helper mappers `s390_std_socket/book/drawer`, `S390_TOPOLOGY_CPU_IFL`.
- **Dependencies:** `boards.h`, machine s390x QAPI types; KVM-gated APIs.
- **Integration role:** Bridges machine SMP topology (`CpuTopology`) and per-CPU setup/reset for guest-visible topology.
- **Risks:** In `!CONFIG_KVM`, `s390_topology_reset()` asserts unreachable; accidental calls in TCG paths crash.
- **Study notes:** Inspect call sites of `s390_topology_setup_cpu()` during CPU realize/hotplug.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/css-bridge.h`
- **Purpose:** Declares virtual Channel Subsystem bridge device and bus.
- **Important symbols/config:** `VirtualCssBridge`, `VirtualCssBus`, type names, `virtual_css_bus_init()`.
- **Dependencies:** SysBus + QOM bus/device types.
- **Integration role:** Provides bus container for CSS-related virtual devices.
- **Risks:** Minimal API means bus init order and ownership are enforced outside this header.
- **Study notes:** Read implementation for how bus is attached into machine object graph.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/css.h`
- **Purpose:** Core s390 channel subsystem contract: data structures, enums, helper inlines, and broad CSS API surface.
- **Important symbols/config:** Limits (`MAX_*`), `SenseId`, `SubchDev`, `CcwDataStream` + flags, `IOInstEnding`, `CssDevId`, CRW generation APIs, subchannel instruction handlers, adapter registration APIs.
- **Dependencies:** `adapter.h`, `s390_flic.h`, `ioinst.h`, KVM, CPU QOM; VMState/property infrastructure.
- **Integration role:** Central glue between guest I/O instructions, virtual/passthrough subchannels, interrupt injection, migration state, and adapter interrupt plumbing.
- **Risks:** Large mixed-responsibility interface; incorrect flag/field handling can break migration ABI, guest interrupt semantics, or CCW data stream integrity.
- **Study notes:** Start with `SubchDev` lifecycle (`css_create_sch`, `css_do_ssch/tsch/hsch/csch`) and then `CcwDataStream` read/write helpers.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ebcdic.h`
- **Purpose:** Static conversion tables + inline helpers for ASCII↔EBCDIC byte translation.
- **Important symbols/config:** `ebcdic2ascii[]`, `ascii2ebcdic[]`, `ebcdic_put()`, `ascii_put()`.
- **Dependencies:** None beyond std integer types.
- **Integration role:** Used by s390 console/SCLP/boot parameter paths needing guest text encoding compatibility.
- **Risks:** Table-driven mapping is authoritative; wrong table entry silently corrupts user-visible text.
- **Study notes:** Check where `loadparm`/console strings are encoded to confirm expected code page assumptions.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/event-facility.h`
- **Purpose:** Defines SCLP event facility protocol structures and polymorphic event device interfaces.
- **Important symbols/config:** Event type/mask constants, SCCB event payload structs (`WriteEventMask`, `EventBufferHeader`, MDB/GDS variants), `SCLPEvent`/`SCLPEventClass`, CPI event type, facility class with `command_handler` and `event_pending`.
- **Dependencies:** Threads, QDev/QOM, `sclp.h`.
- **Integration role:** Provides bus/device abstraction for SCLP events (message, CPU hotplug, quiesce, etc.) and command read/write dispatch.
- **Risks:** Many packed variable-length payloads; mask length and offset math mistakes can cause parsing bugs.
- **Study notes:** Trace `can_handle_event` and mask negotiation (`WRITE_EVENT_MASK`) during guest SCLP init.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ioinst.h`
- **Purpose:** Canonical definitions for s390 channel I/O instruction-visible structures/bitfields.
- **Important symbols/config:** `SCSW`, `PMCW`, `SCHIB`, `ESW`, `IRB`, `ORB`, `CCW0/CCW1`, `CRW`, status/control masks, `ioinst_disassemble_sch_ident()`.
- **Dependencies:** Compile-time size assertions enforce ABI layout.
- **Integration role:** Shared contract between emulation logic and guest architecture for all channel I/O instructions.
- **Risks:** Bitmask/layout errors are architectural compatibility failures; endianness handling must be done by callers.
- **Study notes:** Use as reference when auditing `css_do_*` handlers and interrupt construction.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-ccw.h`
- **Purpose:** Defines assignable s390 CCW device base class for mediated/passthrough devices.
- **Important symbols/config:** `S390CCWDevice` (`hostid`, `mdevid`, `bootindex`), class hooks (`realize`, `unrealize`, request/halt/clear/store handlers).
- **Dependencies:** `ccw-device.h`, `css.h` types via handler signatures.
- **Integration role:** Abstract layer connecting host-backed device identity and subchannel request handling.
- **Risks:** Handler semantics must align with CSS state machine; mismatch causes guest-visible I/O errors.
- **Study notes:** Compare with vfio-ccw implementation for concrete behavior.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-pci-bus.h`
- **Purpose:** Main s390 zPCI host/bus/device/IOMMU definitions and constants.
- **Important symbols/config:** Type names, function-handle masks, PCI state machine (`ZpciState`), IOTA/table/PTE macros, SEI NT2 response structs, `S390PCIBusDevice`/`S390PCIIOMMU`/`S390pciState`, lookup and event APIs.
- **Dependencies:** PCI core/host, SCLP, FLIC, CSS, CLP headers, QOM, hash tables/timers/notifiers.
- **Integration role:** Core bridge between guest zPCI architecture instructions/events and host/device backend representation.
- **Risks:** Dense bitfield/addressing macros and guest table walk logic are high-risk for translation/security faults; state transitions must match architectural rules.
- **Study notes:** Follow control flow across CLP/SCLP config, `mpcifc` operations, and IOMMU enable/disable paths.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-pci-inst.h`
- **Purpose:** zPCI instruction/status definitions plus service-call function prototypes.
- **Important symbols/config:** Status/return codes (`ZPCI_PCI_ST_*`, `ZPCI_MOD_ST_*`), function-control constants (`ZPCI_MOD_FC_*`), `ZpciFib` layout and extraction macros.
- **Dependencies:** `s390-pci-bus.h`, DMA subsystem, CPU service-call context.
- **Integration role:** Interface layer for instruction emulation (`pcilg`, `pcistg`, `rpcit`, `mpcifc`, `stpcifc`, etc.).
- **Risks:** `ZPCI_FIB_FC_*` block is duplicated verbatim; harmless but maintenance smell. FIB field parsing errors break interrupt/DMA registration.
- **Study notes:** Map each service-call prototype to architecture instruction and corresponding state transitions in `S390PCIBusDevice`.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-pci-kvm.h`
- **Purpose:** KVM-specific zPCI hooks and stubs for non-KVM builds.
- **Important symbols/config:** `s390_pcihost_kvm_realize()` enabling MSI-via-irqfd policy, `s390_pci_kvm_interp_allowed()`, AIF enable/disable APIs.
- **Dependencies:** KVM core, zPCI bus/inst headers.
- **Integration role:** Runtime split for hardware-accelerated adapter interrupt forwarding/interpreted execution support.
- **Risks:** Non-KVM stubs return `-EINVAL`/false; callers must handle gracefully.
- **Study notes:** Audit feature probing before calling AIF APIs.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-pci-vfio.h`
- **Purpose:** VFIO backend helpers for s390 zPCI integration.
- **Important symbols/config:** DMA availability query/update, DMA count lifecycle, host function-handle retrieval, CLP info fetch.
- **Dependencies:** zPCI bus types.
- **Integration role:** Connects vfio device capabilities/resource limits to QEMU’s zPCI model.
- **Risks:** Incorrect DMA availability accounting can overcommit host limits or reject valid mappings.
- **Study notes:** Correlate with `S390PCIDMACount` queue usage in `S390pciState`.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390-virtio-ccw.h`
- **Purpose:** Machine-type definitions for `s390-ccw` platform.
- **Important symbols/config:** `S390CcwMachineState` feature flags (`aes_key_wrap`, `dea_key_wrap`, `pv`), `loadparm`, memory limits, SCLP pointer; `s390_get_memory_limit()` assert contract; PTF constants and handler.
- **Dependencies:** generic board framework, SCLP, CPU type for PTF handler.
- **Integration role:** Central machine configuration state consumed by device/model setup.
- **Risks:** `s390_get_memory_limit()` asserts nonzero; call ordering must ensure initialization.
- **Study notes:** Track who sets `memory_limit` and when PTF handler is invoked.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/s390_flic.h`
- **Purpose:** Floating interrupt controller abstraction + QEMU/KVM implementations.
- **Important symbols/config:** `AdapterRoutes`, `S390FLICStateClass` function table (register/map/inject ops), pending-bit macros, `QEMUS390FLICState` queue structures, dequeue/query helpers.
- **Dependencies:** SysBus, adapter metadata, virtio constants, QOM/list infrastructure.
- **Integration role:** System-wide interrupt delivery backend for I/O, service, and CRW machine checks.
- **Risks:** Pending-bit and ISC mapping macros must stay consistent with architecture; queue ordering bugs can reorder interrupts.
- **Study notes:** Compare KVM flic vs qemu flic behavior for migration and AIS support.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/sclp.h`
- **Purpose:** SCLP command/response definitions, SCCB layouts, and device interface.
- **Important symbols/config:** Command codes (SCP info, event data/mask, CPU/memory/PCI hotplug), response codes, packed SCCB family structs (`ReadInfo`, `ReadCpuInfo`, etc.), `SCLPDeviceClass` hooks, service-call APIs.
- **Dependencies:** SysBus, CPU QOM, QOM object model.
- **Integration role:** Guest service-call entry for platform management operations and event communication.
- **Risks:** Packed, variable-length SCCB parsing is sensitive to endianness and length validation.
- **Study notes:** Follow `sclp_service_call[_protected]()` and how event facility bus is attached to `SCLPDevice`.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/storage-attributes.h`
- **Purpose:** Interface for s390 storage-attributes tracking/control device (including migration mode).
- **Important symbols/config:** `S390StAttribClass` ops (`get/peek/set/synchronize/set_migrationmode/get_active/get_dirtycount`), KVM/QEMU subtype states.
- **Dependencies:** QDev/QOM, optional KVM object creation.
- **Integration role:** Abstracts backend differences for page attribute queries and migration dirty tracking.
- **Risks:** Semantics of `get_stattr` returning “new count” are nontrivial; callers must treat negative as error.
- **Study notes:** Inspect migration code paths that use `migration_cur_gfn` and KVM `incoming_buffer`.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/storage-keys.h`
- **Purpose:** Defines storage-key device abstraction and public helpers.
- **Important symbols/config:** Class methods for enable/query/get/set keys, QEMU implementation state (`keydata`, `key_count`), dump interface (`DumpSKeysInterface`).
- **Dependencies:** QDev/QOM and interface-class mechanisms.
- **Integration role:** Supplies storage key semantics for guest instructions, migration, and optional QMP dump.
- **Risks:** Lazy-enable contract is subtle; non-guest-triggered paths must avoid unintended enablement.
- **Study notes:** Check wrappers `s390_skeys_get/set()` for common validation/error mapping.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/tod.h`
- **Purpose:** TOD clock device abstraction across TCG/KVM backends.
- **Important symbols/config:** `S390TOD` (high/low), `S390TODState` (`base`, `stopped`), class `get/set` methods, init/getter APIs.
- **Dependencies:** QDev/QOM, TCG TOD support header.
- **Integration role:** Provides unified time-of-day state management and backend-specific realization behavior.
- **Risks:** Stop/resume/base semantics differ across backends; migration/restore correctness depends on consistent interpretation.
- **Study notes:** Review KVM vs TCG implementations of `get`/`set` and when `stopped` is toggled.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/vfio-ccw.h`
- **Purpose:** Declares VFIO-backed CCW device type for subchannel assignment.
- **Important symbols/config:** `TYPE_VFIO_CCW`, `VFIOCCWDevice` simple QOM type declaration.
- **Dependencies:** VFIO device core, s390 CCW abstractions (`s390-ccw.h`, `ccw-device.h`).
- **Integration role:** Concrete bridge between vfio host device and s390 CCW assignment framework.
- **Risks:** Header is minimal; behavior/risk concentrated in implementation and class callbacks from `S390CCWDeviceClass`.
- **Study notes:** Read vfio-ccw source for realize path and request handling linkage into CSS.

