# Research: sources/desktop/gtk/gtk/gtkapplication-quartz-private.h

Source group: `group-010507-9f8683fe64f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkactionhelper.c`
- **Purpose:** `GtkActionHelper` bridges a `GtkActionable` widget to action state (`enabled`, `active`, `role`) and activation via `GtkActionMuxer`.
- **Important symbols/config:** `GtkActionHelper` fields (`action_name`, `target`, `can_activate`, `reporting`), properties `enabled/active/role`, observer callbacks (`action_added/removed/state_changed/enabled_changed`).
- **Dependencies:** `GtkActionObserver`/`GtkActionObservable`, `GtkActionMuxer`, widget internals (`_gtk_widget_get_action_muxer`), `GVariant` typing/state.
- **Integration role:** Used by actionable widgets to auto-sync sensitivity/toggle/radio semantics and fire `gtk_action_muxer_activate_action()`.
- **Risks:** Helper intentionally does not ref `widget` (lifetime contract), parameter type mismatch disables activation, reentrancy guarded via `reporting` but caller-side signal loops still need care.
- **Study notes:** Trace `set_action_name()` + `set_action_target_value()`; they recompute `can_activate` and notify both helper and widget properties (`action-name`, `action-target`).

### `sources/desktop/gtk/gtk/gtkactionhelperprivate.h`
- **Purpose:** Private declaration surface for `GtkActionHelper`.
- **Important symbols/config:** Constructor, action name/target setters/getters, state getters, `activate()`, `get_role()`.
- **Dependencies:** `GtkActionable`, `GtkButtonRole`, GLib type macros.
- **Integration role:** Internal contract consumed by GTK widgets implementing action behavior.
- **Risks:** Private header; API stability is internal-only.
- **Study notes:** Use as map for helper lifecycle and callable operations.

### `sources/desktop/gtk/gtk/gtkactionmuxer.c`
- **Purpose:** `GtkActionMuxer` aggregates actions from widget class actions, prefixed `GActionGroup`s, and optional parent muxer, while implementing observer/observable propagation.
- **Important symbols/config:** `GtkActionMuxer`, `Action`, `Group`, `action_muxer_query_action()`, `gtk_action_muxer_insert/remove`, parent chaining, primary accel store (`GtkAccels`), class-action property mapping helpers.
- **Dependencies:** `GActionGroup`, GTK private widget action chain (`GtkWidgetAction`), bitmask API, `GtkActionObserver/Observable`.
- **Integration role:** Central action routing layer for menus, actionable widgets, and platform integrations; avoids `GActionGroup` signal scalability issues.
- **Risks:** Complex observer bookkeeping (weak refs + duplicate registrations), precedence/shadowing between local/group/parent actions is subtle, synchronous group queries may be hot paths.
- **Study notes:** Focus first on lookup/precedence (`action_muxer_query_action`), then observer registration path, then group signal fanout.

### `sources/desktop/gtk/gtk/gtkactionmuxerprivate.h`
- **Purpose:** Private API/types for muxer and class actions.
- **Important symbols/config:** `GtkWidgetAction` struct shape (`name`, `parameter_type`, `activate`, `state_type`, `pspec`) and muxer API (query/activate/change/list, parent/group ops, accel helpers).
- **Dependencies:** `gio`, `GtkWidget`.
- **Integration role:** Internal glue point between widgets, action groups, and menu/action infrastructure.
- **Risks:** Consumers must respect naming/prefix rules and ownership conventions.
- **Study notes:** Read together with `gtkwidgetprivate` action registration to understand class action sourcing.

### `sources/desktop/gtk/gtk/gtkactionobservable.c`
- **Purpose:** Defines `GtkActionObservable` interface and dispatch wrappers.
- **Important symbols/config:** `register_observer`, `unregister_observer` vfunc calls.
- **Dependencies:** `GObject` interface machinery.
- **Integration role:** Standard source-side contract for action change subscriptions.
- **Risks:** Implementers must correctly handle ref/lifetime and duplicate registrations.
- **Study notes:** Lightweight; behavior is mostly in implementers (not here).

### `sources/desktop/gtk/gtk/gtkactionobservableprivate.h`
- **Purpose:** Private interface definition for observable side.
- **Important symbols/config:** `GtkActionObservableInterface` function pointers, type macros.
- **Dependencies:** `gtkactionobserverprivate.h`.
- **Integration role:** Shared ABI between muxer/helper/menu tracker internals.
- **Risks:** Interface lacks default logic; null vfuncs would crash if implementers are incomplete.
- **Study notes:** Pair with observer private header to see both ends of contract.

