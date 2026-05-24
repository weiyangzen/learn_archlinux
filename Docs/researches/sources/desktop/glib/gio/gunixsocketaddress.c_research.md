# Research: sources/desktop/glib/gio/gunixsocketaddress.c

Source group: `group-009780-72cf6a8655f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gunixmounts.c`
- Purpose: Unix mount/mount-point backend for GIO; parses live mounts (`mtab`/`mountinfo`/platform APIs), parses static mount points (`fstab` variants), exposes query helpers, and emits change notifications via `GUnixMountMonitor`.
- Important symbols/config: `GUnixMountEntry`, `GUnixMountPoint`, `GUnixMountMonitor`; `_g_get_unix_mounts()`, `_g_get_unix_mount_points()` platform-specific implementations under heavy `#ifdef`; system filtering via `g_unix_is_system_fs_type()`, `g_unix_is_system_device_path()`, `g_unix_is_mount_path_system_internal()`.
- Dependencies: libc mount APIs (`mntent`, `mnttab`, `getfsstat/getvfsstat`, AIX/QNX branches), optional `libmount`, `GFileMonitor`, `GIOChannel`, `GContextSpecificGroup`, `gthemedicon`, `glocalfile`.
- Integration role: foundational data source for Unix volume/mount monitor stack (`gunixvolumemonitor`, `gunixmount`, `gunixvolume`) and UI-facing heuristics (displayability, icon/name guessing).
- Risks: platform complexity and divergent behavior across branches; mntent branch deduplicates repeated device paths (can hide bind/subvolume semantics); `/proc` timestamp reliability needs active monitor; polling fallback path emits `MOUNTPOINTS_CHANGED` from mount-diff poller (looks suspicious for mount-entry changes).
- Study notes: 2.84 API migration adds `*_entry_*` names while retaining deprecated wrappers; root-path handling is key for bind mounts/btrfs and differs by parser capabilities.

## `sources/desktop/glib/gio/gunixmounts.h`
- Purpose: public API surface for Unix mount entries/points and mount monitor.
- Important symbols/config: boxed types (`G_TYPE_UNIX_MOUNT_ENTRY`, `G_TYPE_UNIX_MOUNT_POINT`), monitor type (`GUnixMountMonitor`), getters/compare/copy/free, change-detection APIs, system-internal classifiers.
- Dependencies: `gio/gio.h`, `stdint.h`, GLib availability/deprecation macros.
- Integration role: contract used by internal Unix monitor code and external consumers (apps, file managers, tests).
- Risks: large deprecated-to-new API overlap (2.84) can cause mixed usage patterns.
- Study notes: prefer `g_unix_mount_entry_*` APIs over deprecated `g_unix_mount_*` names.

## `sources/desktop/glib/gio/gunixoutputstream.c`
- Purpose: `GOutputStream` implementation over a Unix FD, with poll-based cancellable writes and pollable/nonblocking integration.
- Important symbols/config: properties `fd` and `close-fd`; interfaces `GPollableOutputStream` and `GFileDescriptorBased`; `g_unix_output_stream_write()`, `writev_fn`, `pollable_writev_nonblocking`; `G_OUTPUT_VECTOR_IS_IOVEC` ABI check.
- Dependencies: `write(2)`, `writev(2)`, `close(2)`, `g_poll`, `GCancellable` pollfd helpers, unix fd `GSource` helpers.
- Integration role: used wherever GIO needs FD-backed output streams compatible with sync, async, and pollable APIs.
- Risks: `close()` may block; sync write loops wait indefinitely without timeout; callers must handle short writes from `writev`.
- Study notes: async behavior is split: pollable path for pollable FDs, thread fallback handled by higher-level stream async machinery.

## `sources/desktop/glib/gio/gunixoutputstream.h`
- Purpose: public declaration for `GUnixOutputStream`.
- Important symbols/config: type macros, `g_unix_output_stream_new()`, `set/get_close_fd()`, `get_fd()`, autoptr cleanup.
- Dependencies: `gio/gio.h`.
- Integration role: user-facing entry for wrapping raw Unix FDs into GIO streams.
- Risks: ownership semantics of `close-fd` are critical to avoid double-close or leaks.
- Study notes: interface is intentionally small; implementation details stay private.

