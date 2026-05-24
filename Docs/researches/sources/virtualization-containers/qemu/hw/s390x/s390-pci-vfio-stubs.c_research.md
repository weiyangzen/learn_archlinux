# Research: sources/virtualization-containers/qemu/hw/s390x/s390-pci-vfio-stubs.c

Source group: `group-036317-bc68e743abfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/s390x/s390-pci-kvm.c`
- **Purpose:** KVM-side zPCI helper layer for interrupt forwarding registration/deregistration and capability gating.
- **Important symbols/config:** `s390_pci_kvm_interp_allowed()`, `s390_pci_kvm_aif_enable()`, `s390_pci_kvm_aif_disable()`, `KVM_S390_ZPCI_OP` with `REG_AEN`/`DEREG_AEN`, `pbdev->aif` state bit.
- **Dependencies:** KVM s390 ioctl ABI, PCI bus device state (`S390PCIBusDevice`), FIB bitfield macros, PV status (`s390_is_pv()`), host FH lookup (`s390_pci_get_host_fh()`).
- **Integration role:** Bridge between guest zPCI interrupt setup and host KVM routing, including fallback to refreshed host function handle on teardown.
- **Risks/study notes:** State consistency is critical (`pbdev->aif` vs host state); disable path depends on valid host FH refresh and returns `-EPERM` when unavailable.

### `sources/virtualization-containers/qemu/hw/s390x/s390-pci-vfio-stubs.c`
- **Purpose:** Build-time stubs when vfio/s390 zPCI functionality is unavailable.
- **Important symbols/config:** Stubbed `s390_pci_update_dma_avail`, DMA count start/end, host FH lookup, CLP info read.
- **Dependencies:** Only shared headers/types; no runtime vfio behavior.
- **Integration role:** Provides link-safe no-op behavior for non-vfio builds.
- **Risks/study notes:** Callers must correctly handle `false`/`NULL` outcomes; otherwise features silently degrade.

### `sources/virtualization-containers/qemu/hw/s390x/s390-pci-vfio.c`
- **Purpose:** Reads vfio zPCI capabilities and projects host CLP/device limits into guest-visible zPCI data.
- **Important symbols/config:** `s390_pci_update_dma_avail()`, DMA-limit reference tracking (`S390PCIDMACount` queue), capability readers (`read_base/group/util/pfip`), host FH extraction (cap version >=2).
- **Dependencies:** `VFIO_DEVICE_GET_INFO`/`VFIO_IOMMU_GET_INFO`, vfio capability helpers, s390 PCI group APIs, CLP response structs, page-size conversion.
- **Integration role:** Central vfio-backed source for function metadata, group formation, DMA aperture shaping, and host FH used by KVM zPCI ops.
- **Risks/study notes:** Capability version/size checks are defensive; mis-sized or missing caps fallback to defaults. DMA aperture reduction only when relaxed translation is unavailable.

### `sources/virtualization-containers/qemu/hw/s390x/s390-skeys-kvm.c`
- **Purpose:** KVM-backed implementation of s390 storage key device methods.
- **Important symbols/config:** `kvm_s390_skeys_are_enabled()`, `kvm_s390_skeys_get/set()` via `KVM_S390_GET_SKEYS`/`SET_SKEYS`, type `TYPE_KVM_S390_SKEYS`.
- **Dependencies:** KVM VM ioctls, abstract `S390SKeysClass` interface, module/type registration.
- **Integration role:** Supplies concrete backend selected by `s390_skeys_init()` when KVM is active.
- **Risks/study notes:** “Enabled” probing relies on key read semantics (`KVM_S390_GET_SKEYS_NONE` special case).

### `sources/virtualization-containers/qemu/hw/s390x/s390-skeys.c`
- **Purpose:** Generic storage-key device, monitor/QMP exposure, and migration save/load logic with KVM and pure-QEMU backends.
- **Important symbols/config:** init/lookup (`s390_skeys_init/get`), HMP/QMP dump paths, streaming flags (`EOS/SKEYS/ERROR`), QEMU backend lazy allocation (`qemu_s390_enable_skeys`).
- **Dependencies:** memory block iteration APIs, migration stream APIs, monitor/QMP layers, target page constants, machine memory limit.
- **Integration role:** Owns lifecycle and migration format; backend class methods abstract source of key data.
- **Risks/study notes:** Buffer-size constant is in bytes but used as “pages” chunking unit in multiple loops; worth validating intent/units in surrounding codebase.

