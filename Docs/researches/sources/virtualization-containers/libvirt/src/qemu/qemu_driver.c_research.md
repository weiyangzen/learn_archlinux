# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c/chunk-925d58752196-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c/chunk-925d58752196-00002-of-00003_research.md` |
| 3 | 524288-688413 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c/chunk-925d58752196-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-925d58752196-00001-of-00003`

## File: `sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c` (chunk 1/3)

### Purpose
This chunk is the central control layer for libvirt’s QEMU driver: daemon state init/cleanup, connection-level driver entrypoints, domain lifecycle operations, save/restore/dump flows, event dispatch, CPU/IOThread tuning/pinning, and persistent config mutation (define/undefine, attach/detach/update device).

### Important symbols and configuration
- Global/driver wiring:
  - `static virQEMUDriver *qemu_driver;`
  - `qemuStateInitialize`, `qemuStateReload`, `qemuStateStop`, `qemuStateCleanup`
  - `qemuProcessEventHandler` (thread-pool event consumer)
- Config-heavy startup path:
  - `virQEMUDriverConfigLoadFile(... qemu.conf ...)`, validate/defaults
  - directory creation/chown for `stateDir`, `saveDir`, `snapshotDir`, `checkpointDir`, `autoDumpPath`, `channelTargetDir`, `nvramDir`, `memoryBackingDir`, `slirp/passt/rdp/dbus state dirs`
  - lock manager plugin (`cfg->lockManagerName`), security stack (`qemuSecurityInit`)
  - port allocators for display/websocket/rdp/migration/backup ranges
- Security stack:
  - `qemuSecurityInit`, `qemuSecurityChownCallback`
  - layered managers + optional DAC manager in privileged mode
- Domain lifecycle entrypoints:
  - create/start: `qemuDomainCreateXML`, `qemuDomainCreateWithFlags`, `qemuDomainObjStart`
  - stop/shutdown/reboot/reset/destroy: `qemuDomainShutdownFlags`, `qemuDomainReboot`, `qemuDomainReset`, `qemuDomainDestroyFlags`
- Save/restore paths:
  - `qemuDomainSaveInternal`, `qemuDomainSaveFlags`, `qemuDomainManagedSaveHelper`
  - `qemuDomainRestoreInternal`, `qemuDomainSaveImageDefineXML`
  - managed-save path helper `qemuDomainManagedSavePath`
- Dump/screenshot:
  - `qemuDomainCoreDumpWithFormat`, `doCoreDump`, `qemuDumpToFd`
  - `qemuDomainScreenshot`
- CPU/IO threading:
  - VCPU set/get/pin: `qemuDomainSetVcpusFlags`, `qemuDomainPinVcpuFlags`, `qemuDomainGetVcpusFlags`
  - emulator pin: `qemuDomainPinEmulator`
  - IOThread add/del/mod/pin: `qemuDomainChgIOThread`, `qemuDomainHotplugAddIOThread`, `qemuDomainSetIOThreadParams`
- Device config mutation:
  - `qemuDomainAttachDeviceConfig`, `qemuDomainDetachDeviceConfig`, `qemuDomainUpdateDeviceConfig`
  - live+config combined paths with homogenization for net MAC consistency

### Dependencies and cross-module coupling
- Heavy coupling to QEMU subsystems: monitor, process, migration, block jobs, passt, hotplug, capabilities, saveimage.
- Core libvirt infrastructure:
  - ACL guards (`*EnsureACL` on almost every API)
  - object lifecycle/locking (`virDomainObj*`, `virObjectLock`, `virDomainObjEndAPI`)
  - job framework (`VIR_JOB_*`, `VIR_ASYNC_JOB_*`, agent jobs)
  - cgroups, lock manager, port allocator, event queue.
- OS-facing dependencies:
  - `/proc` stats, file I/O, symlinks, chown, mkdir, pidfiles, affinity syscalls.

### Integration role
This file acts as the “API glue” between public libvirt domain operations and lower-level QEMU execution/monitor/cgroup/security helpers. It is where policy decisions are made (agent vs ACPI, live vs config impact, autostart behavior, managed-save precedence, event emission semantics).

### Risks and sharp edges
- Lock/job correctness is critical; many paths combine object locks, monitor/agent entry, async jobs, and event queuing.
- Partial-failure rollback is complex in hotplug and save/restore; some paths intentionally continue with warnings.
- Managed-save restore has corruption handling and optional unlink; behavior differs by return code (`<0`, `0`, `1`).
- Agent/monitor fallback logic in shutdown/reboot can produce subtle behavior differences depending on flags and channel state.
- Privileged vs session mode divergence: cgroup/block/memory tuning unsupported in session mode.
- Event-driven state updates (panic, EOF, device-deleted, netdev disconnect) are race-prone with concurrent lifecycle changes.
- Chunk ends mid-function (`qemuDomainGetMemoryParameters`), so memory parameter output handling is incomplete in this view.

### Study notes
- Read this file by vertical slices:
  1. State bootstrap/cleanup
  2. Connection/domain lookup APIs
  3. Lifecycle operations
  4. Save/restore/dump
  5. Event processing
  6. Resource tuning and device mutation
- Track the standard call pattern: `EnsureACL` -> begin job -> active/state checks -> monitor/agent op -> save status/config -> end job -> queue events.
- For behavior debugging, prioritize transitions touching `qemuProcessStop`, `qemuProcessStartCPUs/StopCPUs`, and managed-save restore path.

### Chunk 2: `chunk-925d58752196-00002-of-00003`

## `sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c` (chunk `262144-524288`, partial file)

### Purpose
This chunk is a large API-dispatch layer for the QEMU driver: it validates public libvirt domain/node API calls, enforces ACL/flag rules, acquires domain jobs/locks, maps requests to QEMU monitor/guest-agent/cgroup/storage helpers, updates live and persistent domain definitions, and emits events.

### Important symbols and configuration surfaces
- `qemuDomainSet/GetNumaParameters`, `qemuDomainSetNumaParamsLive`: NUMA mode/nodeset updates, with strict checks on restrictive mode, cpuset controller, and running-domain constraints.
- `qemuDomainSet/GetPerfEvents`: toggles perf counters both live (`virPerfEventEnable/Disable`) and in persistent XML.
- CPU scheduler tuning path:
  - `qemuDomainSetSchedulerParametersFlags`, `qemuDomainGetSchedulerParametersFlags`
  - helpers `qemuSetVcpusBWLive`, `qemuSetEmulatorBandwidthLive`, `qemuSetIOThreadsBWLive`, `qemuGet*BWLive`
  - validation template `qemuDomainSetSchedulerParametersValidation`
  - range macro `SCHED_RANGE_CHECK(...)` against `VIR_CGROUP_CPU_*` limits.
- Block resize/stats/info/peek:
  - `qemuDomainBlockResize`, `qemuDomainBlocksStatsGather`, `qemuDomainBlockStats*`, `qemuDomainGetBlockInfo`, `qemuDomainBlockPeek`.
  - Extensive restrictions for `vhostuser`, SD bus, fd-passed disks, slice-backed sources, capacity semantics.
- Migration v2/v3 entry points:
  - `qemuDomainMigratePrepare*/Perform*/Finish*/Confirm*` including `*Params` variants.
  - Strong flag/parameter compatibility checks (`TUNNELLED`, `URI`, NBD URI/port exclusivity, listen-address rules, non-shared disk requirements).
- Job/state APIs:
  - `qemuDomainGetJobInfo`, `qemuDomainGetJobStats`, `qemuDomainAbortJobFlags`
  - distinguishes migration/dump/backup job stat collection and postcopy-specific abort behavior.
- Block job lifecycle:
  - `qemuDomainBlockPullCommon`, `qemuDomainBlockCopyCommon`, `qemuDomainBlockCommit`, `qemuDomainBlockJobAbort`, `qemuDomainBlockJobSetSpeed`, `qemuDomainGetBlockJobInfo`.
  - tracks `qemuBlockJobData`, mirror state, startup finalization, rollback/cleanup.
- Snapshot/checkpoint/backup wrappers:
  - `qemuDomainSnapshot*`, `qemuDomainCheckpoint*`, `qemuDomainBackup*`.
  - mostly ACL + flag checks + delegation to dedicated modules.
- Monitor/agent passthrough endpoints:
  - `qemuDomainQemuMonitorCommandWithFiles`, `qemuDomainQemuAgentCommand`, `qemuDomainOpenConsole`, `qemuDomainOpenChannel`, `qemuDomainOpenGraphics*`.
- Block I/O throttling:
  - validation template `qemuDomainBlockIoTuneParametersValidation`
  - `qemuDomainSetBlockIoTuneFields`, mutual-exclusion/max checks, group propagation helpers.
- Node/host wrappers:
  - `qemuNodeGetInfo`, `qemuNodeGetCPUStats`, `qemuNodeGetMemoryStats`, `qemuNodeSetMemoryParameters`, `qemuNodeSuspendForDuration`, etc.

### Dependencies observed
- Domain/job framework: `virDomainObjBeginJob`, `virDomainObjEndJob`, `virDomainObjCheckActive`, `virDomainObjGetDefs`.
- ACL gates: `...EnsureACL(...)` on nearly every API.
- Cgroup backend: `virCgroup*`, especially CPU/CPUSET/CPUACCT controllers.
- QEMU monitor/agent: `qemuMonitor*`, `qemuAgent*`, wrapped by `qemuDomainObjEnter/ExitMonitor` and agent job helpers.
- Storage and block graph helpers: `virStorageSource*`, `qemuBlock*`, `qemuDomainStorage*`.
- Migration framework: `qemuMigrationParams*`, `qemuMigrationSrc*`, `qemuMigrationDst*`.
- Event system: `virDomainEventTunableNewFromDom`, `virObjectEventStateQueue`.
- XML/persistent config: `virDomainDefSave`, `qemuDomainSaveStatus`, `qemuDomainSaveConfig`.

### Integration role
This code is the “control-plane glue” between libvirt API semantics and subsystem-specific engines (cgroups, QMP, guest agent, migration, block layer). It centralizes:
- public API contract enforcement (flags/types/ranges/mutual exclusions),
- live vs persistent behavior (`AFFECT_LIVE` / `AFFECT_CONFIG`),
- safe sequencing via job locks,
- state synchronization between in-memory runtime status and persistent XML.

### Risks and edge cases
- Unit conversions and overflow handling are frequent (MiB/s↔bytes/s, quota/period bounds); incorrect caller assumptions can hard-fail with overflow errors.
- Many operations are unavailable in session mode or without required cgroup controllers.
- Live/persistent divergence risk if one side succeeds and the other fails; code often mitigates with copy-then-save patterns, but not all paths are symmetric.
- Block copy/rebase/resize logic is complex; backing-chain and slice semantics have many unsupported combinations.
- Async block jobs and postcopy migration have race-prone states; code guards with job state checks but callers must handle transient failures.
- QMP/agent passthrough commands taint domain state (`CUSTOM_MONITOR`, `CUSTOM_GA_COMMAND`), indicating reduced management guarantees.

### Study notes
- For deeper understanding, trace helper implementations in `qemu_migration*`, `qemu_block*`, `qemu_monitor*`, and `qemu_snapshot*`.
- Pay attention to repeated pattern: `validate params -> ACL -> BeginJob -> active/defs checks -> monitor/agent call -> save status/config -> events`.
- This chunk is mid-file and ends inside `qemuDomainGetHostnameAgent`; remaining logic likely continues agent/metadata/query wrappers in next chunk.

### Chunk 3: `chunk-925d58752196-00003-of-00003`

## CHUNK: `sources/virtualization-containers/libvirt/src/qemu/qemu_driver.c` (bytes `524288-688413`)

### Purpose
This chunk is the late-stage API surface of the QEMU libvirt driver: it implements many `virDomain*`/`virConnect*` operations (guest-agent actions, domain stats, security info, lifecycle updates, throttle groups), then wires them into `qemuHypervisorDriver`, `qemuConnectDriver`, and `qemuStateDriver` for libvirt registration.

### Important Symbols and Configuration
- Job/locking model:
  - `virDomainObjBeginJob`, `virDomainObjBeginAgentJob`, `virDomainObjEndJob`, `virDomainObjEndAgentJob`
  - `qemuDomainObjEnterMonitor/ExitMonitor`, `qemuDomainObjEnterAgent/ExitAgent`
  - `QEMU_DOMAIN_STATS_HAVE_JOB`, `QEMU_DOMAIN_STATS_BACKING`
- Capability/feature gates:
  - `virQEMUCapsGet(...)` checks like `QEMU_CAPS_QUERY_STATS`, `QEMU_CAPS_SET_ACTION`, `QEMU_CAPS_SEV_*`, `QEMU_CAPS_CALC_DIRTY_RATE`
  - User flags such as `VIR_CONNECT_GET_ALL_DOMAINS_STATS_*`, `VIR_DOMAIN_TIME_SYNC`, `VIR_DOMAIN_AFFECT_{LIVE,CONFIG}`
- Stats pipeline:
  - Worker table `qemuDomainGetStatsWorkers[]`
  - `qemuDomainGetStatsCheckSupport`, `qemuDomainGetStatsNeedMonitor`, `qemuConnectGetAllDomainStats`
  - Exporters for CPU, vCPU, memory bandwidth, cache, energy, balloon, block, interfaces, iothread, perf, dirty-rate, VM stats
- Guest-agent data formatting:
  - `qemuDomainGetGuestInfo` plus formatters:
    - `qemuAgentDiskInfoFormatParams`
    - `qemuAgentFSInfoFormatParams`
    - `virDomainInterfaceFormatParams`
- Domain lifecycle/config mutation:
  - `qemuDomainRename`, `qemuDomainSetLifecycleAction`, `qemuDomainSetVcpu`, `qemuDomainSetThrottleGroup`, `qemuDomainDelThrottleGroup`
- Driver entrypoints:
  - `qemuHypervisorDriver` function table and `qemuRegister()` registration path

### Dependencies
- QEMU monitor and guest agent RPC helpers (`qemuMonitor*`, `qemuAgent*`)
- Libvirt core domain/object/types (`virDomainObj`, `virDomainDef`, `virTypedParamList`)
- Host subsystems:
  - cgroup/proc CPU accounting
  - netdev interface stats
  - resctrl monitor stats
  - NUMA page alloc/free page APIs
- Persistence/event infra:
  - domain XML save/status save
  - snapshot/checkpoint metadata writers
  - event queueing (`virObjectEventStateQueue`)

### Integration Role
- Acts as the concrete backend for public libvirt APIs on QEMU connections.
- Bridges external API calls into:
  - monitor commands for live state
  - guest-agent commands for guest-visible data/actions
  - persistent XML/status updates for config/state continuity
- Centralizes domain stats collection with graceful degradation per-capability/per-domain.

### Risks and Edge Cases
- Many paths intentionally swallow errors (`virResetLastError`) to return partial stats; good for robustness, but can hide telemetry regressions.
- Correctness depends on strict job/monitor/agent sequencing; misuse could cause races/deadlocks.
- Live vs persistent update split (e.g., lifecycle/throttle/vcpu ops) can produce divergence if one side fails mid-path.
- Some exported stats are compatibility-truncated (e.g., cache bytes cast to `UInt`).
- Rename and metadata rewrite paths touch multiple artifacts (config, autostart link, snapshots/checkpoints), so rollback behavior is critical.
- Guest-agent support variability is handled (`unsupported` vs hard errors), which can create subtle behavior differences by agent version.

### Study Notes
- Read `qemuConnectGetAllDomainStats` first to understand the worker-dispatch pattern and monitor job policy.
- Track one end-to-end API (e.g., `domainSetLifecycleAction`) across ACL, job, cap checks, live monitor update, status/XML persistence.
- For guest info, compare agent fetch phase vs post-processing phase that remaps agent disk addresses to libvirt disk aliases.
- Use `qemuHypervisorDriver` table as the index of exposed functionality and version history comments.
