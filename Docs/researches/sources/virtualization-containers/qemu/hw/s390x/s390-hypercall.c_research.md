# Research: sources/virtualization-containers/qemu/hw/s390x/s390-hypercall.c

Source group: `group-036316-d7ebda78b592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/3270-ccw.c`
- **Purpose:** Abstract base for emulated CCW-attached 3270 devices; wires command handling into virtual subchannel execution.
- **Important symbols/config:** `handle_payload_3270_read/write`, `emulated_ccw_3270_cb`, `emulated_ccw_3270_realize`, `TYPE_EMULATED_CCW_3270`, `TC_*` command constants.
- **Dependencies:** `css_create_sch`, `css_find_free_chpid`, `css_sch_build_virtual_schib`, `do_subchannel_work_virtual`, `build_irb_virtual`, CCW class callbacks (`init`, `read_payload_3270`, `write_payload_3270`).
- **Integration role:** On realize, allocates/assigns a virtual subchannel, installs callbacks, then chains into parent `CCWDevice` realize.
- **Risks:** Residual count uses `ccw->count - len` without explicit local bounds check; device callback correctness is critical. `-EIO` path hardcodes intervention-required unit-check semantics.
- **Study notes:** Track command path `css_interpret_ccw -> sch->ccw_cb -> handle_payload_*` and how unit-check state bits are synthesized.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/Kconfig`
- **Purpose:** Defines `S390_CCW_VIRTIO` feature bundle for s390x virtio-ccw machines.
- **Important symbols/config:** `depends on S390X`, `default y`, `imply` (e.g., `TERMINAL3270`, `VFIO_AP`), `select` (e.g., `VIRTIO_CCW`, `S390_FLIC`, `VIRTIO_MEM_SUPPORTED`).
- **Dependencies:** Pulls in PCI, virtio, watchdog, interrupt controller, and console pieces.
- **Integration role:** Governs whether key hw/s390x subsystems are built/enabled together for ccw virtio machine support.
- **Risks:** `imply` vs `select` differences can lead to partially enabled stacks if not understood.
- **Study notes:** Cross-check this with `meson.build` conditionals (`CONFIG_S390_CCW_VIRTIO`, `CONFIG_TERMINAL3270`, etc.).

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ap-bridge.c`
- **Purpose:** Creates AP bridge/bus infrastructure (Adjunct Processor devices) for s390.
- **Important symbols/config:** `TYPE_AP_BRIDGE`, `TYPE_AP_BUS`, `s390_init_ap`, bus `get_dev_path` returns `"/1"`, `max_dev = 1`.
- **Dependencies:** CPU feature gate `s390_has_feat(S390_FEAT_AP)`, sysbus/qbus hotplug APIs.
- **Integration role:** Early machine init hook creates bridge and AP bus only when AP instructions are available.
- **Risks:** Hardcoded single-device bus model; callers must tolerate AP entirely absent when feature is missing.
- **Study notes:** Follow how AP hotplug events route through the bridge’s hotplug handler.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ap-device.c`
- **Purpose:** Defines abstract AP device base class.
- **Important symbols/config:** `TYPE_AP_DEVICE`, `APDevice`, class init sets `desc` and `hotpluggable = false`.
- **Dependencies:** QOM device framework only.
- **Integration role:** Common parent type for AP matrix-related concrete devices.
- **Risks:** None in this file; behavior is intentionally minimal.
- **Study notes:** Look at concrete AP device implementations for actual command/data paths.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ap-stub.c`
- **Purpose:** Stubbed AP event helpers when full VFIO-AP support is not built.
- **Important symbols/config:** `ap_chsc_sei_nt0_get_event`, `ap_chsc_sei_nt0_have_event`.
- **Dependencies:** `EVENT_INFORMATION_NOT_STORED` constant from AP bridge headers.
- **Integration role:** Satisfies link/runtime interface with “no AP events available” behavior.
- **Risks:** Silent “no event” behavior can hide missing feature expectations if callers do not gate on config.
- **Study notes:** Pair with `meson.build` `CONFIG_VFIO_AP` conditional to see when stubs are selected.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ccw-device.c`
- **Purpose:** Common infrastructure for virtual CSS CCW devices.
- **Important symbols/config:** `ccw_device_refill_ids`, `ccw_device_realize`, `ccw_loadparm` property, `vmstate_ccw_dev`, `TYPE_CCW_DEVICE`.
- **Dependencies:** CSS subchannel state (`SubchDev`), IPL helper `s390_ipl_fmt_loadparm`, reset hook `css_reset_sch`.
- **Integration role:** Base class sets device IDs, bus type (`TYPE_VIRTUAL_CSS_BUS`), reset semantics, and migration state for `sch`.
- **Risks:** `loadparm` setter reports boot-device requirement via error but does not immediately return before parsing value.
- **Study notes:** Understand property flow for `devno/dev_id/subch_id` and how migration follows subchannel pointer state.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ccw-device.h`
- **Purpose:** Declares `CcwDevice` object layout, class hooks, and CCW-specific property macros.
- **Important symbols/config:** `struct CcwDevice`, `struct CCWDeviceClass`, `TYPE_CCW_DEVICE`, `ccw_loadparm`, `DEFINE_PROP_CCW_LOADPARM`.
- **Dependencies:** QOM/QDev, CSS (`SubchDev`, `CssDevId`), CSS bridge.
- **Integration role:** Shared contract for all CCW devices (virtual and passthrough flavors).
- **Risks:** Direct `sch` pointer ownership/lifetime must be managed carefully by subclasses.
- **Study notes:** Use this as the reference for subclass callbacks (`realize`, `refill_ids`, optional `unplug`).

