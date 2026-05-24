# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_domain_address.h

Source group: `group-029629-009f3d74c9cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/qemu/qemu_domain.h`
- **Purpose**: Central private-state and API header for QEMU domain lifecycle in libvirt; defines per-domain/per-device private structs and a very broad helper surface.
- **Important symbols/config**
  - `qemuDomainObjPrivate`: core runtime state (monitor/agent handles, cgroup/perf, migration ports/bandwidth, secrets, blockjobs, fd groups, memlock bookkeeping, dbus/vmstate, iommufd state).
  - Per-device privates: `qemuDomainDiskPrivate`, `qemuDomainStorageSourcePrivate`, `qemuDomainChrSourcePrivate`, `qemuDomainNetworkPrivate`, etc.
  - Security/limits constants: `QEMU_DOMAIN_MASTER_KEY_LEN`, `QEMU_DOMAIN_AES_IV_LEN`, `QEMU_DOMAIN_MIG_BANDWIDTH_MAX`.
  - Event model: `qemuProcessEventType`, `qemuProcessEvent`.
  - XML-namespace override model: `qemuDomainXmlNsDef` and override types.
- **Dependencies**: Pulls in many QEMU/libvirt subsystems (`qemu_monitor`, `qemu_agent`, `qemu_capabilities`, migration params, fd helpers, cgroup/perf, domain config/addressing, glib/gdbus).
- **Integration role**: Acts as the contract between most qemu driver modules (process start/stop, migration, storage, device prep, XML parse/format, async jobs).
- **Risks**
  - High coupling and state density in `qemuDomainObjPrivate` increase regression risk.
  - Multiple “not saved in private XML” runtime-only fields require careful reconnect/restart paths.
  - Security-sensitive secret/master-key handling is spread across many APIs.
- **Study notes**: Start with `qemuDomainObjPrivate`, then trace call families: monitor/agent enter-exit, storage access allow/revoke, secret prepare/destroy, machine-type helpers.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_domain_address.c`
- **Purpose**: Full device address orchestration (virtio-serial, spapr-vio, s390 ccw, virtio-mmio, PCI/PCIe + zPCI extensions, USB topology, memory hotplug slots).
- **Important symbols/config**
  - Top-level: `qemuDomainAssignAddresses()`, `qemuDomainEnsurePCIAddress()`, `qemuDomainEnsureVirtioAddress()`.
  - PCI logic core: `qemuDomainDeviceCalculatePCIConnectFlags()`, `qemuDomainAssignPCIAddresses()`, chipset validators for i440fx/q35.
  - Isolation model: `qemuDomainFillDeviceIsolationGroup()` and pSeries lock behavior.
  - Address priming: virtio/mmio/ccw and VFIO-specific type priming.
- **Dependencies**: Heavily depends on `virDomainDef`/device iterators/address allocators, `virQEMUCaps`, host PCI inspection APIs, and machine-type helpers from `qemu_domain.h`.
- **Integration role**: Called during domain define/start and hotplug preparation; produces stable ABI-critical guest bus addresses and updates live caches (`priv->pciaddrs`, `priv->usbaddrs`).
- **Risks**
  - Extremely branch-heavy capability + machine-type matrix; easy to break specific arch/machine combinations.
  - ABI stability sensitivity: address assignment order changes can break guest expectations.
  - Mixed fallback behavior for legacy invalid configs (warn-and-continue paths) can hide problems.
- **Study notes**: Read in order: connect-flag computation → address-set creation/collection → chipset reserved slots → assignment order → hotplug ensure/release helpers.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_domain_address.h`
- **Purpose**: Public interface for domain/device addressing module.
- **Important symbols/config**: Exposes assignment (`qemuDomainAssignAddresses`), targeted allocation (`qemuDomainEnsurePCIAddress`, `qemuDomainEnsureVirtioAddress`), isolation fill, and release APIs.
- **Dependencies**: `qemu_conf.h`, `qemu_capabilities.h`, and domain object/device structs.
- **Integration role**: Used by qemu process/device hotplug paths to allocate/release addresses consistently with initial assignment.
- **Risks**: API consumers must pair ensure/release correctly; otherwise live address caches can drift.
- **Study notes**: Map each exported function to its `.c` implementation and identify callers in hotplug/startup code.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_domainjob.c`
- **Purpose**: Async job state handling and job statistics transformation (internal stats → libvirt `JobInfo`/typed params/events/XML persisted job state).
- **Important symbols/config**
  - Stats typing: `qemuDomainJobSetStatsType`, `qemuDomainJobDataPrivate`.
  - Phase conversion: `qemuDomainAsyncJobPhaseToString/FromString`.
  - Serialization: `qemuDomainObjPrivateXMLFormatJob/ParseJob`.
  - Parameter export: `qemuDomainJobDataToParams()` with migration/dump/backup specializations.
- **Dependencies**: `qemu_migration`, `virdomainjob`, typed parameter APIs, thread/job ownership APIs, status persistence (`qemuDomainSaveStatus`).
- **Integration role**: Bridges monitor-reported progress into API-visible stats/events and preserves async job continuity across daemon restart/reconnect.
- **Risks**
  - Ownership/phase transitions are concurrency-sensitive (`asyncOwner`, warnings on mismatched thread).
  - Time calculations guard against clock anomalies; bad clock behavior can zero fields.
  - Stats completeness varies by job type/caps; consumers must tolerate partial metrics.
- **Study notes**: Focus on lifecycle: restore job → update elapsed/downtime → export params/info → emit completed event → XML persist/parse.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_domainjob.h`
- **Purpose**: Declarations/types for qemu async job stats and job state helpers.
- **Important symbols/config**
  - `qemuDomainJobStatsType` enum.
  - Private stats container `qemuDomainJobDataPrivate` with migration/dump/backup unions.
  - Export/parse/phase/ownership function prototypes.
