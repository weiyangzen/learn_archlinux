# Research: sources/desktop/gnome-control-center/panels/applications/gnome-applications-panel.desktop.in

Source group: `group-010018-a9075a3caa26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/applications/applications.gresource.xml`
- **Purpose:** Declares the panel’s UI resources bundled into GResource under `/org/gnome/control-center/applications`.
- **Important config:** `xml-stripblanks` preprocessing for all `.ui` files; resource prefix must match `gtk_widget_class_set_template_from_resource()` paths in C.
- **Dependencies/Integration:** Build-time input for `gnome.compile_resources()` in Meson; ties Blueprint-compiled `.ui` files to runtime templates.
- **Risks:** Missing/renamed UI files break template loading at runtime.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-application-shortcut-dialog.blp`
- **Purpose:** Blueprint template for global shortcuts dialog UI.
- **Important symbols:** `CcApplicationShortcutDialog` template, `shortcut_list` (`Adw.PreferencesPage`), `accelerator_size_group`.
- **Integration role:** Backing template for `cc-application-shortcut-dialog.c`; child IDs are bound via `gtk_widget_class_bind_template_child`.
- **Risks:** Child ID/name drift breaks bindings.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-application-shortcut-dialog.c`
- **Purpose:** Implements per-app global shortcut viewer/editor and “remove all” flow.
- **Important symbols/config:**
  - `CcApplicationShortcutDialog` fields: `manager`, `shortcuts`, `group`, `app_id`.
  - DBus proxy: generated `CcGlobalShortcutsRebind` client to `org.freedesktop.impl.portal.desktop.gnome` at `/org/gnome/globalshortcuts`.
  - Template resource path: `.../cc-application-shortcut-dialog.ui`.
- **Dependencies:** `CcKeyboardManager`, `CcKeyboardItem`, `cc_keyboard_shortcut_group_new()`, Adwaita dialogs, generated DBus bindings.
- **Integration role:** Launched from Applications panel’s “Global Shortcuts” row; persists changes and pushes rebinding to portal backend.
- **Risks:**
  - Uses synchronous DBus calls on UI path (`*_sync`), possible UI stalls.
  - `app_id` is stored as borrowed pointer (`const char *`) without duplication; lifetime coupling to caller.
- **Study notes:** Follow signal chain: `shortcut-added/changed/shortcuts-loaded` -> model update -> portal rebind.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-application-shortcut-dialog.h`
- **Purpose:** Public type declaration and constructor for shortcut dialog.
- **Important symbols:** `CC_TYPE_APPLICATION_SHORTCUT_DIALOG`, `cc_application_shortcut_dialog_new(const char *app_id)`.
- **Dependencies:** `keyboard-shortcuts.h`, Adwaita, GIO.
- **Integration role:** Consumed by `cc-applications-panel.c` when opening shortcut dialog.
- **Risks:** Constructor contract relies on valid/living `app_id`.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-panel.blp`
- **Purpose:** Main Applications panel UI definition: app list, app detail pages, handlers, storage, required permissions.
- **Important symbols/config:**
  - Stack pages: `apps-page`, `no-search-results-page`, `no-apps-found-page`, `malcontent-not-found-page`.
  - Detail rows: permission switches, `global_shortcuts_row`, `handler_row`, `storage_row`.
  - Callback wiring for search, permission toggles, launch, cache clear, etc.
