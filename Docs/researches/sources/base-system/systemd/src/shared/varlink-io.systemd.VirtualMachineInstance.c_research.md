# Research: sources/base-system/systemd/src/shared/varlink-io.systemd.VirtualMachineInstance.c

Source group: `group-008827-d24b43253272`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.c`
- **Purpose:** Declares the Varlink IDL for `io.systemd.Resolve` (DNS/LLMNR/mDNS resolution, service browsing, DNS config dump).
- **Important symbols/config:** Enums (`DNSProtocol`, `DNSOverTLSMode`, `ResolveSupport`, `ResolvConfMode`), rich record structs (`ResourceKey`, `ResourceRecord`, `DNSConfiguration`), methods (`ResolveHostname`, `ResolveAddress`, `ResolveService`, `ResolveRecord`, `BrowseServices`, `DumpDNSConfiguration`), and many DNS-specific errors.
- **Dependencies:** `resolve-util.h` (resolver constants/macros like `PRIVATE_*_RESOLV_CONF`) and generated Varlink symbol macros.
- **Integration role:** Serves as schema contract shared by resolver server/client code; this file is metadata, not resolver algorithm implementation.
- **Risks/study notes:** Very broad schema surface (many nullable/array fields) increases compatibility burden; comments show schema evolution (`params` retired, `llmnr` temporarily string), so versioning/backward-compat behavior is key when tracing bugs.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.h`
- **Purpose:** Exposes exported `Resolve` interface/type symbols.
- **Important symbols/config:** `vl_interface_io_systemd_Resolve` plus selected type symbols (`vl_type_DNSProtocol`, `vl_type_DNSConfiguration`, etc.).
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Header-level linkage point for components that register/consume the Resolve IDL.
- **Risks/study notes:** Only a subset of types is exported here; when adding new externally-used types, this header must stay aligned with `.c`.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Shutdown.c`
- **Purpose:** Defines Varlink control API `io.systemd.Shutdown`.
- **Important symbols/config:** Methods `PowerOff`, `Reboot`, `Halt`, `KExec`, `SoftReboot`; optional `skipInhibitors`; polkit input macro on all methods; errors `AlreadyInProgress`, `BlockedByInhibitor{who,why}`.
- **Dependencies:** `bus-polkit.h`, `varlink-io.systemd.Shutdown.h`.
- **Integration role:** IDL bridge for shutdown/reboot actions exposed over Varlink with authorization metadata.
- **Risks/study notes:** Security/UX hinges on inhibitor and polkit handling in implementation (not here); method schema is simple but high-impact operationally.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Shutdown.h`
- **Purpose:** Declares exported shutdown interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_Shutdown`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Lets other translation units reference/register the shutdown interface.
- **Risks/study notes:** Minimal, but must remain synchronized with interface name in `.c`.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.StorageProvider.c`
- **Purpose:** Defines `io.systemd.StorageProvider` IDL for acquiring/listing backend storage volumes/templates.
- **Important symbols/config:** Enums `VolumeType` (`blk/reg/dir`), `CreateMode` (`any/new/open`); methods `Acquire`, streaming `ListVolumes`, streaming `ListTemplates`; `Acquire` returns FD index + access/type metadata; polkit input in `Acquire`.
- **Dependencies:** `bus-polkit.h`, Varlink macros.
- **Integration role:** Contract for pluggable storage backends to hand out volume FDs and inventory info.
- **Risks/study notes:** FD index semantics must match ancillary FD passing; `readOnly` tri-state behavior and requested-vs-actual type handling are subtle interoperability points.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.StorageProvider.h`
- **Purpose:** Declares exported storage provider interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_StorageProvider`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Shared declaration for registration/consumption.
- **Risks/study notes:** Keep in sync if interface symbol naming changes.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Udev.c`
- **Purpose:** Defines `io.systemd.Udev` control API for `systemd-udevd`.
- **Important symbols/config:** Methods for trace toggle, children max, environment assignment, revert, start/stop exec queue, and legacy `Exit`.
- **Dependencies:** `varlink-io.systemd.Udev.h`.
- **Integration role:** Lightweight remote control surface over Varlink for udev daemon behavior.
- **Risks/study notes:** No explicit polkit metadata in this IDL; access control is likely transport/daemon-side and should be confirmed during security review.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Udev.h`
- **Purpose:** Declares exported udev interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_Udev`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Linkage declaration for interface users.
- **Risks/study notes:** Minimal header, synchronization-only risk.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Unit.c`
- **Purpose:** Massive IDL definition for `io.systemd.Unit`: unit configuration/runtime model, listing, transient creation, property updates.
- **Important symbols/config:** Large enum/struct graph spanning cgroup/exec/kill/service/socket/timer/etc; methods `List` (supports more), `StartTransient` (supports more + streaming notifications), `SetProperties`; key errors (`NoSuchUnit`, `PropertyNotSupported`, `UnitExists`, etc.).
- **Dependencies:** `varlink-idl-common.h` (shared types like `RateLimit`, `ExecCommand`, `ManagedOOMMode`, etc.), `varlink-io.systemd.Job.h`, local `...Unit.h`.
- **Integration role:** Central schema layer for high-level unit management over Varlink, mapping closely to many systemd unit-file/runtime concepts.
- **Risks/study notes:** Extremely high schema complexity and compatibility risk; many fields mirror manpage knobs, so doc/version drift is likely. The comment on `StartTransient` subset constraints is critical for client behavior. Validate field naming consistency carefully (large surface makes typo/regression easy).

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.Unit.h`
- **Purpose:** Exports `io.systemd.Unit` interface symbol plus many enum/type symbols used cross-module.
- **Important symbols/config:** `vl_interface_io_systemd_Unit` and numerous `vl_type_*` declarations (exec/cgroup/socket/service/job-related enums).
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Public declaration hub for code that needs specific unit-related Varlink symbols.
- **Risks/study notes:** Header must track `.c` exports; mismatch creates link-time or registration issues.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.UserDatabase.c`
- **Purpose:** Defines `io.systemd.UserDatabase` query API for user/group/membership records.
- **Important symbols/config:** Streaming methods `GetUserRecord`, `GetGroupRecord`, `GetMemberships`; filtering by IDs/names/ranges/fuzzy names/disposition/service; errors like `NoRecordFound`, `BadService`, `EnumerationNotSupported`.
- **Dependencies:** `varlink-io.systemd.UserDatabase.h`.
- **Integration role:** Schema for userdb-provider lookups per systemd’s user/group API model.
- **Risks/study notes:** Multiple optional filters can conflict (`ConflictingRecordFound`, `NonMatchingRecordFound`); clients should handle multi-record streaming and incomplete-record flag semantics.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.UserDatabase.h`
- **Purpose:** Declares exported user database interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_UserDatabase`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Interface declaration for userdb-related components.
- **Risks/study notes:** Minimal.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.VirtualMachineInstance.c`
- **Purpose:** Declares empty placeholder interface `io.systemd.VirtualMachineInstance`.
- **Important symbols/config:** Interface exists with no methods/types yet.
- **Dependencies:** `varlink-io.systemd.VirtualMachineInstance.h`.
- **Integration role:** Reserved namespace for VM-specific controls (future extension point).
- **Risks/study notes:** Clients must not assume functionality; only capability presence.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.VirtualMachineInstance.h`
- **Purpose:** Declares exported VM instance interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_VirtualMachineInstance`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Placeholder header for future VM control API integration.
- **Risks/study notes:** None beyond future compatibility planning.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.oom.Prekill.c`
- **Purpose:** Defines pre-kill notification hook interface `io.systemd.oom.Prekill`.
- **Important symbols/config:** Method `Notify(cgroup)`; comment notes hook path `/run/systemd/oomd.prekill.hook/`.
- **Dependencies:** `varlink-io.systemd.oom.Prekill.h`.
- **Integration role:** One-way notification channel from `oomd` before cgroup kill.
- **Risks/study notes:** Semantics are intentionally narrow; consumers must treat notification timing/race windows carefully.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.oom.Prekill.h`
- **Purpose:** Declares exported prekill interface symbol.
- **Important symbols/config:** `vl_interface_io_systemd_oom_Prekill`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Shared declaration for prekill hook users.
- **Risks/study notes:** Minimal.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.oom.c`
- **Purpose:** Defines `io.systemd.oom` service schema used by `oomd` to report managed cgroups.
- **Important symbols/config:** `ControlGroup` struct (`mode`, `path`, `property`, optional `limit/duration/rules`), method `ReportManagedOOMCGroups(cgroups[])`.
- **Dependencies:** `varlink-idl-common.h` (`ManagedOOMMode`), local header.
- **Integration role:** Coordination contract between `oomd` and service manager (with opposite client/server roles vs `io.systemd.ManagedOOM`).
- **Risks/study notes:** Cross-interface role inversion is easy to misunderstand when debugging; track directionality explicitly.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.oom.h`
- **Purpose:** Exports OOM interface and `ControlGroup` type symbol.
- **Important symbols/config:** `vl_type_ControlGroup`, `vl_interface_io_systemd_oom`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Needed by producers/consumers of `io.systemd.oom`.
- **Risks/study notes:** Keep shared type symbol exported if external modules parse that object.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.service.c`
- **Purpose:** Defines `io.systemd.service` interface and provides generic implementations for some methods.
- **Important symbols/config:** Methods `Ping`, `Reload` (polkit input), `SetLogLevel(level)`, `GetEnvironment`; error `InconsistentEnvironment`. Implementations: dispatch validation, peer UID authorization (`root` or same uid), `log_set_max_level`, environment export with UTF-8 + `KEY=VALUE` validation.
- **Dependencies:** `bus-polkit.h`, JSON dispatch utilities, env/string/log helpers, `sd-varlink` APIs.
- **Integration role:** Reusable baseline service-control endpoint for systemd services.
- **Risks/study notes:** Environment exposure is sensitive (access checks are essential); malformed environment triggers explicit varlink error rather than partial data.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.service.h`
- **Purpose:** Declares service interface symbol and helper method function prototypes.
- **Important symbols/config:** `vl_interface_io_systemd_service`; `varlink_method_ping`, `varlink_method_set_log_level`, `varlink_method_get_environment`.
- **Dependencies:** `sd-varlink.h`, `sd-varlink-idl.h`.
- **Integration role:** Allows daemon code to bind shared method implementations.
- **Risks/study notes:** ABI/signature consistency required between declaration and callers.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.sysext.c`
- **Purpose:** Defines `io.systemd.sysext` API for extension image merge/unmerge/refresh/list operations.
- **Important symbols/config:** Enums `ImageClass` (`sysext/confext`) and `ImageType` (`directory/subvolume/raw/block/mstack`); methods `Merge`, `Unmerge`, `Refresh`, streaming `List`; errors `NoImagesFound`, `AlreadyMerged{hierarchy}`; polkit metadata on mutating/list operations.
- **Dependencies:** `bus-polkit.h`, local header.
- **Integration role:** Varlink control surface for system/system config extension lifecycle.
- **Risks/study notes:** `List` is `REQUIRES_MORE`, so clients must iterate streams correctly; class/type filtering semantics matter for tooling.

