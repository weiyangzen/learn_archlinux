# Research: sources/virtualization-containers/libvirt/src/util/virnetdevvportprofile.h

Source group: `group-029661-c0bd5c99cd82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/util/virnetdevvportprofile.c`
- **Purpose:** Implements virtual port profile lifecycle logic: compare/copy/validate/merge profile structs and perform runtime associate/disassociate operations (802.1Qbg / 802.1Qbh) via netlink.
- **Important symbols/config:** `VIR_ENUM_IMPL(virNetDevVPort...)`, `virNetDevVPortProfileCheckComplete`, `virNetDevVPortProfileCheckNoExtras`, `virNetDevVPortProfileMerge3`; `WITH_LIBNL` gates operational code; constants `STATUS_POLL_TIMEOUT_USEC`, `LLDPAD_PID_FILE`.
- **Dependencies:** `virnetlink`, `virnetdev`, UUID/MAC helpers, libnl attributes (`IFLA_*`, `PORT_REQUEST_*`), lldpad PID lookup for user-space netlink target.
- **Integration role:** Used by higher-level NIC/macvtap setup to enforce XML/profile correctness, combine interface/network/portgroup profile data, then program switch profile state during create/migrate/destroy flows.
- **Risks:** Complex type-specific field rules are easy to regress; polling/timeout path returns `-2` and may leave partial external state; behavior differs kernel vs lldpad target; error paths rely on netlink payload shape.
- **Study notes:** Build a field matrix by profile type (`managerID/typeID/typeIDVersion/instanceID/profileID/interfaceID`) and map which operations generate UUIDs automatically.

### `sources/virtualization-containers/libvirt/src/util/virnetdevvportprofile.h`
- **Purpose:** Declares virtual port profile types, operation enums, profile struct layout, and public APIs for validation/merge and association/disassociation.
- **Important symbols/config:** `virNetDevVPortProfileType`, `virNetDevVPortProfileOp`, `struct _virNetDevVPortProfile`, `LIBVIRT_IFLA_VF_PORT_PROFILE_MAX`.
- **Dependencies:** `viruuid.h`, `virmacaddr.h`, enum helpers.
- **Integration role:** Contract shared by XML/network code and runtime netlink code.
- **Risks:** Struct packs multiple profile schemas into one object; callers must obey type-specific valid/extra rules.
- **Study notes:** API requires `linkdev` non-null (`ATTRIBUTE_NONNULL(4)`), even when some operations conceptually use `ifname`.

### `sources/virtualization-containers/libvirt/src/util/virnetlink.c`
- **Purpose:** Central netlink utility layer: send/receive commands, dump interfaces, create/delete links, bridge VLAN filter ops, neighbor dumps, and event service/client dispatch.
- **Important symbols/config:** `virNetlinkStartup` placeholder handle workaround, `virNetlinkCommand`, `virNetlinkTalk`, `virNetlinkDumpLink`, event server state `server[MAX_LINKS]`, macros `NETLINK_MSG_*`, timeout `NETLINK_ACK_TIMEOUT_S`.
- **Dependencies:** libnl, Linux rtnetlink semantics, `virEvent*`, mutex/thread primitives, `virnetdev`.
- **Integration role:** Shared transport used by networking subsystems (including vport profile code) and async event listeners in daemon flows.
- **Risks:** Global service state plus per-protocol locks must be used carefully; malformed-message checks are strict and can surface kernel/userspace incompatibilities; non-libnl build stubs change runtime behavior to unsupported.
- **Study notes:** Distinguish “transport failure” vs “NLMSG_ERROR with errno” handling paths; fallback callback triggers only on `EOPNOTSUPP`.

### `sources/virtualization-containers/libvirt/src/util/virnetlink.h`
- **Purpose:** Public API for netlink command/dump/link/event operations.
- **Important symbols/config:** `virNetlinkNewLinkData`, `virNetlinkTalkFallback`, event callback typedefs, `WITH_LIBNL` conditional forward declarations/autoptr cleanup.
- **Dependencies:** libnl headers when enabled, `virmacaddr`.
- **Integration role:** Stable interface consumed by util and driver layers without exposing libnl internals everywhere.
- **Risks:** ABI/semantic differences under `WITH_LIBNL` vs stubs require callers to handle unsupported paths.
- **Study notes:** Event APIs are protocol-scoped (`unsigned int protocol`) and expect explicit lifecycle start/stop.

### `sources/virtualization-containers/libvirt/src/util/virnodesuspend.c`
- **Purpose:** Host suspend orchestration with wake timer setup and asynchronous suspend command execution.
- **Important symbols/config:** `SUSPEND_DELAY`, `MIN_TIME_REQ_FOR_SUSPEND`, cached `nodeSuspendTargetMask`, mutex-protected `aboutToSuspend`; `virNodeSuspend`, `virNodeSuspendGetTargetMask`.
- **Dependencies:** `virsystemd` capability checks, optional pm-utils (`WITH_PM_UTILS`), `virCommand` for `rtcwake` and `pm-*` commands, threading.
- **Integration role:** Backend utility for node power-management APIs.
- **Risks:** Capability mask is cached (stale if host support changes during process lifetime); asynchronous “best effort” response before actual suspend; assumes availability of external binaries.
- **Study notes:** Fallback order is systemd first, then pm-utils, then “unsupported”.

