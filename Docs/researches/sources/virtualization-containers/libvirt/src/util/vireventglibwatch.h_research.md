# Research: sources/virtualization-containers/libvirt/src/util/vireventglibwatch.h

Source group: `group-029656-7531fa2b033f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/util/virdevmapper.c`
- **Purpose:** Linux-only helpers to detect device-mapper block devices and recursively resolve their backing targets.
- **Important symbols/config:** `CONTROL_PATH` (`/dev/mapper/control`), `/proc/devices` parsing for `"device-mapper"` major; `virDMIoctl()` buffer growth loop on `DM_BUFFER_FULL_FLAG`; recursion TTL (`32`) in `virDevMapperGetTargets()`.
- **Dependencies:** Linux `dm-ioctl` API, `stat`, `ioctl`, libvirt file/string/error helpers, GLib list/memory helpers.
- **Integration role:** Used by storage/block path resolution to unwrap DM layers into underlying `/dev/block/major:minor` paths.
- **Risks:** Silent fallbacks on unavailable DM (`-2` paths treated as non-fatal), recursion depth cap may truncate pathological chains, name/path resolution depends on `/dev/mapper` consistency.
- **Study notes:** Follow call chain `virDevMapperGetTargets -> ...Impl -> virDMIoctl`; note distinction between “not DM” (`0`) and hard failure (`-1`).

## `sources/virtualization-containers/libvirt/src/util/virdevmapper.h`
- **Purpose:** Public interface for DM target expansion and DM-device detection.
- **Important symbols/config:** `virDevMapperGetTargets(...)` is `ATTRIBUTE_MOCKABLE`; `virIsDevMapperDevice(...)` non-null arg contract.
- **Dependencies:** `internal.h`/`GSList`.
- **Integration role:** Narrow API surface consumed by storage utilities/drivers.
- **Risks:** Caller must manage `GSList` ownership.
- **Study notes:** Semantics intentionally permit success with empty targets when DM unavailable.

## `sources/virtualization-containers/libvirt/src/util/virdnsmasq.c`
- **Purpose:** Build/write/delete/reload dnsmasq host config fragments and validate dnsmasq binary version/capability.
- **Important symbols/config:** File suffixes `.hostsfile` / `.addnhosts`; minimum supported dnsmasq `2.67`; atomic-ish writes via `path.new` + `rename`; `dnsmasqCapsSetFromBuffer()` parses `"Dnsmasq version "`.
- **Dependencies:** `virSocketAddr`, `virBuffer`, `virCommand`, `virFindFileInPath`, POSIX file ops, GLib object/lifecycle utilities.
- **Integration role:** Backend utility for libvirt virtual network DHCP/DNS host entries and daemon reload flow (`SIGHUP`).
- **Risks:** In-memory arrays allow duplicate hostnames for same IP; fallback direct-write when temp file open fails weakens atomicity; parser tied to version output format.
- **Study notes:** Separate models for DHCP hosts vs addn-hosts; capability object is a `virObject` with one-time class init.

## `sources/virtualization-containers/libvirt/src/util/virdnsmasq.h`
- **Purpose:** Data model + APIs for dnsmasq context, host entry management, persistence, reload, and capability probing.
- **Important symbols/config:** `dnsmasqContext`, `dnsmasqHostsfile`, `dnsmasqAddnHostsfile`, `dnsmasqCaps`; autoptr cleanup macros.
- **Dependencies:** `virobject.h`, `virsocketaddr.h`.
- **Integration role:** Contract used by network driver code preparing dnsmasq inputs.
- **Risks:** Struct fields are exposed; misuse can bypass invariants.
- **Study notes:** `dnsmasqDhcpHostsToString()` exists for testability of hosts serialization.

## `sources/virtualization-containers/libvirt/src/util/virebtables.c`
- **Purpose:** Minimal ebtables rule management wrapper through `virFirewall`.
- **Important symbols/config:** Chain name template `libvirt_%s_FORWARD`; actions `ADD/REMOVE`; default chain policy to `DROP`.
- **Dependencies:** `virfirewall` abstraction, MAC formatter (`virMacAddrFormat`).
- **Integration role:** Network filtering helper for bridge-forward control at Ethernet layer.
- **Risks:** Assumes iptables backend can drive ebtables layer; limited rule vocabulary (accept by source MAC + iface).
- **Study notes:** `ebtablesAddForwardPolicyReject()` uses two transactions (chain setup, then policy).

