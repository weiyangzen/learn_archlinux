# Research: sources/desktop/glib/docs/reference/gio/migrating-gnome-vfs.md

Source group: `group-009740-df66c003b1a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/docs/reference/gio/migrating-gconf.md`
- **Purpose:** Migration guide from GConf to GSettings, covering API mapping, schema/data conversion, and build-system integration.
- **Important symbols/configuration:** `Gio.Settings`, `g_settings_*` APIs, `Gio.Settings::changed`, delayed apply via `g_settings_delay/apply/revert`, `gsettings-schema-convert`, `glib-compile-schemas`, `gsettings-data-convert`, `GSETTINGS_BACKEND`, `XDG_DATA_DIRS`, `--allow-any-name`.
- **Dependencies:** GLib/GIO settings stack, optional GConf backend and migration utility (requires GConf `>= 2.31.1`), Meson (`gnome.post_install`) or Autotools (`GLIB_GSETTINGS`, `@GSETTINGS_RULES@`), gettext for localized defaults.
- **Integration role:** Core transition playbook for apps/desktops moving settings storage and runtime access from legacy GConf to modern GSettings/dconf.
- **Risks:** Partial migration can desync shared desktop settings; schema conversion edge cases (GVariant type/default quoting); invalid translated defaults can cause runtime failures; key naming constraints can break compatibility; data converter has limited type support and no value transforms.
- **Study notes:** Prioritize schema correctness and naming normalization early; treat GConf backend as temporary only; understand relocatable schemas and conversion keyfiles before migrating user data.

## FILE: `sources/desktop/glib/docs/reference/gio/migrating-gdbus.md`
- **Purpose:** Migration guide from `dbus-glib` to `GDBus`, including conceptual differences, API mapping, name ownership, proxy usage, and `gdbus-codegen`.
- **Important symbols/configuration:** `GDBusConnection`, `GDBusProxy`, `GDBusMethodInvocation`, `g_bus_own_name()`, `g_bus_watch_name()`, `g_dbus_proxy_*`, `g_dbus_connection_register_object()`, `gdbus-codegen`, `GDBusObjectManager(Server/Client)`.
- **Dependencies:** GIO D-Bus stack and GVariant type system; introspection XML for generated code/docs.
- **Integration role:** Canonical path for modernizing D-Bus services/clients and adopting object-manager/properties patterns missing in `dbus-glib`.
- **Risks:** Async name ownership requires main-loop discipline; exporting objects after claiming name can create race conditions; migration from GObject-typed args to GVariant needs careful type handling.
- **Study notes:** Use generated proxies/skeletons instead of manual proxy code when possible; memorize bus-acquired vs name-acquired lifecycle ordering.

## FILE: `sources/desktop/glib/docs/reference/gio/migrating-gnome-vfs.md`
- **Purpose:** Migration notes from GnomeVFS to GIO, with concept mapping and behavior changes (especially trash handling).
- **Important symbols/configuration:** `Gio.File`, streams, `Gio.FileMonitor`, `Gio.VolumeMonitor`, `Gio.Cancellable`, `trash://`, trash metadata (`trash::orig-path`, `trash::deletion-date`), `Gio.Task`.
- **Dependencies:** GIO + GVfs for `trash://` implementation and monitoring semantics.
- **Integration role:** Helps replace old URI/file transfer/monitor APIs with GIO primitives and async task model.
- **Risks:** Trash location semantics changed (`$HOME/.Trash` to `$XDG_DATA_HOME/Trash`); MIME monitor equivalent is absent, so old use cases may lose dynamic association monitoring.
- **Study notes:** Replace monolithic transfer logic (`gnome_vfs_xfer_uri_list`) with explicit async workflows; monitor `trash://` directly rather than scanning per-trash directories.

## FILE: `sources/desktop/glib/docs/reference/gio/migrating-posix.md`
- **Purpose:** Quick mapping from POSIX filesystem/process I/O concepts to GIO abstractions.
- **Important symbols/configuration:** `Gio.File`, `Gio.FileInfo`, stream classes, `Gio.FileEnumerator`, `GUnixMountPoint`, `GUnixMountEntry`; build requires `gio-2.0` plus `gio-unix-2.0`.
- **Dependencies:** Core GIO and Unix-specific GIO layer (`GioUnix-2.0`).
- **Integration role:** Entry-point reference for replacing raw fd/path/stat patterns with object-based, cross-platform-ish APIs.
- **Risks:** Missing `gio-unix-2.0` in build causes unresolved Unix mount symbols; over-assuming one-to-one POSIX parity can lead to design mismatches.
- **Study notes:** Treat this as a glossary; use it with deeper docs for semantics (sync/async behavior, error domains, cancellation).