### `sources/desktop/gtk/gtk/gtkactionobserver.c`
- **Purpose:** Defines `GtkActionObserver` interface and event dispatch wrappers.
- **Important symbols/config:** Dispatch functions for add/remove/enable/state and optional `primary_accel_changed`.
- **Dependencies:** `GtkActionObservable` types, GObject interface macros.
- **Integration role:** Sink-side event API used by helper, muxer chaining, and menu plumbing.
- **Risks:** Callers assume observer implemented required vfuncs; optional accel callback is guarded.
- **Study notes:** Comments explain why GTK uses this over direct `GActionGroup` signals at scale.

### `sources/desktop/gtk/gtk/gtkactionobserverprivate.h`
- **Purpose:** Private observer interface declaration.
- **Important symbols/config:** `GtkActionObserverInterface` with five callbacks.
- **Dependencies:** `gio`.
- **Integration role:** Core internal contract for action event fanout.
- **Risks:** ABI/internal use only.
- **Study notes:** Useful checklist when implementing a new observer class.

### `sources/desktop/gtk/gtk/gtkadjustment.c`
- **Purpose:** Implements `GtkAdjustment`, GTK’s numeric range/value model with change signaling and optional animated value transitions.
- **Important symbols/config:** Properties (`value/lower/upper/step/page/page-size`), signals (`changed`, `value-changed`), bounded upper computation, animation fields (`clock`, `duration`, `tick_id`, easing).
- **Dependencies:** GObject properties/signals, `GdkFrameClock`, `gsettings` mapping indirectly via users.
- **Integration role:** Shared model for scrollbars, scales, spin buttons, viewport behavior.
- **Risks:** Bound updates do not immediately force-clamp stored value unless value is reset/configured; animation lifecycle depends on valid frame clock hookup.
- **Study notes:** Key semantics are in `gtk_adjustment_sanitize_value()`, `configure()`, and frame-clock update path.

### `sources/desktop/gtk/gtk/gtkadjustment.h`
- **Purpose:** Public API for `GtkAdjustment`.
- **Important symbols/config:** Type macros, constructor, getters/setters, `configure()`, `clamp_page()`, `get_minimum_increment()`.
- **Dependencies:** `gdk/gdk.h`, GTK public type system, `GDK_AVAILABLE_IN_ALL` annotations.
- **Integration role:** Stable public contract for widgets/app code.
- **Risks:** Callers must respect range invariants (`lower + page_size <= upper`).
- **Study notes:** Public API excludes animation helpers (private header only).

### `sources/desktop/gtk/gtk/gtkadjustmentprivate.h`
- **Purpose:** Private extension for adjustment internals.
- **Important symbols/config:** `gtk_adjustment_get_bounded_upper`, animation control APIs, `get_target_value`, `is_animating`.
- **Dependencies:** Public `GtkAdjustment`, `GdkFrameClock`.
- **Integration role:** Used by GTK internals needing smoother scrolling/animated transitions.
- **Risks:** Internal-only; behavior may change across GTK versions.
- **Study notes:** Start here when tracking smooth scrolling behavior.

### `sources/desktop/gtk/gtk/gtkalertdialog.c`
- **Purpose:** Implements `GtkAlertDialog` (4.10+) as a lightweight alert configuration object with async choose/show APIs.
- **Important symbols/config:** Properties (`modal`, `message`, `detail`, `buttons`, `cancel-button`, `default-button`), async flow (`GTask`, `choose/choose_finish`), response mapping to `GtkDialogError`.
- **Dependencies:** `GtkMessageDialog` (deprecated backend), `GCancellable`, i18n `_("_Close")`.
- **Integration role:** Modern API surface for alerts while still backed by message dialog internals.
- **Risks:** Object stores transient `cancel_return` state; concurrent `choose()` on same instance could be fragile. Setters require non-NULL message/detail/buttons.
- **Study notes:** Read `create_message_dialog()` and `response_cb()` for exact response/error semantics.

