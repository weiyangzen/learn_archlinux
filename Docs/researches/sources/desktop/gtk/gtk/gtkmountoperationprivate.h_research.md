# Research: sources/desktop/gtk/gtk/gtkmountoperationprivate.h

Source group: `group-010541-520b52b26bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkmessagedialog.c`
- **Purpose:** Implements deprecated `GtkMessageDialog` (`GtkDialog` convenience wrapper) with primary/secondary text, optional markup, and stock button sets.
- **Important symbols/config:** `GtkMessageDialogPrivate`; properties (`message-type`, `buttons`, `text`, `use-markup`, `secondary-text`, `secondary-use-markup`, `message-area`); constructors `gtk_message_dialog_new()` / `_new_with_markup()`; secondary text formatting helpers.
- **Dependencies:** Core GTK widget stack (`GtkDialog`, `GtkLabel`, `GtkBox`), template resource `gtkmessagedialog.ui`, GLib object/property system, i18n `_()`.
- **Integration role:** Bridges simple app error/info prompts into standard GTK dialog plumbing; exposes internal `message_area` for extra child content; honors settings like `gtk-dialogs-use-header` and `gtk-keynav-use-caret`.
- **Risks:** Deprecated since 4.10 (migration target `GtkAlertDialog`); markup pathways can be unsafe if caller passes unescaped text; property writes can add duplicate stock buttons if misused repeatedly.
- **Study notes:** Track how primary label CSS class `title` toggles when secondary text exists; compare behavior of `set_markup` vs `new_with_markup`.

## FILE: `sources/desktop/gtk/gtk/gtkmodelbutton.c`
- **Purpose:** Implements `GtkModelButton`, a menu/popover-oriented button that adapts to action roles (normal/check/radio/title) and submenu behavior.
- **Important symbols/config:** `GtkModelButton` fields (indicators, `action_helper`, `menu_name`, `popover`, `accel`, `iconic`, `active`); properties (`role`, `icon`, `text`, `active`, `menu-name`, `popover`, `iconic`, `accel`, action-name/target); signal `clicked`.
- **Dependencies:** `GtkActionable` + `GtkActionHelper`, event controllers/gestures, `GtkPopoverMenu`, accessibility APIs, shortcuts API, CSS node internals (`gtk_css_node_set_name`).
- **Integration role:** Primary button primitive used in model-driven popover menus; handles keyboard/pointer submenu opening, action activation, accessible roles/states, and direction-aware indicator placement.
- **Risks:** Complex state coupling (`role`/`menu_name`/`popover`/`iconic`) is regression-prone; dynamic shortcut controller lifecycle must avoid leaks/stale shortcuts; enum registration string for `GTK_BUTTON_ROLE_TITLE` appears mislabeled as `"GTK_BUTTON_ROLE_RADIO"` (introspection/debug confusion risk).
- **Study notes:** Follow `update_node_name()`, `update_accessible_properties()`, and `switch_menu()` together to understand visual + accessibility + navigation behavior.

## FILE: `sources/desktop/gtk/gtk/gtkmodelbuttonprivate.h`
- **Purpose:** Private type/macro declarations for `GtkModelButton` and `GtkButtonRole`.
- **Important symbols/config:** `GTK_TYPE_MODEL_BUTTON`, cast/check macros, `GtkButtonRole` enum (`NORMAL/CHECK/RADIO/TITLE`), `gtk_model_button_new()`.
- **Dependencies:** `gtk/gtkwidget.h`, GType macros.
- **Integration role:** Internal contract used by GTK implementation files and private consumers; not public API surface.
- **Risks:** Private header coupling means enum/value changes can ripple across internal menu code.
- **Study notes:** Keep in sync with `gtk_button_role_get_type()` registration in `.c`.

## FILE: `sources/desktop/gtk/gtk/gtkmodules.c`
- **Purpose:** Computes GTK module search paths from environment and build/runtime defaults.
- **Important symbols/config:** `GTK_PATH`, `GTK_EXE_PREFIX`, `GTK_BINARY_VERSION`, `GTK_HOST`; helpers `split_file_list()`, `get_module_path()`, `_gtk_get_module_path(type)`.
- **Dependencies:** GLib string/env/path APIs, platform conditionals (`~` expansion disabled on Windows).
- **Integration role:** Shared module loader path utility for module families (`modules`, `engines`, `immodules`, etc.).
- **Risks:** Environment-driven path injection/misconfiguration affects module discovery; static cached `result` is process-global and not recomputed after env changes.
- **Study notes:** Path expansion order yields four variants per base path (binary-version + host combinations).

