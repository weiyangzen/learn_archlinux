# Research: sources/virtualization-containers/libvirt/src/lxc/lxc_monitor_protocol.x

Source group: `group-029616-51dfcd43a8bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_driver.c`
- **Purpose:** Main libvirt LXC hypervisor/state driver implementation; maps public `virConnect`/`virDomain` APIs to LXC domain lifecycle, config persistence, cgroup tuning, networking, hostdev, and event handling.
- **Important symbols/config:** Global `virLXCDriver *lxc_driver`; lifecycle/state entrypoints `lxcStateInitialize`, `lxcStateReload`, `lxcStateCleanup`; helper `lxcDomObjFromDomain`; large API surface (`lxcDomainCreate*`, `lxcDomainDestroy*`, `lxcDomainSetMemory*`, `lxcDomainAttach/Detach/UpdateDevice*`, stats/query functions); driver tables `lxcHypervisorDriver`, `lxcConnectDriver`, `lxcStateDriver`; registration via `lxcRegister()`.
- **Dependencies:** Heavy use of domain object/core APIs, ACL guards (`*EnsureACL`), cgroup APIs, security manager APIs, process control (`virLXCProcessStart/Stop`), networking (`virNetDev*`), hostdev manager, metadata/event frameworks, host CPU/memory introspection, initctl helpers.
- **Integration role:** Central orchestrator for LXC in libvirtd; wires URI/open, domain operations, node operations, and event callbacks to lower LXC modules (`lxc_process`, `lxc_container`, `lxc_native`, cgroup/security layers).
- **Risks:** Very large monolithic file increases regression risk; many live+config dual-path branches can diverge; cgroup-controller availability handling is inconsistent across operations; partial attach/detach failures can leave side effects (cgroup permissions/device nodes); PID-based operations have reuse/race caveats (noted in comments).
- **Study notes:** Track common pattern: lookup domain -> ACL -> begin job -> active/config checks -> mutate live/persistent defs -> save state/config -> queue event. Also inspect hostdev live attach paths for type-specific correctness.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_driver.h`
- **Purpose:** Minimal public header for LXC driver module registration.
- **Important symbols/config:** `int lxcRegister(void);`.
- **Dependencies:** Included by libvirt driver registration code.
- **Integration role:** Exposes one entrypoint to register connect/state drivers.
- **Risks:** None in this header itself; behavior depends entirely on `lxc_driver.c`.
- **Study notes:** Use as module boundary marker.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_fuse.c`
- **Purpose:** Implements optional FUSE-backed pseudo-filesystem for LXC, primarily to provide container-facing `/proc/meminfo` shaped by cgroup memory data.
- **Important symbols/config:** `struct virLXCFuse`; exported API `lxcSetupFuse`, `lxcStartFuse`, `lxcFreeFuse`; FUSE ops `lxcProcGetattr`, `lxcProcReaddir`, `lxcProcOpen`, `lxcProcRead`; compile-time split with `WITH_FUSE` and FUSE2/FUSE3 (`FUSE_USE_VERSION`).
- **Dependencies:** libfuse APIs, `virLXCCgroupGetMeminfo`, threading/mutex helpers, filesystem/syscall utilities, `LXC_STATE_DIR`.
- **Integration role:** Sidecar runtime component used by LXC process setup to mount/manage a tiny FS namespace endpoint for container proc compatibility.
- **Risks:** FUSE lifecycle/thread teardown is concurrency-sensitive; fallback path reads host `/proc/meminfo` when cgroup-derived read fails (possible info fidelity mismatch); behavior depends on FUSE version branches.
- **Study notes:** Compare FUSE2 vs FUSE3 mount/session handling and close-on-exec logic.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_fuse.h`
- **Purpose:** Declares opaque FUSE handle and lifecycle API.
- **Important symbols/config:** `typedef struct virLXCFuse virLXCFuse;`, `lxcSetupFuse`, `lxcStartFuse`, `lxcFreeFuse`.
- **Dependencies:** `virDomainDef` type from `virconftypes.h`.
- **Integration role:** Interface consumed by LXC runtime/process modules.
- **Risks:** None in header; caller must follow setup/start/free sequencing.
- **Study notes:** Opaque type keeps FUSE internals private to `.c`.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_hostdev.c`
- **Purpose:** LXC host-device preparation/reattach logic, mainly USB device reservation bookkeeping via hostdev manager.
- **Important symbols/config:** `virLXCUpdateActiveUSBHostdevs`, `virLXCPrepareHostDevices`, `virLXCDomainReAttachHostDevices`; internal `virLXCPrepareHostUSBDevices`.
- **Dependencies:** `virHostdevManager` APIs from `virhostdev.h`, domain hostdev definitions.
- **Integration role:** Called around domain start/restore/teardown to claim and release host USB devices safely.
- **Risks:** Support matrix is intentionally narrow; unsupported hostdev modes/types fail early. Capability-mode `NET` passes validation here but actual runtime support depends on other modules.
- **Study notes:** Good place to understand what LXC hostdev types are intentionally permitted before deeper attach logic in `lxc_driver.c`.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_hostdev.h`
- **Purpose:** Public interface for LXC hostdev helper routines.
- **Important symbols/config:** Declarations for update/prepare/reattach helpers.
- **Dependencies:** `lxc_conf.h`, `domain_conf.h`.
- **Integration role:** Bridges core driver/process code to hostdev helper implementation.
- **Risks:** None in header itself.
- **Study notes:** Keep in sync with hostdev support policy changes.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_monitor.c`
- **Purpose:** RPC monitor client for communication with `libvirt_lxc` controller helper; receives init/exit events and EOF notifications.
- **Important symbols/config:** `struct _virLXCMonitor`; callback bundle `virLXCMonitorCallbacks`; event dispatch table `virLXCMonitorEvents`; constructors/teardown `virLXCMonitorNew`, `virLXCMonitorClose`; object lifecycle via `virLXCMonitorDispose`.
- **Dependencies:** `virNetClient`, `virNetClientProgram`, generated dispatch/protocol headers, object locking/threading infrastructure.
- **Integration role:** Asynchronous control-plane link between daemon-side domain object and helper process monitor socket (`<socketdir>/<name>.sock`).
- **Risks:** Locking and close-callback ownership are subtle; improper callback ordering can cause reentrancy/deadlock issues (code explicitly mitigates with callback clearing and ref/unlock choreography).
- **Study notes:** Follow reference-count transitions around close callback registration and manual close path.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_monitor.h`
- **Purpose:** Declares monitor object and callback contracts.
- **Important symbols/config:** Callback typedefs (`destroy`, `eofNotify`, `exitNotify`, `initNotify`), `virLXCMonitorCallbacks` struct, `virLXCMonitorNew`, `virLXCMonitorClose`.
- **Dependencies:** Domain object types and monitor protocol enums.
- **Integration role:** API boundary for process/lifecycle code to subscribe to monitor events.
- **Risks:** Callback implementations must be thread/lock aware.
- **Study notes:** Map each callback to handlers in `lxc_monitor.c`.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_monitor_protocol.x`
- **Purpose:** XDR protocol schema for daemon↔helper monitor messages.
- **Important symbols/config:** Exit status enum (`ERROR/SHUTDOWN/REBOOT`), event message structs (`ExitEventMsg`, `InitEventMsg`), protocol constants `VIR_LXC_MONITOR_PROGRAM` and version `1`, procedure IDs for exit/init events.
- **Dependencies:** XDR code generation pipeline (`virxdrdefs.h`, generated protocol/dispatch code).
- **Integration role:** Wire-format contract consumed by `lxc_monitor.c` and helper-side monitor server.
- **Risks:** Protocol versioning compatibility; numeric program/proc IDs are contract-critical.
- **Study notes:** `skipgen` markers indicate event-only procedures, not regular RPC request handlers.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_native.c`
- **Purpose:** Imports native LXC config text (`lxc-tools` format) into libvirt `virDomainDef`.
- **Important symbols/config:** Entry `lxcParseConfigString`; network key enum mapping via `VIR_ENUM_IMPL(virLXCNetworkConfigEntry, ...)`; parsers/helpers for rootfs, `lxc.mount.entry`, network (`lxc.network.*` legacy and `lxc.net.*` modern), consoles, idmap, cgroup tunables (`memory/cpu/cpuset/blkio`), capability drops.
- **Dependencies:** `virConf` parser, domain conf/postparse framework, string/bitmap/socket helpers, container helpers (`lxcIsBasicMountLocation` etc.).
- **Integration role:** Used by driver API `connectDomainXMLFromNative` to convert external LXC configs into libvirt XML/domain model.
- **Risks:** Legacy+modern key compatibility logic is complex; strict parsing can reject partially malformed configs; network parsing has many branches and manual memory ownership paths; defaults (e.g., autogenerated UUID, default init path, minimal vCPU/memory) may not reflect original LXC intent.
- **Study notes:** Key compatibility points: `lxc.rootfs.path` vs `lxc.rootfs`, `lxc.uts.name` vs `lxc.utsname`, `lxc.idmap` vs `lxc.id_map`, `lxc.network.*` vs `lxc.net.*`.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_native.h`
- **Purpose:** Declares native-config import API and constants/types.
- **Important symbols/config:** `#define LXC_CONFIG_FORMAT "lxc-tools"`, `virLXCNetworkConfigEntry` enum, `VIR_ENUM_DECL(...)`, `lxcParseConfigString(...)`.
- **Dependencies:** Domain config and enum infrastructure headers.
- **Integration role:** Shared contract for driver/native parser interop.
- **Risks:** Enum/key list must stay aligned with parser implementation and accepted config keys.
- **Study notes:** `LXC_CONFIG_FORMAT` is the format token validated by `connectDomainXMLFromNative`.