## FILE: `sources/virtualization-containers/qemu/hw/s390x/cpu-topology.c`
- **Purpose:** Common s390 CPU topology management (KVM/TCG shared layer) plus QMP topology controls.
- **Important symbols/config:** Global `s390_topology`, `s390_handle_ptf`, `s390_topology_setup_cpu`, `qmp_set_cpu_topology`, `qmp_query_s390x_cpu_polarization`.
- **Dependencies:** `current_machine->smp`, S390 CPU env fields (`drawer/book/socket`, `dedicated`, `entitlement`), QAPI events.
- **Integration role:** Validates/defaults topology attributes, tracks per-socket core occupancy, emits polarization-change events, marks topology-change state.
- **Risks:** `cores_per_socket` uses `uint8_t` counters; correctness depends on topology bounds. Multiple checks depend on CPU feature gating.
- **Study notes:** Follow hotplug path and `auto` entitlement behavior, then compare with KVM-side topology report generation.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/css-bridge.c`
- **Purpose:** Implements virtual CSS bus bridge and CCW unplug orchestration.
- **Important symbols/config:** `ccw_device_unplug`, `virtual_css_bus_init`, `TYPE_VIRTUAL_CSS_BUS`, `TYPE_VIRTUAL_CSS_BRIDGE`, `cssid-unrestricted` property.
- **Dependencies:** CSS core (`css_reset`, `css_generate_sch_crws`, `css_register_io_adapters`), hotplug framework, CCW device class hooks.
- **Integration role:** Central bus creation path for virtual CCW devices and hot-unplug routing.
- **Risks:** Assumes unplug path is device_del-driven (asserts non-null subchannel); device-specific unplug errors must propagate correctly.
- **Study notes:** Trace unplug sequence from hotplug handler through subchannel disable + CRW notification.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/css.c`
- **Purpose:** Core s390 channel subsystem model: subchannels, CCW interpretation, I/O instructions, CRWs, adapters, migration state.
- **Important symbols/config:** `channel_subsys` global, `vmstate_subch_dev/vmstate_css`, `css_do_*` instruction helpers (`ssch`, `hsch`, `csch`, `tsch`, `rsch`, etc.), `ccw_dstream_*`, `css_create_sch`.
- **Dependencies:** FLIC interrupt APIs, memory/address-space accessors, passthrough hooks (`s390_ccw_*`), sysfs reads for passthrough SCHIB population.
- **Integration role:** Main execution engine for virtual and passthrough subchannel work; also owns CRW queueing and CSS resource allocation.
- **Risks:** Complex status/control-bit state machine is error-prone; sysfs-derived passthrough data is explicitly noted as not migration-safe; TODOs (`css_generate_chp_crws`, mbk handling) indicate incomplete areas.
- **Study notes:** Start from `css_do_ssch -> do_subchannel_work_virtual -> css_interpret_ccw`; then study CRW generation and `css_subch_assign` bookkeeping.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/event-facility.c`
- **Purpose:** Implements SCLP event facility command handling and event bus orchestration.
- **Important symbols/config:** `SCLPEventFacility`, `event_pending`, `command_handler`, `read_event_data`, `write_event_data`, `write_event_mask`, vmstate mask subsections.
- **Dependencies:** SCLP SCCB/event structures, child `SCLPEvent` class callbacks (`read_event_data`, `write_event_data`, mask getters).
- **Integration role:** Mediates guest SCLP read/write/event-mask commands and dispatches to realized event child devices (quiesce, cpu_hotplug, others).
- **Risks:** Mask handling intentionally supports only up to 8-byte internal width; strict SCCB length checks can reject malformed/legacy payloads.
- **Study notes:** Pay attention to migration compatibility fields (`receive_mask_pieces`, conditional lower 32-bit subsection, `mask_length` subsection).

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ipl.c`
- **Purpose:** s390 IPL/boot orchestration: firmware/kernel loading, IPLB construction, reset/re-IPL flow, PV boot helpers.
- **Important symbols/config:** `s390_ipl_realize`, `s390_build_iplb`, `s390_init_all_iplbs`, `s390_ipl_prepare_cpu`, `s390_ipl_update_diag308`, `s390_ipl_reset_request`.
- **Dependencies:** Loader APIs (`load_elf`, `load_image_targphys`), machine boot order, CCW/PCl device lookup helpers, EBCDIC tables, PV KVM helpers.
- **Integration role:** Determines guest entry PSW address, injects kernel params/initrd pointers, builds QIPL + fallback IPLB chain, and coordinates reset causes.
- **Risks:** Writes into ROM-mapped kernel parameter areas depend on expected image layout; boot-menu logic is constrained by IPL type and bootindex setup.
- **Study notes:** Map DIAG308-managed IPLB lifecycle separately for normal vs PV paths (`iplb` vs `iplb_pv`).

