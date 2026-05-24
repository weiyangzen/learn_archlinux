# Research: sources/gaming/wine/dlls/mountmgr.sys/Makefile.in

Source group: `group-019037-ed52d83ffb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mountmgr.sys/Makefile.in`
- **Purpose**: Build recipe for Wine’s `mountmgr.sys` with a paired Unix-side helper library (`mountmgr.so`).
- **Important configuration**:
  - `MODULE = mountmgr.sys` (NT driver-facing binary).
  - `UNIXLIB = mountmgr.so` (host integration side used through Wine Unix calls).
  - `IMPORTS = uuid advapi32 ntoskrnl`, `DELAYIMPORTS = user32`.
  - `UNIX_CFLAGS` includes DBus/HAL flags; `UNIX_LIBS` includes macOS frameworks (`DiskArbitration`, `SystemConfiguration`, `CoreServices`, `Security`), indicating cross-platform host integration.
  - `EXTRADLLFLAGS = -Wl,--subsystem,native` marks native subsystem behavior.
- **Dependencies**: Core Wine kernel/driver layers plus optional DBus and macOS framework linkage.
- **Integration role**: Defines the split architecture (Windows-driver façade + Unix backend glue) used by all listed source files.
- **Risks**: Build-time feature variance can silently disable runtime capabilities (DBus/macOS features via missing flags/libs).
- **Study notes**: Read this first to understand which source files are expected to provide Unix-call entrypoints and which platform paths are compiled.

## `sources/gaming/wine/dlls/mountmgr.sys/cred.c`
- **Purpose**: macOS credential and symbol-file support for mount manager IOCTL extensions.
- **Important symbols**:
  - `query_symbol_file()`: macOS Spotlight query by GUID for dSYM lookup.
  - Credential ops: `read_credential()`, `write_credential()`, `delete_credential()`, `enumerate_credentials()`.
  - Internal helpers: `find_credential()`, `fill_credential()`, `search_credentials()`, string conversion/check helpers.
- **Dependencies**:
  - `__APPLE__` path uses CoreFoundation/CoreServices + Security Keychain APIs.
  - Uses Wine conversions (`ntdll_umbstowcs`, `ntdll_wcstoumbs`) and mountmgr structs (`mountmgr_credential*`).
- **Integration role**:
  - Called through `MOUNTMGR_CALL()` dispatch from IOCTL handlers in `mountmgr.c`.
  - Provides host-backed credential storage semantics to Windows-facing clients.
- **Risks**:
  - Time conversion uses `mktime()` on parsed UTC-ish strings (`...Z`), potential timezone skew.
  - Keychain enumeration is linear search; behavior depends on attribute availability/permissions.
  - Non-Apple builds return `STATUS_NOT_SUPPORTED`, so feature parity differs by OS.
- **Study notes**: Track offset/size validation carefully; these routines are serialization boundaries for user buffers.

## `sources/gaming/wine/dlls/mountmgr.sys/dbus.c`
- **Purpose**: Linux/Unix DBus integration for dynamic storage discovery (UDisks/UDisks2) and DHCP option retrieval via NetworkManager.
- **Important symbols**:
  - Dynamic DBus loader: `load_dbus_functions()` with function-pointer table.
  - Device discovery: `run_dbus_loop()`, `udisks*_add_device(s)`, `udisks_filter()`, `queue_device_op(...)`.
  - DHCP path: `dhcp_request()` and request helpers (`device_by_iface_request`, `dhcp4_config_*`).
  - UUID parser: `parse_uuid()` handles standard GUID strings and FAT-style serials.
- **Dependencies**:
  - Conditional on `SONAME_LIBDBUS_1`.
  - Uses DBus system bus, UDisks/UDisks2 object models, and NetworkManager DHCP4 properties.
- **Integration role**:
  - Feeds async device operations into mount manager core via APC queue.
  - Services DHCP IOCTL requests for mountmgr through Unix-call bridge.