## FILE: `sources/desktop/gtk/gtk/gtkmodulesprivate.h`
- **Purpose:** Declares internal module-path API and macro for defining “Builtin” module GTypes.
- **Important symbols/config:** `_gtk_get_module_path()`, `GTK_DEFINE_BUILTIN_MODULE_TYPE_WITH_CODE`.
- **Dependencies:** GLib/GObject type system macros.
- **Integration role:** Supports transition from external loadable modules to built-in module types while preserving recognizable naming patterns.
- **Risks:** Macro complexity can hide type-init bugs; misuse impacts ABI/type naming expectations.
- **Study notes:** The macro appends `"Builtin"` to registered type names intentionally for migration ergonomics.

## FILE: `sources/desktop/gtk/gtk/gtkmountoperation-stub.c`
- **Purpose:** Non-X11/stub backend for mount-operation process lookup and process-kill helpers.
- **Important symbols/config:** `_gtk_mount_operation_lookup_context_get/free`, `_gtk_mount_operation_lookup_info`, `_gtk_mount_operation_kill_process`.
- **Dependencies:** GIO error domain, i18n.
- **Integration role:** Provides graceful fallback when platform-specific process/window integration is unavailable.
- **Risks:** Always returns no lookup data; kill operation always `NOT_SUPPORTED`, so UX depends on caller handling fallback messaging.
- **Study notes:** This file defines the contract behavior baseline that `-x11` overrides.

## FILE: `sources/desktop/gtk/gtk/gtkmountoperation-x11.c`
- **Purpose:** X11 implementation for mapping PIDs to window names/icons and terminating processes for mount-operation dialogs.
- **Important symbols/config:** `GtkMountOperationLookupContext` (`pid_to_window` map); X atom/property readers (`_NET_CLIENT_LIST`, `_NET_WM_PID`, `_NET_WM_NAME`, `_NET_WM_ICON`); OS-specific PID/env/cmdline helpers.
- **Dependencies:** Xlib/Xatom, GDK X11 bridge, GdkPixbuf conversion/scaling, POSIX `kill`, Linux `/proc`, OpenBSD `sysctl`.
- **Integration role:** Supplies richer app attribution (name/icon/cmdline) for “processes blocking unmount” UI; executes SIGTERM kill requests.
- **Risks:** X11-only coverage (Wayland/non-X11 fallback loses detail); parsing `/proc`/sysctl is brittle across OS variations; kill may fail with permissions/races.
- **Study notes:** Name and icon resolution intentionally use different PID/window traversal logic (for terminal child-process cases).

## FILE: `sources/desktop/gtk/gtk/gtkmountoperation.c`
- **Purpose:** Implements `GtkMountOperation` (`GMountOperation` subclass) with GTK dialogs and optional DBus shell proxy handling.
- **Important symbols/config:** `GtkMountOperationPrivate` state; properties (`parent`, `is-showing`, `display`); class overrides (`ask_password`, `ask_question`, `show_processes`, `aborted`); proxy via `_GtkMountOperationHandler`.
- **Dependencies:** GIO mount APIs, generated DBus client, many GTK widgets (`GtkAlertDialog`, `GtkDialog`, `GtkListView`, selections/factories), internal lookup helpers from `gtkmountoperationprivate.h`.
- **Integration role:** Central UI adapter between Gio mount lifecycle callbacks and user interaction; chooses proxy vs in-process GTK dialogs based on capabilities/flags.
- **Risks:** Mixed legacy/new dialog patterns increase maintenance complexity; async proxy reference management is delicate; process-list delta update logic appears index-fragile (computed add/remove index arrays are not directly indexed when applying changes).
- **Study notes:** Read flow per operation type: `*_do_proxy` + finish callback vs `*_do_gtk`; watch `is-showing` notifications and ref/unref ownership carefully.

## FILE: `sources/desktop/gtk/gtk/gtkmountoperation.h`
- **Purpose:** Public API for `GtkMountOperation`.
- **Important symbols/config:** GType macros, instance/class structs, constructor, parent/display setters/getters, `is_showing`.
- **Dependencies:** GTK/GIO public headers, availability macros.
- **Integration role:** App-facing entry point for mount UI in GTK apps using Gio volume/mount APIs.
- **Risks:** Exposes traditional instance struct with private pointer; ABI requires strict struct stability.
- **Study notes:** Behavior details are mostly in `.c`; header mostly defines object identity and accessors.

## FILE: `sources/desktop/gtk/gtk/gtkmountoperationprivate.h`
- **Purpose:** Internal interface for process/window lookup and process termination helpers used by mount-operation UI.
- **Important symbols/config:** `GtkMountOperationLookupContext` opaque type and lookup/kill function declarations.
- **Dependencies:** GIO, GDK.
- **Integration role:** Backend abstraction boundary between generic mount dialog logic and platform-specific implementations (stub/X11).
- **Risks:** Error contract includes “already handled” semantics; callers must interpret domain/codes consistently.
- **Study notes:** Compare with both stub and X11 implementations to understand runtime capability differences.