## `sources/desktop/glib/gio/gunixsocketaddress.c`
- Purpose: `GSocketAddress` implementation for AF_UNIX/local sockets, including path, abstract, abstract-padded, and anonymous variants.
- Important symbols/config: `GUnixSocketAddressPrivate` (`path`, `path_len`, `address_type`); properties `path`, `path-as-array`, deprecated `abstract`, `address-type`; `to_native()` serialization and native-size calculation.
- Dependencies: `sockaddr_un` via `gnetworking.h`; optional Win32 AF_UNIX shim include; `GSocketConnectable` stringification.
- Integration role: address object used by `GSocket` APIs for local IPC endpoints.
- Risks: input paths are clipped to `UNIX_PATH_MAX-1`; abstract support check is compile-time Linux-only (`TRUE` only on `__linux__`); embedded NUL handling requires `path_len`-aware callers.
- Study notes: `to_string` escapes non-printable bytes, which is useful for debugging abstract names.

## `sources/desktop/glib/gio/gunixsocketaddress.h`
- Purpose: public API for Unix socket address construction and inspection.
- Important symbols/config: constructors (`new`, `new_with_type`, deprecated `new_abstract`), accessors (`get_path`, `get_path_len`, `get_address_type`, deprecated `get_is_abstract`), capability probe.
- Dependencies: `gio/gio.h`.
- Integration role: stable API boundary for local-socket address handling.
- Risks: deprecated APIs still available can hide address-type nuance (abstract vs abstract-padded).
- Study notes: prefer `g_unix_socket_address_new_with_type()` for explicit wire compatibility.

## `sources/desktop/glib/gio/gunixvolume.c`
- Purpose: Unix backend implementation of `GVolume` over mount-point data.
- Important symbols/config: `_g_unix_volume_new()` filters (user-mountable or `/vol/`, excludes loopback); identifier derivation (`NFS_MOUNT`, `LABEL`, `UUID`, `UNIX_DEVICE`); async mount/eject via subprocess helper `eject_mount_do()`.
- Dependencies: `gunixmounts`, internal `gunixmount`, `GTask`, `GSubprocess`, `GVolumeMonitor` signaling.
- Integration role: runtime `GVolume` objects managed by `GUnixVolumeMonitor`, linked/unlinked to `GUnixMount`.
- Risks: shell command dependency (`mount`, `eject`) and environment sensitivity; `mount_operation` argument is ignored; error path in `eject_mount_done()` appears to free an error after transferring ownership to `g_task_return_error()` (potential double-free).
- Study notes: volume-mount linkage updates emit both object `"changed"` and monitor `"volume-changed"` signals.

## `sources/desktop/glib/gio/gunixvolume.h`
- Purpose: internal/private declarations for Unix `GVolume` implementation.
- Important symbols/config: `_g_unix_volume_new`, mount association helpers, disconnect helper.
- Dependencies: internal Unix monitor/mount headers and `gunixmounts`.
- Integration role: glue API between `gunixvolumemonitor` and `gunixmount`.
- Risks: private header tightly couples internal modules.
- Study notes: not part of stable public API.

## `sources/desktop/glib/gio/gunixvolumemonitor.c`
- Purpose: Unix `GNativeVolumeMonitor` backend; tracks mount-point and mount snapshots, diffs them, and emits add/remove/change events.
- Important symbols/config: `_g_unix_volume_monitor_update()`, `update_volumes()`, `update_mounts()`, `diff_sorted_lists()`, mount-path lookup helpers.
- Dependencies: `GUnixMountMonitor` signals (`mounts-changed`, `mountpoints-changed`), `gunixmounts` data APIs, internal `GUnixVolume`/`GUnixMount`.
- Integration role: concrete system backend that feeds standard `GVolumeMonitor` lists and events on Unix.
- Risks: reconciliation keyed mainly by mount path (ambiguous for bind/subvolume edge cases); linear searches in lookup helpers can scale poorly with many mounts.
- Study notes: update order is intentional (volumes first, then mounts) so mounts can attach to already-created volumes.