- **Dependencies**: `qemu_monitor.h`, `virdomainjob.h`, GLib cleanup support.
- **Integration role**: Shared contract for job-producing code (migration/backup/dump paths) and job-reporting/state modules.
- **Risks**: Mis-set `statsType` leads to invalid export path (`QEMU_DOMAIN_JOB_STATS_TYPE_NONE` is treated as error for params export).
- **Study notes**: Compare struct fields with `.c` parameter emitters to see which stats become user-visible.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_driver.h`
- **Purpose**: Minimal header exposing qemu driver registration entrypoint.
- **Important symbols/config**: `int qemuRegister(void);`
- **Dependencies**: none beyond compile context.
- **Integration role**: Hook for driver initialization/registration in libvirt driver framework.
- **Risks**: None in this file itself; behavior is entirely in implementation elsewhere.
- **Study notes**: Locate `qemuRegister()` implementation to trace driver bootstrap order.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_extdevice.c`
- **Purpose**: Lifecycle orchestration for helper/external processes tied to a VM (swtpm, virtiofsd, vhost-user-gpu, slirp/passt, dbus/RDP helpers, nbdkit).
- **Important symbols/config**
  - Lifecycle hooks: `qemuExtDevicesPrepareDomain/PrepareHost/Start/Stop/CleanupHost`.
  - Discovery: `qemuExtDevicesHasDevice`.
  - Cgroup integration: `qemuExtDevicesSetupCgroup`.
  - Logging helper: `qemuExtDeviceLogCommand`.
- **Dependencies**: TPM, vhost-user GPU, dbus, passt/slirp, virtiofs, nbdkit modules; domain private helpers/macros from `qemu_domain.h`.
- **Integration role**: Called around VM start/stop/undefine to ensure external daemons are prepared, started, attached to cgroups, and cleaned.
- **Risks**
  - Partial-start failure handling can leave some helpers started before later failure.
  - Tight coupling to per-device private data (`QEMU_DOMAIN_NETWORK_PRIVATE`, storage private nbdkit process).
  - **Code smell**: in `qemuExtDevicesSetupCgroupNbdkit`, loop variable is `backing` but private lookup uses `src`; likely unintended and may skip chain elements.
- **Study notes**: Trace start/stop symmetry per device class and verify cleanup paths on failure/migration.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_extdevice.h`
- **Purpose**: API surface for external device lifecycle/cgroup helpers.
- **Important symbols/config**: Declares init/prepare/start/stop/cleanup/has-device/setup-cgroup and command logging.
- **Dependencies**: `qemu_conf.h`, `qemu_domain.h`.
- **Integration role**: Used by VM orchestration code (`qemu_process*` paths) to encapsulate all non-QEMU-core helper processes.
- **Risks**: Caller ordering matters (prepare paths before start; stop/cleanup on teardown).
- **Study notes**: Pair each header API with `.c` and identify where driver invokes them during domain transitions.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_fd.c`
- **Purpose**: Utilities for passing file descriptors to QEMU either as fdsets (`-add-fd` / monitor fdset) or direct handles (`getfd`/command FD passing).
- **Important symbols/config**
  - FDset helper: `qemuFDPass*` (`New`, `AddFD`, `TransferCommand`, `TransferMonitor`, rollback, lookup from monitor).
  - Direct helper: `qemuFDPassDirect*` equivalents.
  - `qemuFDPassLogFDInfo`: logs fd type and SELinux context (if enabled).
- **Dependencies**: `qemu_monitor` QMP calls, `virCommand`, domain private ID allocator (`qemuDomainFDSetIDNew`), file/stat and optional SELinux API.
- **Integration role**: Used by chardev/network/storage/device backends that need pre-opened FDs securely handed to QEMU.
- **Risks**
  - Requires strict ownership discipline (`fd` invalidation/closing after transfer).
  - Rollback relies on monitor commands succeeding best-effort.
  - `qemuFDPassNewFromMonitor` prefix matching uses `STRPREFIX(prefix, fdinfo.opaque)` (reverse of common expectation), worth verifying intended semantics.
- **Study notes**: Track a full flow: create helper → add fds → transfer via cmd or monitor → consume returned path/name → rollback on failure.

---

### `sources/virtualization-containers/libvirt/src/qemu/qemu_fd.h`
- **Purpose**: Public declarations for fd passing helper APIs.
- **Important symbols/config**: Opaque types `qemuFDPass`, `qemuFDPassDirect`; constructors, transfer/rollback, path retrieval, and GLib autoptr cleanup hooks.
- **Dependencies**: `vircommand.h`, `qemu_monitor.h`.
- **Integration role**: Shared utility API across qemu driver modules that implement device backends and monitor interactions.
- **Risks**: API allows NULL no-op in many functions; caller bugs can be silent if not validated.
- **Study notes**: Use together with `.c` to understand which methods mutate ownership (`*fd = -1`, close-on-transfer).