## `sources/virtualization-containers/libvirt/src/util/virebtables.h`
- **Purpose:** Public API for ebtables context lifecycle and forward-allow/policy operations.
- **Important symbols/config:** opaque `ebtablesContext`; allow/remove and reject-policy calls.
- **Dependencies:** `virmacaddr.h`.
- **Integration role:** Used by higher network stack to install/remove bridge filtering rules.
- **Risks:** No explicit transaction batching at API level.
- **Study notes:** Driver string determines dedicated chain namespace.

## `sources/virtualization-containers/libvirt/src/util/virendian.h`
- **Purpose:** Fast macro helpers for reading fixed-width big-/little-endian integers from byte buffers.
- **Important symbols/config:** `virReadBufInt{16,32,64}{BE,LE}` macros.
- **Dependencies:** `internal.h` integer typedefs.
- **Integration role:** Shared low-level parsing utility for binary formats/protocol data.
- **Risks:** No bounds checks; macro argument must be side-effect free.
- **Study notes:** All casts normalize through `uint8_t` to avoid sign-extension bugs.

## `sources/virtualization-containers/libvirt/src/util/virenum.c`
- **Purpose:** Generic enum↔string conversion and tristate bool/switch helpers.
- **Important symbols/config:** `VIR_ENUM_IMPL` instantiations for `virTristateBool` and `virTristateSwitch`; absent values do not overwrite bool output.
- **Dependencies:** `virenum.h`, `STREQ`.
- **Integration role:** Common conversion layer for config parsing/formatting across drivers.
- **Risks:** `virEnumFromString()` is exact-match only; no normalization.
- **Study notes:** Simple linear scan; `-1` is the canonical “not found”.

## `sources/virtualization-containers/libvirt/src/util/virenum.h`
- **Purpose:** Enum conversion API/macros and tristate enum definitions.
- **Important symbols/config:** `VIR_ENUM_IMPL`, `VIR_ENUM_DECL`; compile-time sync asserts between tristate enums.
- **Dependencies:** `internal.h`.
- **Integration role:** Template-like infrastructure for defining enum serializers in many modules.
- **Risks:** `VIR_ENUM_IMPL` requires list length to match `lastVal` exactly.
- **Study notes:** `virReportEnumRangeError` in error API relies on enum typing discipline.

## `sources/virtualization-containers/libvirt/src/util/virerror.c`
- **Purpose:** Central error subsystem: thread-local last error, copy/save/restore, reporting, dispatch, logging integration, and error message tables.
- **Important symbols/config:** TLS `virLastErr`; global handlers `virErrorHandler/virUserData`; `virRaiseErrorInternal`; large `virErrorMsgStrings` map with `G_STATIC_ASSERT` against enum size.
- **Dependencies:** `virthread` TLS primitives, `virlog`, `virbuffer`, object locking for per-connection errors.
- **Integration role:** Core cross-module error path used by nearly all util/driver code via macros in `virerror.h`.
- **Risks:** Mix of global handler state and per-connection callbacks requires thread discipline; callers must preserve `errno` patterns correctly.
- **Study notes:** Distinguish “set error” (`virSetError`) vs “raise/log” (`virRaiseError*`); dispatch copies TLS error into connection object before callbacks.

## `sources/virtualization-containers/libvirt/src/util/virerror.h`
- **Purpose:** Public/internal error reporting interface and convenience macros.
- **Important symbols/config:** `virReportError`, `virReportSystemError`, invalid-arg macros, enum-range macro hack for compile-time type checking.
- **Dependencies:** `internal.h`, `virError` types.
- **Integration role:** Standardized callsite API to report rich, localized errors with source location.
- **Risks:** Macro varargs misuse can produce subtle compile/runtime issues.
- **Study notes:** Most helpers capture `__FILE__/__FUNCTION__/__LINE__` automatically.