## `sources/desktop/glib/gio/gunixvolumemonitor.h`
- Purpose: internal type/API declarations for Unix volume monitor backend.
- Important symbols/config: constructor, lookup-by-mount-path, explicit update trigger.
- Dependencies: `gnativevolumemonitor.h` and internal forward declarations.
- Integration role: shared internal interface for unix monitor, mount, and volume modules.
- Risks: private API surface, no compatibility guarantees.
- Study notes: exposes only minimal control points needed by sibling modules.

## `sources/desktop/glib/gio/gvfs.c`
- Purpose: core `GVfs` base implementation plus singleton selection and per-process URI-scheme extension registry.
- Important symbols/config: `GVfsPrivate` (`additional_schemes`, cached `supported_schemes`); built-in `"resource"` scheme registration; singleton getters `g_vfs_get_default()` and `g_vfs_get_local()`.
- Dependencies: `glocalvfs`, GIO module loading (`_g_io_module_get_default`), global `GRWLock` for scheme registry, `GFile` factory callbacks.
- Integration role: entry point for path/URI/parse-name to `GFile` resolution and backend routing.
- Risks: additional scheme callbacks are app-local and must be nonblocking/non-reentrant by contract; supported-scheme cache invalidation depends on register/unregister paths.
- Study notes: setuid context forces local VFS (security hardening behavior).

## `sources/desktop/glib/gio/gvfs.h`
- Purpose: public class/interface contract for VFS implementations and URI-scheme registration extension.
- Important symbols/config: `GVfsClass` virtuals (`get_file_for_*`, `parse_name`, scheme list); extension point `G_VFS_EXTENSION_POINT_NAME`; `GVfsFileLookupFunc`.
- Dependencies: `giotypes.h`, GObject type system macros.
- Integration role: abstraction boundary for local and remote VFS backends and custom per-process URI schemes.
- Risks: implementers must preserve virtual-method semantics and memory ownership.
- Study notes: includes private-reserved vfunc slots for ABI evolution.

## `sources/desktop/glib/gio/gvolume.c`
- Purpose: concrete wrappers/default behavior for the `GVolume` interface (signals, vfunc dispatch, async helper behavior).
- Important symbols/config: signals `changed`/`removed`; wrappers for mount/eject and “with_operation” variants; identifier and metadata getters.
- Dependencies: `GTask`/`GAsyncResult`, `GMount`, `GIcon`, i18n errors.
- Integration role: common call surface used by apps; backend implementations (e.g., Unix volume) provide interface methods.
- Risks: behavior correctness depends on backend vfunc implementations; deprecated eject APIs still routed for compatibility.
- Study notes: `g_volume_get_symbolic_icon()` has fallback icon when backend lacks symbolic icon vfunc.

## `sources/desktop/glib/gio/gvolume.h`
- Purpose: public `GVolume` interface definition and identifier constants.
- Important symbols/config: identifier-kind constants (`UNIX_DEVICE`, `LABEL`, `UUID`, `NFS_MOUNT`, `CLASS`, deprecated `HAL_UDI`); `GVolumeIface` vfunc table; async mount/eject API.
- Dependencies: `giotypes.h`, interface macros.
- Integration role: stable contract for all volume backends and consumers.
- Risks: implementers must honor async and signaling expectations (including mount-operation interaction semantics).
- Study notes: `G_VOLUME_IDENTIFIER_KIND_CLASS` supports UI grouping semantics (`device`, `network`, `loop`).

## `sources/desktop/glib/gio/gvolumemonitor.c`
- Purpose: base `GVolumeMonitor` class defining lifecycle and global signals for volume/mount/drive events, plus list/query dispatch wrappers.
- Important symbols/config: signal set (`volume-*`, `mount-*`, `drive-*`, pre-unmount, button signals); methods to fetch drives/volumes/mounts and lookup by UUID.
- Dependencies: `GVolume`, `GMount`, `GDrive`, backend subclasses implementing class methods.
- Integration role: observer hub consumed by apps/file managers; concrete monitors (like Unix monitor) emit into this API.
- Risks: class itself has minimal policy; event quality/timing is backend-dependent; intended for main-thread/main-loop usage.
- Study notes: docs explicitly note it is not thread-default-context aware.

