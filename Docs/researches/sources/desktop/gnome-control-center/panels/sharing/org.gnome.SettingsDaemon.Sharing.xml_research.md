# Research: sources/desktop/gnome-control-center/panels/sharing/org.gnome.SettingsDaemon.Sharing.xml

Source group: `group-010091-2bdc112a7186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/sharing/cc-media-sharing.c`
- **Purpose:** Read/write media-sharing folder preferences in `rygel.conf` for the Sharing panel.
- **Important symbols/config:** `cc_media_sharing_open_key_file()`, `cc_media_sharing_get_preferences()`, `cc_media_sharing_set_preferences()`, `SYSCONFDIR`, key groups `general`, `Tracker`, `Tracker3`, `MediaExport`, key `uris`.
- **Dependencies:** GLib/GIO (`GKeyFile`, `g_file_set_contents`, user special dirs).
- **Integration role:** Backend adapter used by panel UI to populate folder rows and persist edits.
- **Risks:** Minimal error handling (load/save failures mostly ignored); mutates caller-provided folder strings in-place to `@MUSIC@/@VIDEOS@/@PICTURES@`; potential URI/path format drift depending on what `rygel` expects in `uris`.
- **Study notes:** Fallback load order is user config then system config; always forces UPnP/media-export enabled and Tracker backends disabled when saving.

## `sources/desktop/gnome-control-center/panels/sharing/cc-media-sharing.h`
- **Purpose:** Public API for media-sharing preference I/O.
- **Important symbols/config:** `cc_media_sharing_get_preferences(gchar ***folders)`, `cc_media_sharing_set_preferences(gchar **folders)`.
- **Dependencies:** GLib types (`gchar`).
- **Integration role:** Consumed by sharing panel implementation.
- **Risks:** Ownership contract is implicit; callers must know returned string-array lifetime rules.
- **Study notes:** Very thin header; semantics are defined almost entirely in `.c`.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-networks.blp`
- **Purpose:** Blueprint UI template for a “Networks” preferences group.
- **Important symbols/config:** `Adw.PreferencesGroup` title, `ListBox listbox`, placeholder label “No networks available for sharing”, boxed-list style, accessibility label binding.
- **Dependencies:** GTK4 + libadwaita blueprint compiler.
- **Integration role:** Compiled to `.ui` and bound by `CcSharingNetworks`.
- **Risks:** Placeholder visibility logic is handled in code, so UI correctness depends on controller behavior.
- **Study notes:** Declarative shell only; no behavior in this file.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-networks.c`
- **Purpose:** `CcSharingNetworks` widget controlling per-network enable/disable and list/remove behavior for a sharing service.
- **Important symbols/config:** GObject props `proxy`, `service-name`, read-only `status`; internal `CcSharingNetwork`; methods `ListNetworks/EnableService/DisableService` via generated `GsdSharing` proxy.
- **Dependencies:** libadwaita widgets, GTK4, GIO DBus, generated `org.gnome.SettingsDaemon.Sharing` client, `gsd-sharing-enums.h`.
- **Integration role:** Embedded by sharing panel for both media sharing (`rygel`) and personal file sharing (`gnome-user-share-webdav`); exports status used to render “Off/Enabled/Active”.
- **Risks:** Synchronous DBus calls on UI thread may stall UI; error paths mostly warn and continue; status inference depends on current switch + cached network list; manually pokes proxy cached property on failure.
- **Study notes:** Core refresh path is `cc_sharing_update_networks()` + `cc_sharing_update_networks_box()`; current network row has dedicated switch mirrored by parent panel.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-networks.h`
- **Purpose:** Type/enum/API declaration for `CcSharingNetworks`.
- **Important symbols/config:** `CC_TYPE_SHARING_NETWORKS`, `CcSharingStatus` (`UNSET/OFF/ENABLED/ACTIVE`), constructor `cc_sharing_networks_new`.
- **Dependencies:** libadwaita, GObject macros.
- **Integration role:** Lets panel code instantiate widget and bind to its `status` property.
- **Risks:** Enum values are UI-facing state abstraction; consumers must not assume direct mapping to daemon status enum.
- **Study notes:** Simple boundary between panel and network widget internals.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-panel.blp`
- **Purpose:** Main Sharing panel UI blueprint with navigation subpages for root, file sharing, and media sharing.
- **Important symbols/config:** Named template children (`media_sharing_row`, `shared_folders_listbox`, password switch/entry, address row), actions (`navigation.push`), callbacks (`on_copy_*`, `on_public_folder_*`).
- **Dependencies:** GTK4/libadwaita blueprint.
- **Integration role:** Structural UI consumed by `CcSharingPanel` C controller.
- **Risks:** Behavior depends heavily on runtime wiring; missing children/bindings would break setup paths.
- **Study notes:** Encodes UX flow: root toggles + dedicated subpages with security and folder management.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-panel.c`
- **Purpose:** Controller for Sharing panel behavior, wiring UI, DBus sharing proxy, settings, and folder/password operations.
- **Important symbols/config:** `FILE_SHARING_SCHEMA_ID`; async `gsd_sharing_proxy_new_for_bus`; setup functions for media/personal sharing; row factory/removal/save functions; status-to-label transform (`Off/Enabled/Active`).
- **Dependencies:** Internal CC types (`CcPanel`, hostname entry/list row), `cc-media-sharing`, `cc-sharing-networks`, `file-share-properties`, GSettings, GTK file dialog/launcher, generated sharing DBus proxy.
- **Integration role:** Central orchestrator; decides feature visibility, populates pages, binds per-network switch widgets, persists user actions.
- **Risks:** Mixed URI/path handling around folder add/save/read can be subtle; many async/UI callbacks rely on object-data keys (`"row"`, `"path"`, `"is-add"`); limited user-facing error recovery (mostly warnings).
- **Study notes:** Panel visibility is decided at static init by schema/program availability; media sharing hidden if `rygel` missing, file sharing hidden if schema missing.

## `sources/desktop/gnome-control-center/panels/sharing/cc-sharing-panel.h`
- **Purpose:** Public type/constructor/static-init declarations for Sharing panel.
- **Important symbols/config:** `CC_TYPE_SHARING_PANEL`, `cc_sharing_panel_new()`, `cc_sharing_panel_static_init_func()`.
- **Dependencies:** `shell/cc-shell.h`.
- **Integration role:** Entry points for control-center panel registration and visibility bootstrap.
- **Risks:** None beyond normal GObject API use.
- **Study notes:** Static init hook is important for conditional panel exposure.

## `sources/desktop/gnome-control-center/panels/sharing/file-share-properties.c`
- **Purpose:** Writes WebDAV guest password file for personal file sharing.
- **Important symbols/config:** `REALM`, `USER`, `file_share_write_out_password()`, MD5 digest format `guest:realm:md5`.
- **Dependencies:** GLib checksum/path helpers + stdio.
- **Integration role:** Called when password entry text changes in personal file sharing UI.
- **Risks:** Uses MD5 (protocol-compat likely, but cryptographically weak); no robust error propagation; assumes `~/.config/user-share/passwd` path exists/writable.
- **Study notes:** Behavior appears compatibility-driven (digest-auth style password file), not general credential storage.

## `sources/desktop/gnome-control-center/panels/sharing/file-share-properties.h`
- **Purpose:** Declaration for password write helper.
- **Important symbols/config:** `file_share_write_out_password(const char *password)`.
- **Dependencies:** None beyond C headers via includer.
- **Integration role:** Used by sharing panel controller.
- **Risks:** API does not expose failure status.
- **Study notes:** Tiny façade over filesystem side effect.

## `sources/desktop/gnome-control-center/panels/sharing/gnome-sharing-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching Sharing panel.
- **Important symbols/config:** `Exec=gnome-control-center sharing`, symbolic icon, `NoDisplay=true`, categories, searchable keywords.
- **Dependencies:** Installed/translated by Meson i18n merge.
- **Integration role:** Enables shell/discovery integration of this panel.
- **Risks:** Keyword/localization quality affects discoverability.
- **Study notes:** `OnlyShowIn=GNOME;Unity;` constrains environments.