## FILE: `sources/desktop/glib/docs/reference/gio/networking.md`
- **Purpose:** Explain `<gio/gnetworking.h>` as a portability wrapper for low-level networking headers and init requirements.
- **Important symbols/configuration:** include `<gio/gnetworking.h>`, call `setsockopt()` on `Gio.Socket`, `Gio.networking_init`, `_GNU_SOURCE` ordering constraints.
- **Dependencies:** Platform socket stacks (Unix sockets vs WinSock differences) and GLib initialization timing.
- **Integration role:** Bridge layer when mixing GIO socket objects with native socket APIs.
- **Risks:** Cross-platform error-handling differences (WinSock vs Unix); defining `_GNU_SOURCE` too late silently hides needed symbols.
- **Study notes:** Use this header when touching native socket options to avoid ad-hoc ifdef portability issues.

## FILE: `sources/desktop/glib/docs/reference/gio/overview.md`
- **Purpose:** High-level architecture and operational guide for GIO: VFS model, streams, settings, networking, D-Bus, async patterns, security, environment controls, extension points.
- **Important symbols/configuration:** major interfaces/classes (`Gio.File`, streams, `Gio.Settings`, `Gio.DBus*`, monitors), async `_async/_finish` pattern, `Gio.Task`, env vars (`GIO_USE_VFS`, `GSETTINGS_BACKEND`, `G_DBUS_DEBUG`, etc.), extension-point constants (`G_*_EXTENSION_POINT_NAME`).
- **Dependencies:** GLib main context model, GVfs modules/daemons, optional backends (dconf, glib-networking, portal/NetworkManager/udisks integrations), pkg-config (`gio-2.0`, optionally `gio-unix-2.0`).
- **Integration role:** Foundational orientation doc linking API design goals, runtime behavior, deployment env, and plugin/backends architecture.
- **Risks:** Sync I/O in UI/main loop causes freezes; privileged programs can be exposed via unsanitized env/module loading; debug env vars in production can alter behavior; backend variability can change runtime semantics.
- **Study notes:** Internalize thread-default main context + async callback model; treat environment variables as part of runtime contract; security section is critical for SUID/pkexec helpers.

## FILE: `sources/desktop/glib/docs/reference/gio/pollable-utils.md`
- **Purpose:** Index of helper utilities for implementing pollable input/output streams.
- **Important symbols/configuration:** `g_pollable_source_new`, `g_pollable_source_new_full`, `g_pollable_stream_read`, `g_pollable_stream_write`, `g_pollable_stream_write_all`.
- **Dependencies:** `Gio.PollableInputStream` and `Gio.PollableOutputStream` implementations.
- **Integration role:** Convenience layer to reduce boilerplate when wiring poll-based stream readiness and non-blocking transfer helpers.
- **Risks:** Minimal doc context here; misuse likely if underlying pollable contract/backpressure semantics are not understood from API refs.
- **Study notes:** Use this page as a symbol map; cross-read individual API docs before implementing custom pollable streams.

## FILE: `sources/desktop/glib/docs/reference/gio/tls-overview.md`
- **Purpose:** Overview of TLS/DTLS support in GIO and common client/server setup patterns.
- **Important symbols/configuration:** `Gio.TlsConnection`, `Gio.DtlsConnection`, `Gio.TlsClientConnection`, `Gio.TlsServerConnection`, `Gio.SocketClient:tls`, `Gio.SocketClient:tls-validation-flags`, `Gio.TlsConnection::accept-certificate`.
- **Dependencies:** GIO stream/socket abstractions plus a TLS backend implementation.
- **Integration role:** Conceptual entry point for secure transport integration in GIO-based networking code.
- **Risks:** Default validation rejects invalid/self-signed certs unless explicitly configured; server-side auto-wrapping is not available like client-side `SocketClient`.
- **Study notes:** For advanced certificate UX/pinning, manually construct client TLS connection and handle certificate acceptance signals.

## FILE: `sources/desktop/glib/docs/reference/gio/unix-mounts.md`
- **Purpose:** Unix-specific mount discovery/monitoring API overview.
- **Important symbols/configuration:** `<gio/gunixmounts.h>`, `GioUnix.MountEntry`, `GioUnix.MountPoint`, `GioUnix.MountMonitor`, query helpers (`mounts_get`, `mount_at`, `mount_for`, change-since APIs), classifier helpers (`is_system_fs_type`, etc.).
- **Dependencies:** Unix-only GIO package/namespace (`gio-unix-2.0.pc`, `GioUnix-2.0`).
- **Integration role:** Supplies mount-table and mount-point introspection not covered by generic cross-platform abstractions.
- **Risks:** Non-portable by design; accidental use in cross-platform modules can create build/runtime portability gaps.
- **Study notes:** Pair with `migrating-posix.md` when replacing direct `fstab/mtab` parsing with library APIs.