### `sources/desktop/gtk/gtk/gtkalertdialog.h`
- **Purpose:** Public API for `GtkAlertDialog`.
- **Important symbols/config:** Final type declaration, property getters/setters, async choose APIs, `show()`, availability tags `GDK_AVAILABLE_IN_4_10`.
- **Dependencies:** GDK/GTK public headers, `GtkWindow`, Gio async types.
- **Integration role:** App-facing alert abstraction.
- **Risks:** API consumers must use `choose_finish()` with matching source tag/instance.
- **Study notes:** Version gate matters for downstream compatibility checks.

### `sources/desktop/gtk/gtk/gtkallocatedbitmask.c`
- **Purpose:** Implements heap-backed bitmask operations, with interop for GTK’s tagged-pointer “direct bits” representation.
- **Important symbols/config:** `_GtkBitmask` (`len`, `data[]`), `ENSURE_ALLOCATED`, resize/shrink, set/get, union/intersect/subtract/invert, equals/intersects, print/stringify.
- **Dependencies:** Macros/contracts from `gtkallocatedbitmaskprivate.h`, GTK internal assertion macros.
- **Integration role:** Utility backing internal state sets (e.g., class-action disabled flags).
- **Risks:** Tagged-pointer encoding assumptions are low-level; misuse can corrupt pointer/data interpretation. Shrink logic is required to preserve empty/direct invariants.
- **Study notes:** Understand direct vs allocated representations before modifying any operation.

### `sources/desktop/gtk/gtk/gtkallocatedbitmaskprivate.h`
- **Purpose:** Private bitmask representation macros and function declarations.
- **Important symbols/config:** `_gtk_bitmask_to_bits`, `_gtk_bitmask_from_bits`, `_gtk_bitmask_is_allocated`, `GTK_BITMASK_N_DIRECT_BITS`.
- **Dependencies:** GLib pointer-size macros.
- **Integration role:** Shared low-level API for bitmask users/wrappers.
- **Risks:** ABI is internal and tightly coupled to pointer tagging.
- **Study notes:** Essential reference for debugging bitmask corruption or leaks.

### `sources/desktop/gtk/gtk/gtkapplication-android.c`
- **Purpose:** Android-specific `GtkApplicationImpl` stub.
- **Important symbols/config:** `gtk_application_impl_android_inhibit()` currently returns `0`; `uninhibit()` no-op.
- **Dependencies:** `gtkapplicationprivate.h` base impl class.
- **Integration role:** Platform placeholder enabling Android build target scaffolding.
- **Risks:** Inhibition unsupported; callers expecting cookies/behavior will get no effect.
- **Study notes:** Marked TODO for suspend/switch handling on toplevels.

### `sources/desktop/gtk/gtk/gtkapplication-dbus.c`
- **Purpose:** Core D-Bus-backed `GtkApplicationImpl` for session integration, portal inhibition, menu/action exporting, and state persistence/restore.
- **Important symbols/config:** Startup/shutdown hooks, portal inhibit proxy, screensaver/session `StateChanged`, `RegisterRestore`/`UnregisterRestore`, state file naming (`$XDG_STATE_HOME/<app>@<instance>.state`), window action export IDs/quarks.
- **Dependencies:** `GApplication` DBus connection, portal interfaces, GNOME SessionManager methods, `GMenuModel` export APIs.
- **Integration role:** Base implementation inherited by X11/Wayland backends; central cross-platform desktop session behavior.
- **Risks:** Several synchronous DBus/file operations can block; restore path depends on service availability; fallback instance-id handling may leave stale files without cleanup success.
- **Study notes:** Trace `startup()` -> restore registration -> portal monitor setup; then window add/remove export lifecycle.

### `sources/desktop/gtk/gtk/gtkapplication-quartz-menu.c`
- **Purpose:** Cocoa menu bridge that maps `GMenuModel` + GTK action observation into native macOS `NSMenu`/`NSMenuItem`.
- **Important symbols/config:** `GNSMenu`, `GNSMenuItem`, tracker callbacks, selector mappings for common edit actions/special menu roles, accelerator translation (`gtk_accelerator_parse` -> macOS modifier flags).
- **Dependencies:** Objective-C Cocoa APIs, `GtkMenuTracker`, `GtkActionMuxer`, macOS keymap helpers.
- **Integration role:** Builds and maintains native menubar from GTK models/actions for Quartz backend.
- **Risks:** Icon loading block is compiled out (`#if 0`), so icon behavior is intentionally absent; focus-widget lookup can fail and fallback behavior differs.
- **Study notes:** Event path is tracker notify -> `didChange*` methods -> native menu state.