## `sources/desktop/gnome-control-center/panels/sharing/gsd-sharing-enums.h`
- **Purpose:** Defines daemon-side sharing availability states.
- **Important symbols/config:** `GsdSharingStatus` (`OFFLINE`, `DISABLED_MOBILE_BROADBAND`, `DISABLED_LOW_SECURITY`, `AVAILABLE`).
- **Dependencies:** GLib decl macros.
- **Integration role:** Used to interpret `SharingStatus` property from DBus proxy and gate switch sensitivity.
- **Risks:** If daemon enum evolves, UI logic may become stale.
- **Study notes:** This enum is distinct from UI-facing `CcSharingStatus`.

## `sources/desktop/gnome-control-center/panels/sharing/meson.build`
- **Purpose:** Build/install rules for Sharing panel.
- **Important symbols/config:** blueprint batch compile, gresource compile, gdbus codegen from XML, cflags for `LIBEXECDIR`/`SYSCONFDIR`, desktop file merge/install.
- **Dependencies:** Meson GNOME modules, blueprint compiler, gettext/i18n pipeline.
- **Integration role:** Produces static panel library and generated sources/resources for control-center.
- **Risks:** Build depends on generated artifacts consistency (`.blp`→`.ui`, DBus XML→proxy stubs); path macros affect runtime config lookup.
- **Study notes:** `gnome.gdbus_codegen` output underpins `GsdSharing` API used throughout C code.

## `sources/desktop/gnome-control-center/panels/sharing/org.gnome.SettingsDaemon.Sharing.xml`
- **Purpose:** DBus interface contract for sharing daemon interactions.
- **Important symbols/config:** Properties `CurrentNetworkName`, `CurrentNetwork`, `CarrierType`, `SharingStatus`; methods `EnableService(service_name)`, `DisableService(service_name, network)`, `ListNetworks(service_name) -> a(sss)`.
- **Dependencies:** Consumed by gdbus codegen.
- **Integration role:** Canonical IPC boundary between control-center UI and `org.gnome.SettingsDaemon.Sharing`.
- **Risks:** API changes require regen + caller updates; method signatures imply service/network identity correctness is critical.
- **Study notes:** `ListNetworks` tuple ordering `(uuid, name, carrier_type)` is assumed by UI parser.

## `sources/desktop/gnome-control-center/panels/sharing/sharing.gresource.xml`
- **Purpose:** Resource manifest bundling compiled UI files.
- **Important symbols/config:** Prefix `/org/gnome/control-center/sharing`, includes `cc-sharing-panel.ui`, `cc-sharing-networks.ui`, `xml-stripblanks`.
- **Dependencies:** `gnome.compile_resources`.
- **Integration role:** Enables runtime `gtk_widget_class_set_template_from_resource()` lookups in panel/widgets.
- **Risks:** Resource path/name mismatch breaks template initialization at runtime.
- **Study notes:** Tight coupling with blueprint compile outputs and C template paths.

