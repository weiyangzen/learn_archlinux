# Research: sources/desktop/glib/gio/gactiongroupexporter.h

Source group: `group-009750-dbf64405d896`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/data-to-c.py`
- **Purpose:** Tiny build helper that converts a text file into a C string literal (`const char <var>[] = "\x..";`), likely for embedding XML or small resources at compile time.
- **Important symbols/config:** `sys.argv[1..3]` (`input`, `variable`, `output`), UTF-8 read with `errors="backslashreplace"`, byte emission via `ord(c)` and hex escapes.
- **Dependencies:** Python stdlib only (`sys`).
- **Integration role:** Pre-build/codegen utility used by Make/Meson rules to avoid runtime file I/O for static assets.
- **Risks/study notes:** Usage message omits `.format()` argument and script does not exit after bad argv count; non-ASCII handling is text-oriented, not binary-safe; generated C string has no explicit length symbol.

### `sources/desktop/glib/gio/dbus-daemon.xml`
- **Purpose:** D-Bus introspection XML for `org.freedesktop.DBus` daemon interface.
- **Important symbols/config:** Core methods (`Hello`, `RequestName`, `AddMatch`, `ListNames`, etc.), bus metadata calls (`GetId`, `GetConnectionUnixUser`), and signals (`NameOwnerChanged`, `NameLost`, `NameAcquired`).
- **Dependencies:** D-Bus type system/signatures (`s`, `u`, `as`, `a{ss}`, `ay`, etc.).
- **Integration role:** Canonical contract used by clients/bindings for bus daemon calls and event subscription.
- **Risks/study notes:** Interface evolution must preserve signature compatibility; security-sensitive methods (UID/PID/SELinux context) require daemon-side policy enforcement.

### `sources/desktop/glib/gio/gaction.c`
- **Purpose:** Core `GAction` interface implementation wrappers plus detailed-action-name parse/print helpers.
- **Important symbols/config:** `G_DEFINE_INTERFACE(GAction,...)`; interface properties (`name`, `parameter-type`, `enabled`, `state-type`, `state`); wrappers `g_action_activate()`, `g_action_change_state()`; name validation and `g_action_parse_detailed_name()` / `g_action_print_detailed_name()`.
- **Dependencies:** GObject interface/property APIs, `GVariant`/`GVariantType`, GLib string/parsing utilities.
- **Integration role:** ABI-stable public API layer between callers and concrete implementations (for example `GSimpleAction`, action groups, D-Bus action bridging).
- **Risks/study notes:** `parse_detailed_name()` intentionally allows some historical invalid names; `change_state`/`activate` rely on implementer for semantic checks beyond type checks; ownership/floating refs are carefully managed and easy to break in custom implementations.

### `sources/desktop/glib/gio/gaction.h`
- **Purpose:** Public header declaring `GAction` interface ABI.
- **Important symbols/config:** Type macros (`G_TYPE_ACTION`, `G_ACTION_GET_IFACE`), `GActionInterface` vfuncs (`get_*`, `activate`, `change_state`), API availability guards (`GIO_AVAILABLE_IN_*`).
- **Dependencies:** `gio/giotypes.h`, GObject type system.
- **Integration role:** Contract implementers must satisfy and consumers call through.
- **Risks/study notes:** Interface assumes vfunc completeness; mismatched availability or include discipline (`<gio/gio.h>` only) can cause portability/build issues.

### `sources/desktop/glib/gio/gactiongroup.c`
- **Purpose:** `GActionGroup` interface implementation with signal definitions and default vfunc logic centered on `query_action`.
- **Important symbols/config:** `G_DEFINE_INTERFACE(GActionGroup,...)`; signals (`action-added`, `action-removed`, `action-enabled-changed`, `action-state-changed`); default `real_*` methods; recursion guard in `g_action_group_real_query_action()`.
- **Dependencies:** GObject signals, GLib marshallers, `GVariant`, `GActionGroupInterface`.
- **Integration role:** Main public interaction layer for grouped actions, used by UI models, D-Bus exports, and app command routing.
- **Risks/study notes:** Implementations must override `query_action()` or all individual getters to avoid critical/infinite recursion path; async remote activation caveat (requires D-Bus flush when strict ordering is needed).

### `sources/desktop/glib/gio/gactiongroup.h`
- **Purpose:** Public declaration of `GActionGroup` interface and helper APIs.
- **Important symbols/config:** Interface vfunc table (`has_action`, `list_actions`, `activate_action`, `query_action`, signal class closures), helper emitters (`g_action_group_action_*`).
- **Dependencies:** GObject/GIO type system; `GVariantType`.
- **Integration role:** Shared ABI for both local action containers and remote proxies/exporters.
- **Risks/study notes:** Signal emitter helpers are for implementers; misuse by consumers can produce invalid state notifications.

### `sources/desktop/glib/gio/gactiongroupexporter.c`
- **Purpose:** Exports a `GActionGroup` over D-Bus using private `org.gtk.Actions` interface.
- **Important symbols/config:** `org_gtk_Actions_xml` introspection; method handlers (`List`, `Describe`, `DescribeAll`, `Activate`, `SetState`); batched `Changed` signal with queued event masks; context-bound idle dispatch.
- **Dependencies:** `GDBusConnection`, `GDBusMethodInvocation`, `GVariantBuilder`, `GRemoteActionGroup`, `GActionGroup`.
- **Integration role:** Bridge between in-process action model and remote D-Bus clients (`GDBusActionGroup` consumers).
- **Risks/study notes:** Thread-default main context affinity is strict; queue coalescing logic uses assertions and assumes consistent signal ordering; interface marked private and may change.

### `sources/desktop/glib/gio/gactiongroupexporter.h`
- **Purpose:** Public prototypes for export/unexport of action groups on D-Bus.
- **Important symbols/config:** `g_dbus_connection_export_action_group()`, `g_dbus_connection_unexport_action_group()`.
- **Dependencies:** `GDBusConnection`, `GActionGroup`, GIO ABI macros.
- **Integration role:** Entry points used by applications/frameworks to expose actions remotely.
- **Risks/study notes:** Export IDs must be managed correctly; unexport misuse (double/unrelated ID) is documented as error.

### `sources/desktop/glib/gio/gactionmap.c`
- **Purpose:** `GActionMap` interface wrappers and convenience bulk registration/removal APIs.
- **Important symbols/config:** Wrappers `lookup/add/remove`; `GActionEntry` handling in `g_action_map_add_action_entries()`; parsing `parameter_type` and `state`; auto-connect `activate`/`change-state` handlers.
- **Dependencies:** `GSimpleAction`, `GAction`, `GVariant` parse/type APIs, GObject signals.
- **Integration role:** Ergonomic path for wiring many actions into action containers (commonly `GSimpleActionGroup` / applications).
- **Risks/study notes:** Invalid variant type strings trigger critical and abort further additions; malformed `state` continues to next entry; callback omissions on stateful actions rely on default behavior and can surprise.

### `sources/desktop/glib/gio/gactionmap.h`
- **Purpose:** Public declaration of `GActionMap` and `GActionEntry`.
- **Important symbols/config:** Interface vfuncs (`lookup_action`, `add_action`, `remove_action`); `GActionEntry` layout with reserved padding for ABI growth; add/remove entries APIs.
- **Dependencies:** GIO types (`GAction`, `GSimpleAction`, `GVariant`).
- **Integration role:** Stable interface for action container implementations and consumers using bulk action definitions.
- **Risks/study notes:** Struct field order is API-significant; direct initialization must respect optional semantics and future ABI compatibility.

### `sources/desktop/glib/gio/gappinfo.c`
- **Purpose:** Major `GAppInfo` and `GAppLaunchContext` implementation layer: metadata access, default app lookup, launch APIs (sync/async), URI handling, portal fallback, and monitor signaling.
- **Important symbols/config:** Interface wrappers delegating to backend vfuncs/`*_impl`; async helpers via `GTask`; `g_app_info_launch_default_for_uri*()` path (scheme lookup, `GFile` default handler, optional portal open on Unix); `GAppLaunchContext` env management and launch signals (`launch-started`, `launched`, `launch-failed`); `GAppInfoMonitor` context-specific change coalescing.
- **Dependencies:** Broad GIO stack (`GFile`, `GTask`, `GCancellable`, desktop app info internals), Unix-only D-Bus/portal components under `G_OS_UNIX`.
- **Integration role:** Central app-launch and app-association abstraction used by desktops, launchers, file managers, and toolkit runtimes.
- **Risks/study notes:** Behavior differs by backend/platform; many APIs are capability-optional (`NOT_SUPPORTED` path); launch success does not guarantee app startup success; portal fallback changes error paths and UX; monitor change signal intentionally rate-limited/re-armed.

### `sources/desktop/glib/gio/gappinfo.h`
- **Purpose:** Public ABI for `GAppInfo`, `GAppLaunchContext`, and `GAppInfoMonitor`.
- **Important symbols/config:** `GAppInfoIface` vfunc contract, launch/default-handler APIs (sync+async), association mutation APIs, launch context virtuals and signals, monitor getter/type.
- **Dependencies:** GIO core types, `GCancellable`, async callback/result types, `GVariant`.
- **Integration role:** Primary header consumed by applications and backend implementations for app metadata/launch integration.
- **Risks/study notes:** Large optional surface means callers must handle `NULL`/unsupported operations; async finish/source-tag pairing is important for correctness.

### `sources/desktop/glib/gio/gappinfoprivate.h`
- **Purpose:** Private internal header exposing backend-specific `*_impl` hooks and monitor fire function.
- **Important symbols/config:** `g_app_info_*_impl` declarations for creation, lookups, associations, and listing; `g_app_info_monitor_fire()`.
- **Dependencies:** Internal linkage between portable wrapper (`gappinfo.c`) and platform backend units.
- **Integration role:** Separation of stable public API from backend-dependent implementations.
- **Risks/study notes:** Not for external consumers; ABI/API can change without public guarantees.

### `sources/desktop/glib/gio/gapplication-tool.c`
- **Purpose:** CLI utility `gapplication` for inspecting and controlling D-Bus-activatable apps (`help`, `version`, `list-apps`, `launch`, `action`, `list-actions`).
- **Important symbols/config:** Command dispatch in `main`; D-Bus app object path derivation (`app_path_for_id`); `app_call()` on `org.freedesktop.Application`; GVariant parsing for action parameter; platform-data construction from `DESKTOP_STARTUP_ID`/`XDG_ACTIVATION_TOKEN`.
- **Dependencies:** GIO high-level APIs (`GAppInfo`, `GDesktopAppInfo`, `GFile`, D-Bus), i18n (`gettext`), locale setup.
- **Integration role:** Developer/operator tool for exercising application activation/actions via the same D-Bus contracts used programmatically.
- **Risks/study notes:** Strict name/action validation; only one action parameter supported; some UX nits (error/help consistency) but behavior is explicit and deterministic.

