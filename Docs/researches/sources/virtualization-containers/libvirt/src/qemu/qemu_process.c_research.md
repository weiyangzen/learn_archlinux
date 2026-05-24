# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_process.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_process.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_process.c/chunk-4613c251b0b9-00001-of-00002_research.md` |
| 2 | 262144-332908 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_process.c/chunk-4613c251b0b9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4613c251b0b9-00001-of-00002`

## `sources/virtualization-containers/libvirt/src/qemu/qemu_process.c` (chunk 1/2, bytes 0-262144)

### Purpose
Core lifecycle engine for libvirt’s QEMU driver. This chunk covers:
- QEMU process bring-up preparation (`qemuProcessInit`, `qemuProcessPrepareDomain`, `qemuProcessPrepareHost`, partial `qemuProcessLaunch`)
- Runtime event handling for monitor/agent callbacks
- CPU/vCPU/IOThread/cgroup/scheduler setup
- Migration/job recovery and reboot/shutdown behavior
- Host-side resource preparation (storage, graphics ports, chardev FDs, NVRAM, vsock, IOMMUFD/VFIOFD, memory backing dirs)

### Important symbols and configuration
- Event/callback wiring:
  - `agentCallbacks`, `monitorCallbacks`
  - `qemuProcessEventSubmit(...)` async dispatch via driver worker pool
- State transitions:
  - `qemuProcessHandleShutdown/Stop/Resume/Reset/...`
  - frequent `virDomainObjSetState(...)` + `qemuDomainSaveStatus(...)`
- Reboot paths:
  - `qemuProcessFakeRebootViaReset(...)`
  - `qemuProcessFakeRebootViaRecreate(...)` (TDX/secure guest handling)
- Monitor/agent connect:
  - `qemuConnectMonitor(...)`, `qemuConnectAgent(...)`
  - security socket labeling around connect/open calls
- Startup validation and caps:
  - `qemuProcessStartValidate(...)`
  - `qemuProcessPrepareQEMUCaps(...)`
  - custom cap filtering via config + XML namespace (`capabilityfilters`, `capsadd`, `capsdel`)
- CPU handling:
  - guest CPU fetch/verify/update (`qemuProcessFetchGuestCPU`, `qemuProcessVerifyCPU`, `qemuProcessUpdateCPU`)
  - Hyper-V/KVM feature checks and host-model expansion logic
- Host prep:
  - `qemuProcessPrepareHost(...)` orchestration for dirs, nvram/varstore, hostdevs, chardevs, storage chains, pstore, security inputs
- Port allocation:
  - VNC/SPICE/RDP allocation/reservation (`qemuProcessVNCAllocatePorts`, `...SPICE...`, `...RDP...`)
- NUMA/cgroup/affinity:
  - `qemuProcessSetupPid(...)` central thread resource setup (cpuset, mems, quota/period, scheduler)
  - `qemuProcessInitCpuAffinity(...)`, `qemuProcessSetupVcpus(...)`, `qemuProcessSetupIOThreads(...)`

### Dependencies
Heavy coupling to libvirt QEMU subsystems:
- Monitor/control: `qemu_monitor*`, `qemu_command*`, `qemu_capabilities*`, `qemu_migration*`
- Domain model/state: `qemu_domain*`, `domain_*`, `virDomainObj*`, event framework
- Security/namespace/cgroup: `qemu_security*`, `qemu_namespace*`, `qemu_cgroup*`, `vircgroup`, SELinux/AppArmor labeling hooks
- Storage/network/device helpers: `qemu_block*`, `storage_source*`, `qemu_hostdev*`, `qemu_interface*`, `qemu_passt*`, `virvsock`, `virpci`, `viriommufd`
- Infra/util: thread pools, locks, pidfiles, filesystem, timers, capability probing

### Integration role
This file is the coordinator between:
- Persistent domain XML/status and live QEMU runtime state
- QMP event stream and libvirt’s public lifecycle/device/job event APIs
- Pre-launch domain mutation (live XML shaping) and host mutation (files, cgroups, labels, FDs)
- Recovery logic after daemon restart, especially migrations and async jobs

### Risks and edge cases
- Concurrency/locking complexity:
  - many callbacks lock `vm`, then enqueue async work; ordering bugs can cause stale state or missed transitions
- Monitor disconnect/reconnect races:
  - state correction logic (`qemuProcessUpdateState`, migration recovery) is subtle and phase-dependent
- Security label lifecycle:
  - set/clear socket/image/path labels around many open/create ops; partial failures can leave inconsistent host artifacts
- Resource leak/cleanup sensitivity:
  - ports, pidfiles, sockets, fdpass objects, memory-backing paths, transient overlays must be symmetrically cleaned
- Migration postcopy recovery:
  - complex branch matrix in `qemuProcessRecoverMigration{In,Out}`; wrong phase handling can destroy runnable guests or orphan jobs
- Feature negotiation drift:
  - CPU/hyperv feature checks differ by QEMU capability support; wrong assumptions can break start or migration compatibility

### Study notes
- This chunk ends mid-`qemuProcessLaunch`; read chunk 2 for full launch/teardown flow and final error unwinding.
- For deeper tracing:
  - Event execution path: `qemuProcessEventSubmit` + worker event handlers (likely later in file)
  - Domain stop path: `qemuProcessStop` implementation and stop flags handling
  - Migration phase semantics: cross-check with `qemu_migration*.c`
  - CPU capability decisions: `virCPU*` helpers and `virQEMUCaps*` model tables

### Chunk 2: `chunk-4613c251b0b9-00002-of-00002`

### Source Chunk Notes: [qemu_process.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/qemu/qemu_process.c)

**Purpose**
- This chunk covers the core QEMU domain lifecycle in libvirt’s QEMU driver: launch, post-launch refresh, finish startup, stop/cleanup, reconnect-after-daemon-restart, and lightweight QMP probe process management.
- It is the orchestration layer that sequences security labeling, monitor handshake, cgroup/perf/cpu setup, and teardown ordering.

**Important symbols / configuration**
- `qemuProcessLaunch(...)`: heavy startup pipeline; performs command construction, pre-exec setup, security pre/post-fork, handshake, monitor wait, CPU/disk/network initialization, and sets `ret = -2` after labels are applied to signal special relabel handling on failure.
- `qemuProcessStart(...)`: top-level start orchestration; validates start flags (`VIR_QEMU_PROCESS_START_*`), prepares domain/host, handles migrate/restore paths, refreshes runtime state, finalizes startup, and failure-stop behavior.
- `qemuProcessStartWithMemoryState(...)`: restore/internal-snapshot boot path with optional decompression pipeline and migration-style incoming setup.
- `qemuProcessFinishStartup(...)`: starts CPUs or leaves paused, persists state, runs `STARTED` hook.
- `qemuProcessStop(...)`: comprehensive teardown with strict ordering (kill, stop event thread, close agent/monitor, cleanup devices/cgroups/resctrl/ports/labels/state).
- `qemuProcessBeginStopJob(...)` / `qemuProcessEndStopJob(...)`: stop-job guard rails, including `beingDestroyed` semantics.
- `qemuProcessReconnect(...)` + helper/all: reconnects live domains on libvirtd restart; if reconnect safety cannot be guaranteed, kills VM to avoid duplicate-run risk.
- `qemuProcessQMP*` family: starts temporary QEMU (`-S -daemonize -qmp ...`) for capability probing and monitor queries.
- Compile-time gate: pidfd shutdown monitor (`WITH_SYS_SYSCALL_H && SYS_pidfd_open`) for async shutdown completion notification.

**Dependencies**
- Monitor/control plane: `qemuMonitor*`, `qemuDomainObjEnter/ExitMonitor*`, QMP callbacks.
- Process execution: `virCommand*`, pidfile handling, handshake APIs.
- Security stack: `qemuSecurity*` (child label, all labels, restore labels, saved-state label).
- Resource isolation: cgroups, resctrl, namespaces, perf, scheduler/affinity, memlock/ulimits.
- Domain/state/event infra: `virDomainObj*`, hooks (`VIR_HOOK_*`), audit/events, close callbacks.
- Device subsystems: hostdev reattach, net filter/rx filters, disk transient overlays, nbdkit helpers, PR daemon.

**Integration role**
- Sits between higher-level domain operations and low-level subsystems, ensuring startup/stop/reconnect are transactional enough for libvirt’s persistent domain state model.
- Encodes migration vs normal boot differences and preserves state consistency across daemon restarts.

**Risks / edge cases**
- Complex error paths with `goto cleanup/stop`; correctness depends on strict cleanup ordering and sentinel returns (`-2` relabel case).
- Race-sensitive state transitions (`beingDestroyed`, event thread unlock/lock windows, monitor EOF interactions).
- Reconnect path intentionally kills active VM on uncertain monitor state to prevent split-brain-like double-start scenarios.
- Security labeling is multi-phase; failures after label application require restore logic to avoid stale labels.
- Cgroup removal retries (`-EBUSY`) are bounded; persistent busy state leaves warning-only residue.
- pidfd monitoring is conditional; behavior differs by build/platform support.

**Study notes**
- Read this chunk as state-machine code, not isolated helpers: start path, restore path, stop path, reconnect path are tightly coupled by flags and shared invariants.
- Track these invariants while studying: when `vm->def->id` is valid, when `vm->pid` is reset, when monitor/agent/eventThread are considered authoritative, and when labels must be restored.
- For follow-up, map each major phase to the async job model (`virDomainAsyncJob`) and to hook/audit emission points.
