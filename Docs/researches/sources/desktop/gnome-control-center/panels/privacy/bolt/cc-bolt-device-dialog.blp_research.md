# Research: sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-dialog.blp

Source group: `group-010079-3a33ceb69b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-client.c`
- **Purpose:** `BoltClient` D-Bus proxy wrapper for the boltd manager interface (`org.freedesktop.bolt1.Manager`), exposing device listing, lookup, enroll/authorize/connect/forget flows.
- **Important symbols/config:** `BoltClient` (`G_DEFINE_FINAL_TYPE` over `BoltProxy`), properties (`version`, `probing`, `security-level`, `auth-mode`), signals (`device-added`, `device-removed`), multi-op queue (`OpData`, `allop_continue()`).
- **Dependencies:** GLib/GIO async patterns (`GTask`, `g_dbus_proxy_call*`), local helpers from `bolt-device`, `bolt-enums`, `bolt-error`, `bolt-names`.
- **Integration role:** Core backend adapter used by UI (`cc-bolt-page`, dialog) to reflect live daemon state and perform mutating operations.
- **Risks:** `bolt_client_new()` returns `FALSE` on failure despite pointer return type (works as `NULL` but semantically wrong); queue-based bulk ops stop on first failure (no partial result reporting).
- **Study notes:** Track sync vs async pairs carefully; auth/policy values are converted to string nicks before D-Bus calls.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-client.h`
- **Purpose:** Public API contract for `BoltClient`.
- **Important symbols/config:** constructors (`new`, `new_async`, `new_finish`), per-device/bulk operations, authmode getter/setter, sort helper.
- **Dependencies:** `bolt-device.h`, `bolt-enums.h`, `bolt-proxy.h`, GIO async types.
- **Integration role:** Entry point for Thunderbolt panel logic to interact with boltd.
- **Risks:** API is callback-heavy; callers must honor ownership/error semantics.
- **Study notes:** Bulk APIs only expose success/failure, not per-UUID diagnostics.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-device.c`
- **Purpose:** `BoltDevice` proxy model for a single boltd device object.
- **Important symbols/config:** D-Bus-backed properties (uid/name/vendor/status/auth flags/timestamps/policy/label), `bolt_device_authorize*()`, derived helpers (`get_display_name`, `get_timestamp`).
- **Dependencies:** `BoltProxy` property helpers, enum/flag conversion, error stripping.
- **Integration role:** UI row/dialog reads these getters continuously via `notify` updates.
- **Risks:** `g_object_class_install_properties()` is called twice (likely accidental); display-name composition differs from dialog fallback ordering.
- **Study notes:** Status-driven timestamp selection is central for list sorting and detail display.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-device.h`
- **Purpose:** Public interface for `BoltDevice`.
- **Important symbols/config:** constructor by object path, authorize sync/async, rich getter surface.
- **Dependencies:** `bolt-enums`, `bolt-proxy`, GIO types.
- **Integration role:** Shared model object between backend client and UI widgets.
- **Risks:** Callers rely on cached D-Bus properties; stale/missing cache should be handled in UI logic.
- **Study notes:** `get_display_name()` returns allocated string; most other getters return borrowed/internal data.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-enums.c`
- **Purpose:** Enum/flags validation and conversion utilities plus domain-specific status/security helpers.
- **Important symbols/config:** `bolt_enum_*`, `bolt_flags_*`, `bolt_status_*`, `bolt_security_*`, `bolt_policy_*`, `bolt_device_type_*`.
- **Dependencies:** GLib type system (`GEnumClass`, `GFlagsClass`), GIO error domains.
- **Integration role:** Normalizes string<->enum mapping used in D-Bus property/method marshalling.
- **Risks:** Null-class error branches call `g_type_name_from_class()` on null pointers (unsafe); `bolt_flags_class_to_string()` returns `FALSE` in a `char *` function on one path.
- **Study notes:** Flag strings are `'nick | nick'` format; parser trims whitespace around each token.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-enums.h`
- **Purpose:** Defines Bolt enums/flags and helper API declarations.
- **Important symbols/config:** `BoltStatus`, `BoltAuthFlags`, `BoltSecurity`, `BoltPolicy`, `BoltDeviceType`, `BoltAuthMode`, `bolt_flag_isset` macros.
- **Dependencies:** generated enum GTypes via `bolt-enum-types.h`, shared constants from `bolt-names.h`.
- **Integration role:** Canonical type vocabulary across proxy layer and UI.
- **Risks:** `BoltSecurity` uses non-linear values (`'1'`, `'2'`) which can surprise range-based assumptions.
- **Study notes:** Several status values are marked deprecated but still handled in UI codepaths.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-error.c`
- **Purpose:** Bolt-specific error domain registration plus convenience predicates and remote-error stripping.
- **Important symbols/config:** `bolt_error_quark()`, `bolt_err_*()`, `bolt_error_propagate_stripped()`.
- **Dependencies:** GIO/GDBus error utilities.
- **Integration role:** Ensures user-facing errors are cleaned of D-Bus remote prefixes.
- **Risks:** Registered D-Bus error table includes only subset of `BoltError` enum values.
- **Study notes:** `bolt_error_propagate_stripped()` returns `FALSE` when an error existed and was propagated.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-error.h`
- **Purpose:** Declares Bolt error codes and helpers.
- **Important symbols/config:** `BoltError` enum, `BOLT_ERROR` quark macro, helper predicates.
- **Dependencies:** GLib error APIs.
- **Integration role:** Shared error contract for backend helpers/UI call sites.
- **Risks:** Enum has codes not mapped to D-Bus names in current `.c`.
- **Study notes:** Predicates intentionally cross-check multiple GLib domains for practical matching.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-names.c`
- **Purpose:** Path/name utility implementation.
- **Important symbols/config:** `bolt_gen_object_path()` with ASCII-safe canonicalization via `g_strcanon`.
- **Dependencies:** GLib string/path APIs.
- **Integration role:** Builds valid D-Bus object paths from user/device IDs.
- **Risks:** Sanitization replaces invalid chars with `_`, which can collapse distinct IDs into same path segment.
- **Study notes:** Function gracefully handles null `base`/`oid` combinations, defaulting to root path.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-names.h`
- **Purpose:** Global constants for Bolt D-Bus names, paths, interfaces, and logging keys.
- **Important symbols/config:** `BOLT_DBUS_NAME`, `BOLT_DBUS_PATH*`, manager/device interface names, API version macro.
- **Dependencies:** GLib base includes.
- **Integration role:** Single source of protocol constants across proxy/client/device/UI layers.
- **Risks:** Any constant drift from daemon API breaks all D-Bus interactions.
- **Study notes:** Includes helper declaration for object-path generation.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-proxy.c`
- **Purpose:** Base proxy class over `GDBusProxy` with property-change relaying and custom D-Bus signal dispatch hooks.
- **Important symbols/config:** `BoltProxyClass.get_dbus_signals`, `bolt_proxy_get_dbus_property()`, typed cached-property getters, property-set sync/async helpers.
- **Dependencies:** `bolt-enums`, `bolt-str`, GDBus property/signal mechanisms.
- **Integration role:** Shared plumbing used by both `BoltClient` and `BoltDevice`.
- **Risks:** `bolt_proxy_get_dbus_property()` may return `FALSE` for non enum/flags variants even after filling value; `find_property()` checks `pp == NULL` instead of “not found”, weakening error reporting.
- **Study notes:** Mapping uses **param nick** as D-Bus property key and **param name** for GObject notification.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-proxy.h`
- **Purpose:** Declares derivable proxy base type and helper API.
- **Important symbols/config:** `BoltProxySignal` struct, virtual `get_dbus_signals`, typed property accessors, property setters.
- **Dependencies:** GIO (`GDBusProxy`).
- **Integration role:** Contract for Bolt proxy subclasses to plug signal handlers cleanly.
- **Risks:** Subclasses must keep property nick/name conventions aligned with D-Bus schema.
- **Study notes:** `bolt_proxy_set_property_finish()` expects result from D-Bus `Properties.Set` call wrapper.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-str.c`
- **Purpose:** String/memory utility helpers, including secure erase and validation helpers.
- **Important symbols/config:** `bolt_erase_n`, `bolt_str_erase_clear`, `bolt_strv_from_ptr_array`, `bolt_strdup_validate`, `bolt_strstrip`.
- **Dependencies:** GLib strings/arrays, libc `bzero`/`explicit_bzero` strategy.
- **Integration role:** Reused in proxy/property comparison and general sanitization patterns.
- **Risks:** Secure erase fallback relies on function-pointer trick and compile-time feature guards; portability depends on toolchain/libc behavior.
- **Study notes:** `bolt_strstrip()` may free and return `NULL` for empty content, unlike plain `g_strstrip()`.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-str.h`
- **Purpose:** Declarations/macros for string utilities.
- **Important symbols/config:** `bolt_streq`, `bolt_yesno`, secure erase API, ptr-array->strv conversion.
- **Dependencies:** GLib.
- **Integration role:** Lightweight utility header used across bolt module code.
- **Risks:** Macro-style helpers can obscure nullability/side effects if misused.
- **Study notes:** `bolt_streq` wraps `g_strcmp0`, so null-safe by default.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-time.c`
- **Purpose:** Time conversion helpers.
- **Important symbols/config:** `bolt_epoch_format()`, `bolt_now_in_seconds()`.
- **Dependencies:** GLib `GDateTime`, `g_get_real_time`.
- **Integration role:** Used by UI detail dialog to render human-readable device timestamps.
- **Risks:** Formatting depends on caller-provided `strftime`-like format string.
- **Study notes:** Epoch is interpreted as UTC when building `GDateTime`.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/bolt-time.h`
- **Purpose:** Public declarations for time helpers.
- **Important symbols/config:** format and “now” APIs.
- **Dependencies:** GLib types.
- **Integration role:** Shared by UI code for timestamp presentation.
- **Risks:** None beyond caller input validity.
- **Study notes:** Returned formatted strings are newly allocated.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-dialog.blp`
- **Purpose:** Blueprint template for device detail dialog UI.
- **Important symbols/config:** rows (`status_row`, `uuid_row`, `time_row`), optional parent-device group, action rows (`connect_button`, `forget_button`), spinner and toast overlay.
- **Dependencies:** Gtk4 + Libadwaita widgets.
- **Integration role:** Visual structure bound to `CcBoltDeviceDialog` C implementation.
- **Risks:** Action visibility/sensitivity logic is entirely code-driven; template defaults must stay consistent with controller.
- **Study notes:** Uses `activated` callbacks from template to C methods.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-dialog.c`
- **Purpose:** Controller for per-device dialog (status display, authorize/connect, forget).
- **Important symbols/config:** `dialog_update_from_device()`, `status_to_string_for_ui()`, async callbacks for connect/forget, parent-chain rendering.
- **Dependencies:** `BoltClient`, `BoltDevice`, `CcBoltDeviceEntry`, toast/spinner widgets.
- **Integration role:** Operational UI for acting on one device and its dependency chain.
- **Risks:** Timestamp stored in `guint` though source getters return `guint64`; cancellation path in `dialog_operation_done()` exits early without restoring UI state.
- **Study notes:** Parent chain connect logic walks from farthest parent to target and skips already non-pending nodes.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-dialog.h`
- **Purpose:** Public API for dialog object.
- **Important symbols/config:** ctor, setters for client/device(+parents), identity helpers.
- **Dependencies:** Libadwaita, Bolt types.
- **Integration role:** Used by page when a list row is activated.
- **Risks:** Call ordering matters (`set_client` before action callbacks are used).
- **Study notes:** `peek_device()` is non-owning.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-entry.blp`
- **Purpose:** Blueprint for one device list row.
- **Important symbols/config:** `Adw.ActionRow` with suffix warning icon (`status_warning`).
- **Dependencies:** Gtk4/Adw.
- **Integration role:** Shared row component for normal and parent-device lists.
- **Risks:** Warn icon visibility depends entirely on status updates from bound device.
- **Study notes:** Row itself is activatable for opening detail dialog in main page lists.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-entry.c`
- **Purpose:** Device row controller that updates title/subtitle and emits status-change signal.
- **Important symbols/config:** `entry_set_name()`, `entry_update_status()`, `device_status_to_brief_for_ui()`, custom signal `"status-changed"`.
- **Dependencies:** `BoltDevice` getters, `bolt_streq`, i18n strings.
- **Integration role:** Bridges device `notify` events to list text/warning state and page migration logic.
- **Risks:** `status_warning` field is typed `GtkLabel*` while template defines an `Image`; type mismatch is likely accidental.
- **Study notes:** Name updates react to `label`, `name`, and `vendor`; status updates emit value for parent page routing.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-device-entry.h`
- **Purpose:** Public interface for row widget.
- **Important symbols/config:** constructor with `show_warnings` option, getter for bound `BoltDevice`.
- **Dependencies:** Bolt + Adwaita/Gtk.
- **Integration role:** Used by page and dialog parent list.
- **Risks:** Getter returns non-owned pointer.
- **Study notes:** Entry type is `AdwActionRow` subclass, not generic list row.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-page.blp`
- **Purpose:** Full Thunderbolt panel UI blueprint.
- **Important symbols/config:** state stack (`loading`, `no-thunderbolt`, `devices-listing`), direct-access switch row, pending/devices list sections, lock button area.
- **Dependencies:** Gtk4/Adw widgets and template callbacks.
- **Integration role:** Defines UX states and containers consumed by `CcBoltPage` logic.
- **Risks:** Multiple conditional containers mean visibility sync bugs are easy if controller logic diverges.
- **Study notes:** Direct-access uses `Adw.ActionRow` + `GtkSwitch` intentionally for delayed toggle semantics.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-page.c`
- **Purpose:** Main Thunderbolt panel controller: client lifecycle, daemon availability/security gating, device table sync, row migration, polkit-gated authmode toggle.
- **Important symbols/config:** `cc_bolt_page_name_owner_changed()`, `devices_table_synchronize()`, `on_authmode_state_set_cb()`, row activation -> dialog flow, two sort funcs.
- **Dependencies:** `BoltClient`/`BoltDevice`, `CcBoltDeviceEntry/Dialog`, Polkit permission API, Adwaita toasts.
- **Integration role:** Orchestrates all UI/backend interactions for privacy panel’s Thunderbolt section.
- **Risks:** `on_permission_ready()` assigns `self->permission = permission` with `g_autoptr` local and no steal/ref (potential dangling pointer); duplicate `bolt_client_new_async()` calls in init add complexity; `cc_bolt_page_add_device()` returns `FALSE` in pointer-return function.
- **Study notes:** Device hash keys use D-Bus object-path strings; pending-vs-regular list placement is status-driven and dynamically migrated.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/cc-bolt-page.h`
- **Purpose:** Public declaration for Thunderbolt page widget.
- **Important symbols/config:** `CcBoltPage` final type and constructor.
- **Dependencies:** Libadwaita.
- **Integration role:** Instantiated by control-center panel framework.
- **Risks:** Minimal here; behavior is in `.c`.
- **Study notes:** Type is `AdwNavigationPage` subclass.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/bolt/meson.build`
- **Purpose:** Build rules for compiling Blueprint (`.blp`) UI templates into `.ui` files.
- **Important symbols/config:** `ui_sources`, derived `ui_compiled`, `blueprints += custom_target(...)` invoking `blueprint_compiler batch-compile`.
- **Dependencies:** Meson `fs` module and blueprint compiler tool.
- **Integration role:** Ensures runtime template resources exist for dialog/entry/page widgets.
- **Risks:** Missing/old blueprint compiler breaks panel UI generation at build time.
- **Study notes:** Output names are derived by suffix replacement, keeping source list as single authority.