## FILE: `sources/desktop/gtk/gtk/gtkmultifilter.c`
- **Purpose:** Implements `GtkMultiFilter` base plus `GtkAnyFilter` and `GtkEveryFilter` combinators.
- **Important symbols/config:** Internal `GtkFilters` dynamic array; `GListModel` and `GtkBuildable` integration; append/remove APIs; child “changed” propagation; watch/unwatch fan-out logic.
- **Dependencies:** `GtkFilter` internals (`gtkfilterprivate.h`), generated array impl (`gdkarrayimpl.c`), GObject/ListModel.
- **Integration role:** Composition primitive for list filtering pipelines and builder-defined filter graphs.
- **Risks:** Watch bookkeeping via hash table must stay aligned with child lifetimes; change strictness signals must match semantics to avoid inefficient refiltering.
- **Study notes:** `Any` empty-set behavior matches none; `Every` empty-set behavior matches all (intentional and documented).

## FILE: `sources/desktop/gtk/gtk/gtkmultifilter.h`
- **Purpose:** Public/internal declarations for `GtkMultiFilter`, `GtkAnyFilter`, `GtkEveryFilter`.
- **Important symbols/config:** Type declarations and constructors; `gtk_multi_filter_append/remove`.
- **Dependencies:** `gtkfilter.h`, GTK type macros.
- **Integration role:** API surface for composing filter objects at runtime.
- **Risks:** Exposes mutable composition order; clients must handle strictness/notification side effects.
- **Study notes:** `GDK_DECLARE_INTERNAL_TYPE` indicates non-fully-public intended scope despite header visibility.

## FILE: `sources/desktop/gtk/gtk/gtkmultiselection.c`
- **Purpose:** Implements multi-item selection model wrapping a `GListModel`.
- **Important symbols/config:** `selected` (`GtkBitset`), `items` hash (`item->position`), interfaces (`GListModel`, `GtkSectionModel`, `GtkSelectionModel`); `set_selection` diff/toggle logic; model change reconciliation.
- **Dependencies:** `GtkBitset`, selection/section model internals, GObject/GListModel signals.
- **Integration role:** Core selection backend for list/grid widgets supporting multi-select and section propagation.
- **Risks:** Item-position hash maintenance during splice/replace is subtle and easy to break; correctness depends on stable item identity/object equality.
- **Study notes:** `gtk_multi_selection_items_changed_cb()` is the key algorithm for preserving selection across model mutations.

## FILE: `sources/desktop/gtk/gtk/gtkmultiselection.h`
- **Purpose:** Public API for `GtkMultiSelection`.
- **Important symbols/config:** final type declaration; constructor; `get_model`/`set_model`.
- **Dependencies:** GTK selection model/public types.
- **Integration role:** Consumer-facing object for attaching multi-selection behavior to list models.
- **Risks:** API is simple; behavior complexity lives in `.c`.
- **Study notes:** Constructor consumes a full-transfer model ref, then clears caller-owned ref internally.

## FILE: `sources/desktop/gtk/gtk/gtkmultisorter.c`
- **Purpose:** Implements `GtkMultiSorter`, combining multiple child sorters in sequence.
- **Important symbols/config:** Internal `GtkSorters` array; compare/order composition; custom `GtkMultiSortKeys` for key-based optimized sorting; append/remove with change notifications.
- **Dependencies:** `GtkSorter` internals, `GtkBuildable`, array impl helper.
- **Integration role:** Sorting composition primitive for list models where multiple sort criteria apply.
- **Risks:** Key-size/alignment aggregation is low-level and sensitive; child sorter change mapping may over-broaden to `DIFFERENT` in some inversion cases (performance impact).
- **Study notes:** If zero children, sorter treats all items equal; with one child, it delegates keys directly.

## FILE: `sources/desktop/gtk/gtk/gtkmultisorter.h`
- **Purpose:** Public API declarations for `GtkMultiSorter`.
- **Important symbols/config:** final type, constructor, append/remove operations.
- **Dependencies:** `gtksorter.h`, `gtkexpression.h`, GTK type system.
- **Integration role:** API layer for multi-criteria sort setup.
- **Risks:** Ordering semantics depend on append order; callers must manage child sorter lifetime expectations.
- **Study notes:** Straightforward header; composition semantics are documented in `.c`.

## FILE: `sources/desktop/gtk/gtk/gtknative.c`
- **Purpose:** Implements `GtkNative` interface runtime helpers for widgets with their own `GdkSurface`.
- **Important symbols/config:** interface defaults (`get_renderer`, `get_surface_transform`, `layout`); realize/unrealize hookup to frame-clock and surface signals; `gtk_native_queue_relayout()`.
- **Dependencies:** GDK surface/frame clock internals, GTK CSS node validation, widget internals.
- **Integration role:** Core bridge between top-level/native widgets and render/layout timing, scale-factor updates, monitor transitions.
- **Risks:** Signal lifecycle must be perfectly paired in realize/unrealize; missing/unbalanced cleanup would leak callbacks into dead objects.
- **Study notes:** Private per-instance state is stored via qdata quark, not instance struct fields.

