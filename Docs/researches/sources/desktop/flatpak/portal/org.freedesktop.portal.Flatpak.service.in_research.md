# Research: sources/desktop/flatpak/portal/org.freedesktop.portal.Flatpak.service.in

Source group: `group-009704-d57949f96714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/portal/flatpak-portal-app-info.c`
- **Purpose:** Resolves caller identity/app metadata for D-Bus invocations by inspecting sender credentials (`ProcessID`) and reading `/proc/$pid/root/.flatpak-info`; caches per unique bus name.
- **Important symbols/config:** `app_infos` cache (`GHashTable` + `G_LOCK`), `flatpak_invocation_lookup_app_info()`, `parse_app_id_from_fileinfo()`, `flatpak_connection_track_name_owners()`; host processes are represented by metadata key `Application/name = ""`.
- **Dependencies:** GLib/GIO D-Bus APIs, `libglnx` fd/path helpers, Flatpak metadata key constants (`flatpak-metadata-private.h`).
- **Integration role:** Called from authorization/method handlers to attach trusted app-info to invocation objects; cache invalidation tied to `NameOwnerChanged` to avoid stale sender-to-process mapping.
- **Risks:** Reliance on `/proc` and process liveness race; parse/mmap failures deny request; subtle lifetime/ownership correctness around `GKeyFile` refs is critical.
- **Study notes:** Security stance is fail-closed for unexpected errors; host-vs-sandbox distinction is encoded via empty app id rather than `NULL`.

## `sources/desktop/flatpak/portal/flatpak-portal-app-info.h`
- **Purpose:** Public interface for app-info lookup and sender tracking.
- **Important symbols:** `flatpak_invocation_lookup_app_info()`, `flatpak_connection_track_name_owners()`.
- **Dependencies:** Includes `flatpak-metadata-private.h` for metadata constants/types used by callers.
- **Integration role:** Shared contract used by portal main service for per-invocation authorization context.
- **Risks:** Returned `GKeyFile*` ownership/ref semantics must be respected by all users.

## `sources/desktop/flatpak/portal/flatpak-portal.c`
- **Purpose:** Main Flatpak portal daemon implementing D-Bus API (`org.freedesktop.portal.Flatpak`) for spawn, signaling, and self-update monitoring.
- **Important symbols/config:**  
  - Service lifecycle: `main()`, `on_bus_acquired()`, idle shutdown (`IDLE_TIMEOUT_SECS`, `schedule_idle_callback()`), name ownership handling.  
  - Spawn path: `handle_spawn()`, `child_setup_func()`, fd remap (`FdMapEntry`), env propagation via sealed memfd, sandbox flags (`FlatpakSpawnFlags`, `FlatpakSpawnSandboxFlags`).  
  - Process tracking: `client_pid_data_hash`, `child_watch_died()`, `handle_spawn_signal()`, optional `SpawnStarted` via instance-id pipe and child PID probing.  
  - Update monitors: `UpdateMonitorData`, monitor registry with locking, periodic polling (`opt_poll_timeout`, `opt_poll_when_metered`), update permission flow via PermissionStore + Access portal, out-of-process updater (`--update` child mode, socket protocol).
- **Dependencies:** GLib/GIO, D-Bus generated bindings (`flatpak-portal-dbus`, `flatpak-permission-dbus`), Flatpak internal libs (`FlatpakInstance`, `FlatpakInstallation`, `FlatpakTransaction`, dirs/context), `libglnx`, xdg-desktop-portal backend discovery (`portal-impl`).
- **Integration role:** Central orchestrator connecting D-Bus clients, runtime metadata, sandbox policy, and Flatpak transaction engine while keeping long/complex update logic out-of-process.
- **Risks:** High complexity and concurrency (global hash tables + locks + worker threads); fd mapping/validation bugs can become security or reliability issues; many race windows (bus name churn, process exit, monitor close during emit); behavior differs based on bubblewrap privilege mode and network metering.
- **Study notes:** Read in slices: authorization/app-info flow, spawn command construction, fd safety checks (`validate_opath_fd()`), update monitor threading model, and child update IPC framing `(uuuuss)`.