## `sources/virtualization-containers/libvirt/src/util/virerrorpriv.h`
- **Purpose:** Private declaration for `virErrorMsg()` used only by `virerror.c` (and tests).
- **Important symbols/config:** include guard enforcement via `LIBVIRT_VIRERRORPRIV_H_ALLOW`.
- **Dependencies:** `virErrorNumber`.
- **Integration role:** Prevents broader linkage exposure of internals.
- **Risks:** Unauthorized include intentionally hard-fails compilation.
- **Study notes:** Good example of strict private header gating.

## `sources/virtualization-containers/libvirt/src/util/virevent.c`
- **Purpose:** Public event-loop abstraction layer delegating to registered backend implementations.
- **Important symbols/config:** static function pointers (`addHandleImpl`, timeout counterparts); one-time registration semantics (replacement ignored).
- **Dependencies:** `vireventglib` default backend, `virerror`, logging.
- **Integration role:** Glue between libvirt stream/domain event APIs and host app event loop.
- **Risks:** If event impl not registered, APIs fail/silently no-op depending on function; callbacks may outlive connection close briefly.
- **Study notes:** `virEventRegisterDefaultImpl()` initializes libvirt then registers GLib backend.

## `sources/virtualization-containers/libvirt/src/util/virevent.h`
- **Purpose:** Minimal header exposing `virEventRequireImpl()`.
- **Important symbols/config:** Requires registered add-handle and add-timeout handlers.
- **Dependencies:** `internal.h`.
- **Integration role:** Guard check for components needing event infrastructure.
- **Risks:** Limited API here; broader event API likely exposed elsewhere.
- **Study notes:** Signals config error via `VIR_ERR_CONFIG_UNSUPPORTED`.

## `sources/virtualization-containers/libvirt/src/util/vireventglib.c`
- **Purpose:** GLib-backed implementation of libvirt handle/timeout event backend.
- **Important symbols/config:** `virEventGLibHandle`/`Timeout` state structs, `eventlock`, `GPtrArray` registries, async remove via idle callbacks, `removed` flag to prevent reuse races.
- **Dependencies:** GLib main loop primitives, custom socket-watch creator (`vireventglibwatch`), `virEventRegisterImpl`.
- **Integration role:** Default runtime backend used by `virEventRegisterDefaultImpl`.
- **Risks:** Asynchronous deletion means transient stale objects; correctness depends on lock/removed discipline.
- **Study notes:** Event flag translation helpers are key (`virEventGLibEventsToCondition` and inverse).

## `sources/virtualization-containers/libvirt/src/util/vireventglib.h`
- **Purpose:** Exposes GLib backend registration and single-iteration runner.
- **Important symbols/config:** `virEventGLibRegister()`, `virEventGLibRunOnce()`.
- **Dependencies:** `internal.h` + GLib runtime through implementation.
- **Integration role:** Called by generic event layer for default backend.
- **Risks:** Caller must continuously iterate to avoid keepalive timeouts.
- **Study notes:** Registration is once-only in implementation.

## `sources/virtualization-containers/libvirt/src/util/vireventglibwatch.c`
- **Purpose:** Custom `GSource` implementations for socket/fd readiness (separate Unix and Win32 paths).
- **Important symbols/config:** Unix `virEventGLibFDSource`; Win32 `virEventGLibSocketSource` with `WSAEventSelect`; shared `virEventGLibAddSocketWatch()`.
- **Dependencies:** GLib `GSource` API, platform socket/poll APIs.
- **Integration role:** Low-level watch primitive used by `vireventglib.c` when adding handle watches.
- **Risks:** Win32 path assumes non-blocking sockets; condition handling differs by platform.
- **Study notes:** Unix path always includes `HUP|ERR` in watched events.

## `sources/virtualization-containers/libvirt/src/util/vireventglibwatch.h`
- **Purpose:** Declarations for socket watch creation/attachment helpers and callback type.
- **Important symbols/config:** `virEventGLibCreateSocketWatch`, `virEventGLibAddSocketWatch`, `virEventGLibSocketFunc`.
- **Dependencies:** GLib types via `internal.h`.
- **Integration role:** Internal API boundary between generic GLib event backend and source implementation.
- **Risks:** Mis-specified `GIOCondition` can drop desired notifications.
- **Study notes:** `virEventGLibAddSocketWatch` marked warn-unused-result.