- **Risks**:
  - Heavy dependence on DBus schemas/properties; distro/version differences may break parsing.
  - Loop runs blocking dispatch; separate private connection is used for DHCP to reduce cross-thread contention.
  - Many “best effort” branches log warnings but continue, which may hide partial failures.
- **Study notes**: UDisks and UDisks2 codepaths are distinct; review both signal handling and initial enumeration flow.

## `sources/gaming/wine/dlls/mountmgr.sys/device.c`
- **Purpose**: Core in-memory model and lifecycle management for volumes, DOS drives, disk devices, and port devices.
- **Important symbols/configuration**:
  - Core structs: `disk_device`, `volume`, `dos_drive`.
  - Global lists: `drives_list`, `volumes_list`; synchronization via `device_section`.
  - Device APIs: `add_volume/remove_volume`, `add_dos_device/remove_dos_device`, `query_unix_drive`.
  - Filesystem probing: FAT/ISO9660/UDF detection, label/serial extraction, audio CD serial logic.
  - Driver entrypoints: `harddisk_driver_entry`, `serial_driver_entry`, `parallel_driver_entry`.
- **Dependencies**:
  - Wine kernel APIs (`IoCreateDevice`, IRP handlers, IOCTL dispatch).
  - Unix helper calls via `MOUNTMGR_CALL` for symlinks, volume stats, file reads, device checks.
  - Windows registry integration (`HKLM\Software\Wine\Drives`, SCSI devicemap keys).
- **Integration role**:
  - Central state manager used by mountmgr IOCTL layer and host event loops.
  - Bridges host devices to Windows-visible device objects/mount points.
- **Risks**:
  - Complex reference/lifecycle handling (`grab_volume/release_volume`, UDI ownership) is error-prone.
  - Many IOCTL/property responses are partial/faked; app compatibility edge cases likely.
  - FS identification heuristics and legacy serial algorithms can mis-detect uncommon media.
- **Study notes**: Understand `set_volume_info()` and add/remove flows first; they are the nexus of mount-point, label, GUID, and serial updates.

## `sources/gaming/wine/dlls/mountmgr.sys/diskarb.c`
- **Purpose**: macOS Disk Arbitration-based device discovery and macOS DHCP option retrieval.
- **Important symbols**:
  - Run loop: `run_diskarbitration_loop()`.
  - Event callbacks: `appeared_callback`, `changed_callback`, `disappeared_callback`.
  - DHCP path (macOS): `dhcp_request()`, `find_service_id()`, `map_option()`.
- **Dependencies**:
  - `__APPLE__` with DiskArbitration + SystemConfiguration frameworks.
  - Optional SCSI identity via `DKIOCSCSIIDENTIFY`.
- **Integration role**:
  - Queues ADD/REMOVE device ops into mountmgr core, parallel to DBus path on non-mac platforms.
  - Serves DHCP IOCTL data on macOS.
- **Risks**:
  - Filtering by “browsable” and mount path may skip valid but nonstandard volumes.
  - Uses framework keys/semantics that can shift across macOS versions.
  - Non-Apple/non-DBus fallback for DHCP can be unsupported.
- **Study notes**: Compare event payload mapping (`DAMediaKind`, removable flag, UUID) against `device.c` expectations.

## `sources/gaming/wine/dlls/mountmgr.sys/mountmgr.c`
- **Purpose**: Main mount manager driver implementation, IOCTL dispatcher, mount-point tracking, and event-thread setup.
- **Important symbols**:
  - `DriverEntry()` initializes Unix bridge, device objects, registry keys, child drivers, worker threads.
  - IOCTL dispatch: `mountmgr_ioctl()`.
  - Mount-point management: `add_mount_point`, `add_dosdev_mount_point`, `add_volume_mount_point`, `delete_mount_point`, `set_mount_point_id`.
  - Async handlers: `query_dhcp_request_params`, `query_symbol_file_callback`, APC `device_op`.
- **Dependencies**:
  - Depends on `device.c` for drive/volume ops.
  - Depends on `unixlib.c` exports through `MOUNTMGR_CALL`.
  - Uses threadpool and APC mechanisms for async host interactions.