## FILE: `sources/base-system/systemd/src/shared/varlink-io.systemd.sysext.h`
- **Purpose:** Exports sysext interface symbol and image type symbol.
- **Important symbols/config:** `vl_type_ImageType`, `vl_interface_io_systemd_sysext`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Integration role:** Shared declaration for sysext clients/servers.
- **Risks/study notes:** Header exports only `ImageType` (not `ImageClass`), so consumers needing class symbol likely rely on internal linkage.

## FILE: `sources/base-system/systemd/src/shared/varlink-serialize.c`
- **Purpose:** Implements serialization/deserialization of `sd_varlink_server` socket state for restart/state transfer.
- **Important symbols/config:** `varlink_server_serialize()` writes `socket-address` + FD index entries; `varlink_server_deserialize_one()` parses one entry and reattaches event source; `varlink_server_contains_socket()` checks unix-address equivalence.
- **Dependencies:** FD passing/restore helpers (`fdset`, `deserialize_fd`), socket address comparators, varlink internal server/socket structures, logging.
- **Integration role:** Infrastructure utility allowing varlink server sockets to persist across manager serialization flows.
- **Risks/study notes:** Deserialization is format-strict and fd-dependent; any mismatch in serialized line format or missing FDSet entries causes hard failure. Address compare errors are logged and ignored, which may hide duplicate-detection issues.

## FILE: `sources/base-system/systemd/src/shared/varlink-serialize.h`
- **Purpose:** Declares varlink server serialization helper APIs.
- **Important symbols/config:** Prototypes for `varlink_server_serialize`, `varlink_server_deserialize_one`, `varlink_server_contains_socket`.
- **Dependencies:** `shared-forward.h` (forward decls for `sd_varlink_server`, `FDSet`).
- **Integration role:** Public interface for modules performing state save/restore.
- **Risks/study notes:** Caller must provide valid `FILE*`/`FDSet*` lifetimes and consistent naming prefix behavior across serialize/deserialize paths.