### `sources/virtualization-containers/libvirt/src/util/virnodesuspend.h`
- **Purpose:** Minimal API surface for host suspend and supported-target discovery.
- **Important symbols/config:** `virNodeSuspend`, `virNodeSuspendGetTargetMask`.
- **Dependencies:** `internal.h` types/macros.
- **Integration role:** Used by drivers exposing node suspend operations.
- **Risks:** Header does not expose target enum directly; callers must use shared constants from broader headers.
- **Study notes:** Keep in mind `duration` minimum enforced in implementation (60s).

### `sources/virtualization-containers/libvirt/src/util/virnuma.c`
- **Purpose:** NUMA utility layer: placement advice, memory policy setup, node/cpu topology queries, distance queries, and hugepage/page-pool introspection/modification.
- **Important symbols/config:** `WITH_NUMACTL`, `WITH_NUMAD`, `__linux__` gates; `NUMA_MAX_N_CPUS`; sysfs prefixes for hugepages; key APIs `virNumaSetupMemoryPolicy`, `virNumaGetPages`, `virNumaSetPagePoolSize`, nodeset<->cpuset converters.
- **Dependencies:** libnuma APIs, `numad` command, sysfs files under `/sys/devices/system/node` and `/sys/kernel/mm/hugepages`, bitmap/file/string helpers.
- **Integration role:** Core support for domain NUMA tuning, host capability reporting, memory backing management.
- **Risks:** Platform/compile-time feature matrix is complex; privileged writes to `nr_hugepages`; edge behavior differs for nonexistent nodes (`-2` in some paths); parsing sysfs text must remain strict.
- **Study notes:** Regular page accounting intentionally subtracts hugepage reservations to compensate Linux meminfo behavior.

### `sources/virtualization-containers/libvirt/src/util/virnuma.h`
- **Purpose:** Public NUMA helper declarations for tuning, topology, and page/hugepage operations.
- **Important symbols/config:** `ATTRIBUTE_MOCKABLE` on several functions; conversion helpers `virNumaCPUSetToNodeset` / `virNumaNodesetToCPUset`.
- **Dependencies:** `virbitmap`.
- **Integration role:** Common interface for drivers, capabilities code, and tests (mockable hooks).
- **Risks:** Caller must understand mixed return conventions (`-1` vs specialized values in implementation).
- **Study notes:** `virNumaGetPages` requires non-null `npages` (`ATTRIBUTE_NONNULL(5)`).

### `sources/virtualization-containers/libvirt/src/util/virnvme.c`
- **Purpose:** Manages NVMe namespace objects and lists; derives PCI detach/reattach worklists from namespace usage.
- **Important symbols/config:** `virNVMeDevice` (PCI address + namespace + managed + used-by metadata), `virNVMeDeviceList` (lockable object), list ops (`Add/Del/Lookup`) and conversion helpers (`CreateDetachList`, `CreateReAttachList`).
- **Dependencies:** `virpci` device/list APIs, `virobject` lockable class framework, allocation/logging/error helpers.
- **Integration role:** Bridges NVMe namespace-level hostdev tracking to PCI-level bind/unbind operations (vfio-managed flows).
- **Risks:** Locking is caller-managed (easy misuse); reattach logic depends on active-list correctness; duplicate “used by” set without prior clear can leak replaced strings.
- **Study notes:** Detach list deduplicates by PCI address; reattach only when exactly one remaining namespace uses that controller.

### `sources/virtualization-containers/libvirt/src/util/virnvme.h`
- **Purpose:** Declares NVMe device/list APIs and ownership/cleanup patterns.
- **Important symbols/config:** Locking contract comment, autoptr cleanup for `virNVMeDeviceList`/`virNVMeDevice`, detach/reattach list creation APIs.
- **Dependencies:** `virpci.h`.
- **Integration role:** Interface for hostdev and driver code managing NVMe passthrough lifecycle.
- **Risks:** API exposes mutable list objects without internal automatic locking.
- **Study notes:** `virNVMeDeviceList` is designed for multi-call critical sections guarded by caller-held lock.

### `sources/virtualization-containers/libvirt/src/util/virobject.c`
- **Purpose:** Implements libvirt’s core reference-counted object/class system atop GObject, including lockable and RW-lockable object variants.
- **Important symbols/config:** `virClass`, `virClassNew`, `virObjectNew/Ref/Unref`, `virObjectIsClass`, lock helpers (`virObjectLock`, `virObjectRWLock*`, guard APIs), debug refcount probes.
- **Dependencies:** GLib type/object system, libvirt threading primitives (`virMutex`, `virRWLock`), tracing/probe hooks.
- **Integration role:** Foundational infrastructure used across util/drivers for lifecycle and synchronization patterns (e.g., NVMe list object).
- **Risks:** Type misuse is treated mostly as programming error (warnings, potential null-handling assumptions); dual refcount visibility (GObject + debug counter) can confuse debugging if interpreted as authoritative runtime truth.
- **Study notes:** Dispose chain runs class-local dispose then parent disposes during finalize traversal.

### `sources/virtualization-containers/libvirt/src/util/virobject.h`
- **Purpose:** Public object/class API and macros for defining libvirt object classes and lock-guard scopes.
- **Important symbols/config:** `VIR_CLASS_NEW`, `virClassForObject*`, `virObjectLockGuard`, `VIR_WITH_OBJECT_LOCK_GUARD`.
- **Dependencies:** `glib-object.h`, `virthread.h`.
- **Integration role:** Header contract for creating derived object types and using standardized locking/refcount APIs.
- **Risks:** Correct struct layout is mandatory (`parent` at offset 0 enforced by macro assert); incorrect class ancestry for lockable objects fails at runtime.
- **Study notes:** Guard macros support early return/break/continue safely while unlocking automatically.