### `sources/desktop/gtk/gtk/gtkapplication-quartz-private.h`
- **Purpose:** Private Obj-C declaration for `GNSMenuItem`.
- **Important symbols/config:** Stored tracker item, signal handler id, cancellable, special-item flag, update/selection/validation methods.
- **Dependencies:** Cocoa + GTK menu tracker private API.
- **Integration role:** Shared class contract between Quartz menu implementation files.
- **Risks:** Manual memory/signal lifecycle must stay consistent with `.c` implementation.
- **Study notes:** Minimal header; behavior lives in `gtkapplication-quartz-menu.c`.

### `sources/desktop/gtk/gtk/gtkapplication-quartz.c`
- **Purpose:** Main macOS `GtkApplicationImplQuartz` implementation (delegate wiring, menu composition, accelerators, inhibition bookkeeping).
- **Important symbols/config:** `GtkApplicationQuartzDelegate`, custom `GtkMacosContentView`, `combined` menu model, internal `gtkinternal` actions (`hide`, `hide-others`, `show-all`), active window muxer insertion/removal under prefix `win`.
- **Dependencies:** Cocoa app lifecycle, `GtkActionMuxer`, `GtkBuilder` UI resources (`gtkapplication-quartz.ui`), GMenu/GAction infrastructure.
- **Integration role:** Provides native app menu behavior and action routing for Quartz backend.
- **Risks:** Inhibition is local bookkeeping (not system power API); stale signal handler data on windows must be managed carefully; relies on resource-defined fallback menus.
- **Study notes:** Read startup sequence in order: delegate -> muxer parent -> default accels -> action group -> menu assembly -> `setMainMenu`.

### `sources/desktop/gtk/gtk/gtkapplication-wayland.c`
- **Purpose:** Wayland-specific `GtkApplicationImpl` extending DBus impl with Wayland session management, idle inhibition, startup token plumbing, and a11y toplevel metadata.
- **Important symbols/config:** `GtkApplicationWaylandInhibitor` (cookie + dbus_cookie + surface), `handle_window_realize`, fallback vs compositor session state restore, `collect_window_state/global_state`.
- **Dependencies:** GDK Wayland APIs (`gdk_wayland_toplevel_*`, display session APIs), DBus base impl, AT-SPI context internals.
- **Integration role:** Bridges GTK app/session semantics to Wayland compositor capabilities while preserving DBus portal behavior for non-idle flags.
- **Risks:** Dual inhibition paths require careful cleanup when windows disappear; session management support may be absent, triggering fallback state path.
- **Study notes:** Good entry points: `startup()`, `inhibit()/uninhibit()`, and realize-time session/a11y setup.

### `sources/desktop/gtk/gtk/gtkapplication-win32.c`
- **Purpose:** Win32 `GtkApplicationImpl` with logout/suspend/idle inhibition and session-end callback wiring.
- **Important symbols/config:** `GtkApplicationWin32Inhibitor` (`cookie`, flags, power handle, surface), logout inhibition via `gdk_win32_surface_*`, power inhibition via `PowerCreateRequest/PowerSetRequest`, process shutdown priority adjustment.
- **Dependencies:** Win32 APIs (`windows.h`), GDK Win32 private hooks, GTK native surface APIs.
- **Integration role:** Implements platform-consistent inhibit semantics and propagates query-end/end-session events to `GApplication`.
- **Risks:** Requires valid reason text for power requests; window-scoped logout inhibition only works for application windows/surfaces; cleanup must always clear power requests and callbacks.
- **Study notes:** Review comments at top; they explain design constraints and API tradeoffs clearly.

### `sources/desktop/gtk/gtk/gtkapplication-x11.c`
- **Purpose:** X11-specific `GtkApplicationImpl` extending DBus impl for X11 window property export and state restore/save hooks.
- **Important symbols/config:** On realize, sets `_GTK_*` UTF-8 properties (app id, bus name, object paths, menu paths); on map, restores toplevel state; startup notification id handling in `before_emit`.
- **Dependencies:** GDK X11 APIs, DBus base impl state storage, `GtkApplicationWindow` integration.
- **Integration role:** Enables external components/shell integration and session restoration on X11.
- **Risks:** Uses deprecated X11 property/startup APIs (guarded with deprecation pragmas); behavior depends on X11 surface availability.
- **Study notes:** Keep in mind inheritance: many lifecycle responsibilities remain in `gtkapplication-dbus.c`.

