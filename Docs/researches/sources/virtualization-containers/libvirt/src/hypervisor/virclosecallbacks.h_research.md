# Research: sources/virtualization-containers/libvirt/src/hypervisor/virclosecallbacks.h

Source group: `group-029607-8fa8b005019d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_cgroup.c`
- Purpose: Shared hypervisor-side cgroup orchestration for domain lifecycle and runtime tuning (blkio, memory, cpu/cpuset, machine cgroup creation/attach/remove, NUMA cpuset recovery).
- Important symbols/configuration: `virDomainCgroupSetup*` family; `virDomainCgroupSetMemoryLimitParameters` enforces `hard_limit <= swap_hard_limit`; `virDomainCgroupInitCgroup` defaults partition to `"/machine"` and requires absolute partition path; `virDomainCgroupEmulatorAllNodesAllow/Restore` temporarily broadens emulator thread cpuset mems.
- Dependencies: `vircgroup` APIs, NUMA helpers (`virNuma*`, `virBitmap*`), domain definitions/objects (`virDomainDef`, `virDomainObj`), blkio parsing/merge helpers from `domain_driver.c`.
- Integration role: Central helper used by drivers to keep cgroup behavior consistent across startup, reconnect, live tuning, and teardown.
- Risks: Partial-apply semantics (many functions keep going with `ret = -1`), controller absence handling differs by tunable, subtle limit update ordering for live memory changes, restore path intentionally swallows errors (`virResetLastError`), privileged-only cgroup creation can silently no-op.
- Study notes: Pay attention to live vs persistent def writes, `virCgroupNewIgnoreError()` behavior, and thread sub-cgroup restoration (`VCPU`, `IOTHREAD`, `EMULATOR`) during reconnect.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_cgroup.h`
- Purpose: Public interface for shared domain cgroup helpers.
- Important symbols/configuration: `virCgroupEmulatorAllNodesData` rollback struct; APIs for setup/connect/remove and per-resource tuning.
- Dependencies: `vircgroup.h`, `domain_conf.h`.
- Integration role: Contract consumed by hypervisor drivers to avoid duplicating cgroup policy.
- Risks: Callers must pair `virDomainCgroupEmulatorAllNodesAllow` with restore/free; many APIs assume caller passes live/persistent defs consistently.
- Study notes: Use this header as map of cgroup workflow entry points.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_driver.c`
- Purpose: Shared domain-driver utilities: machine name generation, blkio param parse/merge/persist, node-device PCI detach/reattach/reset helpers, IOThread validation/config extraction, autostart and auto-shutdown orchestration.
- Important symbols/configuration: `virDomainDriverGenerateMachineName`; `virDomainDriverParseBlkioDeviceStr`; `virDomainDriverMergeBlkioDevice`; `virDomainDriverAutoStart`; `virDomainDriverAutoShutdown` plus scope enum implementation.
- Dependencies: crypto/hash, typed params, hostdev/PCI stack, node device APIs, systemd notify, domain object list iteration.
- Integration role: Common policy engine used by specific drivers (qemu/lxc/etc.) for repeatable behavior around tuning, host device ops, and host boot/shutdown VM handling.
- Risks: String parsing is strict and error-prone for malformed blkio tuples; mode-selection for auto-shutdown can leave domains not handled; shutdown timing tradeoff (`waitShutdownSecs`) can force destroy after grace period; callback paths rely on correct locking/ref discipline.
- Study notes: Read together with `domain_cgroup.c` for blkio flow; autoshutdown is multi-phase (save → shutdown wait → poweroff) with per-domain mode bits.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_driver.h`
- Purpose: Declarations and shared structs/enums for `domain_driver.c`.
- Important symbols/configuration: `virDomainDriverAutoStartConfig`, `virDomainDriverAutoShutdownScope`, `virDomainDriverAutoShutdownConfig`.
- Dependencies: node device, hostdev, PCI, domain object list, enum infra.
- Integration role: Stable interface for common driver-side operations.
- Risks: Misconfigured shutdown scopes can produce unexpected save/shutdown/poweroff behavior.
- Study notes: Config structs capture policy knobs hypervisor drivers expose via config files.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_interface.c`
- Purpose: Shared domain NIC plumbing: tap/macvtap/bridge connect paths, start/stop transitions, vport cleanup, deletion/release, QoS cleanup.
- Important symbols/configuration: `virDomainInterfaceEthernetConnect`, `virDomainInterfaceBridgeConnect`, `virDomainInterfaceStartDevice/StopDevice`, `virDomainInterfaceDeleteDevice`; bridge-helper path workflow for unprivileged bridge attach.
- Dependencies: netdev subsystems (tap/bridge/macvlan/ovs/midonet), nwfilter, ebtables, audit hooks, network driver connection for releasing leased devices.
- Integration role: Encapsulates host-side network device lifecycle around domain boot/shutdown/hot-unplug.
- Risks: Different behavior in privileged vs session mode; managed=`no` assumes preexisting device correctness; partial failures require careful fd/ifname cleanup; bridge helper only supports single FD (multiqueue degraded).
- Study notes: FDB management behavior depends on bridge MAC table manager setting (`LIBVIRT` vs kernel learning).

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_interface.h`
- Purpose: Exposes shared domain interface lifecycle APIs.
- Important symbols/configuration: connect/start/stop/delete/QoS methods; `virDomainInterfaceBridgeConnect` marked `ATTRIBUTE_MOCKABLE`.
- Dependencies: `virebtables.h` and domain network types via included headers.
- Integration role: Driver-facing contract for network device operations.
- Risks: Callers must provide initialized tapfd arrays/sizes and consistent cleanup on error.
- Study notes: Header reflects two main attach flows: ethernet tap and bridge/network tap.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_logcontext.c`
- Purpose: Domain log I/O abstraction supporting either direct file I/O or `virtlogd`/log-manager mediated access, with cursor tracking and filtered reads.
- Important symbols/configuration: `domainLogContext` GObject fields (`writefd`, `readfd`, `pos`, `inode`, `manager`, `path`); `domainLogContextReadFiltered` strips libvirt-internal noise and supports tail-size clipping.
- Dependencies: GLib object model, `virLogManager`, file APIs (`open`, `lseek`, `ftruncate`), `virLogProbablyLogMessage`.
- Integration role: Shared component for domain drivers that need consistent log write/read behavior across privileged/unprivileged and log-manager modes.
- Risks: Filtering logic mutates buffer in-place; non-manager mode relies on seek/read consistency; unprivileged truncation can surprise if external retention expected.
- Study notes: `MarkPosition` is key for incremental reads; manager mode tracks inode+pos to survive rotation semantics.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/domain_logcontext.h`
- Purpose: Public API/type declaration for domain log context object.
- Important symbols/configuration: `G_DECLARE_FINAL_TYPE(domainLogContext, ...)`, create/read/write/filter/mark/get-manager APIs.
- Dependencies: GLib object, log manager, domain config types.
- Integration role: Interface boundary for drivers using domain log streams.
- Risks: Varargs write API requires format safety by caller.
- Study notes: API intentionally separates raw read and filtered read.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/meson.build`
- Purpose: Build aggregation for hypervisor shared static library.
- Important symbols/configuration: `hypervisor_sources`; conditional add of `domain_logcontext.c` when `WITH_REMOTE`; emits static lib `virt_hypervisor` and appends to `libvirt_libs`.
- Dependencies: `access_dep`, `src_dep`, include dirs `conf_inc_dir`, `util_inc_dir`.
- Integration role: Controls compilation/link visibility of shared hypervisor helpers.
- Risks: Feature gating means logcontext code may be absent in non-remote builds; consumers must tolerate that.
- Study notes: This file defines the canonical source set for this subtree.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/qemu_agent.c`
- Purpose: QEMU guest agent transport/protocol engine (socket I/O, JSON command/reply/event handling, sync, timeout/error model) plus high-level GA command wrappers.
- Important symbols/configuration: `qemuAgent` object with lock/cond/watch/context; `QEMU_AGENT_MAX_RESPONSE` (10MB), `QEMU_AGENT_WAIT_TIME`; core flow `qemuAgentSend` → `qemuAgentCommandFull`; sync path `guest-sync`; event-wait path via `await_event`.
- Dependencies: UNIX socket + GLib `GSocket/GSource`, libvirt JSON/error/object/time utilities, domain objects and typed params.
- Integration role: Critical bridge between libvirt driver operations and in-guest guest-agent features (shutdown, fs freeze/thaw/info, vCPU state, interfaces, time, users/os/timezone, ssh keys, disk/load info).
- Risks: Concurrency/ordering complexity around async watch callbacks and waiting threads; sync desynchronization handling can invalidate session; strict schema parsing can fail on guest-agent version/format drift; partial multi-step operations (e.g., set-vcpus loop) may leave intermediate state.
- Study notes: Distinguish return codes: `-2` often means “unsupported and not reported” in wrappers; many APIs depend on `report_unsupported` policy and command-class mapping.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/qemu_agent.h`
- Purpose: Public interface and data models for QEMU guest agent subsystem.
- Important symbols/configuration: callbacks (`eofNotify`, `errorNotify`), event/shutdown enums, data structs (`qemuAgentCPUInfo`, `qemuAgentFSInfo`, `qemuAgentDiskInfo`, `qemuAgentDiskAddress`), broad GA command API surface.
- Dependencies: internal libvirt headers, domain config types.
- Integration role: Contract used by QEMU driver components invoking guest-agent features.
- Risks: Callers must respect timeout semantics and ownership/freeing for returned arrays/structs.
- Study notes: Header closely mirrors command categories implemented in `.c`, useful for capability inventory.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/virclosecallbacks.c`
- Purpose: Per-domain registration and execution of connection-close callbacks.
- Important symbols/configuration: `virCloseCallbacksDomainList` lockable object with callback list; add/remove/query; `virCloseCallbacksDomainRunForConn` scans domain list and dispatches callbacks for closing connection.
- Dependencies: GLib `GList`, libvirt object/locking utilities, domain list collection APIs.
- Integration role: Shared cleanup hook mechanism for drivers to release domain resources tied to a specific client connection.
- Risks: Correct lock layering is important; callback execution occurs after list extraction and can trigger further domain state changes; duplicate registration prevention only by exact `(conn,cb)` match.
- Study notes: Design minimizes contention by pre-collecting domains and checking cheap “has callback” before taking VM lock.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/virclosecallbacks.h`
- Purpose: Declarations for domain close-callback helper subsystem.
- Important symbols/configuration: `virCloseCallback` type; alloc/add/remove/is-registered/run-for-conn APIs.
- Dependencies: `conf/virdomainobjlist.h`.
- Integration role: Public entry points for driver `virDrvConnectClose` paths.
- Risks: API assumes caller discipline for locking where documented.
- Study notes: Small header; behavior details live in `.c` (especially wildcard matching and callback fetch/run).