## FILE: `sources/virtualization-containers/qemu/hw/s390x/ipl.h`
- **Purpose:** Public IPL API/struct/constants and inline IPLB validation helpers.
- **Important symbols/config:** `S390IPLState`, DIAG308 subcodes/RCs, `MAX_BOOT_DEVS`, `iplb_valid*` helpers, reset enum `s390_reset`.
- **Dependencies:** CPU/memory/address-space types, QIPL header, PV interfaces.
- **Integration role:** Shared contract for IPL management across s390 machine, DIAG handlers, and reset flows.
- **Risks:** Validation helpers are strict and type-specific; unsupported/short IPLB layouts are intentionally rejected.
- **Study notes:** Use `iplb_valid_pv` path to understand PV safety checks (header bounds, memory accessibility, component alignment/order).

## FILE: `sources/virtualization-containers/qemu/hw/s390x/meson.build`
- **Purpose:** Build manifest for `hw/s390x` sources and config-conditional compilation.
- **Important symbols/config:** `s390x_ss`, `virtio_ss`, `CONFIG_*` conditionals, module mapping `hw_s390x_modules`.
- **Dependencies:** Kconfig-generated config symbols drive inclusion (e.g., `CONFIG_TERMINAL3270` -> `3270-ccw.c`, `CONFIG_VFIO_AP` false -> `ap-stub.c`).
- **Integration role:** Determines which subsystems/stubs are linked for each build target.
- **Risks:** Misaligned config assumptions can produce missing-feature runtime behavior via stubs.
- **Study notes:** Correlate each conditional here with code paths that assume feature presence.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/s390-ccw.c`
- **Purpose:** Base implementation for passthrough s390 CCW devices.
- **Important symbols/config:** `s390_ccw_cmd_request/halt/clear/store`, `s390_ccw_realize`, `s390_ccw_get_dev_info`, `TYPE_S390_CCW`.
- **Dependencies:** CSS subchannel creation/build (`css_create_sch`, `css_sch_build_schib`), passthrough work/IRB callbacks, host sysfs path parsing.
- **Integration role:** Bridges host CSS device identity to guest subchannel presentation and installs passthrough execution behavior.
- **Risks:** Realpath/sysfs parsing failures prevent realize; handle availability is class-dependent.
- **Study notes:** Follow `sysfsdev` parsing (`cssid.ssid.devid`) and subchannel setup error unwinding.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/s390-hypercall.c`
- **Purpose:** Implements s390 DIAG 0x500 hypercall subcodes relevant to virtio and storage limit.
- **Important symbols/config:** `handle_diag_500`, `handle_virtio_ccw_notify`, `DIAG500_*` handling.
- **Dependencies:** CSS lookup/disassembly (`ioinst_disassemble_sch_ident`, `css_find_subch`), virtio-ccw queue helpers, machine memory limit helper.
- **Integration role:** Fast guest->host notification path for virtio-ccw queues and memory-limit query.
- **Risks:** Invalid subchannel/device type/queue index all fail with `-EINVAL`; nested setups can trigger warning path for non-virtio CU type.
- **Study notes:** Inspect notification-data feature branch (`VIRTIO_F_NOTIFICATION_DATA`) for shadow avail index update semantics.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/s390-hypercall.h`
- **Purpose:** Declares DIAG500 subcode constants and hypercall entrypoint.
- **Important symbols/config:** `DIAG500_VIRTIO_NOTIFY`, `DIAG500_VIRTIO_CCW_NOTIFY`, `DIAG500_STORAGE_LIMIT`, `handle_diag_500`.
- **Dependencies:** S390 CPU type definitions.
- **Integration role:** Shared interface for instruction emulation code to call into hypercall handler.
- **Risks:** Legacy constants exist but some behaviors are intentionally minimal/legacy-compatible.
- **Study notes:** Keep aligned with `s390-hypercall.c` switch handling when adding new subcodes.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/s390-pci-bus.c`
- **Purpose:** Main s390 zPCI host bridge/device lifecycle, event delivery, DMA translation plumbing, and hotplug control.
- **Important symbols/config:** `S390pciState` management, `s390_pcihost_*` hotplug/reset/realize methods, zPCI lookup helpers, IOMMU helpers (`s390_translate_iommu`, enable/disable), event generators.
- **Dependencies:** PCI core, s390 CSS/CRW, KVM/VFIO helpers, memory regions/IOMMU notifiers, SCLP configure/deconfigure flows.
- **Integration role:** Central coordinator between guest-visible zPCI function state machine and underlying PCI/vfio devices.
- **Risks:** Complex dual-device hotplug redirection (PCI <-> zPCI), state transitions (`RESERVED/STANDBY/DISABLED/ENABLED/ERROR`), and unmigratable zPCI vmstate can affect reliability/feature scope.
- **Study notes:** Study unplug request recursion guards and interpreted-vs-intercepted vfio path selection.

## FILE: `sources/virtualization-containers/qemu/hw/s390x/s390-pci-inst.c`
- **Purpose:** Emulates s390 PCI-related instructions/CLP services and updates zPCI operational state.
- **Important symbols/config:** `clp_service_call`, `pcilg/pcistg/pcistb_service_call`, `rpcit_service_call`, `mpcifc_service_call`, `stpcifc_service_call`, IOTLB update/batch unmap helpers.
- **Dependencies:** CPU virtual memory access APIs, zPCI device state from `s390-pci-bus`, KVM/VFIO interrupt forwarding hooks, TOD timer for FMB updates.
- **Integration role:** Instruction-level frontend translating guest ops into PCI config/MMIO, DMA translation cache ops, IRQ/IOAT registration, and measurement updates.
- **Risks:** High validation surface (alignment/length/state checks) with many program/operand interrupt exits; RPCIT resource exhaustion and FMB memory write failures produce error-state transitions/events.
- **Study notes:** Track how status code is returned in register fields (`s390_set_status_code`) and how instruction condition codes encode success/error classes.