## `sources/desktop/flatpak/portal/flatpak-portal.h`
- **Purpose:** Protocol constants and flag definitions for Flatpak portal API semantics.
- **Important symbols/config:** Bus/object/interface names; `FlatpakSpawnFlags`, `FlatpakSpawnSandboxFlags`, `FlatpakSpawnSupportFlags`; aggregate masks `FLATPAK_SPAWN_FLAGS_ALL` and `FLATPAK_SPAWN_SANDBOX_FLAGS_ALL`.
- **Dependencies:** Consumed by daemon and generated/interface-adjacent code.
- **Integration role:** Shared contract ensuring flag validation and feature negotiation (`supports`) are consistent.
- **Risks:** Any flag mismatch vs XML D-Bus API or client expectations breaks compatibility.

## `sources/desktop/flatpak/portal/flatpak-portal.service.in`
- **Purpose:** Systemd user unit template for D-Bus-activated portal service.
- **Important symbols/config:** `BusName=org.freedesktop.portal.Flatpak`, `ExecStart=@libexecdir@/flatpak-portal`, `Type=dbus`, `PartOf=graphical-session.target`.
- **Dependencies:** Installed via Meson `configure_file`, tied to libexec path substitution.
- **Integration role:** Enables managed lifecycle under user session systemd.
- **Risks:** Misconfigured `@libexecdir@` or unit install path prevents activation.

## `sources/desktop/flatpak/portal/meson.build`
- **Purpose:** Build/install definition for portal daemon, generated D-Bus bindings, and service files.
- **Important symbols/config:** `gnome.gdbus_codegen()` for PermissionStore and Flatpak portal XML, executable sources list, dependency set (threads, glib/json, libflatpak/common, libglnx, libostree), install destinations (`libexecdir`, `systemduserunitdir`, D-Bus service dir).
- **Dependencies:** Meson + GNOME module; XML interfaces under `../data`.
- **Integration role:** Connects codegen artifacts to final binary and activation units.
- **Risks:** XML/API drift or missing dependency versions can silently alter ABI behavior.

## `sources/desktop/flatpak/portal/org.freedesktop.portal.Flatpak.service.in`
- **Purpose:** D-Bus service activation file template.
- **Important symbols/config:** `Name=org.freedesktop.portal.Flatpak`, `Exec=@libexecdir@/flatpak-portal@extraargs@`, `SystemdService=flatpak-portal.service`.
- **Dependencies:** Installed by Meson; coordinates with systemd unit.
- **Integration role:** Fallback/direct bus activation metadata and systemd handoff link.
- **Risks:** `@extraargs@` and path substitution errors can break startup or alter runtime behavior unexpectedly.

## `sources/desktop/flatpak/portal/portal-impl.c`
- **Purpose:** Discovers and selects xdg-desktop-portal backend implementations from `.portal` files.
- **Important symbols/config:** `PortalImplementation`, global `implementations` list, `register_portal()`, `load_installed_portals()`, `find_portal_implementation()`; directory from `XDG_DESKTOP_PORTAL_DIR` or default `DATADIR/.../portals`.
- **Dependencies:** GLib keyfile and GIO file enumeration; relies on `.portal` schema keys (`DBusName`, `Interfaces`, `UseIn`).
- **Integration role:** Used by portal update permission flow to locate `org.freedesktop.impl.portal.Access` backend.
- **Risks:** No backend means permission dialogs unavailable; selection is first-match by current desktop then fallback, so ordering/file naming can influence behavior.
- **Study notes:** Validation is strict for bus/interface naming; `priority` exists in struct but not currently used in selection logic.

## `sources/desktop/flatpak/portal/portal-impl.h`
- **Purpose:** Header for portal backend discovery/selection API.
- **Important symbols:** `PortalImplementation` fields (`source`, `dbus_name`, `interfaces`, `use_in`, `priority`), `load_installed_portals()`, `find_portal_implementation()`.
- **Dependencies:** GLib types; implemented in `portal-impl.c`.
- **Integration role:** Minimal interface consumed by portal daemon where backend capability lookup is required.
- **Risks:** `priority` being exposed but unused can mislead maintainers about selection semantics.