### `sources/virtualization-containers/qemu/hw/s390x/s390-stattrib-kvm.c`
- **Purpose:** KVM CMMA/storage-attributes backend with migration-mode control and deferred incoming-state synchronization.
- **Important symbols/config:** creation gate on `KVM_CAP_S390_CMMA_MIGRATION`, `KVM_S390_GET/SET_CMMA_BITS`, `KVM_S390_VM_MIGRATION` device attr, `still_dirty` tracking.
- **Dependencies:** KVM s390 ioctls/extensions, guest physical block walker, machine memory limit, storage-attributes class interface.
- **Integration role:** Supplies active CMMA dirty tracking and apply-on-sync behavior used by generic migration machinery.
- **Risks/study notes:** `incoming_buffer` can be large (`max pages`); synchronization loops rely on bounded chunk size and assert consistency with memory limit.

### `sources/virtualization-containers/qemu/hw/s390x/s390-stattrib.c`
- **Purpose:** Generic storage-attributes device with HMP commands and full live-migration protocol.
- **Important symbols/config:** migration flags (`EOS/MORE/ERROR/DONE`), `cmma_save_setup/iterate/complete/load/cleanup`, abstract class stubs for non-KVM backend.
- **Dependencies:** migration framework callbacks, monitor APIs, target page constants, backend class methods (`get_stattr`, `set_stattr`, etc.).
- **Integration role:** Defines wire format and migration state machine; KVM backend plugs in actual CMMA semantics.
- **Risks/study notes:** `STATTR_FLAG_DONE` triggers `synchronize()` on destination; ordering is important for correctness across pre-copy/final phases.

### `sources/virtualization-containers/qemu/hw/s390x/s390-virtio-ccw.c`
- **Purpose:** Main s390-ccw machine definition: boot/init pipeline, reset flows, hotplug hooks, compatibility chains across machine versions.
- **Important symbols/config:** `ccw_init()`, `s390_memory_init()`, `s390_machine_reset()`, PV protect/unprotect path, machine properties (`aes-key-wrap`, `dea-key-wrap`, `loadparm`), compatibility props per version.
- **Dependencies:** broad: SCLP, CSS, PCI host bridge, AP, TOD, storage key/attribute devices, KVM/PV, migration blockers, hotplug subsystems.
- **Integration role:** Top-level orchestrator connecting architecture devices and runtime behavior for all `s390-ccw-virtio-*` machine types.
- **Risks/study notes:** Reset path has delicate sequencing (subsystem reset vs PV unprotect vs CPU reset). Page-size invariants enforced for memory-device hotplug.

### `sources/virtualization-containers/qemu/hw/s390x/sclp.c`
- **Purpose:** Core SCLP command dispatcher and SCCB handling for s390 guests.
- **Important symbols/config:** command whitelist/validation, SCCB boundary checks, `read_SCP_info`, `read_cpu_info`, I/O adapter configure/deconfigure, protected/non-protected service calls.
- **Dependencies:** SCLP event facility, CPU feature blocks, machine CPU inventory, s390 PCI SCLP hooks, address-space and PV memory access helpers.
- **Integration role:** Implements guest-visible service-call semantics and notifies via SCLP external interrupt.
- **Risks/study notes:** Defensive copy of SCCB avoids TOCTOU by guest; boundary rules differ for extended-length SCCB support.

### `sources/virtualization-containers/qemu/hw/s390x/sclpcpi.c`
- **Purpose:** SCLP event type 11 (Control-Program Identification) consumer.
- **Important symbols/config:** receives `SCLP_EVENT_CTRL_PGM_ID`, converts EBCDIC-like fields to ASCII, stores `system_type/name/level/sysplex`, emits QAPI event `sclp-cpi-info-available`.
- **Dependencies:** event-facility framework, ebcdic conversion helpers, QAPI event/visit, VMState migration for persisted CPI fields.
- **Integration role:** Exposes guest OS identity metadata to management plane via object properties and async event.
- **Risks/study notes:** Input accepted from guest-controlled event payload; conversions are fixed-length and truncate/pad behavior should be understood by consumers.

### `sources/virtualization-containers/qemu/hw/s390x/sclpcpu.c`
- **Purpose:** SCLP CPU hotplug notification event source.
- **Important symbols/config:** `raise_irq_cpu_hotplug()`, send mask `SCLP_EVENT_MASK_CONFIG_MGT_DATA`, event qualifier `EVENT_QUAL_CPU_CHANGE`.
- **Dependencies:** SCLP event device model and service interrupt path.
- **Integration role:** Lets guest detect CPU topology/config changes via SCLP read-event flow.
- **Risks/study notes:** Assumes unique `TYPE_SCLP_CPU_HOTPLUG` object exists; missing object would break signaling path.