## `sources/virtualization-containers/libvirt/src/util/vireventthread.c`
- **Purpose:** GObject wrapper that runs a dedicated `GMainLoop` in its own thread and exposes its `GMainContext`.
- **Important symbols/config:** `virEventThread` final type; startup handshake via `virEventThreadData` + `GCond`; stop/finalize joins thread safely.
- **Dependencies:** GLib object/thread/mainloop APIs, `virthread` naming helper, `virerror` reporting.
- **Integration role:** Utility for subsystems needing isolated event contexts without owning global loop.
- **Risks:** Stop/join can block until pending events drain; lifecycle must avoid double-stop races (handled by `evt->thread` checks).
- **Study notes:** `virEventThreadStart` truncates thread name to `virThreadMaxName()`.

## `sources/virtualization-containers/libvirt/src/util/vireventthread.h`
- **Purpose:** Public type/API for dedicated event-thread helper.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructors/stop/get-context functions.
- **Dependencies:** `glib-object.h`, `internal.h`.
- **Integration role:** Consumer-facing contract for creating reusable background GLib event loops.
- **Risks:** Returned context ownership remains with object; caller should not unref directly.
- **Study notes:** Typical flow is `New -> use context -> Stop -> unref object`.

## `sources/virtualization-containers/libvirt/src/util/virfcp.c`
- **Purpose:** Fibre Channel remote-port sysfs helpers.
- **Important symbols/config:** Linux sysfs base `/sys/class/fc_remote_ports`; `virFCIsCapableRport`, `virFCReadRportValue`.
- **Dependencies:** `virfile` read helpers, `virerror` for non-Linux ENOSYS reporting.
- **Integration role:** Supplies FC capability/introspection to storage-related code paths.
- **Risks:** Sysfs schema/path assumptions; newline trimming only strips first newline.
- **Study notes:** Non-Linux builds intentionally fail with explicit platform-not-supported errors.

## `sources/virtualization-containers/libvirt/src/util/virfcp.h`
- **Purpose:** Header for FC remote-port capability/value read helpers.
- **Important symbols/config:** simple bool/int API with out-param `result`.
- **Dependencies:** none beyond standard includes via consumers.
- **Integration role:** Thin contract for FC sysfs queries.
- **Risks:** Caller owns `*result` allocation lifecycle.
- **Study notes:** Keep rport/entry strings validated by caller.

## `sources/virtualization-containers/libvirt/src/util/virfdstream.c`
- **Purpose:** Core file-descriptor stream driver for libvirt streams, including blocking/nonblocking behavior, optional worker-thread I/O bridge, sparse hole support, callbacks, and UNIX socket connect helper.
- **Important symbols/config:** `virFDStreamData` lockable object; stream driver vtable (`virFDStreamDrv`); helper thread message queue (`VIR_FDSTREAM_MSG_TYPE_DATA/HOLE`); nonblocking fallback via thread for regular/block files; internal close callback hooks.
- **Dependencies:** stream/event APIs (`virEventAddHandle` etc.), thread/cond primitives, file utilities (`virFileInData`), socket/time backoff helpers, POSIX fd ops.
- **Integration role:** Backend used by stream APIs for file, PTY, block device, and UNIX socket transfer paths.
- **Risks:** Concurrency complexity (dispatch/remove/close ordering), async callback removal edge cases, sparse handling differences for block devices (explicit zero writes), platform split (`ENOSYS` on Win32).
- **Study notes:** Key paths: `virFDStreamOpenFileInternal`, `virFDStreamRead/Write`, `virFDStreamSendHole`, `virFDStreamCloseInt`; worker thread is mandatory for nonblocking regular/block I/O correctness.

## `sources/virtualization-containers/libvirt/src/util/virfdstream.h`
- **Purpose:** Public declarations for fd-stream open/connect variants and internal close callback registration.
- **Important symbols/config:** `virFDStreamOpen*`, `virFDStreamConnectUNIX`, `virFDStreamSetInternalCloseCb`.
- **Dependencies:** `internal.h` (`virStreamPtr`, `mode_t`).
- **Integration role:** Entry points used by higher stream transport/storage code.
- **Risks:** API assumes caller-provided `virStreamPtr` lifecycle/state is valid.
- **Study notes:** Internal close callback is explicitly for cases where generic callback path is already consumed by daemon stream driver.

