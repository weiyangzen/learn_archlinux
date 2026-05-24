# Research: sources/desktop/xdg-desktop-portal/document-portal/org.freedesktop.impl.portal.PermissionStore.service.in

Source group: `group-017752-3cadfcee3007`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal/document-portal/document-enums.h`
- **Purpose:** Defines bitflag enums for document permissions and add/expose behaviors.
- **Important symbols/configuration:** `DocumentPermissionFlags` (`READ`, `WRITE`, `GRANT_PERMISSIONS`, `DELETE`, `ALL`); `DocumentAddFullFlags` (`REUSE_EXISTING`, `PERSISTENT`, `AS_NEEDED_BY_APP`, `DIRECTORY`, `FLAGS_ALL`).
- **Dependencies:** GLib C linkage macros (`G_BEGIN_DECLS`/`G_END_DECLS`).
- **Integration role:** Shared contract used by portal API handlers, store logic, and FUSE policy checks.
- **Risks:** Bitmask bounds must stay aligned with parser/validator logic; changing flag bits is ABI-sensitive.
- **Study notes:** Track where `*_FLAGS_ALL` is used for input validation to understand strictness.

### `sources/desktop/xdg-desktop-portal/document-portal/document-portal-fuse.c`
- **Purpose:** Implements the document portal’s FUSE filesystem (lookup/open/read/write/xattr/rename/etc.) with dynamic permission enforcement.
- **Important symbols/configuration:** Domain/inode model (`XdpDomain`, `XdpInode`, `XdpPhysicalInode`), domain types (`ROOT`, `BY_APP`, `APP`, `DOCUMENT`), FUSE ops table `xdp_fuse_oper`, mountpoint under runtime dir `/doc`, virtual dir perms (`0500`/`0700`), xattr `user.document-portal.host-path`.
- **Dependencies:** `libfuse3` low-level API, GLib threading/containers, `document-store` permission helpers, `xdp-utils`, POSIX FS syscalls.
- **Integration role:** Runtime bridge from permission DB state to filesystem view; receives invalidation from portal changes (`xdp_fuse_invalidate_doc_app`), used by document lookup/re-exposure logic.
- **Risks:** Complex locking/refcount interactions (`domain_inodes`, `all_inodes`, `physical_inodes`, tempfiles) could cause races/leaks/UAF if modified incorrectly; TOCTOU is mitigated with O_PATH and inode identity checks but remains subtle; high FD pressure due to inode pinning is explicitly worked around via invalidation queue.
- **Study notes:** Read in order: inode ownership comments -> domain/inode lifecycle -> lookup/create/rename temp-file paths -> invalidation paths -> init/teardown thread flow.

### `sources/desktop/xdg-desktop-portal/document-portal/document-portal-fuse.h`
- **Purpose:** Public interface for FUSE subsystem used by document portal core.
- **Important symbols/configuration:** `xdp_fuse_init/exit/get_mountpoint`, `xdp_fuse_invalidate_doc_app`, inode reverse-lookup `xdp_fuse_lookup_id_for_inode`.
- **Dependencies:** GLib, `permission-db` types.
- **Integration role:** Boundary between DBus portal logic and FUSE implementation.
- **Risks:** API assumes caller ordering/locking discipline (not encoded in types).
- **Study notes:** Cross-reference callers in `document-portal.c` and `file-transfer.c`.

### `sources/desktop/xdg-desktop-portal/document-portal/document-portal.c`
- **Purpose:** Main `xdg-document-portal` daemon: DBus API for document export, permission management, metadata lookup, and FUSE startup/lifecycle.
- **Important symbols/configuration:** Table name `"documents"`, global DB lock, methods `Add/AddFull/AddNamed*`, `Grant/Revoke/Delete`, `Lookup/Info/List/GetHostPaths`, fd validation (`validate_fd`), document creation (`do_create_doc`), reuse checks on fuse device (`verify_existing_document`).
- **Dependencies:** GLib/GIO DBus, app-info registry, permission DB/store proxies, FUSE module, file-transfer module.
- **Integration role:** Orchestrates policy decisions and persistence, then triggers FUSE cache invalidation for consistency.
- **Risks:** Security-sensitive path/fd validation and permission checks are spread across many method handlers; subtle behavior in reuse/write escalation prevention and `as-needed-by-app` fallback logic (flatpak/snap probing).
- **Study notes:** Follow method flow: DBus handler -> app identity resolution -> fd/path validation -> DB mutation -> permission-store sync -> FUSE invalidation.

### `sources/desktop/xdg-desktop-portal/document-portal/document-portal.h`
- **Purpose:** Internal header for portal core shared APIs.
- **Important symbols/configuration:** `ValidateFdType` enum; `validate_fd`; `document_add_full`.
- **Dependencies:** `document-enums.h`, app-info types, GLib/GIO.
- **Integration role:** Connects DBus handlers and file-transfer logic to shared validation/expose pipeline.
- **Risks:** Function contracts are security-critical; misuse can bypass parent-directory/inode assumptions.
- **Study notes:** Treat this as the core API boundary for export operations.

### `sources/desktop/xdg-desktop-portal/document-portal/document-store.c`
- **Purpose:** Utility layer over `PermissionDbEntry` for permission parsing and document metadata extraction.
- **Important symbols/configuration:** Permission string mapping (`read/write/grant-permissions/delete`), `document_entry_get_*` accessors (path/dev/inode/flags/handle), entry constructor variant shape `(^ayttu@ay)`.
- **Dependencies:** GLib variants, permission DB, app-info.
- **Integration role:** Canonical encoding/decoding used by portal core and FUSE permission checks.
- **Risks:** Variant schema changes must be backward-compatible; old entries may lack handle field.
- **Study notes:** Understand this file before touching DB serialization format.

### `sources/desktop/xdg-desktop-portal/document-portal/document-store.h`
- **Purpose:** Declarations for document-store helpers and entry flags.
- **Important symbols/configuration:** `DOCUMENT_ENTRY_FLAG_UNIQUE`, `TRANSIENT`, `DIRECTORY`; permission and entry accessor APIs.
- **Dependencies:** `permission-db.h`, app-info, utils.
- **Integration role:** Shared constants/contracts across portal core + FUSE.
- **Risks:** Flag semantics are relied on in both persistence and filesystem behavior.
- **Study notes:** Keep flags in sync with creation/reuse logic in `document-portal.c`.

### `sources/desktop/xdg-desktop-portal/document-portal/file-transfer.c`
- **Purpose:** Implements FileTransfer DBus API for staged cross-app file export/retrieval.
- **Important symbols/configuration:** `FileTransfer` object (`writable`, `autostop`, owner sender), transfer map keyed by random token, methods `StartTransfer/AddFiles/RetrieveFiles/StopTransfer`.
- **Dependencies:** DBus skeleton, app-info registry, `validate_fd`, `document_add_full`, FUSE mountpoint utility.
- **Integration role:** Higher-level workflow over document portal export, especially multi-file transfer between peers.
- **Risks:** Sender-based authorization is central; transfer cleanup on peer death runs async/threaded and must avoid stale entries; writable transfers enforce fd writability.
- **Study notes:** Retrieval path bifurcates: host target gets raw paths; sandboxed target gets portal paths (or passthrough for `as-needed` empty IDs).

### `sources/desktop/xdg-desktop-portal/document-portal/file-transfer.h`
- **Purpose:** Public API for creating file-transfer DBus interface and cleanup hook.
- **Important symbols/configuration:** `file_transfer_create`, `stop_file_transfers_for_sender`.
- **Dependencies:** GIO.
- **Integration role:** Used by document portal daemon during bus setup and peer disconnect handling.
- **Risks:** Minimal; lifecycle coupling to DBus skeleton ownership.
- **Study notes:** See call sites in `document-portal.c`.

### `sources/desktop/xdg-desktop-portal/document-portal/meson.build`
- **Purpose:** Build/install wiring for `xdg-document-portal` and `xdg-permission-store`.
- **Important symbols/configuration:** DBus codegen for Documents/FileTransfer/PermissionStore XML, executable source lists, deps (`fuse3_dep`, `gvdb_dep`), service/unit file configuration installs.
- **Dependencies:** Meson `gnome.gdbus_codegen`, shared source groups (`xdp_utils_sources`, `sd_escape_sources`).
- **Integration role:** Defines generated bindings and deployment artifacts consumed at runtime.
- **Risks:** Missing deps/codegen mismatch breaks ABI/runtime DBus compatibility.
- **Study notes:** Useful map of module boundaries and generated files.

### `sources/desktop/xdg-desktop-portal/document-portal/org.freedesktop.impl.portal.PermissionStore.service.in`
- **Purpose:** DBus activation file for permission store.
- **Important symbols/configuration:** Bus name `org.freedesktop.impl.portal.PermissionStore`; exec `xdg-permission-store`; linked systemd service.
- **Dependencies:** DBus session activation.
- **Integration role:** Ensures permission backend auto-starts when requested.
- **Risks:** Wrong paths/names prevent portal persistence operations.
- **Study notes:** Pair with systemd unit template.

### `sources/desktop/xdg-desktop-portal/document-portal/org.freedesktop.portal.Documents.service.in`
- **Purpose:** DBus activation file for documents portal.
- **Important symbols/configuration:** Bus name `org.freedesktop.portal.Documents`; exec `xdg-document-portal`; `AssumedAppArmorLabel=unconfined`.
- **Dependencies:** DBus activation environment.
- **Integration role:** Entry point for document portal API.
- **Risks:** AppArmor label assumption may matter in confined environments.
- **Study notes:** Activation semantics complement `xdg-document-portal.service.in`.

### `sources/desktop/xdg-desktop-portal/document-portal/permission-db.c`
- **Purpose:** Core permission database engine (in-memory overlay + GVDB persistence + app/id reverse indexes).
- **Important symbols/configuration:** `PermissionDb` object fields for base tables and update overlays, `permission_db_set_entry`, listing/filtering APIs, serialization (`permission_db_update`), async save pipeline.
- **Dependencies:** GVDB builder/reader, GLib object/initable/async I/O, optional NFS-safe load path.
- **Integration role:** Shared persistence backend for both document portal and permission-store service.
- **Risks:** Overlay consistency between `main_updates` and app addition/removal sets is critical; serialization order/sorted assumptions affect deterministic behavior; NFS mmap avoidance is explicit for SIGBUS safety.
- **Study notes:** Understand update model (base gvdb + delta hash tables) before altering write paths.

### `sources/desktop/xdg-desktop-portal/document-portal/permission-db.h`
- **Purpose:** API/type declarations for permission DB and entry manipulation.
- **Important symbols/configuration:** `PermissionDb`, `PermissionDbEntry`, list/lookup/filter/set/save APIs, entry permission mutation APIs.
- **Dependencies:** GIO/GLib.
- **Integration role:** Shared contract across portal daemon and permission-store daemon.
- **Risks:** Public surface is wide; behavior assumptions (ownership/transfer/full) are partly comment-based.
- **Study notes:** Match transfer annotations in comments when auditing allocations.

### `sources/desktop/xdg-desktop-portal/document-portal/permission-store.c`
- **Purpose:** Main for standalone permission-store daemon that exports DBus interface implementation.
- **Important symbols/configuration:** Bus ownership `org.freedesktop.impl.portal.PermissionStore`, option parsing (`--verbose`, `--replace`, `--version`), `xdg_permission_store_start`.
- **Dependencies:** GLib/GIO DBus, generated permission-store DBus code.
- **Integration role:** Separate process responsible for authoritative permission table writes/queries.
- **Risks:** Name loss exits process; no complex recovery.
- **Study notes:** Thin wrapper; real logic lives in `xdg-permission-store.c`.

### `sources/desktop/xdg-desktop-portal/document-portal/xdg-document-portal.service.in`
- **Purpose:** Systemd user unit for document portal daemon.
- **Important symbols/configuration:** `BusName=org.freedesktop.portal.Documents`, `Type=dbus`, session slice membership.
- **Dependencies:** systemd user session + dbus.service ordering.
- **Integration role:** Starts daemon under user session with DBus name binding.
- **Risks:** Unit ordering/name mismatch can delay or fail activation.
- **Study notes:** Complements DBus `.service` activation file.

### `sources/desktop/xdg-desktop-portal/document-portal/xdg-permission-store.c`
- **Purpose:** Implements PermissionStore DBus service behavior (list/lookup/set/delete permission records with change signals and async write coalescing).
- **Important symbols/configuration:** `Table` struct per DB table name, lazy `lookup_table`, write batching (`outstanding_writes/current_writes`, `start_writeout`), change emitters (`emit_changed`, `emit_deleted`), handlers for set/set-permission/set-value/delete/get-permission.
- **Dependencies:** `PermissionDb`, generated DBus skeleton, GLib async tasks/signals.
- **Integration role:** Persistence service used by document portal to store/share permission state.
- **Risks:** No explicit global lock; assumes DBus serialized handler context; write queue correctness is central to avoid lost acknowledgements.
- **Study notes:** Follow mutation handlers to understand when DBus reply is deferred until disk write finishes.

### `sources/desktop/xdg-desktop-portal/document-portal/xdg-permission-store.h`
- **Purpose:** Declaration for starting permission-store DBus export.
- **Important symbols/configuration:** `xdg_permission_store_start`.
- **Dependencies:** GIO.
- **Integration role:** Called by `permission-store.c` on bus acquisition.
- **Risks:** Minimal.
- **Study notes:** Thin interface only.

### `sources/desktop/xdg-desktop-portal/document-portal/xdg-permission-store.service.in`
- **Purpose:** Systemd user unit for permission-store daemon.
- **Important symbols/configuration:** `BusName=org.freedesktop.impl.portal.PermissionStore`, `Type=dbus`, session slice.
- **Dependencies:** systemd/dbus user services.
- **Integration role:** Ensures permission backend is available for document portal and others.
- **Risks:** Misconfiguration breaks permission persistence service discovery.
- **Study notes:** Mirrors document-portal unit pattern.