## FILE: `sources/desktop/gtk/gtk/gtknative.h`
- **Purpose:** Public interface declaration for `GtkNative`.
- **Important symbols/config:** `GtkNative` interface type; methods for realize/unrealize, surface/renderer access, surface transform, lookup by surface.
- **Dependencies:** GDK and `GtkWidget`.
- **Integration role:** Contract used by `GtkWindow`-like objects and code needing native surface access.
- **Risks:** Callers must tolerate nullable returns (e.g., unrealized/unsupported cases).
- **Study notes:** Interface extends `GtkWidget`, so non-widget objects cannot implement it.

## FILE: `sources/desktop/gtk/gtk/gtknativedialog.c`
- **Purpose:** Implements abstract `GtkNativeDialog` base for platform-native dialogs outside `GtkDialog`.
- **Important symbols/config:** private state (`transient_for`, `title`, `visible`, `modal`); properties (`title`, `visible`, `modal`, `transient-for`); `response` signal; virtual methods `show`/`hide`.
- **Dependencies:** GObject core, GTK window references/signals.
- **Integration role:** Unified lifecycle/property API for subclasses like platform-native file chooser dialogs.
- **Risks:** Ownership split is subtle (`transient_for` signal connection + object refs); visibility state is managed both by API calls and `_gtk_native_dialog_emit_response()`.
- **Study notes:** `show()`/`hide()` are subclass responsibilities; base class enforces property notifications and response semantics.

## FILE: `sources/desktop/gtk/gtk/gtknativedialog.h`
- **Purpose:** Public API/header for `GtkNativeDialog`.
- **Important symbols/config:** derivable class with `response` signal and private virtuals (`show`, `hide`); API for visibility, modal, title, transient parent, destroy.
- **Dependencies:** `GtkWindow`, GObject type macros.
- **Integration role:** Stable app/subclass contract for native dialog objects.
- **Risks:** Subclasses must implement `show/hide` correctly or base API contracts break.
- **Study notes:** Unlike `GtkWindow`, destroy does not imply window-system-held ref semantics.

## FILE: `sources/desktop/gtk/gtk/gtknativedialogprivate.h`
- **Purpose:** Private helper declaration to emit dialog response from subclass/backend code.
- **Important symbols/config:** `_gtk_native_dialog_emit_response(GtkNativeDialog*, int)`.
- **Dependencies:** `gtknativedialog.h`.
- **Integration role:** Internal bridge for platform backend to complete a native dialog interaction.
- **Risks:** Must be called only when backend has actually concluded interaction; it forces visible state false.
- **Study notes:** Small but critical for consistent signal emission behavior.

## FILE: `sources/desktop/gtk/gtk/gtknativeprivate.h`
- **Purpose:** Private interface layout for `GtkNativeInterface` plus internal relayout queue API.
- **Important symbols/config:** interface vfuncs `get_surface`, `get_renderer`, `get_surface_transform`, `layout`; `gtk_native_queue_relayout()`.
- **Dependencies:** `gtknative.h`.
- **Integration role:** Internal ABI for GTK native widget implementations.
- **Risks:** Vfunc contract changes are high impact across all native implementers.
- **Study notes:** Public header exposes methods; this private header exposes vfunc table shape.

## FILE: `sources/desktop/gtk/gtk/gtknomediafile.c`
- **Purpose:** Fallback `GtkMediaFile` implementation when no media backend module is available.
- **Important symbols/config:** `GtkNoMediaFile` type registered on `GTK_MEDIA_FILE_EXTENSION_POINT_NAME` with lowest priority (`G_MININT`); `open` override emits `NOT_SUPPORTED` stream error.
- **Dependencies:** `GtkMediaFile`/`GtkMediaStream`, GIO error domain, i18n.
- **Integration role:** Ensures media API fails gracefully with a clear diagnostic instead of missing-type/runtime crash.
- **Risks:** User-visible failure depends on translation quality and error surfacing by callers.
- **Study notes:** This is an intentional “null provider” pattern using extension points.

## FILE: `sources/desktop/gtk/gtk/gtknomediafileprivate.h`
- **Purpose:** Private type declaration for `GtkNoMediaFile`.
- **Important symbols/config:** `GTK_TYPE_NO_MEDIA_FILE`, final type declaration.
- **Dependencies:** `gtkmediafile.h`.
- **Integration role:** Internal registration/instantiation support for fallback media backend.
- **Risks:** Minimal; primarily type plumbing.
- **Study notes:** Used by module/extension-point registration path in `.c`.