### `sources/virtualization-containers/qemu/hw/s390x/sclpquiesce.c`
- **Purpose:** SCLP quiesce event producer tied to host powerdown requests.
- **Important symbols/config:** notifier registration (`qemu_register_powerdown_notifier`), send mask `SCLP_EVENT_MASK_SIGNAL_QUIESCE`, vmstate of `event_pending`.
- **Dependencies:** runstate/powerdown notifier API, SCLP event framework.
- **Integration role:** Converts host-side shutdown intent into guest-visible SCLP signal quiesce event.
- **Risks/study notes:** Static notifier instance implies singleton assumption; explicitly non-user-creatable to avoid duplicate notifier registration.

### `sources/virtualization-containers/qemu/hw/s390x/tod-kvm.c`
- **Purpose:** KVM implementation of s390 TOD clock control, including stop/resume behavior around VM state changes.
- **Important symbols/config:** `kvm_s390_get/set_clock(_ext)`, `td->stopped` and `td->base`, VM change-state callback, PV skip on resume restore.
- **Dependencies:** KVM s390 clock APIs, runstate hooks, PV detection.
- **Integration role:** Backend selected by generic TOD layer under KVM accelerator.
- **Risks/study notes:** Under PV, TOD restore is bypassed; migration/runtime expectations differ from non-PV guests.

### `sources/virtualization-containers/qemu/hw/s390x/tod-tcg.c`
- **Purpose:** TCG emulated TOD clock backend.
- **Important symbols/config:** base-offset model (`td->base` + virtual time), `time2tod`, async CKC recomputation on all CPUs after set.
- **Dependencies:** virtual clock APIs, TCG s390 callback `tcg_s390_tod_updated`, CPU iteration.
- **Integration role:** Non-KVM fallback implementing architected TOD behavior in emulation.
- **Risks/study notes:** Correctness depends on monotonic virtual clock and proper overflow handling of high/low TOD parts.

### `sources/virtualization-containers/qemu/hw/s390x/tod.c`
- **Purpose:** Generic TOD device selection, singleton access, and migration serialization.
- **Important symbols/config:** backend choose (`TYPE_KVM_S390_TOD`/`TYPE_QEMU_S390_TOD`), migration marker bytes (value present/missing), legacy savevm registration `"todclock"`.
- **Dependencies:** accelerator detection (`kvm/tcg/qtest`), backend class `get/set`.
- **Integration role:** Accelerator-independent facade for TOD lifecycle and migration compatibility.
- **Risks/study notes:** Save path warns and writes “missing” marker on read failure; destination may continue with non-migrated clock.

### `sources/virtualization-containers/qemu/hw/s390x/trace-events`
- **Purpose:** Tracepoint declarations for hw/s390x modules.
- **Important symbols/config:** includes virtio-ccw command traces, PCI CLP/vfio diagnostics, storage key nonzero-return traces, CSS/I/O interrupt traces.
- **Dependencies:** QEMU tracing generator/build system.
- **Integration role:** Observability hooks used by runtime tracing backends.
- **Risks/study notes:** Missing traces in critical paths reduce diagnosability; this file documents intended debug surfaces.

### `sources/virtualization-containers/qemu/hw/s390x/trace.h`
- **Purpose:** Local include shim to generated trace header.
- **Important symbols/config:** `#include "trace/trace-hw_s390x.h"`.
- **Dependencies:** generated trace headers from build.
- **Integration role:** Standard per-subdir trace include point.
- **Risks/study notes:** Build must generate matching trace header from `trace-events`.

### `sources/virtualization-containers/qemu/hw/s390x/vhost-scsi-ccw.c`
- **Purpose:** CCW wrapper device for `vhost-scsi`.
- **Important symbols/config:** type `vhost-scsi-ccw`, proxy struct embedding `VHostSCSI`, `max_revision` property.
- **Dependencies:** virtio-ccw bus/device framework, vhost-scsi core.
- **Integration role:** Exposes vhost-scsi on s390 channel I/O transport.
- **Risks/study notes:** Thin wrapper; behavior mostly inherited from underlying vhost device and generic virtio-ccw core.

### `sources/virtualization-containers/qemu/hw/s390x/vhost-user-fs-ccw.c`
- **Purpose:** CCW wrapper for `vhost-user-fs`.
- **Important symbols/config:** type `vhost-user-fs-ccw`, forces revision 1 in instance init, `ioeventfd` + `max_revision` properties.
- **Dependencies:** vhost-user-fs core, virtio-ccw framework.
- **Integration role:** s390 transport frontend for shared filesystem via vhost-user backend.
- **Risks/study notes:** Forcing modern revision avoids legacy path ambiguity.