- **Integration role**:
  - Windows-visible control plane for all mountmgr features (drives, shell folders, DHCP, credentials, symbol lookup).
- **Risks**:
  - Large IOCTL surface with manual offset/size validation; boundary mistakes are high-impact.
  - Async completion paths (`STATUS_PENDING`) require strict IRP completion discipline.
  - Mount-point ID persistence uses volatile registry key behavior in this implementation context.
- **Study notes**: Start with `mountmgr_ioctl()` switch to map user-facing control codes to backend logic.

## `sources/gaming/wine/dlls/mountmgr.sys/mountmgr.h`
- **Purpose**: Private shared header defining cross-file contracts for mountmgr device logic.
- **Important symbols**:
  - `enum device_type`, `enum scsi_device_type`, `struct scsi_info`.
  - Extern declarations for volume/drive APIs and mount-point APIs.
  - Includes `WINE_MOUNTMGR_EXTENSIONS` and DDK headers for IOCTL/driver structures.
- **Dependencies**: Core Wine/NT headers, storage/SCSI/CDROM DDK headers.
- **Integration role**: Interface boundary between `mountmgr.c`, `device.c`, and Unix bridge headers.
- **Risks**: Enum/value drift would break assumptions across DBus/DiskArb discovery and device creation paths.
- **Study notes**: Keep this open while reading C files; it defines shared semantic vocabulary (types and function contracts).

## `sources/gaming/wine/dlls/mountmgr.sys/unixlib.c`
- **Purpose**: Unix-side implementation of exported mountmgr Unix-call functions, including run-loop orchestration and filesystem/port helpers.
- **Important symbols**:
  - Dispatch table: `__wine_unix_call_funcs[]` aligned with `enum mountmgr_funcs`.
  - Event plumbing: `queue_device_op()`, `run_loop()`, `dequeue_device_op()`.
  - Core helpers: `add_drive`, symlink get/set, `get_volume_size_info`, `read_volume_file`, `match_unixdev`.
  - Platform utilities: port detection, shell folder link management, errno→NTSTATUS mapping.
- **Dependencies**:
  - POSIX FS/syscall APIs, optional `statfs/statvfs`, macOS CoreFoundation free-space query path.
  - Calls into `run_diskarbitration_loop()` and `run_dbus_loop()`.
- **Integration role**:
  - Backend execution engine for `MOUNTMGR_CALL(...)` from NT-side code.
  - Supplies host data and device events to the Windows-driver-facing logic.
- **Risks**:
  - Path/symlink logic depends on `WINEPREFIX`/`HOME` and host filesystem semantics.
  - Error mapping collapses unknown errno to `STATUS_UNSUCCESSFUL`, potentially obscuring diagnostics.
  - APFS-specific free-space workaround changes availability reporting behavior on macOS.
- **Study notes**: Validate table order against `unixlib.h` enum; mismatch would misroute all Unix calls.

## `sources/gaming/wine/dlls/mountmgr.sys/unixlib.h`
- **Purpose**: Shared ABI definitions for NT↔Unix mountmgr call interface.
- **Important symbols**:
  - IPC parameter structs (`run_loop_params`, `device_info`, `add_drive_params`, `get_volume_size_info_params`, etc.).
  - Function index enum `mountmgr_funcs` and macro `MOUNTMGR_CALL(func, params)`.
  - External declarations for Unix-side feature functions (`dhcp_request`, credential ops, symbol query).
- **Dependencies**: `mountmgr.h` and Wine unixlib mechanism.
- **Integration role**:
  - Canonical contract for marshaled calls and callback payloads.
  - Connects mountmgr IOCTL/business logic to platform implementations.
- **Risks**:
  - Struct layout/field-size assumptions are ABI-sensitive; changes require coordinated updates.
  - `device_info.str_buffer[1024]` bounds imply truncation risk for long strings.
- **Study notes**: Treat as protocol definition; review alongside `unixlib.c` dispatch table and all `MOUNTMGR_CALL` callsites.

