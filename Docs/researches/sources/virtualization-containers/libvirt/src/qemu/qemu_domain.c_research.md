# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c/chunk-c025093b23d4-00001-of-00002_research.md` |
| 2 | 262144-366134 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c/chunk-c025093b23d4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c025093b23d4-00001-of-00002`

## `sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c` (chunk `0-262144`, partial file)

### Purpose
This chunk is the core “domain private state” layer for the QEMU driver: it owns runtime-only per-domain data, serializes/deserializes that data into status XML, manages secrets/key material, enforces storage/device validation rules, handles monitor/agent locking transitions, and applies migration/ABI compatibility shaping when formatting domain XML.

### Important symbols and configuration
- Job/private state lifecycle:
  - `qemuJobAllocPrivate`, `qemuJobFreePrivate`, `qemuJobResetPrivate`
  - `qemuDomainFormatJobPrivate`, `qemuDomainParseJobPrivate`
  - `virQEMUDriverDomainJobConfig`
- Status XML persistence/parsing:
  - `qemuDomainObjPrivateXMLFormat*` / `qemuDomainObjPrivateXMLParse*` families
  - Handles blockjobs, backups, vCPU tids, slirp helper metadata, NUMA placement, fdset/nodename indexes, memlock fields, iommufd state
- Private object/class model (per-device/per-source):
  - `qemuDomainDiskPrivate*`, `qemuDomainStorageSourcePrivate*`, `qemuDomainVcpuPrivate*`, `qemuDomainChrSourcePrivate*`, `qemuDomainNetworkPrivate*`, etc.
  - Registered via `virQEMUDriverPrivateDataCallbacks`
- Secret + key handling:
  - Master key: `qemuDomainMasterKeyCreate/ReadFile/WriteMasterKeyFile/Remove`
  - Encrypted secret objects: `qemuDomainSecretInfoSetup*`, plus per-disk/hostdev/chardev/graphics prepare/destroy flows
- Domain XML namespace extensions (`qemu:`):
  - Parse/format commandline args/env, capability add/del, per-device frontend property overrides, deprecation behavior
  - `virQEMUDriverDomainXMLNamespace`
- Default device model policy helpers:
  - SCSI/USB/panic defaults (`qemuDomainDefault*Model`)
  - Audio backend auto-defaulting from graphics + env (`QEMU_AUDIO_DRV`, `SDL_AUDIODRIVER`)
- Validation and compatibility:
  - `qemuDomainValidateActualNetDef`, `qemuDomainValidateStorageSource`, memory hotplug validators
  - ABI/migration shaping in `qemuDomainDefFormatBufInternal` (drop legacy-default devices/paths, CPU migratability fixes)
- Runtime integration helpers:
  - Monitor/agent enter-exit (`qemuDomainObjEnterMonitor*`, `qemuDomainObjExitMonitor`, `qemuDomainObjEnterAgent`)
  - Storage access mediation (`qemuDomainStorageSourceAccessModify`) across lock manager, security labels, cgroup, namespaces, NVMe, nbdkit
  - Tainting/logging (`qemuDomainObjTaint*`, `qemuDomainLogAppendMessage`)

### Dependencies
- Heavy coupling to QEMU driver subsystems: block layer, migration params, hostdev, security, cgroup, namespace, slirp, blockjob, backup/checkpoint/snapshot, monitor, agent.
- Uses libvirt core infra:
  - XML parser/formatter (`virXPath*`, `virXML*`, `virDomainDef*`)
  - Object model/classes and refcounting
  - Security/secret/crypto/random utilities
  - Lock manager, cgroup, event thread, logging manager
- External/system touchpoints:
  - Filesystem paths under driver config dirs
  - `/sys` inspection for PPC64 NVLink2 detection
  - environment variables for audio defaults

### Integration role
- Acts as the bridge between static domain XML and live QEMU runtime state.
- Centralizes persistence format for recover/reconnect/restart behavior.
- Enforces QEMU-specific policy before command-line/object construction.
- Provides compatibility transforms for migration across libvirt/QEMU version gaps.
- Coordinates privileged resource access for disks and host paths at runtime.

### Risks / sharp edges
- Status XML compatibility is sensitive; parse/format drift can break daemon restart or migration recovery.
- Secret/key lifecycle is security-critical; leaks can occur if destroy paths are skipped.
- Monitor/agent locking sequence is deadlock-prone if call contracts are violated.
- Storage access orchestration has many rollback branches (cgroup/label/namespace/lock/NVMe/nbdkit); partial-failure handling complexity is high.
- Default-model selection is architecture/capability dependent; subtle regressions likely when caps evolve.
- Regex-based default path dropping for channels is version-history aware but brittle if path conventions change.

### Study notes
- Read this file with `qemu_process.c` and `qemu_command.c` to map “state -> command line/QMP objects”.
- Trace one full lifecycle:
  - parse config/status -> prepare secrets/storage -> start -> monitor ops -> save status -> teardown.
- Focus review on:
  - `qemuDomainObjPrivateXMLFormat/Parse` symmetry
  - `qemuDomainStorageSourceAccessModify` rollback safety
  - migration compatibility edits in `qemuDomainDefFormatBufInternal`
- This chunk ends mid-function (`qemuDomainGetMemLockLimitBytes`), so final memlock heuristics continue in the next chunk.

### Chunk 2: `chunk-c025093b23d4-00002-of-00002`

## `sources/virtualization-containers/libvirt/src/qemu/qemu_domain.c` (chunk `c025093b23d4-00002-of-00002`)

- **Purpose in this chunk:** Runtime/domain-prep utilities for QEMU VMs: memlock tuning for VFIO/NVMe/vDPA, vCPU metadata refresh/validation, disk/storage source preparation (`-blockdev` and legacy), hostdev prep, file/ownership open helpers, NIC RX-filter sync, scheduler-core helper process lifecycle, storage stat/physical-size updates, and CPU compatibility checks.

- **Important symbols/configuration:**
  - `qemuDomainSetMaxMemLock`, `qemuDomainAdjustMaxMemLock*`: raises/restores RLIMIT_MEMLOCK based on `qemuDomainGetMemLockLimitBytes`.
  - `qemuDomainRefreshVcpuInfo`, `qemuDomainRefreshVcpuHalted`, `qemuDomainValidateVcpuInfo`: monitor-driven vCPU TID/topology/online/halted synchronization.
  - TID sanity guard: rejects duplicate TIDs or TID equal to emulator PID to avoid broken pinning behavior under some TCG modes.
  - `qemuDomainPrepareDiskSource*` and `qemuDomainPrepareStorageSource*`: assign node names, prepare TLS/auth/encryption/PR/NFS/fd-passing/nbdkit.
  - `qemuDomainPrepareHostdev{SCSI,PCI}`: VFIO defaults/capability checks, iommufd default propagation, SCSI backend/auth preparation.
  - `qemuDomainDiskCachemodeFlags`: explicit mapping from libvirt cache mode to QEMU `writeback/direct/no-flush`.
  - `virQEMUFileOpenAs`, `qemuDomainOpenFile`: ownership-aware file open/create with fallback behavior on shared/network filesystems.
  - `qemuDomainSyncRxFilter`: applies guest RX filter state back to host interface behavior (MAC/multicast/promisc/allmulti) and updates domain XML MAC state.
  - `qemuDomainSchedCoreStart/Stop`: forks a helper process for `schedCore` modes requiring shared scheduling context.
  - `qemuDomainCheckCPU`: hybrid CPU compatibility path (legacy compat compare vs blocker-aware unusable compare).
  - Key config knobs used here: `cfg->chardevTLS*`, `cfg->nbdTLS*`, `cfg->storageUseNbdkit`, `cfg->user/group/dynamicOwnership`, `cfg->schedCore`, `driver->privileged`.

- **Dependencies and cross-module touchpoints:**
  - Heavy use of QEMU monitor APIs (`qemuMonitorGetCPUInfo`, `qemuMonitorQueryRxFilter`, `qemuMonitorQueryStatsSchema`).
  - Capability gating through `virQEMUCapsGet*` and host support probes (`virHostdevHostSupportsPassthroughVFIO`).
  - Storage/auth/secret plumbing via storage source helpers, nbdkit integration, and secret-info builders.
  - Host device/path helpers (`virPCIDeviceAddressGetIOMMUGroupDev`, `virUSBDevice*`, `virSCSIDevice*`, mediated device helpers).
  - Network device manipulation via `virNetDev*` and bandwidth filter updates.

- **Integration role in lifecycle:**
  - **Startup/pre-launch:** storage source normalization, nodename generation, fd passing, TLS/auth materialization, hostdev preparation, memlock adjustment.
  - **Hotplug/reconfig:** temporary definition augmentation helpers for hostdev/NVMe memlock recalculation; vCPU hotplug ordering persistence.
  - **Runtime sync/observability:** vCPU state refresh, halted-state fetch, stats schema cache fill, RX filter and MAC synchronization, event reason translation.
  - **Cleanup/teardown:** startup cleanup of secret/fd metadata, log removal, name-path cleanup, sched-core helper shutdown.

- **Risks and edge cases visible in this chunk:**
  - Memlock factor can exceed host RAM with multiple VFIO/vDPA/NVMe devices (explicitly acknowledged tradeoff).
  - Temporary mutation patterns (`nhostdevs++`, append/delete disk) rely on strict sequencing; fragile if reused concurrently.
  - vCPU TID invalidation intentionally drops PID data on suspicious layouts; avoids bad pinning but may reduce visibility.
  - File-open fallback on root-squashed/shared FS is complex; ownership/mode behavior depends on `dynamicOwnership` and FS detection.
  - RX filter sync mutates host link state; failures are warn-level in parts, so host/guest state drift is possible.
  - Many paths are capability-sensitive; behavior divergence across QEMU versions/cap sets is expected.

- **Study notes (good next anchors):**
  - Follow callers of `qemuDomainPrepareDiskSource` and `qemuDomainPrepareHostdev` to map exact launch path ordering.
  - Compare blockdev vs legacy (`sd` bus) command generation in command-line builder modules.
  - Trace where `originalMemlock`, `statsSchema`, and `schedCoreChild*` are initialized/reset in domain-private lifecycle code.
  - Review tests around TCG/MTTCG vCPU PID handling and shared-filesystem file-open fallback behavior.