- **Dependencies:** `CcDefaultAppsPage`, custom rows (`CcListRow`, info button), Adwaita widgets/navigation.
- **Integration role:** Central template bound by `cc-applications-panel.c`.
- **Risks:** Large callback surface; any ID mismatch causes runtime template binding/callback failures.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-panel.c`
- **Purpose:** Core controller for listing apps, navigating app settings, and managing permissions/default handlers/storage/global shortcuts.
- **Important symbols/config:**
  - Schemas/paths: notifications (`org.gnome.desktop.notifications.application`), global shortcuts (`org.gnome.settings-daemon.global-shortcuts.application`), portal permission store DBus.
  - App identity helpers: `get_app_id()`, `get_portal_app_id()` (Flatpak `X-Flatpak`, Snap `X-SnapInstanceName`).
  - Key update paths: `update_panel()`, `update_permissions_group()`, `update_handler_dialog()`, `update_usage_section()`.
  - Optional feature flags: `HAVE_MALCONTENT`, `HAVE_SNAP`.
- **Dependencies:** GTK/Adwaita, GSettings, portal PermissionStore DBus, GNOME Software DBus action, snap client, flatpak helpers, search/globs parsers.
- **Integration role:** Orchestrates all subordinate components (`CcApplicationsRow`, default apps page, removable media, shortcut dialog, snap rows).
- **Risks:**
  - Several synchronous DBus/IO operations can block UX.
  - Mixed app IDs in setters/getters (e.g., wallpaper/screenshot setters use `current_app_id` while getters use portal ID), potential permission-target mismatch.
  - Typo-like field `removed_itens` is consistent internally but error-prone for maintenance.
- **Study notes:** Read in this order: init/setup -> list/filter -> row activation -> per-section update methods.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-panel.h`
- **Purpose:** Type declaration for `CcApplicationsPanel`.
- **Important symbols:** `CC_TYPE_APPLICATIONS_PANEL`, final type derives from `CcPanel`.
- **Integration role:** Panel registration and type usage in shell/panel system.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-row.blp`
- **Purpose:** Blueprint for one app list row.
- **Important config:** `Adw.ActionRow` with trailing `go-next-symbolic`; `use-markup: false`.
- **Integration role:** Template backing `CcApplicationsRow`.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-row.c`
- **Purpose:** Implements row widget representing one `GAppInfo`.
- **Important symbols:** `cc_applications_row_new()`, `cc_applications_row_get_info()`.
- **Dependencies:** `GAppInfo`, icons, Adwaita action row.
- **Integration role:** Row factory for list model in applications panel.
- **Risks:** Assumes `info` non-null; finalize unrefs stored `info`.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-applications-row.h`
- **Purpose:** Public API for app list row type.
- **Important symbols:** constructor + accessor for backing `GAppInfo`.
- **Integration role:** Used by panel code to fetch selected app metadata.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-default-apps-page.blp`
- **Purpose:** UI for “Default Apps” subpage plus removable media block.
- **Important config:** `CcDefaultAppsRow` entries map semantic categories to MIME/scheme types; optional `filters` for bulk secondary type updates.
- **Dependencies:** `CcRemovableMediaSettings`, `Adw.SwitchRow` for media autorun.
- **Integration role:** Embedded as subpage in main applications panel.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-default-apps-page.c`
- **Purpose:** Controller for default-app rows and media autostart setting; optionally shows Calls/SMS rows when modem manager exists.
- **Important symbols/config:**
  - Binds `org.gnome.desktop.media-handling::autorun-never` inversely to UI switch.
  - `on_row_selected_item_changed()` delegates to row update API.
  - `BUILD_WWAN` path uses `MMManager` to toggle call/sms visibility.
- **Dependencies:** `CcDefaultAppsRow`, `CcRemovableMediaSettings`, object storage (`CC_OBJECT_MMMANAGER`), GSettings.
- **Integration role:** Handles defaults page logic isolated from main panel.
- **Risks:** WWAN visibility depends on object storage availability; no fallback beyond hidden rows.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-default-apps-page.h`
- **Purpose:** Type declaration for default apps page.
- **Integration role:** Required for template child embedding and type ensure calls.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-default-apps-row.c`
- **Purpose:** Combo row model/controller for selecting default app per content type.
- **Important symbols/config:**
  - Construct-only properties: `content-type`, `filters`.
  - `constructed`: builds `GListStore` from default + recommended apps.
  - `cc_default_apps_row_update_default_app()`: sets primary and optional filtered secondary MIME defaults.
- **Dependencies:** `GAppInfo` MIME APIs, `AdwComboRow`, pattern matching (`GPatternSpec`).
- **Integration role:** Reused by defaults page for each category.
- **Risks:**
  - Pattern-based bulk updates can change many types implicitly.
  - Relies on supported MIME list from selected app; failures only logged.
- **Study notes:** Good entry point for understanding GNOME default-handler mutation behavior.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-default-apps-row.h`
- **Purpose:** Type declaration + update API.
- **Important symbols:** `cc_default_apps_row_update_default_app()`.
- **Integration role:** Called by page callback on selection change.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-removable-media-settings.c`
- **Purpose:** Manages autorun behavior and app chooser actions per removable-media content type.
- **Important symbols/config:**
  - Schema keys: `autorun-never`, `autorun-x-content-*`.
  - Custom chooser items: Ask / Do nothing / Open folder.
  - “Other Media Types” dialog dynamically rebuilds chooser per selected `x-content/*`.
- **Dependencies:** `GtkAppChooserButton`, GSettings, content-type registry, Adwaita dialog/group.
- **Integration role:** Embedded in default apps page to control media insertion behavior.
- **Risks:**
  - Uses sync/default-handler APIs directly from UI events.
  - Dynamic chooser creation/removal lifecycle needs careful ownership (handled, but complex).
- **Study notes:** `info_panel_setup_media()` defines canonical media types + “other” taxonomy.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-removable-media-settings.h`
- **Purpose:** Type declaration and constructor for removable media settings widget.
- **Integration role:** Instantiated by template and type-ensured by parent page.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-removable-media-settings.ui`
- **Purpose:** GtkBuilder UI for removable media controls and “Other Media Types” dialog.
- **Important config:** `GtkAppChooserButton`s for specific `x-content/*`; dialog with combo + action chooser; shared `GtkSizeGroup`.
- **Dependencies:** Requires `CcListRow` custom type and callbacks in C.
- **Integration role:** Non-Blueprint template loaded as GResource.
- **Risks:** Signal handler names must remain aligned with C callbacks.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-snap-row.c`
- **Purpose:** Per-snap-interface permission row allowing connect/disconnect to slots.
- **Important symbols/config:**
  - Uses toggle for single-slot case, combo for multi-slot.
  - Async-like UX via polling snap `change` every `100ms` (`CHANGE_POLL_TIME`) until ready.
  - Interface label mapping in `make_interface_label()`.
- **Dependencies:** `CcSnapdClient`, JSON-GLib, GTK list store/combo/switch.
- **Integration role:** Added dynamically to permissions group for snap apps.
- **Risks:**
  - Polling frequency may be chatty.
  - Uses synchronous snapd calls; failures degrade to warnings and UI state resets.
- **Study notes:** State machine: user action -> connect/disconnect -> monitor change -> finalize state.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-snap-row.h`
- **Purpose:** Type declaration and constructor for snap permission row.
- **Integration role:** Used by panel when building snap permission entries.

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-snap-row.ui`
- **Purpose:** GtkBuilder template for snap row controls.
- **Important config:** `slots_combo_model` has `JsonObject` + label columns; callbacks for switch/combo changes.
- **Integration role:** Bound by `cc-snap-row.c`.
- **Risks:** Model column types/indices must match C expectations (`0` slot object, `1` label).

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-snapd-client.c`
- **Purpose:** Minimal snapd HTTP client over Unix socket for snap info/connections/interface actions.
- **Important symbols/config:**
  - Socket path: `/var/run/snapd.socket`.
  - Core helpers: `make_message()`, `call_sync()`, `process_body()`, `call_interfaces_sync()`.
  - Public sync APIs: get snap/change, list connections, connect/disconnect interface.
- **Dependencies:** libsoup, json-glib, GIO error model.
- **Integration role:** Backend service wrapper used by snap UI rows and size utility.
- **Risks:**
  - Strict content-type check (`application/json` exact) may reject valid `application/json; charset=...`.
  - Entire API is synchronous; network/socket delays can block callers.
- **Study notes:** Response validation expects snapd envelope fields (`status-code`, `result`, `change`).

## FILE: `sources/desktop/gnome-control-center/panels/applications/cc-snapd-client.h`
- **Purpose:** Public API for `CcSnapdClient`.
- **Important symbols:** sync getters/actions and returned ownership expectations (JSON refs/strings).
- **Integration role:** Shared by snap row and utilities.

## FILE: `sources/desktop/gnome-control-center/panels/applications/globs.c`
- **Purpose:** Parses MIME glob mappings into hash table for display in handler UI.
- **Important symbols:** `parse_globs()` -> `GHashTable<mime, glob-pattern>`.
- **Dependencies:** system data dirs, reading `mime/globs`.
- **Integration role:** Supplies subtitle patterns in file-type handler rows.
- **Risks:** Very simple `:` split parser; depends on exact file format and may ignore richer variants.

## FILE: `sources/desktop/gnome-control-center/panels/applications/globs.h`
- **Purpose:** Declaration for glob parser utility.
- **Integration role:** Included by panel logic.

## FILE: `sources/desktop/gnome-control-center/panels/applications/gnome-applications-panel.desktop.in`
- **Purpose:** Desktop entry metadata for Applications panel.
- **Important config:** `Exec=gnome-control-center applications`, symbolic icon, hidden from launcher (`NoDisplay=true`), search `Keywords`.
- **Integration role:** Installed/generated via Meson for shell discoverability.

## FILE: `sources/desktop/gnome-control-center/panels/applications/meson.build`
- **Purpose:** Build wiring for panel library, resources, UI compilation, DBus codegen, desktop entry install.
- **Important config:**
  - Blueprint compile target -> `.ui` outputs.
  - `gnome.compile_resources()` for GResource bundle.
  - `gnome.gdbus_codegen()` from `org.gnome.GlobalShortcutsRebind.xml`.
  - Conditional deps/sources: `enable_snap`, `enable_malcontent`, `host_is_linux` (`mm_dep`).
- **Integration role:** Defines compilation/link surface and feature toggles.
- **Risks:** Feature-flag drift can silently exclude runtime functionality.

## FILE: `sources/desktop/gnome-control-center/panels/applications/org.gnome.GlobalShortcutsRebind.xml`
- **Purpose:** DBus introspection for rebind service used after shortcut edits.
- **Important symbols:** Interface `org.gnome.GlobalShortcutsRebind`, method `RebindShortcuts(app_id, a(sa{sv}) shortcuts)`.
- **Integration role:** Input to gdbus codegen; consumed by shortcut dialog.
- **Risks:** Contract mismatch with backend portal service would break rebinding propagation.

## FILE: `sources/desktop/gnome-control-center/panels/applications/search.c`
- **Purpose:** Discovers GNOME Shell search providers and whether each is `DefaultDisabled`.
- **Important symbols/config:** scans `gnome-shell/search-providers` in system data dirs; parses `[Shell Search Provider]` `DesktopId`.
- **Dependencies:** GFile enumeration, GKeyFile parsing.
- **Integration role:** Enables per-app Search permission toggle semantics in panel.
- **Risks:** Invalid provider files are skipped with warnings; behavior depends on filesystem layout.

## FILE: `sources/desktop/gnome-control-center/panels/applications/search.h`
- **Purpose:** Declaration for search provider parser.
- **Study note:** Header comment is mislabeled (`globs.h` text), minor maintenance noise.

## FILE: `sources/desktop/gnome-control-center/panels/applications/utils.c`
- **Purpose:** Shared utilities for recursive file delete/size, flatpak metadata/size, snap size, app ID normalization.
- **Important symbols/config:**
  - Async wrappers: `file_remove_async`, `file_size_async` (thread + `nftw`).
  - Flatpak helpers via spawned CLI (`flatpak info -m/-s app ...`).
  - Snap size via `CcSnapdClient`.
  - `get_app_id()` strips `.desktop`.
- **Dependencies:** POSIX `nftw`, GLib tasks/spawn, optional snap client.
- **Integration role:** Powers storage page and static permission extraction in applications panel.
- **Risks:**
  - `nftw/remove` path deletion has minimal per-file error handling.
  - Flatpak size parsing depends on output format/units from external CLI.
  - External command execution is synchronous.
- **Study notes:** Storage totals combine app size + async `data` and `cache` directory sizes.

## FILE: `sources/desktop/gnome-control-center/panels/applications/utils.h`
- **Purpose:** Public utility declarations used across panel sources.
- **Integration role:** Shared contract for async file ops and app/container metadata helpers.