### `sources/virtualization-containers/qemu/hw/s390x/vhost-vsock-ccw.c`
- **Purpose:** CCW wrapper for `vhost-vsock`.
- **Important symbols/config:** type `vhost-vsock-ccw`, conditional `force_revision_1` based on legacy-check policy.
- **Dependencies:** vhost-vsock core, virtio legacy-check helpers, virtio-ccw.
- **Integration role:** Provides vsock transport device on s390 CCW bus.
- **Risks/study notes:** Compatibility logic intentionally varies by machine type behavior to avoid migration breakage.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-9p.c`
- **Purpose:** CCW wrapper for `virtio-9p`.
- **Important symbols/config:** type `virtio-9p-ccw`, `ioeventfd` and `max_revision` properties.
- **Dependencies:** virtio-9p device core, virtio-ccw bus.
- **Integration role:** Enables 9p filesystem over channel virtio.
- **Risks/study notes:** Standard wrapper pattern; transport-level constraints handled in core `virtio-ccw.c`.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-balloon.c`
- **Purpose:** CCW wrapper for `virtio-balloon`.
- **Important symbols/config:** aliases `guest-stats` and polling interval properties to child device.
- **Dependencies:** virtio-balloon core, virtio-ccw.
- **Integration role:** Memory ballooning on s390 virtio-ccw transport.
- **Risks/study notes:** Property aliasing means management tooling can use proxy object directly.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-blk.c`
- **Purpose:** CCW wrapper for `virtio-blk`.
- **Important symbols/config:** `bootindex` alias, `loadparm` property on CCW side, `ioeventfd`/`max_revision`.
- **Dependencies:** virtio-blk core, ccw property macros.
- **Integration role:** Block device exposure over s390 channel virtio.
- **Risks/study notes:** `loadparm` ties boot selection behavior into s390-specific boot workflow.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-crypto.c`
- **Purpose:** CCW wrapper for `virtio-crypto`.
- **Important symbols/config:** always forces revision 1, standard transport properties.
- **Dependencies:** virtio-crypto core and virtio-ccw.
- **Integration role:** Crypto acceleration frontend for s390 guests.
- **Risks/study notes:** Realize path returns early on error, otherwise no transport-specific custom logic.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-gpu.c`
- **Purpose:** CCW wrapper for `virtio-gpu`, module-gated.
- **Important symbols/config:** forces revision 1, `module_obj/module_kconfig/module_arch`, `have_virtio_ccw` runtime check before type registration.
- **Dependencies:** virtio-gpu core, module system, virtio-ccw.
- **Integration role:** Optional GPU device for s390 when module and transport support are present.
- **Risks/study notes:** Explicitly non-hotpluggable in class init.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-input.c`
- **Purpose:** CCW wrappers for generic and HID virtio input variants (keyboard/mouse/tablet).
- **Important symbols/config:** abstract base types plus concrete HID device type infos; HID variants force revision 1.
- **Dependencies:** virtio-input core and virtio-ccw framework.
- **Integration role:** Maps multiple input device flavors to s390 transport with shared wrapper hierarchy.
- **Risks/study notes:** Inheritance tree is important for type/object creation paths.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-md-stubs.c`
- **Purpose:** Stub implementations for virtio-based memory-device hotplug helpers when feature support is absent.
- **Important symbols/config:** all helpers set `"virtio based memory devices not supported"`.
- **Dependencies:** shared API declarations only.
- **Integration role:** Compile/link fallback that cleanly rejects operations at runtime.
- **Risks/study notes:** Expected UX is explicit error propagation rather than silent no-op.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-md.c`
- **Purpose:** Generic hotplug orchestration for abstract virtio memory devices on CCW transport.
- **Important symbols/config:** `virtio_ccw_md_pre_plug/plug/unplug_request/unplug`, coordination with `MemoryDeviceState` and bus `HotplugHandler`.
- **Dependencies:** memory-device core APIs, hotplug framework, virtio-md class callback `unplug_request_check`.
- **Integration role:** Shared policy/ordering layer used by concrete devices like `virtio-mem-ccw`.
- **Risks/study notes:** Error-recovery paths attempt rollback (`memory_device_unplug` or replug); ordering assumptions with bus handler are critical.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-md.h`
- **Purpose:** Public type/API contract for abstract `virtio-md-ccw`.
- **Important symbols/config:** `VirtIOMDCcwClass` with `unplug_request_check`, function prototypes for plug/unplug flow.
- **Dependencies:** virtio-ccw base and QOM.
- **Integration role:** Interface consumed by concrete memory-device implementations.
- **Risks/study notes:** Class hook enables per-device unplug safety checks before async/sync removal.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-mem.c`
- **Purpose:** Concrete `virtio-mem-ccw` device implementing `MemoryDeviceClass` on top of abstract virtio-md-ccw.
- **Important symbols/config:** address/size/block-size property plumbing, memslot decisions, requested-size mediation, size-change notifier -> QAPI event.
- **Dependencies:** virtio-mem core class methods, memory-device framework, QAPI machine/misc events.
- **Integration role:** Enables dynamic guest memory via virtio-mem on s390 CCW with correct hotplug lifecycle integration.
- **Risks/study notes:** Blocks requested-size changes during pending unplug to avoid race with asynchronous removal.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-mem.h`
- **Purpose:** Struct/type declarations for `virtio-mem-ccw`.
- **Important symbols/config:** `VirtIOMEMCcw` extends `VirtIOMDCcw`, embeds `VirtIOMEM` and notifier.
- **Dependencies:** virtio-md-ccw and virtio-mem headers.
- **Integration role:** Shared definition used by implementation and any cross-module references.
- **Risks/study notes:** Notifier lifetime expectations are tied to co-lifetime of wrapper and child virtio-mem device.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-net.c`
- **Purpose:** CCW wrapper for `virtio-net`.
- **Important symbols/config:** sets netclient display name from proxy id/type, `bootindex` alias, `loadparm` property.
- **Dependencies:** virtio-net core, network helpers, virtio-ccw.
- **Integration role:** Network interface exposure via channel virtio with s390 boot integration.
- **Risks/study notes:** Naming hook affects monitoring/management readability.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-rng.c`
- **Purpose:** CCW wrapper for `virtio-rng`.
- **Important symbols/config:** standard realize path and transport properties.
- **Dependencies:** virtio-rng core, virtio-ccw.
- **Integration role:** Entropy device on s390 channel transport.
- **Risks/study notes:** Minimal transport-specific behavior.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-scsi.c`
- **Purpose:** CCW wrapper for `virtio-scsi`.
- **Important symbols/config:** child bus naming compatibility (`<id>.0`) for legacy CLI behavior.
- **Dependencies:** virtio-scsi core, virtio-ccw.
- **Integration role:** Storage transport frontend preserving historical naming semantics.
- **Risks/study notes:** Compatibility naming matters for scripts expecting old bus paths.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw-serial.c`
- **Purpose:** CCW wrapper for `virtio-serial`.
- **Important symbols/config:** child bus naming compatibility (`<id>.0`), standard transport properties.
- **Dependencies:** virtio-serial core, virtio-ccw.
- **Integration role:** Serial multiplexer device over CCW virtio.
- **Risks/study notes:** Similar CLI compatibility handling as virtio-scsi wrapper.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw.c`
- **Purpose:** Core virtio-ccw transport implementation: CCW command handling, queue setup, feature negotiation, indicators, interrupts, migration state, and notifier/irqfd integration.
- **Important symbols/config:** command codes (`SET_VQ`, `READ/WRITE_FEAT`, `SET_VIRTIO_REV`, etc.), `VirtioCcwDevice` vmstate, thin interrupts (`SET_IND_ADAPTER`), revision negotiation and legacy/modern behavior gates.
- **Dependencies:** CSS/subchannel model, virtio bus/core, KVM irqfd/irqchip, adapter routing via FLIC, replay mode constraints, migration vmstate APIs.
- **Integration role:** Foundational backend all `*-ccw` virtio wrapper devices rely on.
- **Risks/study notes:** Highly stateful path; pitfalls include revision negotiation ordering, indicator mapping lifetimes, and mixed legacy/modern queue semantics.

### `sources/virtualization-containers/qemu/hw/s390x/virtio-ccw.h`
- **Purpose:** Public definitions for virtio-ccw transport types, command constants, and device struct fields.
- **Important symbols/config:** CCW command macros, `VirtioCcwDevice` layout (`revision`, `max_rev`, indicators, routing), `VIRTIO_CCW_MAX_REV=2`, feature flag `VIRTIO_CCW_FLAG_USE_IOEVENTFD`.
- **Dependencies:** QOM, virtio-bus, CSS/CCW/S390 FLIC headers.
- **Integration role:** Shared ABI/header contract between core transport and all ccw wrapper devices.
- **Risks/study notes:** Header-level constants drive guest command protocol compatibility; changes here are high impact.

